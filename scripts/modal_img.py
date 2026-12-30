"""FLUX.2 Klein 4B image generation on Modal GPU (fast, for candidates/re-takes).
usage: modal run scripts/modal_img.py --project <name> --prompts prompts_fix.json [--out img_modal]
prompts json = [{"name","prompt","seed"}]; writes projects/<project>/<out>/<name>.jpg
"""
import json, pathlib, modal
R = "black-forest-labs/FLUX.2-klein-4B"
app = modal.App("old-road-img")
vol = modal.Volume.from_name("ltx-cache", create_if_missing=True)
image = (modal.Image.debian_slim(python_version="3.11").apt_install("git")
         .pip_install("torch==2.7.1", "transformers", "accelerate", "safetensors", "sentencepiece", "pillow", "huggingface_hub",
                      "git+https://github.com/huggingface/diffusers.git")
         .env({"HF_HOME": "/cache/hf", "HF_XET_HIGH_PERFORMANCE": "1"}))

@app.function(image=image, volumes={"/cache": vol}, gpu="L4", timeout=3600)
def gen(items, W=1280, H=720):
    import io, time, torch
    from diffusers import Flux2KleinPipeline
    t0 = time.time()
    pipe = Flux2KleinPipeline.from_pretrained(R, torch_dtype=torch.bfloat16).to("cuda"); vol.commit()
    print(f"loaded {time.time()-t0:.0f}s", flush=True); out = {}
    for it in items:
        t = time.time()
        kw = {}
        if it.get("ref_b"):
            from PIL import Image as I_
            kw["image"] = I_.open(io.BytesIO(it["ref_b"])).convert("RGB")
        img = pipe(prompt=it["prompt"], height=it.get("h", H), width=it.get("w", W), **kw, num_inference_steps=4, guidance_scale=1.0,
                   generator=torch.Generator("cuda").manual_seed(it.get("seed", 7))).images[0]
        b = io.BytesIO(); img.save(b, "JPEG", quality=93); out[it["name"]] = b.getvalue()
        print(f"{it['name']} {time.time()-t:.1f}s", flush=True)
    return out

QR = "Qwen/Qwen-Image"
NEG = "deformed, extra limbs, extra fingers, missing limbs, fused bodies, two steering wheels, text, letters, words, watermark, border, frame, blurry, low quality"

@app.function(image=image, volumes={"/cache": vol}, cpu=4, memory=16384, timeout=3600)
def dl_qwen():
    from huggingface_hub import snapshot_download
    snapshot_download(QR); vol.commit(); return "ok"

@app.function(image=image, volumes={"/cache": vol}, gpu="H100", timeout=3600)
def gen_qwen(items, steps=30, fast=False):
    import io, time, math, torch
    from diffusers import DiffusionPipeline, FlowMatchEulerDiscreteScheduler
    t0 = time.time()
    if fast:
        sc = FlowMatchEulerDiscreteScheduler.from_config({"base_image_seq_len": 256, "base_shift": math.log(3), "invert_sigmas": False,
            "max_image_seq_len": 8192, "max_shift": math.log(3), "num_train_timesteps": 1000, "shift": 1.0, "shift_terminal": None,
            "stochastic_sampling": False, "time_shift_type": "exponential", "use_beta_sigmas": False, "use_dynamic_shifting": True,
            "use_exponential_sigmas": False, "use_karras_sigmas": False})
        pipe = DiffusionPipeline.from_pretrained(QR, scheduler=sc, torch_dtype=torch.bfloat16).to("cuda")
        pipe.load_lora_weights("lightx2v/Qwen-Image-Lightning", weight_name="Qwen-Image-Lightning-8steps-V1.0.safetensors")
        steps = 8
    else:
        pipe = DiffusionPipeline.from_pretrained(QR, torch_dtype=torch.bfloat16).to("cuda")
    print(f"loaded {time.time()-t0:.0f}s", flush=True); out = {}
    for it in items:
        t = time.time()
        img = pipe(prompt=it["prompt"], negative_prompt=NEG, width=1664, height=928, num_inference_steps=steps,
                   true_cfg_scale=1.0 if fast else 4.0, generator=torch.Generator("cuda").manual_seed(it.get("seed", 7))).images[0]
        img = img.resize((1280, 720))
        b = io.BytesIO(); img.save(b, "JPEG", quality=93); out[it["name"]] = b.getvalue()
        print(f"{it['name']} {time.time()-t:.1f}s", flush=True)
    return out

@app.local_entrypoint()
def main(project: str, prompts: str = "prompts_fix.json", out: str = "img_modal", model: str = "klein", steps: int = 30):
    d = pathlib.Path("projects") / project; items = json.load(open(d / prompts))
    for it in items:
        if it.get("ref"): it["ref_b"] = (d / it["ref"]).read_bytes()
    if model in ("qwen", "qwenfast"):
        print(dl_qwen.remote()); res = gen_qwen.remote(items, steps, model == "qwenfast")
    else:
        res = gen.remote(items)
    o = d / out; o.mkdir(exist_ok=True)
    for n, b in res.items(): (o / f"{n}.jpg").write_bytes(b)
    print("saved", len(res))

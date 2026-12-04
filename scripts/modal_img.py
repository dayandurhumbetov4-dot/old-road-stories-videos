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
        img = pipe(prompt=it["prompt"], height=H, width=W, num_inference_steps=4, guidance_scale=1.0,
                   generator=torch.Generator("cuda").manual_seed(it.get("seed", 7))).images[0]
        b = io.BytesIO(); img.save(b, "JPEG", quality=93); out[it["name"]] = b.getvalue()
        print(f"{it['name']} {time.time()-t:.1f}s", flush=True)
    return out

@app.local_entrypoint()
def main(project: str, prompts: str = "prompts_fix.json", out: str = "img_modal"):
    d = pathlib.Path("projects") / project; items = json.load(open(d / prompts))
    res = gen.remote(items); o = d / out; o.mkdir(exist_ok=True)
    for n, b in res.items(): (o / f"{n}.jpg").write_bytes(b)
    print("saved", len(res))

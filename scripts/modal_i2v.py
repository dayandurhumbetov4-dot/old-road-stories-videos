"""GPU image-to-video on Modal with stronger-motion models.
usage: modal run scripts/modal_i2v.py --project <name> --model ltx13|wan5
writes projects/<project>/vid_modal/<name>_<model>.mp4
"""
import json, os, pathlib, modal
M = {"ltx13": ("Lightricks/LTX-Video-0.9.7-distilled", "L40S"),
     "wan5": ("Wan-AI/Wan2.2-TI2V-5B-Diffusers", "L40S")}
NEG = "static, still image, frozen, no motion, worst quality, blurry, jittery, distorted, deformed limbs, extra legs, morphing, text, watermark"
app = modal.App("old-road-i2v")
vol = modal.Volume.from_name("ltx-cache", create_if_missing=True)
image = (modal.Image.debian_slim(python_version="3.11").apt_install("git", "ffmpeg")
         .pip_install("torch==2.7.1", "transformers", "accelerate", "safetensors", "sentencepiece", "pillow", "ftfy",
                      "imageio", "imageio-ffmpeg", "protobuf", "tiktoken", "huggingface_hub",
                      "git+https://github.com/huggingface/diffusers.git")
         .env({"HF_HOME": "/cache/hf", "HF_XET_HIGH_PERFORMANCE": "1", "WAN_STEPS": os.environ.get("WAN_STEPS", "20")}))
GPU = M[os.environ.get("I2V_MODEL", "wan5")][1]

@app.function(image=image, volumes={"/cache": vol}, cpu=4, memory=8192, timeout=3600)
def download(repo):
    from huggingface_hub import snapshot_download
    snapshot_download(repo); vol.commit(); return "ok " + repo

@app.function(image=image, volumes={"/cache": vol}, gpu=GPU, timeout=3600)
def generate(model, items):
    import io, time, torch, tempfile
    from diffusers.utils import export_to_video
    from PIL import Image
    t0 = time.time(); repo = M[model][0]; out = {}
    if model == "ltx13":
        from diffusers import LTXConditionPipeline
        from diffusers.pipelines.ltx.pipeline_ltx_condition import LTXVideoCondition
        pipe = LTXConditionPipeline.from_pretrained(repo, torch_dtype=torch.bfloat16).to("cuda"); pipe.vae.enable_tiling()
    else:
        from diffusers import WanImageToVideoPipeline, AutoencoderKLWan
        vae = AutoencoderKLWan.from_pretrained(repo, subfolder="vae", torch_dtype=torch.float32)
        pipe = WanImageToVideoPipeline.from_pretrained(repo, vae=vae, torch_dtype=torch.bfloat16).to("cuda")
        try: pipe.vae.enable_tiling()
        except Exception as e: print("no vae tiling", e)
    print(f"loaded {time.time()-t0:.0f}s", flush=True)
    for it in items:
        t = time.time(); img = Image.open(io.BytesIO(it["img"])).convert("RGB")
        g = torch.Generator("cuda").manual_seed(it.get("seed", 7))
        if model == "ltx13":
            W, H = 768, 448; img = img.resize((W, H))
            fr = pipe(conditions=[LTXVideoCondition(image=img, frame_index=0)], prompt=it["prompt"], negative_prompt=NEG,
                      width=W, height=H, num_frames=121, timesteps=[1000, 993, 987, 981, 975, 909, 725, 0.03],
                      guidance_scale=1.0, decode_timestep=0.05, decode_noise_scale=0.025, image_cond_noise_scale=0.0,
                      generator=g, output_type="pil").frames[0]; fps = 24
        else:
            W, H = 1280, 704; img = img.resize((W, H))
            fr = pipe(image=img, prompt=it["prompt"], negative_prompt=NEG, height=H, width=W, num_frames=121,
                      guidance_scale=5.0, num_inference_steps=int(os.environ.get("WAN_STEPS", "20")), generator=g).frames[0]; fps = 24
        f = tempfile.mktemp(suffix=".mp4"); export_to_video(fr, f, fps=fps); out[it["name"]] = open(f, "rb").read()
        print(f"{it['name']} {time.time()-t:.0f}s", flush=True)
    print(f"total {time.time()-t0:.0f}s"); return out

@app.local_entrypoint()
def main(project: str, model: str = "wan5", motion: str = "motion.json"):
    d = pathlib.Path("projects") / project; items = json.load(open(d / motion))
    for it in items: it["img"] = (d / it["image"]).read_bytes()
    print(download.remote(M[model][0]))
    res = generate.remote(model, items)
    (d / "vid_modal").mkdir(exist_ok=True)
    for n, b in res.items(): (d / "vid_modal" / f"{n}_{model}.mp4").write_bytes(b); print("saved", n, len(b))

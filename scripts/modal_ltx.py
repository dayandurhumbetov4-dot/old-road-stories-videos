"""GPU image-to-video with LTX-Video 2B distilled on Modal (L4 GPU).
usage (GitHub Actions, env MODAL_TOKEN_ID/MODAL_TOKEN_SECRET): modal run scripts/modal_ltx.py --project <name>
reads projects/<project>/motion.json = [{"name","image","prompt","frames"(opt),"seed"(opt)}]; writes projects/<project>/vid_modal/<name>.mp4
"""
import json, os, pathlib, modal
BASE = "Lightricks/LTX-Video-0.9.5"
DIST_REPO, DIST_FILE = "Lightricks/LTX-Video", "ltxv-2b-0.9.6-distilled-04-25.safetensors"
NEG = "worst quality, inconsistent motion, blurry, jittery, distorted, deformed limbs, extra legs, morphing, text, watermark"
app = modal.App("old-road-ltx")
vol = modal.Volume.from_name("ltx-cache", create_if_missing=True)
image = (modal.Image.debian_slim(python_version="3.11").apt_install("git", "ffmpeg")
         .pip_install("torch==2.5.1", "transformers", "accelerate", "safetensors", "sentencepiece", "pillow",
                      "imageio", "imageio-ffmpeg", "protobuf", "tiktoken", "huggingface_hub", "hf_transfer",
                      "git+https://github.com/huggingface/diffusers.git")
         .env({"HF_HOME": "/cache/hf", "HF_HUB_ENABLE_HF_TRANSFER": "1"}))

@app.function(image=image, volumes={"/cache": vol}, cpu=2, memory=4096, timeout=1800)
def download():
    from huggingface_hub import snapshot_download, hf_hub_download
    snapshot_download(BASE, allow_patterns=["model_index.json", "scheduler/*", "tokenizer/*", "text_encoder/*", "vae/*", "transformer/config.json"])
    hf_hub_download(DIST_REPO, DIST_FILE)
    vol.commit(); return "ok"

@app.function(image=image, volumes={"/cache": vol}, gpu=os.environ.get("LTX_GPU", "L4"), timeout=1800)
def generate(items):
    import io, time, torch, tempfile
    from diffusers import LTXConditionPipeline, LTXVideoTransformer3DModel, AutoencoderKLLTXVideo
    from diffusers.pipelines.ltx.pipeline_ltx_condition import LTXVideoCondition
    from diffusers.utils import export_to_video
    from huggingface_hub import hf_hub_download
    from PIL import Image
    t0 = time.time(); dist = hf_hub_download(DIST_REPO, DIST_FILE)
    tr = LTXVideoTransformer3DModel.from_single_file(dist, torch_dtype=torch.bfloat16)
    vae = AutoencoderKLLTXVideo.from_single_file(dist, torch_dtype=torch.bfloat16)
    pipe = LTXConditionPipeline.from_pretrained(BASE, transformer=tr, vae=vae, torch_dtype=torch.bfloat16).to("cuda")
    pipe.vae.enable_tiling(); print(f"loaded {time.time()-t0:.0f}s", flush=True)
    out = {}
    for it in items:
        t = time.time(); W, H = it.get("w", 768), it.get("h", 448)
        img = Image.open(io.BytesIO(it["img"])).convert("RGB").resize((W, H))
        fr = pipe(conditions=[LTXVideoCondition(image=img, frame_index=0)], prompt=it["prompt"], negative_prompt=NEG,
                  width=W, height=H, num_frames=it.get("frames", 97), num_inference_steps=8, guidance_scale=1.0,
                  decode_timestep=0.05, decode_noise_scale=0.025,
                  generator=torch.Generator("cuda").manual_seed(it.get("seed", 7)), output_type="pil").frames[0]
        f = tempfile.mktemp(suffix=".mp4"); export_to_video(fr, f, fps=24); out[it["name"]] = open(f, "rb").read()
        print(f"{it['name']} {time.time()-t:.0f}s", flush=True)
    print(f"total {time.time()-t0:.0f}s"); return out

@app.local_entrypoint()
def main(project: str):
    d = pathlib.Path("projects") / project; items = json.load(open(d / "motion.json"))
    for it in items: it["img"] = (d / it["image"]).read_bytes()
    print(download.remote())
    res = generate.remote(items)
    (d / "vid_modal").mkdir(exist_ok=True)
    for n, b in res.items(): (d / "vid_modal" / f"{n}.mp4").write_bytes(b); print("saved", n, len(b))

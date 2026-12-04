"""CPU image-to-video with LTX-Video 2B (distilled) on GitHub Actions — free motion inserts.
usage: python scripts/vidgen.py <project> <job_index> <n_jobs>
reads projects/<project>/motion.json = [{"name","image","prompt","frames"(opt),"seed"(opt)}]
image path is relative to projects/<project>/ ; writes out_vid/<name>.mp4 (768x448, 24fps)
"""
import gc, json, os, sys, time, traceback, torch
from diffusers import LTXConditionPipeline, LTXVideoTransformer3DModel, AutoencoderKLLTXVideo
from diffusers.pipelines.ltx.pipeline_ltx_condition import LTXVideoCondition
from diffusers.utils import export_to_video, load_image
from transformers import T5EncoderModel, T5TokenizerFast
BASE = "Lightricks/LTX-Video-0.9.5"
DIST = os.environ.get("LTX_FILE", "https://huggingface.co/Lightricks/LTX-Video/blob/main/ltxv-2b-0.9.6-distilled-04-25.safetensors")
NEG = "worst quality, inconsistent motion, blurry, jittery, distorted, deformed limbs, extra legs, morphing, text, watermark"
proj, idx, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
W, H = int(os.environ.get("W", 768)), int(os.environ.get("H", 448))
items = json.load(open(f"projects/{proj}/motion.json"))[idx::n]
if not items: sys.exit(0)
os.makedirs("out_vid", exist_ok=True)
torch.set_num_threads(os.cpu_count()); t0 = time.time()
# phase 1: text embeddings, then free T5
tok = T5TokenizerFast.from_pretrained(BASE, subfolder="tokenizer")
te = T5EncoderModel.from_pretrained(BASE, subfolder="text_encoder", torch_dtype=torch.bfloat16, low_cpu_mem_usage=True)
p0 = LTXConditionPipeline.from_pretrained(BASE, transformer=None, vae=None, text_encoder=te, tokenizer=tok, torch_dtype=torch.bfloat16)
embs = []
with torch.no_grad():
    for it in items:
        embs.append(p0.encode_prompt(prompt=it["prompt"], negative_prompt=NEG, do_classifier_free_guidance=False, device="cpu"))
del p0, te; gc.collect(); print(f"encoded {len(items)} in {time.time()-t0:.0f}s", flush=True)
# phase 2: distilled transformer (fallback: 0.9.5 base, more steps)
steps, distilled = 8, True
try:
    tr = LTXVideoTransformer3DModel.from_single_file(DIST, torch_dtype=torch.bfloat16)
    vae = AutoencoderKLLTXVideo.from_single_file(DIST, torch_dtype=torch.bfloat16)
    pipe = LTXConditionPipeline.from_pretrained(BASE, transformer=tr, vae=vae, text_encoder=None, tokenizer=None, torch_dtype=torch.bfloat16)
except Exception:
    traceback.print_exc(); print("FALLBACK to 0.9.5 base", flush=True); steps, distilled = 30, False
    pipe = LTXConditionPipeline.from_pretrained(BASE, text_encoder=None, tokenizer=None, torch_dtype=torch.bfloat16)
pipe.vae.enable_tiling()
print(f"pipeline loaded {time.time()-t0:.0f}s distilled={distilled}", flush=True)
for it, (pe, pm, _, _) in zip(items, embs):
    t = time.time()
    img = load_image(f"projects/{proj}/{it['image']}").resize((W, H))
    with torch.no_grad():
        fr = pipe(conditions=[LTXVideoCondition(image=img, frame_index=0, strength=it.get("strength", 1.0))], prompt_embeds=pe, prompt_attention_mask=pm,
                  width=W, height=H, num_frames=it.get("frames", 97), num_inference_steps=steps, **({"timesteps": [1000, 993, 987, 981, 975, 909, 725, 0.03]} if distilled else {}),
                  guidance_scale=1.0, decode_timestep=0.05, decode_noise_scale=0.025, image_cond_noise_scale=it.get("cond_noise", 0.15),
                  generator=torch.Generator("cpu").manual_seed(it.get("seed", 7)), output_type="pil").frames[0]
    export_to_video(fr, f"out_vid/{it['name']}.mp4", fps=24)
    print(f"{it['name']} {time.time()-t:.0f}s", flush=True)
print(f"total {time.time()-t0:.0f}s")

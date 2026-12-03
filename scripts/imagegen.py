"""CPU image generation with FLUX.2 [klein] 4B (Apache 2.0) on GitHub Actions.
usage: python scripts/imagegen.py <project> <job_index> <n_jobs>
reads projects/<project>/prompts.json = [{"name": "p00_0", "prompt": "..."}], writes out_img/<name>.jpg
"""
import gc, json, os, sys, time, torch
from diffusers import Flux2KleinPipeline
from transformers import AutoTokenizer, Qwen3ForCausalLM
R = os.environ.get("KLEIN_REPO", "black-forest-labs/FLUX.2-klein-4B")
proj, idx, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
W, H = int(os.environ.get("W", 1280)), int(os.environ.get("H", 720))
items = json.load(open(f"projects/{proj}/prompts.json"))[idx::n]
os.makedirs("out_img", exist_ok=True)
torch.set_num_threads(os.cpu_count())
t0 = time.time()
tok = AutoTokenizer.from_pretrained(R, subfolder="tokenizer")
te = Qwen3ForCausalLM.from_pretrained(R, subfolder="text_encoder", torch_dtype=torch.bfloat16, low_cpu_mem_usage=True)
p0 = Flux2KleinPipeline.from_pretrained(R, transformer=None, vae=None, text_encoder=te, tokenizer=tok, torch_dtype=torch.bfloat16)
embs = []
with torch.no_grad():
    for it in items:
        e, _ = p0.encode_prompt(prompt=it["prompt"], device="cpu")
        embs.append(e)
del p0, te; gc.collect()
print(f"encoded {len(items)} prompts in {time.time()-t0:.0f}s", flush=True)
pipe = Flux2KleinPipeline.from_pretrained(R, text_encoder=None, tokenizer=None, torch_dtype=torch.bfloat16, low_cpu_mem_usage=True)
print(f"pipeline loaded {time.time()-t0:.0f}s", flush=True)
for it, e in zip(items, embs):
    t = time.time()
    with torch.no_grad():
        img = pipe(prompt_embeds=e, height=H, width=W, num_inference_steps=4, guidance_scale=1.0,
                   generator=torch.Generator("cpu").manual_seed(it.get("seed", 7))).images[0]
    img.save(f"out_img/{it['name']}.jpg", quality=93)
    print(f"{it['name']} {time.time()-t:.0f}s", flush=True)
print(f"total {time.time()-t0:.0f}s")

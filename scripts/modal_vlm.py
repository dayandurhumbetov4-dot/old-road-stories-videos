"""Free pre-check of illustrations with an open vision model (Qwen2.5-VL-7B) on Modal GPU.
usage: modal run scripts/modal_vlm.py --project <name> --folder check [--out vlm.json]
For every jpg in projects/<project>/<folder>/ asks a fixed checklist and saves JSON verdicts."""
import json, pathlib, modal
M = "Qwen/Qwen2.5-VL-7B-Instruct"
app = modal.App("old-road-vlm")
vol = modal.Volume.from_name("ltx-cache", create_if_missing=True)
image = (modal.Image.debian_slim(python_version="3.11")
         .pip_install("torch==2.7.1", "transformers==4.51.3", "accelerate", "pillow", "qwen-vl-utils", "huggingface_hub")
         .env({"HF_HOME": "/cache/hf", "HF_XET_HIGH_PERFORMANCE": "1"}))
Q = """You are a strict quality inspector for illustrations in a history video. Look very carefully at this image and answer ONLY with JSON:
{"vehicles":[{"type":"...","headlights_on_front":N,"radiator_grilles":N,"steering_wheels":N,"wheels_visible":N,"closed_cab_with_doors":true/false}],
 "people_count":N,
 "person_problems":"describe any person with missing/extra head, arms, legs or fingers, a body merged into a vehicle or another person, a face that is distorted, or someone holding a loose detached steering wheel; else none",
 "driver_ok":"is the driver seated directly behind a steering wheel? yes/no/no driver",
 "text_or_signs":"any letters, words, gibberish text, signs or logos visible? describe or none",
 "border_or_frame":true/false,
 "other_oddities":"anything a normal viewer would find strange (doubled objects, impossible geometry, two suns); else none",
 "verdict":"OK or BAD",
 "reason":"short"}
A typical WW2 jeep has exactly 2 headlights and 1 grille at the front, 1 steering wheel, 4 road wheels (plus maybe 1 spare). Mark BAD if any count is wrong or any problem exists."""

@app.function(image=image, volumes={"/cache": vol}, gpu="L4", timeout=3600)
def check(items):
    import io, time, torch
    from PIL import Image
    from transformers import Qwen2_5_VLForConditionalGeneration, AutoProcessor
    t0 = time.time()
    model = Qwen2_5_VLForConditionalGeneration.from_pretrained(M, torch_dtype=torch.bfloat16, device_map="cuda"); vol.commit()
    proc = AutoProcessor.from_pretrained(M, min_pixels=512*28*28, max_pixels=1280*28*28)
    print(f"loaded {time.time()-t0:.0f}s", flush=True); out = {}
    for name, b in items.items():
        t = time.time(); img = Image.open(io.BytesIO(b)).convert("RGB")
        msgs = [{"role": "user", "content": [{"type": "image", "image": img}, {"type": "text", "text": Q}]}]
        text = proc.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
        inp = proc(text=[text], images=[img], return_tensors="pt").to("cuda")
        ids = model.generate(**inp, max_new_tokens=500, do_sample=False)
        ans = proc.batch_decode(ids[:, inp.input_ids.shape[1]:], skip_special_tokens=True)[0]
        out[name] = ans; print(f"{name} {time.time()-t:.1f}s", flush=True)
    return out

@app.local_entrypoint()
def main(project: str, folder: str = "check", out: str = "vlm.json"):
    d = pathlib.Path("projects") / project
    items = {p.stem: p.read_bytes() for p in sorted((d / folder).glob("*.jpg"))}
    res = check.remote(items)
    (d / out).write_text(json.dumps(res, indent=1, ensure_ascii=False)); print("saved", len(res))

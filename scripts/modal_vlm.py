"""Açıq mənbəli şəkil-analiz modeli (Qwen-VL) ilə namizədlərin ilkin süzgəci — Modal GPU-da.
usage: modal run scripts/modal_vlm.py --project <p> --dirs img_modal --scenes scenes_r1.json --out vlm_r1.json [--model Qwen/Qwen3-VL-8B-Instruct]
Nəticə: projects/<p>/<out> = {şəkil_adı: {verdict OK/BAD, issue}}. Son qərarı yenə Claude yoxlayıcıları verir.
"""
import json, glob, os, pathlib, modal
app = modal.App("old-road-vlm")
vol = modal.Volume.from_name("ltx-cache", create_if_missing=True)
image = (modal.Image.debian_slim(python_version="3.11")
         .pip_install("torch==2.7.1", "torchvision==0.22.1", "transformers==4.57.1", "accelerate", "pillow", "huggingface_hub", "qwen-vl-utils")
         .env({"HF_HOME": "/cache/hf", "HF_XET_HIGH_PERFORMANCE": "1", "USE_HUB_KERNELS": "0"}))
CRIT = """You are a strict quality reviewer for an AI-generated illustration for a YouTube history video (1920s-1950s, cars, WW2).
Look carefully at every person and every vehicle. Answer BAD only for defects an ordinary viewer would notice within a few seconds:
- a person with an extra/missing head, arm or leg, a melted or distorted face, a body merged into a vehicle, wall, machine or another person
- a vehicle with a wrong number of wheels, broken/melted/duplicated wheels, two vehicles fused together, doubled grille or misplaced headlights
- a vehicle that is clearly driving (dust, motion) with an empty driver seat in close view, or two steering wheels
- two suns or two moons
- readable or gibberish text, letters, numbers, logos, license plates
- a border, frame, white/black margin or comic panels
- objects in the wrong place (a car inside an office, a desk in the street) or modern objects (laptop, modern car)
Parked cars without drivers are fine. Small distant figures that are simply small are fine.
Reply ONLY with JSON: {"verdict":"OK" or "BAD","issue":"short reason, empty if OK"}"""

@app.function(image=image, volumes={"/cache": vol}, cpu=4, memory=16384, timeout=7200)
def dl(repo):
    from huggingface_hub import snapshot_download
    snapshot_download(repo); vol.commit(); return "ok"

GPU = __import__("os").environ.get("VLM_GPU", "L40S")
@app.function(image=image, volumes={"/cache": vol}, gpu=GPU, timeout=3600)
def review(model_id, items):
    import io, re, time, os; os.environ["HF_HUB_OFFLINE"] = "1"; import torch
    from PIL import Image
    from transformers import AutoProcessor, AutoModelForImageTextToText
    t0 = time.time()
    proc = AutoProcessor.from_pretrained(model_id)
    model = AutoModelForImageTextToText.from_pretrained(model_id, torch_dtype=torch.bfloat16, device_map="cuda")
    print(f"loaded {time.time()-t0:.0f}s", flush=True); out = {}
    for name, b, scene in items:
        t = time.time()
        img = Image.open(io.BytesIO(b)).convert("RGB")
        msgs = [{"role": "user", "content": [{"type": "image", "image": img},
                 {"type": "text", "text": CRIT + (f"\nINTENDED SCENE: {scene}" if scene else "")}]}]
        inp = proc.apply_chat_template(msgs, tokenize=True, add_generation_prompt=True, return_dict=True, return_tensors="pt").to("cuda")
        with torch.no_grad():
            g = model.generate(**inp, max_new_tokens=80, do_sample=False)
        txt = proc.batch_decode(g[:, inp["input_ids"].shape[1]:], skip_special_tokens=True)[0]
        m = re.search(r"\{.*\}", txt, re.S)
        try: r = json.loads(m.group(0))
        except Exception: r = {"verdict": "BAD" if "BAD" in txt.upper() else "OK", "issue": txt[:120]}
        out[name] = r; print(name, r.get("verdict"), r.get("issue", ""), f"{time.time()-t:.1f}s", flush=True)
    return out

@app.local_entrypoint()
def main(project: str, dirs: str = "img_modal", scenes: str = "", out: str = "vlm_review.json", model: str = "Qwen/Qwen3-VL-8B-Instruct"):
    d = pathlib.Path("projects") / project; sc = {}
    for f in [x for x in scenes.split(",") if x]: sc.update(json.load(open(d / f)))
    files = sorted(sum([glob.glob(str(d / x / "*.jpg")) for x in dirs.split(",")], []))
    items = [(os.path.basename(f)[:-4], open(f, "rb").read(), sc.get(os.path.basename(f)[:-4].rsplit("_", 1)[0], "")) for f in files]
    print(dl.remote(model), len(items), "images")
    res = review.remote(model, items)
    json.dump(res, open(d / out, "w"), indent=0)
    print("done", len(res), sum(1 for v in res.values() if v.get("verdict") == "BAD"), "BAD")

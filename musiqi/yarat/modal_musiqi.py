"""Fon musiqisi yaradır: ACE-Step 1.5 XL (MIT) Modal GPU-da. modal run musiqi/yarat/modal_musiqi.py --siyahi musiqi/yarat/X.json --cixis out
DİQQƏT: caption-da "no guitar" yazma, model əksinə gitara qoyur. Yalnız istənən alətləri yaz.
JSON: [{"ad","caption","bpm","key","ts","seeds":[..],"sure":90,"lyrics":""}]"""
import json, pathlib, modal
M = "acestep-v15-xl-sft"
app = modal.App("goturqoy-musiqi")
vol = modal.Volume.from_name("ltx-cache", create_if_missing=True)
image = (modal.Image.debian_slim(python_version="3.11").apt_install("git", "ffmpeg", "libsndfile1").pip_install("uv")
         .run_commands("git clone --depth 1 https://github.com/ace-step/ACE-Step-1.5 /ace",
                       "cd /ace && uv pip install --system --index-url https://download.pytorch.org/whl/cu128 torch==2.10.0 torchvision==0.25.0 torchaudio==2.10.0",
                       "cd /ace && uv pip install --system --index-strategy unsafe-best-match -e .")
         .env({"HF_HOME": "/cache/hf", "ACESTEP_CHECKPOINTS_DIR": "/cache/ace", "TOKENIZERS_PARALLELISM": "false"}))

@app.function(image=image, volumes={"/cache": vol}, gpu="A10G", timeout=5400, memory=32768)
def yarat(items):
    import os, sys, time, subprocess, traceback
    os.makedirs("/cache/ace", exist_ok=True); os.chdir("/ace")
    if not os.path.exists("/ace/checkpoints"): os.symlink("/cache/ace", "/ace/checkpoints")
    from acestep.handler import AceStepHandler
    from acestep.inference import GenerationParams, GenerationConfig, generate_music
    h = AceStepHandler(); t = time.time()
    print(h.initialize_service(project_root="/ace", config_path=M, device="cuda", offload_to_cpu=True), flush=True); vol.commit()
    print(f"yuklendi {time.time()-t:.0f}s", flush=True)
    for it in items:
        for s in it["seeds"]:
            t = time.time()
            try:
                p = GenerationParams(caption=it["caption"], lyrics=it.get("lyrics") or "[Instrumental]", instrumental=not it.get("lyrics"), bpm=it.get("bpm"),
                                     keyscale=it.get("key", ""), timesignature=str(it.get("ts", "")), vocal_language=it.get("dil", "unknown"),
                                     duration=it.get("sure", 90), inference_steps=50, guidance_scale=7.0, seed=s, thinking=False,
                                     use_cot_metas=False, use_cot_caption=False, use_cot_language=False)
                r = generate_music(h, None, p, GenerationConfig(batch_size=1, use_random_seed=False, seeds=[s], audio_format="wav"), save_dir="/tmp/o")
                if not r.success: print("XETA", it["ad"], s, r.error, flush=True); continue
                o = f"/tmp/{it['ad']}_{s}.mp3"
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", r.audios[0]["path"], "-b:a", "160k", o], check=True)
                print(it["ad"], s, f"{time.time()-t:.0f}s", flush=True); yield f"{it['ad']}_{s}.mp3", open(o, "rb").read()
            except Exception: traceback.print_exc(); sys.stdout.flush()

@app.local_entrypoint()
def main(siyahi: str, cixis: str = "out"):
    c = pathlib.Path(cixis); c.mkdir(exist_ok=True, parents=True)
    q = [dict(it, seeds=[s]) for it in json.load(open(siyahi)) for s in it["seeds"]]
    for _ in range(3):          # GPU yarıda alınsa qalanları davam et
        q = [it for it in q if not (c / f"{it['ad']}_{it['seeds'][0]}.mp3").exists()]
        if not q: break
        try:
            for n, b in yarat.remote_gen(q): (c / n).write_bytes(b); print("saxlandi", n, len(b), flush=True)
        except Exception as e: print("yenidən:", str(e)[:200], flush=True)

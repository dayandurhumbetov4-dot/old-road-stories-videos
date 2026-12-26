"""Gitara və piano qatını ayırıb kəsir (Demucs htdemucs_6s, MIT). modal run ... --qovluq giris --cixis out"""
import pathlib, json, modal
app = modal.App("goturqoy-ayir")
vol = modal.Volume.from_name("ltx-cache", create_if_missing=True)
image = modal.Image.debian_slim(python_version="3.11").apt_install("ffmpeg").pip_install("torch==2.4.1", "torchaudio==2.4.1", "numpy<2", "soundfile", "demucs==4.0.1").env({"TORCH_HOME": "/cache/torch"})

@app.function(image=image, volumes={"/cache": vol}, gpu="T4", timeout=1800)
def ayir(files):
    import torch, subprocess, numpy as np
    from demucs.pretrained import get_model
    from demucs.apply import apply_model
    m = get_model("htdemucs_6s").cuda().eval(); vol.commit(); S = m.sources; print(S); out = {}; rep = {}
    for n, b in files.items():
        open("/tmp/i.mp3", "wb").write(b)
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "/tmp/i.mp3", "-ac", "2", "-ar", "44100", "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).T.copy()
        w = torch.from_numpy(x); r = w.mean(0); w = (w - r.mean()) / r.std()
        with torch.no_grad(): y = apply_model(m, w[None].cuda(), shifts=2, overlap=.5)[0].cpu().numpy() * float(r.std())
        E = {s: float((y[i] ** 2).mean()) for i, s in enumerate(S)}; T = sum(E.values()); rep[n] = {s: round(100 * e / T, 1) for s, e in E.items()}
        def put(k, ss):
            z = sum(y[S.index(s)] for s in ss); z = (z / (abs(z).max() + 1e-9) * .8).T.astype("float32")
            out[f"{n[:-4]}__{k}.mp3"] = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "2", "-i", "-", "-b:a", "160k", "-f", "mp3", "-"], input=z.tobytes(), capture_output=True).stdout
        put("m", ["other", "vocals"]); put("md", ["other", "vocals", "drums"]); print(n, rep[n], flush=True)
    return out, rep

@app.local_entrypoint()
def main(qovluq: str, cixis: str = "out"):
    c = pathlib.Path(cixis); c.mkdir(exist_ok=True, parents=True)
    o, r = ayir.remote({p.name: p.read_bytes() for p in sorted(pathlib.Path(qovluq).glob("*.mp3"))})
    for n, b in o.items(): (c / n).write_bytes(b)
    (c / "hesabat.json").write_text(json.dumps(r, indent=1))

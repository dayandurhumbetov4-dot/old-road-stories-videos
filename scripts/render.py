#!/usr/bin/env python3
"""Old Road Stories — paralel render.

Layihə: projects/<ad>/plan.json
  {
    "title": "...", "out": "OldRoadStories_<ad>.mp4",
    "target_mb": 94,                      # yekun ölçü hədəfi (Windsor limiti 100 MB)
    "chunk_seconds": 120,                 # hər paralel işin təxmini uzunluğu
    "segments": [                         # ardıcıl səhnələr; hər birinin "dur" (san) var
      {"kind": "clip",  "src": "<url və ya fayl>", "ss": 12.5, "dur": 6, "film": true, "caption": "..."},
      {"kind": "image", "src": "<url və ya fayl>", "dur": 5, "zoom": "in|out"},
      {"kind": "html",  "src": "anim/map.html", "dur": 8, "params": {...}},
      {"kind": "color", "color": "black", "dur": 1}
    ],
    "audio": [ {"src": "audio/vo1.mp3", "at": 0.0, "gain": 2.0} ],   # səsləndirmə 200%
    "music": {"src": "audio/music.mp3", "gain": 0.18, "loop": true}
  }

Əmrlər:
  render.py matrix  <proj>          -> GitHub Actions üçün chunk siyahısı (JSON)
  render.py chunk   <proj> <i>      -> out/chunk_<i>.mp4
  render.py final   <proj>          -> videos/<out>  (birləşdirmə + səs + ölçü yoxlaması)
"""
import json, math, os, subprocess, sys, tempfile, urllib.request, hashlib, shutil

W, H, FPS = 1280, 720, 30
AUDIO_KBPS = 96
CACHE = os.environ.get("ORS_CACHE", "/tmp/ors_cache")


def sh(cmd, **kw):
    print("+", " ".join(str(c) for c in cmd)[:400], flush=True)
    subprocess.run(cmd, check=True, **kw)


def load(proj):
    rp = os.path.join(proj, "plan.resolved.json")
    with open(rp if os.path.exists(rp) else os.path.join(proj, "plan.json")) as f:
        p = json.load(f)
    p.setdefault("target_mb", 94)
    p.setdefault("chunk_seconds", 120)
    t = 0.0
    for s in p["segments"]:
        s["t0"] = t
        t += float(s["dur"])
    p["duration"] = t
    return p


def chunks(p):
    """Səhnələri ~chunk_seconds uzunluqda qruplara böl (səhnə ortadan kəsilmir)."""
    out, cur, acc = [], [], 0.0
    for i, s in enumerate(p["segments"]):
        cur.append(i)
        acc += float(s["dur"])
        if acc >= p["chunk_seconds"]:
            out.append(cur)
            cur, acc = [], 0.0
    if cur:
        out.append(cur)
    return out


def video_kbps(p):
    total_bits = p["target_mb"] * 1_000_000 * 8
    v = total_bits / p["duration"] / 1000 - AUDIO_KBPS - 4  # konteyner payı
    return int(max(300, min(v * 0.97, 8000)))


def fetch(proj, src):
    if src.startswith("http://") or src.startswith("https://"):
        os.makedirs(CACHE, exist_ok=True)
        ext = os.path.splitext(src.split("?")[0])[1][:6] or ".bin"
        dst = os.path.join(CACHE, hashlib.sha1(src.encode()).hexdigest()[:16] + ext)
        if not os.path.exists(dst):
            tmp = dst + ".part"
            req = urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0 OldRoadStories"})
            with urllib.request.urlopen(req, timeout=300) as r, open(tmp, "wb") as f:
                shutil.copyfileobj(r, f, 1 << 20)
            os.replace(tmp, dst)
        return dst
    return os.path.join(proj, src)


def enc_args(kbps, passlog, npass):
    return ["-c:v", "libx264", "-preset", "medium", "-profile:v", "high", "-pix_fmt", "yuv420p",
            "-r", str(FPS), "-g", str(FPS * 2), "-keyint_min", str(FPS * 2), "-sc_threshold", "0",
            "-b:v", f"{kbps}k", "-maxrate", f"{int(kbps * 1.6)}k", "-bufsize", f"{kbps * 3}k",
            "-pass", str(npass), "-passlogfile", passlog, "-an"]


def fades(s):
    d = float(s["dur"])
    fi = float(s.get("fade_in", 0.4))
    fo = float(s.get("fade_out", 0.4))
    f = []
    if fi > 0:
        f.append(f"fade=t=in:st=0:d={fi}")
    if fo > 0:
        f.append(f"fade=t=out:st={max(0, d - fo):.3f}:d={fo}")
    return f


def film(s):
    if not s.get("film"):
        return []
    # köhnə film: yüngül dən, vinyet, bir az qızılı ton
    return ["noise=alls=10:allf=t", "vignette=PI/5",
            "colorchannelmixer=rr=1.05:gg=1.0:bb=0.9"]


def caption(s):
    t = s.get("caption")
    if not t:
        return []
    t = t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’")
    font = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
    return [f"drawtext=fontfile={font}:text='{t}':fontsize=34:fontcolor=white:"
            f"box=1:boxcolor=black@0.55:boxborderw=14:x=(w-text_w)/2:y=h-90"]


def render_segment(proj, s, kbps, out):
    d = float(s["dur"])
    kind = s["kind"]
    log = out + ".log"
    if kind == "html":
        frames = render_html_frames(proj, s)
        inp = ["-framerate", str(FPS), "-i", os.path.join(frames, "f%05d.jpg")]
        vf = ["scale=%d:%d" % (W, H)] + fades(s)
    elif kind == "clip":
        src = fetch(proj, s["src"])
        inp = ["-ss", str(s.get("ss", 0)), "-t", f"{d}", "-i", src]
        cr = s.get("crop")  # [x, y, w, h] kəsr kimi (məs. alt vaxt kodunu kəsmək üçün)
        pre = f"crop=iw*{cr[2]}:ih*{cr[3]}:iw*{cr[0]}:ih*{cr[1]}," if cr else ""
        # 4:3 arxiv kadrı: arxada bulanıq fon, ortada kadr
        vf = [pre + f"split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=20:2,eq=brightness=-0.08[bg];"
              f"[b]scale={W}:{H}:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2"] \
            + film(s) + caption(s) + fades(s)
    elif kind == "image":
        src = fetch(proj, s["src"])
        n = int(round(d * FPS))
        z = "min(1+0.0009*on,1.15)" if s.get("zoom", "in") == "in" else "max(1.15-0.0009*on,1.0)"
        inp = ["-loop", "1", "-framerate", str(FPS), "-t", f"{d}", "-i", src]
        vf = [f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2}",
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS}"] \
            + film(s) + caption(s) + fades(s)
    elif kind == "color":
        inp = ["-f", "lavfi", "-t", f"{d}", "-i", f"color=c={s.get('color','black')}:s={W}x{H}:r={FPS}"]
        vf = caption(s) or ["null"]
    else:
        raise SystemExit(f"naməlum səhnə növü: {kind}")
    vf.append(f"fps={FPS},format=yuv420p")
    chain = ",".join(vf)
    for npass in (1, 2):
        dst = "/dev/null" if npass == 1 else out
        fmt = ["-f", "mp4"] if npass == 1 else []
        sh(["ffmpeg", "-y", "-v", "error"] + inp + ["-filter_complex" if ";" in chain else "-vf", chain,
            "-t", f"{d}"] + enc_args(kbps, log, npass) + fmt + [dst])
    for f in os.listdir(os.path.dirname(out) or "."):
        if f.startswith(os.path.basename(log)):
            os.remove(os.path.join(os.path.dirname(out) or ".", f))


def render_html_frames(proj, s):
    """HTML animasiya: səhifə window.seek(t) funksiyası verir; hər kadr üçün şəkil çəkilir."""
    from playwright.sync_api import sync_playwright
    d = float(s["dur"])
    n = int(round(d * FPS))
    tmp = tempfile.mkdtemp(prefix="html_")
    path = os.path.abspath(os.path.join(proj, s["src"]))
    with sync_playwright() as pw:
        exe = next((x for x in ("/usr/bin/google-chrome", "/usr/bin/chromium") if os.path.exists(x)), None)
        b = pw.chromium.launch(args=["--disable-gpu"], **({"executable_path": exe} if exe else {}))
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto("file://" + path)
        pg.wait_for_function("typeof window.seek === 'function'", timeout=30000)
        if s.get("params"):
            pg.evaluate("p => window.setParams && window.setParams(p)", s["params"])
        pg.evaluate("() => (document.fonts ? document.fonts.ready : null)")
        for i in range(n):
            pg.evaluate(f"window.seek({i / FPS:.5f})")
            pg.screenshot(path=os.path.join(tmp, f"f{i:05d}.jpg"), type="jpeg", quality=92)
        b.close()
    return tmp


def cmd_prep(proj):
    """Uzaq mənbələri bir dəfə yüklə, lazım olan hissəni kəs -> src/, plan.resolved.json"""
    with open(os.path.join(proj, "plan.json")) as f:
        p = json.load(f)
    sd = os.path.join(proj, "src")
    os.makedirs(sd, exist_ok=True)
    for i, s in enumerate(p["segments"]):
        src = s.get("src", "")
        if s["kind"] == "clip":
            f = fetch(proj, src)
            dst = os.path.join(sd, f"clip_{i:04d}.mp4")
            sh(["ffmpeg", "-y", "-v", "error", "-ss", str(s.get("ss", 0)), "-i", f, "-t", str(s["dur"]),
                "-an", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "12", "-pix_fmt", "yuv420p", dst])
            s["src"], s["ss"] = os.path.relpath(dst, proj), 0
        elif s["kind"] == "image" and src.startswith("http"):
            f = fetch(proj, src)
            dst = os.path.join(sd, f"img_{i:04d}" + os.path.splitext(f)[1])
            shutil.copy(f, dst)
            s["src"] = os.path.relpath(dst, proj)
    for a in p.get("audio", []) + ([p["music"]] if p.get("music") else []):
        if a["src"].startswith("http"):
            f = fetch(proj, a["src"])
            dst = os.path.join(sd, "aud_" + os.path.basename(f))
            shutil.copy(f, dst)
            a["src"] = os.path.relpath(dst, proj)
    with open(os.path.join(proj, "plan.resolved.json"), "w") as f:
        json.dump(p, f, indent=1)
    print("prep hazırdır")


def cmd_matrix(proj):
    p = load(proj)
    print(json.dumps({"chunk": list(range(len(chunks(p))))}))


def cmd_chunk(proj, idx):
    p = load(proj)
    groups = chunks(p)
    kbps = video_kbps(p)
    os.makedirs(os.path.join(proj, "out"), exist_ok=True)
    parts = []
    for si in groups[idx]:
        o = os.path.join(proj, "out", f"seg_{si:04d}.mp4")
        render_segment(proj, p["segments"][si], kbps, o)
        parts.append(o)
    lst = os.path.join(proj, "out", f"chunk_{idx:03d}.txt")
    with open(lst, "w") as f:
        for x in parts:
            f.write(f"file '{os.path.abspath(x)}'\n")
    dst = os.path.join(proj, "out", f"chunk_{idx:03d}.mp4")
    sh(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", dst])
    for x in parts:
        os.remove(x)
    print("chunk hazırdır:", dst, os.path.getsize(dst))


def cmd_final(proj, repo_root="."):
    p = load(proj)
    n = len(chunks(p))
    lst = os.path.join(proj, "out", "all.txt")
    with open(lst, "w") as f:
        for i in range(n):
            f.write(f"file '{os.path.abspath(os.path.join(proj, 'out', f'chunk_{i:03d}.mp4'))}'\n")
    silent = os.path.join(proj, "out", "silent.mp4")
    sh(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent])

    # səs: səsləndirmə (gain 2.0 = 200%), musiqi öz səviyyəsində, sonda limiter
    D = p["duration"]
    ins, flt, labels = [], [], []
    k = 1  # 0 = səssiz video
    for a in p.get("audio", []):
        ins += ["-i", fetch(proj, a["src"])]
        ms = int(float(a.get("at", 0)) * 1000)
        flt.append(f"[{k}:a]aresample=48000,volume={a.get('gain', 2.0)},adelay={ms}|{ms}[v{k}]")
        labels.append(f"[v{k}]")
        k += 1
    m = p.get("music")
    if m:
        if m.get("loop", True):
            ins += ["-stream_loop", "-1"]
        ins += ["-i", fetch(proj, m["src"])]
        flt.append(f"[{k}:a]aresample=48000,volume={m.get('gain', 0.18)},atrim=0:{D},"
                   f"afade=t=out:st={max(0, D - 3)}:d=3[m]")
        labels.append("[m]")
        k += 1
    out_name = p.get("out") or f"OldRoadStories_{os.path.basename(os.path.abspath(proj))}.mp4"
    dst_dir = os.path.join(repo_root, "videos")
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, out_name)
    if labels:
        flt.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,"
                   f"atrim=0:{D},alimiter=limit=0.95:attack=3:release=50:level=disabled[aout]")
        sh(["ffmpeg", "-y", "-v", "error", "-i", silent] + ins +
           ["-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[aout]",
            "-c:v", "copy", "-c:a", "aac", "-b:a", f"{AUDIO_KBPS}k", "-ar", "48000",
            "-movflags", "+faststart", "-t", f"{D}", dst])
    else:
        sh(["ffmpeg", "-y", "-v", "error", "-i", silent, "-c", "copy", "-movflags", "+faststart", dst])
    size = os.path.getsize(dst) / 1e6
    print(f"YEKUN: {dst}  {size:.1f} MB  {D:.1f} san")
    if size >= 99.5:
        raise SystemExit("ölçü 100 MB-a çox yaxındır — target_mb-ı azaldın")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "prep":
        cmd_prep(sys.argv[2])
    elif c == "matrix":
        cmd_matrix(sys.argv[2])
    elif c == "chunk":
        cmd_chunk(sys.argv[2], int(sys.argv[3]))
    elif c == "final":
        cmd_final(sys.argv[2])
    else:
        raise SystemExit(__doc__)

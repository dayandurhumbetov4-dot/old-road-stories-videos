"""Səhnə səslərinin səviyyə qaydası (istifadəçi təsdiqləyib, 2026-12-04, At_palciq_ses_numune_2).
Diktor x2.0 (orta ≈ -13 dB). Hər effekti orta səviyyəsinə görə avtomatik gücləndir/zəiflət:
  hereket  (nal/yeriş, təkər, araba, mühərrik, addım)  -> -33 dB  (diktordan ~20 dB aşağı — arxa planda eşidilir)
  detal    (palçıq şapıltısı, su sıçrayışı, fınxırma)  -> -29 dB
  fon      (yağış, külək, uzaq top/döyüş atmosferi)     -> -30 dB, fade in/out 0.5–1.5 san
  zerbe    (partlayış, güllə, top atəşi — qısa an)       -> -20 dB (an üçün musiqi 1 san alçalır)
Musiqi: volume 0.35 + afade in 1.5 san; açar = diktor + bütün effektlərin cəmi (volume=3) ->
  sidechaincompress(threshold=0.015, ratio=10, attack=10, release=500): effekt gələndə musiqi geri çəkilir.
Sonda: amix normalize=0 -> alimiter limit=0.95.
QAYDA: hereket və detal səsləri YALNIZ canlı klip (vid_modal) saniyələrində; şəkil/3D/zoom kadrında yalnız fon.
usage (python): from sfxmix import gain; g=gain('hoof.mp3','hereket', ss=4, t=10) -> ffmpeg volume=g
"""
import subprocess,re
TARGET={'hereket':-33.0,'detal':-29.0,'fon':-30.0,'zerbe':-20.0}
def mean_db(f,ss=0,t=None):
    cmd=['ffmpeg','-hide_banner','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-af','volumedetect','-f','null','-']
    m=re.search(r'mean_volume: (-?[\d.]+) dB',subprocess.run(cmd,capture_output=True,text=True).stderr)
    return float(m.group(1)) if m else -30.0
def gain(f,kind,ss=0,t=None):
    return round(10**((TARGET[kind]-mean_db(f,ss,t))/20),3)
if __name__=='__main__':
    import sys; print(gain(sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else 0))

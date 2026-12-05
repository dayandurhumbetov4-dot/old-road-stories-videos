"""Musiqi planı (2026-12-05, istifadəçi qaydası): musiqi bütün video boyu "ducking" ilə itən fon DEYİL —
yalnız vacib/kritik anlarda (giriş, fəsil keçidləri, kulminasiya, sonluq) EŞİDİLƏN bloklar (cue) kimi gəlir,
aralarda yalnız diktor + səhnə səsləri. Video üslubu növbə ilə dəyişir (STATE.md-də 'Səs üslubu: A/B/C'):
  A = vacib anlarda musiqi (videonun ~30–40%-i)          — standart
  B = davamlı yumşaq musiqi + səhnə səsləri (musiqi aydın eşidilir, diktordan ~10 dB aşağı)
  C = musiqisiz: yalnız diktor + səhnə səsləri (ən çox giriş/sonluqda 5–8 san qısa akkord)
İki ardıcıl video eyni üslubda olmur.

usage:
  from musicplan import music_filter
  flt, inputs = music_filter(cues, T, first_input_index)
  cues = [dict(at=0.0, dur=32, file='sfx/m_Stormfront.mp3', ss=0, level='cue'), ...]
  level: 'cue' (A üslubu, diktor altında aydın: ~-23 dB orta) | 'bed' (B üslubu: ~-27 dB) | 'sting' (qısa vurğu: ~-21 dB)
Qaytarır: ffmpeg filter_complex hissəsi ([music] etiketi ilə) və əlavə '-i' arqumentləri.
Miksdə sidechain-dən SONRAKI musiqini ayrıca yaz: ...[md]asplit=2[md][mo] ... -map [mo] aud/music_only.wav
sonra check_levels(cues,'aud/music_only.wav') — hər cue -31…-20 dB olmalıdır (TOPICS.md MUSİQİ QAYDASI).
Ducking yumşaqdır — musiqi diktor danışanda da EŞİDİLİR (ölçülüb: cue ≈ -25 dB, diktor ≈ -14 dB; köhnə ratio=10 sidechain musiqini -36…-90 dB-ə salıb itirirdi — "Stalin's Copy"-də musiqi eşidilmirdi).
"""
import subprocess,re
TARGET={'cue':-23.0,'bed':-27.0,'sting':-21.0}
def mean_db(f,ss=0,t=None):
    cmd=['ffmpeg','-hide_banner','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-af','volumedetect','-f','null','-']
    m=re.search(r'mean_volume: (-?[\d.]+) dB',subprocess.run(cmd,capture_output=True,text=True).stderr)
    return float(m.group(1)) if m else -20.0
def music_filter(cues,T,i0):
    ins=[];flt=[];labs=[]
    for k,c in enumerate(cues):
        n=i0+k; ins+=['-ss',str(c.get('ss',0)),'-t',f"{c['dur']:.3f}",'-i',c['file']]
        g=round(10**((TARGET[c.get('level','cue')]-mean_db(c['file'],c.get('ss',0),c['dur']))/20),3)
        fi=min(2.5,c['dur']/4); fo=min(3.5,c['dur']/3)
        flt.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d={fi:.2f},afade=t=out:st={c['dur']-fo:.2f}:d={fo:.2f},volume={g},adelay={int(c['at']*1000)}|{int(c['at']*1000)}[mc{k}]")
        labs.append(f'[mc{k}]')
    if not labs: return '',[]
    flt.append(''.join(labs)+f"amix=inputs={len(labs)}:normalize=0:duration=longest,apad,atrim=0:{T:.3f}[music]")
    return ';'.join(flt),ins
# Miksdə: [music][vo_key]sidechaincompress=threshold=0.2:ratio=1.6:attack=30:release=700[md]  (vo_key = YALNIZ diktor, effektlər DEYİL)
SC="sidechaincompress=threshold=0.2:ratio=1.6:attack=30:release=700"

def check_levels(cues, music_wav):
    """Hər cue-nun ortasından 10 san ölçür; -31 dB-dən aşağı = EŞİDİLMİR (xəta)."""
    out=[];bad=[]
    for c in cues:
        mid=max(c['at'], c['at']+c['dur']/2-5); db=mean_db(music_wav, mid, min(10, c['dur']))
        out.append((round(c['at'],1), db));
        if db < -31 or db > -20: bad.append((c['at'], db))
    print('musiqi cue səviyyələri:', out); assert not bad, f'musiqi səviyyəsi qayda xaricində: {bad}'
    return out

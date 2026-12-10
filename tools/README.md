# ytan.py — pulsuz YouTube araşdırma aləti (vidIQ əvəzi)

```
pip install -U yt-dlp
python3 tools/ytan.py kw "american car history" en US     # açar söz
python3 tools/ytan.py outliers "american car history" 8    # nişdə partlayan videolar
python3 tools/ytan.py channel @Entropi-yt 30               # kanal təhlili
python3 tools/ytan.py trend "MrBeast"                      # həftə/ay trendləri
python3 tools/ytan.py earn @keremkyq entertainment         # təxmini qazanc + YPP şərtləri
GEMINI_API_KEY=... python3 tools/ytan.py score <video_id>  # başlıq + örtük balı
```

`earn` nişləri: finance, business, tech, education, history, documentary, entertainment, story, gaming, music, kids.
Auditoriya avtomatik təyin olunur (ə → AZ, ş/ğ/ı → TR, kiril → RU, qalan → qlobal ingilis); 3-cü arqumentlə dəyişmək olar (US, TR, AZ, GLOBAL_EN).
Rəqəmlər təxminidir (±50%). Gündəlik statistika: `stats/` (GitHub Actions, hər gün 07:17 Bakı).

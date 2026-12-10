# RaisedByTales — "What if you were raised by…" video pipeline

Code-drawn characters (Entropi-like flat style) + free AI backgrounds + Gemini TTS narration.
Work folder: /tmp/wolf (copy these files there). Keys come from environment variables:
GEMINI_API_KEY, CF_ACCOUNT_ID, CF_API_TOKEN (Freesound key for SFX search).

Order:
1. script/pN.txt — English script parts (second person "you", 4–5 author-commentary moments, length varies, >= 10 min)
2. tts.py <txt> <Voice> <out.wav>   — Gemini TTS (voice Algenib), TTS_MODELS=gemini-3.8-flash-tts; free tier = 10 requests/day; trim last 0.3 s (noise burst)
3. check_vo.py p1 p2 …             — transcribe each part with Gemini and diff against the script
4. bgs.py                           — people-free, animal-free flat backgrounds from Cloudflare FLUX.2 Klein (free)
5. shots.py                         — shot list per part (P), anchor phrases (AT), ORDER
6. timeline.py                      — shot times synced to the anchor phrases
7. render.py timeline.json out.mp4  — 1280x720 24 fps, ~3–4 min for 12 min; --stills dir for checks
8. mix.py                           — narration 200%, per-track music levelling, ambience per background,
                                      AUTOMATIC CHECK: background >= 15 dB under narrator (prints QA lines)
9. Review: contact sheets every 3 s + Gemini full-video review (upload via Files API) before delivery
10. thumb.py / banner.py / avatar2.py — thumbnail, channel banner, profile picture
Music: Kevin MacLeod (incompetech.com, CC BY 4.0, credit in description). SFX: Freesound CC0, verify each with Gemini.

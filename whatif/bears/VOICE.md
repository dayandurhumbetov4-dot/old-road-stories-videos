# Raised by Bears — voice-over

Final English narration: `narration.txt` (same text as `script.py`). **Do not change, add or skip any words.**

- Engine: Gemini TTS, model `gemini-3.8-flash-tts`
- Voices: Narrator **Algenib**, Maya **Kore**, Walt **Gacrux**, Kid **Leda**
- Style: calm, warm documentary storyteller, about 2 words per second, a short pause after every sentence; never rushed.
- Output: one file per part, `whatif/bears/vo/p1.wav` … `vo/p9.wav` (9 parts = 9 requests; free limit is 10 a day).
  A single file `whatif/bears/narration.wav` with all parts in order also works.

Run (key only as an environment variable, never written to the repo):

```
cd whatif/bears
GEMINI_API_KEY=... python3 tts.py p1   # repeat for p2 … p9
```

Then commit the `vo/*.wav` files to this folder. Mixing, subtitles and the video are done from there.

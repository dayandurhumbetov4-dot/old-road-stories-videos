# Old Road Stories — videos

- `videos/` — YouTube-a yüklənəcək hazır videolar (Windsor `upload_video` linkdən götürür: `https://raw.githubusercontent.com/dayandurhumbetov4-dot/old-road-stories-videos/main/videos/<fayl>.mp4`). Hər fayl < 100 MB (hədəf 92–96 MB).
- `thumbnails/` — thumbnail şəkilləri.

## Paralel render (GitHub Actions)

1. `projects/<ad>/plan.json` yaz (format: `scripts/render.py` başlığında). Nümunə: `projects/demo/`.
   - Səhnə növləri: `clip` (arxiv videosu, URL + `ss` + `dur`, `film: true` köhnə film effekti, `caption`), `image` (Ken Burns), `html` (`window.seek(t)` verən animasiya səhifəsi), `color`.
   - `audio`: səsləndirmə faylları (`gain: 2.0` = 200%), `music`: fon musiqisi (öz səviyyəsində, dövr edir).
   - `target_mb`: 12 dəq video üçün 94.
2. İşə sal: `gh api -X POST repos/dayandurhumbetov4-dot/old-road-stories-videos/actions/workflows/render.yml/dispatches -f ref=main -f 'inputs[project]=<ad>'`
3. İş axını: `plan` (mənbələri bir dəfə yükləyib kəsir) → `chunk` (~2 dəq-lik hissələr 20-yə qədər paralel serverdə) → `final` (birləşdirir, səsi qarışdırır, `videos/`-a commit edir).
4. Sonra Windsor ilə YouTube-a yüklə (raw link).

Sınaq (3 dekabr 2026): 59 saniyəlik demo 4 paralel hissə ilə 2 dəq 42 san-da hazır oldu.

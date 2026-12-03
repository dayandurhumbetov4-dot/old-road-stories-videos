# Old Road Stories — mövzu növbəsi

Gecə avtomatik işləyən tapşırıq buradan **ilk `[ ]` mövzunu** götürür, video yüklənəndən sonra onu `[x]` edib tarix və YouTube linkini yazır, commit edir.
Siyahı bitəndə vidIQ outliers / WebSearch ilə 5 yeni mövzu tapıb sona əlavə et (xətt: müharibələr və Soyuq müharibənin Amerika maşın sənayesinə təsiri; Amerika mərkəzdə, Sovet tərəfi rəqib).

- [x] The Day Detroit Stopped Making Cars (1942) — 2026-12-03 — https://www.youtube.com/watch?v=3V4e4r0--d0
- [x] Stalin's American Truck (Studebaker US6, Lend-Lease) — 2026-12-03 — https://www.youtube.com/watch?v=XnyFmheCRqU
- [ ] How the Jeep Won WW2 — and Then Conquered America
- [ ] Stalin's Copy: How the USSR Built Its Cars From American Blueprints (ZIS-110 ← Packard, GAZ-A ← Ford)
- [ ] Why Every 1946 Car Looked Like a 1942 Car
- [ ] The 1973 Oil War That Killed the American V8
- [ ] Your Life on a Detroit Assembly Line in 1943
- [ ] Willow Run: How Ford Built a Bomber Every Hour
- [ ] The Soviet Pobeda vs the American Dream Car (1946–1955)
- [ ] How Korea Gave America the Station Wagon Boom (faktları yoxla)

## Qənaət rejimi (Claude limiti — hər gecə 2 video sığmalıdır)
- Kodu sıfırdan yazma: `projects/stalin-studebaker/` şablonunu kopyala, yalnız `script.txt` və `shots.py`-ni yenilə.
- Şəkil yoxlaması: hər şəkli ayrıca açma — 4×4 kontakt vərəqləri (`ffmpeg ... tile=4x4`, hər kadr ~320px) ilə bax; yalnız şübhəli kadrı tam ölçüdə aç. Hazır videonu da 3–4 kontakt vərəqi ilə yoxla. Sıfır pis kadr qaydası dəyişmir.
- Uzun çıxışları kəs (`| tail`), böyük faylları bütöv oxuma, eyni faylı təkrar oxuma.
- Render/şəkil gözləyəndə tez-tez yoxlama: `sleep` ilə uzun fasilələr ver.
- Ssenari və araşdırma: 3–5 axtarış kifayətdir.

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

## Keyfiyyət qaydaları (2026-12-04, istifadəçi rəyi — hər iki kanal)
- **Atlar, heyvanlar və ön planda bədən/ayaqları görünən insanlar: 3D parallax YOX.** Bu kadrlarda yalnız sadə yavaş zoom/pan (Ken Burns) — dərinlik xəritəsi nazik ayaqları əyir. Uzaq siluet kimi kiçik fiqurlar istisnadır.
- **Anatomiya yoxlaması:** at/heyvan kadrlarında ayaq sayı və formasını tam ölçüdə yoxla (4 ayaq, ayrı-ayrı, düzgün oynaqlar; qoşqu at ilə arabanı düzgün birləşdirir). FLUX Klein atlarda tez səhv edir: prompt-a "side view, four clearly separated legs, correct horse anatomy" yaz; yenə səhvdirsə yeni seed və ya atı uzaq plana keçir. Səhv at kadrı videoya düşmür.
- **Epizoda uyğun dəqiq səs dizaynı:** hər kadr üçün ayrıca səs siyahısı (shots-da `sfx`): məs. palçıqda at → nal + palçıq şapıltısı + su çırpılışı + təkər cırıltısı + yağış; yük maşını gölməçədən → mühərrik + su sıçrayışı; qar → külək + qar xırçıltısı. Freesound API (CC0/CC-BY, açar yaddaşda) ilə tap, kadrın başlanğıcına/hərəkət anına dəqiq oturt, fade in/out, 1–4 qat. Səs ümumi səslənmə ilə yox, kadrda görünən hadisə ilə uyğun olmalıdır. CC-BY səslərin müəllifini description-a yaz.
- **Hərəkətli kadrlar (sınaqdan keçib, 2026-12-04):** hər videoda 12–16 canlı kadr (4 san, 97 kadr). Ən yaxşı illüstrasiyaları seç → `projects/<p>/motion.json` [{name,image,prompt,strength:0.85}] → `vidgen` workflow (jobs=16; LTX-Video 2B distilled, ~5 dəq/klip). Prompt: hadisəni və hərəkəti aydın yaz + "Clearly visible continuous motion, the camera slowly tracks sideways" (strength 1.0 demək olar ki, hərəkətsiz çıxır). Nəticə `vid_gh/`-da, 1280x720-ə lanczos ilə böyüt. Hər klipi 6 kadrlıq vərəqlə yoxla: əyilən/əriyən ayaq, üz, mətn varsa — klipi atma, illüstrasiyanın öz parallax-ı qalsın. 45 dəqiqəyə bitməyən job-lar avtomatik dayanır, olanlarla davam et. Şəkillər bitən kimi (imagegen-dən sonra) dərhal başlat.

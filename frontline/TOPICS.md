# Frontline Days — mövzu növbəsi

## FORMAT DƏYİŞDİ (2026-12-04) — bu bölmə tapşırıq mətnindəki "Day by Day / xəritələr" təlimatından ÜSTÜNDÜR
Yeni ana xətt: **"Bir əsgərin gözü ilə"** (Your Life as… / You're 19…). Generallar və xəritələr yox — bir sıravi əsgərin həyatı ikinci şəxsdə ("you") danışılır:
çağırış, təlim, yemək, maaş, məktublar, yük, yuxu, qorxu, ilk döyüş, yaralanma/əsirlik, evə qayıdış. Hər video bir (kompozit) əsgəri izləyir; faktlar mənbələrlə yoxlanır.
- Uzunluq 14–16 dəq (gecə 23:00–01:55 pəncərəsinə və 100 MB Windsor limitinə sığsın); ~110–120 illüstrasiya; fayl 92–96 MB.
- Ssenari: ilk 15 san güclü hook ("You're 19. ..."), sonra gün/ay ardıcıllığı ilə həyat; hər 2–3 dəq rəqəm kartı (maaş, kalori, yük kq, məsafə).
- Vizual: AI illüstrasiyalar, eyni əsgər personajı bütün videoda (prompt-da sabit təsvir: yaş, forma, üz); xəritə yalnız 1–3 qısa kadr.
- Hərəkət: kadrlarda canlı hərəkət qatları (yeriyən əsgərlər, gedən maşınlar, təyyarələr, tüstü/od/yağış/qar hissəcikləri) — hərəkət sistemi hazır olana qədər indiki 3D parallax + hissəcik qatları.
- Description sonunda: "Characters are composites based on real accounts." + AI açıqlaması.
- Başlıq nümunəsi: "You're 18 and Drafted: Your Life as a GI in WW2". Rəqib kanal Life on the Front-un başlıqlarını təkrarlama.

Gecə tapşırığı ilk `[ ]` mövzunu götürür; yükləndikdən sonra `[x]` + tarix + link yazıb commit edir.
Siyahı bitəndə WebSearch ilə eyni formatda yeni mövzular əlavə et.

- [x] Operation Bagration, Day by Day (1944) — 2026-12-04 (köhnə format)
- [ ] You're 18 and Drafted: Your Life as a GI in WW2 (1942–1945)
- [ ] Your Life as an American POW in a German Stalag (1944–1945)
- [ ] You're 19 in a Sherman Tank: Your Life in Normandy (1944)
- [ ] Your Life as a Paratrooper on D-Day Night (101st Airborne)
- [ ] Your Life as a Navajo Code Talker in the Pacific
- [ ] Your Life on a Liberty Ship Convoy Across the Atlantic (1942)
- [ ] Your Life as a Japanese-American Soldier in the 442nd (1943–1945)
- [ ] You're 18 and Drafted: Your Life as a Soldier in the Korean War
- [ ] Your Life as a Soviet Woman Sniper (1942–1944)
- [ ] Your Life as a Navy Corpsman on Okinawa (1945)
- [ ] Your Life as a US Army Nurse in WW2
- [ ] The Soldier Who Kept Fighting for 29 Years: Your Life as Hiroo Onoda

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

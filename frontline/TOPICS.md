# Frontline Days — mövzu növbəsi

## FORMAT DƏYİŞDİ (2026-12-04) — bu bölmə tapşırıq mətnindəki "Day by Day / xəritələr" təlimatından ÜSTÜNDÜR
Yeni ana xətt: **"Bir əsgərin gözü ilə"** (Your Life as… / You're 19…). Generallar və xəritələr yox — bir sıravi əsgərin həyatı ikinci şəxsdə ("you") danışılır:
çağırış, təlim, yemək, maaş, məktublar, yük, yuxu, qorxu, ilk döyüş, yaralanma/əsirlik, evə qayıdış. Hər video bir (kompozit) əsgəri izləyir; faktlar mənbələrlə yoxlanır.
- Uzunluq 12:00–12:20 (istifadəçinin qərarı — hər iki kanal eyni); 90–100 illüstrasiya; fayl 92–96 MB.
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
- **Atlar/heyvanlar olan kadrlarda 3D parallax YOX** (istifadəçinin rəyi 2026-12-04): 3D zamanı atın başı/üzü irəli-geri "gedib-gəlir". Bu kadrlarda yalnız sadə zoom/pan (`par.render(..., flat=True)`; `render_imgs.py` promptda at/heyvan sözü görəndə özü seçir). **Maşınlarda və insanlarda 3D QALIR** — yaxşı görünür.
- **3D YOXLAMASI MƏCBURİ (istifadəçi dəfələrlə tapşırıb, pozulub):** render-dən sonra `python3 qa3d.py` (şablonda) işlət və bütün `qa3d/sheet_*.jpg` vərəqlərinə bax — HƏR 3D klipin ilk, orta və son kadrını yan-yana vərəqdə müqayisə et — üz/baş, əllər, ayaqlar, təkərlər, günəş forma dəyişirsə (gedib-gəlir, uzanır, ikiləşir) həmin klipi `flat=True` ilə yenidən render et və ya şəkli dəyiş. Belə klip YÜKLƏNMİR. 12 dəqiqədə 1–2 pis yer də qəbul olunmur.
- **Şəkil yoxlaması (render-dən əvvəl, məcburi):** hər illüstrasiyanı ən azı 640 px eni ilə aç. İkiqat günəş/ay, iki radiator barmaqlığı, simmetrik olmayan/artıq fara, qarışıq ayaq/əl, əlavə barmaq, qırıq təkər, yarımçıq maşın, mənasız yazı/emblem, kənarda ağ/qara çərçivə zolağı varsa — şəkli yenidən yarat. Nümunə: Stalin videosunun son kadrı (ikiqat günəş + yan zolaqlar + ikiqat barmaqlıqlı yük maşını) — belə kadr kanala düşüb, bir daha olmamalıdır. Sual: "adi tamaşaçı bunu qəribə görərmi?" — bəli olarsa, şəkil getmir.
- **Anatomiya yoxlaması:** at/heyvan kadrlarında ayaq sayı və formasını tam ölçüdə yoxla (4 ayaq, ayrı-ayrı, düzgün oynaqlar; qoşqu at ilə arabanı düzgün birləşdirir). FLUX Klein atlarda tez səhv edir: prompt-a "side view, four clearly separated legs, correct horse anatomy" yaz; yenə səhvdirsə yeni seed və ya atı uzaq plana keçir. Səhv at kadrı videoya düşmür.
- **Epizoda uyğun dəqiq səs dizaynı (istifadəçinin tələbi):** hər kadr üçün (o cümlədən hər canlı klip üçün mütləq) ayrıca səs siyahısı (shots-da `sfx`): məs. palçıqda at → nal + palçıq şapıltısı + su çırpılışı + təkər cırıltısı + yağış; yük maşını gölməçədən → mühərrik + su sıçrayışı; qar → külək + qar xırçıltısı; külək əsən kadr → külək uğultusu; qapı açılır → qapı cırıltısı; döyüş səhnəsi → uzaq top atəşi, pulemyot, partlayış fonu (müharibə aurası). Freesound API (CC0/CC-BY, açar yaddaşda) ilə tap, kadrın başlanğıcına/hərəkət anına dəqiq oturt, fade in/out, 1–4 qat. Səs ümumi səslənmə ilə yox, kadrda görünən hadisə ilə uyğun olmalıdır. CC-BY səslərin müəllifini description-a yaz.
- **Effekt səslərinin səviyyəsi (istifadəçi təsdiqləyib 2026-12-04):** hərəkət səsləri (nal/yeriş, araba, təkər, mühərrik) diktordan aydın aşağı olmalıdır — diktor ×2.0 (≈ −13 dB), hərəkət ≈ −33 dB, detal (palçıq, su, fınxırma) ≈ −29 dB, fon (yağış, külək, döyüş atmosferi) ≈ −30 dB, zərbə (partlayış, güllə) ≈ −20 dB. Gücü əl ilə təxmin etmə: şablondakı `sfxmix.py` (`gain(fayl, 'hereket'|'detal'|'fon'|'zerbe')`) hər effektin real səviyyəsini ölçüb düzgün `volume` verir. Musiqi: 0.35, ilk 1.5 san fade-in; diktor + BÜTÜN effektlərin cəmi açar kimi (`volume=3`) musiqini alçaldır — `sidechaincompress=threshold=0.015:ratio=10:attack=10:release=500`; hərəkət/hadisə səsləri gələndə musiqi geri çəkilir, onlar aydın eşidilir (istifadəçi təsdiqi: At_palciq_ses_numune_3). Sonda alimiter 0.95.
- **Hərəkət səsləri YALNIZ canlı (Modal) kliplərdə (istifadəçi qaydası 2026-12-04):** nal/yeriş, addım, təkər, araba, mühərrik, palçıq şapıltısı, su sıçrayışı, fınxırma kimi hadisə səsləri yalnız ekranda həqiqətən hərəkət olan saniyələrdə (Wan/LTX klipi) səslənir; klip bitəndə 0.5 san fade-out. Hərəkətsiz şəkil, 3D parallax və sadə zoom kadrlarında bu səslər OLMUR — orada yalnız fon (yağış, külək, uzaq döyüş atmosferi), diktor və musiqi. Nümunə: At_palciq_ses_numune_4.
- **Hərəkətli kadrlar (2026-12-04, istifadəçinin qərarı — Modal GPU):** CPU-dakı LTX 2B klipləri demək olar hərəkətsiz çıxdı — İŞLƏTMƏ. İndi GitHub `vidgen-modal` workflow → Modal (secrets MODAL_TOKEN_ID/SECRET var; aylıq pulsuz $30, usage limit $30, spend limit $0.10 — kredit bitəndə Modal işi özü dayandırır, onda hərəkətli kadrsız davam et):
  - **Wan 2.2 TI2V-5B** (`model=wan5`, L40S, 1280x704, 121 kadr ≈ 5 san, ~3–4 dəq/klip, ~$0.12): hər videoda **3 əsas canlı kadr** — ən güclü hərəkət anları (at gedir, maşın sürür, partlayış, yürüş). `projects/<p>/motion_wan.json`.
  - **LTX 13B distilled** (`model=ltx13`, L40S, 768x448, ~12 san/klip, <1 sent): əlavə **6–10 kadr** (orta hərəkət: kamera izləyir, insanlar yeriyir). `projects/<p>/motion_ltx.json`.
  - Format: [{name, image (layihəyə nisbi yol, məs. "img/a01.jpg"), prompt}]. Prompt: kadrdakı hadisəni və HƏRƏKƏTİ aydın yaz ("the horse walks forward stepping through mud, wheels turn, camera tracks sideways"). Dispatch: `gh api -X POST repos/dayandurhumbetov4-dot/old-road-stories-videos/actions/workflows/vidgen_modal.yml/dispatches -f ref=main -f 'inputs[project]=<p>' -f 'inputs[model]=wan5' -f 'inputs[motion]=motion_wan.json'` (ltx13 üçün ikinci dispatch). Nəticə `projects/<p>/vid_modal/<name>_<model>.mp4` (git pull). Şəkillər yoxlanandan dərhal sonra başlat.
  - Videoya qoyanda: 1280x720-ə miqyasla (Wan: scale+crop 704→720; LTX: lanczos böyüt), səhnə müddətinə kəs (uzun səhnədə klipdən sonra eyni şəklin Ken Burns-u ilə davam et). Hər klipi 6–8 kadrlıq vərəqlə yoxla: əyilən/əriyən ayaq, üz, artıq əza, mətn, qəfil üslub dəyişməsi varsa — klipi atma, illüstrasiyanın sadə hərəkəti qalsın.
  - Aylıq büdcə: iki kanal × gündə 1 video ≈ $25/ay — 3 Wan + 10 LTX-dən çox etmə.

## İzləyici cəlbi (2026-12-04, istifadəçi: "hər şey izləyicini cəlb etməlidir")
- İlk 15 saniyə: ən güclü canlı klip + şok fakt/sual ilə başla; giriş, salam, kanal adı YOX. Mövzunun vədini ilk 30 saniyədə ver.
- Hər 60–90 saniyədə "açıq döngü": yeni sual və ya gərginlik ("but that was only the beginning…"), cavabı bir az sonra.
- Görüntü 6–7 saniyədən çox dəyişməz qalmır; canlı kliplər videoya bərabər paylanır (ilk 15 san, ortada, sonluqdan əvvəl).
- Konkret detal və rəqəm (maaş, kq, kalori, tarix) ümumi cümlədən güclüdür; rəqəm kartları ilə göstər.
- Başlıq + thumbnail bir cüt kimi: başlıqda maraq boşluğu (≤60 simvol), thumbnail-də 2–4 iri söz, bir aydın obyekt/üz.
- Sonluq: qısa güclü nəticə + növbəti videoya keçid cümləsi; uzun vida yoxdur.

## Şəkil vaxt planı (2026-12-04 — bu bölmə tapşırıq mətnindəki saatlardan ÜSTÜNDÜR)
- GitHub `imagegen` 20 job ilə ~100 şəkili ~70–75 dəqiqəyə çıxarır (ölçülüb: 57 şəkil ~40 dəq). Ona görə **jobs=20** işlət və run-ı vaxtından əvvəl LƏĞV ETMƏ.
- Frontline Days: 23:00 başla → promptları ~23:15-ə yaz və dərhal dispatch et → şəkillər ~00:30-a hazır. Ehtiyata (Pollinations/Cloudflare) yalnız **00:50**-də hələ bitməyən job-lar üçün keç. Run 01:00-dan gec qalmasın (02:00-da Old Road Stories-in 20 job-u başlayır; GitHub eyni anda ən çox 20 job işlədir).
- Pollinations balansı az qalıb (~$0.36 ≈ 70 şəkil, yenilənmir) — əsas mənbə GitHub-dur; Cloudflare gündə ~90 şəkil (Bakı 04:00-da yenilənir).
- Şəkil sayı 90–100: vaxta sığır. Ehtiyat mənbələr də bitərsə, eyni şəklin fərqli hissəsinə yaxınlaşma ilə 80-ə qədər azaltmaq olar, amma kadr 7 saniyədən uzun dəyişməz qalmasın.

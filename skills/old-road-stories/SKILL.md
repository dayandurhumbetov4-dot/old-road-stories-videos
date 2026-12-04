---
name: "old-road-stories"
description: "Old Road Stories YouTube kanalı üçün 12 dəqiqəlik animasiyalı tarix videosu hazırlamaq və kanala yükləmək: ssenari, süni intellekt illüstrasiyaları + 3D, hərəkətli kadrlar (Modal Wan 2.2 / LTX 13B), xəritələr, səs, kadra uyğun fon səsləri, musiqi, yoxlama, Windsor ilə yükləmə, thumbnail. \"Old Road Stories\", \"köhnə maşın videosu\", \"kanal üçün video\" deyəndə."
---

# Old Road Stories — tam iş axını

Kanal: **Old Road Stories** (@OldRoadStoriesUS), ingilisdilli, ABŞ auditoriyası. Niş: retro Amerika, 1950–60-cı illərin maşınları və yol həyatı (Route 66, interstate, diner, motel). İstifadəçi Azərbaycan dilində danışır, iPhone-dan işləyir; video mətni ingiliscə, onunla yazışma Azərbaycanca.

İstifadəçi "video hazırla" deyəndə bu axını **soruşmadan** tətbiq et. Yalnız aşağıda "soruş" yazılan yerlərdə dayan.

## 0. Başlamazdan əvvəl
- Yaddaşı oxu: `/areas/online-business.md` (Freesound API açarı, Cloudflare Workers AI açarı və hesab ID-si, Pollinations açarı, kanal haqqında qərarlar). Açarları `~/.ors/` qovluğuna yaz (freesound, cf_ai_token, cf_account, pollinations), heç vaxt repoya commit etmə.
- Nümunə layihə: `projects/jeep-ww2/` (ən son, tam işlək: mkprompts.py, tts.py, build.py, shots.py, rimg.py, rhtml.py, pol.py, html/map.html, thumb.py) və `projects/stalin-studebaker/`. Yeni videonu bu faylları köçürüb qur. Hərəkətli kadr skripti: `scripts/modal_i2v.py` (nümunə: `projects/motion-modal2/`).
- Repodakı `TOPICS.md` (Frontline üçün `frontline/TOPICS.md`) faylının sonundakı qayda bölmələrini də oxu — ən son qərarlar oradadır və ziddiyyət olsa onlar keçərlidir.
- Repo: `dayandurhumbetov4-dot/old-road-stories-videos` (açıq). Klonla (`gh repo clone`, sonra `git checkout main` — detached HEAD-də commit etmə), `README.md`-ni oxu.
- Pulsuz alətlər (istifadəçinin büdcəsi yoxdur): səs **Kokoro** (am_fenrir), şəkillər FLUX.2 Klein. Higgsfield, vidIQ, ElevenLabs kreditləri işlədilmir.
- **Şəkil mənbəyi (4 dek 2026-dan əsas): Modal GPU** — workflow `imagegen-modal` (`scripts/modal_img.py`, FLUX.2 Klein 4B, L4, şəkil ~2 san, ~$0.0005): hər kadr üçün **3 namizəd** (`<ad>_0.._2`, fərqli seed), müstəqil yoxlayıcı ən təmizini seçir. Modal xəta versə ehtiyat sırası: (1) Cloudflare Workers AI (sürətli, gündə ~90); (2) limit bitsə — repodakı GitHub Actions `imagegen` workflow (pulsuz, limitsiz, CPU-da yavaş: şəkil 7–30 dəq, 20 paralel iş; `projects/<ad>/prompts.json` = [{name, prompt, seed}], dispatch: `gh api -X POST repos/dayandurhumbetov4-dot/old-road-stories-videos/actions/workflows/imagegen.yml/dispatches -f ref=main -f 'inputs[project]=<ad>' -f 'inputs[jobs]=20'`, nəticə yalnız bütün işlər bitəndə və ya run ləğv olunanda `projects/<ad>/img_gh/`-ə commit olunur — artifaktları birbaşa yükləmək olmur; gözləyərkən səs/xəritə üzərində işlə); (3) Pollinations (bir dəfəlik Quest krediti). **Gecə işində** Cloudflare-ə toxunma (gündüz üçün saxlanılır): əsas — imagegen, gecikən job-ların payı — Pollinations, son ehtiyat — Cloudflare.
- **Mövzu növbəsi:** repodakı `TOPICS.md` — ilk `[ ]` mövzunu götür, video yüklənəndən sonra `[x]` + tarix + link yaz, commit et.
- **Gecə avtomatik iş:** gecədə **BİR video**, kanallar növbə ilə — tək günlər Frontline Days, cüt günlər Old Road Stories (hər ikisi Bakı 22:47-də başlayır). Limit keyfiyyətli yoxlamaya xərclənir. Video gecə hazırlanır, **Bakı 12:02 (Frontline) / 12:03 (Old Road Stories)**-də yüklənir (bax §7). Yeni cədvəl yaratma.
- Repodakı "Qənaət rejimi" (kiçik kontakt vərəqləri ilə yoxlama) **LƏĞV EDİLİB** — yoxlamada qənaət etmə.
- Uzun söhbətlərdə limit tez bitir: hər video üçün yeni söhbət məsləhətdir.

## 0a. Əsas mövzu xətti: müharibələr və maşın sənayesi
- Kanalın əsas xətti (3 dekabr 2026 qərarı): **müharibələrin və Soyuq müharibənin Amerika maşın sənayesinə təsiri**. Mərkəzdə həmişə Amerika; Sovet tərəfi rəqib/müqayisə kimi ("Sovetlər Amerika maşınını necə kopyaladı").
- Yoxlanmış tələbat (vidIQ outliers): "How America Built a Bomber Every 63 Minutes" 109K (65x), GM 1972 assembly line 161K (27x), Studebaker/Soviet 37K (14x), US vs Soviet trucks 13K (833 abunəçili kanalda 20x).
- Mövzu siyahısı (sıra ilə, istifadəçi başqa mövzu deməsə buradan götür, istifadə olunanı qeyd et):
  1. The Day Detroit Stopped Making Cars (1942) — ✅ yükləndi (3 dek 2026)
  2. How the Jeep Won WW2 — and Then Conquered America — ✗ AI anomaliyalarına görə gizli (private) edildi və buraxıldı (4 dek 2026)
  3. Stalin's Copy: How the USSR Built Its Cars From American Blueprints (ZIS-110 ← Packard, GAZ-A ← Ford)
  4. Why Every 1946 Car Looked Like a 1942 Car
  5. The 1973 Oil War That Killed the American V8
  6. Studebaker: The Truck That Saved the Red Army — ✅ yükləndi: "Stalin's American Truck" (3 dek 2026)
  7. Your Life on a Detroit Assembly Line in 1943
  8. How Korea Gave America the Station Wagon Boom (əvvəl faktları yoxla)
- Siyahı bitəndə vidIQ outliers ilə ("war cars Detroit", "Soviet copy American car" və s.) yeni mövzular tap. Ümumi retro-Amerika mövzuları (Route 66, 1950s life) ara-sıra qala bilər.

## 1. Format
- **Uzunluq 12:00–12:20 — HƏR İKİ KANAL üçün (Old Road Stories və Frontline Days)**; istifadəçi başqa uzunluq deməyəndə dəyişmə (14–16 və ya 20 dəq YOX). Üfüqi 16:9, **720p, 30 fps**. Fayl **92–96 MB** (Windsor limiti 100 MB) — `target_mb: 94`.
- Shorts əsas format deyil (bu nişdə Shorts demək olar pul gətirmir). Ehtiyac olsa, uzun videodan kəsilər.
- **Vizual: yalnız süni intellekt illüstrasiyaları** (3D paralaks ilə, 90–100 şəkil) + **hərəkətli kadrlar** (illüstrasiyalardan, §3c) + kodla animasiyalar (xəritələr, rəqəm kartları, fəsil başlıqları, sonda abunə kartı) — "Stalin's American Truck" videosu kimi. **Arxiv video kadrları QATMA** (istifadəçinin qərarı, 3 dek 2026: bu nişdəki kanallarda yoxdur, qarışıq anormal görünür). Hər 5–8 saniyədə kadr dəyişsin.
- Başlıq qəlikləri (işləyən niş nümunələri): "Your Life in 1957 America: …", "Forgotten Cars of the 1950s …", "Why the … Failed", "How Many 1950s Cars Can You Name? (50-Question Quiz)".

## 2. Ssenari
- ~1700–1850 söz (12 dəq), sadə ingilis dili, ikinci şəxs ("You're 22, it's 1957…") və ya sənədli hekayə.
- **İzləyici cəlbi (istifadəçi: "hər şey izləyicini cəlb etməlidir"):** ilk 15 saniyədə ən güclü canlı klip + şok fakt/sual (salam, kanal adı YOX), vəd ilk 30 saniyədə; hər 60–90 saniyədə "açıq döngü" ("but that was only the beginning…"); görüntü 6–7 saniyədən çox dəyişməz qalmır, canlı kliplər videoya bərabər paylanır; konkret rəqəmlər kartlarla; başlıq (≤60 simvol, maraq boşluğu) + thumbnail (2–4 iri söz, bir aydın obyekt/üz) bir cüt kimi; sonluq qısa + növbəti videoya keçid cümləsi.
- Real faktlar: tarix, model, qiymət — WebSearch ilə yoxla, uydurma. Uydurma qəhrəman olarsa, təsvirdə "illustrative character" yaz.
- Ssenarini istifadəçiyə göstərmək lazım deyil — o "yarat, render et, yüklə" deyib. ~1830 söz ≈ 12:00 (30–31 abzas, fəsillər PART I–IV).

## 3a. Süni intellekt illüstrasiyaları (pulsuz, Cloudflare)
- Endpoint: `POST https://api.cloudflare.com/client/v4/accounts/<ACCOUNT>/ai/run/@cf/black-forest-labs/flux-2-klein-4b`, başlıq `Authorization: Bearer <TOKEN>`, multipart sahələr `prompt`, `width=1280`, `height=720`. Cavab: `result.image` (base64 JPEG). Paralel ən çox 3 sorğu.
- Pulsuz limit gündə 10 000 neuron (Bakı 04:00-da yenilənir). 1280×720 şəkil ≈ 100 neuron → gündə ~90 şəkil. Bir video üçün 55–60 şəkil + düzəlişlər.
- **Ehtiyat: Pollinations** (Cloudflare limiti bitəndə): `GET https://gen.pollinations.ai/image/<url-encoded prompt>?model=black-forest-labs/flux.2-klein-4b&width=1280&height=720&seed=N`, başlıq `Authorization: Bearer <sk_ açar>`. Eyni Klein keyfiyyəti, su nişansız. Şəkil ≈ $0.005; kredit bir dəfəlik Quest kreditidir (~$1 ≈ 195 şəkil), yenilənmir. Balans: `GET https://gen.pollinations.ai/account/balance`. Açarsız versiyanı (image.pollinations.ai, su nişanlı, zəif) işlətmə.
- Bütün promptlar eyni üslub önəkini daşısın: "Graphic novel illustration, full color, muted sepia, olive and rust WW2 palette, bold ink outlines, subtle halftone texture, cinematic lighting, wide 16:9 full-bleed composition with no border, strong foreground and distant background for depth, no text, no letters."
- Konkret maşını təsvirlə ver (məs. Studebaker US6: uzun yumru kapot, şaquli barmaqlıqlı radiator, ayrı yumru qanadlar, olive rəng, brezent örtüklü kuzov) — yoxsa model müasir maşın çəkir.
- **Kadr dizaynı (4 dek 2026 sınaqlarından — ən vacib qayda):** səhvlərin çoxu "maşın + içində oturan insanlar"dan gəlir (iki sükan, sükandan uzaq sürücü, yan-yana 3–5 nəfər, maşına qarışmış bədən, kapotun yanında yazı). Maşını **önündən, arxadan və ya uzaqdan** göstər; yaxın planda maşında ən çox 1 sürücü; park edilmiş maşın "empty, nobody inside". İnsan səhnələrini maşınsız qur (masa, ayaq üstə qrup, yürüş). Stil: "Single full-bleed hand-painted graphic novel illustration (one image, not a comic page, no panels, no border, no frame, no margin)". Dövr əşyasını adla yaz ("boxy 1940s Speed Graphic press camera"). Qəzet/plakat kimi yazılı əşyaları ön plana qoyma. Çəkilişdən sonra `autocrop.py` (kənar çərçivəni kəsir). Eyni şəklin "b" kəsimi kənardakı adamın başını kəsə bilər — yoxla.
- **Model:** Qwen-Image sınandı (24-dən 23-ü qüsurlu) — işlətmə. FLUX.2 Klein (Modal) + kadr dizaynı + 3–4 namizəd.
- **Anomaliyaları azaldan prompt qaydaları (hər promptda):** "plain hood with only a white star, no lettering"; "one steering wheel on the left; the driver sits on the left seat directly behind the steering wheel with both hands on it"; "every person has exactly one head, two arms and two legs, clearly separate from the vehicle and from each other"; "edge to edge, no border, no frame"; hərəkətdəki maşında mütləq sürücü olsun; maşında 2–3 nəfərdən çox oturtma; obyektləri (planer + cip, tank + cip) bir-birinə toxundurma — ayrı, aralı yerləşdir. Nümunə: `projects/jeep-ww2/prompts_fix.json`.
- Model yazı, banner, bayraq, mürəkkəb texnika (4 mühərrikli bombardmançı, raket qurğusu detalları) və tanınmış binaları tez-tez səhv çəkir: belə səhnəni sadə, yazısız kompozisiya ilə əvəz et (məs. B-17 əvəzinə zavodda radial mühərrik). Promptda "no banners, no signs" yaz.

## 3b. 3D paralaks (şəkli canlandırmaq)
- Dərinlik xəritəsi: MiDaS small ONNX (`https://github.com/isl-org/MiDaS/releases/download/v2_1/model-small.onnx`) + onnxruntime + OpenCV `remap`. Şəkil 1.2x böyüdülür, kamera irəli/geri/yana hərəkət edir.
- **Təhrifə yol vermə:** dərinlik yerdəyişməsi kiçik olsun (zoom fərqi ≤ 0.05, yana sürüşmə ≤ 20 px), kənarlarda `BORDER_REPLICATE`; günəş/ay, səma, su səthi, ön planda iri üz və ya maşın kənara yaxın olan şəkillərdə dərinliksiz sadə yavaş zoom (Ken Burns) işlət. Ağ çərçivəli şəkilləri 3% kəs.
- **At/heyvan kadrlarında 3D YOX** (istifadəçinin rəyi 4 dek 2026): 3D zamanı atın başı/üzü irəli-geri "gedib-gəlir". Belə kadrlarda yalnız sadə zoom/pan: şablonda `par.render(..., flat=True)` — `projects/stalin-studebaker/render_imgs.py` promptda at/heyvan sözü görəndə bunu özü seçir. **Maşınlarda və insanlarda 3D QALIR** — yaxşı görünür. At kadrlarında anatomiyanı tam ölçüdə yoxla (4 ayrı ayaq, düzgün qoşqu); promptda "side view, four clearly separated legs, correct horse anatomy".
- **3D yoxlaması (render-dən sonra, məcburi):** şablondakı `qa3d.py` hər 3D klipin ilk/orta/son kadrını yan-yana vərəqə yığır (`qa3d/sheet_*.jpg`) — hamısına bax (yoxlayıcı agentə də ver). Baş/üz, təkər, günəş və ya kənarlar forma dəyişirsə (gedib-gəlir, uzanır, ikiləşir), klipi `flat=True` ilə yenidən render et və ya şəkli dəyiş.
- Uzun səhnəni (8 san+) bir şəkildə saxlama: ya ikinci şəkil, ya eyni şəklin fərqli hissəsinə yaxınlaşma.
- Maşın promptlarında maşının tam təsvirini HƏR promptda təkrarla (qısa "the same jeep" yazanda model pikap/qapalı kabin çəkir).

## 3c. Hərəkətli kadrlar — Modal GPU (4 dek 2026, istifadəçinin qərarı)
- CPU-da (GitHub `vidgen`) LTX 2B klipləri demək olar hərəkətsiz çıxır — **işlətmə**. Modal-da qrafik kartla işlət: GitHub workflow `vidgen-modal` (`scripts/modal_i2v.py`; secrets `MODAL_TOKEN_ID`/`MODAL_TOKEN_SECRET` repoda var).
- Büdcə: Modal aylıq **$30 pulsuz** kredit; istifadəçi usage limit $30, spend limit $0.10 qoyub — kredit bitəndə Modal işi özü dayandırır. Onda hərəkətli kadrsız davam et, video gecikməsin. İki kanal × gündə 1 video ≈ $25/ay → hər videoda **3 Wan + 6–10 LTX-dən çox etmə**.
- **Wan 2.2 TI2V-5B** (`model=wan5`, L40S, 1280×704, 121 kadr ≈ 5 san, 20 addım ≈ 3–4 dəq/klip ≈ $0.12): hər videoda **3 əsas canlı kadr** — ən güclü hərəkət anları (at gedir, maşın sürür, partlayış, yürüş). Sınaqda at həqiqətən addımladı, maşın palçıq sıçradaraq sürdü.
- **LTX 13B distilled** (`model=ltx13`, L40S, 768×448, ~12 san/klip, <1 sent): əlavə **6–10 kadr** — orta hərəkət (kamera izləyir, insanlar yeriyir). Maşınlarda zəifdir.
- Fayl: `projects/<p>/motion_wan.json` və `motion_ltx.json` = [{name, image (layihəyə nisbi, məs. "img/a01.jpg"), prompt}]. Prompt hadisəni və HƏRƏKƏTİ aydın yazsın: "Comic illustration animated. The horse walks forward stepping through mud, head nodding, cart wheels turn; the camera tracks sideways."
- Dispatch: `gh api -X POST repos/dayandurhumbetov4-dot/old-road-stories-videos/actions/workflows/vidgen_modal.yml/dispatches -f ref=main -f 'inputs[project]=<p>' -f 'inputs[model]=wan5' -f 'inputs[motion]=motion_wan.json'` (ltx13 üçün ikinci dispatch; ikisi paralel gedə bilər). Nəticə `projects/<p>/vid_modal/<name>_<model>.mp4` (git pull). Şəkillər yoxlanan kimi başlat.
- Videoya qoyanda: 1280×720-ə miqyasla (Wan: scale+crop; LTX: lanczos böyüt), səhnə müddətinə kəs; uzun səhnədə klipdən sonra eyni şəklin Ken Burns-u ilə davam et.
- Hər klipi 6–8 kadrlıq vərəqlə yoxla: əyilən/əriyən ayaq, artıq əza, üz pozulması, yazı, qəfil üslub dəyişməsi varsa — klipi atma, şəklin sadə hərəkəti qalsın.

## 4. Səs
- **Səsləndirmə:** **Kokoro TTS** (pulsuz, Apache 2.0, kommersiya üçün açıq), səs `am_fenrir`, sürət 0.95. Model: `pip install kokoro-onnx`, fayllar GitHub releases `thewh1teagle/kokoro-onnx` → `model-files-v1.0` (`kokoro-v1.0.onnx`, `voices-v1.0.bin`). Hər abzası ayrıca səsləndir (cümlələr arası 0.28 san), abzaslar arası 1.0–1.5 san fasilə, əvvəldə 0.6 san. 12 dəq səs ~18 dəqiqəyə hazır olur — ilk iş kimi fonda işə sal. ~1830 söz ≈ 12:00. ElevenLabs yalnız istifadəçi xüsusi istəsə.
- Videoda səsləndirmə **200%** (`gain: 2.0`), fon səsləri öz səviyyəsində, sonda limiter (render.py edir).
- **Musiqi:** Kevin MacLeod (incompetech.com, CC BY 4.0), 50-ci illərin caz/sving havası. Link: `https://incompetech.com/music/royalty-free/mp3-royaltyfree/<Ad>.mp3`. Təsvirə: `Music: "<Ad>" Kevin MacLeod (incompetech.com) Licensed under Creative Commons: By Attribution 4.0 License http://creativecommons.org/licenses/by/4.0/`. ElevenLabs musiqisi yalnız ehtiyat (kredit).
- **Kadra uyğun fon səsləri (istifadəçinin tələbi, məcburi):** ekranda nə görünürsə, o eşidilsin. Hər kadr üçün (xüsusən hər canlı klip üçün) ayrıca səs siyahısı (`shots`-da `sfx`). Nümunələr: palçıqda at → nal + palçıq şapıltısı + su çırpılışı + təkər cırıltısı (+ yağış); yük maşını gölməçədən → mühərrik + su sıçrayışı; külək əsir → külək uğultusu; qapı açılır → qapı cırıltısı; qar → külək + qar xırçıltısı; döyüş səhnəsi → uzaq top atəşi, pulemyot, partlayış fonu (müharibə aurası); zavod → maşın-dəzgah gurultusu. Səsi kadrın başlanğıcına/hərəkət anına dəqiq oturt, fade in/out, 1–4 qat. Ümumi fon yox — görünən hadisə ilə uyğun olsun.
- **Hərəkət səsləri YALNIZ canlı (Modal) kliplərdə (istifadəçi qaydası 4 dek 2026):** nal/yeriş, addım, təkər, araba, mühərrik, palçıq şapıltısı, su sıçrayışı, fınxırma yalnız ekranda həqiqətən hərəkət olan saniyələrdə (Wan/LTX klipi) səslənir; klip bitəndə 0.5 san fade-out. Hərəkətsiz şəkil, 3D parallax və sadə zoom kadrlarında bu səslər OLMUR — orada yalnız fon (yağış, külək, uzaq döyüş atmosferi), diktor və musiqi (istifadəçi bəyənib: şəkildə yağış səsi qalır).
- **Effekt səslərinin səviyyəsi (istifadəçi təsdiqləyib 4 dek 2026):** hərəkət səsləri diktordan aydın aşağı, arxa planda eşidilsin. Diktor ×2.0 (≈ −13 dB); hərəkət (nal/yeriş, araba, təkər, mühərrik) ≈ −33 dB; detal (palçıq, su, fınxırma) ≈ −29 dB; fon (yağış, külək, döyüş atmosferi) ≈ −30 dB; zərbə (partlayış, güllə) ≈ −20 dB. Gücü əl ilə təxmin etmə — şablondakı `projects/stalin-studebaker/sfxmix.py` (`gain(fayl, 'hereket'|'detal'|'fon'|'zerbe')`) hər effektin real səviyyəsini ölçüb düzgün `volume` verir.
- **Musiqi səviyyəsi:** 0.35, ilk 1.5 san fade-in (videonun əvvəlində musiqi önə çıxmır); diktor + BÜTÜN effektlərin cəmi açar kimi (`volume=3`) musiqini alçaldır — `sidechaincompress=threshold=0.015:ratio=10:attack=10:release=500`. Hərəkət/hadisə səsləri gələndə musiqi geri çəkilir, onlar aydın eşidilir. Sonda `alimiter` 0.95.
- **Effektlər:** Freesound API (açar yaddaşdadır): `https://freesound.org/apiv2/search/text/?query=<söz>&filter=license:"Creative Commons 0"&fields=id,name,license,duration,previews&token=<AÇAR>`; fayl: `previews.preview-hq-mp3`. Əvvəl CC0; CC BY olarsa müəllifi təsvirə yaz. Effektlər `audio` siyahısına öz vaxtı ilə (`at`) və aşağı `gain` (0.3–0.6) ilə girir.

## 5. Render (GitHub Actions, paralel)
- Əsas yol (illüstrasiyalı videolar): aşağıdakı "Alternativ" bəndi — lokal render (stalin-studebaker faylları ilə, ~25 dəqiqə). GitHub Actions pipeline-ı (plan.json) ehtiyat kimi qalır: səhnələr `image`, `html` (`window.seek(t)`), `color`; `audio`, `music`, `target_mb: 94`, `chunk_seconds: 120`.
- Səsləndirmə fayllarını `projects/<ad>/audio/` qovluğuna qoy. Animasiya HTML-ləri `projects/<ad>/anim/`.
- Əvvəlcə lokal yoxla: bir-iki chunk (`render.py prep` + `chunk`) və kadr vərəqinə bax (yazı oxunur, kəsilmə yoxdur).
- Commit + push, sonra işə sal: `gh api -X POST repos/dayandurhumbetov4-dot/old-road-stories-videos/actions/workflows/render.yml/dispatches -f ref=main -f 'inputs[project]=<ad>'`. Statusu `gh api .../actions/runs` ilə izlə (GraphQL işləmir, yalnız REST).
- Nəticə: `videos/<out>.mp4` repoya commit olunur. Ölçünü və bir neçə kadrı yoxla.
- Alternativ (illüstrasiyalı videolarda): hər səhnəni lokal ayrıca mp4 kimi render et (paralaks + HTML kadrlar), concat et, sonra 2-pass (~900 kbps video + 128k audio) ilə 92–96 MB-a sıx. Paraqraf vaxtlarına görə səhnə müddətlərini böl ki, səs-görüntü sinxron qalsın; son kadrın (abunə kartı) müddəti son abzas + 4 san olsun.

## 5a. YÜKLƏMƏDƏN ƏVVƏL TAM YOXLAMA (məcburi, istifadəçinin tələbi)
- **Dərs (4 dek 2026):** "How the Jeep Won WW2" videosunda ilk 5 dəqiqədə ~15 AI anomaliyası kanala düşdü (başsız adam, maşına qarışmış əsgər, iki sükan, kapotda mənasız yazı, sürücüsüz gedən cip). Kiçik (~320px) kontakt vərəqləri bunları tutmadı; sonradan müstəqil yoxlama 91 şəkildən 56-nı qüsurlu tapdı.
- **Videonu hazırlayan özü-özünü yoxlamır.** Agent aləti ilə 3 ayrı **yoxlayıcı agent** işə sal (şəkilləri bölüşdür). Hər biri hər şəkli/namizədi Read ilə **TAM ÖLÇÜDƏ** açır (kontakt vərəqi QADAĞAN) və JSON qaytarır: {name, verdict OK/BAD, issue}. Yoxlayıcıya öz fikrini vermə, yalnız meyarları ver: hər insanda bir baş, iki əl, iki ayaq, üz pozulmayıb; bədən maşına/divara/başqa adama qarışmayıb; sürücü sükan arxasında, bir sükan; düzgün təkər sayı; hibrid maşın yox; ikiqat günəş yox; görünən mənasız yazı yox; çərçivə yox; hərəkətdəki maşında sürücü var. "Adi izləyici bir neçə saniyədə görərsə — BAD."
- **Şübhəli kadr videoya düşmür:** BAD üçün digər namizəd; hamısı BAD-dırsa prompt sadələşdirilib 3 yeni namizəd; yenə alınmasa kadr təmiz başqa şəkillə əvəz olunur. Canlı kliplər də eyni yoxlamadan keçir (6–8 kadr tam ölçüdə).
- Hazır videonun **yekun yoxlaması da müstəqil agentlə**: hər səhnənin ilk/orta/son kadrı + hər 2 saniyədən bir kadr, ən azı 640px enində. Yalnız "0 problem" hesabatından sonra yüklə.
- Axtar: mövzuya uyğun olmayan və ya səhv şəkil (yanlış maşın, müasir texnika, səhv dövr), natamam/qəribə obyektlər (əlavə barmaq, qırıq təkər, ikiqat günəş), oxunmayan və ya mənasız yazılar, ağ çərçivə, 3D effektin yaratdığı uzanma/əyilmə/ikiləşmə (xüsusən səhnənin sonunda), qara kadr, səs-görüntü uyğunsuzluğu.
- Problemli şəkli promptu düzəldib yenidən yarat və ya həmin səhnədə 3D-ni söndürüb sadə zoom et; sonra yenidən yoxla. 12 dəqiqəlik videoda **bir dənə də** belə kadr qalmamalıdır.
- Səs: max ≈ 0 dB, orta −14…−17 dB, 200% səsləndirmə eşidilir, musiqi danışığı örtmür.

## 6. Thumbnail
- Hər video üçün YouTuber üslubunda thumbnail (1280×720): iri qalın yazı (3–5 söz, illə rəqəmi), klassik maşın, retro palitra (qaymaqı, qırmızı, qızılı). `thumbnails/` qovluğuna qoy və istifadəçiyə göndər — YouTube Studio-da thumbnail-i **özü qoyur**.

## 7. Yükləmə (Windsor)
- **YÜKLƏMƏ VAXTI (4 dek 2026 qərarı):** Windsor-un YouTube yükləmə limiti bütün Windsor müştəriləri üçün **ortaqdır** (gündə 100 yükləmə) və Bakı **12:00**-da (yayda 11:00) sıfırlanır; gecə saatlarında artıq bitmiş olur ("rate-limited"/"quota used up"). "Wait a minute" yazsa da, 12:00-a qədər təkrar cəhd mənasızdır. Gecə hazırlanan videonu `send_later` ilə **12:02 (Frontline) / 12:03 (Old Road Stories)**-də yüklə: `privacy_status: "private"`, `publish_at: "<ertəsi gün>T05:00:00+04:00"` — YouTube onu səhər 05:00-da (ABŞ-da axşam) özü açır. Gündüz hazırlanan videonu 12:00–18:00 arası birbaşa public yükləmək olar. Xəta olarsa: 20 dəq, sonra 1 saat sonra yenidən; hər cəhddən əvvəl videonun kanalda olmadığını yoxla.
- `execute_action` connector `youtube`, hesab Old Road Stories (`get_connectors` ilə təsdiqlə; 144796; Frontline Days — 150168), action `upload_video`:
  - `video_url`: `https://raw.githubusercontent.com/dayandurhumbetov4-dot/old-road-stories-videos/main/videos/<fayl>.mp4`
  - `title` (≤100 simvol), `description` (xülasə, fəsillər 00:00…, mənbələr, musiqi/effekt attribusiyası, **"AI DISCLOSURE: illustrations and motion clips are AI-generated and animated; narration uses an AI voice."**), `tags`, `category_id: "2"` (Autos), `made_for_kids: false`, `privacy_status` (yuxarıdakı vaxt qaydasına görə).
- İstifadəçi "yarat, render et, yüklə" deyib — 5a yoxlaması keçəndən sonra təsdiq gözləmədən yüklə.
- Windsor-da YouTube "altered/synthetic content" (yapay zəka) nişanını qoymaq imkanı yoxdur: hər yükləmədən sonra istifadəçiyə xatırlat — Studio → video → Details → **Altered content → Yes → Save**.

## 8. Qısa hesabat
- Video linki (yayım vaxtı ilə) və **həmin mesajla birlikdə qapaq şəkli (SendUserFile) — "bu şəkli Studio-da thumbnail kimi əlavə et"**, neçə şəkil yaradıldı (hansı mənbədən), neçə canlı klip (Wan/LTX) videoya girdi, yoxlamada nə dəyişdirildi, 2 xatırlatma (thumbnail + Altered content), növbəti video üçün 2–3 mövzu təklifi. Azərbaycan dilində, qısa.

## Ehtiyat plan
- Müharibə + maşın xətti 8–10 videodan sonra zəif olarsa, təmiz hərbi tarixə ("Your Life as a Soldier in …", tarix testləri) keçmək qərara alınıb — eyni pipeline ilə.
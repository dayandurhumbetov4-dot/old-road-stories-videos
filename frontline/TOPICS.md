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

## Növbə və keyfiyyət yoxlaması (2026-12-04, istifadəçinin qərarı — köhnə "Qənaət rejimi" LƏĞV EDİLİB)
Səbəb: "How the Jeep Won WW2" videosunda ilk 5 dəqiqədə ~15 süni intellekt anomaliyası qaldı (başsız adam, maşına qarışmış əsgər, iki sükan, kapotda mənasız yazı, sürücüsüz gedən cip). Kiçik kontakt vərəqləri (~320px) ilə yoxlama bunları tutmadı. Sonradan müstəqil yoxlama 91 şəkildən 56-nı qüsurlu tapdı.
- **Gecədə BİR video, kanallar növbə ilə:** tək günlər Frontline Days, cüt günlər Old Road Stories (gecə tapşırıqları belə qurulub). Bir gecədə iki kanala video YOX — limit keyfiyyətli yoxlamaya xərclənir.
- **Şəkil mənbəyi (əsas): Modal GPU** — `imagegen-modal` workflow (`scripts/modal_img.py`, FLUX.2 Klein 4B, L4, şəkil ~2 san, ~$0.0005): hər kadr üçün **3 namizəd** (fərqli seed, `<ad>_0.._2`), sonra yoxlayıcı ən təmizini seçir. Dispatch: `gh api -X POST repos/dayandurhumbetov4-dot/old-road-stories-videos/actions/workflows/imagegen_modal.yml/dispatches -f ref=main -f 'inputs[project]=<p>' -f 'inputs[prompts]=prompts.json' -f 'inputs[out]=img_modal'`. Modal xəta versə — GitHub `imagegen` (CPU), sonra Pollinations/Cloudflare.
- **Prompt qaydaları (anomaliyaları azaldır):** hər promptda: "plain hood with only a white star, no lettering"; "one steering wheel on the left; the driver sits on the left seat directly behind the steering wheel with both hands on it"; "every person has exactly one head, two arms and two legs, clearly separate from the vehicle and from each other"; "edge to edge, no border, no frame"; hərəkətdə olan maşında MÜTLƏQ sürücü olsun; maşında 2–3 nəfərdən çox oturtma; mürəkkəb hibrid səhnələrdən (planer + cip, tank + cip bir yerdə) qaç — obyektləri ayrı, aralı yerləşdir.
- **Kadr dizaynı qaydaları (4 dek 2026 sınaqlarından — ən vacib):** səhvlərin çoxu maşın + içində oturan insanlardan gəlir (iki sükan, sükandan uzaq sürücü, yan-yana 3–5 nəfər, maşına qarışmış bədən, kapotun yanında mənasız yazı). Ona görə:
  - Maşın olan kadrlar: **önündən (front view), arxadan (seen from behind) və ya uzaqdan (seen far away, tiny figures)** göstər; yan görünüşdə kapotda yazı çıxır. Yaxın planda maşının içində ən çox 1 sürücü. Park edilmiş maşın "empty, nobody inside".
  - İnsan kadrları: maşınsız ayrıca səhnələr (masa arxasında, ayaq üstə qrup, yürüş); maşın lazımdırsa "parked far behind them".
  - Stil sözü: "Single full-bleed hand-painted graphic novel illustration (one image, not a comic page, no panels, no border, no frame, no margin)" — "comic" sözü tək olanda model çərçivə/panel çəkir.
  - Dövrə uyğun əşyanı adla yaz ("boxy 1940s Speed Graphic press camera with a round flash reflector") — yoxsa müasir fotoaparat çəkir. Qəzet, plakat, lövhə kimi yazılı əşyaları ön plana qoyma.
  - Hər promptun sonuna: "Anatomically correct people with one head, two arms and two legs each, clearly separate from vehicles and each other."
  - **Prompt düzəlişləri (5 dek 2026, "Stalin's Copy" yoxlamasından; istifadəçi təsdiqləyib):**
    - Ümumi üslub önəkində (bütün promptlara gedən hissə) "vehicles" sözü OLMASIN — "historically accurate period vehicles" yazanda model maşınsız səhnələrə də maşın çəkirdi (ofisdə, rəsm otağında maşın; küçədə masa). Önəkdə yalnız "historically accurate 1930s–1950s clothes and buildings" yaz; maşını yalnız maşın olan kadrın öz təsvirində ver.
    - Maşın olmayan HƏR kadrın sonuna: "no cars, no trucks, no vehicles, no trains". Daxili səhnələrə əlavə: "indoors"; bir nəfərlik səhnəyə: "only one person".
    - "Seen from behind / driving away" YAZMA — model maşını HEÇ VAXT arxadan çəkmir (bütün belə namizədlər rədd olundu). Maşını önündən ("seen from the front") göstər; uzaqlaşma hissi lazımdırsa maşını təsvir etmədən "one tiny dark car silhouette far away on the road near the horizon" yaz, ya da maşınsız yol/mənzərə kadrı qur.
    - Yaxın planda (close-up, grille) maşına model emblem/yazı qoyur — yaxın plan maşın kadrını az işlət, orta/uzaq plana üstünlük ver.
    - 1950-ci illərin sonu modelləri (Chaika, tailfin-li sedanlar) Klein-də alınmır — belə maşını uzaqdan kiçik siluet kimi və ya gecə səhnəsində göstər.
    - Kolon və yan-yana maşınlar OLA BİLƏR (istifadəçi istəyir — döyüş/yol kolonları təsirlidir), amma aralarında aydın məsafə olsun ki, qarışmasın. Sayı və məsafəni açıq yaz: "a column of four trucks driving one behind another on the road, about three meters of empty road between each truck, every truck separate and complete with its own four wheels" / "three cars parked side by side with about two meters of space between them, not touching". Kolonu yuxarıdan-yandan və ya orta/uzaq planda göstər (yaxın planda birləşmə artır). 4–5 maşından çox yazma; daha böyük kolon lazımdırsa "more trucks far away in the distance" əlavə et. Yoxlayıcılar bu kadrlarda maşınların bir-birinə qarışmasına xüsusi baxır.
  - Çəkilişdən sonra `projects/jeep-ww2/autocrop.py img` — kənar çərçivələri avtomatik kəsir (yalnız 2+ tərəfdə zolaq olanda).
  - Sınaq nəticəsi: bu qaydalarla FLUX Klein-də kadr başına 3–4 namizəddən ən azı biri ~75–85% hallarda təmiz çıxır; qalanlar ikinci raundda düzəlir və ya kadr əvəz olunur.
- **Model seçimi (sınaqdan keçib):** Qwen-Image (H100, 30 addım) sınandı — 24 şəkildən 23-ü qüsurlu çıxdı (iki sükan, çərçivə), Klein-dən yaxşı DEYİL və bahadır → işlətmə. Əsas model FLUX.2 Klein 4B (Modal L4, ucuz) + yuxarıdakı kadr dizaynı + namizəd seçimi.
- **YOXLAMA TAM ÖLÇÜDƏ VƏ MÜSTƏQİL (məcburi):** videonu hazırlayan özü-özünü yoxlamır. Agent alətilə 3 ayrı **yoxlayıcı agent** işə sal (şəkilləri bölüşdür); hər biri hər şəkli/namizədi Read ilə **tam ölçüdə** açır (kontakt vərəqi YOX) və JSON qaytarır: {name, verdict OK/BAD, issue}. Yoxlayıcıya öz fikrini vermə, yalnız meyarları ver: hər insanda bir baş, iki əl, iki ayaq, üz pozulmayıb; bədən maşına/divara/başqa adama qarışmayıb; sürücü sükan arxasında; düzgün təkər sayı, qırıq/əriyən təkər yox; hibrid maşın yox; ikiqat günəş yox; görünən mənasız yazı yox; çərçivə yox; hərəkətdəki maşında sürücü var. "Adi izləyici bir neçə saniyədə görərsə — BAD."
- **Şübhəli kadr videoya düşmür:** BAD şəkil üçün digər namizəd seçilir; hamısı BAD-dırsa prompt sadələşdirilib yenidən 3 namizəd; yenə alınmasa həmin kadr təmiz başqa şəkillə (və ya təmiz şəklin başqa hissəsinə yaxınlaşma ilə) əvəz olunur. Canlı kliplər (Wan/LTX) də eyni yoxlayıcıdan keçir (hər klipdən 6–8 kadr tam ölçüdə).
- **Hazır videonun yekun yoxlaması da müstəqil agentlə:** hər səhnənin ilk/orta/son kadrı + hər 2 saniyədən bir kadr, ən azı 640px enində (kiçik 192–320px vərəq YOX). Tapılan hər problem düzəldilir, yenidən render, yenidən yoxlama. Yalnız "0 problem" hesabatından sonra yükləmə.
- Uzun çıxışları kəs (`| tail`), render/şəkil gözləyəndə `sleep` ilə uzun fasilələr ver — limitə qənaəti burada et, yoxlamada YOX.

## Keyfiyyət qaydaları (2026-12-04, istifadəçi rəyi — hər iki kanal)
- **Atlar/heyvanlar olan kadrlarda 3D parallax YOX** (istifadəçinin rəyi 2026-12-04): 3D zamanı atın başı/üzü irəli-geri "gedib-gəlir". Bu kadrlarda yalnız sadə zoom/pan (`par.render(..., flat=True)`; `render_imgs.py` promptda at/heyvan sözü görəndə özü seçir). **Maşınlarda və insanlarda 3D QALIR** — yaxşı görünür.
- **3D YOXLAMASI MƏCBURİ (istifadəçi dəfələrlə tapşırıb, pozulub):** render-dən sonra `python3 qa3d.py` (şablonda) işlət və bütün `qa3d/sheet_*.jpg` vərəqlərinə bax — HƏR 3D klipin ilk, orta və son kadrını yan-yana vərəqdə müqayisə et — üz/baş, əllər, ayaqlar, təkərlər, günəş forma dəyişirsə (gedib-gəlir, uzanır, ikiləşir) həmin klipi `flat=True` ilə yenidən render et və ya şəkli dəyiş. Belə klip YÜKLƏNMİR. 12 dəqiqədə 1–2 pis yer də qəbul olunmur.
- **Şəkil yoxlaması (render-dən əvvəl, məcburi):** hər illüstrasiyanı ən azı 640 px eni ilə aç. İkiqat günəş/ay, iki radiator barmaqlığı, simmetrik olmayan/artıq fara, qarışıq ayaq/əl, əlavə barmaq, qırıq təkər, yarımçıq maşın, mənasız yazı/emblem, kənarda ağ/qara çərçivə zolağı varsa — şəkli yenidən yarat. Nümunə: Stalin videosunun son kadrı (ikiqat günəş + yan zolaqlar + ikiqat barmaqlıqlı yük maşını) — belə kadr kanala düşüb, bir daha olmamalıdır. Sual: "adi tamaşaçı bunu qəribə görərmi?" — bəli olarsa, şəkil getmir.
- **Anatomiya yoxlaması:** at/heyvan kadrlarında ayaq sayı və formasını tam ölçüdə yoxla (4 ayaq, ayrı-ayrı, düzgün oynaqlar; qoşqu at ilə arabanı düzgün birləşdirir). FLUX Klein atlarda tez səhv edir: prompt-a "side view, four clearly separated legs, correct horse anatomy" yaz; yenə səhvdirsə yeni seed və ya atı uzaq plana keçir. Səhv at kadrı videoya düşmür.
- **Epizoda uyğun dəqiq səs dizaynı (istifadəçinin tələbi):** hər kadr üçün (o cümlədən hər canlı klip üçün mütləq) ayrıca səs siyahısı (shots-da `sfx`): məs. palçıqda at → nal + palçıq şapıltısı + su çırpılışı + təkər cırıltısı + yağış; yük maşını gölməçədən → mühərrik + su sıçrayışı; qar → külək + qar xırçıltısı; külək əsən kadr → külək uğultusu; qapı açılır → qapı cırıltısı; döyüş səhnəsi → uzaq top atəşi, pulemyot, partlayış fonu (müharibə aurası). Freesound API (CC0/CC-BY, açar yaddaşda) ilə tap, kadrın başlanğıcına/hərəkət anına dəqiq oturt, fade in/out, 1–4 qat. Səs ümumi səslənmə ilə yox, kadrda görünən hadisə ilə uyğun olmalıdır. CC-BY səslərin müəllifini description-a yaz.
- **Effekt səslərinin səviyyəsi (istifadəçi təsdiqləyib 2026-12-04):** hərəkət səsləri (nal/yeriş, araba, təkər, mühərrik) diktordan aydın aşağı olmalıdır — diktor ×2.0 (≈ −13 dB), hərəkət ≈ −33 dB, detal (palçıq, su, fınxırma) ≈ −29 dB, fon (yağış, külək, döyüş atmosferi) ≈ −30 dB, zərbə (partlayış, güllə) ≈ −20 dB. Gücü əl ilə təxmin etmə: şablondakı `sfxmix.py` (`gain(fayl, 'hereket'|'detal'|'fon'|'zerbe')`) hər effektin real səviyyəsini ölçüb düzgün `volume` verir. Musiqi: 0.35, ilk 1.5 san fade-in; diktor + BÜTÜN effektlərin cəmi açar kimi (`volume=3`) musiqini alçaldır — `sidechaincompress=threshold=0.015:ratio=10:attack=10:release=500`; hərəkət/hadisə səsləri gələndə musiqi geri çəkilir, onlar aydın eşidilir (istifadəçi təsdiqi: At_palciq_ses_numune_3). Sonda alimiter 0.95.
- **Hərəkət səsləri YALNIZ canlı (Modal) kliplərdə (istifadəçi qaydası 2026-12-04):** nal/yeriş, addım, təkər, araba, mühərrik, palçıq şapıltısı, su sıçrayışı, fınxırma kimi hadisə səsləri yalnız ekranda həqiqətən hərəkət olan saniyələrdə (Wan/LTX klipi) səslənir; klip bitəndə 0.5 san fade-out. Hərəkətsiz şəkil, 3D parallax və sadə zoom kadrlarında bu səslər OLMUR — orada yalnız fon (yağış, külək, uzaq döyüş atmosferi), diktor və musiqi. Nümunə: At_palciq_ses_numune_4.
- **Döyüş səhnələri — səs və görüntü bir yerdə (istifadəçi tələbi 4 dek 2026):** partlayış, top atəşi, bomba, güllə olan kadrlarda kamera **zərbə anında silkələnir** — `par.render(..., hits=[san, ...])` (zərbə anında silkələnmə, 0.6 san-da sönür; `shake` gücü, standart 9). Eyni anlara `zerbe` səviyyəli partlayış/top səsi (`sfxmix.py`) qoyulur, fonda uzaq döyüş atmosferi; musiqi həmin anda geri çəkilir. Silkələnmə səssiz, səs silkələnməsiz OLMAZ. Hər döyüş kadrında 1–3 zərbə, aralarında ≥1 san. Canlı (Modal) döyüş klipində də zərbə səsi klipdəki partlayış/alov anına oturdulur. Sakit səhnələrdə (zavod, ev, yol) silkələnmə yoxdur.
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

## Şəkil vaxt planı (KÖHNƏ — yuxarıdakı "Növbə və keyfiyyət yoxlaması" bölməsi bundan üstündür; Modal əsas mənbədir, GitHub imagegen ehtiyatdır)
- GitHub `imagegen` 20 job ilə ~100 şəkili ~70–75 dəqiqəyə çıxarır (ölçülüb: 57 şəkil ~40 dəq). Ona görə **jobs=20** işlət və run-ı vaxtından əvvəl LƏĞV ETMƏ.
- Frontline Days: 23:00 başla → promptları ~23:15-ə yaz və dərhal dispatch et → şəkillər ~00:30-a hazır. Ehtiyata (Pollinations/Cloudflare) yalnız **00:50**-də hələ bitməyən job-lar üçün keç. Run 01:00-dan gec qalmasın (02:00-da Old Road Stories-in 20 job-u başlayır; GitHub eyni anda ən çox 20 job işlədir).
- Pollinations balansı az qalıb (~$0.36 ≈ 70 şəkil, yenilənmir) — əsas mənbə GitHub-dur; Cloudflare gündə ~90 şəkil (Bakı 04:00-da yenilənir).
- Şəkil sayı 90–100: vaxta sığır. Ehtiyat mənbələr də bitərsə, eyni şəklin fərqli hissəsinə yaxınlaşma ilə 80-ə qədər azaltmaq olar, amma kadr 7 saniyədən uzun dəyişməz qalmasın.

## Limit bitəndə davam (2026-12-04, istifadəçi qaydası)
Claude limiti iş ortasında bitərsə sessiya dayanır və özü davam edə bilmir. Ona görə:
- **Hər addımdan sonra yadda saxla:** layihə qovluğunda `STATE.md` saxla — hər addım bitən kimi `[x]` qeyd et və DƏRHAL commit + push et. Addımlar: 1 mövzu+araşdırma · 2 ssenari · 3 promptlar · 4 şəkillər (Modal) · 5 yoxlayıcı seçimi (`picks.json`) · 6 səs · 7 canlı kliplər · 8 render · 9 yekun yoxlama · 10 video+thumbnail repoda · 11 yükləmə planlandı/edildi. Ara nəticələri (ssenari, promptlar, picks, səs faylının siyahısı, yoxlama hesabatları) də commit et ki, yeni sessiya onları təkrar etməsin.
- `STATE.md`-nin başında: kanal, mövzu, layihə qovluğu, yükləmə vaxtı (12:02/12:03), Windsor hesabı.
- **Ürək döyüntüsü:** uzun gözləmələrdə (şəkil/klip/render) də ən azı **30 dəqiqədə bir** STATE.md-ni yenilə və push et — bərpa tapşırığı STATE.md 75 dəqiqədən köhnə olanda sessiyanın dayandığını qəbul edir.
- **Bərpa tapşırığı** ("Gecə videosu — davam") hər gün Bakı 00:37–13:37 arası hər saat işləyir (saatlıq limit sıfırlanan kimi davam etmək üçün): yarımçıq `STATE.md` tapsa, son `[x]`-dən sonrakı addımdan davam edir; video hazırdırsa və 12:00-dan sonradırsa, kanalda yoxlayıb yükləyir. Görüləcək iş yoxdursa dərhal bitir.
- Yeni gecə videosu başlayanda əvvəlki layihədə yarımçıq `STATE.md` varsa — əvvəl ONU bitir (yükləməsi qalıbsa yüklə), sonra yenisinə keç.

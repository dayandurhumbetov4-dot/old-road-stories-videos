# Götür-Qoy musiqi kitabxanası

Videolar üçün hazır fon musiqiləri. Yeni musiqi axtarılmır, həmişə buradan götürülür.

## İş qaydası
1. Video musiqisiz hazırlanır.
2. Mövzuya uyğun 3–4 trek seçilir və nömrəli nümunə göndərilir:
   `python3 musiqi.py numune G1,G2,A4,D1 numune.mp4 --ses VIDEO.mp4`
3. Kanal sahibi kodu deyir (məsələn "G2"). Təsdiqsiz musiqi qoyulmur.
4. `python3 musiqi.py elave VIDEO.mp4 G2 HAZIR.mp4`
5. Əmrin sonda çap etdiyi istinad sətri videonun təsvirinə yazılır (lisenziya bunu tələb edir).

**Standart qayda, hər dəfə soruşulmur: diktor 200%, musiqi standartdan bir diş aşağı** (`bir_dis_asagi`, alətin susmaya görə səviyyəsi). Musiqi diktorun izahına heç vaxt mane olmamalıdır. Diktor 200%: hazır videoda artıq 200%-dirsə heç nə yazılmır, deyilsə `--diktor 200`.

## Bütün musiqilərin nümunəsi
Dinləmə səhifəsi (kanal sahibinin Claude hesabında sabitlənib): https://claude.ai/artifact/EZ5TJRGjLA4m5n5Vf5RMFc
`Musiqi_kitabxanasi_numuneler.mp4` yalnız ilk 30 treki göstərir.

## Üslublar
G Sakit gərginlik · A Araşdırma · X Xəbər · D Dramatik xəbər · U Ümidverici · R Ritmli · K Kədərli · M Məzəli · H Həcc və Ümrə turları · N Dini izah (musiqisiz)

Tam siyahı: `python3 musiqi.py siyahi` və ya `kataloq.json`.

## Yalnız bu qovluğu endirmək
```
git clone --depth 1 --filter=blob:none --sparse https://github.com/dayandurhumbetov4-dot/old-road-stories-videos r && cd r && git sparse-checkout set musiqi
```

## Yeni trek əlavə etmək
MP3 `trek/` qovluğuna qoyulur, `kataloq.json`-a eyni quruluşda sətir əlavə olunur (kod, uslub, ad, fayl, uzunluq, basla, bpm, qeyd, istinad).

## Dini mövzular
Dini videoda yalnız **N** kodları təklif olunur: təbiət səsləri, musiqi aləti yoxdur. Quran ayəsi oxunan yerdə fon səsi qoyulmur, tam sakitlik olur.

## Həcc və ümrə turu reklamları
**H** kodları təklif olunur. Kanal sahibinin şərti: **gitara və piano olmaz, fon ərəb ruhlu olsun, parçalar bir-birinə oxşamasın (o, ilk 3 saniyəyə qulaq asır), şablon kimi görünməsin.** H1–H4 ərəb alətləri (ney, kaman, kaman+dəf, orkestr), H5–H9 yalnız təbiət. Ayə, azan, təlbiyə səslənəndə fon kəsilir.

## Yeni fon yaratmaq
1. `yarat/modal_musiqi.py` (ACE-Step 1.5, MIT; axın `musiqi_modal.yml`, pulsuz Modal limiti). Təsvirdə yalnız istənən alətləri yaz: "no guitar" yazmaq gitaranı artırır.
2. `yarat/modal_ayir.py` (Demucs; axın `musiqi_ayir.yml`): gitara payını faizlə ölçür və o qatı kəsir.
3. `yarat/dinle.py`, `yarat/dinle_qrup.py`: Gemini səsə qulaq asır (gitara, kilsə xoru, rəqs havası, ərəb ruhu, ilk 3 saniyələrin müqayisəsi). Ən azı iki model təsdiqləməyən səs kitabxanaya düşmür. Pulsuz limit model başına gündə təxminən 20 sorğudur.

## Trek seçim qaydası
Yalnız CC BY və ya CC0. CC BY-NC, CC BY-ND, BY-SA və adi müəllif hüququ olan mahnılar əlavə edilmir: adı yazmaq onlara icazə vermir. Oxunan səs, danışıq, kəskin zərbə və səs sıçrayışı olan treklər götürülmür.

## Lisenziya
Hər trekin müəllifi, mənbəyi, lisenziyası və hazır istinad sətri `kataloq.json`-dadır. Müəlliflər: Kevin MacLeod, Chris Zabriskie, Scott Buckley, Lee Rosevere, Jason Shaw (Audionautix), Broke For Free, FreePD; təbiət səsləri: radio aporee səsyazanları və USC Cinema arxivi (archive.org). Lisenziyalar: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), [CC0](https://creativecommons.org/publicdomain/zero/1.0/). Dəyişiklik: mono edilib, səs səviyyəsi bərabərləşdirilib, uzun treklər 4:30-da kəsilib.
`numune_ses.mp3` kanalın öz diktor səsidir, yalnız nümunə üçündür.

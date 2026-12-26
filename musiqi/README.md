# Götür-Qoy musiqi kitabxanası

Videolar üçün hazır fon musiqiləri. Yeni musiqi axtarılmır, həmişə buradan götürülür.

## İş qaydası
1. Video musiqisiz hazırlanır.
2. Mövzuya uyğun 3–4 trek seçilir və nömrəli nümunə göndərilir:
   `python3 musiqi.py numune G1,G2,A4,D1 numune.mp4 --ses VIDEO.mp4`
3. Kanal sahibi kodu deyir (məsələn "G2"). Təsdiqsiz musiqi qoyulmur.
4. `python3 musiqi.py elave VIDEO.mp4 G2 HAZIR.mp4 --seviyye standart`
5. Əmrin sonda çap etdiyi istinad sətri videonun təsvirinə yazılır (lisenziya bunu tələb edir).

"Standartdan bir diş aşağı" = `--seviyye bir_dis_asagi`. Diktor 200%: hazır videoda artıq 200%-dirsə heç nə yazılmır, deyilsə `--diktor 200`.

## Bütün musiqilərin nümunəsi
`Musiqi_kitabxanasi_numuneler.mp4` (5:39): 30 trek kodları ilə. Kanal sahibi kodu bu videoya baxıb seçir; yeni trek əlavə olunanda video yenidən yaradılır.

## Üslublar
G Sakit gərginlik · A Araşdırma · X Xəbər · D Dramatik xəbər · U Ümidverici · R Ritmli · K Kədərli

Tam siyahı: `python3 musiqi.py siyahi` və ya `kataloq.json`.

## Yalnız bu qovluğu endirmək
```
git clone --depth 1 --filter=blob:none --sparse https://github.com/dayandurhumbetov4-dot/old-road-stories-videos r && cd r && git sparse-checkout set musiqi
```

## Yeni trek əlavə etmək
MP3 `trek/` qovluğuna qoyulur, `kataloq.json`-a eyni quruluşda sətir əlavə olunur (kod, uslub, ad, fayl, uzunluq, basla, bpm, qeyd, istinad).

## Lisenziya
Bütün treklər: Kevin MacLeod (incompetech.com), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Dəyişiklik: mono edilib, səs səviyyəsi bərabərləşdirilib, uzun treklər 4:30-da kəsilib. Ticarət məqsədli videoda da işlətmək olar, müəllifin adı yazılmalıdır.
`numune_ses.mp3` kanalın öz diktor səsidir, yalnız nümunə üçündür.

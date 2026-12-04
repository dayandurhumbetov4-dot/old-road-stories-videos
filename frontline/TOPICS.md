# Frontline Days — mövzu növbəsi (WW2 döyüşləri, animasiyalı xəritədə gün-gün)

Gecə tapşırığı ilk `[ ]` mövzunu götürür; yükləndikdən sonra `[x]` + tarix + link yazıb commit edir.
Siyahı bitəndə vidIQ outliers / WebSearch ilə "Day by Day" formatında yeni döyüşlər əlavə et.

- [x] Operation Bagration, Day by Day (1944) — 2026-12-04 — istifadəçi özü yükləyib
- [ ] The Battle of Kursk, Day by Day (1943)
- [ ] The Fall of France, Day by Day (1940)
- [ ] The Battle of Moscow, Day by Day (1941–1942)
- [ ] The Battle of Berlin, Day by Day (1945)
- [ ] Operation Market Garden, Day by Day (1944)
- [ ] The Battle of El Alamein, Day by Day (1942)
- [ ] The Battle of Okinawa, Day by Day (1945)
- [ ] The Battle of Midway, Hour by Hour (1942)
- [ ] The Battle of Britain, Day by Day (1940)
- [ ] The Siege of Leningrad, Month by Month (1941–1944)
- [ ] Iwo Jima, Day by Day (1945)

## Qənaət rejimi (Claude limiti — hər gecə 2 video sığmalıdır)
- Kodu sıfırdan yazma: `projects/stalin-studebaker/` şablonunu kopyala, yalnız `script.txt` və `shots.py`-ni yenilə.
- Şəkil yoxlaması: hər şəkli ayrıca açma — 4×4 kontakt vərəqləri (`ffmpeg ... tile=4x4`, hər kadr ~320px) ilə bax; yalnız şübhəli kadrı tam ölçüdə aç. Hazır videonu da 3–4 kontakt vərəqi ilə yoxla. Sıfır pis kadr qaydası dəyişmir.
- Uzun çıxışları kəs (`| tail`), böyük faylları bütöv oxuma, eyni faylı təkrar oxuma.
- Render/şəkil gözləyəndə tez-tez yoxlama: `sleep` ilə uzun fasilələr ver.
- Ssenari və araşdırma: 3–5 axtarış kifayətdir.

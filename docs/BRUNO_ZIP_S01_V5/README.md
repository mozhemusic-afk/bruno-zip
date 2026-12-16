# BRUNO & ZIP · S1 "SPİRAL" · V5 Üretim Paketleri (E04–E10)

**Statü:** PROPOSED (kullanıcı onayı bekliyor). İstek: 16.12.2026.

V5 yeni bir senaryo sürümü değildir. Senaryolar V4'teki gibi kalır (`../BRUNO_ZIP_S01_V4/`, CANON). V5'te yalnız HappyWan üretim paketleri yeni standarda göre yeniden yazıldı: [Sinematik Kamera Akışı](../BRUNO_ZIP_CANON/06_Cinematic_Camera_Flow.md).

V4 paketleri silinmedi veya değiştirilmedi.

## V4 paketine göre ne değişti?

| Konu | V4 | V5 |
|---|---|---|
| Plan sayısı | Partta 3 sahne, sahne içinde kamera sabit | Partta 7–10 plan; her 10 sn'lik sahne 2–4 plan |
| Prompt biçimi | STYLE, STORY, CAST, 3 SCENE satırı, AUDIO, RULES | 15 başlık: Scene ID, Duration, Visual Style, Character Consistency, Environment, Story Action, Cinematic Camera Flow, Facial Expressions, Body Language, Comedy Timing, Animation Physics, Lighting, Sound Design, Continuity, Negative Prompt (+ kamera kuralları bloğu) |
| CapCut | Bölüm sonunda tek liste | Her partın altında ayrı not (16. başlık) + bölüm geneli liste |
| Müzik | Prompt'ta orkestral müzik | Prompt'ta yalnız ses efektleri; müzik CapCut notunda |
| Kamera temposu | Yok | Her paketin C bölümünde part part plan dizisi (§5 tablosu) |
| Yedek plan | Yok | Her partta "tutarlılık bozulursa sahne başına 2 plan" önerisi |

## Paketler

| Bölüm | Paket | Senaryo (V4) |
|---|---|---|
| E04 Minik Misafir | [V5](PAKETLER/S01E04_MINIK_MISAFIR_Uretim_Paketi_V5.md) | [V4](../BRUNO_ZIP_S01_V4/S01E04_MINIK_MISAFIR_Senaryo_V4.md) |
| E05 Tertip Robotu | [V5](PAKETLER/S01E05_TERTIP_ROBOTU_Uretim_Paketi_V5.md) | [V4](../BRUNO_ZIP_S01_V4/S01E05_TERTIP_ROBOTU_Senaryo_V4.md) |
| E06 Mıknatıs Günü | [V5](PAKETLER/S01E06_MIKNATIS_GUNU_Uretim_Paketi_V5.md) | [V4](../BRUNO_ZIP_S01_V4/S01E06_MIKNATIS_GUNU_Senaryo_V4.md) |
| E07 Lagün Kahramanı | [V5](PAKETLER/S01E07_LAGUN_KAHRAMANI_Uretim_Paketi_V5.md) | [V4](../BRUNO_ZIP_S01_V4/S01E07_LAGUN_KAHRAMANI_Senaryo_V4.md) |
| E08 Duraklat | [V5](PAKETLER/S01E08_DURAKLAT_Uretim_Paketi_V5.md) | [V4](../BRUNO_ZIP_S01_V4/S01E08_DURAKLAT_Senaryo_V4.md) |
| E09 Gece Hayaleti | [V5](PAKETLER/S01E09_GECE_HAYALETI_Uretim_Paketi_V5.md) | [V4](../BRUNO_ZIP_S01_V4/S01E09_GECE_HAYALETI_Senaryo_V4.md) |
| E10 Spiral | [V5](PAKETLER/S01E10_SPIRAL_Uretim_Paketi_V5.md) | [V4](../BRUNO_ZIP_S01_V4/S01E10_SPIRAL_Senaryo_V4.md) |

## Bilinen riskler

- **Prompt uzunluğu:** V5 prompt'ları yaklaşık 7.800–8.500 karakter; V4'tekiler 3.500 civarındaydı. HappyWan metni kesiyorsa önce STORY ACTION altındaki S1–S3 satırlarını çıkar (aynı olaylar kamera akışında da var), sonra FACIAL EXPRESSIONS ve BODY LANGUAGE başlıklarını kısalt. Kamera akışı ve kurallar bloğu kalmalı.
- **Kesme sayısı:** Partta 7–10 kesme HappyWan'da karakter tutarlılığını zorlayabilir. İlk testi bir partla yap. Bozulursa o partın CapCut notundaki 2 planlık yedeğe geç.
- **Plan seçimi:** Kamera planları üreticide kurallarla seçildi: olay fiillerine, V4 kadrajına ve partın tempo karakterine bakarak. Beğenmediğin planı söylemen yeterli, düzeltip paketi yeniden üretirim.
- **Henüz HappyWan'da üretim testi yapılmadı.**

## Yeniden üretmek

```bash
python3 tools/bruno_zip_builder/v5/s5pkg.py tools/bruno_zip_builder/v4/eps/e*.py
```

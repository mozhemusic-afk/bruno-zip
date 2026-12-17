# BRUNO & ZIP

MOZHE STUDIO'nun diyalogsuz, aile dostu 3D animasyon serisi: nazik dev goril **Bruno** ve minik mucit rakun **Zip**.

Üretim hattı: ChatGPT görselleri → HappyWan (30 sn part = 3 sahne × 10 sn, 1080p, 16:9) → CapCut.

Bu belgeler ilk olarak `mozhemusic-afk/aztec-404` deposunda geliştirildi ve buraya taşındı.

## Nereden başlamalı?

| Ne yapacaksın? | Önce bunu oku |
|---|---|
| Herhangi bir yaratıcı, senaryo veya üretim işi | [Master System Prompt V5](docs/BRUNO_ZIP_MASTER_SYSTEM_PROMPT_V5.md) (bağlayıcı, CANON) |
| Karakter, gag, süreklilik veya icat kontrolü | [Canon seti](docs/BRUNO_ZIP_CANON/00_README_Canon_Yonetimi.md) |
| Üretim prompt'u yazmak (kamera akışı, format) | [Cinematic Camera Flow](docs/BRUNO_ZIP_CANON/06_Cinematic_Camera_Flow.md) |
| E04–E10 üretimi | Senaryo: [S01 V4](docs/BRUNO_ZIP_S01_V4/README.md) · Paket: [S01 V5](docs/BRUNO_ZIP_S01_V5/README.md) (yeni kamera formatı, onay bekliyor) veya V4 `PAKETLER/` |
| Bağımsız ve özel bölümler | [Universe](docs/BRUNO_ZIP_UNIVERSE/README.md) · Yeni 10 senaryo: [Universe Senaryolar V1](docs/BRUNO_ZIP_UNIVERSE/SENARYOLAR_V1/README.md) (onay bekliyor) |
| Tanıtım Shorts (45 sn, dikey) | [Pankek Yolculuğu](docs/BRUNO_ZIP_SERI/TANITIM/PROMO_Shorts_45sn_Pankek_Yolculugu_V1.md) (onay bekliyor) |
| Sezon 2 taslağı | [S02 V1 sezon planı](docs/BRUNO_ZIP_S02_V1/00_Sezon_2_Plani.md) (öneri, onay bekliyor) |
| Üretim paketini senaryodan yeniden üretmek | [Paket üreticisi](tools/bruno_zip_builder/README.md) |

## Klasör yapısı

```
CLAUDE.md                          Claude için proje kuralları
docs/
  BRUNO_ZIP_MASTER_SYSTEM_PROMPT_V5.md   Bağlayıcı master sistem (CANON)
  BRUNO_ZIP_CANON/                 Canon seti (bible'lar)
  BRUNO_ZIP_SERI/                  Seri geneli temel belgeler (Seri Kitabı, Sanat Yönetimi)
  BRUNO_ZIP_S01_V1/                Sezon 1 V1.0 (90 sn bölümler, arşiv)
    PAKETLER/
  BRUNO_ZIP_S01_V2/                Sezon 1 V2.0 (E01–E03 yayımlanan sürüm)
    PAKETLER/
  BRUNO_ZIP_S01_V3/                Sezon 1 V3 (4–5 dk bölümler; E04–E10 için arşiv)
    PAKETLER/
  BRUNO_ZIP_S01_V4/                Sezon 1 V4 (E04–E10 güncel, CANON)
    PAKETLER/
  BRUNO_ZIP_S01_V5/                Sezon 1 V5 üretim paketleri (E04–E10, Sinematik Kamera Akışı; onay bekliyor)
    PAKETLER/
  BRUNO_ZIP_S02_V1/                Sezon 2 "VOLKAN" plan ve senaryo taslağı (öneri)
  BRUNO_ZIP_UNIVERSE/              Evren belgeleri (K–O) ve bağımsız bölümler
    PAKETLER/
    SENARYOLAR_V1/                 10 yeni bağımsız bölüm senaryosu (öneri)
tools/
  bruno_zip_builder/               Senaryodan HappyWan üretim paketi üreten betikler (V3, V4, V5)
```

Kural: Her sürüm kendi klasöründe durur ve eski sürümler silinmez. Yeni bir revizyon yeni bir klasör (`..._V5/` gibi) olarak açılır. Bölüm üretim paketleri her zaman ilgili sürümün `PAKETLER/` alt klasörüne konur.

## Sürüm durumu (Sezon 1 "SPİRAL")

| Bölüm | Güncel sürüm | Senaryo | Üretim paketi |
|---|---|---|---|
| E01 Pankek Protokolü | V2 (yayımlandı) | [V2 E01–E05](docs/BRUNO_ZIP_S01_V2/02_Senaryo_E01-E05.md) | [V2](docs/BRUNO_ZIP_S01_V2/PAKETLER/S01E01_PANKEK_PROTOKOLU_Uretim_Paketi_V2.md) |
| E02 Buz Gibi Ada | V2 (yayımlandı) | [V2 E01–E05](docs/BRUNO_ZIP_S01_V2/02_Senaryo_E01-E05.md) | [V2](docs/BRUNO_ZIP_S01_V2/PAKETLER/S01E02_BUZ_GIBI_ADA_Uretim_Paketi_V2.md) |
| E03 Sessizlik Makinesi | V2 (yayımlandı) | [V2 E01–E05](docs/BRUNO_ZIP_S01_V2/02_Senaryo_E01-E05.md) | [V2](docs/BRUNO_ZIP_S01_V2/PAKETLER/S01E03_SESSIZLIK_MAKINESI_Uretim_Paketi_V2.md) |
| E04 Minik Misafir | V4 (CANON) | [V4](docs/BRUNO_ZIP_S01_V4/S01E04_MINIK_MISAFIR_Senaryo_V4.md) | [V4](docs/BRUNO_ZIP_S01_V4/PAKETLER/S01E04_MINIK_MISAFIR_Uretim_Paketi_V4.md) |
| E05 Tertip Robotu | V4 (CANON) | [V4](docs/BRUNO_ZIP_S01_V4/S01E05_TERTIP_ROBOTU_Senaryo_V4.md) | [V4](docs/BRUNO_ZIP_S01_V4/PAKETLER/S01E05_TERTIP_ROBOTU_Uretim_Paketi_V4.md) |
| E06 Mıknatıs Günü | V4 (CANON) | [V4](docs/BRUNO_ZIP_S01_V4/S01E06_MIKNATIS_GUNU_Senaryo_V4.md) | [V4](docs/BRUNO_ZIP_S01_V4/PAKETLER/S01E06_MIKNATIS_GUNU_Uretim_Paketi_V4.md) |
| E07 Lagün Kahramanı | V4 (CANON) | [V4](docs/BRUNO_ZIP_S01_V4/S01E07_LAGUN_KAHRAMANI_Senaryo_V4.md) | [V4](docs/BRUNO_ZIP_S01_V4/PAKETLER/S01E07_LAGUN_KAHRAMANI_Uretim_Paketi_V4.md) |
| E08 Duraklat | V4 (CANON) | [V4](docs/BRUNO_ZIP_S01_V4/S01E08_DURAKLAT_Senaryo_V4.md) | [V4](docs/BRUNO_ZIP_S01_V4/PAKETLER/S01E08_DURAKLAT_Uretim_Paketi_V4.md) |
| E09 Gece Hayaleti | V4 (CANON) | [V4](docs/BRUNO_ZIP_S01_V4/S01E09_GECE_HAYALETI_Senaryo_V4.md) | [V4](docs/BRUNO_ZIP_S01_V4/PAKETLER/S01E09_GECE_HAYALETI_Uretim_Paketi_V4.md) |
| E10 Spiral | V4 (CANON) | [V4](docs/BRUNO_ZIP_S01_V4/S01E10_SPIRAL_Senaryo_V4.md) | [V4](docs/BRUNO_ZIP_S01_V4/PAKETLER/S01E10_SPIRAL_Uretim_Paketi_V4.md) |

E01–E03'ün uzun (4–5 dk) hâlleri V3 senaryosunda durur: [V3 E01–E05](docs/BRUNO_ZIP_S01_V3/01_Senaryo_E01-E05_V3.md).

## Tam indeks

### Bağlayıcı belge

- [BRUNO_ZIP_MASTER_SYSTEM_PROMPT_V5.md](docs/BRUNO_ZIP_MASTER_SYSTEM_PROMPT_V5.md): Global Animation Studio master sistem prompt'u V5.0. Bütün yaratıcı ve üretim işlerinde geçerli.

### Canon seti · `docs/BRUNO_ZIP_CANON/`

- [00_README_Canon_Yonetimi.md](docs/BRUNO_ZIP_CANON/00_README_Canon_Yonetimi.md): canon yönetimi, kaynak hiyerarşisi, çelişki kararları
- [01_Character_Bible.md](docs/BRUNO_ZIP_CANON/01_Character_Bible.md): karakterler (V5 §10)
- [02_Running_Gag_Registry.md](docs/BRUNO_ZIP_CANON/02_Running_Gag_Registry.md): running gag kaydı (V5 §16)
- [03_Continuity_Ledger_S01.md](docs/BRUNO_ZIP_CANON/03_Continuity_Ledger_S01.md): Sezon 1 süreklilik defteri (V5 §25)
- [04_Invention_Library.md](docs/BRUNO_ZIP_CANON/04_Invention_Library.md): icat kütüphanesi (V5 §09)
- [05_Episode_Library_S01.md](docs/BRUNO_ZIP_CANON/05_Episode_Library_S01.md): Sezon 1 bölüm kütüphanesi (V5 §27)
- [06_Cinematic_Camera_Flow.md](docs/BRUNO_ZIP_CANON/06_Cinematic_Camera_Flow.md): Sinematik Kamera Akışı, 30 sn'lik partların saniye saniye kamera planı ve 16 başlıklı üretim prompt'u formatı (yeni paketlerde zorunlu)

### Seri geneli · `docs/BRUNO_ZIP_SERI/`

- [BRUNO_ZIP_Seri_Kitabi.md](docs/BRUNO_ZIP_SERI/BRUNO_ZIP_Seri_Kitabi.md): Seri Kitabı (Series Bible) v1
- [BRUNO_ZIP_Sanat_Yonetimi.md](docs/BRUNO_ZIP_SERI/BRUNO_ZIP_Sanat_Yonetimi.md): STYLE LOCK, NEGATIVE, karakter kilitleri, dikey kırpma, HappyWan ayarları

### Sezon 1 V1.0 (arşiv) · `docs/BRUNO_ZIP_S01_V1/`

- [BRUNO_ZIP_S01_Mini_Seri_Senaryo.md](docs/BRUNO_ZIP_S01_V1/BRUNO_ZIP_S01_Mini_Seri_Senaryo.md): 10 × 90 sn mini seri senaryosu
- [BRUNO_ZIP_S01_Intro_Outro.md](docs/BRUNO_ZIP_S01_V1/BRUNO_ZIP_S01_Intro_Outro.md): intro ve outro prompt'ları (V2'de de geçerli)
- [PAKETLER/BRUNO_ZIP_S01E01_PANKEK_PROTOKOLU_Uretim_Paketi.md](docs/BRUNO_ZIP_S01_V1/PAKETLER/BRUNO_ZIP_S01E01_PANKEK_PROTOKOLU_Uretim_Paketi.md)
- [PAKETLER/BRUNO_ZIP_S01E02_BUZ_GIBI_ADA_Uretim_Paketi.md](docs/BRUNO_ZIP_S01_V1/PAKETLER/BRUNO_ZIP_S01E02_BUZ_GIBI_ADA_Uretim_Paketi.md)

### Sezon 1 V2.0 · `docs/BRUNO_ZIP_S01_V2/` ([README](docs/BRUNO_ZIP_S01_V2/README.md))

- [00_Audit_ve_Master_Plan.md](docs/BRUNO_ZIP_S01_V2/00_Audit_ve_Master_Plan.md): denetim, master plan, çeşitlilik matrisi, değişiklik kaydı
- [01_Spiral_Mechanics_Bible.md](docs/BRUNO_ZIP_S01_V2/01_Spiral_Mechanics_Bible.md): spiral mekaniği kuralları
- [02_Senaryo_E01-E05.md](docs/BRUNO_ZIP_S01_V2/02_Senaryo_E01-E05.md), [03_Senaryo_E06-E10.md](docs/BRUNO_ZIP_S01_V2/03_Senaryo_E06-E10.md): tam senaryo
- [04_Continuity_ve_Setup_Payoff.md](docs/BRUNO_ZIP_S01_V2/04_Continuity_ve_Setup_Payoff.md): süreklilik ve setup/payoff
- [05_Season_Film_Edit_Plan.md](docs/BRUNO_ZIP_S01_V2/05_Season_Film_Edit_Plan.md): sezon filmi kurgu planı
- [06_AI_Production_Feasibility.md](docs/BRUNO_ZIP_S01_V2/06_AI_Production_Feasibility.md): yapay zekâ üretim fizibilitesi
- `PAKETLER/`: E01–E10 V2 üretim paketleri ve [E01–E03 derleme YouTube paketi](docs/BRUNO_ZIP_S01_V2/PAKETLER/S01_E01-E03_Derleme_YouTube_Paketi.md)

### Sezon 1 V3 (E04–E10 için arşiv) · `docs/BRUNO_ZIP_S01_V3/` ([README](docs/BRUNO_ZIP_S01_V3/README.md))

- [00_V3_Revizyon_Plani.md](docs/BRUNO_ZIP_S01_V3/00_V3_Revizyon_Plani.md): yeni format, yeni karakterler, ada haritası
- [01_Senaryo_E01-E05_V3.md](docs/BRUNO_ZIP_S01_V3/01_Senaryo_E01-E05_V3.md), [02_Senaryo_E06-E10_V3.md](docs/BRUNO_ZIP_S01_V3/02_Senaryo_E06-E10_V3.md)
- [03_QC_Raporu_E04-E10_V3.md](docs/BRUNO_ZIP_S01_V3/03_QC_Raporu_E04-E10_V3.md): V4'e yol açan kalite denetimi
- `PAKETLER/`: E04–E10 V3 üretim paketleri

### Sezon 1 V4 (güncel, CANON) · `docs/BRUNO_ZIP_S01_V4/` ([README](docs/BRUNO_ZIP_S01_V4/README.md))

- E04–E10 senaryoları (`S01E0N_..._Senaryo_V4.md`) ve `PAKETLER/` altında üretim paketleri. Bağlantılar yukarıdaki sürüm tablosunda.


### Sezon 1 V5 üretim paketleri (onay bekliyor) · `docs/BRUNO_ZIP_S01_V5/` ([README](docs/BRUNO_ZIP_S01_V5/README.md))

- E04–E10 için `PAKETLER/` altında V4 senaryolarından, Sinematik Kamera Akışı formatında yeniden yazılmış HappyWan paketleri. Senaryo değişmedi.

### Universe · `docs/BRUNO_ZIP_UNIVERSE/` ([README](docs/BRUNO_ZIP_UNIVERSE/README.md))

- [K_Universe_Architecture.md](docs/BRUNO_ZIP_UNIVERSE/K_Universe_Architecture.md): evren mimarisi
- [L_Expanded_Episode_Library.md](docs/BRUNO_ZIP_UNIVERSE/L_Expanded_Episode_Library.md): 40 bölüm konsepti
- [M_Special_Episodes_Development.md](docs/BRUNO_ZIP_UNIVERSE/M_Special_Episodes_Development.md): özel bölüm geliştirme
- [N_Alternative_World_Style_Guide.md](docs/BRUNO_ZIP_UNIVERSE/N_Alternative_World_Style_Guide.md): alternatif dünya stil rehberi
- [O_Content_Release_Roadmap.md](docs/BRUNO_ZIP_UNIVERSE/O_Content_Release_Roadmap.md): yayın yol haritası
- `PAKETLER/`: Banana Heist, Block Island, Coconut Cup, Island Kart, Christmas in Paradise, Midnight Mayhem, Trick or Switch; Turbo Zip (V5 kamera formatı, onay bekliyor)
- [SENARYOLAR_V1/](docs/BRUNO_ZIP_UNIVERSE/SENARYOLAR_V1/README.md) (onay bekliyor): X04, X08, S08, G06, F02, D02, X06, S04, G03, F01 senaryoları

### Sezon 2 taslağı (öneri) · `docs/BRUNO_ZIP_S02_V1/`

- [00_Sezon_2_Plani.md](docs/BRUNO_ZIP_S02_V1/00_Sezon_2_Plani.md): "VOLKAN" sezon planı
- [01_Senaryo_E01-E05.md](docs/BRUNO_ZIP_S02_V1/01_Senaryo_E01-E05.md), [02_Senaryo_E06-E10.md](docs/BRUNO_ZIP_S02_V1/02_Senaryo_E06-E10.md): sahne sahne senaryolar

### Araçlar · `tools/bruno_zip_builder/` ([README](tools/bruno_zip_builder/README.md))

- `tools/bruno_zip_builder/v4/s4pkg.py` + `v4/eps/e04.py` … `e10.py`: V4 üretim paketlerini üretir
- `tools/bruno_zip_builder/v5/s5pkg.py`: V4 verisinden V5 paketlerini (Sinematik Kamera Akışı) üretir
- `tools/bruno_zip_builder/v3/s3pkg.py` + `v3/eps/e04.py` … `e10.py`: V3 üretim paketlerini üretir

Depo kökünden:

```bash
python3 tools/bruno_zip_builder/v4/s4pkg.py tools/bruno_zip_builder/v4/eps/e*.py
```

## Bağlantı kontrolü

Belgelerdeki göreli yollar (`../BRUNO_ZIP_CANON/` gibi) her zaman belgenin kendi klasörüne göredir. Bir dosya taşınırsa ona işaret eden bütün yollar aynı değişiklikte güncellenir.

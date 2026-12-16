# BRUNO & ZIP · Üretim paketi üreticisi

Senaryo dosyalarından HappyWan üretim paketlerini (`*_Uretim_Paketi_V3.md` / `*_V4.md`) üretir.

## Kullanım (depo kökünden)

V4 (güncel, CANON):
```bash
python3 tools/bruno_zip_builder/v4/s4pkg.py tools/bruno_zip_builder/v4/eps/e*.py
```

V5 (Sinematik Kamera Akışı; V4 bölüm verisini kullanır, çıktı `docs/BRUNO_ZIP_S01_V5/PAKETLER/`):
```bash
python3 tools/bruno_zip_builder/v5/s5pkg.py tools/bruno_zip_builder/v4/eps/e*.py
```

V3 (arşiv):
```bash
python3 tools/bruno_zip_builder/v3/s3pkg.py tools/bruno_zip_builder/v3/eps/e*.py
```

Çıktı: `docs/BRUNO_ZIP_S01_V4/PAKETLER/` (V3 için `docs/BRUNO_ZIP_S01_V3/PAKETLER/`). Var olan paketin üzerine yazar.

## Yapı

- `v3/s3pkg.py`: V3 senaryo biçimini okur; ortak stil, kural, ses ve karakter metinleri (`HEAD`, `RULES`, `AUDIO`, `cast()`) burada.
- `v3/eps/eNN.py`: Bölüm başına İngilizce sahne prompt'ları, mekân ve prop tanımları, CapCut notları, YouTube paketi.
- `v4/s4pkg.py`: V4 senaryolarını (V5 §30 biçimi) okur; V3'ün ortak metinlerini kullanır.
- `v4/eps/eNN.py`: Önce aynı bölümün V3 modülünü yükler, sonra değişen partları ve alanları yeniden tanımlar.
- `v5/s5pkg.py`: V4 verisini okur; her sahnenin vuruşlarından kamera planlarını kurallarla seçer (V4 kadrajı, olay fiilleri, partın tempo karakteri) ve 16 başlıklı formatı yazar. Plan kuralları `pick()` içinde, tempo tablosu `TEMPO` içinde.

## Kontroller

Üretici her prompt'ta şunları arar; biri bulunursa durur:
- ASCII dışı karakter (Türkçe harf dahil)
- Filtreye takılabilecek kelimeler
- Zaman efekti kelimeleri (bunlar CapCut'ta yapılır)
- Bilinç kaybı kelimeleri (V4 kuralı)
- Türkçe karakter adları

V4'te ayrıca her partın tam 3 sahneden oluştuğu ve part sayısının senaryoyla eşleştiği kontrol edilir.

# BRUNO & ZIP · SEZON 1 "SPİRAL" · V2.0 · YAPAY ZEKÂ ÜRETİM FİZİBİLİTE RAPORU

**Belge:** I · AI Production Feasibility Report
**Boru hattı:** ChatGPT görsel (karakter sayfaları, keyframe) → HappyWan (30 sn part, 1080p, 16:9, sert kesmeli çekimler, model müziği ve efektleri) → CapCut (kurgu, imza sesler, hız/ters efektleri, dikey kırpma)
**Dayanak:** Sanat Yönetimi §7 (dikey) ve §8 (HappyWan), EP01 ve EP02 üretim paketlerinde edinilen deneyim

---

## 1 · Özet

| Ölçüt | Değer |
|---|---|
| Toplam part (HappyWan üretimi) | **42** |
| Toplam çekim | **250** |
| Risk dağılımı (aşağıdaki tablolardan) | Düşük **156** · Orta **50** · Yüksek **44** |
| Tahmini üretim adedi (yeniden üretim payı ×1,5) | **~63 part** |
| Tahmini yedek tek çekim (6 sn) | **~55** (44 yüksek riskli çekimin tamamı + ortaların bir kısmı) |
| Ayrı 9:16 üretim gereken çekim `[9]` | **9** (E02 2.5 için KF10-V zaten hazır) |
| Yeni referans sayfası gereken prop / karakter | **14** (§3) |
| En riskli bölümler | E10 (10 yüksek), E07 (7), E04 (6) |

**Genel sonuç:** Sezon mevcut boru hattıyla üretilebilir. Riskin büyük kısmı üç alanda toplanır: su altı (E07, E10), ışık heykelleri (E10) ve ölçek dönüşümleri (E04 dev böcek, E06 kule). Bunların hepsi için aşağıda tekniğe dayalı bir yedek plan var. Hiçbir hikâye adımı tek bir "üretilmesi imkânsız" çekime bağlı değildir. Her yüksek riskli çekim bir insert, siluet, tepki çekimi ya da CapCut efektiyle anlatılabilir.

---

## 2 · Genel teknikler

### 2.1 Üretim tekniği sözlüğü

| Teknik | Ne zaman | Örnek |
|---|---|---|
| **Insert** | Küçük nesne, küçük eylem (rozet, düğme, halat) | E05 4.2, E07 4.2 |
| **Tepki çekimi** | Eylem üretilemiyorsa sonucu yüzde göster | E06 3.1, E10 2.5 |
| **Siluet** | Gece, şimşek, korku | E09 3.5 |
| **Örtme (occlusion)** | Dönüşüm anını bir nesnenin arkasında saklamak | E05 1.6 (çekmece), E04 2.1 (ışın parlaması) |
| **Ara kesme (cutaway)** | İki eylem arası zamanı atlamak | E02 1.6 → 2.1 |
| **POV** | Karakterin gördüğü şey | E07 1.6 (deniz kabuğu), E10 1.6 (ışık yolu) |
| **CapCut efekti** | Zaman, ses ve ışık efektleri modelden değil kurgudan | E08 geri sarma, E03 sessizlik, E09 nefes alan ışık |

### 2.2 CapCut'ta yapılacaklar (üretimde istenmez)

| Efekt | Bölüm / çekim | Yöntem |
|---|---|---|
| Ağır çekim | E01 3.5, 3.6, 4.4 | HappyWan normal hızda üretir; CapCut %50 hız + optik akış |
| Sessizlik | E03 hook, 2.2–2.6 | Model sesi tamamen kısılır; yalnız 2.5'teki **spiral çanı** eklenir |
| Duraklatma | E08 1.4, 1.6, 3.1, 3.2 | Model donmuş pozu üretir; gerekirse CapCut dondurulmuş kare |
| Geri sarma | E08 2.1, 4.4 | İleri eylem üretilir, CapCut'ta ters oynatılır (ses de ters) |
| Ağır çekim ve hızlı ileri sarma | E08 2.2, 2.3, 3.3 | CapCut hız eğrisi |
| Dalga ileri geri | E08 2.4 | Tek dalga klibi, CapCut'ta ileri-geri-ileri |
| Nefes alan ışık | E09 5.1 | Parlaklık anahtar kareleri (3 sn döngü) |
| Titrek müzik kutusu | E10 6.6, 7.5 | Ninni kaydına hafif perde dalgalanması (vibrato) |
| Su altı boğukluğu | E07, E10 6.3 | Alçak geçiren filtre |

### 2.3 Prompt kuralları (V2.0 eklemeleri)

1. **Bir çekim = bir baskın eylem + bir tepki.** İki eylemli çekimlerde (ör. E01 2.6) cümleler sıralı ve kısa yazılır; modele "then" ile sıra verilir.
2. **Süreler değişken:** Prompt'ta her çekim kendi aralığıyla yazılır, örneğin `SHOT 3 [11-16s]`. 6 sn şablonu yalnızca yedek klip içindir.
3. **Süreklilik satırı:** Her partın OVERALL bölümüne Belge E'nin ilgili satırı eklenir (Krank'ın kabuğu, Minik, tava duvarı, Zip köşesi, kavanoz sayısı).
4. **Volkan satırı:** Dış geniş çekimlerde `a faint dormant volcano on the far horizon, no smoke` (E04 4.6, E09 5.6 ve E10 7.6 hariç).
5. **Turkuaz kilidi:** `turquoise light only from the spiral parts` her partta tekrar edilir.
6. **Ses:** AUDIO kilidi aynen. `♪ STOP` olan çekimlerde prompt'a `music stops abruptly` yazılır.

---

## 3 · Gerekli yeni referans sayfaları

Mevcut: D0 ölçek, D1 Bruno, D2 Zip, D4 Krank ve martılar, D7 proplar, P02 dondurma makinesi (EP02 paketi), Gemi-Ev ortamı.

| # | Sayfa | Bölüm | İçerik | Öncelik |
|---|---|---|---|---|
| R1 | Tenis topu fırlatıcısı / pankek makinesi | E01, E08 | Dişlili ve dişlisiz; brandalı hâli | EP01 paketinde var; brandalı hâl eklenecek |
| R2 | Kırmızı acil kol | E02+ | Zip yapımı kol detayı | Düşük |
| R3 | Gramofon borusu + yastık kılıfı torba | E03 | Normal, şişmiş, patlamış | Orta |
| R4 | Büyüteç + uğur böceği | E04 | Normal böcek; **Bruno boyunda böcek (D0 ölçeğinde)**; sırtüstü poz | **Yüksek** |
| R5 | Temizlik robotu | E05 | Ön/yan; rozetli ve rozetsiz | Yüksek |
| R6 | At nalı mıknatıs + tava topu | E06 | Mıknatıslı gözlük bandı; tava zırhlı Zip | Orta |
| R7 | Dalgıç kaskı | E07 | **Bruno'nun başında / Zip'in gövdesini örterken (ölçek)** | **Yüksek** |
| R8 | Su altı resif + Batık Denizaltı + deniz kabuğu | E07 | Spiral resif, spiral kapaklı denizaltı | Yüksek |
| R9 | Kumanda | E08 | Spiral tuşlu, tuşsuz | Düşük |
| R10 | Martı Kayası | E08 | Lagün dışında taht kayası | Orta |
| R11 | Çerçeve + çekirdek + tam makine | E09, E10 | Boş, 8/9, 9/9, kulede takılı | **Yüksek** |
| R12 | Gece / fırtına ışık sayfası | E09 | Mum, fener, şimşek, turkuaz | Orta |
| R13 | İki sal + müzik kutusu + spiral pankek | E10 | Bruno'nun kütük salı (Zip boyunda), Zip'in hurda salı (Bruno boyunda) | Yüksek |
| R14 | Işık heykelleri | E10 | Sisli orman, şehir çatıları, tost makinesi, gemi-ev + iki siluet | **Yüksek** |

---

## 4 · Bölüm bölüm çekim dökümü

Gösterim: **D** düşük · **O** orta · **Y** yüksek. Tabloda yalnızca **O** ve **Y** çekimler var; geri kalan çekimler **D**'dir (tek karakter, sade eylem, bilinen mekân).

### E01 · 24 çekim · D 15 · O 5 · Y 4

| Çekim | Risk | Sorun | Teknik / yedek |
|---|---|---|---|
| 1.1 | O | Geniş planda küçük kasa ve spiral parlaması kaybolabilir | Keyframe KF02 (pier) kullan; parlama CapCut'ta 0,3 sn turkuaz glow |
| 2.6 | O | Üç eylem: pedal, pankek, çak + takla | Cümleleri sırala; yedekte iki klibe böl (pedal ve pankek / çak ve takla) |
| 3.1 | Y | Çok sayıda uçan pankek | "Five pancakes" gibi sayı ver; yedek: 3 ayrı insert (gövde, lomboz, tava duvarı) |
| 3.3 | O | Pedalsız dönüş okunmayabilir | Yakın çekim: Bruno'nun havadaki ayakları + hızlanan çark |
| 3.4 | Y | Martı sürüsü havada yakalıyor | `[9]`. Yedek: Minnoş'a odaklı tek çekim; diğer martılar siluet |
| 3.6 | Y | Yatay dalış, ölçek, ağır çekim | Normal hızda üret, CapCut ağır çekim; yedek: dalış yan siluet + tavaya düşen pankek insert |
| 4.1 | O | Kabloyu takip eden kamera | Kamera sabit; Zip kadraja girer ve fişi çeker |
| 4.4 | Y | Pankeğin yüze yapışması (hook kaynağı) | Yakın çekim, tek eylem; yedek ayrı 6 sn klip, keyframe KF14 |
| 4.5 | O | Krank arka plan eylemi | Krank'ı ayrı 3 sn insert olarak üret, gerekirse çıkar |

### E02 · 17 çekim · D 11 · O 4 · Y 2

| Çekim | Risk | Sorun | Teknik / yedek |
|---|---|---|---|
| 1.6 | O | Kule göbeğinde yuva detayı | Keyframe'de yuvayı net çiz; prompt'ta `small empty spiral-shaped socket in the hub` |
| 2.2 | O | Tipi geniş plan | Kullanıcı keyframe'i (KF07) |
| 2.4 | O | Kayan martılar | Kullanıcı keyframe'i (KF09) |
| 2.5 | Y | Bölünmüş derinlik (veranda + kule) | Kullanıcı keyframe'i (KF10); `[9]` için KF10-V |
| 3.4 | O | Kızak + kule sarsıntısı + kol çekme | İki klibe bölünebilir: kızak çarpması / Zip kolu çeker |
| 3.5 | Y | Erime ve su baskını | Yedek: şelale kopma insert (3 sn) + ıslak ikili tepki (3 sn) |

### E03 · 18 çekim · D 13 · O 3 · Y 2

| Çekim | Risk | Sorun | Teknik / yedek |
|---|---|---|---|
| 1.6 | O | Bruno kapıya sıkışır, boru sesi yutar | Tepki çekimi öncelikli; ses halkası 1.5'ten tekrar |
| 2.1 | O | Görünür ses halkaları | `turquoise rings flowing into the horn`; yedek: halka efekti CapCut'ta |
| 2.6 | O | Şişen torba | Insert; balon şişmesi model için kolay |
| 3.2 | Y | Şok dalgası + martılar + palmiyeler | Yedek: 3 ayrı 2 sn insert (martılar, Tombul, palmiye) + CapCut sarsıntısı |
| 3.3 | Y | Bruno havada, kürk diken diken | Yedek: iniş anı + kürk tepkisi (havadaki kısım atlanır) |

### E04 · 24 çekim · D 13 · O 5 · Y 6

| Çekim | Risk | Sorun | Teknik / yedek |
|---|---|---|---|
| 1.3 | O | Bayılma + tava sarsıntısı | Tek eylem; tava sarsıntısı ses ile |
| 2.1 | Y | Böcek büyüme dönüşümü | **Örtme:** büyüteç ışını kadrajı beyaz-turkuaz parlatır; parlama sonrası dev böcek. R4 referansı şart. |
| 2.2 | O | Bruno, Zip'in arkasına saklanır | D0 ölçek sayfası + hook kaynağı; keyframe şart |
| 2.3 | O | Dev böceğin yavru köpek hareketi | Kısa, tek hareket: kafa eğme + zıplama |
| 2.4 | Y | Kovalamaca, geniş, çok nesne | `[9]`. Yedek: 2 yakın çekim (kaçan Bruno / düşen tavalar) |
| 2.6 | O | Dev ayakkabı | Örtme tekniği (2.1 ile aynı) |
| 3.1 | Y | Böceğin sırtüstü düşmesi | Yedek: düşmeyi atla; sırtüstü bacak sallayan böceği doğrudan göster |
| 3.3 | O | Martıların gaga darbesi | Gak'ın dalışı + böceğin irkilmesi; temas göstermeden |
| 4.1 | Y | Bruno'nun elleri dev böceğin altında, ters çevirme | Yedek: ellerin yaklaşması (insert) + böceğin ayakta olduğu sonraki kare |
| 4.3 | Y | Krank halkayı çevirir, ayakkabı küçülür | Insert: Krank'ın kıskacı + halka. Küçülme örtme ile. |
| 4.4 | Y | Böcek küçülür ve parmağa konar | Örtme + sonraki karede parmakta normal uğur böceği |

### E05 · 24 çekim · D 18 · O 4 · Y 2

| Çekim | Risk | Sorun | Teknik / yedek |
|---|---|---|---|
| 1.3 | O | Saniyeler içinde temizlenen atölye | Önce/sonra: dağınık atölye (1 sn) → tozlu toz bulutu → pırıl pırıl (CapCut atlama kesme) |
| 1.6 | Y | Zip'in katlanıp çekmeceye konması | **Örtme:** robot kollarının Zip'e uzanması; kesme; çekmecenin "klik" ile kapanması. Katlanma gösterilmez. |
| 2.2 | O | Küp palmiyeler + ızgara kum + Krank süpürme | Geniş + 2 sn Krank insert ayrı |
| 2.3 | O | Boy sırasına dizilmiş martılar | Keyframe ile kolay; Tombul'un yuvarlanması tek eylem |
| 2.4 | O | Parçaların spiral oluşturması | Insert; spiral dizilme modelde iyi |
| 3.6 | Y | Neşeli kaos | Yedek: 3 hızlı insert (yastık, tava, kaşık) |

### E06 · 18 çekim · D 9 · O 4 · Y 5

| Çekim | Risk | Sorun | Teknik / yedek |
|---|---|---|---|
| 1.5 | O | Vida sürüsü | Hareket bulanıklığı; sonuç kare: vida kirpisi Zip |
| 2.1 | O | Tavalar Zip'e uçar | Tek tek: 3 tava yeter |
| 2.2 | Y | Tava topu (hook kaynağı) | Yakın: tavaların arasından gözlükler; yuvarlanma kısa |
| 2.4 | Y | Kuleye uçuş | Yedek: kalkış (2 sn) + çarpma sesi + kulede yapışık Zip (3 sn) |
| 2.5 | O | Kule eğilir | `[9]`. Alçak açı; arka plan sabit |
| 2.6 | Y | Bruno kuleyi tutar | Ölçek: kule kalın değil, yaklaşık iki Bruno boyunda; keyframe şart |
| 3.1 | Y | Uzanan el ve uzaktaki Zip | `[9]`. Yedek: elin yakın çekimi + Zip'in tepki çekimi |
| 3.2 | O | Teneke roketi | Kum fışkırması + kadraj dışına çıkış |
| 3.3 | Y | Çarpma, tavaların düşmesi, Zip'in avuca düşmesi | İki klip: çarpma insert / avuçtaki Zip |

### E07 · 30 çekim · D 15 · O 8 · Y 7

| Çekim | Risk | Sorun | Teknik / yedek |
|---|---|---|---|
| 1.3 | O | Sığ suda batma | Sığ su, yakın; kabarcık |
| 1.6 | O | POV: derinde deniz kabuğu | Yüksek açı, berrak su; kabuk ışık huzmesinde |
| 2.1 | O | Kask kovada; kabarcıklar | R7 referansı; kask Zip'i dizlerine kadar örter |
| 2.6 | Y | Krank su altında (12 cm) | Makro su altı; yedek: deniz kabuğu ve sinirli büyük yengeç insert + mercan arasında Krank'ın gözleri |
| 3.2 | O | Halat, vinç, bisiklet geniş planı | Keyframe şart; kod çekişi yakın insert'e ayrılabilir |
| 3.4 | O | Resif harikası | Modelde güçlü; hook kaynağı |
| 3.6 | O | Batık Denizaltı | `[9]`. R8 referansı |
| 4.2 | O | Halatın mercana dolanması | Insert |
| 4.5 | Y | Bruno dipte yürür | Yavaş hareket, bulanık arka plan; yedek: siluet geniş plan |
| 4.6 | Y | Halatı söker, nefesi biter | Yedek: söküş insert + Bruno'nun yüzü (yanakların sönmesi) |
| 5.1 | Y | Zip kaskı çıkarır | Yedek: kask yukarı kalkar (insert) + Zip'in şişen yanakları |
| 5.2 | Y | Kask Bruno'ya geçer | R7; yedek: kask Bruno'nun başında, kabarcıklar, gözler açılır (geçiş anı kesmeyle atlanır) |
| 5.3 | Y | Zip batar, sonra yüzer | İki klip: çırpınma / ayak çırpışla yükselme (Minnoş hatırlatması 1.2'den 0,5 sn) |
| 5.4 | O | Yüzeye çıkış, başında Krank | Su seviyesi kamerası |
| 5.5 | Y | Bruno sudan kaskla çıkar | Keyframe; yedek: kumsalda yatan ikili + kask |

### E08 · 24 çekim · D 18 · O 2 · Y 4

| Çekim | Risk | Sorun | Teknik / yedek |
|---|---|---|---|
| 2.1–2.4 | D | Zaman efektleri | CapCut (§2.2) |
| 3.3 | Y | Spiral akıntı, hızlandırılmış deniz | `[9]`. Ayrı üretim: yüksek açı deniz zaman atlaması; köpük spirali kuşbakışı |
| 3.4 | Y | Minik'in hızla büyüyüp çiçek açması | Bitki zaman atlaması modelde iyi; ama Minik tasarımı korunmalı. Yedek: tomurcuk insert + açmış çiçek insert. |
| 3.5 | O | Kıvılcımlı kumanda | Insert |
| 4.2 | Y | Fırlatma, Tombul ile Gak çarpışması | Yedek: fırlatma (atölye) + çarpışma (kaya) iki ayrı klip |
| 4.3 | O | Minnoş kumandayı yakalar | Tek kuş, tek eylem |
| 4.4 | Y | Pankeğin gagadan geri uçması | Tombul'un pankeği ısırması ileri üretilir, CapCut'ta ters |

### E09 · 30 çekim · D 23 · O 5 · Y 2

| Çekim | Risk | Sorun | Teknik / yedek |
|---|---|---|---|
| 1.1 | O | Gece fırtınası geniş | R12 ışık sayfası; fenerler ana ışık |
| 1.3 | O | Şimşekte kasa | Siluet + şimşek; CapCut beyaz flaş |
| 1.4 | O | İkili yağmurda kasa çeker | Keyframe |
| 3.5 | O | Şimşekte siluet (hook kaynağı) | Siluet AI için güvenli; gözler iki sarı nokta |
| 4.4 | Y | Kavanoz çatlar, parçalar yörüngede | Yedek: çatlak insert (2 sn) + yörünge (3 sn, turkuaz iz) |
| 4.6 | Y | Parçalar tek tek yuvaya oturur | Yedek: 3 hızlı insert (klik, klik, klik) + boş merkez |
| 5.1 | O | Nefes alan ışık | CapCut parlaklık döngüsü |

### E10 · 41 çekim · D 21 · O 10 · Y 10

| Çekim | Risk | Sorun | Teknik / yedek |
|---|---|---|---|
| 1.2 | O | Yüzlere vuran turkuaz ışık (hook) | Keyframe |
| 1.4 | Y | Işık heykeli: sisli orman | R14; yedek: ışık heykeli ayrı 6 sn klip, Bruno'nun yüzü ayrı |
| 1.5 | Y | Işık heykeli: şehir çatıları | Aynı yöntem |
| 1.6 | O | Denizde ışık yolu | Geniş; yol tek parlak çizgi |
| 2.2 | Y | Krank'ın dokunuşu: tost makinesi görüntüsü | Yedek: Krank'ın kıskacı (insert) + ışıktan tost makinesi (ayrı) |
| 3.1 | O | İnce palmiyenin arkasına saklanan Bruno | Ölçek gag'i; keyframe |
| 3.3 | O | Aynı ipi çeken ikili | `[9]`. Ev duvarının iki tarafı aynı kadrajda; yedek: iki yarı kadraj (split) |
| 4.4 | O | Oturtma + makine + Krank gizlice biner | Krank'ı ayrı insert'e al |
| 4.6 | O | İki sal açılır | Geniş, gün batımı; keyframe |
| 5.1 | O | Yüksekten iki sal | `[9]` |
| 5.6 | Y | Bruno taş gibi batar | Yedek: büyük sıçrama + yüzeye çıkan kabarcıklar (batış gösterilmez) |
| 6.1 | O | Minnoş kabarcıkların üstünde döner | Tek kuş |
| 6.2 | Y | Bulanık su altı | Az ışık, yeşil-mavi; yedek: Zip'in yüzü yakın |
| 6.4 | Y | Dipte Bruno, müzik kutusu | R13; yedek: siluet + kutunun ışıltısı |
| 6.5 | Y | Parmaktan tutup yürütme | Ölçek: Zip, Bruno'nun tek parmağını iki koluyla tutar. Keyframe şart. |
| 6.6 | O | Yüzeye çıkış, omuz | Keyframe |
| 7.2 | Y | Martılar salı çeker | Yedek: Gak'ın gagasındaki ip (insert) + sal yaklaşır (geniş) |
| 7.3 | Y | Ortak dokunuş, gemi-ev ışık heykeli | R14; en önemli çekim. Ayrı 6 sn klip + ayrı keyframe. |
| 7.4 | O | Kule yanar | Keyframe; fenerler CapCut'ta sırayla parlatılabilir |
| 7.5 | Y | Hamakta 6 karakter | Keyframe şart. Yedek: ikili hamak + insert'ler (Krank ve Minnoş, Gak ve Tombul). |

---

## 5 · Dikey (9:16) planı

Kod dağılımı (250 çekim): `[O]` **197** · `[T]` **41** · `[K]` **3** · `[9]` **9** (E02 2.5 dahil; onun için kullanıcı paketinde KF10-V hazır).

| Bölüm | `[9]` çekimleri | Neden kırpma yetmiyor | Dikey çözüm |
|---|---|---|---|
| E01 | 3.4 | Martılar bütün gökyüzüne yayılıyor | Dikey: Minnoş'un pankeği getirişi, diğerleri üstte |
| E02 | 2.5 | Veranda ve kule zıt kenarlarda | KF10-V (EP02 paketi) |
| E04 | 2.4 | Gemi-ev çevresinde kovalamaca | Dikey: merdivenden aşağı kovalamaca |
| E06 | 2.5, 3.1 | Kule ile veranda arası mesafe | Dikey: alttan kuleye bakış; Bruno altta, Zip üstte (dikey bu kadraja daha uygun) |
| E07 | 3.6 | Uzakta denizaltı + önde Zip | Dikey: Zip önde altta, denizaltı üstte |
| E08 | 3.3 | Adanın çevresindeki akıntı | Dikey: kuşbakışı, ada ortada, spiral kadrajı doldurur |
| E10 | 3.3, 5.1 | İki taraf / iki sal | 3.3: dikey iki kat (Bruno altta, Zip çatıda). 5.1: sallar üst ve alt |

`[T]` çekimleri CapCut'ta anahtar kareli kırpma ile yapılır (EP01 paketindeki yöntem).

---

## 6 · Ses üretimi riski

| Konu | Risk | Çözüm |
|---|---|---|
| Model müziği bölüm içinde tutarlı mı | O | Part başına AUDIO kilidi; part geçişlerinde 4 kare çapraz geçiş |
| Ninni melodisinin tutarlılığı | Y | Model ürettirilmez; **imza ses** olarak CapCut'ta eklenir (E01, E03, E09, E10). Zip'in titrek versiyonu ve müzik kutusu versiyonu aynı melodinin iki kaydıdır. |
| Sessizlik (E03) | O | Model sesi kapatılır; yalnız CapCut |
| Su altı sesi (E07, E10) | O | Alçak geçiren filtre |
| Duygusal sessizlik (E10 4.2, 7 sn) | O | Model müziği kısılır; yalnız dalga sesi |

---

## 7 · Mevcut üretim paketlerinin durumu

| Paket | V2.0 ile uyum | Gereken iş |
|---|---|---|
| `../BRUNO_ZIP_S01_V1/PAKETLER/BRUNO_ZIP_S01E01_PANKEK_PROTOKOLU_Uretim_Paketi.md` | **Kısmi.** V1 yapısı (90 sn, 15×6 sn, 3 part). V2.0'da 120 sn, 4 part, hook sona taşındı, Krank fiş sahnesi değişti. | V2.0 onaylanınca paket yeniden yazılır. KF02, KF08, KF14 ve KF11-V büyük ölçüde yeniden kullanılabilir. |
| `../BRUNO_ZIP_S01_V1/PAKETLER/BRUNO_ZIP_S01E02_BUZ_GIBI_ADA_Uretim_Paketi.md` | **Yüksek.** Part 2 kilitli ve aynı. | Part 1 (kırmızı kol, kule yuvası) ve Part 3 (kol kopar, kavanoz ipucu) prompt'ları güncellenir. Kullanıcının Part 2 keyframe'leri olduğu gibi kullanılır. |
| `../BRUNO_ZIP_S01_V1/BRUNO_ZIP_S01_Intro_Outro.md` | **Tam.** | Değişiklik yok. Film B'de intro soğuk açılıştan sonra gelir. |

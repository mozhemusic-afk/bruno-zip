# BRUNO & ZIP · Sanat Yönetimi Paketi

**Kaynaklar:** Bruno & Zip karakter sayfası (ön + yan görünüm), Gemi-Ev ortam konsepti (16:9), Seri Kitabı v1.
**Format:** Ana kopya **16:9** (1920×1080 veya üstü), 24 fps. Her plan **dikey 9:16 kırpmaya uygun** kompoze edilir: Reels, Shorts ve TikTok sürümleri ana kopyadan kırpılır (bkz. §7).
**Video aracı:** HappyWan, 30 saniyelik çok çekimli part'lar (bkz. §8).
**Bu belgenin amacı:** Bütün bölümlerin ortak kullandığı STYLE LOCK, NEGATIVE ve karakter kilitlerini tek bir yerde tutmak. Bölüm üretim paketleri bu kilitlere `[STYLE LOCK]`, `[BRUNO]` gibi etiketlerle atıf yapar. Bir kilit değişirse yalnızca burada güncellenir.

---

## 1 · Üretim sırası

**Elimizde olanlar (onaylı referans):**
- **Karakter sayfası:** Bruno ve Zip, ön ve yan görünüm. Tasarımı kilitliyor, **ölçeği kilitlemiyor**: sayfadaki oran yaklaşık 2,2:1, seri kararı **4,4:1**.
- **Ortam konsepti:** Gemi-Ev, yatay 16:9. Dünyayı kilitliyor.

**Video üretiminden önce eksikler.** Hepsi mevcut referanslar eklenerek, aynı ChatGPT sohbetinde üretilir:
0. **Ölçek sayfası** (D0). **İlk üretilecek sayfa.** Bruno ve Zip 4,4:1 oranında. Bundan sonraki bütün sayfa ve keyframe'lerde, ikisinin birlikte göründüğü her karede ölçek referansı bu sayfa olur.
1. **Bruno ve Zip, 3/4 ve arka görünüm** (D1). Sayfada arka görünüm yok; Zip'in kuyruğu ve Bruno'nun omuz kürkü arkadan tanımlanmalı.
2. **Bruno ifade sayfası** (D2) ve **Zip ifade sayfası** (D3)
3. **KRANK + MARTI ÇETESİ sayfası** (D4)
4. **Gemi-Ev iç mekânları:** Bruno'nun güvertesi ve Zip'in atölyesi (D5)
5. **Gemi-Ev dikey (9:16) açılış planı** (D6). Ana kopya 16:9 olsa da gemi-ev geniş bir yapı ve dikey kırpmaya sığmıyor. Dış geniş planların dikey sürümü ayrıca üretilir (bkz. §7, kod **9**); bu sayfa onların referansı.
6. **Prop sayfası** (D7)

Ardından her bölümün KF01–KF15 keyframe'leri sırayla üretilir. Her keyframe'de bir önceki keyframe ve ilgili sayfalar referans olarak verilir.

**Referans görselleri hazırlama:**
- Karakter sayfasındaki **"BRUNO & ZIP" logosunu kırparak çıkar**. Referans görseldeki yazı video modellerine sızıp kareye harf olarak geri dönebilir.
- Karakter sayfasını ikiye böl: yalnızca Bruno, yalnızca Zip. Tek karakterlik referans, karakterlerin birbirine karışma riskini azaltır. **Ayrıca eski sayfanın iki karakterli hâli artık hiçbir prompt'a eklenmez;** model oradaki 2,2:1 oranı kopyalar. İki karakterli ölçek referansı yalnızca D0.

**Genel ChatGPT kuralları:**
- Sheet'i ilk denemede beğenince **aynı sohbette** devam et: "Keep the exact same character design" diyerek varyasyon iste. Yeni sohbet karakteri değiştirir.
- Etiket yazısı isteme. Görsel modeller harfleri bozar. Etiketleri gerekirse Canva'da ekle.
- Prompt'larda **hiçbir mevcut çizgi film adı kullanılmaz** (Grizzy, Masha, Oddbods vb.). Hem telif riski hem de modeli o tasarıma çeker.

---

## 2 · STYLE LOCK ve NEGATIVE

**STYLE LOCK (EN), her görsel ve video prompt'unun başına eklenir:**
```
Premium stylized 3D animated series look, soft rounded sculpted forms with clear readable silhouettes, tactile stylized fur with soft clumped strands and bright rim light, slightly exaggerated cartoon proportions, appealing friendly faces with large expressive eyes. World: a tiny tropical island where the tide washes up old technology. Palette: lagoon turquoise, deep teal, warm beach sand, sunshine yellow, coral orange accents; shadows lean turquoise. One warm motivated sun key light with turquoise sky fill, gentle global illumination. Clean staging for silent physical comedy.
```

**FRAME LOCK (EN), STYLE LOCK'tan hemen sonra eklenir; video ve keyframe prompt'larının hepsinde):**
```
Widescreen 16:9 frame composed for a vertical center crop: the characters and the key action stay inside the central third of the frame width, characters grouped close together, faces and hands in the middle band of the frame height. Nothing important near the left or right edges, or the top and bottom edges. The environment simply continues to the sides.
```
Araçta en-boy oranı ayrıca **16:9** seçilir; yalnızca prompt'a yazmak yetmez.

**NEGATIVE (her prompt'un sonuna eklenir):**
```
No text, no letters, no numbers, no logos, no watermark, no subtitles, no speech bubbles. No clothing on the animals except the listed accessories. No realistic or scary gorilla, no bared fangs, no horror. No extra characters. No photorealism, no anime style, no 2D flat style.
```

---

## 3 · KARAKTER KİLİTLERİ

Kilitler kelimesi kelimesine aynı kalır. Prompt'larda `[BRUNO]`, `[ZIP]` gibi geçen yerlere bu metinler yapıştırılır.

**[BRUNO]**
```
BRUNO: a big gentle gorilla, very tall and heavy, huge round pot belly, long thick arms hanging down with big knuckles near the ground; dark brown-black shaggy fur with a thick silver-grey fur mantle covering his shoulders and upper arms; a small tuft of fur sticking up on top of his head; smooth warm brown face, chest skin, hands and feet; kind amber-brown eyes under a heavy, very expressive brow, a soft content smile; a bright yellow terry-cloth sports headband. Calm, careful, delicate body language despite his size: he handles tiny things with great tenderness.
```

**[ZIP]**
```
ZIP: a tiny cheeky raccoon inventor standing upright on two legs, less than a quarter of Bruno's height: the tips of his ears reach only Bruno's knee, and he can stand in Bruno's open palm; slim body, pointed ears, pointed snout with a black nose; soft grey fur, cream-white chest and belly, black bandit mask around the eyes, big bright turquoise eyes; thick fluffy tail with black and grey rings; orange-framed aviator goggles with clear round lenses worn pushed up on his forehead on an orange strap. Quick, springy, confident poses, often hands on hips.
```

**[KRANK]**
```
KRANK: a grumpy little hermit crab, coral-orange, one oversized claw, two tall stalk eyes with heavy grumpy eyelids; instead of a shell he lives inside a piece of junk (in this episode: an old chrome toaster).
```

**[GULLS]**
```
THE GULL GANG: three cartoon seagulls, white and pale grey with yellow beaks: GAK, tall and long-necked with a smug half-lidded look; TOMBUL, round and chubby, always chewing; MINNOŞ, the smallest, fluffy, with big shy eyes.
```

**[MINIK]**
```
MINIK: Bruno's tiny bonsai tree in a small coral-orange pot, three round puffs of bright green leaves on a twisted little trunk.
```

**[GEMI-EV]**
```
THE SHIP HOUSE: on a tropical beach, an old wooden ship hull turned into a house, painted cream with a faded red stripe, sitting on wooden stilts above the sand, with a wide wooden staircase down to the beach; a curved turquoise corrugated-metal roof with rivets; a giant round brass porthole window; an open veranda deck under the roof with a yellow hammock, potted plants, hanging lanterns, a life ring and rope railings. Bolted to its side: Zip's workshop, a rusty orange riveted fuselage with a white stripe, round hatch doors and cockpit windows, cluttered with tools; on top of it a lattice tower with a big yellow propeller windmill and copper tanks. From the workshop, a long roller-conveyor pier runs out over the turquoise lagoon on wooden posts wrapped in rope. Palm trees, a waterfall over black rocks, red hibiscus, a coral reef in clear water, a volcano island on the horizon.
```

---

## 4 · Eksik sayfaların prompt'ları (ChatGPT görsel)

Her prompt şöyle kurulur: `[STYLE LOCK]` + aşağıdaki prompt + `[NEGATIVE]`. İlgili referans görsel(ler) eklenir ve prompt'un başına şu cümle konur:
```
Use the attached reference image as the exact, final character design. Keep every detail identical: proportions, fur colours, face, accessories.
```

**D0 · Ölçek sayfası (4,4:1)** (referans: karakter sayfası, Bruno ve Zip ayrı ayrı kırpılmış)
```
3D animation character scale lineup sheet, 16:9, clean warm off-white background, soft studio lighting, keep the exact character designs of the attached references but NOT their relative scale. Three groups on one ground line. Left: [BRUNO] and [ZIP] standing side by side in front view; Bruno is 4.4 times taller than Zip; the tips of Zip's ears reach exactly Bruno's knee. Center: Bruno sitting on the ground holding his open palm up at chest height, Zip standing in his palm with hands on hips, Zip's whole body about as tall as Bruno's head. Right: Zip sitting on Bruno's shoulder, holding the edge of the silver-grey mantle, Zip's head well below the top of Bruno's head. Neutral friendly expressions. [NEGATIVE]
```
> Kontrol: Sol grupta Zip'in kulak ucu Bruno'nun dizini geçiyorsa ya da altında kalıyorsa sayfa onaylanmaz. Model oranı küçültmeye meyillidir; tutmazsa *"Zip is tiny, like a cat next to a man"* eklenir.

**D1 · Bruno ve Zip: 3/4 ve arka görünüm** (referans: D0 ölçek sayfası ve karakter sayfası)
```
3D animation character model sheet, 16:9, clean warm off-white background, matching the attached sheets' lighting. [BRUNO] and [ZIP] at the exact relative scale of the attached scale lineup sheet (Bruno 4.4 times taller than Zip), each shown in two more views aligned on one ground line: three-quarter front view and back view. Bruno's back view shows the silver-grey mantle on his shoulders and the dark fur of his back; Zip's back view shows his full ringed tail and the goggle strap.
```

**D2 · Bruno ifade sayfası** (referans: Bruno)
```
Professional 3D animation expression sheet, 16:9, clean warm off-white background, 3 rows × 3 bust portraits of the exact same character: [BRUNO]. Expressions: content and peaceful with eyes closed humming; one eyebrow raised in suspicion; horrified panic with tiny pupils; eyes huge and sparkling with delight; arms crossed, stubborn pout; gentle loving smile while holding a tiny bonsai; startled by a tiny bug, leaning away; exhausted and sweaty; proud, chest puffed.
```

**D3 · Zip ifade sayfası** (referans: Zip)
```
Professional 3D animation expression sheet, 16:9, clean warm off-white background, 3 rows × 3 bust portraits of the exact same character: [ZIP]. Expressions: brilliant idea, goggles snapping down over his eyes; mischievous grin; deep concentration, tongue out, tapping claws together; terrified of water, fur standing on end; guilty innocent smile hiding something behind his back; triumphant with arms up; dizzy after a crash, goggles crooked; pleading puppy eyes; smug, hands on hips.
```

**D4 · KRANK + MARTI ÇETESİ**
```
3D animation character sheet, 16:9, clean warm off-white background. Left half: [KRANK] in four views (front, side, back, top), plus three small variants of him wearing different junk as his shell: a chrome toaster, an old game controller, a dented teapot. Right half: [GULLS] standing in a row in front view, then each one again in a flying pose.
```

**D5 · Gemi-Ev iç mekânları** (referans: ortam konsepti)
```
3D animation environment design sheet, 16:9, matching the attached environment concept exactly. Left: Bruno's veranda deck under the curved turquoise roof, seen from the stairs: a small wooden table, the yellow hammock, potted plants, hanging lanterns, a shelf on the railing with a tiny bonsai, the giant round porthole window behind; cosy and perfectly tidy. Right: inside Zip's orange riveted fuselage workshop: chaotic piles of washed-up junk, a workbench, a chalkboard, a rusty bicycle generator with a long cable, the round hatch door open to the roller-conveyor pier. No characters.
```

**D6 · Gemi-Ev dikey açılış planı** (referans: ortam konsepti)
```
Vertical 9:16 establishing shot of [GEMI-EV], matching the attached environment concept exactly, from a low angle on the wet sand at the waterline, morning light. The ship house and the orange workshop with its yellow propeller fill the upper half; the turquoise lagoon, the roller-conveyor pier and a floating wooden crate fill the lower half. No characters.
```

**D7 · Prop sayfası**
```
3D animation prop design sheet, 16:9, clean warm off-white background, evenly spaced: [MINIK] from front and side; a weathered wooden crate with a mysterious glowing turquoise spiral symbol on its side, wet with seaweed; an old dented tennis-ball launcher machine; the same launcher modified with a frying pan bolted on top; a bicycle generator made of a rusty bicycle on a stand with a dynamo and a long cable; a perfect fluffy pancake with banana slices arranged in an exact row; a tiny pair of tweezers.
```

---

## 5 · Seri renk ve ışık kuralları

| Kural | Açıklama |
|---|---|
| Ana palet | Lagün turkuazı, derin teal, sıcak kum, güneş sarısı, mercan turuncusu. Gölgeler turkuaza kayar. |
| Spiral rengi | Spiral parçaların parıltısı **turkuaz** ve yalnızca güç kullanıldığında görünür. Başka hiçbir efekt bu tonda parlamaz; izleyici turkuaz parıltıyı "sihir" olarak okumalı. Prompt'ta: *"a soft turquoise glow from the brass spiral, like light through seawater"*. |
| Bruno'nun dünyası | Sıcak ve düzenli: veranda, hamak, saksılar, asma fenerler. Dengeli ve simetrik kompozisyon. |
| Zip'in dünyası | Turuncu, dağınık, metal: perçinli gövde, aletler, yığınlar. Eğik ve asimetrik kompozisyon. |
| Günün saati = duygu | Şafak: merak. Öğle: enerji, kaos. Gün batımı: doruk, duygusal anlar. Gece: gizem. |
| Kamera | Kilitli kamera varsayılan; bölüm başına en fazla bir hareketli kamera. Fiziksel gag'lerde sebep ve sonuç aynı kadrede. |

---

## 6 · Video prompt notları

- **Ses:** Diyalog yok, kelime yok. Müzik, efektler ve kelimesiz karakter sesleri (homurtu, mırıltı, cıvıltı) HappyWan'da görüntüyle birlikte üretilir; ayrıntı §8.4.
- **Gözlük:** Zip'in gözlüğü alnında durur, yalnızca fikir anlarında iner. Modeller gözlüğü ya hep gözde tutuyor ya da kaybediyor; her part prompt'unda konumu yazılmalı.
- **Boy oranı (4,4:1):** Bruno ve Zip'in bir arada olduğu her planda D0 ölçek sayfası referans verilir. Model Zip'i büyütmeye meyillidir; büyütürse prompt'a *"Zip is tiny, less than a quarter of Bruno's height: the tips of his ears reach only Bruno's knee"* tekrar eklenir. Keyframe onayında ilk kontrol edilen şey oran olur.
- **Referanslar:** Karakter sayfasındaki logo kırpılır. Yazılı referans görsel kullanılmaz.
- **Krank ve martılar:** Küçük karakterler arka planda kaybolur. Sahneye önemleri varsa ön plana yazılır.

---

## 7 · Format: 16:9 ana kopya + dikey kırpma

**Neden bu yapı:** YouTube'da 90 saniyelik bölümler ve 14 dakikalık birleşik bölüm yatay (16:9) yayınlanır; uzun video izlenme süresi ve gelir burada. Reels, Shorts ve TikTok'a aynı videonun dikey kırpması gider. Tek üretim, iki format.

### 7.1 Dikey güvenli sütun

16:9 karede 9:16'lık bir pencere, genişliğin yalnızca **%31,6'sı** (1080 piksel yükseklikte 608 piksel). Yani dikeyde görünen alan kabaca **karenin orta üçte biri**.

```
┌──────────────┬──────────────┬──────────────┐
│              │  üst %15:    │              │
│              │  arayüz      │              │
│   ortam      ├──────────────┤    ortam     │
│   devam      │   AKSİYON    │    devam     │
│   eder       │   yüzler,    │    eder      │
│              │   eller,     │              │
│              │   gag        │              │
│              ├──────────────┤              │
│              │  alt %20:    │              │
│              │  arayüz      │              │
└──────────────┴──────────────┴──────────────┘
      sol 1/3     orta 1/3       sağ 1/3
```

**Kurallar:**
1. **Karakterler yakın durur.** Bruno ve Zip yan yana değil, **üst üste** kompoze edilir: Zip masada, omuzda, avuçta, çatıdan sarkarken, Bruno altında. 4,4:1 oranda ikisi yerde yan yana dururken yüzleri arasında çok mesafe olur; Zip'i yükseltmek yüzleri aynı kadraja toplar ve dikey kırpmayı doğal olarak doldurur. Bu, serinin imza kompozisyonu olur. Boy farkının kendisi gag olduğunda (Bruno'nun Zip'in arkasına saklanması gibi) ikisi yerde, tam boy gösterilir.
2. **Yüzler orta bantta.** Dikey arayüz üst %15'i (profil, başlık) ve alt %20'yi (açıklama, müzik) kapatır; sağ kenarda beğen ve yorum ikonları durur. Gözler ve eller karenin orta %60'ında olmalı.
3. **Sebep ve sonuç aynı sütunda.** Fiziksel gag'in iki ucu (örn. pedal ve uçan pankek) yan yana değil, üst üste veya önde-arkada dizilir.
4. **Yanlar bonus.** Sol ve sağ üçte birlik alanda yalnızca ortam, ikincil gag veya arka plan karakteri (martılar, Krank) olur. Yatay izleyici bunu görür, dikey izleyici bir şey kaybetmez.
5. **Ekrandan çıkış ve giriş** yanlardan değil, derinlikten veya yukarıdan aşağıdan yapılır; yanlardan giriş dikeyde "birden belirme" gibi görünür.

### 7.2 Kırpma kodları

Her bölümün shot list'inde her sahneye bir kod verilir:

| Kod | Anlamı | CapCut'ta |
|---|---|---|
| **O** | Orta kırpma; aksiyon karenin ortasında | Konum sabit, ortada |
| **K** | Kaydırılmış kırpma; aksiyon sol veya sağ üçte birde (kod yanında **K-sol** / **K-sağ**) | Konum sabit, sola veya sağa kaydırılmış |
| **T** | Takip; aksiyon yatay ilerliyor (dalış, koşu) | Konuma keyframe: pencere aksiyonu izler |
| **9** | Kırpmaya sığmaz; dikey sürüm **ayrıca 9:16 üretilir** | Dikey projede 16:9 klip yerine bu klip kullanılır |

Hedef: bölüm başına **en fazla 1–2 sahne** kod 9 olsun. Bunlar genelde dış geniş planlar (gemi-ev, lagün, martılar).

### 7.3 Çözünürlük

Dikey kırpma, 16:9 karenin küçük bir parçasını 1080×1920'ye büyütür (1080p kaynakta **1,78×** büyütme). Bu yüzden:
- Video aracında **en yüksek çözünürlük** seçilir (2K varsa 2K; yoksa 1080p).
- 1080p kaynakta dikey export'tan önce yapay zekâ ile büyütme (CapCut "Kaliteyi artır" ya da benzeri) uygulanır.
- 720p kaynak dikey kırpma için **kullanılmaz**.

### 7.4 Yayın matrisi

| Çıktı | Oran | Süre | Nereye | Not |
|---|---|---|---|---|
| Bölüm (yatay) | 16:9, 1920×1080 | 90 sn | YouTube (normal video) | Kanca dahil |
| Bölüm (dikey) | 9:16, 1080×1920 | 90 sn | Instagram Reels, YouTube Shorts, TikTok | Ana kopyadan kırpma + kod 9 klipleri |
| Birleşik bölüm | 16:9, 1920×1080 | 14:00 | YouTube | Kancalar çıkarılmış |
| Kısa kesitler | 9:16 | 15–30 sn | Reels, Shorts, TikTok | En iyi gag'ler, Krank sahneleri |

**Reels notları:**
- Reels profil ızgarasında kapak **3:4 orta kırpma** olarak görünür; kapak görselinde yüzler ortada tutulur.
- Instagram'da 90 saniyelik Reels sorunsuz; ilk 3 saniye (kanca) burada en önemli kısım.
- **YouTube'da Shorts sayılması için video dikey olmalı;** 16:9 yüklenen 90 saniyelik bölüm normal video olur. Bu yüzden iki ayrı yükleme yapılır ve #Shorts etiketi yalnızca dikey sürüme konur.

---

## 8 · HappyWan üretim ayarları (30 saniyelik part'lar)

Her bölüm **3 × 30 sn** part'tan oluşur. Her part tek bir HappyWan üretimidir: zaman kodlu **beş çekim**, aralarında **sert kesme**. HappyWan uzun, çok çekimli klipleri tek seferde üretebiliyor ve sesi de birlikte üretiyor; prompt yapısı buna göre kuruldu.

### 8.1 Ayarlar

| Ayar | Değer | Neden |
|---|---|---|
| Süre | **30 sn** | Bir part = 5 sahne × 6 sn |
| Çözünürlük | **1080p** | Dikey kırpma 1,78× büyütüyor; 720p dikeyde yumuşak kalır |
| En-boy oranı | **16:9** (yalnızca dikey özel klipler 9:16) | Ana kopya yatay |
| İlk kare | Part'ın keyframe'i (KF01, KF06, KF11) | Kompozisyon, ışık ve oran bu kareden gelir |
| Bitiş karesi | Yalnızca Part 3'te, araç destekliyorsa: KF02 | Bölümler arası döngü karesini garantiler |
| Ses | **Açık:** müzik, efekt ve kelimesiz karakter sesleri | Müzik ve efektler aksiyona senkron üretilir (§8.4) |
| Negatif prompt | §2'deki NEGATIVE | Alan yoksa prompt'un sonundaki CONSTRAINTS satırı yeterli |

### 8.2 Referans görsellerin sırası

Prompt'lar görselleri numarayla çağırır (*Bruno (Image 1)*). Sıra her bölümde aynı kalır:

| Sıra | Görsel |
|---|---|
| Image 1 | Bruno, karakter sayfasından tek başına kırpılmış (logosuz) |
| Image 2 | Zip, karakter sayfasından tek başına kırpılmış (logosuz) |
| Image 3 | D0 ölçek sayfası (4,4:1) |
| Image 4 | Mekân: dış çekimlerde Gemi-Ev konsepti, iç çekimlerde D5 |
| Image 5 | Bölümün yan unsuru: D4 (Krank ve martılar) ya da D7 (prop'lar) |

- Platform görselleri **@Image1** gibi bir sözdizimiyle çağırıyorsa prompt'taki *(Image 1)* ifadeleri o biçime çevrilir.
- Platform ilk kare ile referans görselleri **birlikte kabul etmiyorsa** ilk kare seçilir; keyframe zaten karakterleri, ölçeği ve mekânı taşıyor. CAST satırındaki tarifler o durumda da kalır.

### 8.3 Prompt yapısı

```
OVERALL: stil + 16:9 dikey güvenli kompozisyon + "Five shots with hard cuts."
CAST: her karakter tek cümle + (Image N) + Zip'in ölçek cümlesi
SHOT 1 [00-06s] plan, kamera, tek aksiyon. Music: … Sound: … Voice: …
HARD CUT.
SHOT 2 [06-12s] ...
... SHOT 5 [24-30s]
AUDIO: §8.4'teki kilit
CONSTRAINTS: hard cuts only; characters identical to references; Zip < 1/4 of Bruno; no words, no speech; no text, logos, watermark; no extra characters.
```

**Kurallar:**
- Kilitlerin uzun hâli (§3) görsel prompt'ları içindir. Video prompt'larında karakterler **tek cümleyle** tanımlanır, çünkü tasarım görsellerden ve ilk kareden gelir. Uzun kilit 30 saniyelik prompt'u şişirir ve çekim talimatlarını sulandırır.
- Prompt hedefi **3.800 karakterin altı** (ses satırlarıyla birlikte).
- Her çekimde **tek aksiyon** ve tek kamera. Hareketli kamera bölüm başına bir kez.
- Her çekimde karakter adı tekrar yazılır ("he" yerine "Bruno"): model kimin ne yaptığını karıştırmaz.
- Çekimin müziği, efekti ve karakter sesi o çekimin satırında yazılır; model hepsini aksiyona senkronlar.
- Zip'in ölçek cümlesi her part'ın CAST satırında **mutlaka** bulunur.

### 8.4 Müzik ve ses: modelde üretilir

Seri, diyalogsuz çizgi film komedisinin ses diliyle anlatılır: her aksiyonu takip eden canlı bir orkestra müziği, abartılı efektler ve kelimesiz karakter sesleri. Bunların hepsi **HappyWan'da, görüntüyle birlikte** üretilir; böylece müzik vuruşları ve efektler aksiyona kendiliğinden oturur.

**Prompt'taki ses katmanları:**
- **Çekim satırında:** `Music:` (o 6 saniyenin müzik hâli), `Sound:` (efektler), `Voice:` (kelimesiz karakter sesi).
- **Part'ın sonunda AUDIO satırı:** bütün part'lar için aynı kalan müzik ve ses kilidi.

**AUDIO kilidi (EN, her part'ın sonuna, kelimesi kelimesine aynı):**
```
AUDIO: lively orchestral cartoon score that follows every action beat, with brass stabs and timpani hits on impacts and sudden stops before gags; exaggerated cartoon sound effects. Voices are non-verbal only: Bruno deep soft grunts and hums, Zip quick high chirps and chitters.
```

**Müzik dili** (`Music:` satırlarında kullanılacak ifadeler):

| An | Müzik |
|---|---|
| Ritüel, huzur | *gentle island theme on ukulele and marimba* |
| Sinsi plan, parmak ucu | *cheeky tiptoe pizzicato and bassoon* |
| Fikir, merak | *curious plucky pizzicato and steel drum, rising* |
| Zafer | *full triumphant island theme with brass* |
| Tırmanan kaos | *frantic fast strings, snare and xylophone, accelerating* |
| Gerilim | *rising tense string tremolo ending on a brass stab* |
| Gag öncesi | *music stops dead* (sessizlik gag'i büyütür) |
| Ağır çekim kahramanlık | *silence, then a single swelling heroic string chord* |
| Başarısızlık | *a sad trombone slide* |
| Sevgi, paylaşma | *the gentlest island theme on ukulele* |
| Gizem, spiral | *mysterious soft harp and celesta* |

**Karakter sesleri (kelimesiz):**

| Karakter | Ses |
|---|---|
| Bruno | Derin, yumuşak homurtu; kapalı ağızla mırıltı; burundan inatçı "hıh"; iki notalı onay "hmm-MM". Asla kükremez. |
| Zip | Hızlı, tiz cıvıltı ve kıkırdama; heyecanlı üç notalı ıslık; gergin iki kısa ciyak. |
| Krank | Kuru kıskaç "klik"leri ve minik bir homurdanma. |
| Martılar | Gak alaycı bir "honk", Tombul ağzı dolu boğuk ses, Minnoş ince bir "cik". |

**İmza sesler CapCut'ta sabit dosyadan eklenir.** Model aynı melodiyi her seferinde aynı üretemez. Serinin tanınmasını sağlayan üç ses bir kez hazırlanır (ses kütüphanesinden ya da bir kez üretilip saklanarak) ve her bölümde aynı dosya kullanılır:
1. **Spiral çanı:** yankılı, cam gibi tek nota. Modelin ürettiği "glassy chime"ın üstüne konur ya da onun yerine geçer.
2. **Bruno'nun ninnisi:** dört notalı mırıltı motifi.
3. **Zip'in fikir ıslığı:** üç notalı yükselen "ta-da-DA".

**Part birleşimleri:** Her part'ın müziği ayrı üretildiği için part sınırında müzik değişir. Bu, sürekli aksiyonu takip eden çizgi film müziğinde doğal duyulur. Yine de CapCut'ta part sınırlarında 4–8 karelik ses geçişi (crossfade) yapılır. Sınırda müzik sert bir şekilde kopuyorsa o part'ın son çekimine *"music ends on a short brass stab"* eklenip yeniden üretilir.

**Kontrol:** Model kelime, anlaşılır konuşma ya da sözlü şarkı üretirse o part yeniden üretilir. Sadece bir çekimde varsa o sahne 6 sn olarak yeniden üretilir (§8.5).

### 8.5 Yedek plan: tek sahneyi yeniden üretmek

30 saniyelik üretimde beş çekimden biri bozuk çıkabilir (oran kaymış, karakter değişmiş, çekim atlanmış). Bütün part yeniden üretilmez:
1. Bozuk sahnenin keyframe'ini ilk kare yap (her sahnenin bir KF'si var).
2. OVERALL, CAST, o sahnenin SHOT satırı, SOUND ve CONSTRAINTS ile **6 sn** üret (zaman kodu [00-06s] olarak yazılır, HARD CUT satırları çıkarılır).
3. CapCut'ta 30 saniyelik klibin o 6 saniyesinin üstüne koy.

Aynı part'ta üç ya da daha fazla sahne bozuksa part'ı yeniden üretmek daha hızlı olur.

### 8.6 Part kontrol listesi

| Kontrol | Ölçüt |
|---|---|
| Çekim sayısı | Beş çekim var, her biri yaklaşık 6 sn, kesmeler sert |
| Oran | Zip her çekimde Bruno'nun dizini geçmiyor |
| Gözlük | Zip'in gözlüğü yalnızca prompt'ta yazan anda gözünde |
| Turkuaz parıltı | Yalnızca spiral parçada |
| Yazı | Karede harf, logo, filigran yok; tebeşir çizimleri yalnızca resim |
| Dikey güvenli sütun | Yüzler ve aksiyon karenin orta üçte birinde |
| Ses | Müzik aksiyonu takip ediyor; gag öncesi sessizlikler var; kelime ve anlaşılır konuşma yok |


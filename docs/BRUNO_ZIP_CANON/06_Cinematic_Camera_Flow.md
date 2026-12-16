# BRUNO & ZIP · Cinematic Camera Flow (Sinematik Kamera Akışı)

**Statü:** CANON (kullanıcı talimatı, 16.12.2026). Bu tarihten sonra hazırlanan bütün üretim paketlerinde zorunlu.
**Kapsam:** Her 30 saniyelik HappyWan partının kamera açıları, kamera hareketleri, kesme noktaları ve komedi zamanlaması saniye saniye yazılır.
**İlişkili:** `../BRUNO_ZIP_MASTER_SYSTEM_PROMPT_V5.md` §20 (üretim formatı), §22 (sinematografi), §31 (AI üretim paketi) · `../BRUNO_ZIP_SERI/BRUNO_ZIP_Sanat_Yonetimi.md` (STYLE LOCK, FRAME LOCK, NEGATIVE, karakter kilitleri).
**Mevcut paketler:** V2, V3 ve V4 paketleri olduğu gibi kalır. Yeni standart, açılacak yeni paket sürümlerinde uygulanır.

**Temel yönetmenlik kuralı:** Kamera, karakterin duygusuna ve olayın gelişimine göre hareket eder. Aksiyonda dinamik, komedide kontrollü, sürprizde hızlı, duygusal anlarda yavaştır.

**Ton hedefi (yalnız iç referans):** Fiziksel komedi ritmi için Grizzy & the Lemmings tarzı, merak yönetimi için MrBeast tarzı. Bu isimler HappyWan prompt'larına, YouTube başlık, açıklama ve etiketlerine **asla** yazılmaz.

---

## 1 · Kamera sözlüğü

| Teknik | Ne zaman kullanılır | Prompt'taki İngilizce ifade (ASCII) |
|---|---|---|
| Establishing Shot | Mekânı tanıtma | `wide establishing shot of ...` |
| Slow Push In | Karakterin bir şeyi fark etmesi | `slow push-in toward ...` |
| Crash Zoom | Ani şaşkınlık | `fast crash zoom onto ...` |
| Dolly In | Gerilimin yükselmesi | `steady dolly in toward ...` |
| Dolly Out | Büyük bir problemin ortaya çıkması | `dolly out revealing ...` |
| Tracking Shot | Koşu ve kovalamaca | `smooth lateral tracking shot following ...` |
| Whip Pan | İki karakter arasında hızlı geçiş | `fast whip pan from ... to ...` |
| Extreme Close-Up | Göz, kaş ve mimikler | `extreme close-up on ...'s eyes` |
| Low Angle | Bir nesneyi devasa gösterme | `low angle shot making ... look huge` |
| High Angle | Karakterin çaresizliği | `high angle shot looking down on ...` |
| Over The Shoulder | Karakterin baktığı nesneyi gösterme | `over-the-shoulder shot from behind ... toward ...` |
| POV Shot | Karakterin gözünden görüntü | `point-of-view shot from ...'s eyes` |
| Orbit Shot | Büyük bir keşif veya dramatik an | `slow orbit around ...` |
| Rack Focus | Arka plandaki tehlikeyi gösterme | `rack focus from ... to ... in the background` |
| Dutch Angle | Dengenin bozulması ve kaos | `tilted dutch angle` |
| Static Comedy Shot | Komik olayın etkisini artırma | `locked-off static wide shot` |
| Reaction Cut | Karakterin tepkisini gösterme | `hard cut to a reaction close-up of ...` |

---

## 2 · Mevcut kurallarla birleştirme

Yeni standart, projenin önceki kurallarını kaldırmaz. Çakışan noktalarda karar şöyle:

| Konu | Önceki kural | Karar |
|---|---|---|
| Part yapısı | Her part 30 sn = 3 sahne × 10 sn, 2 sert kesme. Sahne içinde kamera sabit. | 3 sahne × 10 sn yapısı **kalır**. Her 10 sn'lik sahne 2–4 plana bölünür, yani partta 6–12 plan olur. Sahne içi kamera sabit kuralı kalkar. |
| Zaman efektleri | Ağır çekim, ters oynatma ve hızlandırma prompt'a yazılmaz. | **Aynen kalır.** Örnekteki "slow motion close-up" gibi anlar prompt'ta normal hızda, havada asılı kalan bir poz olarak yazılır. Ağır çekim CapCut notuna girer. |
| Müzik | V4 prompt'larında AUDIO satırında orkestral müzik vardı. | Prompt'ta **müzik yok**, yalnız ses efektleri var. Müzik CapCut'ta eklenir. |
| Dikey kırpma | FRAME LOCK: ana aksiyon karenin orta üçte birinde. | **Aynen kalır.** Tracking, whip pan ve orbit planlarında da karakter merkezde tutulur. Dikey kırpma CapCut'ta anahtar kareyle düzeltilir. |
| Bruno | Hiçbir sahnede bilincini kaybetmez. | **Aynen kalır.** High angle ve "çaresizlik" planlarında da gözleri açık ve uyanıktır. |
| Dil | HappyWan prompt'ları yalnız İngilizce ve ASCII. | **Aynen kalır.** Bu belgedeki bütün İngilizce bloklar ASCII'dir (uzun tire yerine `-`). |

**Plan sayısı bir hedeftir.** HappyWan çok sayıda kesmede karakter tutarlılığını kaybederse plan sayısı sahne başına 2'ye düşürülür (partta 6 plan). Eksik kalan kesmeler CapCut'ta yapılır: aynı klipten kırpma, punch-in zoom veya reaction tekrarı.

---

## 3 · 30 saniyelik kamera akışı şablonu

Örnek ritim. Her part bunu kopyalamaz; hikâyenin duygusuna göre değişir (bkz. §5).

| Zaman | Sahne | Plan | Görevi |
|---|---|---|---|
| 00:00–00:03 | S1 | Establishing Shot + yavaş dolly | Mekân, karakter konumları, geometri |
| 00:03–00:06 | S1 | Medium Tracking Shot | Karakter hedefe yaklaşır |
| 00:06–00:08 | S1 | Extreme Close-Up + hafif push-in | Gözler büyür, istek ya da fark ediş |
| 00:08–00:10 | S1 | Over The Shoulder + rack focus | Karakterin baktığı nesne |
| 00:10–00:14 | S2 | Low Angle Reveal | Gizli tehlike ya da devasa nesne |
| 00:14–00:17 | S2 | Whip Pan | Mekanizmayı ya da diğer karakteri açığa çıkarma |
| 00:17–00:20 | S2 | Dynamic Tracking Shot | Fiziksel komedi başlar (kayma, düşme) |
| 00:20–00:22 | S3 | Close-Up, havada asılı poz | Abartılı beklenti, komik duraklama (ağır çekim CapCut'ta) |
| 00:22–00:25 | S3 | Static Wide Shot | Gag'in tamamı ve çarpma net görünür |
| 00:25–00:28 | S3 | Reaction Close-Up | Tepki, tutulan plan, yavaş göz kırpma |
| 00:28–00:30 | S3 | Quick Dolly Out | Bir sonraki partı merak ettiren açılım |

**Komedi zamanlaması:** Her gag'de sıra hazırlık → aksiyon → tepki şeklindedir. Punchline anında kamera durur (static). Tepki planı en az 2 sn tutulur. Crash zoom yalnız ani şaşkınlıkta ve partta en fazla bir kez kullanılır.

**Merak yönetimi:** Her partın son 2–3 sn'si yeni bir soru açar: dolly out ile büyüyen problem, rack focus ile arka plandaki tehlike, ya da ekrana girmek üzere olan nesne. Bir sonraki partın ilk planı bu soruyu cevaplar.

---

## 4 · Standart üretim prompt'u formatı (her 30 sn'lik part için)

Paketlerde her part şu 16 başlıkla yazılır. **1–15 numaralı başlıklar HappyWan prompt bloğuna girer. 16 numaralı CapCut notları blok dışında, ayrı yazılır.**

1. **Scene ID:** Part ve sahne numarası (ör. `E07-P1`, sahneler `S1-S3`).
2. **Duration:** `30 seconds, 3 scenes x 10 seconds, 1080p, 16:9`.
3. **Visual Style:** Sanat Yönetimi'ndeki STYLE LOCK ve FRAME LOCK.
4. **Character Consistency:** Karakter kilitleri ve referans görsel numaraları (Image 1, Image 2...). Ölçek: Zip, Bruno'nun dizi hizasında.
5. **Environment:** Mekân, nesneler, sabit geometri (ne nerede, sol/sağ).
6. **Story Action:** Saniye saniye olaylar.
7. **Cinematic Camera Flow:** Saniye saniye plan listesi (§3 biçiminde).
8. **Facial Expressions:** Mimikler.
9. **Body Language:** Vücut dili.
10. **Comedy Timing:** Hazırlık, aksiyon, tepki, tutulan an.
11. **Animation Physics:** Çizgi film fiziği (squash and stretch, havada asılı kalma, sekme).
12. **Lighting:** Sinematik ışık (güneş anahtar ışık, turkuaz dolgu, spiral parlaması).
13. **Sound Design:** Yalnız ses efektleri. Müzik yok.
14. **Continuity:** Önceki partın son karesi ve sonraki partın ilk karesiyle bağlantı.
15. **Negative Prompt:** Sanat Yönetimi NEGATIVE + aşağıdaki kamera kuralları.
16. **CapCut Editing Notes:** Ağır çekim, hızlandırma, ters oynatma, müzik, ♪STOP, punch-in, dikey kırpma ve eksik kalan kesmeler.

### 4.1 · Her prompt'un sonuna eklenecek kamera kuralları (EN, ASCII)

```
CINEMATOGRAPHY AND DIRECTING RULES:
- Professional cinematic 3D cartoon cinematography.
- Motivated camera movements driven by character actions.
- Clear visual storytelling without dialogue.
- Dynamic but readable shot composition.
- Alternate wide, medium and close-up shots.
- Use cinematic hard cuts between distinct camera setups.
- Use smooth tracking movements during action.
- Use fast crash zooms selectively for comedic reactions.
- Use static framing during important visual punchlines.
- Preserve anticipation, action and reaction timing.
- Keep important physical comedy fully visible.
- Keep the main characters and the key action in the central third of the frame.
- Maintain consistent screen direction.
- Respect the 180-degree camera rule.
- Preserve character positions between cuts.
- Maintain consistent environment geometry.
- Natural depth of field and controlled motion blur.
- No unnecessary camera movement.
- No random camera rotations.
- No excessive camera shake.
- No continuous uncontrolled zooming.
- No character morphing during camera transitions.
- No accidental scene changes.
- No dialogue, subtitles, narration or text.
- No background music.
- 16:9 widescreen cinematic composition.
```

Kullanıcının verdiği listeye yalnız bir satır eklendi: "central third" satırı (FRAME LOCK ile uyum için).

---

## 5 · Bölüm boyunca kamera temposu

Her partta aynı kamera hareketleri kullanılmaz. Değerler hedeftir.

| Part (10 partlık bölüm) | Zaman (hook hariç) | Kamera karakteri | Plan sayısı |
|---|---|---|---|
| P1 | 00:00–00:30 | Hızlı, merak uyandırıcı | 10–12 |
| P2 | 00:30–01:00 | Sakin, karakter odaklı | 6–8 |
| P3 | 01:00–01:30 | Komik yakın çekimler | 8–10 |
| P4 | 01:30–02:00 | Dinamik takip | 8–10 |
| P5 | 02:00–02:30 | Sinematik keşif | 6–8 |
| P6 | 02:30–03:00 | Abartılı fiziksel komedi | 8–10 |
| P7 | 03:00–03:30 | Gerilim ve beklenti | 6–8 |
| P8 | 03:30–04:00 | Hızlı kovalamaca | 10–12 |
| P9 | 04:00–04:30 | Büyük sinematik final | 10–12 |
| P10 | 04:30–05:00 | Komik ters köşe | 6–8 |

**Standart 9 partlık bölümde (04:35):** P1–P8 aynı kalır. P9'un Sahne 1 ve 2'si "büyük sinematik final", Sahne 3'ü "komik ters köşe" olur (toplam 8–10 plan).
**Hook (5 sn):** Bir partın en güçlü merak anından kesilir (CapCut). Genelde crash zoom ya da dolly out anı seçilir.
**Tablo bölümün motoruna göre esner:** Kovalamaca olmayan bir bölümde P8 "hızlı aksiyon" olarak, gizem bölümünde P5 "rack focus ile ipucu" olarak uyarlanır.

---

## 6 · Örnek: E07 Lagün Kahramanı · Part 1 yeni formatta

Kaynak olay akışı V4 paketiyle aynı (`../BRUNO_ZIP_S01_V4/PAKETLER/S01E07_LAGUN_KAHRAMANI_Uretim_Paketi_V4.md`, P1). Yalnız kamera ve format değişti. P1 "hızlı, merak uyandırıcı" karakterinde, 11 plan.

Görseller: Image 1 Bruno · Image 2 Zip · Image 3 D0 ölçek · Image 4 sığlık · Image 5 Krank + martılar (D4) · Image 6 R7 dalgıç kaskı · Image 7 R15 Peanut

```
SCENE ID: E07-P1 "Swimming Lesson", scenes S1-S3.

DURATION: 30 seconds, 3 scenes x 10 seconds, 1080p, 16:9. Two hard cuts between scenes, extra camera setups inside each scene as listed.

VISUAL STYLE: [STYLE LOCK] [FRAME LOCK]

CHARACTER CONSISTENCY: Bruno (Image 1): a big gentle dark brown-black gorilla, silver-grey shoulder fur, small head tuft, round belly, yellow terry-cloth headband, amber eyes. Zip (Image 2): a tiny grey raccoon inventor walking upright, black bandit mask, turquoise eyes, ringed tail, orange aviator goggles on his forehead, two little tin-can water-wings strapped to his arms. Zip is only knee-high to Bruno (scale as Image 3). Peanut the otter (Image 7): a cheerful chocolate-brown sea otter with a cream face, long whiskers and a small faded red cap, floating on his back. Rex, the tall gull, and Pip, the little gull (Image 5). Every character stays identical to the references in every shot.

ENVIRONMENT: The shallow turquoise lagoon below the ship-hull house on stilts (Image 4). Wooden jetty with a ladder on the left, a rock at the waterline on the right, palm trees on the beach behind. The shoreline runs left to right and stays the same in every shot.

STORY ACTION:
S1 0-10s: Zip, wearing tin-can water-wings, dips one toe into the water, his tail puffs up, he leaps back and clings to Bruno's foot.
S2 10-20s: Peanut floats by on his back cracking a shell on his belly, shows how to kick; Pip kicks easily beside him; Zip copies the kicking in the air on the sand.
S3 20-30s: Zip wades in, kicks and flails in a panic of bubbles, then stands up: the water only reaches his knees. Rex snickers on the rock.

CINEMATIC CAMERA FLOW:
00-03s ESTABLISHING SHOT: wide shot of the lagoon and the ship-hull house, slow controlled dolly forward to Zip at the water's edge with Bruno standing behind him.
03-05s EXTREME CLOSE-UP: Zip's toe touches the water, one tiny ripple.
05-07s FAST CRASH ZOOM onto Zip's face as his tail puffs up behind him.
07-10s STATIC COMEDY SHOT: locked-off medium two-shot, Zip leaps back and clings to Bruno's foot; Bruno looks down at him.
HARD CUT.
10-14s TRACKING SHOT at water level: smooth lateral tracking following Peanut floating on his back, cracking a shell on his belly.
14-17s MEDIUM SHOT: Peanut kicks his feet to demonstrate, Pip paddles easily beside him.
17-20s OVER-THE-SHOULDER SHOT from behind Peanut toward the beach: Zip on the sand copies the kicking in the air.
HARD CUT.
20-23s STEADY DOLLY IN as Zip wades in and starts kicking wildly in a burst of bubbles.
23-25s HIGH ANGLE shot looking down on tiny Zip flailing in the splashes.
25-27s DOLLY OUT revealing Zip standing up: the water only reaches his knees. Hold still.
27-30s FAST WHIP PAN to the rock, reaction close-up of Rex snickering with half-closed eyes.

FACIAL EXPRESSIONS: Zip: wide nervous eyes, then panic, then a blank embarrassed stare. Bruno: calm and caring. Peanut: big happy grin. Rex: smug half-closed eyes.

BODY LANGUAGE: Zip stiff and tiptoeing, tail fully puffed when scared. Bruno still and steady, like a safe wall. Peanut relaxed and floppy on his back.

COMEDY TIMING: Toe dip (setup) - puffed tail (reaction) - cling to the foot (button). Flailing (action) - pause - standing up knee-deep (reveal) - Rex snicker (reaction). Hold each reaction for at least two seconds.

ANIMATION PHYSICS: Squash and stretch on Zip's leap, his tail puffs up in one quick pop, cartoon splashes and big round bubbles, water-wings bob on the surface.

LIGHTING: Bright morning sun as the warm key light from the left, turquoise sky fill, sparkling caustics on the shallow water, soft rim light on fur.

SOUND DESIGN: Tiny toe splash, a soft pop as the tail puffs, gentle lapping water, shell cracking, frantic splashing, a gull snicker. Sound effects only.

CONTINUITY: Starts on the P1 keyframe (Zip at the water's edge, Bruno behind him). Ends on Rex on the rock; P2 opens on Bruno lying back in the same shallows.

NEGATIVE PROMPT: [NEGATIVE] Bruno only grunts, hums and sighs, Zip only chirps; no words, no speech, no singing; no extra characters.

CINEMATOGRAPHY AND DIRECTING RULES: (section 4.1 block)
```

**CapCut Editing Notes (prompt'a girmez):**
- 05–07 sn kuyruk kabarması: 2–3 karelik punch-in yeterli. Crash zoom üretimde zayıf çıkarsa CapCut'ta yapılır.
- 23–25 sn çırpınma: istenirse %70 ağır çekim (prompt'a yazılmadı).
- Müzik: ürkek pizzicato → telaşlı çırpınma → sönen trombon. Hepsi CapCut'ta.
- HappyWan 11 planda tutarlılığı kaybederse sahne başına 2 plan bırak: S1 establishing + static, S2 tracking + OTS, S3 dolly in + dolly out. Close-up ve whip pan CapCut'ta aynı kliplerden kırpılır.
- Dikey 9:16: 10–14 sn tracking ve 27–30 sn whip pan anahtar kareli kırpma ister.

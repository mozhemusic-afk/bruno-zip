CODE="S01E09"; TITLE="GECE HAYALETİ"; FILE="S01E09_GECE_HAYALETI_Uretim_Paketi_V3.md"
HOOK_EN="Lightning. Something with glowing eyes was coming up the stairs."
PLACE_TR="Gemi-Ev (gece)"; PLACE_EN="the ship-hull house on stilts at night in a rainstorm: a veranda with a yellow hammock, a wall of copper pans with a dented pan in the middle, a spoon chime, a giant round porthole, Zip's orange workshop, a wooden windmill tower; dark wet beach and lagoon."
KRANK="a small grumpy coral-orange hermit crab living in an old chrome toaster."
K_LAMP="a small grumpy coral-orange hermit crab living in an old brass lantern with a small candle burning inside."
PROP_TR="R9 boş çerçeve"; PROP_EN="a round brass frame with nine empty slots arranged in a spiral; on its back an engraved map of the island with the ship-hull house, the windmill and a spiral on the windmill hub."
LOCK="NIGHT LIGHTING: candle light is warm orange, lanterns are soft yellow, lightning is brief bright white; turquoise light comes only from the glowing spiral parts. No volcano visible."
EXTRA_CAST={'jar':"The jar: a glass jar holding eight small glowing brass parts.",'spoon':"The spoon chime: old spoons hanging on strings from a driftwood ring."}
REFS="R9 çerçeve, R15 Peanut (gece), R16 Snooze (gece), R18 gece koru"
P_GROVE="the palm grove at night in the rain: dark palm trees, hanging vines, flickers of lightning."
P_MARKET="the lagoon shore at night: the otter's floating market raft moored at the shore, lanterns swinging, a clothesline with a white sheet."
P_DECK="the veranda and stairs of the ship-hull house at night, wet planks, the hammock."
PARTS=[
 {'story':"A stormy night: rain lashes the ship-hull house, the windmill sparks and the power goes out; in a flash of lightning a big wooden crate washes up at the jetty.",
  'prop':False,
  'scenes':[
   ("Wide tracking shot of the ship-hull house at night in a rainstorm.",
    "0-4s: rain whips across the house. 4-7s: its yellow lanterns swing wildly. 7-10s: the windmill sails spin crazily.","a stormy orchestral swell","rain, wind, creaking"),
   ("Medium shot of the windmill tower.",
    "0-4s: the windmill hub throws a shower of sparks. 4-7s: every lantern on the house goes out. 7-10s: darkness, then a flash of white lightning.","a sharp sting, then low drones","a fizz, thunder"),
   ("Wide shot of the jetty lit by lightning.",
    "0-4s: in the lightning flash, a big wooden crate tumbles to the end of the jetty. 4-7s: waves push it against the posts. 7-10s: the jetty's pulley wheels are jammed.","a mysterious low brass","waves, thunder, a thud"),
  ]},
 {'story':"Soaked, Bruno and Zip haul the crate in together for the first time; inside there is only an empty brass frame with nine spiral slots and a map of the island on its back.",
  'scenes':[
   ("Medium shot at the jetty in the rain.",
    "0-4s: soaked Bruno and Zip pull the crate in together on a rope, side by side for the first time. 4-7s: Bruno slips; Zip pulls him up by the rope. 7-10s: then Zip slips and Bruno pulls him up.","a heaving teamwork theme","rain, rope creaks"),
   ("Close shot inside the house lit by a single candle.",
    "0-4s: by the light of one candle they open the crate. 4-7s: inside there is only an empty round brass frame with nine slots in a spiral. 7-10s: their faces fall, disappointed.","a hopeful build that sighs","a creak, a sigh"),
   ("Insert close-up of the frame in Zip's paws by candlelight.",
    "0-4s: Zip turns the frame over. 4-7s: on the back, an engraved map of the island: the ship-hull house, the windmill, a spiral on the windmill hub. 7-10s: a gust blows out the candle; darkness.","a mysterious chord cut short by wind","a gust"),
  ]},
 {'story':"Alone in the dark, Bruno is spooked by night noises and the spoon chime, while in the workshop the jar glows by itself and slides along the shelf toward the door, sending Zip running.",
  'prop':False,
  'scenes':[
   ("Medium shot on the dark veranda.",
    "0-4s: Bruno lies alone in his hammock; Zip has gone back to the workshop. 4-7s: creaks and tapping on the hull; palm shadows like claws on the wall. 7-10s: Bruno shuts his eyes tight.","a spooky but playful pizzicato","creaks, taps, rain"),
   ("Close shot of Bruno in the hammock.",
    "0-4s: the spoon chime tinkles in the dark, eerie. 4-7s: Bruno peeks through his fingers, eyes huge. 7-10s: one eyebrow twitches up.","a spooky celesta","eerie tinkling"),
   ("Medium shot inside the dark workshop: Zip under a blanket, the jar on the shelf.",
    "0-4s: the jar glows turquoise by itself; the parts inside clink. 4-7s: the jar slides along the shelf toward the door all by itself. 7-10s: Zip's fur stands on end and he bolts out.","a creeping tension that bursts into a dash","clinks, a glass sliding"),
  ]},
 {'story':"Rain floods Krank's toaster so he moves into an old lantern; Zip dives into Bruno's hammock as a turquoise light drifts past the porthole; the hammock flips them out and Zip chalks a brave plan.",
  'krank':K_LAMP,'prop':False,
  'scenes':[
   ("Low shot on the wet sand.",
    "0-4s: rain fills Krank's toaster. 4-7s: he hops out and dives into an old brass lantern half-buried in the sand. 7-10s: the lantern's candle flickers to life, glowing warm yellow.","a grumpy little bassoon, then a warm glow","rain, a tiny flicker"),
   ("Medium shot on the dark veranda.",
    "0-4s: Zip dives into Bruno's hammock. 4-7s: outside the giant porthole, a turquoise light drifts past. 7-10s: they hug each other tight.","a spooky drifting glissando","a whoosh, rain"),
   ("Medium shot on the veranda.",
    "0-4s: the hammock spins over and dumps them both on the floor. 4-7s: Zip's goggles drop with a click. 7-10s: he chalks a drawing on the planks: a frying pan plus a wrench equals a brave face.","a comic flip, then a determined motif","a thump, a goggle click, chalk"),
  ]},
 {'story':"Armed with the dented pan and a wrench, they follow the glow into the rainy palm grove and meet two glowing upside-down eyes, which turn out to be the waving sloth.",
  'place':"R18 gece koru",'place_en':P_GROVE,'prop':False,
  'scenes':[
   ("Wide shot on the veranda in the rain.",
    "0-4s: Bruno grabs the dented frying pan, Zip a wrench. 4-7s: they step out into the rain after the glowing light. 7-10s: Bruno tiptoes behind Zip.","a sneaky tiptoe march","rain, tiptoes"),
   ("Medium shot in the dark palm grove.",
    "0-4s: between the dark trees, two glowing eyes hang upside down. 4-7s: Bruno and Zip open their mouths wide in a silent gasp. 7-10s: they hug each other.","a spooky sting","a gasp, rain"),
   ("Medium shot in the palm grove lit by lightning.",
    "0-4s: lightning: it is the sloth hanging upside down, slowly smiling and waving. 4-7s: Bruno and Zip let out a long breath. 7-10s: the sloth is still waving very slowly as the scene ends.","a relieved comic deflate","thunder, a sigh"),
  ]},
 {'story':"At the otter's market raft a white sheet flies up like a ghost and sticks to their faces; it is just laundry; on the way home something glowing climbs the stairs toward them.",
  'place':"R18 Yüzen Pazar (gece)",'place_en':P_MARKET,'prop':False,
  'scenes':[
   ("Wide shot of the lagoon shore at night.",
    "0-4s: the otter's raft is moored at the shore, lanterns swinging; the otter snores inside a pot. 4-7s: the wind lifts a white sheet off the clothesline. 7-10s: it floats in the air with flapping arms like a ghost.","a spooky waltz on celesta","snoring, flapping cloth"),
   ("Medium shot on the shore.",
    "0-4s: Bruno hides behind tiny Zip; Zip raises the wrench, shaking. 4-7s: the sheet blows onto their faces; they flail. 7-10s: they pull it off: just laundry; a shaky laugh.","a frantic flail, then a nervous chuckle","flapping, a laugh"),
   ("Low shot toward the stairs of the ship-hull house.",
    "0-4s: they walk back home. 4-7s: a soft tapping climbs the stairs toward them; a glow. 7-10s: they freeze; the music stops suddenly.","a creeping pulse that stops","soft tapping"),
  ]},
 {'story':"Lightning reveals a silhouette with glowing eyes on the stairs; big Bruno hides behind tiny Zip, who raises his wrench, and the ghost turns out to be Krank in his lantern.",
  'place':"veranda + merdiven",'place_en':P_DECK,'krank':K_LAMP,'prop':False,
  'scenes':[
   ("Wide shot of the stairs lit by lightning.",
    "0-4s: lightning: a small silhouette with glowing eyes on the stairs. 4-7s: Bruno and Zip open their mouths in a silent gasp. 7-10s: big Bruno hides behind tiny Zip.","a big spooky sting","thunder, a gasp"),
   ("Medium close-up of Zip.",
    "0-4s: Zip trembles. 4-7s: he raises the wrench high. 7-10s: he takes one brave step forward.","a trembling tremolo build","rain"),
   ("Low shot on the stairs.",
    "0-4s: the ghost is Krank inside his glowing lantern, his eyes reflecting the candle flame. 4-7s: he waves a claw. 7-10s: relief: shaky laughs; Bruno flops down, Zip sits on the floor.","a comic release and warm chuckle","a tiny clack, laughter"),
  ]},
 {'story':"Krank's lantern lights the deck: the jar has rolled out and is straining toward the frame; it cracks, the eight glowing parts swirl up in a spiral wind, Bruno curls around Zip like a shield, and the parts click into the frame one by one, leaving the center empty.",
  'place':"veranda",'place_en':P_DECK,'krank':K_LAMP,
  'scenes':[
   ("Wide shot of the veranda lit by Krank's lantern.",
    "0-4s: Krank's lantern lights the deck: the turquoise glow is still there. 4-7s: the jar has rolled across the wet deck. 7-10s: it strains and rocks toward the frame.","a mysterious rising hum","a glass rolling"),
   ("Low shot on the veranda.",
    "0-3s: the jar cracks; eight glowing parts fly out and spin in a spiral. 3-6s: wind, cushions fly up. 6-10s: Bruno curls his body around Zip like a shield; Krank clings to Bruno's toe.","a rising spiral of strings","a crack, wind"),
   ("Close shot of the frame.",
    "0-4s: the parts click into the frame one by one. 4-7s: one, two, three, all the way to eight. 7-10s: the center slot stays empty.","eight soft rising notes","eight clicks"),
  ]},
 {'story':"The frame glows softly like breathing and fills the veranda with light; embarrassed after their hug, Bruno and Zip fall asleep together in the hammock; at dawn a tiny glowing crate bumps the jetty and the faraway volcano breathes out one thin wisp of steam.",
  'place':"veranda",'place_en':P_DECK,'krank':K_LAMP,
  'lock':"NIGHT LIGHTING: soft turquoise light only from the breathing frame, Krank's lantern warm yellow; in the third scene a clear pink dawn and, as the one exception, the faraway volcano lets out one thin wisp of white steam.",
  'scenes':[
   ("Medium shot, then a two-shot on the veranda.",
    "0-4s: the frame glows softly on and off, like slow breathing. 4-7s: its light fills the dark veranda; Bruno and Zip notice they are hugging. 7-10s: they let go, embarrassed, and look away.","a gentle breathing pad","soft hum"),
   ("Wide shot of the veranda in the breathing light.",
    "0-4s: Bruno climbs into the hammock, then reaches down and pulls Zip up beside him. 4-7s: Krank sets his lantern on the railing. 7-10s: they fall asleep in the turquoise light; the spoon chime tinkles, no longer scary; a low and a high hum.","a tender lullaby on music box and cello","spoons tinkling, two hums"),
   ("Low shot at sand level at dawn.",
    "0-4s: a clear sky. 4-7s: a tiny glowing crate bumps against the end of the jetty; the little gull lands on it and peers at the glow. 7-10s: far away, the volcano lets out one thin wisp of steam.","a hopeful dawn theme","gentle waves, a soft bump"),
  ]},
]
NEW="""
**Bölüm objesi · R9 Boş çerçeve (V2 ile aynı):** Yuvarlak pirinç çerçeve; spiral düzende dokuz yuva. Arkasında ada haritası kazıması: Gemi-Ev, değirmen ve değirmen göbeğinde spiral.

**Gece ışık kilidi (zorunlu):**
- Mum: turuncu.
- Fener: sarı.
- Şimşek: beyaz.
- Turkuaz yalnız spiral parçalardan.

Bu kilit her prompt'un STYLE satırına girdi.

**Yeni (V3):**
- **Krank'ın feneri:** İçinde mum yanan eski pirinç fener (yeni kabuk). Ayrı referans görseli üret.
- **Gece korusu:** Baş aşağı Snooze, parlayan gözler.
- **Peanut'ın çamaşır ipi:** Beyaz çarşaf "hayalet".
- **Volkan istisnası:** Yalnız P9 Sahne 3'te ince buhar teli.

**Ek referans prompt'u (Krank fener)**
```
[STYLE LOCK] Character sheet, 16:9: [KRANK] living in an old brass lantern with a small candle burning inside, warm yellow glow, his eyes reflecting the flame; night background. [NEGATIVE]
```
**Ek ortam prompt'u (P5–P6)**
```
[STYLE LOCK] Environment concept, 16:9, night rainstorm: a dark palm grove with hanging vines lit by a flash of white lightning; beside it the lagoon shore with a floating market raft moored, yellow lanterns swinging and a white sheet flapping on a clothesline. No characters. [NEGATIVE]
```
"""
KF_EXTRA=[]
CAPCUT=[
 "**Sessiz çığlık:** P5 Sahne 2 ve P7 Sahne 1'de müziği 1 sn kes, nefes çekme efekti ekle.",
 "**♪ STOP:** P6 Sahne 3'ün son 3 sn'si tamamen sessiz.",
 "**Spiral çanı (yükselen):** P8 Sahne 2–3, parçalar çerçeveye otururken.",
 "**Nefes alan ışık:** P9 Sahne 1–2'de 3 sn'lik parlaklık döngüsü (keyframe: +15 / −15 parlaklık).",
 "**Ninni:** P9 Sahne 2'ye Bruno'nun 4 notalı ninnisi.",
]
VERT_NOTE="P5 Sahne 3, P7 Sahne 1, P8 Sahne 2."
YT="""**Başlık A:** Bruno & Zip · Night Ghost (Episode 9)
**Başlık B:** Something With Glowing Eyes Was Coming Up the Stairs | Bruno & Zip

**Açıklama:**
```
A stormy night, a power cut, an empty brass frame... and something glowing climbing the stairs. Bruno and Zip go ghost hunting with a frying pan and a wrench.
Bruno & Zip is a dialogue-free animated comedy for the whole family. Episode 9 of Season 1: SPIRAL.

#BrunoAndZip #Cartoon #Animation
```
**Etiketler:** bruno and zip, animated comedy, no dialogue cartoon, gorilla cartoon, raccoon inventor, spooky cartoon for kids, stormy night, friendship cartoon, silent comedy, 3d animation

**Yatay thumbnail (16:9):**
```
[STYLE LOCK] Night thumbnail, 16:9: [BRUNO] hiding behind tiny [ZIP], who raises a wrench bravely; on the stairs a small silhouette with two glowing eyes lit by white lightning; rain, warm lantern light. Spooky but cute. [NEGATIVE]
```
**Dikey thumbnail (9:16):**
```
[STYLE LOCK] Vertical 9:16 night thumbnail: two glowing eyes hanging upside down between dark palm trees at the top, [BRUNO] and [ZIP] hugging in fright at the bottom holding a frying pan and a wrench. [NEGATIVE]
```"""
CHECK="""| Işık | Mum turuncu, fener sarı, şimşek beyaz, turkuaz yalnız spiral parçalar. |
| Krank | P1–P3 tost makinesi; P4'ten itibaren fener. E10'da tost makinesine döner. |
| Kavanoz | P8'de kırılır; çerçeve 8/9, orta yuva boş. |
| Göçük tava | P5'ten itibaren Bruno'nun elinde. |
| Volkan | Yalnız P9 Sahne 3'te buhar teli (istisna). |"""

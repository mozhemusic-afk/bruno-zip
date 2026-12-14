import os as _os; exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'..','..','v3','eps','e09.py')).read())
SRC="S01E09_GECE_HAYALETI_Senaryo_V4.md"; FILE="S01E09_GECE_HAYALETI_Uretim_Paketi_V4.md"
EXTRA_CAST['frame']="The frame on the table: a round brass frame with nine empty spiral slots lying on the veranda table."
def S(i,j,t): PARTS[i]['scenes'][j]=t
PARTS[0]={'story':"At sunset the otter hangs white sheets on a line, the sloth's eyes catch the last light like two glowing dots, and Krank eyes an old lantern half-buried in the sand; then a storm hits, the windmill sparks and every light on the house goes out.",
 'prop':False,
 'lock':"DUSK LIGHTING: warm orange sunset in the first two scenes; in the third scene night storm lighting, lanterns soft yellow, lightning brief bright white. No turquoise light in this part. A faint dormant volcano on the far horizon in the first scene, no smoke.",
 'place':"Yüzen Pazar + koru + Gemi-Ev",'place_en':"the lagoon shore at sunset with the otter's floating market raft and a clothesline between two posts; the palm grove; the ship-hull house on stilts with its windmill tower.",
 'scenes':[
  ("Wide shot of the lagoon shore at sunset.",
   "0-4s: the otter hangs long white sheets on a line between two posts. 4-7s: Zip, riding home on Bruno's shoulder, waves to him. 7-10s: dark clouds appear on the horizon; the sheets billow in the wind.","a calm evening ukulele, the first gust","wind, flapping cloth"),
  ("Medium shot in the palm grove at dusk.",
   "0-4s: Bruno waves as he passes the sloth hanging upside down. 4-7s: the sloth's eyes catch the setting sun and glow like two bright dots. 7-10s: below, Krank walks past an old brass lantern half-buried in the sand and eyes it.","a sleepy harp, wind","rustling leaves"),
  ("Wide tracking shot of the ship-hull house at night in a rainstorm.",
   "0-4s: the storm hits; rain lashes the house and the windmill sails spin wildly. 4-7s: the windmill hub throws sparks and every lantern goes out. 7-10s: darkness; a lightning flash shows a big wooden crate tumbling to the end of the jetty.","storm, sparks, thunder","rain, sparks, thunder"),
 ]}
PARTS[1]['story']="Soaked, Bruno and Zip haul the crate in together, each pulling the other up when he slips; by candlelight it holds only an empty brass frame with nine spiral slots, which Zip lays in the middle of the veranda table; its back shows a map of the island, then the candle blows out."
S(1,1,("Close shot at the veranda table lit by a single candle.",
 "0-4s: by the light of one candle they open the crate. 4-7s: inside there is only an empty round brass frame with nine slots in a spiral; their faces fall. 7-10s: Zip lays the frame flat in the middle of the veranda table.","a soft curious celesta",""))
S(2,2,("Medium shot inside the dark workshop: Zip under a blanket, the jar on the shelf by the door to the veranda.",
 "0-4s: the jar glows turquoise by itself; the parts inside clink. 4-7s: the jar slides along the shelf toward the door to the veranda, all by itself. 7-10s: Zip's fur stands on end and he bolts out.","a clinking, then a spooky hit","clinks, a scurry"))
S(3,0,("Low shot on the wet sand.",
 "0-4s: rain fills Krank's toaster. 4-7s: he hops out and dives into the old brass lantern half-buried in the sand. 7-10s: the lantern's candle flickers to life, glowing warm yellow, Krank's silhouette inside.","rain, a small bassoon","rain, a flicker"))
S(3,1,("Medium shot on the dark veranda.",
 "0-4s: Zip dives into Bruno's hammock. 4-7s: outside the giant porthole, a turquoise light drifts past. 7-10s: they hug each other tight.","a heartbeat drum","rain, a heartbeat drum"))
S(4,0,("Wide shot on the veranda in the rain.",
 "0-4s: Bruno grabs the dented frying pan, Zip a wrench. 4-7s: they step out into the rain. 7-10s: Bruno tiptoes behind Zip, much too big to hide.","a sneaking pizzicato","rain"))
S(5,2,("Low shot toward the stairs of the ship-hull house.",
 "0-4s: they walk back home. 4-7s: a soft tapping climbs the stairs toward them; a glow. 7-10s: they freeze; the music drains away, leaving only a rising heartbeat drum.","the music drains to a rising heartbeat drum","tapping, a heartbeat"))
S(6,1,("Medium close-up of Zip.",
 "0-5s: trembling Zip raises the wrench high. 5-10s: he takes one brave step forward; Bruno's big hand rests on his shoulder.","the heartbeat speeds up","a heartbeat"))
PARTS[7]['story']="Krank's lantern lights the deck: the jar has rolled across the wet planks to the foot of the table and strains up toward the frame on it; it cracks, the eight glowing parts swirl in a spiral wind, and this time Bruno does not hide but curls himself around Zip as a shield; the parts click into the frame, leaving the center empty."
S(7,0,("Wide shot of the veranda lit by Krank's lantern, the frame lying on the table.",
 "0-4s: Krank's lantern lights the deck: the turquoise glow is still there. 4-7s: the jar has rolled across the wet planks to the foot of the table. 7-10s: it strains toward the frame on the table, trembling and lifting slightly off the deck.","a humming resonance","a low hum"))
S(7,1,("Low shot on the veranda.",
 "0-3s: the jar cracks; eight glowing parts fly out and spin in a spiral. 3-6s: wind, cushions fly up. 6-10s: this time Bruno does not hide: he curls his big body around Zip like a shield; Krank clings to Bruno's toe.","a rising magical swirl","wind, a crack, swirling"))
NEW=NEW.replace("**Yeni","**Yeni (V4):** Akşam sahneleri (P1A–B): Peanut'ın çamaşır ipi, Snooze'un ışıkta parlayan gözleri, kumdaki eski fener. Çerçeve P2B'den itibaren veranda masasında.\n\n**Yeni",1) if "**Yeni" in NEW else NEW+"\n**Yeni (V4):** Akşam sahneleri (P1A–B), çerçeve P2B'den itibaren veranda masasında.\n"
CAPCUT=[c for c in CAPCUT if "STOP" not in c]+["**Kalp atışı (♪STOP yerine):** P4 Sahne 2, P6 Sahne 3 ve P7 Sahne 2'de kalp atışı davulu; model üretmezse CapCut'ta ekle.","**P1 ışık geçişi:** Gün batımı → fırtına gecesi geçişi P1 Sahne 3'ün başında sert kesmeyle olur."]
CHECK=CHECK.replace("P1–P3 tost makinesi; P4'ten itibaren fener.","P1–P4A tost makinesi (P1B'de fenere göz atar); P4A'dan itibaren fener.")+"""
| Çerçeve | P2B'den itibaren veranda masasında. |
| Bruno | P7A'da Zip'in arkasına saklanır; P8B'de Zip'e kalkan olur. |"""

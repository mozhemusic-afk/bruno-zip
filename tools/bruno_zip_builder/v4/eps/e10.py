import os as _os; exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'..','..','v3','eps','e10.py')).read())
SRC="S01E10_SPIRAL_Senaryo_V4.md"; FILE="S01E10_SPIRAL_Uretim_Paketi_V4.md"
EXTRA_CAST['water-wings']="Zip's old water-wings: two little tin-can floats with straps, far too small for Bruno's arms."
EXTRA_CAST['rope']="The rope: one long coil of thick rope bought from the otter; each end is knotted to one raft."
def S(i,j,t): PARTS[i]['scenes'][j]=t
PARTS[3]['story']="Each secretly builds a raft for the other, hiding badly; Zip takes his old water-wings off the wall and tucks them into Bruno's raft as a gift; at the otter's market Bruno buys a coil of rope and Zip takes the other end of the same rope, and the otter understands and sighs."
PARTS[3]['place']="kumsal + atölye + Yüzen Pazar"; PARTS[3]['place_en']="the beach and the back of Zip's orange workshop at the ship-hull house; also "+P_MARKET
PARTS[3]['prop']=False
S(3,1,("Medium shot behind the workshop.",
 "0-4s: Zip secretly builds a junk raft, Bruno-sized, from barrels and old doors. 4-7s: he takes his old tin-can water-wings off the wall, looks at them for a moment and tucks them into the raft: a gift. 7-10s: Bruno walks by; Zip dives under the raft to hide.","a sneaking pizzicato","hammering, a soft clank"))
S(3,2,("Medium shot of the otter's floating market raft.",
 "0-4s: Bruno comes first and buys a coil of rope from the otter. 4-7s: then Zip comes and takes the other end of the same coil. 7-10s: the otter looks at both of them, follows the rope with his eyes, understands and sighs.","a market bell, an understanding oboe","a bell, a sigh"))
PARTS[4]['story']="On both sides of the ship-hull house the two of them tug the same rope without understanding why, shrug, and each knots his end to his own raft, so the rope now links both rafts; Bruno makes a perfect spiral pancake and Zip a tiny music box as farewell gifts; the sloth begins a very slow goodbye wave."
PARTS[4]['place_en']=PLACE_EN+" Also: the palm grove beside the beach."
S(4,0,("Wide shot of both sides of the ship-hull house: Bruno's raft on the beach on the left, Zip's raft behind the workshop on the right, one rope running under the house between them.",
 "0-4s: Bruno and Zip, each on his own side of the house, tug the same rope back and forth without understanding why. 4-7s: both shrug and knot their end firmly to their own raft. 7-10s: the rope now runs under the house from one raft to the other; neither of them sees it.","a puzzled comic tug","rope creaking"))
S(4,1,("Cross-cut between the veranda and the workshop.",
 "0-5s: on the veranda Bruno makes a perfect pancake, lays banana slices in a spiral with tweezers, and wipes away a tear. 5-10s: in the workshop Zip builds a tiny wooden music box and opens it: a soft, slightly wobbly four-note lullaby.","a tender music box lullaby","a tiny crank"))
S(4,2,("Medium shot in the palm grove: the sloth hanging from a branch.",
 "0-5s: the sloth looks toward the jetty. 5-10s: very slowly he raises his arm and begins an extremely slow goodbye wave.","a sleepy, sad harp",""))
PARTS[5]['story']="Each drags a raft to the jetty and they meet; they understand, and the music stops; they swap gifts and seat each other on the rafts, Bruno sets the device next to the pancake and Krank sneaks aboard; they push off, and the rope between the rafts quietly unspools under the water."
S(5,2,("Wide shot from the jetty over the sea.",
 "0-4s: they push the rafts off. 4-7s: the two rafts drift apart along the light path; the rope between them quietly unspools under the water. 7-10s: the music box plays; both of them are crying.","the music box lullaby, waves","waves"))
PARTS[6]['story']="Out at sea Krank paddles home in his toaster; Zip watches him, looks at the pancake and at Bruno's raft, then dives in and dog-paddles toward Bruno; Bruno sees tiny Zip in open water, finds Zip's old water-wings on his raft, squeezes them onto his huge arms and jumps in, bobbing up like a cork."
S(6,1,("Close shot of Zip, then medium shot on his raft.",
 "0-4s: Zip watches Krank go. 4-7s: he looks at the pancake, then across at Bruno's raft. 7-10s: he stands up, dives in and dog-paddles hard toward Bruno.","a determined rising theme","a splash"))
S(6,2,("Medium shot on Bruno's raft, then wide over the water.",
 "0-3s: Bruno sees tiny Zip swimming in open water; panic. 3-7s: on his raft he finds Zip's old tin-can water-wings and squeezes them onto his huge arms; they are far too small. 7-10s: holding the music box, he jumps in and pops straight back up like a cork, bobbing with his head well above the water.","a heartbeat drum, then a comic bloop and a relieved note","a big splash, a bloop"))
PARTS[7]={'story':"Bruno kicks his feet the way the otter taught them, clumsy but moving, while Zip swims toward him and the little gull circles above to show the way; they meet in open water and Bruno cups Zip in his hand; then the rope between them snaps tight and rises out of the water, and they see it runs from Bruno's raft to Zip's raft: the same rope; they burst out laughing.",
 'place':"açık deniz",'place_en':P_SEA,'prop':False,
 'scenes':[
  ("Water-level shot in the open sea.",
   "0-4s: Bruno, bobbing in the tiny water-wings, kicks his feet like the otter taught them and moves clumsily forward. 4-7s: Zip swims toward him from the other side. 7-10s: the little gull circles above, showing the way.","a heroic but comic march","splashing, kicking"),
  ("Two-shot at water level.",
   "0-4s: they meet in the open water. 4-7s: Bruno scoops Zip into his hand. 7-10s: he rests his forehead against Zip's; thanks to the water-wings they bob together on the waves.","a swelling warm chord","waves"),
  ("Wide shot, then medium shot.",
   "0-4s: the rope between them suddenly snaps tight and rises out of the water, splashing them both. 4-7s: they follow it with their eyes: one end to Bruno's raft, the other to Zip's raft. 7-10s: they understand: the same rope; they burst out laughing.","a twang, laughter, a joyful theme","a rope twang, laughter"),
 ]}
PARTS[8]={'story':"The current pulls Zip's raft with the shiny device along the light path, dragging Bruno's raft with it; the tall gull spots the shiny device and grabs the rope in his beak; the chubby gull and the little gull grab it too, the otter pushes from behind, and Bruno and Zip pull hand over hand until the two rafts bump together; on the beach the wet music box still plays, wobbly.",
 'place':"açık deniz + kumsal",'place_en':P_SEA+" Also: the beach below the ship-hull house.",
 'scenes':[
  ("Wide shot over the open sea.",
   "0-4s: the current pulls Zip's raft, with the glowing device on it, away along the light path; the tight rope drags Bruno's raft after it. 4-7s: high above, the tall gull spots the shiny device. 7-10s: he dives and grabs the rope in his beak and pulls.","an urgent rising theme","waves, a gull cry"),
  ("Wide shot over the water.",
   "0-4s: the chubby gull and the little gull grab the rope too. 4-7s: the otter, floating on his back, pushes a raft from behind; Bruno and Zip pull the rope hand over hand. 7-10s: the two rafts slowly come together and bump with a solid thud; the chubby gull takes a bite of the pancake.","a rhythmic pulling march, a solid thud","rope creaking, a wooden thud, a munch"),
  ("Wide shot of the beach.",
   "0-4s: the two linked rafts reach the shore. 4-7s: Bruno opens the wet music box; it keeps playing, wobbly. 7-10s: Zip lifts the device off his raft.","a wobbly music box lullaby","dripping, a wobbly melody"),
 ]}
CAPCUT=[
 "**Spiral çanı:** P1 Sahne 2 (uzun), P1 Sahne 3 (tam akor), P10 Sahne 3 (son kez).",
 "**♪ STOP (sezonda 3/3, sonuncu):** Yalnız P6 Sahne 1'in son 3 sn'si tamamen sessiz (yalnız dalga). P7 Sahne 3'te ♪STOP yok: kalp atışı davulu → komik 'bloop'.",
 "**Müzik kutusu ninnisi:** P5 Sahne 2, P6 Sahne 3, P9 Sahne 3, P10 Sahne 2; hafif titrek.",
 "**Vibrato:** P9 Sahne 3'te ıslak müzik kutusu ninnisine vibrato.",
 "**İp 'twang':** P8 Sahne 3'te gerilen ipe tok bir tel sesi.",
 "**Son kare:** P10 Sahne 3, E01 P1 Sahne 1 ile yan yana kontrol et; 2 sn bekle, siyaha geç.",
]
UW=None
NEW=NEW+"""

**Yeni (V4):**
- **Kolluklar:** Zip'in eski teneke kollukları (E07'den); P4B'de Bruno'nun salına konur, P7C'de Bruno'nun kollarında.
- **Aynı ip:** Tek kangal kalın ip; iki ucu iki sala düğümlü (P5A). P6C'de su altında açılır, P8C'de gerilip sudan çıkar.
- **Deniz dibi sahnesi kaldırıldı:** Bruno hiç batmaz.
"""
CHECK=CHECK.replace("| Müzik kutusu | P5 yapılır; P6 Bruno'ya geçer; P8 göğsünde; P9 ıslak, titrek çalar. |","| Müzik kutusu | P5 yapılır; P6 Bruno'ya geçer; P7C'de elinde atlar; P9C ıslak, titrek çalar. |")+"""
| Kolluklar | P4B Bruno'nun salına; P7C–P9 Bruno'nun kollarında. |
| İp | P4C alınır; P5A iki sala düğümlenir; P8C ortaya çıkar; P9B herkes çeker. |
| Bruno | Hiç batmaz; başı hep su üstünde. |"""

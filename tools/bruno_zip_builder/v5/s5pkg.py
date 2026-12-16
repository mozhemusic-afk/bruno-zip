"""V5 üretim paketi üreticisi: V4 senaryo ve sahne verisi + Sinematik Kamera Akışı.

Kaynak standart: docs/BRUNO_ZIP_CANON/06_Cinematic_Camera_Flow.md
Kullanım (depo kökünden):
    python3 tools/bruno_zip_builder/v5/s5pkg.py tools/bruno_zip_builder/v4/eps/e*.py
Çıktı: docs/BRUNO_ZIP_S01_V5/PAKETLER/*_Uretim_Paketi_V5.md
"""
import re, sys, os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'v3'))
sys.path.insert(0, os.path.join(HERE, '..', 'v4'))
import s3pkg as B
import s4pkg as V4

OUT = os.path.join(ROOT, 'docs', 'BRUNO_ZIP_S01_V5') + os.sep
fmt = V4.fmt

# ---------------------------------------------------------------- sabit bloklar
STYLE = ("Premium stylized 3D animated family comedy, soft rounded shapes, fluffy stylized fur with warm rim light, "
         "big expressive eyes, bright tropical colours with turquoise shadows. Silent physical comedy. "
         "16:9 widescreen, main characters and key action in the central third of the frame.")
RULES = """CINEMATOGRAPHY AND DIRECTING RULES:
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
- 16:9 widescreen cinematic composition."""
NEG = ("No text, no letters, no numbers, no logos, no watermark, no subtitles, no speech bubbles. "
       "No clothing on the animals except the listed accessories. No realistic or scary gorilla, no bared fangs, no horror. "
       "No extra characters. No photorealism, no anime style, no 2D flat style. "
       "Bruno only grunts, hums and sighs, Zip only chirps; no words, no speech, no singing. "
       "Chalk drawings are pictures only. Bruno always stays awake and alert with his eyes open.")

# §5 bölüm temposu: (karakter TR, karakter EN, hedef plan aralığı)
TEMPO = {
    1: ("Hızlı, merak uyandırıcı", "fast and curious", (10, 12)),
    2: ("Sakin, karakter odaklı", "calm and character-focused", (6, 8)),
    3: ("Komik yakın çekimler", "comic close-ups", (8, 10)),
    4: ("Dinamik takip", "dynamic tracking", (8, 10)),
    5: ("Sinematik keşif", "cinematic discovery", (6, 8)),
    6: ("Abartılı fiziksel komedi", "exaggerated physical comedy", (8, 10)),
    7: ("Gerilim ve beklenti", "tension and anticipation", (6, 8)),
    8: ("Hızlı kovalamaca / hızlı aksiyon", "fast chase and action", (10, 12)),
    9: ("Büyük final (S1–S2) + komik ters köşe (S3)", "big cinematic finale, then a comic twist", (8, 10)),
    10: ("Komik ters köşe", "comic twist", (6, 8)),
}

# ---------------------------------------------------------------- kamera planlayıcı
def has(t, *words):
    return any(re.search(r'\b' + w, t) for w in words)

def subj(beat):
    """Bir vuruşun öznesi (ilk kelimeler), whip pan / reaction kararları için."""
    m = re.match(r"\s*(the \w+(?: \w+)?|\w+)", beat.lower())
    return m.group(1) if m else ''

def short(beat, n=160):
    s = beat.split('; ')[0].strip().rstrip('.')
    if len(s) > n:
        s = s[:n].rsplit(' ', 1)[0]
    return s

def pick(beat, setup, k, nbeats, sc, part, prev, prev_subj, crash_used, last_of_part):
    t = beat.lower(); su = setup.lower()
    who = subj(beat)
    # 1) partın ilk planı
    if sc == 0 and k == 0:
        if has(su, 'wide', 'establish') or part in (1, 5, 9):
            return 'ESTABLISHING SHOT', 'wide establishing shot, slow controlled dolly forward to set up character positions'
        return 'MEDIUM SHOT', 'medium shot with a slow controlled dolly forward, establishing who is where'
    # 1b) sahnenin ilk planı: V4 kadrajını izler
    if k == 0:
        if has(su, 'underwater') and has(su, 'wide'):
            return 'WIDE SHOT', 'wide underwater shot, slow drift forward'
        if su.startswith('wide tracking') or su.startswith('tracking'):
            return 'TRACKING SHOT', 'wide smooth lateral tracking shot, consistent screen direction'
        if su.startswith('wide') or su.startswith('two-shot') or 'two-shot' in su[:20]:
            return 'WIDE SHOT', 'wide shot, steady, whole space and every character readable'
        if su.startswith('low'):
            return 'LOW ANGLE', 'low angle shot at ground level'
        if su.startswith('high'):
            return 'HIGH ANGLE', 'high angle shot looking down'
        if su.startswith('close') or su.startswith('insert') or su.startswith('extreme'):
            return 'CLOSE-UP', 'close-up, steady, subtle push-in'
        if su.startswith('cross-cut'):
            return 'MEDIUM SHOT', 'medium shot, then hard cuts between the two places'
        if su.startswith('water-level') or 'water level' in su[:30]:
            return 'TRACKING SHOT', 'low tracking shot at water level'
    # 2) partın son planı: merak
    if last_of_part and not has(t, 'falls', 'topples', 'flops', 'flips', 'tumbles', 'crashes', 'lands'):
        if who and prev_subj and who != prev_subj and has(t, 'snicker', 'laugh', 'cheer', 'nods', 'covers', 'sulk', 'claps', 'bows', 'giggl'):
            return 'WHIP PAN', 'fast whip pan to the other character for the reaction, then hold'
        if has(t, 'far away', 'in the background', 'outside', 'on the horizon', 'storm', 'appears', 'distance'):
            return 'RACK FOCUS', 'rack focus from the foreground to what waits in the background, hold'
        return 'QUICK DOLLY OUT', 'quick dolly out revealing the wider situation, ending on visual anticipation'
    # 3) kurallar
    if has(t, 'only reaches', 'only up to', 'turns out', 'it is just', 'revealing', 'nothing happens', 'does not move'):
        return 'DOLLY OUT', 'dolly out revealing the comic truth, then hold still'
    if has(t, 'falls', 'topples', 'flops', 'flips', 'tumbles', 'crashes', 'slips', 'sinks', 'lands', 'knocks', 'drops into', 'plop', 'thud'):
        return 'STATIC COMEDY SHOT', 'locked-off static wide shot, the whole physical gag clearly visible'
    if has(t, 'runs', 'sprints', 'chases', 'races', 'bounds', 'rolls', 'zooms', 'swims', 'paddles', 'flies', 'dives', 'scuttles', 'rushes', 'carries', 'pedals', 'rides', 'walks through', 'drives', 'wades', 'floats by', 'flails'):
        return 'TRACKING SHOT', 'smooth lateral tracking shot following the action, consistent screen direction'
    if has(t, 'swells', 'grows', 'giant', 'huge', 'towers', 'as big as', 'enormous', 'looms'):
        return 'LOW ANGLE', 'low angle shot making it look huge'
    if not crash_used and has(t, 'freezes', 'puffs up', 'jumps', 'leaps', 'gasps', 'snap', 'shock', 'suddenly', 'eyes go huge', 'jaw drops', 'startle'):
        return 'CRASH ZOOM', 'fast crash zoom onto the face for the surprise'
    if has(t, 'eyes', 'eyebrows', 'blinks', 'gulps', 'stares', 'smiles', 'grin', 'tear', 'wink', 'frowns', 'squints'):
        return 'EXTREME CLOSE-UP', 'extreme close-up on the eyes and face, subtle push-in'
    if has(t, 'draws', 'chalk', 'turns the frame', 'holds out', 'holds up', 'shows (him|her|them|bruno|zip)'):
        return 'OVER THE SHOULDER', 'over-the-shoulder shot onto what is in the paws'
    if has(t, 'looks at', 'looks up', 'looks down', 'sees', 'spots', 'gazes', 'peers', 'watches', 'notices', 'stares at'):
        return ('POV SHOT', 'point-of-view shot from the character, then hold') if prev == 'OVER THE SHOULDER' else \
               ('OVER THE SHOULDER', 'over-the-shoulder shot toward what the character sees, rack focus onto it')
    if has(t, 'trembl', 'shiver', 'helpless', 'alone', 'stuck', 'trapped', 'tiny', 'too short', 'cannot'):
        return 'HIGH ANGLE', 'high angle shot looking down, showing how small and stuck the character feels'
    if has(t, 'spins', 'wobbles', 'chaos', 'everything', 'storm', 'lashes', 'tilts', 'shakes', 'sparks'):
        return 'DUTCH ANGLE', 'tilted dutch angle for the loss of balance'
    if has(t, 'slowly', 'creeps', 'tiptoe', 'sneak', 'reaches', 'holds (his|her) breath', 'approaches', 'aims', 'closer'):
        return 'DOLLY IN', 'steady dolly in as the tension rises'
    if has(t, 'discover', 'wonder', 'glows', 'opens one eye', 'reef', 'spiral'):
        return 'ORBIT SHOT', 'slow orbit around the moment of discovery'
    if who and prev_subj and who != prev_subj and has(t, 'snicker', 'laugh', 'cheer', 'nods', 'covers', 'sulk', 'claps', 'bows', 'shrugs', 'waves'):
        return 'WHIP PAN', 'fast whip pan to the other character, reaction'
    if has(t, 'snicker', 'laugh', 'cheer', 'nods', 'covers', 'sulk', 'claps', 'bows', 'sighs', 'shrugs', 'smile'):
        return 'REACTION CUT', 'hard cut to a reaction close-up, hold for comedic timing'
    return 'MEDIUM SHOT', 'medium shot, steady readable framing'

def beats_of(text):
    out = []
    for m in re.finditer(r'(\d+)-(\d+)s: (.*?)(?=\s\d+-\d+s: |$)', text, re.S):
        out.append((int(m[1]), int(m[2]), m[3].strip()))
    return out or [(0, 10, text.strip())]

def plan_part(pp, part):
    lo, hi = TEMPO[part][2]
    scenes = []
    for si, (setup, beats, mus, snd) in enumerate(pp['scenes']):
        scenes.append([setup, beats_of(beats), mus, snd])
    total = sum(len(s[1]) for s in scenes)
    shots = []; prev = None; prev_subj = None; crash = False
    for si, (setup, bl, mus, snd) in enumerate(scenes):
        base = si * 10
        units = list(bl)
        # sakin partlarda: sahnenin ilk iki vuruşu tek plan (hedef 6–8)
        if total > hi and len(units) >= 3 and not any(has(u[2].lower(), 'falls', 'topples', 'flips', 'slips', 'tumbles', 'crashes') for u in units[:2]):
            a, b = units[0], units[1]
            units = [(a[0], b[1], a[2].rstrip('.') + '; then ' + b[2])] + units[2:]
            total -= 1
        # hızlı partlarda: iki eylemli uzun vuruşu ikiye böl (hedef aralığa ulaşana kadar)
        exp = []
        for (a, b, txt) in units:
            parts_ = [x.strip() for x in txt.split('; ')]
            if total < lo and b - a >= 3 and len(parts_) >= 2 and not (si == 0 and a == 0):
                mid = a + max(1, round((b - a) * len(parts_[0]) / max(1, len(txt))))
                mid = min(max(mid, a + 1), b - 1)
                exp += [(a, mid, parts_[0]), (mid, b, '; '.join(parts_[1:]))]
                total += 1
            else:
                exp.append((a, b, txt))
        units = exp
        for k, (a, b, txt) in enumerate(units):
            last = (si == len(scenes) - 1 and k == len(units) - 1)
            typ, cam = pick(txt, setup, k, len(units), si, part, prev, prev_subj, crash, last)
            if k > 0 and typ == prev and typ in ('REACTION CUT', 'CRASH ZOOM', 'WHIP PAN', 'EXTREME CLOSE-UP', 'DOLLY IN', 'MEDIUM SHOT', 'HIGH ANGLE', 'LOW ANGLE', 'TRACKING SHOT'):
                typ, cam = ('MEDIUM CLOSE-UP', 'medium close-up, steady, faces and hands readable') if typ != 'MEDIUM CLOSE-UP' else ('MEDIUM SHOT', 'medium shot, steady readable framing')
            if typ == 'CRASH ZOOM': crash = True
            shots.append(dict(a=base + a, b=base + b, typ=typ, cam=cam, txt=txt, sc=si, mus=mus))
            prev = typ
            prev_subj = subj(txt)
    return scenes, shots

# ---------------------------------------------------------------- diğer başlıklar
CHAR_FACE = {
    'Bruno': "Bruno: gentle amber eyes and soft brows; fear shows as wide open eyes and trembling brows, never closed eyes",
    'Zip': "Zip: quick bright turquoise eyes, goggles click down when he gets an idea, ears flatten when worried",
    'Krank': "Krank: grumpy squint, eye stalks droop when sad and shoot up when greedy",
    'otter': "the otter: big easy grin, whiskers twitch with excitement",
    'sloth': "the sloth: sleepy half-closed eyes and a slow gentle smile",
    'tall gull': "the tall gull: smug half-closed eyes",
    'chubby gull': "the chubby gull: cheeks always full, blank chewing face",
    'little gull': "the little gull: shy wide eyes, peeks from behind feathers",
}
CHAR_BODY = {
    'Bruno': "Bruno: big slow careful movements, knuckles on the ground, freezes stiff when scared",
    'Zip': "Zip: fast hops and darting steps, ringed tail puffs up when startled, hands on hips when proud",
    'Krank': "Krank: sideways scuttle, claws folded when sulking",
    'otter': "the otter: relaxed and floppy, floating on his back",
    'sloth': "the sloth: every movement extremely slow, hanging upside down",
    'gull': "the gulls: puffed chests, waddles, wing flaps",
}
EMO = r'(trembl|shiver|smil|grin|frown|gulp|blink|stare|gaz|eyes|eyebrow|tail puffs|puffs up|sulk|proud|delight|embarrass|longing|wonder|fear|scared|happy|furious|nervous|hug|nods|sigh|giggl|laugh|snicker)'

def present(txt):
    t = txt
    out = []
    for k in ['Bruno', 'Zip', 'Krank']:
        if k in t: out.append(k)
    tl = t.lower()
    for k in ['otter', 'sloth', 'tall gull', 'chubby gull', 'little gull']:
        if k in tl: out.append(k)
    return out

def faces(pp, chars):
    emo = []
    for si, (setup, beats, mus, snd) in enumerate(pp['scenes']):
        for a, b, x in beats_of(beats):
            for cl in re.split(r'[;.] ', x):
                if re.search(EMO, cl.lower()) and len(emo) < 4 and not any(e.startswith(f"S{si}|") for e in emo):
                    emo.append(f"S{si}|{si*10+a:02d}-{si*10+b:02d}s {cl.strip().rstrip('.')}")
    base = "; ".join(CHAR_FACE[c] for c in chars if c in CHAR_FACE)
    return base + (". Key moments: " + "; ".join(e.split('|', 1)[1] for e in emo) + "." if emo else ".")

def bodies(chars):
    keys = []
    for c in chars:
        k = 'gull' if 'gull' in c else c
        if k in CHAR_BODY and CHAR_BODY[k] not in keys: keys.append(CHAR_BODY[k])
    return "; ".join(keys) + "."

def timing(shots):
    gags = [s for s in shots if s['typ'] in ('STATIC COMEDY SHOT', 'DOLLY OUT')]
    rx = [s for s in shots if s['typ'] in ('REACTION CUT', 'EXTREME CLOSE-UP', 'CRASH ZOOM', 'WHIP PAN', 'DOLLY OUT')]
    out = ["Every gag runs setup, action, reaction; each action finishes before the next starts."]
    for g in gags[:3]:
        out.append(f"Punchline {g['a']:02d}-{g['b']:02d}s: camera locked, gag fully visible.")
    for r in rx[:3]:
        out.append(f"Reaction {r['a']:02d}-{r['b']:02d}s: hold the face at least two seconds.")
    out.append(f"Last beat {shots[-1]['a']:02d}-{shots[-1]['b']:02d}s leaves a question for the next part.")
    return " ".join(out)

PHYS = [
    (r'\b(falls|topples|flops|tumbles|thud|lands)', "squash and stretch on every fall and landing, a small bounce after impact"),
    (r'\b(splash|water|sea|lagoon|waves?|swim|dive)', "big round cartoon splashes and droplets, floating objects bob on the surface"),
    (r'\b(underwater|reef)', "slow rising round bubbles, gentle underwater drift on fur and fins"),
    (r'\bbubbles?', "big round cartoon bubbles that pop at the surface"),
    (r'\b(swells|grows|giant|shrinks)', "smooth elastic growing and shrinking with a little overshoot and settle"),
    (r'\b(runs|sprints|chases|bounds|races|zooms)', "anticipation crouch before each run, stretched poses at full speed, skid stops"),
    (r'\b(spins|wobbles|rolls)', "wobbly rotation that settles with damping, no random spinning"),
    (r'\b(sparks|storm|wind|rain|lightning)', "wind pushes fur and cloth in one direction, rain streaks stay consistent"),
    (r'\b(tail puffs|puffs up|fur puffs)', "fur and tail puff up in one quick pop and slowly settle"),
]

def physics(txt):
    t = txt.lower()
    out = [d for r, d in PHYS if re.search(r, t)]
    return "; ".join(out[:4] or ["light cartoon follow-through on every movement, weight and balance always readable"]) + "."

def lighting(E, pp, txt):
    lock = pp.get('lock', E.LOCK)
    if 'LIGHTING' in lock:
        return lock
    t = (txt + ' ' + pp.get('place_en', E.PLACE_EN)).lower()
    if 'night' in t or 'moon' in t or 'candle' in t or 'lantern' in t:
        base = "Night: warm orange candle and soft yellow lantern light as key, cool blue moonlight fill, brief white lightning flashes"
    elif 'underwater' in t or 'reef' in t:
        base = "Underwater: shafts of sunlight from above, moving turquoise caustics on sand and fur"
    elif 'sunset' in t or 'dusk' in t:
        base = "Golden sunset key light from the side, long soft shadows, turquoise sky fill"
    elif 'storm' in t:
        base = "Overcast storm light, dark clouds, flat cool fill with brief bright flashes"
    else:
        base = "Bright tropical sun as warm key light from screen left, turquoise sky fill, soft rim light on fur"
    if 'workshop' in t:
        base += "; inside the workshop warm orange light through the round hatch"
    return base + ". " + pp.get('lock', E.LOCK)

def split_cast(cs):
    m = re.search(r'Place \(Image 4\): (.*?)(?= [A-Z][\w ]*\(Image \d+\):| Island neighbours| Prop \(| Also:|$)', cs)
    place = m.group(1).strip() if m else ''
    chars = cs.replace(f"Place (Image 4): {place}", "").replace("CAST: ", "").replace("  ", " ").strip()
    return chars, place

BAD = (r'(?:[^\x00-\x7f])|\bsuck|\bswallow|\bbang|\bbulg|\bties?\b|\btied\b|\blick|squirt|explo|\bdies\b|\bdead\b|'
       r'\bfaint(?:s|ed|ing)\b|passes out|drown|unconscious|slow motion|slow-motion|rewind|fast-forward|reverse playback|'
       r'\bkill|scream|Gak|Tombul|Minno|Fistik|Uyusuk|Minik|\bfrozen in time|Grizzy|MrBeast|Music:')

def part_prompt(E, p, pp, nxt, scenes, shots, cs_chars, place):
    allt = " ".join(" ".join(s[:2]) for s in pp['scenes']) + " " + pp['story']
    chars = present(allt)
    if 'Bruno' not in chars: chars.insert(0, 'Bruno')
    if 'Zip' not in chars: chars.insert(1, 'Zip')
    L = []
    L.append(f"SCENE ID: {E.CODE[3:]}-P{p['n']}, scenes S1-S3.")
    L.append(f"DURATION: 30 seconds, 3 scenes x 10 seconds, 1080p, 16:9. {len(shots)} camera setups, joined by hard cuts.")
    L.append(f"VISUAL STYLE: {STYLE} Camera mood of this part: {TEMPO[p['n']][1]}.")
    L.append(f"CHARACTER CONSISTENCY: {cs_chars} Every character stays identical to the references in every shot; nobody changes size or shape between cuts.")
    L.append(f"ENVIRONMENT: {place} The layout of the place stays the same in every shot.")
    sa = ["STORY ACTION: " + pp['story']]
    for i, (setup, bl, mus, snd) in enumerate(scenes):
        sa.append(f"S{i+1} {i*10:02d}-{i*10+10:02d}s ({setup.rstrip('.')}): " + " ".join(f"{i*10+a:02d}-{i*10+b:02d}s {x}" for a, b, x in bl))
    L.append("\n".join(sa))
    cf = ["CINEMATIC CAMERA FLOW:"]
    for j, s in enumerate(shots):
        if j and s['sc'] != shots[j-1]['sc']: cf.append("HARD CUT.")
        cf.append(f"{s['a']:02d}-{s['b']:02d}s {s['typ']}: {s['cam']}; {short(s['txt'])}.")
    L.append("\n".join(cf))
    L.append("FACIAL EXPRESSIONS: " + faces(pp, chars))
    L.append("BODY LANGUAGE: " + bodies(chars))
    L.append("COMEDY TIMING: " + timing(shots))
    L.append("ANIMATION PHYSICS: " + physics(allt))
    L.append("LIGHTING: " + lighting(E, pp, allt))
    snd = [f"S{i+1}: {s[3]}" for i, s in enumerate(pp['scenes']) if s[3]]
    L.append("SOUND DESIGN: " + ("; ".join(snd) + ". " if snd else "") + "Sound effects only, clear cartoon foley, no music.")
    prev_end = "the previous part's last frame" if p['n'] > 1 else "the cold open after the hook"
    cont = f"CONTINUITY: Starts on the KF-P{p['n']} keyframe, matching {prev_end}. Ends on: {short(shots[-1]['txt'], 90)}."
    if nxt: cont += f" The next part opens on: {nxt['scenes'][0][0].rstrip('.')}."
    L.append(cont)
    L.append("NEGATIVE PROMPT: " + NEG)
    L.append(RULES)
    pr = "\n\n".join(L)
    bad = re.findall(BAD, pr)
    assert not bad, (E.CODE, p['n'], set(bad))
    return pr

def capcut_notes(p, pp, shots):
    out = []
    mus = [f"S{i+1}: {s[2]}" for i, s in enumerate(pp['scenes']) if s[2]]
    out.append("**Müzik (prompt'ta yok, burada eklenir):** " + " · ".join(mus) + ".")
    keep = []
    for sc in range(3):
        ss = [s for s in shots if s['sc'] == sc]
        pref = [s for s in ss if s['typ'] in ('ESTABLISHING SHOT', 'STATIC COMEDY SHOT', 'TRACKING SHOT', 'QUICK DOLLY OUT', 'RACK FOCUS', 'LOW ANGLE')]
        pick2 = (pref + [s for s in ss if s not in pref])[:2]
        keep.append(f"S{sc+1}: " + " + ".join(f"{s['typ'].lower()} ({s['a']:02d}-{s['b']:02d}s)" for s in sorted(pick2, key=lambda s: s['a'])))
    out.append("**Tutarlılık bozulursa (sahne başına 2 plan):** " + " · ".join(keep) + ". Kalan yakın plan, crash zoom ve tepki planları CapCut'ta aynı kliplerden punch-in ile yapılır.")
    mv = [f"{s['a']:02d}-{s['b']:02d}s" for s in shots if s['typ'] in ('TRACKING SHOT', 'WHIP PAN', 'ORBIT SHOT', 'QUICK DOLLY OUT')]
    if mv: out.append("**Dikey 9:16 anahtar kareli kırpma:** " + ", ".join(mv) + ".")
    cz = [s for s in shots if s['typ'] == 'CRASH ZOOM']
    if cz: out.append(f"**Crash zoom ({cz[0]['a']:02d}-{cz[0]['b']:02d}s):** Üretimde zayıf çıkarsa CapCut'ta 3–4 karelik hızlı zoom ile yap.")
    return out

# ---------------------------------------------------------------- paket
def build(path):
    spec = importlib.util.spec_from_file_location("ep", path); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
    fields, parts, hook = V4.screen(E.SRC)
    TEMPO[9] = (("Büyük sinematik final", "big cinematic finale", (10, 12)) if len(parts) == 10 else
                ("Büyük final (S1–S2) + komik ters köşe (S3)", "big cinematic finale, then a comic twist", (8, 10)))
    assert len(parts) == len(E.PARTS), (E.CODE, len(parts), len(E.PARTS))
    body = 30 * len(parts); o = []
    v4file = E.FILE
    file5 = E.FILE.replace('_V4.md', '_V5.md')
    o.append(f"# BRUNO & ZIP · {E.CODE} {E.TITLE} · Üretim Paketi V5\n")
    o.append("**Statü:** PROPOSED (kullanıcı onayı bekliyor). Senaryo V4 ile aynı; yalnız üretim prompt'ları Sinematik Kamera Akışı standardına göre yeniden yazıldı.  ")
    o.append(f"**Kaynak:** `../../BRUNO_ZIP_S01_V4/{E.SRC}` · V4 paketi `../../BRUNO_ZIP_S01_V4/PAKETLER/{v4file}` (arşiv değil, CANON kalır) · Standart `../../BRUNO_ZIP_CANON/06_Cinematic_Camera_Flow.md` · Sanat Yönetimi (kilitler).  ")
    o.append(f"**Format:** {len(parts)} × 30 sn HappyWan partı = {body} sn gövde + 5 sn hook = **{fmt(body+5)}**. 1080p, 16:9, ses açık. Her part 3 sahne × 10 sn; sahne başına 2–4 plan.  ")
    o.append(f"**Hook (EN):** *{E.HOOK_EN}*\n\n---\n")
    o.append("## A · Bölüm özeti\n")
    for k in ['Logline', 'Ana motor', 'A-PLOT', 'B-PLOT', 'C-PLOT', 'Kaos zinciri', 'Kritik seçim', 'Doruk', 'Final', 'Sezon bağlantısı']:
        if k in fields: o.append(f"- **{k}:** {fields[k]}")
    o.append("\n---\n\n## B · Yeni unsurlar ve referans sayfaları\n\n" + E.NEW.strip() + "\n\n---\n")
    # kamera planlarını önce hesapla
    plans = []
    for p, pp in zip(parts, E.PARTS):
        plans.append(plan_part(pp, p['n']))
    o.append("## C · Kamera temposu (Sinematik Kamera Akışı §5)\n")
    o.append("| Part | Zaman | Kamera karakteri | Hedef plan | Bu pakette | Plan dizisi |\n|---|---|---|---|---|---|")
    for p, (sc, sh) in zip(parts, plans):
        tr, en, (lo, hi) = TEMPO[p['n']]
        seq = " → ".join(s['typ'].title().replace('Shot', '').strip() for s in sh)
        o.append(f"| P{p['n']} · {p['name']} | {p['a']}–{p['b']} | {tr} | {lo}–{hi} | {len(sh)} | {seq} |")
    o.append("\n---\n\n## D · Sahne listesi (V4 senaryosu)\n\n| Part | Sahne | Zaman | Kadraj (V4) | Olay | Risk |\n|---|---|---|---|---|---|")
    for p in parts:
        for s in p['scenes']:
            o.append(f"| P{p['n']} · {p['name']} | {s['id']} | {s['a']}–{s['b']} | {s['kad'].replace('|','/')} | {s['act'].replace('|','/')} | {s['risk'].replace('|','/')} |")
    o.append("\n---\n\n## E · Keyframe promptları (her partın ilk karesi)\n\n**Kullanım:** `[STYLE LOCK]` + `[FRAME LOCK]` + ilgili karakter kilitleri (Peanut/Snooze için R15/R16) + aşağıdaki satır + `[NEGATIVE]`. Referans: D0 ölçek sayfası ve bir önceki partın son karesi. İlk plan establishing ise keyframe geniş açıdan kurulur.\n")
    for p, pp, (sc, sh) in zip(parts, E.PARTS, plans):
        wide = "Wide establishing view. " if sh[0]['typ'] == 'ESTABLISHING SHOT' else ""
        o.append(f"**KF-P{p['n']} · {p['name']}**\n```\n{wide}{pp['scenes'][0][0]} Opening frame, characters in their starting poses, everything still.\n```\n")
    for kid, name, pr in getattr(E, 'KF_EXTRA', []): o.append(f"**{kid} · {name}**\n```\n{pr.strip()}\n```\n")
    o.append("---\n\n## F · HappyWan promptları (16 başlıklı format)\n")
    o.append("**Ayarlar:** 30 sn · 1080p · 16:9 · ses açık. İlk kare: o partın keyframe'i. Görsel sırası her partın başında. Prompt bloğu 1–15 numaralı başlıkları içerir; 16 numaralı CapCut notları bloğun altındadır.\n")
    lens = []
    for i, (p, pp, (sc, sh)) in enumerate(zip(parts, E.PARTS, plans)):
        txt = " ".join(" ".join(s[:2]) for s in pp['scenes']) + " " + pp['story']
        cs, imgs = B.cast(E, pp, txt)
        chars, place = split_cast(cs)
        nxt = E.PARTS[i+1] if i + 1 < len(E.PARTS) else None
        pr = part_prompt(E, p, pp, nxt, sc, sh, chars, place)
        lens.append(len(pr))
        o.append(f"### PART {p['n']} · {p['a']}–{p['b']} · {p['name']}\n\nGörseller: {' · '.join(imgs)}  \nKamera: {TEMPO[p['n']][0]} · {len(sh)} plan\n```\n{pr}\n```\n")
        o.append("**CAPCUT EDITING NOTES (prompt'a girmez):**\n" + "\n".join("- " + x for x in capcut_notes(p, pp, sh)) + "\n")
    o.append("---\n\n## G · CapCut notları (bölüm geneli)\n")
    o.append(f"1. **Hook (5 sn):** {hook} 00:00'a konur; gövde 00:05'te başlar. Hook'un üstüne yazı yok.")
    o.append("2. Part sınırlarında 4–8 karelik ses geçişi.")
    marks = [f"{s['a']} P{p['n']} {s['id']}: {k}" for p in parts for s in p['scenes'] for k in s['kur']]
    o.append("3. **Senaryodaki kurgu işaretleri:**\n" + ("\n".join("   - " + m for m in marks) if marks else "   - (yok)"))
    o.append("4. **Müzik:** V5 prompt'larında müzik yok. Her partın altındaki müzik notları ve V4 paketindeki ♪STOP planı CapCut'ta uygulanır.")
    o.append("5. **Zaman efektleri:** Ağır çekim, hızlandırma ve ters oynatma yalnız CapCut'ta.")
    for j, x in enumerate(E.CAPCUT, 6): o.append(f"{j}. {x}")
    o.append("\n**Dikey (9:16):** CapCut'ta 9:16 merkez kırpma; hareketli planlar her partın notunda. V4 notu: " + E.VERT_NOTE)
    o.append("\n---\n\n## H · YouTube paketi\n\n" + E.YT.strip() + "\n\n---\n")
    o.append("## I · Kontrol listesi\n\n| Kontrol | Not |\n|---|---|")
    o.append("| Referanslar | " + E.REFS + " üretildi mi? |")
    o.append("| Boy oranı | Bruno : Zip = 4,4 : 1; Peanut Zip boyunda; Snooze asılıyken Bruno'nun belinde. Kesmeler arasında boy değişmiyor mu? |")
    o.append("| Kamera | 180 derece kuralı, ekran yönü ve karakter konumları kesmeler arasında korunuyor mu? |")
    o.append("| Plan sayısı | Tutarlılık bozulursa partın CapCut notundaki 2 planlık yedeğe geç. |")
    o.append("| Turkuaz | Turkuaz ışık yalnız spiral parçalardan. |")
    o.append("| Yazı | Tebeşir çizimleri yalnız resim; tabela/yazı yok. |")
    o.append("| İsimler | Prompt'larda Türkçe isim ve referans yapım adı yok. |")
    o.append("| Müzik | Prompt'ta müzik yok; müzik CapCut'ta. |")
    o.append("| Bruno güvenliği | Bruno hiçbir sahnede bilincini kaybetmez; gözleri açık. |")
    o.append(E.CHECK.strip())
    os.makedirs(OUT + 'PAKETLER', exist_ok=True)
    open(OUT + 'PAKETLER/' + file5, 'w').write("\n".join(o) + "\n")
    print(E.CODE, len(parts), [len(s) for _, s in plans], 'max prompt', max(lens))

if __name__ == '__main__':
    for a in sys.argv[1:]: build(a)

import re,sys,os,importlib.util
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','docs','BRUNO_ZIP_S01_V3')+os.sep
def fmt(s): return "%02d:%02d"%divmod(s,60)
def screen(code):
    f='01_Senaryo_E01-E05_V3.md' if int(code[-2:])<=5 else '02_Senaryo_E06-E10_V3.md'
    t=open(D+f).read()
    ep=[e for e in re.split(r'\n## (?=S01E)',t) if e.startswith(code)][0]
    fields=dict(re.findall(r'^\| \*\*(.+?)\*\* \| (.+?) \|$',ep,re.M))
    parts=[]
    for m in re.finditer(r'^### P(\d+) · (\d\d:\d\d)–(\d\d:\d\d) · (.+?)\n((?:- .*\n?)+)',ep,re.M):
        sc=re.findall(r'^- \*\*(\w+)\*\* `\[(.+?)\]` (.*)$',m[5],re.M)
        parts.append(dict(n=int(m[1]),a=m[2],b=m[3],name=m[4].strip(),scenes=sc))
    return fields,parts
HEAD=("STYLE: Premium stylized 3D animated family comedy, soft rounded shapes, fluffy stylized fur with warm rim light, big expressive eyes, "
"bright tropical colours with turquoise shadows. No dialogue. 16:9, key action in the central third. Three long scenes joined by two hard cuts. "
"Inside each scene the camera stays steady and every action finishes before the next one starts.")
RULES=("RULES: hard cuts only between scenes; every character identical to the references; Zip always much smaller than Bruno (knee-high); "
"Bruno only grunts, hums and sighs, Zip only chirps; no words, no speech, no singing lyrics; chalk drawings are pictures only; no on-screen text, numbers or logos; no extra characters.")
AUDIO=("AUDIO: lively orchestral cartoon score that follows the action, brass and timpani on impacts, sudden stops before gags; clear cartoon sound effects.")
BRUNO="Bruno: a big gentle dark brown-black gorilla, silver-grey shoulder fur, small head tuft, round belly, yellow terry-cloth headband, amber eyes."
ZIP="Zip: a tiny grey raccoon inventor walking upright, black bandit mask, turquoise eyes, ringed tail, orange aviator goggles on his forehead."
GULLS="three cartoon seagulls: Rex, the tall gull (tall, smug, half-closed eyes), Biscuit, the chubby gull (round, always chewing) and Pip, the little gull (small, fluffy, shy)."
OTTER="the otter: a cheerful chocolate-brown sea otter with a cream face, long whiskers and a small faded red cap, usually floating on his back; he runs a floating market raft of barrels hung with pots, kettles, lamps and a small brass bell."
SLOTH="the sloth: a very slow, sleepy beige sloth with dark eye patches and a gentle smile, usually hanging upside down from a palm branch; every movement is extremely slow."
BONSAI="Sprout the bonsai: Bruno's tiny bonsai tree in a small coral-orange pot."
def cast(E,pp,text):
    imgs=["Image 1 Bruno","Image 2 Zip","Image 3 D0 ölçek","Image 4 "+pp.get('place',E.PLACE_TR)]
    c=[f"Bruno (Image 1): {BRUNO[7:]}",f"Zip (Image 2): {ZIP[5:]} He is only knee-high to Bruno (scale as Image 3).",f"Place (Image 4): {pp.get('place_en',E.PLACE_EN)}"]
    n=5
    def add(label,tr,desc):
        nonlocal n; c.append(f"{label} (Image {n}): {desc}"); imgs.append(f"Image {n} {tr}"); n+=1
    hasK='Krank' in text; hasG='gull' in text
    if hasK or hasG:
        d=[]
        if hasK: d.append("Krank, "+pp.get('krank',E.KRANK))
        if hasG: d.append(GULLS)
        c.append(f"Island neighbours (Image {n}): "+" Also ".join(d)); imgs.append(f"Image {n} Krank + martılar (D4)"); n+=1
    if E.PROP_EN and pp.get('prop',True): add("Prop",E.PROP_TR,pp.get('prop_en',E.PROP_EN))
    if 'otter' in text: add("Peanut the otter","R15 Peanut",OTTER[11:])
    if 'sloth' in text: add("Snooze the sloth","R16 Snooze",SLOTH[11:])
    extra=[]
    if 'bonsai' in text: extra.append(BONSAI)
    for k,v in getattr(E,'EXTRA_CAST',{}).items():
        if k in text: extra.append(v)
    if extra: c.append("Also: "+" ".join(extra))
    return "CAST: "+" ".join(c), imgs
def build(path):
    spec=importlib.util.spec_from_file_location("ep",path); E=importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
    fields,parts=screen(E.CODE)
    assert len(parts)==len(E.PARTS),(E.CODE,len(parts),len(E.PARTS))
    body=30*len(parts); o=[]
    o.append(f"# BRUNO & ZIP · {E.CODE} {E.TITLE} · Üretim Paketi V3\n")
    o.append(f"**Kaynak:** `../{'01_Senaryo_E01-E05_V3.md' if int(E.CODE[-2:])<=5 else '02_Senaryo_E06-E10_V3.md'}` · `../00_V3_Revizyon_Plani.md` · Sanat Yönetimi (kilitler).  ")
    o.append(f"**Format:** {len(parts)} × 30 sn HappyWan partı = {body} sn gövde + 5 sn hook = **{fmt(body+5)}**. 1080p, 16:9, ses açık. Her part 3 sahne × ~10 sn, 2 sert kesme.  ")
    o.append(f"**Hook (EN):** *{E.HOOK_EN}*\n\n---\n")
    o.append("## A · Bölüm özeti\n")
    for k in ['Logline','Mekânlar','Yeni karakterler','Kaos zinciri','Kritik seçim','Kritik seçim (V2)','Kritik seçim (V2 ile aynı)','Süreklilik']:
        if k in fields: o.append(f"- **{k}:** {fields[k]}")
    o.append("\n---\n\n## B · Yeni unsurlar ve referans sayfaları\n\n"+E.NEW.strip()+"\n\n---\n")
    o.append("## C · Sahne listesi (V3 senaryosu)\n\n| Part | Zaman | Sahne | Süre | Olay |\n|---|---|---|---|---|")
    for p in parts:
        for sid,tm,tx in p['scenes']:
            o.append(f"| P{p['n']} · {p['name']} | {p['a']}–{p['b']} | {sid} | {tm} | {tx.replace('|','/')} |")
    o.append("\n---\n\n## D · Keyframe promptları (her partın ilk karesi)\n\n**Kullanım:** `[STYLE LOCK]` + `[FRAME LOCK]` + ilgili karakter kilitleri (Peanut/Snooze için R15/R16 kilitleri) + aşağıdaki satır + `[NEGATIVE]`. Referans olarak D0 ölçek sayfası ve bir önceki partın son karesi eklenir.\n")
    for p,pp in zip(parts,E.PARTS):
        first=pp['scenes'][0][0]
        o.append(f"**KF-P{p['n']} · {p['name']}**\n```\n{first} Opening frame, characters in their starting poses, everything still.\n```\n")
    for kid,name,pr in getattr(E,'KF_EXTRA',[]): o.append(f"**{kid} · {name}**\n```\n{pr.strip()}\n```\n")
    o.append("---\n\n## E · HappyWan promptları\n\n**Ayarlar:** 30 sn · 1080p · 16:9 · ses açık. İlk kare: o partın keyframe'i. Görsel sırası her partın tablosunda.\n")
    lens=[]
    for p,pp in zip(parts,E.PARTS):
        txt=" ".join(" ".join(s[:2]) for s in pp['scenes'])+" "+pp['story']
        cs,imgs=cast(E,pp,txt)
        L=[HEAD+" "+pp.get('lock',E.LOCK),f"STORY OF THIS PART: {pp['story']}",cs]
        for i,(setup,beats,mus,snd) in enumerate(pp['scenes']):
            ts=pp.get('times',[(0,10),(10,20),(20,30)])[i]
            L.append(f"SCENE {i+1} [{ts[0]:02d}-{ts[1]:02d}s] {setup} {beats} Music: {mus}."+(f" Sound: {snd}." if snd else ""))
            if i<2: L.append("HARD CUT.")
        L.append(pp.get('audio',AUDIO)); L.append(RULES)
        pr="\n".join(L)
        bad=re.findall(r'[^\x00-\x7f]|\bsuck|\bswallow|\bbang|\bbulg|\bties?\b|\btied\b|\blick|squirt|explo|\bdies\b|\bdead\b|slow motion|rewind|fast-forward|\bkill|scream|Gak|Tombul|Minno|Fıstık|Fistik|Uyuşuk|Uyusuk|Minik',pr)
        assert not bad,(E.CODE,p['n'],set(bad))
        lens.append(len(pr))
        o.append(f"### PART {p['n']} · {p['a']}–{p['b']} · {p['name']}\n\nGörseller: {' · '.join(imgs)}\n```\n{pr}\n```\n")
    o.append("---\n\n## F · CapCut notları\n")
    o.append(f"1. **Hook (5 sn):** {fields.get('Hook (5 sn)','')}. 00:00'a konur; gövde 00:05'te başlar. Hook'un üstüne yazı yok.")
    o.append("2. Part sınırlarında 4–8 karelik ses geçişi.")
    marks=[]
    for p in parts:
        for sid,tm,tx in p['scenes']:
            for m in re.findall(r'`\[(?:CapCut ?)?([^\]]*)\]`',tx): marks.append(f"{p['a']} P{p['n']} {sid}: {m}")
    o.append("3. **Senaryodaki kurgu işaretleri:**\n"+"\n".join("   - "+m for m in marks))
    for i,x in enumerate(E.CAPCUT,4): o.append(f"{i}. {x}")
    o.append("\n**Dikey (9:16):** Sahneler merkezde kurgulandı; CapCut'ta 9:16 merkez kırpma. Yatay hareketli sahnelerde (takip) anahtar kareli kırpma: "+E.VERT_NOTE)
    o.append("\n---\n\n## G · YouTube paketi\n\n"+E.YT.strip()+"\n\n---\n")
    o.append("## H · Kontrol listesi\n\n| Kontrol | Not |\n|---|---|")
    o.append("| Referanslar | "+E.REFS+" üretildi mi? |")
    o.append("| Boy oranı | Bruno : Zip = 4,4 : 1; Peanut Zip boyunda; Snooze asılıyken Bruno'nun belinde. |")
    o.append("| Turkuaz | Turkuaz ışık yalnız spiral parçalardan. |")
    o.append("| Yazı | Tebeşir çizimleri yalnız resim; Peanut'ın pazarında tabela/yazı yok. |")
    o.append("| İsimler | Prompt'larda Türkçe isim yok: the otter, the sloth, the tall/chubby/little gull, the bonsai. |")
    o.append(E.CHECK.strip())
    out=D+'PAKETLER/'+E.FILE; open(out,'w').write("\n".join(o)+"\n")
    print(E.CODE,len(parts),lens)
if __name__=='__main__':
    for a in sys.argv[1:]: build(a)

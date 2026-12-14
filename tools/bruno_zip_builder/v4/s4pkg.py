import re,sys,os,importlib.util
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.normpath(os.path.join(HERE,'..','..','..'))
sys.path.insert(0,os.path.join(HERE,'..','v3'))
import s3pkg as B
D=os.path.join(ROOT,'docs','BRUNO_ZIP_S01_V4')+os.sep
def fmt(s): return "%02d:%02d"%divmod(s,60)
def screen(fname):
    t=open(D+fname).read()
    ov=t.split('## BEAT SHEET')[0]
    fields={k.strip():v.strip() for k,v in re.findall(r'^\| ([^|]+?) \| (.+?) \|$',ov,re.M)}
    body=t.split('## FULL SCRIPT')[1].split('## QUALITY CONTROL')[0]
    parts=[]
    for m in re.finditer(r'^### P(\d+) — (.+?) — (\d\d:\d\d)–(\d\d:\d\d)\n(.*?)(?=^### |\Z)',body,re.M|re.S):
        sc=[]
        for s in re.finditer(r'^\*\*(\d+[ABC]) — (\d\d:\d\d)–(\d\d:\d\d)\*\*\n(.*?)(?=^\*\*\d+[ABC] — |\Z)',m[5],re.M|re.S):
            blk=s[4]
            act=re.findall(r'^  - ([0-9]+–[0-9]+ sn): (.+)$',blk,re.M)
            kad=re.search(r'\*\*(?:Mekân / kadraj|Kadraj):\*\* (.+)',blk)
            kur=re.findall(r'\*\*Kurgu:\*\* (.+)',blk)
            risk=re.search(r'\*\*Risk:\*\* (.+)',blk)
            sc.append(dict(id=s[1],a=s[2],b=s[3],kad=kad[1] if kad else '',act=" ".join(f"{a}: {b}" for a,b in act),kur=kur,risk=risk[1] if risk else ''))
        parts.append(dict(n=int(m[1]),name=m[2].strip().title(),a=m[3],b=m[4],scenes=sc))
    hook=re.search(r'### HOOK — 00:00–00:05\n(.+?)\n\n',body,re.S)[1].strip()
    return fields,parts,hook
def build(path):
    spec=importlib.util.spec_from_file_location("ep",path); E=importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
    fields,parts,hook=screen(E.SRC)
    assert len(parts)==len(E.PARTS),(E.CODE,len(parts),len(E.PARTS))
    for p in parts: assert len(p['scenes'])==3,(E.CODE,p['n'])
    body=30*len(parts); o=[]
    o.append(f"# BRUNO & ZIP · {E.CODE} {E.TITLE} · Üretim Paketi V4\n")
    o.append(f"**Statü:** CANON (V4 senaryosu kullanıcı tarafından onaylandı). V3 paketi `../../BRUNO_ZIP_S01_V3/PAKETLER/` altında arşiv olarak durur.  ")
    o.append(f"**Kaynak:** `../{E.SRC}` · Canon seti `../../BRUNO_ZIP_CANON/` · Sanat Yönetimi (kilitler).  ")
    o.append(f"**Format:** {len(parts)} × 30 sn HappyWan partı = {body} sn gövde + 5 sn hook = **{fmt(body+5)}**. 1080p, 16:9, ses açık. Her part 3 sahne × 10 sn, 2 sert kesme.  ")
    o.append(f"**Hook (EN):** *{E.HOOK_EN}*\n\n---\n")
    o.append("## A · Bölüm özeti\n")
    for k in ['Logline','Ana motor','A-PLOT','B-PLOT','C-PLOT','Kaos zinciri','Kritik seçim','Doruk','Final','Sezon bağlantısı']:
        if k in fields: o.append(f"- **{k}:** {fields[k]}")
    o.append("\n---\n\n## B · Yeni unsurlar ve referans sayfaları\n\n"+E.NEW.strip()+"\n\n---\n")
    o.append("## C · Sahne listesi (V4 senaryosu)\n\n| Part | Sahne | Zaman | Kadraj | Olay | Risk |\n|---|---|---|---|---|---|")
    for p in parts:
        for s in p['scenes']:
            o.append(f"| P{p['n']} · {p['name']} | {s['id']} | {s['a']}–{s['b']} | {s['kad'].replace('|','/')} | {s['act'].replace('|','/')} | {s['risk'].replace('|','/')} |")
    o.append("\n---\n\n## D · Keyframe promptları (her partın ilk karesi)\n\n**Kullanım:** `[STYLE LOCK]` + `[FRAME LOCK]` + ilgili karakter kilitleri (Peanut/Snooze için R15/R16) + aşağıdaki satır + `[NEGATIVE]`. Referans: D0 ölçek sayfası ve bir önceki partın son karesi.\n")
    for p,pp in zip(parts,E.PARTS):
        o.append(f"**KF-P{p['n']} · {p['name']}**\n```\n{pp['scenes'][0][0]} Opening frame, characters in their starting poses, everything still.\n```\n")
    for kid,name,pr in getattr(E,'KF_EXTRA',[]): o.append(f"**{kid} · {name}**\n```\n{pr.strip()}\n```\n")
    o.append("---\n\n## E · HappyWan promptları\n\n**Ayarlar:** 30 sn · 1080p · 16:9 · ses açık. İlk kare: o partın keyframe'i. Görsel sırası her partın başında.\n")
    lens=[]
    for p,pp in zip(parts,E.PARTS):
        txt=" ".join(" ".join(s[:2]) for s in pp['scenes'])+" "+pp['story']
        cs,imgs=B.cast(E,pp,txt)
        L=[B.HEAD+" "+pp.get('lock',E.LOCK),f"STORY OF THIS PART: {pp['story']}",cs]
        for i,(setup,beats,mus,snd) in enumerate(pp['scenes']):
            ts=[(0,10),(10,20),(20,30)][i]
            L.append(f"SCENE {i+1} [{ts[0]:02d}-{ts[1]:02d}s] {setup} {beats} Music: {mus}."+(f" Sound: {snd}." if snd else ""))
            if i<2: L.append("HARD CUT.")
        L.append(pp.get('audio',B.AUDIO)); L.append(B.RULES)
        pr="\n".join(L)
        bad=re.findall(r'(?:[^\x00-\x7f])|\bsuck|\bswallow|\bbang|\bbulg|\bties?\b|\btied\b|\blick|squirt|explo|\bdies\b|\bdead\b|\bfaint(?:s|ed|ing)\b|passes out|drown|unconscious|slow motion|rewind|fast-forward|reverse playback|\bkill|scream|Gak|Tombul|Minno|Fistik|Uyusuk|Minik|\bfrozen in time',pr)
        assert not bad,(E.CODE,p['n'],set(bad))
        lens.append(len(pr))
        o.append(f"### PART {p['n']} · {p['a']}–{p['b']} · {p['name']}\n\nGörseller: {' · '.join(imgs)}\n```\n{pr}\n```\n")
    o.append("---\n\n## F · CapCut notları\n")
    o.append(f"1. **Hook (5 sn):** {hook} 00:00'a konur; gövde 00:05'te başlar. Hook'un üstüne yazı yok.")
    o.append("2. Part sınırlarında 4–8 karelik ses geçişi.")
    marks=[f"{s['a']} P{p['n']} {s['id']}: {k}" for p in parts for s in p['scenes'] for k in s['kur']]
    o.append("3. **Senaryodaki kurgu işaretleri:**\n"+("\n".join("   - "+m for m in marks) if marks else "   - (yok)"))
    for i,x in enumerate(E.CAPCUT,4): o.append(f"{i}. {x}")
    o.append("\n**Dikey (9:16):** Sahneler merkezde kurgulandı; CapCut'ta 9:16 merkez kırpma. Yatay hareketli sahnelerde anahtar kareli kırpma: "+E.VERT_NOTE)
    o.append("\n---\n\n## G · YouTube paketi\n\n"+E.YT.strip()+"\n\n---\n")
    o.append("## H · Kontrol listesi\n\n| Kontrol | Not |\n|---|---|")
    o.append("| Referanslar | "+E.REFS+" üretildi mi? |")
    o.append("| Boy oranı | Bruno : Zip = 4,4 : 1; Peanut Zip boyunda; Snooze asılıyken Bruno'nun belinde. |")
    o.append("| Turkuaz | Turkuaz ışık yalnız spiral parçalardan. |")
    o.append("| Yazı | Tebeşir çizimleri yalnız resim; tabela/yazı yok. |")
    o.append("| İsimler | Prompt'larda Türkçe isim yok. |")
    o.append("| Bruno güvenliği | Bruno hiçbir sahnede bilincini kaybetmez; gözleri açık. |")
    o.append(E.CHECK.strip())
    import os; os.makedirs(D+'PAKETLER',exist_ok=True)
    open(D+'PAKETLER/'+E.FILE,'w').write("\n".join(o)+"\n")
    print(E.CODE,len(parts),lens)
if __name__=='__main__':
    for a in sys.argv[1:]: build(a)

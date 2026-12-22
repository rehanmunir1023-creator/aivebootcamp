# AIVEB lesson-PDF builder — turns a lesson dict into a premium branded PDF
import segno, io, asyncio, re, os, sys, json, html
B=os.path.dirname(os.path.abspath(__file__))+'/'
sys.path.insert(0,'/home/claude/sprint')
OR='#FF6A13'; INK='#1d1d1f'; G='#6e6e73'; CC='#0A84FF'
SKOOL="https://www.skool.com/ai-video-editing-bootcamp-1248/about"

def qr(u):
    m=re.match(r'https://www\.youtube\.com/watch\?v=([\w-]+)$',u)
    if m: u='https://youtu.be/'+m.group(1)
    b=io.BytesIO(); segno.make(u,error='l',boost_error=False).save(b,kind='svg',border=4,dark='#1d1d1f',light='#ffffff',xmldecl=False,omitsize=True)
    return b.getvalue().decode()
def ic(n,s=20,c='currentColor',w=2):
    p=B+f'icons/{n}.svg'
    if not os.path.exists(p): n='sparkles'; p=B+'icons/sparkles.svg'
    t=open(p).read(); t=re.sub(r'<!--.*?-->','',t,flags=re.S)
    t=re.sub(r'width="\d+"',f'width="{s}"',t,1); t=re.sub(r'height="\d+"',f'height="{s}"',t,1)
    return t.replace('stroke="currentColor"',f'stroke="{c}"').replace('stroke-width="2"',f'stroke-width="{w}"')

MARK='<span class="mark"><i></i></span>'
LOGO=f'<div class="logo">{MARK}<span class="lgt">AI Video Editing<b>Bootcamp</b></span></div>'

# --- watermark layer: diagonal tiled wordmark + circular brand seal ---
_WROW='AI VIDEO EDITING BOOTCAMP &middot; MADE BY CHATTING WITH AI &middot; '*4
def seal(cls=''):
    return f'''<svg class="wmseal {cls}" viewBox="0 0 200 200" width="196" height="196">
<defs><path id="sp" d="M100,100 m-76,0 a76,76 0 1,1 152,0 a76,76 0 1,1 -152,0"/></defs>
<circle cx="100" cy="100" r="95" fill="none" stroke="#1d1d1f" stroke-width="1.2"/>
<circle cx="100" cy="100" r="58" fill="none" stroke="#1d1d1f" stroke-width="1"/>
<circle cx="100" cy="100" r="54" fill="none" stroke="#1d1d1f" stroke-width=".6" stroke-dasharray="1 5" stroke-linecap="round"/>
<text font-family="Inter Display,Inter" font-size="11.5" font-weight="800" letter-spacing="2.9" fill="#1d1d1f">
<textPath xlink:href="#sp" href="#sp" startOffset="0">AI VIDEO EDITING BOOTCAMP &#183; FREE TO SHARE &#183; </textPath></text>
<rect x="80" y="82" width="40" height="40" rx="12" fill="#1d1d1f"/>
<path d="M95 94 L110 102 L95 110 Z" fill="#FBFAF8"/>
<circle cx="122" cy="80" r="6" fill="#FF6A13"/></svg>'''
WMTILE=('<div class="wmt">'+''.join(f'<div>{_WROW}</div>' for _ in range(13))+'</div>')
WMARK=WMTILE+seal('ctr')
WMC=WMTILE+seal('cov')

CSS=(open(B+'v3.css').read()+open(B+'v5.css').read()+open(B+'v6.css').read()).replace('OR',OR).replace('INK',INK).replace('GRY',G).replace('CC',CC)
CSS+='''
.stx{display:flex;align-items:stretch;margin:16px 52px 0;background:#fff;border:1px solid #ececef;border-radius:22px;overflow:hidden;position:relative;z-index:2;box-shadow:0 12px 30px rgba(0,0,0,.05)}
.stxa{width:96px;flex:none;position:relative;display:flex;align-items:center;justify-content:center;overflow:hidden}
.stxb{flex:1;padding:16px 20px}
.stxb h3{font-family:'Inter Display';font-size:21px;font-weight:800;letter-spacing:-.02em;margin:2px 0 6px}
.stxb li{font-size:12.8px;line-height:1.55;color:#3a3a3c;margin:4px 0 4px 16px}
.stxs{font-size:9.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:OR}
.stx .tm{margin-top:8px}
.ov60{margin:18px 52px 0;display:grid;grid-template-columns:repeat(3,1fr);gap:12px;position:relative;z-index:2}
.o60{background:#fff;border:1px solid #ececef;border-radius:18px;padding:16px;box-shadow:0 6px 18px rgba(0,0,0,.04);font-size:13px;line-height:1.55}
.o60 .ici{margin-bottom:10px}
.covst{position:absolute;left:52px;right:52px;bottom:70px;display:flex;justify-content:space-between;z-index:2}
.covst b{display:block;font-family:'Inter Display';font-size:30px;font-weight:800;letter-spacing:-.03em;white-space:nowrap}.covst span{font-size:11.5px;color:GRY}
'''.replace('OR',OR).replace('GRY',G)
GRADS=['radial-gradient(130% 100% at 20% 0%,#FFB27F,#FF6A13 50%,#7a2f08 100%)',
 'radial-gradient(130% 100% at 20% 0%,#8FC2FF,#0A84FF 50%,#0b2a5a 100%)',
 'radial-gradient(130% 100% at 20% 0%,#C4B5FF,#7B5CFF 50%,#1e1440 100%)',
 'radial-gradient(130% 100% at 20% 0%,#8EF0C6,#1FBF7A 50%,#0d3a2a 100%)',
 'radial-gradient(130% 100% at 20% 0%,#FF9AA8,#FF3B5C 50%,#3a0f18 100%)',
 'radial-gradient(130% 100% at 20% 0%,#FFE08A,#F5A400 50%,#3a2a05 100%)']
KEY=[('trim','scissors'),('cut','scissors'),('set up','monitor-play'),('install','monitor-play'),('style','palette'),('caption','captions'),('look','captions'),('export','rocket'),('render','rocket'),('preview','eye'),('idea','lightbulb'),('skill','layers'),('upload','upload'),('test','badge-check'),('hook','zap'),('brief','file-text'),('fact','file-text'),('business','map-pin'),('niche','map-pin'),('post','send'),('message','send'),('compare','eye'),('cta','megaphone'),('offer','megaphone'),('ending','megaphone'),('portfolio','folder-open'),('watch','square-play'),('team','users'),('cost','banknote'),('replace','repeat'),('real','sparkles'),('winner','trophy'),('result','trending-up'),('plan','calendar'),('cost','timer')]
def pick(t):
    t=t.lower()
    for k,i in KEY:
        if k in t: return i
    return 'sparkles'
def E(x): return html.escape(x,quote=False)
def mkl(t):  # orange pills for [brackets]
    return re.sub(r'\[([^\]]+)\]',r'<mark>\1</mark>',E(t))

def foot(n,total,dark=False):
    return (f'<div class="pf{" dark" if dark else ""}"><span class="pfl">{MARK}<b>AI Video Editing Bootcamp</b>'
            f'<i>a Skool community &middot; free to share</i></span>'
            f'<a class="pfcta" href="{SKOOL}">skool.com/ai-video-editing-bootcamp {ic("arrow-right",11,"#fff")}</a>'
            f'<span class="pfn2">{n:02d}<em>/{total}</em></span></div>')
def page(n,total,body,crumb):
    return f'<div class="pg"><div class="orb"></div><div class="grid"></div>{WMARK}<div class="ph">{LOGO}<span class="crumb">{crumb}</span></div>{body}{foot(n,total)}</div>'
def H(a,b,note=''):
    n=f'<div class="hand hnote">{E(note)}</div>' if note else ''
    return f'<div class="h2row"><div class="h2">{E(a)} <span class="ser">{E(b)}</span></div>{n}</div>'

def split_title(t):
    w=t.split(': ',1)
    if len(w)==2: return w[0]+'.',w[1]
    w=t.split(' ')
    return ' '.join(w[:len(w)//2]),' '.join(w[len(w)//2:])

def cover_stage(l):
    steps=l['steps']; pr=l['prompts']
    road=' → '.join(s[0] for s in steps[:3])
    if pr:
        q=pr[0][1]; q=(q[:118].rsplit(' ',1)[0]+'…') if len(q)>120 else q
        chat=f'''<div class="win" style="width:390px"><div class="bar"><i></i><i></i><i></i><b>Claude · HyperFrames</b></div>
<div class="msg me">{E(q)}</div><div class="msg ai">On it. Plan: <b>{E(road)}</b></div></div>'''
    else:
        chat='<div class="win" style="width:390px"><div class="bar"><i></i><i></i><i></i><b>Your plan</b></div>'+''.join(f'<div class="msg ai"><b>{k+1}.</b> {E(s[0])}</div>' for k,s in enumerate(steps[:4]))+'</div>'
    task=E(l['task'][0]) if l.get('task') else ''
    return f'''<div class="stage">{chat}
<img class="stage-av" src="{B}av/point.png">
<div class="float f1"><b>{len(steps)}</b><span>steps, with video times</span></div>
<div class="outc"><span class="k" style="color:{OR}">You finish with</span>{task}</div></div>'''

def build(l,nxt=None):
    crumb=f'{l["course"][3:]} · Lesson {l["no"]}'
    steps=l['steps']; prompts=l['prompts']; deeper=l['deeper']
    import math
    spp=l.get('spp',3); npg=max(1,math.ceil(len(steps)/spp)); per=math.ceil(len(steps)/npg)
    stp=[steps[i:i+per] for i in range(0,len(steps),per)]
    ppp=l.get('ppp',4); prg=[prompts[i:i+ppp] for i in range(0,len(prompts),ppp)] or [[]]
    total=2+len(stp)+len(prg)+1+3
    P=[]
    # cover
    t1,t2=split_title(l['title'])
    top=l['top']; tw=l['sixty'][0].split(' ',1)[1] if l['sixty'] else ''
    P.append(f'''<div class="pg cover"><div class="orb o1"></div><div class="orb o2"></div><div class="grid"></div>{WMC}
<div class="ph">{LOGO}<span class="pill">{E(crumb)}</span></div>
<img class="cov-av" src="{B}av/wave.png">
<div class="ct"><div class="eyebrow">{E(l["course"][3:])}</div><h1 style="font-size:54px">{E(t1)}<br><span class="ser">{E(t2)}</span></h1>
<p>{E(tw)}</p></div>
{cover_stage(l)}
<div class="covst"><div><b>{len(steps)} steps</b><span>with video times</span></div><div><b>{len(prompts)} prompt{"s" if len(prompts)!=1 else ""}</b><span>copy and paste</span></div><div><b>{len(deeper)} links</b><span>to go deeper</span></div><div><b>1 task</b><span>post it for feedback</span></div></div>
<div class="watch" style="position:absolute;left:52px;right:52px;bottom:120px;z-index:2">{qr(top[2])}<div><div class="k" style="color:{OR}">Watch first · scan or tap</div><div class="wt">{E(top[1])}</div><div class="ws">{E(top[0])} · all credit to the creator</div></div><a class="btn" href="{E(top[2])}">{ic("play",14,"#fff")} Watch</a></div>
{foot(1,total)}</div>''')
    # overview
    o60=''.join(f'<div class="o60"><div class="ici">{ic(pick(x),20,OR)}</div>{E(x.split(" ",1)[1])}</div>' for x in l['sixty'])
    P.append(page(2,total,H('In 60','seconds','what this lesson gives you')+f'<div class="ov60">{o60}</div>'
      +f'<div class="h3">The {len(steps)} moves <span class="ser" style="color:{OR}">at a glance</span></div>'
      +'<div class="resw" style="margin-top:12px">'+''.join(f'<div class="res3"><div class="r3b" style="display:flex;align-items:center;gap:14px"><span class="hn big" style="margin:0">{k+1}</span><div><b>{E(s[0])}</b><span>{E(s[2][0]) if s[2] else ""}</span></div></div>'+(f'<span class="jtime" style="color:{OR};background:rgba(255,106,19,.1)">▶ {s[1]}</span>' if s[1] else '')+'</div>' for k,s in enumerate(steps))+'</div>',crumb))
    # steps pages
    pg=3
    for gi,grp in enumerate(stp):
        a=sum(len(x) for x in stp[:gi])+1; b=a+len(grp)-1; body=H('Step' if a==b else 'Steps', str(a) if a==b else f'{a}–{b}')+'<div class="stepwrap">'
        for k,s in enumerate(grp):
            n=a+k; icon=pick(s[0]); g=GRADS[(n-1)%len(GRADS)]
            tmlink=''
            if s[1]:
                u=top[2]
                m2=re.match(r'^(\d+):(\d+)',s[1])
                if 'youtube.com/watch' in u and m2:
                    u=f'{u}&t={int(m2.group(1))*60+int(m2.group(2))}s'
                tmlink=f'<a class="tm" href="{E(u)}">{ic("play",12,CC)} {s[1]} in the video</a>'
            lis=''.join(f'<li>{mkl(x)}</li>' for x in s[2])
            body+=f'''<div class="stx"><div class="stxa" style="background:{g}"><div class="btg"></div><div class="btgl sm">{ic(icon,22,"#fff")}</div></div>
<div class="stxb"><span class="stxs">Step {n} of {len(steps)}</span><h3>{E(s[0])}</h3><ul>{lis}</ul>{tmlink}</div></div>'''
        from breakdown import worknote
        notes=worknote('Your run of these steps','the steps only stick once you have done them on your own clip',
                       ['Which step you got stuck on','What you changed in the prompt'],
                       'fill this in right after you try it')
        P.append(page(pg,total,body+notes+'</div>',crumb)); pg+=1
    # prompts + sell
    off=0
    for gi,grpp in enumerate(prg[:-1]):
        prx=''.join(f'<div class="pc"><div class="pch"><div class="pri">{ic("message-square-text",18,"#fff")}</div><div class="pcn"><span>Prompt {off+k+1}</span><b>{E(a)}</b></div><span class="cp">{ic("copy",12,G)} Copy</span></div><div class="ptxt">{mkl(b)}</div></div>' for k,(a,b) in enumerate(grpp))
        P.append(page(pg,total,H('Copy.','Paste. Done.','swap the orange parts')+prx,crumb)); pg+=1; off+=len(grpp)
    pr=''.join(f'<div class="pc"><div class="pch"><div class="pri">{ic("message-square-text",18,"#fff")}</div><div class="pcn"><span>Prompt {off+k+1}</span><b>{E(a)}</b></div><span class="cp">{ic("copy",12,G)} Copy</span></div><div class="ptxt">{mkl(b)}</div></div>' for k,(a,b) in enumerate(prg[-1]))
    sell='<div class="sellhero" style="grid-template-columns:1fr"><div class="shl"><div class="k" style="color:#FFB27F">Sell it</div>'+''.join(f'<p style="color:#e8e8ed;font-size:13.5px;margin-top:8px">{mkl(x.split(" ",1)[1])}</p>' for x in l['sell'])+'</div></div>'
    P.append(page(pg,total,H('Copy.','Paste. Done.','swap the orange parts')+pr+sell,crumb)); pg+=1
    # deeper + mission
    rs=''.join(f'<a class="res3" href="{E(u)}">{qr(u)}<div class="r3b"><b>{E(n)}</b><span>{E(u.split("//")[1][:60])}</span></div><span class="r3o">{ic("arrow-up-right",16,INK)}</span></a>' for n,u in deeper)
    tk=''.join(f'<div class="t3"><span class="tn3">{k+1}</span>{mkl(t)}<div class="box"></div></div>' for k,t in enumerate(l['task']))
    nx=f'<div class="nextc"><div><div class="k">Up next</div><b>{E(nxt)}</b></div><div class="nxa">{ic("arrow-right",20,"#fff")}</div></div>' if nxt else ''
    P.append(page(pg,total,H('Go','deeper','tap any row to open')+f'<div class="resw">{rs}</div>'
      +f'<div class="finish"><div class="fo"></div><img class="fin-av" src="{B}av/thumbs.png"><div class="fl"><div class="trophy">{ic("trophy",26,"#fff")}</div><div class="k" style="color:#FFB27F">Your mission</div><h3>{E(l["task"][0] if l["task"] else "Do the task and post it.")}</h3><span class="hand" style="color:#FFB27F;font-size:24px">post it, we\'ll review it!</span></div><div class="fr">{tk}</div></div>'+nx,crumb)); pg+=1
    # closing brand pages
    P+=closing(pg,total)
    html_doc='<!DOCTYPE html><html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body>'+''.join(P)+'</body></html>'
    return html_doc

def closing(start,total):
    cr='About the makers of this guide'
    def cards(items,extra=''):
        return '<div class="btg6'+extra+'">'+''.join(f'<div class="bt"><div class="btp"><div class="btg"></div><div class="btglow"></div><div class="btnum">{k+1:02d}</div><div class="btchip">{c}</div><div class="btgl">{ic(i,28,"#fff")}</div></div><b>{t}</b><span>{d}</span></div>' for k,(i,t,d,c) in enumerate(items))+'</div>'
    CREATE=[("megaphone","AI ads","Scroll-stopping ads for local businesses","30s ad"),("user-round","Talking-head edits","Clean-ups, captions and title cards","15 min"),("video","Faceless reels","Content without being on camera","No camera"),("shopping-bag","Product videos","AI product shots and spec ads","AI shots"),("copy","Cloned viral reels","Rebuild any reel you love in 7 steps","7 steps"),("square-play","YouTube channels","Clone a channel's blueprint for a business","Blueprint")]
    SELL=[("map-pin","One niche, one city","Pick exactly who you serve in the US","Step 1"),("search","Find 20 businesses","Spot the ones that need video most","Step 2"),("send","Free sample first","Send real work before you pitch","Step 3"),("mail","Cold email","Short emails with your sample attached","Outbound"),("message-circle","Instagram DMs","Start conversations with owners","Outbound"),("phone","Calls and proposals","Run the call, price it, close it","Close")]
    DELIV=[("folder-open","Portfolio","One sample per niche, ready to send","Proof"),("calendar","Month-one plan","Deliver the first month smoothly","Month 1"),("store","Meta ads add-on","Set up and run ads for your clients","Inbound"),("workflow","GHL pipeline","Enquiries, bookings and follow-ups","System"),("layers","Monthly content","A niche-wise content system on repeat","Monthly"),("trending-up","Retainers","Turn one job into monthly income","Grow")]
    path=''.join(f'<div class="pp"><div class="ppi">{ic(i,20,"#fff")}</div><div class="ppk">0{k+1}</div><b>{t}</b><span>{d}</span></div>' for k,(i,t,d) in enumerate([("graduation-cap","Learn","Short lessons like this one, each with a guide, prompts and a task."),("hammer","Build","Templates and AI editing skills you reuse for every client."),("banknote","Earn","Step by step to your first local client, then a monthly retainer.")]))
    GET=[("file-text","A guide like this","with every lesson"),("message-square-text","Copy-paste prompts","ready to use"),("list-checks","One clear task","in every lesson"),("users","Feedback","on the work you post")]
    get=''.join(f'<div class="gt"><div class="ici">{ic(i,20,OR)}</div><b>{t}</b><span>{d}</span></div>' for i,t,d in GET)
    def lane(lbl,sub,chips):
        return f'<div class="lane"><div class="lnl"><b>{lbl}</b><span>{sub}</span></div>'+''.join(f'<div class="lch">{ic(i,14,"#FFB27F")}{t}</div>' for i,t in chips)+'</div>'
    lanes=(f'<div class="lanes"><div class="lo"></div><div class="lleft"><div class="k" style="color:#FFB27F">Two ways clients come to you</div>'
     +lane("Outbound","you reach out",[("mail","Cold email"),("message-circle","Instagram DM"),("send","Free sample")])
     +lane("Inbound","they come to you",[("store","Meta ads"),("video","Your content"),("square-play","YouTube")])
     +f'</div><div class="larr">{ic("arrow-right",22,OR)}</div><div class="lres"><div class="lr1">{ic("phone",18,"#fff")}Booked call</div><div class="lrl"></div><div class="lr2">{ic("handshake",18,"#fff")}Paying client</div><span class="hand" style="color:#FFB27F;font-size:20px">one proper system</span></div></div>')
    JOIN=f'<a class="join" href="{SKOOL}">{qr(SKOOL)}<div><div class="k" style="color:#FFB27F">Liked this guide?</div><div class="jt2">Get every lesson, template and guide</div><div class="js2">Scan or tap to see the AI Video Editing Bootcamp on Skool</div></div><span class="btn">Take a look {ic("arrow-right",14,"#fff")}</span></a>'
    def part(n,t): return f'<div class="partk"><span>{n}</span>{t}</div>'
    p1=f'''<div class="pg comm"><div class="orb o1"></div><div class="grid"></div>{WMC}
<div class="ph">{LOGO}<span class="crumb">{cr}</span></div>
<div class="cm-top"><div class="cm-txt"><div class="eyebrow" style="color:{OR}">AI Video Editing Bootcamp</div>
<h1>We teach people to <span class="ser">edit with AI</span> and sell it.</h1>
<p>This guide is one lesson from our community. Members learn to make videos by chatting with AI, then turn it into a service for US local businesses.</p></div>
<img class="cm-av" src="{B}av/point.png"></div>
{part(1,"Create")}<div class="h3" style="margin-top:2px">What you'll learn to <span class="ser" style="color:{OR}">make</span></div>
{cards(CREATE)}
<div class="h3">How it <span class="ser" style="color:{OR}">works</span></div><div class="ppw"><div class="ppl"></div>{path}</div>
{foot(start,total)}</div>'''
    p2=page(start+1,total,H('Win US local','businesses','the selling system')+part(2,"Sell")+'<p class="sub" style="margin-top:6px">A step-by-step path from picking a niche to a signed client.</p>'+cards(SELL,' big')+lanes,cr)
    p3=page(start+2,total,H('Deliver and','keep them','monthly income')+part(3,"Deliver")+'<p class="sub" style="margin-top:6px">What happens after the yes: delivery, systems and growth.</p>'+cards(DELIV)
     +f'<div class="h3">What you get <span class="ser" style="color:{OR}">inside</span></div><div class="gtw">{get}</div>'+JOIN,cr)
    return [p1,p2,p3]

FITJS = """() => {
  // Shrink any cover headline until it clears the block beneath it.
  const pairs = [['.pg.cover','.stage'],['.pg.npcov','.npstrip'],['.pg.bdcov','.bdmeta'],['.pg.comm','.pfw']];
  let fixed = [];
  for (const [psel, bsel] of pairs) {
    document.querySelectorAll(psel).forEach(pg => {
      const h = pg.querySelector('h1'), below = pg.querySelector(bsel);
      if (!h || !below) return;
      const box = h.closest('.ct,.nph,.bdv,.cm-txt') || h;   // headline + its standfirst
      const lim = below.getBoundingClientRect().top - 10;
      let fs = parseFloat(getComputedStyle(h).fontSize), start = fs, guard = 0;
      while (box.getBoundingClientRect().bottom > lim && fs > 34 && guard++ < 60) {
        fs -= 2;
        h.style.setProperty('font-size', fs + 'px', 'important');
        h.style.setProperty('line-height', '1.0', 'important');
      }
      if (fs !== start) fixed.push(Math.round(start) + '->' + Math.round(fs));
    });
  }
  return fixed;
}"""

async def render(jobs,verbose=False):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        for hp,pp in jobs:
            await pg.goto('file://'+hp); await pg.wait_for_timeout(400)
            fx=await pg.evaluate(FITJS)
            if fx and verbose: print('  headline fit:',hp.split('/')[-1],fx)
            await pg.pdf(path=pp,format='A4',print_background=True)
        await b.close()

if __name__=='__main__':
    import sys; mod=__import__(sys.argv[1] if len(sys.argv)>1 else 'lessons'); LESSONS=mod.LESSONS
    only=sys.argv[2].split(',') if len(sys.argv)>2 else None
    os.makedirs(B+'out',exist_ok=True); os.makedirs(B+'html',exist_ok=True)
    jobs=[]
    for i,l in enumerate(LESSONS):
        nxt=None
        for j in range(i+1,len(LESSONS)):
            if LESSONS[j]['course']==l['course']: nxt=LESSONS[j]['title']; break
        nxt=l.get('next',nxt)
        if only and l['slug'] not in only: continue
        doc=build(l,nxt)
        hp=B+f'html/{l["slug"]}.html'; open(hp,'w').write(doc)
        name=re.sub(r'[^\w \.-]','',f'AIVEB {l["slug"]} {l["pdf_title"]}')
        jobs.append((hp,B+f'out/{name}.pdf'))
    asyncio.run(render(jobs))
    print(json.dumps([os.path.basename(p) for _,p in jobs],indent=0))

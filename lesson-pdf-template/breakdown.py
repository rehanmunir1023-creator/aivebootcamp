# AIVEB template #2 — Video Breakdown ("we watched it, here's what matters")
import asyncio, os, re
from builder import (B, OR, INK, G, CC, qr, ic, E, mkl, MARK, LOGO, CSS, WMC, SKOOL, page, H, foot, closing, render, GRADS)

EXTRA = '''
.bdcov{background:linear-gradient(160deg,#101114 0%,#1d1d1f 45%,#2a1708 100%);color:#fff}
.bdcov .ph .crumb,.bdcov .logo{color:#fff}
.bdcov .mark i{border-color:#1d1d1f}
.bdv{position:absolute;left:52px;top:132px;right:52px}
.bdkick{font-size:11px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:OR}
.bdv h1{font-family:'Inter Display';font-size:46px;font-weight:800;letter-spacing:-.035em;line-height:1.05;margin:12px 0 10px;max-width:620px}
.bdv .by{font-size:14px;color:#a1a1a6}
.verdict{position:absolute;left:52px;right:52px;top:330px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:22px;padding:20px;display:grid;grid-template-columns:1fr 1fr;gap:18px}
.verdict .k{color:OR}
.verdict h3{font-family:'Inter Display';font-size:21px;font-weight:800;letter-spacing:-.02em;margin:6px 0 6px}
.verdict p{font-size:13px;line-height:1.55;color:#d1d1d6}
.vchips{display:flex;flex-wrap:wrap;gap:8px;align-content:flex-start}
.vchip{display:flex;align-items:center;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.12);border-radius:30px;padding:8px 12px;font-size:11.5px;font-weight:600}
.vchip.hot{background:linear-gradient(145deg,#FF8A3D,#FF5A00);border-color:transparent}
.bdstats{position:absolute;left:52px;right:52px;bottom:190px;display:flex;justify-content:space-between}
.bdstats b{display:block;font-family:'Inter Display';font-size:28px;font-weight:800;letter-spacing:-.03em;white-space:nowrap}
.bdstats span{font-size:11.5px;color:#a1a1a6}
.bdwatch{position:absolute;left:52px;right:52px;bottom:76px;display:flex;align-items:center;gap:18px;background:#fff;color:INK;border-radius:22px;padding:18px 20px}
.bdwatch>svg{width:104px;height:104px;flex:none;border-radius:10px}
.bdwatch .wt{font-family:'Inter Display';font-size:19px;font-weight:800;letter-spacing:-.02em;margin:3px 0}
.bdwatch .ws{font-size:11.5px;color:GRY}
.bdcov .pf{border-color:rgba(255,255,255,.14);color:#8a8a8e}
/* chapter map */
.chmap{margin:16px 52px 0;position:relative;z-index:2;background:#fff;border:1px solid #ececef;border-radius:22px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.04)}
.chrow{display:grid;grid-template-columns:84px 1fr 108px;align-items:center;gap:14px;padding:12px 18px;border-bottom:1px solid #f2f2f4}
.chrow:last-child{border:0}
.chrow.skip{background:#FAFAFB}
.chrow.skip b,.chrow.skip .chv{opacity:.55}
.cht{font-size:12px;font-weight:700;color:CC;background:rgba(10,132,255,.09);border-radius:20px;padding:5px 0;text-align:center}
.chrow b{font-size:14px;letter-spacing:-.01em}
.chv{font-size:11px;font-weight:700;text-align:right;text-transform:uppercase;letter-spacing:.06em}
.chv.w{color:#12A150}.chv.s{color:#8a8a8e}
.stealw{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:0 52px;position:relative;z-index:2}
.steal{background:#fff;border:1px solid #ececef;border-radius:20px;padding:16px;box-shadow:0 8px 22px rgba(0,0,0,.04);display:flex;flex-direction:column}
.steal .sh{display:flex;align-items:center;gap:10px;margin-bottom:8px}
.steal .si{width:38px;height:38px;border-radius:12px;display:flex;align-items:center;justify-content:center;flex:none}
.steal b{font-size:15.5px;letter-spacing:-.01em;line-height:1.2}
.steal p{font-size:12.5px;line-height:1.55;color:#3a3a3c}
.steal .at{margin-top:auto;padding-top:10px;font-size:11.5px;font-weight:700;color:CC}
.applyw{margin:0 52px;position:relative;z-index:2;display:grid;gap:10px}
.app{display:grid;grid-template-columns:150px 1fr 1fr;gap:0;background:#fff;border:1px solid #ececef;border-radius:18px;overflow:hidden}
.app>div{padding:14px 16px}
.app .a1{background:#FFF6EF;font-weight:700;font-size:13.5px;display:flex;align-items:center;gap:8px}
.app .a2{border-left:1px solid #f2f2f4;font-size:12.5px;line-height:1.5}
.app .a3{border-left:1px solid #f2f2f4;font-size:12.5px;line-height:1.5;background:#FBFAF8}
.apph{display:grid;grid-template-columns:150px 1fr 1fr;margin:0 52px 8px;position:relative;z-index:2;font-size:9.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:GRY}
.apph span{padding:0 16px}
.pagefill{position:absolute;left:0;right:0;top:160px;bottom:86px;display:flex;flex-direction:column}
.pagefill .stealw{flex:1;grid-auto-rows:1fr}
.pagefill .applyw{grid-auto-rows:1fr}
.ncw{margin:0 52px;display:grid;grid-template-columns:1fr 1fr;gap:8px;position:relative;z-index:2}
.nc{display:flex;align-items:center;gap:8px;background:#FFF6F2;border:1px solid #FFE0D2;border-radius:14px;padding:11px 14px;font-size:12.5px;font-weight:600}
.pagefill .fillnote{margin-top:16px}
'''.replace('OR',OR).replace('INK',INK).replace('GRY',G).replace('CC',CC)

def worknote(title, why, prompts, hand='fill this in before you close it', fit=False, rules=True):
    """A fill-in worksheet block: says what it is for, asks specific questions, then ruled space."""
    qs=''.join(f'<div class="q"><i>{k+1}</i><span>{E(q)}</span><u></u></div>' for k,q in enumerate(prompts))
    return (f'<div class="fillnote{" fit" if fit else ""}"><div class="fnh">'+ic('square-pen',15,OR)
            +f'<b>{E(title)}</b><em class="hand">{E(hand)}</em></div>'
            +f'<div class="fnwhy">{E(why)}</div>'
            +f'<div class="fnq">{qs}</div>'+('<div class="fnbody"></div>' if rules else '')+'</div>')

NOTES=worknote('Work it out here','this page is only useful if you answer these',
               ['What you tried','What worked','What to fix next time'])

def wrap(body, notes=True, note=None, after=''):
    """notes=True adds the default block; note=(title, why, [questions]) adds a page-specific one.
       after= goes inside the page-fill column, below the notes block."""
    nb = worknote(*note) if note else (NOTES if notes else '')
    return '<div class="pagefill">'+body+nb+after+'</div>' 

def secs(t):
    p=[int(x) for x in t.split(':')]
    return p[0]*60+p[1] if len(p)==2 else p[0]*3600+p[1]*60+p[2]

def build_breakdown(d):
    url=d['url']; total=4+3
    tl=lambda t: (url+('&' if '?' in url else '?')+f't={secs(t)}s')
    # p1 cover
    chips=''.join(f'<div class="vchip{" hot" if k==0 else ""}">{ic(i,14,"#fff")}{t}</div>' for k,(i,t) in enumerate(d['chips']))
    stats=''.join(f'<div><b>{b}</b><span>{s}</span></div>' for b,s in d['stats'])
    p1=f'''<div class="pg bdcov"><div class="orb o1"></div><div class="grid dk"></div>{WMC}
<div class="ph">{LOGO}<span class="crumb">Weekly Breakdown · {E(d["date"])}</span></div>
<div class="bdv"><div class="bdkick">Video breakdown</div><h1>{E(d["title"])}</h1>
<div class="by">{E(d["creator"])} · {E(d["length"])} · YouTube</div></div>
<div class="verdict"><div><div class="k" style="font-size:10.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase">The verdict</div>
<h3>{E(d["verdict_h"])}</h3><p>{E(d["verdict_p"])}</p></div><div class="vchips">{chips}</div></div>
<div class="bdstats">{stats}</div>
<a class="bdwatch" href="{E(url)}">{qr(url)}<div><div class="k" style="color:{OR};font-size:10.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase">Watch it yourself · scan or tap</div><div class="wt">{E(d["title"])}</div><div class="ws">{E(d["creator"])} · all credit to the creator</div></div><span class="btn">{ic("play",14,"#fff")} Watch</span></a>
{foot(1,total,True)}</div>'''
    # p2 chapter map
    rows=''.join(f'<a class="chrow{" skip" if v=="skip" else ""}" href="{tl(t)}"><span class="cht">▶ {t}</span><b>{E(n)}</b><span class="chv {"w" if v=="watch" else "s"}">{"watch" if v=="watch" else "skim"}</span></a>' for t,n,v in d['chapters'])
    skipw=''.join(f'<div class="nc">{ic("x",14,"#C2410C")}{E(x)}</div>' for x in d['not_covered'])
    p2=page(2,total,H('The chapter','map','tap any row to jump')+f'<p class="sub">We watched all of it. Green rows are the parts worth your time.</p>'
      +wrap(f'<div class="chmap">{rows}</div>'
      +f'<div class="h3" style="margin-top:18px">If you only have 10 minutes <span class="ser" style="color:{OR}">watch this</span></div>'
      +f'<div class="tip2">{ic("timer",18,CC)}<div><b>{E(d["short_path"][0])}</b>{E(d["short_path"][1])}</div></div>'
      +f'<div class="h3">What it does <span class="ser" style="color:{OR}">not cover</span></div><div class="ncw">{skipw}</div>',
      note=('Before you watch','set a target now, so the 33 minutes are not just watching',
            ['Chapters you will actually watch','The one thing you will try first'],
            'two minutes, then press play')),'Weekly Breakdown')
    # p3 steal
    st=''.join(f'<div class="steal"><div class="sh"><div class="si" style="background:{GRADS[k%len(GRADS)]}">{ic(i,18,"#fff")}</div><b>{E(t)}</b></div><p>{mkl(p)}</p><div class="at">▶ {tm} in the video</div></div>' for k,(i,t,p,tm) in enumerate(d['steal']))
    p3=page(3,total,H('What to','steal','the whole value in 6 cards')+wrap(f'<p class="sub" style="margin-bottom:12px">Each one is something you can use on a client video this week.</p><div class="stealw">{st}</div>',False),'Weekly Breakdown')
    # p4 apply
    ap=''.join(f'<div class="app"><div class="a1">{ic(i,16,OR)}{E(a)}</div><div class="a2">{mkl(b)}</div><div class="a3">{mkl(c)}</div></div>' for i,a,b,c in d['apply'])
    p4=page(4,total,H('Turn it into','paid work','this is the point')
      +wrap('<div class="apph"><span>Takeaway</span><span>Do this in your edit</span><span>Sell it as</span></div>'+f'<div class="applyw">{ap}</div>'
      +f'<div class="h3">This week\'s <span class="ser" style="color:{OR}">task</span></div><div class="tip2">{ic("trophy",18,CC)}<div><b>{E(d["task"][0])}</b>{E(d["task"][1])}</div></div>',
      note=('Price it before you forget','the takeaways above are only worth something once they have a number on them',
            ['Which takeaway you will sell first','What you will charge for it','Who you are sending it to this week'],
            'a watched video with no price is just entertainment', True),
      after=f'<a class="join bdjoin" href="{SKOOL}">{qr(SKOOL)}<div><div class="k" style="color:#FFB27F">We break one of these down every week</div>'
      +'<div class="jt2">Get the breakdown, the templates and the feedback</div>'
      +'<div class="js2">Members bring the clip they made from it and we pull it apart together.</div></div>'
      +f'<span class="btn">Join the Bootcamp {ic("arrow-right",14,"#fff")}</span></a>'),'Weekly Breakdown')
    return '<!DOCTYPE html><html><head><meta charset="utf-8"><style>'+CSS+EXTRA+'</style></head><body>'+p1+p2+p3+p4+''.join(closing(5,total))+'</body></html>'

DATA=dict(
 title="Claude Just Destroyed Every Video Editing Tool",
 creator="Nate Herk | AI Automation", length="~33 min", date="13 Dec 2026",
 url="https://www.youtube.com/watch?v=ZNbgOhxhzXg",
 verdict_h="Worth watching — but only two chapters matter for client work.",
 verdict_p="It shows two ways to edit by chatting: Claude Design for quick branded motion graphics, and HyperFrames when you need full control. The setup walkthrough and the cost section are the parts you'll come back to.",
 chips=[("badge-check","Worth your time"),("scissors","Editing by chatting"),("layers","Two methods compared"),("banknote","Real cost numbers"),("timer","10-min short path")],
 stats=[("8","chapters mapped"),("6","things to steal"),("2","methods compared"),("10 min","short path")],
 chapters=[("0:00","Demo — the finished result","watch"),("1:42","Claude Design examples","skim"),
   ("4:44","Method 1: Claude Design","watch"),("10:33","Method 2: HyperFrames","watch"),
   ("15:41","Setting up HyperFrames","watch"),("18:35","Live edit with feedback","watch"),
   ("30:45","Cost and speed","watch"),("31:46","Final thoughts","skim")],
 short_path=("Watch 4:44 → 18:35, then 30:45 to the end.","That covers both methods, the setup and what it actually costs. Everything else is context you can skip."),
 steal=[("wand-sparkles","Two routes, one decision","Claude Design for fast branded graphics from a chat; HyperFrames when the look has to be exact. Pick the route before you start, not halfway through.","4:44"),
   ("monitor-play","The setup is a one-off","Connecting HyperFrames takes minutes and then every later project reuses it. Do it once, bill it never.","15:41"),
   ("message-square-text","Feedback in plain words","He fixes the edit by describing the problem, not by touching a timeline. Change one thing per message so you can tell what worked.","18:35"),
   ("banknote","Know the cost before you quote","He shows what a full edit costs in time and credits. Work out your own number before you price a package.","30:45"),
   ("layers","HTML is the real engine","HyperFrames renders video from code, which is why any look you can describe is buildable. You never write the code.","10:33"),
   ("eye","Preview, then render","Previews are cheap and renders are not. Approve the look first, render once.","18:35")],
 apply=[("user-round","Talking-head clean-up","Trim pauses and filler, add word-by-word captions, keep the face clear.","A monthly clips retainer for coaches and clinics"),
   ("megaphone","Branded title cards","Use Claude Design for a 2-second opener in the client's colours.","An add-on to every video you deliver"),
   ("film","Full-control promos","Build the exact look in HyperFrames when the brand is strict.","A one-off premium promo, priced per project"),
   ("repeat","A reusable style","Save the client's fonts, colours and pacing once and reuse monthly.","Consistency, the reason they keep paying")],
 not_covered=["Writing the script or the hook","Getting clients or pricing the work","Meta ads or posting strategy","Anything about faceless or AI-generated footage"],
 task=("Edit one real clip with the method he shows, then post it in the community.","Say which route you picked and why — that choice is the lesson."),
)

if __name__=='__main__':
    os.makedirs(B+'out',exist_ok=True)
    h=B+'html/breakdown-sample.html'; open(h,'w').write(build_breakdown(DATA))
    out=B+'out/AIVEB Breakdown - Claude Just Destroyed Every Video Editing Tool.pdf'
    asyncio.run(render([(h,out)])); print(out)


def worknote_bar(label, fields, hand=''):
    """A one-line fill-in strip, for pages with no room for the full worksheet."""
    fs=''.join(f'<span class="wbf"><b>{E(f)}</b><u></u></span>' for f in fields)
    h=f'<em class="hand">{E(hand)}</em>' if hand else ''
    return ('<div class="wbar">'+ic('square-pen',14,OR)
            +f'<b class="wbl">{E(label)}</b>{fs}{h}</div>')

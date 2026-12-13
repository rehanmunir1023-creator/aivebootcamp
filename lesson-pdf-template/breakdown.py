# AIVEB template #2 — Video Breakdown ("we watched it, here's what matters")
import asyncio, os, re
from builder import (B, OR, INK, G, CC, qr, ic, E, mkl, MARK, LOGO, CSS, WMC, SKOOL, page, H, foot, closing, render, GRADS)

from np_visuals import plate, numtile, P3, GR
from np_css import NP

EXTRA = NP + '''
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
/* ---------- angle 1: USP ---------- */
.uspw{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:0 52px;position:relative;z-index:2}
.usp{background:#fff;border:1px solid #ececef;border-radius:20px;padding:13px;box-shadow:0 10px 26px rgba(0,0,0,.05)}
.usp .p3d{height:84px;margin-bottom:11px}
.usp b{display:block;font-size:15.5px;letter-spacing:-.018em;padding:0 3px}
.usp span{display:block;font-size:12.2px;line-height:1.48;color:GRY;margin-top:5px;padding:0 3px}
.vsbox{display:grid;grid-template-columns:1fr 1fr;margin:14px 52px 0;position:relative;z-index:2;
  border-radius:20px;overflow:hidden;border:1px solid #ececef;box-shadow:0 10px 26px rgba(0,0,0,.05)}
.vsc{background:#fff}
.vsc.us{background:INK;color:#fff}
.vsh{display:flex;align-items:center;gap:8px;padding:12px 18px;font-size:10px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;
  background:#FAFAFB;color:GRY;border-bottom:1px solid #f0f0f3}
.vsc.us .vsh{background:rgba(255,255,255,.06);color:#FFB27F;border-bottom-color:rgba(255,255,255,.1)}
.vsr{display:flex;align-items:flex-start;gap:9px;padding:10px 18px;font-size:12.5px;line-height:1.42;border-bottom:1px solid #f4f4f6}
.vsc.us .vsr{border-bottom-color:rgba(255,255,255,.07)}
.vsr:last-child{border-bottom:0}
.saybar{display:flex;align-items:center;gap:14px;margin:14px 52px 0;position:relative;z-index:2;
  background:linear-gradient(180deg,#FFF7F0,#FFF1E6);border:1px solid #FFE0C9;border-radius:18px;padding:14px 18px}
.saybar .sk{font-size:9.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#C2410C;white-space:nowrap;flex:none}
.saybar q{font-family:Caveat;font-weight:700;font-size:23px;color:#7c3a0c;line-height:1.2;quotes:'"' '"'}
/* post ideas row */
.postw{display:grid;grid-template-columns:repeat(3,1fr);gap:11px;margin:0 52px;position:relative;z-index:2}
.pst{background:#fff;border:1px solid #ececef;border-radius:16px;padding:11px 13px;box-shadow:0 8px 20px rgba(0,0,0,.04)}
.pst .pk{display:flex;align-items:center;gap:7px;font-size:9.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:OR;margin-bottom:6px}
.pst b{display:block;font-size:13.5px;letter-spacing:-.015em;line-height:1.25}
.pst q{display:block;font-size:11.8px;line-height:1.45;color:#3a3a3c;margin-top:6px;font-style:italic;quotes:'"' '"'}
/* ---------- angle 2: niche matrix ---------- */
.nmh,.nmr{display:grid;grid-template-columns:1.1fr 1.5fr 1.5fr 76px;gap:12px;align-items:center;padding:11px 18px}
.nmh{font-size:9.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:GRY;background:#FAFAFB;
  border-radius:16px 16px 0 0;border:1px solid #ececef;border-bottom:0;margin:0 52px;position:relative;z-index:2}
.nmw{margin:0 52px;background:#fff;border:1px solid #ececef;border-radius:0 0 18px 18px;overflow:hidden;position:relative;z-index:2;box-shadow:0 10px 26px rgba(0,0,0,.05)}
.nmr{border-bottom:1px solid #f4f4f6;font-size:12.3px;line-height:1.4}
.nmr:last-child{border-bottom:0}
.nmr .nmn{display:flex;align-items:center;gap:9px;font-weight:750;font-size:13px}
.nmr .nmi{width:28px;height:28px;border-radius:9px;flex:none;display:flex;align-items:center;justify-content:center}
.nmr .nmp{text-align:right;font-family:'Inter Display';font-weight:800;font-size:15px;letter-spacing:-.02em;color:#12A150}
/* ---------- angle 3: money ---------- */
.offerb{display:flex;align-items:center;gap:16px;margin:0 52px;position:relative;z-index:2;background:INK;color:#fff;
  border-radius:22px;padding:18px 20px;overflow:hidden}
.offerb:after{content:"";position:absolute;right:-70px;top:-90px;width:260px;height:260px;border-radius:50%;background:radial-gradient(circle,rgba(255,106,19,.4),transparent 65%)}
.offerb .ob{flex:1;position:relative}
.offerb .ok{font-size:9.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#FFB27F}
.offerb b{display:block;font-family:'Inter Display';font-size:23px;font-weight:800;letter-spacing:-.025em;margin:4px 0 3px}
.offerb span{font-size:12.5px;color:#c7c7cc;line-height:1.45}
.prow3{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:12px 52px 0;position:relative;z-index:2}
.pc3{background:#fff;border:1px solid #ececef;border-radius:18px;padding:14px 16px;box-shadow:0 8px 22px rgba(0,0,0,.05)}
.pc3 .pk3{font-size:9.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:OR}
.pc3 .amt3{font-family:'Inter Display';font-size:27px;font-weight:800;letter-spacing:-.03em;margin:4px 0 2px}
.pc3 .amt3 small{font-size:11.5px;font-weight:600;color:GRY}
.pc3 span{display:block;font-size:11.8px;line-height:1.42;color:GRY}
.costw{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:12px 52px 0;position:relative;z-index:2}
.cst{background:#FAFAFB;border:1px solid #efeff2;border-radius:15px;padding:11px 13px}
.cst b{display:block;font-family:'Inter Display';font-size:18px;font-weight:800;letter-spacing:-.025em}
.cst span{display:block;font-size:10.5px;color:GRY;margin-top:2px;line-height:1.3}
.cst.win{background:#ECFDF3;border-color:#BBF7D0}.cst.win b{color:#12A150}
/* ---------- the play ---------- */
.playw{display:flex;flex-direction:column;gap:10px;margin:0 52px;flex:1;position:relative;z-index:2}
.ply{display:flex;align-items:center;gap:13px;background:#fff;border:1px solid #ececef;border-radius:16px;padding:11px 15px;
  box-shadow:0 8px 20px rgba(0,0,0,.04);flex:1;min-height:0}
.ply b{display:block;font-size:14px;letter-spacing:-.015em}
.ply p{font-size:12px;color:GRY;line-height:1.4;margin-top:2px}
.ply .pw{margin-left:auto;flex:none;font-size:9.5px;font-weight:800;letter-spacing:.06em;background:#FFF1E6;color:#C2410C;border-radius:20px;padding:4px 10px;white-space:nowrap}

.pagefill .applyw{grid-auto-rows:1fr}
.ncw{margin:0 52px;display:grid;grid-template-columns:1fr 1fr;gap:8px;position:relative;z-index:2}
.nc{display:flex;align-items:center;gap:8px;background:#FFF6F2;border:1px solid #FFE0D2;border-radius:14px;padding:11px 14px;font-size:12.5px;font-weight:600}
.pagefill .fillnote{margin-top:16px}
'''.replace('OR',OR).replace('INK',INK).replace('GRY',G).replace('CC',CC)

def worknote(title, why, prompts, hand='fill this in before you close it'):
    """A fill-in block that says what it is for and asks specific questions."""
    qs=''.join(f'<div class="q"><i>{k+1}</i><span>{E(q)}</span><u></u></div>' for k,q in enumerate(prompts))
    return ('<div class="fillnote"><div class="fnh">'+ic('square-pen',15,OR)
            +f'<b>{E(title)}</b><em class="hand">{E(hand)}</em></div>'
            +f'<div class="fnwhy">{E(why)}</div><div class="fnq">{qs}</div><div class="fnbody"></div></div>')

NOTES=worknote('Work it out here','this page is only worth the paper if you answer these',
               ['What you tried','What to fix next time'])

def wrap(body, notes=True, note=None):
    nb = worknote(*note) if note else (NOTES if notes else '')
    return '<div class="pagefill">'+body+nb+'</div>' 

def secs(t):
    p=[int(x) for x in t.split(':')]
    return p[0]*60+p[1] if len(p)==2 else p[0]*3600+p[1]*60+p[2]

def build_breakdown(d):
    url=d['url']; total=7+3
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
      note=('Before you press play','set a target now, so thirty-three minutes are not just watching',
            ['Chapters you will actually watch','The one thing you will try first'],
            'two minutes, then press play')),'Weekly Breakdown')
    # p3 steal
    st=''.join(f'<div class="steal"><div class="sh"><div class="si" style="background:{GRADS[k%len(GRADS)]}">{ic(i,18,"#fff")}</div><b>{E(t)}</b></div><p>{mkl(p)}</p><div class="at">▶ {tm} in the video</div></div>' for k,(i,t,p,tm) in enumerate(d['steal']))
    p3=page(3,total,H('What to','steal','the whole value in 6 cards')+wrap(f'<p class="sub" style="margin-bottom:12px">Each one is something you can use on a client video this week.</p><div class="stealw">{st}</div>',False),'Weekly Breakdown')
    # ---- p4  angle 1: what it means for us (USP) ----
    usp=''.join(f'<div class="usp">{plate(i,k+1,chip=c)}<b>{E(t)}</b><span>{mkl(p)}</span></div>'
                for k,(i,t,p,c) in enumerate(d['usp']))
    them=''.join(f'<div class="vsr">{ic("minus",13,G)}<span>{E(x)}</span></div>' for x in d['vs_them'])
    us=''.join(f'<div class="vsr">{ic("check",13,"#FF8A3D")}<span>{E(x)}</span></div>' for x in d['vs_us'])
    p4=page(4,total,H('What it means','for us','read this before you post about it')
      +f'<p class="sub">{mkl(d["usp_sub"])}</p>'
      +f'<div class="uspw">{usp}</div>'
      +f'<div class="vsbox"><div class="vsc"><div class="vsh">{ic("video",14,G)}The video gives you</div>{them}</div>'
      +f'<div class="vsc us"><div class="vsh">{ic("crown",14,"#FFB27F")}The Bootcamp gives you</div>{us}</div></div>'
      +f'<div class="saybar"><span class="sk">Say this</span><q>{E(d["say"])}</q></div>'
      +f'<div class="h3" style="margin-top:13px;margin-bottom:9px">Three posts you can make <span class="ser" style="color:{OR}">from it this week</span></div>'
      +'<div class="postw">'+''.join(f'<div class="pst"><div class="pk">{ic(i,13,OR)}{E(k)}</div><b>{E(t)}</b><q>{E(c)}</q></div>'
                                      for i,k,t,c in d['posts'])+'</div>','Weekly Breakdown')

    # ---- p5  angle 2: who this is for (niche + targeting) ----
    nm=''.join(f'<div class="nmr"><div class="nmn"><div class="nmi" style="background:{P3[k%len(P3)]}">{ic(i,14,"#fff")}</div>{E(n)}</div>'
               f'<div>{mkl(mk)}</div><div>{mkl(why)}</div><div class="nmp">{E(pr)}</div></div>'
               for k,(i,n,mk,why,pr) in enumerate(d['niches']))
    sk=''.join(f'<div class="nc">{ic("x",14,"#C2410C")}{E(x)}</div>' for x in d['skip_niches'])
    p5=page(5,total,H('Who this','is for','pick one, not four')
      +f'<p class="sub">{mkl(d["niche_sub"])}</p>'
      +'<div class="pagefill" style="top:208px">'
      +f'<div class="nmh"><span>Niche</span><span>Make this from the video</span><span>Why they say yes</span><span style="text-align:right">Opening</span></div>'
      +f'<div class="nmw">{nm}</div>'
      +f'<div class="h3">Skip these <span class="ser" style="color:{OR}">for now</span></div><div class="ncw">{sk}</div>'
      +'<div style="flex:1;min-height:8px"></div>'
      +f'<a class="join" href="{SKOOL}" style="margin:0 52px">{qr(SKOOL)}<div><div class="k" style="color:#FFB27F">{E(d["cta_niche"][0])}</div>'
      +f'<div class="jt2">{E(d["cta_niche"][1])}</div><div class="js2">{E(d["cta_niche"][2])}</div></div>'
      +f'<span class="btn">Join the Bootcamp {ic("arrow-right",14,"#fff")}</span></a></div>','Weekly Breakdown')

    # ---- p6  angle 3: how to charge for it ----
    pcs=''.join(f'<div class="pc3"><div class="pk3">{E(k)}</div><div class="amt3">{E(a)} <small>{E(per)}</small></div><span>{E(w)}</span></div>'
                for k,a,per,w in d['prices'])
    cst=''.join(f'<div class="cst{" win" if k==len(d["costs"])-1 else ""}"><b>{E(v)}</b><span>{E(l)}</span></div>'
                for k,(v,l) in enumerate(d['costs']))
    ap=''.join(f'<div class="app"><div class="a1">{ic(i,16,OR)}{E(a)}</div><div class="a2">{mkl(b)}</div><div class="a3">{E(c)}</div></div>'
               for i,a,b,c in d['apply'])
    p6=page(6,total,H('How to','charge for it','the point of watching')
      +f'<p class="sub">{mkl(d["money_sub"])}</p>'
      +f'<div class="offerb">{ic("package",30,"#FF8A3D")}<div class="ob"><div class="ok">The offer this video builds</div>'
      +f'<b>{E(d["offer"][0])}</b><span>{E(d["offer"][1])}</span></div></div>'
      +f'<div class="prow3">{pcs}</div>'
      +f'<div class="h3">What it costs <span class="ser" style="color:{OR}">you</span></div><div class="costw">{cst}</div>'
      +f'<div class="h3">Each takeaway, <span class="ser" style="color:{OR}">sold</span></div>'
      +'<div class="apph" style="margin-top:4px"><span>Takeaway</span><span>Do this in your edit</span><span>Sell it as</span></div>'
      +f'<div class="applyw">{ap}</div>','Weekly Breakdown')

    # ---- p7  the play ----
    ply=''.join(f'<div class="ply">{numtile(k+1,k,46)}<div><b>{E(t)}</b><p>{mkl(p)}</p></div><span class="pw">{E(w)}</span></div>'
                for k,(t,p,w) in enumerate(d['play']))
    p7=page(7,total,H('Your week,','from this video','do it in this order')
      +f'<p class="sub">{mkl(d["play_sub"])}</p>'
      +'<div class="pagefill" style="top:208px">'+f'<div class="playw">{ply}</div>'
      +f'<div class="tip2" style="margin-top:12px">{ic("trophy",18,CC)}<div><b>{E(d["task"][0])}</b>{E(d["task"][1])}</div></div>'
      +'</div>','Weekly Breakdown')

    return '<!DOCTYPE html><html><head><meta charset="utf-8"><style>'+CSS+EXTRA+'</style></head><body>'+p1+p2+p3+p4+p5+p6+p7+''.join(closing(8,total))+'</body></html>'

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

 # ---------- angle 1: what it means for us ----------
 usp_sub="Three things to take from this video that have nothing to do with the tools. This is the part nobody else watching it will think about.",
 usp=[("badge-check","It proves the method is real",
   "Someone with a large audience just demonstrated, on camera, that you can edit by describing the change. You no longer have to argue that it works - send the link and let him argue it for you.","Proof"),
  ("scissors","It stops exactly where the money starts",
   "No script, no niche, no client, no price, no delivery, no second month. The video ends at 'I can edit', which is the beginning of the job, not the end.","The gap"),
  ("crown","That gap is the whole offer",
   "Anyone can learn the buttons from a free video. What they cannot get free is who to sell it to, what to charge, and what to send on day 3. That is what we teach.","Our part")],
 vs_them=["A method for editing by chatting","Two tools compared, side by side","What a render costs in credits","A demo on his own footage","One video, then you are on your own"],
 vs_us=["The same method, plus who to pay you for it","One route picked for your niche, so you stop deciding","What to charge so the credits are rounding errors","Feedback on your clip, same day","A pipeline: niche, sample, message, price, retainer"],
 say="Yes - that's the method, and it works. We teach what happens after you can do it.",

 posts=[("link","The proof post","Share the video itself","This is the method, and it works. The part he didn't cover is who pays you for it - that's the bit I spend my week on."),
  ("clapperboard","The result post","Your own clip, before and after","Made this for a [niche] in [city] in 40 minutes, no camera. The owner has not filmed anything."),
  ("banknote","The price post","The numbers nobody posts","A 30-second clip costs me about $1 in credits and 12 minutes. Here is what I charge for eight of them, and why that is fair.")],

 # ---------- angle 2: who it is for ----------
 niche_sub="The method is the same everywhere. What changes is the clip you make and the reason they say yes. Pick one row, one city, twenty names.",
 niches=[("smile","Dental clinics","Talking-head clean-up of the dentist, captions on","One implant case pays for the whole year","$450"),
  ("house","Realtors","Branded title cards over listing walkthroughs","Listings expire - speed is the product","$350"),
  ("dumbbell","Gyms and studios","Member story clips built from written reviews","They need proof, not polish","$400"),
  ("sparkles","Med spas","Full-control promos in their exact brand colours","Their brand rules are strict and nobody follows them","$800"),
  ("scale","Law firms","An FAQ answer series, one question per clip","They cannot show clients, so they must show expertise","$600")],
 skip_niches=["Restaurants - no budget per clip","E-commerce - needs product footage you do not have",
   "National brands - the decision sits three cities away","Anyone under 20 reviews - no patients means no money"],
 cta_niche=("Picking the niche is the hard part","We pick it with you, then check your first ten names",
   "Members get the scoring sheet, the city picked on a call, and the first ten checked before anyone sends a message."),

 # ---------- angle 3: money ----------
 money_sub="The video tells you what a render costs. It does not tell you what to charge. Here is the gap between those two numbers, which is your income.",
 offer=("The monthly clips retainer","Eight short videos a month, captions and brand colours, posted to their schedule. Built with exactly the method in this video."),
 prices=[("Sample","$0","free","One clip, made before they ever reply. This is the whole sales process."),
   ("Starter","$450","one-off","Three finished videos in five days. The yes that is easy to say."),
   ("Monthly","$800","per month","Eight a month. The one most clients end up on, and the only one that compounds.")],
 costs=[("~20 min","setup, once, reused forever"),("~12 min","per finished clip, after the first"),
   ("~$8","credits for eight clips"),("96%","margin at $800 a month")],
 play_sub="Five steps, about four hours in total across the week. Everything here uses only what the video shows plus the pages before this one.",
 play=[("Watch the short path only","4:44 to 18:35, then 30:45 to the end. Twenty minutes, not thirty-three.","20 min"),
   ("Pick one row from page 5","One niche, one city. Write twenty names in a spreadsheet before you make anything.","45 min"),
   ("Make one clip with his method","Your top-scoring name. Use the route the page-5 row tells you, not the one you prefer.","40 min"),
   ("Send it free, no price","The clip goes first. Price only comes up after they reply, and then it is the package.","15 min"),
   ("Quote from page 6, follow up twice","Starter or Monthly. Two follow-ups, then stop and move down the list.","30 min")],
)

if __name__=='__main__':
    os.makedirs(B+'out',exist_ok=True)
    h=B+'html/breakdown-sample.html'; open(h,'w').write(build_breakdown(DATA))
    out=B+'out/AIVEB Breakdown - Claude Just Destroyed Every Video Editing Tool.pdf'
    asyncio.run(render([(h,out)])); print(out)

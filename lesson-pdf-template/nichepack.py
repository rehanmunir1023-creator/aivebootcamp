# AIVEB template #3 — Niche Pack (sales-led giveaway for US local businesses)
import asyncio, os
from builder import (B, OR, INK, G, CC, qr, ic, E, mkl, MARK, LOGO, CSS, WMC, page, H, foot, closing, render, GRADS)
from breakdown import EXTRA as BD_EXTRA, wrap, NOTES
from np_visuals import thumb, dm, GR, P3, plate, numtile, harrow, hul, hcirc, hitag, h3
from np_css import NP

SKOOL="https://www.skool.com/ai-video-editing-bootcamp-1248/about"

EXTRA = BD_EXTRA + '''
.npcov{background:linear-gradient(155deg,#FFF1E6 0%,#FBFAF8 42%,#EAF1FF 100%)}
.npkick{display:inline-flex;align-items:center;gap:8px;background:INK;color:#fff;border-radius:30px;padding:7px 14px;font-size:10.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase}
.nph{position:absolute;left:52px;top:124px;right:300px}
.nph h1{font-family:'Inter Display';font-size:62px;font-weight:800;letter-spacing:-.04em;line-height:.98;margin:14px 0 12px}
.nph h1 span{color:OR}
.nph p{font-size:16.5px;line-height:1.5;color:GRY}
.npav{position:absolute;right:10px;top:150px;height:300px;filter:drop-shadow(0 20px 28px rgba(120,50,10,.2));-webkit-mask-image:linear-gradient(180deg,#000 82%,transparent 100%)}
.npcovhand{position:absolute;right:46px;top:84px;z-index:4;text-align:right}
.npcovhand .hand{font-size:23px;transform:rotate(-5deg);display:block;margin-bottom:-4px}
.npgrid{position:absolute;left:52px;right:52px;top:470px;display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.npg{background:#fff;border:1px solid #ececef;border-radius:18px;padding:14px;box-shadow:0 8px 22px rgba(0,0,0,.05)}
.npg .ici{width:34px;height:34px;border-radius:11px;margin-bottom:10px}
.npg b{display:block;font-family:'Inter Display';font-size:24px;font-weight:800;letter-spacing:-.03em}
.npg span{font-size:11.5px;color:GRY;line-height:1.35;display:block}
/* sales CTA band */
.ctab{display:flex;align-items:center;gap:16px;margin:0 52px;background:INK;color:#fff;border-radius:20px;padding:16px 18px;position:relative;z-index:2;overflow:hidden}
.ctab:after{content:"";position:absolute;right:-70px;top:-90px;width:260px;height:260px;border-radius:50%;background:radial-gradient(circle,rgba(255,106,19,.38),transparent 65%)}
.ctab>svg{width:74px;height:74px;border-radius:9px;flex:none;position:relative}
.ctab .cb{flex:1;position:relative}
.ctab .ck{font-size:10px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#FFB27F}
.ctab b{display:block;font-family:'Inter Display';font-size:19px;font-weight:800;letter-spacing:-.02em;margin:3px 0}
.ctab span{font-size:12px;color:#c7c7cc}
.ctab .go{position:relative;background:linear-gradient(145deg,#FF8A3D,#FF5A00);color:#fff;font-weight:800;font-size:13px;padding:12px 18px;border-radius:30px;white-space:nowrap;display:inline-flex;align-items:center;gap:7px;box-shadow:0 10px 22px rgba(255,106,19,.35)}
.cbar{display:flex;align-items:center;justify-content:space-between;gap:14px;margin:0 52px;background:linear-gradient(145deg,#FF8A3D,#FF5A00);color:#fff;border-radius:16px;padding:12px 18px;position:relative;z-index:2}
.cbar b{font-size:14.5px}.cbar span{font-size:12px;opacity:.92}
.cbar .mini{background:#fff;color:INK;font-weight:800;font-size:12px;padding:8px 14px;border-radius:30px;white-space:nowrap}
/* pricing */
.pricew{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:0 52px;position:relative;z-index:2}
.price{background:#fff;border:1px solid #ececef;border-radius:20px;padding:18px;box-shadow:0 10px 26px rgba(0,0,0,.05);display:flex;flex-direction:column}
.price.best{background:INK;color:#fff;border-color:INK}
.price .pk{font-size:10px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:OR}
.price h4{font-family:'Inter Display';font-size:20px;font-weight:800;letter-spacing:-.02em;margin:5px 0 2px}
.price .amt{font-family:'Inter Display';font-size:30px;font-weight:800;letter-spacing:-.03em}
.price .amt small{font-size:12px;font-weight:600;color:GRY}
.price.best .amt small{color:#a1a1a6}
.price ul{list-style:none;margin-top:10px}
.price li{font-size:12px;line-height:1.45;padding:5px 0 5px 18px;position:relative}
.price li:before{content:"✓";position:absolute;left:0;color:OR;font-weight:800;font-size:11px}
.price .tagbest{position:absolute;right:14px;top:-10px;background:OR;color:#fff;font-size:9.5px;font-weight:800;letter-spacing:.1em;padding:4px 10px;border-radius:20px}
.addon{margin:12px 52px 0;background:#fff;border:1px solid #ececef;border-radius:18px;overflow:hidden;position:relative;z-index:2}
.addrow{display:grid;grid-template-columns:1fr 150px;padding:11px 18px;border-bottom:1px solid #f2f2f4;font-size:12.5px}
.addrow:last-child{border:0}.addrow b{text-align:right;font-size:13px}
.addrow.h{background:#FAFAFB;font-size:9.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:GRY}
.addrow.h b{text-align:right}
''' + NP

EXTRA = EXTRA.replace('OR',OR).replace('INK',INK).replace('GRY',G).replace('CC',CC)

def ctab(k,b,s,btn="Join the Bootcamp"):
    return f'<a class="ctab" href="{SKOOL}">{qr(SKOOL)}<div class="cb"><div class="ck">{E(k)}</div><b>{E(b)}</b><span>{E(s)}</span></div><span class="go">{btn} {ic("arrow-right",14,"#fff")}</span></a>'
def cbar(b,s,btn="See the Bootcamp"):
    return f'<a class="cbar" href="{SKOOL}"><div><b>{E(b)}</b><br><span>{E(s)}</span></div><span class="mini">{btn} →</span></a>'
def sub(t):
    return f'<p class="sub" style="margin-bottom:12px">{mkl(t)}</p>'

TOTAL=19

def build_pack(d):
    nm=d['niche']; cr='Niche Pack · '+nm
    P=[]
    # ---------------- 1 cover ----------------
    stats=''.join(f'<div class="npg"><div class="ici">{ic(i,16,OR)}</div><b>{b}</b><span>{E(s)}</span></div>' for i,b,s in d['stats'])
    P.append(f'''<div class="pg npcov"><div class="orb o1"></div><div class="grid"></div>{WMC}
<div class="ph">{LOGO}<span class="crumb">{cr}</span></div>
<div class="nph"><span class="npkick">{ic("crown",13,"#fff")} Free niche pack</span>
<h1>{E(d["h1a"])}<br><span class="ser">{E(d["h1b"])}</span>{hul(232)}</h1><p>{E(d["sub"])}</p></div>
<div class="npcovhand"><span class="hand">everything you need<br>to land one client</span></div>
<img class="npav" src="{B}av/point.png">
<div class="npstrip">{''.join(thumb(k,i,du,c,person=(k==0),w=104) for k,(i,du,c) in enumerate(d['cover_thumbs']))}
<div class="npsnote"><b>{E(d['strip_h'])}</b><span>{E(d['strip_s'])}</span></div></div>
<div class="npgrid">{stats}</div>
<div style="position:absolute;left:52px;right:52px;bottom:118px">{ctab(d["cta1"][0],d["cta1"][1],d["cta1"][2],"Get the full system")}</div>
{foot(1,TOTAL)}</div>''')

    # ---------------- 2 start here ----------------
    use=''.join(f'<div class="use">{plate(i,k,num=f"0{k+1}")}<b>{E(t)}</b><span>{E(s)}</span></div>'
                for k,(i,t,s) in enumerate(d['howto']))
    idx=''.join(f'<div class="idx"><div class="ii" style="background:{P3[k%len(P3)]}">{ic(i,15,"#fff")}</div>'
                f'<div><b>{E(t)}</b><span>{E(s)}</span></div><span class="pgn">{p:02d}</span></div>'
                for k,(i,t,s,p) in enumerate(d['index']))
    P.append(page(2,TOTAL,H('Start','here','read this bit, honestly')
      +sub(d['intro'])
      +hitag("do them in this order")+f'<div class="usew">{use}</div>'
      +'<div class="pagefill" style="top:446px">'
      +f'<div class="h3" style="margin:0 52px 10px">What is <span class="ser" style="color:{OR}">inside</span> {hul(96)}</div>'
      +f'<div class="idxw">{idx}</div>'
      +'<div style="height:12px"></div>'+ctab(d["cta2"][0],d["cta2"][1],d["cta2"][2])+'</div>',cr))

    # ---------------- 3 why they buy ----------------
    why=''.join(f'<div class="why2"><div class="wi" style="background:{GR[k%len(GR)]}">{ic(i,22,"#fff")}</div><b>{E(t)}</b><p>{mkl(p)}</p>'
                f'<div class="wq"><b>say it like this</b>\u201c{E(q)}\u201d</div>'
                f'<div class="sl">{ic("banknote",15,"#12A150")}{E(sl)}</div></div>' for k,(i,t,p,sl,q) in enumerate(d['why'][:4]))
    P.append(page(3,TOTAL,H('Why clinics','buy video','what they really want')
      +wrap(hitag("learn one of these by heart")+f'<div class="whyw">{why}</div>'+ctab(d["cta3"][0],d["cta3"][1],d["cta3"][2]),False),cr))

    # ---------------- 4 + 5 the 8 videos ----------------
    def clipcards(items,off):
        return ''.join(f'<div class="clip2">'+thumb(off+k,ic_,mt[0],cap,person=(off+k==0),w=126)
            +f'<div class="cb2"><span class="no">VIDEO {off+k+1:02d}</span><b>{E(t2)}</b><p>{mkl(p)}</p>'
            +f'<div class="need">{ic("package",13,OR)}<span><b>You need:</b> {E(nd)}</span></div>'
            +f'<div class="sells">{ic("trending-up",13,"#12A150")}{E(sl)}</div>'
            +'<div class="meta">'+''.join(f'<i>{E(m)}</i>' for m in mt)+'</div></div></div>'
            for k,(t2,p,mt,ic_,cap,nd,sl) in enumerate(items))
    P.append(page(4,TOTAL,H('The 8 videos','to make','start with number 1')
      +wrap(sub(d["clips_sub"])+hitag("number 01 is the one you give away")+f'<div class="clipw2">{clipcards(d["clips"][:4],0)}</div>',False),cr))
    P.append(page(5,TOTAL,H('The 8 videos','to make','four more')
      +wrap(hitag("these four are the ones they pay for")+f'<div class="clipw2">{clipcards(d["clips"][4:],4)}</div>'+cbar(d["cta4"][0],d["cta4"][1]),False),cr))

    # ---------------- 6 how to make the first one ----------------
    mk=''.join(f'<div class="mk">{numtile(k+1,k,56)}<div class="mkb"><div class="mkt"><b>{E(t)}</b><span class="min">{E(mins)}</span></div>'
               f'<p>{mkl(p)}</p>'+(f'<div class="warn">{ic("triangle-alert",13,"#B42318")}{E(w)}</div>' if w else '')+'</div></div>'
               for k,(t,mins,p,w) in enumerate(d['make']))
    P.append(page(6,TOTAL,H('Make the first','one today',"about 40 minutes")
      +sub(d['make_sub'])+hitag("no camera, no editing software")
      +'<div class="pagefill" style="top:250px">'+f'<div class="mkw">{mk}</div>'
      +'<div style="height:12px"></div>'+cbar(d["cta5"][0],d["cta5"][1],"Get the templates")+'</div>',cr))

    # ---------------- 7 the prompts ----------------
    pr=''.join(f'<div class="pc"><div class="pch"><div class="pri">{ic("message-square-text",18,"#fff")}</div>'
               f'<div class="pcn"><span>Prompt {k+1} · {E(tag)}</span><b>{E(t)}</b></div>'
               f'<span class="cp">{ic("copy",12,G)} Copy</span></div><div class="ptxt">{mkl(p)}</div></div>'
               for k,(tag,t,p) in enumerate(d['prompts']))
    P.append(page(7,TOTAL,H('Copy.','Paste. Done.','swap the orange bits')
      +sub(d['prompt_sub'])+hitag("read what comes back out loud")+pr
      +f'<div class="ruleline">{ic("info",15,"#C2410C")}<span><b>One rule:</b> {E(d["prompt_rule"])}</span></div>'
      +'<div style="height:12px"></div>'+cbar(d["cta_pr"][0],d["cta_pr"][1],"Get the prompt pack"),cr))

    # ---------------- 8 the rules ----------------
    rl=''.join(f'<div class="rul">{plate(i,k+2,chip=c)}<b>{E(t)}</b><span>{mkl(s)}</span></div>'
               for k,(i,t,s,c) in enumerate(d['rules'][:6]))
    br=d['rules'][6]
    P.append(page(8,TOTAL,H('What makes it','actually work','learn these six')
      +sub(d['rules_sub'])+hitag("break these and it will not convert")+f'<div class="rulw">{rl}</div>'
      +f'<div class="bigrule">{numtile(7,0,54)}<div class="brb"><b>{E(br[1])}</b><span>{E(br[2])}</span></div>'
      f'<span class="hand" style="color:#FFB27F;font-size:21px;position:relative;transform:rotate(-3deg)">this one<br>pays you</span></div>'
      +'<div style="height:12px"></div>'+ctab(d["cta6"][0],d["cta6"][1],d["cta6"][2]),cr))

    # ---------------- 9 + 10 hooks ----------------
    def hookcards(items,off):
        return ''.join(f'<div class="hook2"><div class="hkn" style="background:{GR[(off+k)%len(GR)]}">{off+k+1:02d}</div>'
            f'<div><q>{E(h)}</q><span>{E(w)}</span></div>'
            f'<div class="hkx"><span class="hkt">{E(u)}</span><div class="hkm">'
            +''.join(f'<i class="{"on" if j<sc else ""}"></i>' for j in range(6))
            +f'</div><span class="hks">{sc*0.5:.1f}s to say</span></div></div>'
            for k,(h,w,u,sc) in enumerate(items))
    P.append(page(9,TOTAL,H('Hooks that','stop the scroll','your first 3 seconds')
      +wrap(sub("Read it out loud. If it takes longer than three seconds to say, cut it.")+hitag("one hook, one video - never two")+f'<div class="hookw2">{hookcards(d["hooks"][:5],0)}</div>',False),cr))
    P.append(page(10,TOTAL,H('Five more','hooks','mix and match')
      +wrap(hitag("test two openings on the same clip")+f'<div class="hookw2">{hookcards(d["hooks"][5:],5)}</div>'+cbar(d["cta7"][0],d["cta7"][1]),False),cr))

    # ---------------- 11 find the clients ----------------
    srch=''.join(f'<div class="srch">{ic("search",14,OR)}<span>{mkl(x)}</span></div>' for x in d['searches'])
    scr=''.join(f'<div class="scr">{ic(i,14,OR)}<span>{mkl(t)}</span><i>{E(v)}</i></div>' for i,t,v in d['score'])
    go=''.join(f'<div class="r">{ic("check",13,"#15803D")}<span>{mkl(x)}</span></div>' for x in d['green'])
    no=''.join(f'<div class="r">{ic("x",13,"#B42318")}<span>{mkl(x)}</span></div>' for x in d['red'])
    P.append(page(11,TOTAL,H('Find 20 clinics','in one day','then work top down')
      +sub(d['find_sub'])+hitag("one city at a time")
      +f'''<div class="prow">
<div class="pcard"><div class="ph3">{ic("map-pin",18,OR)}<b>Type exactly this into Google Maps</b></div>{srch}
<div class="hand hinl" style="margin-top:10px;font-size:19px">one city at a time — never "USA"</div></div>
<div class="pcard"><div class="ph3">{ic("list-checks",18,OR)}<b>Score each one out of 5</b></div>{scr}</div></div>
<div class="flagw"><div class="flg go"><div class="fh">{ic("thumbs-up",15,"#15803D")}They need you if…</div>{go}</div>
<div class="flg no"><div class="fh">{ic("thumbs-down",15,"#B42318")}Skip them if…</div>{no}</div></div>'''
      +h3('Your sheet,','five columns')+'<div class="strip5" style="margin-top:0">'+''.join(f'<div class="st5"><b>Column {j+1}</b><span>{E(x)}</span></div>' for j,x in enumerate(d['columns']))+'</div>'
      +'<div style="position:absolute;left:0;right:0;bottom:86px">'+ctab(d["cta8"][0],d["cta8"][1],d["cta8"][2])+'</div>',cr))

    # ---------------- 12 pricing ----------------
    prc=''.join(f'<div class="price{" best" if bst else ""}">{"<span class=tagbest>MOST TAKEN</span>" if bst else ""}<div class="pk">{E(k)}</div><h4>{E(t)}</h4><div class="amt">{E(a)} <small>{E(per)}</small></div><ul>'+''.join(f'<li>{E(x)}</li>' for x in items)+'</ul></div>' for k,t,a,per,items,bst in d['packages'])
    addon=''.join(f'<div class="addrow"><span>{E(a)}</span><b>{E(b)}</b></div>' for a,b in d['addons'])
    P.append(page(12,TOTAL,H('What to sell','and for how much','suggested, not gospel')
      +'<div class="pagefill">'+hitag("quote the package, never an hour")+sub('Starting points for a mid-size US city. Quote the package, never an hourly rate — the moment you sell hours, you are competing with every editor on earth.')
      +f'<div class="pricew">{prc}</div>'
      +f'<div class="addrow h" style="margin:16px 52px 0;position:relative;z-index:2;border-radius:14px 14px 0 0"><span>Add-ons</span><b>Typical price</b></div><div class="addon" style="margin-top:0;border-radius:0 0 18px 18px">{addon}</div>'
      +f'<div class="ruleline">{ic("info",15,"#C2410C")}<span><b>Never discount the price, discount the volume.</b> {E(d["price_rule"])}</span></div>'
      +'<div style="flex:1;min-height:10px"></div>'+ctab(d["cta9"][0],d["cta9"][1],d["cta9"][2])+'</div>',cr))

    # ---------------- 13 objections ----------------
    ob=''.join(f'<div class="obj"><div class="oq"><q>{E(q)}</q><span>{E(w)}</span></div>'
               f'<div class="oarr">{ic("corner-down-right",18,OR)}</div><div class="oa">{mkl(a)}</div></div>'
               for q,w,a in d['objections'])
    P.append(page(13,TOTAL,H('What they say','and your reply','say it in one breath')
      +sub(d['obj_sub'])+hitag("learn the reply, not the theory")
      +'<div class="pagefill" style="top:244px">'+f'<div class="objw">{ob}</div>'
      +'<div style="height:12px"></div>'+cbar(d["cta10"][0],d["cta10"][1],"Practise with us")+'</div>',cr))

    # ---------------- 14 messages ----------------
    msgs=''.join(dm('r',t,k,mkl(b),i) for i,k,t,b in d['messages'])
    P.append(page(14,TOTAL,H('The messages','that get replies','swap the orange bits')
      +wrap(sub(d["msg_sub"])+hitag("the video goes first, always")+msgs
      +'<div class="ncw" style="margin:8px 0 0">'+''.join(f'<div class="nc">{ic("x",14,"#C2410C")}{E(x)}</div>' for x in d['msg_dont'])+'</div>',
      note=('Your send list','write it down now - it is the only way you will remember to follow up',
            ['Clinic sent to / date / follow up on'],'two follow-ups, then stop')),cr))

    # ---------------- 15 first 30 days ----------------
    tl=''.join(f'<div class="tl">{numtile(k+1,k,52)}<div class="tlb"><div><b>{E(t)}</b><p>{mkl(p)}</p></div><span class="wn">{E(w)}</span></div></div>'
               for k,(t,p,w) in enumerate(d['first30']))
    P.append(page(15,TOTAL,H('Keep them past','month one','this is the real money')
      +sub(d['f30_sub'])+hitag("deliver early, every single time")
      +'<div class="pagefill" style="top:250px">'+f'<div class="tlw">{tl}</div>'
      +'<div style="height:12px"></div>'+ctab(d["cta11"][0],d["cta11"][1],d["cta11"][2])+'</div>',cr))

    # ---------------- 16 week one ----------------
    ic_week=["list-checks","clapperboard","send","film","mail","clock","phone"]
    wk=''.join(f'<div class="wkc">{plate(ic_week[k],k,num=f"0{k+1}",chip=f"Day {k+1}")}'
               f'<b>{E(t)}</b><span class="d">{mkl(sx)}</span><span class="tgt">{E(g)}</span></div>'
               for k,(t,sx,g) in enumerate(d['week']))
    wk+=('<div class="wkc wkend">'+harrow(86,52,flip=True)
         +'<span class="hand">that is the whole week.<br>one booked call and<br>you are in business.</span></div>')
    P.append(page(16,TOTAL,H('Your first','week','tick them off')
      +sub(d['week_sub'])+hitag("about an hour a day - no more")
      +'<div class="pagefill" style="top:244px">'+f'<div class="wk3">{wk}</div>'
      +'<div style="height:12px"></div>'+ctab(d["cta12"][0],d["cta12"][1],d["cta12"][2],"Start today")+'</div>',cr))

    return '<!DOCTYPE html><html><head><meta charset="utf-8"><style>'+CSS+EXTRA+'</style></head><body class="pack">'+''.join(P)+''.join(closing(17,TOTAL))+'</body></html>'

DENTIST=dict(
 niche="Dental clinics", who="dental clinics", h1a="The dental clinic", h1b="video pack.",
 sub="8 videos a dental clinic will pay for, how to actually make the first one, what to charge, and what to say when they push back. Everything made by chatting with AI — no camera crew, no editing software.",
 stats=[("film","8","videos mapped out"),("zap","10","hooks ready to use"),("banknote","3","packages to sell"),("message-circle","5","objections answered")],
 cover_thumbs=[("user-round","0:30","MEET DR. [NAME]"),("smile","0:45","HOW IT WORKS"),("star","0:15","BEFORE / AFTER")],
 strip_h="This is what you hand them.",
 strip_s="Three finished clips, made by chatting with AI. No camera, no editing software, about 40 minutes for the first one.",
 cta1=("Made by the AI Video Editing Bootcamp","Every video in this pack is one template and one conversation.","We teach the exact method, with the templates and feedback on your work."),

 # ---- page 2: start here ----
 intro="This is not a theory pack. Work through it in order and by Sunday you will have one finished video, twenty clinics to send it to, and a price to quote. Nothing in here needs a camera, a studio, or editing software.",
 howto=[("eye","Read it once","Twenty minutes, front to back. Do not start making anything yet."),
        ("clapperboard","Make video 01","Page 06 walks you through it. One clinic, one clip, no payment involved."),
        ("send","Send it free","Page 14 has the message. Attach the video. Ask for nothing."),
        ("banknote","Quote the package","When they reply, page 12 is your price list and page 13 is your answers.")],
 index=[("heart-handshake","Why they buy","the four reasons that close",3),
        ("film","The 8 videos","what to make, in order",4),
        ("clapperboard","Make the first one","five steps, about 40 minutes",6),
        ("message-square-text","The prompts","copy, paste, swap the orange",7),
        ("badge-check","The six rules","what makes dental video work",8),
        ("zap","10 hooks","your first three seconds",9),
        ("map-pin","Find 20 clinics","search strings and red flags",11),
        ("banknote","Prices","three packages and add-ons",12),
        ("message-circle","Objections","what to say back",13),
        ("mail","The messages","DM, cold email, follow-up",14),
        ("calendar-check","First 30 days","how to keep the retainer",15),
        ("list-checks","Week one","seven days, seven jobs",16)],
 cta2=("Where this pack comes from","We teach people to make all 8 of these by chatting with AI.","No editing software, no camera. Templates, prompts and feedback inside the Bootcamp."),

 # ---- page 3 ----
 why=[("smile","They sell trust, not teeth","People choose a clinic they already feel safe with. Video is the fastest way for a nervous patient to meet the dentist before booking.","Sell: the sample clip first, free","Most people who find you are scared, not shopping. Let them meet you before they ring."),
   ("phone-call","One new patient pays for months","A single implant or aligner case is worth more than a year of your fee. That maths makes video an easy yes.","Sell: a monthly package, not one video","If one of these brings you a single implant case, the whole year has paid for itself."),
   ("calendar-check","They have gaps to fill","Quiet mornings and cancellations are lost money. Short video about a specific treatment fills specific chairs.","Sell: one clip per treatment they want to fill","Which treatment has gaps right now? That is the one we make a video for first."),
   ("star","Reviews are already there","Good clinics sit on hundreds of written reviews nobody reads. Turning them into video is new content with zero filming.","Sell: a review series, no filming needed","You already have 300 reviews doing nothing. I can turn ten of them into videos this month.")],
 cta3=("You are not selling video","You are selling a full appointment book.","That sentence is the whole pitch. Members practise it on a live call before they ever use it."),

 # ---- pages 4-5 ----
 clips_sub="Make number 1 first and send it free. It is the sample that starts every conversation.",
 clips=[("Meet the dentist","A 30-second introduction: name, why they do this work, what a nervous patient can expect. Warm, no jargon.",["30s","9:16","Reels"],"user-round","MEET DR. [NAME]","one face photo + their About paragraph","Your free sample. Opens every door."),
   ("One treatment explained","Pick the treatment they most want to sell. Explain it in plain words with simple on-screen steps.",["45s","Captions","Reels"],"smile","HOW IT WORKS","the treatment name + 3 steps","The clip that fills a quiet Tuesday."),
   ("A review brought to life","Take one written review and build it as a quote card sequence with calm motion. Nothing to film.",["20s","No filming","Stories"],"quote","REAL PATIENT","one 5-star review, copy-pasted","Sells as a 10-video series on its own."),
   ("Before and after","Their own case photos, revealed with a clean wipe. Only with the patient's written permission.",["15s","Photos only","Reels"],"star","BEFORE / AFTER","two case photos + written consent","Their highest-saved post, every time."),
   ("Price and payment plans","The question everyone asks and nobody answers publicly. Clear figures, no surprises.",["30s","Text-led","Site"],"banknote","WHAT IT COSTS","their price list + plan terms","Cuts the time-wasting enquiries out."),
   ("What to expect on day one","Walk through the first visit, step by step, so the fear drops before they call.",["45s","Captions","Ads"],"calendar-check","YOUR FIRST VISIT","5 steps of their actual process","Goes on the website. Never expires."),
   ("The myth buster","One common belief about dental work, answered in 20 seconds by the dentist.",["20s","Series","Reels"],"flame","IS THIS TRUE?","one question they get weekly","A month of content from one phone call."),
   ("The offer clip","Whatever they are pushing this month: a check-up offer, whitening, free consultation. One clear action.",["20s","Ad-ready","Meta ads"],"megaphone","THIS MONTH ONLY","this month's offer + the deadline","The one they will pay to boost.")],
 cta4=("All 8 of these are one template each","Members get the template, the prompt and the feedback on what they made."),

 # ---- page 6: make it ----
 make_sub="This is video 01, the free sample. You are not filming anything and you are not opening editing software. Everything below happens in a chat window.",
 make=[("Steal the raw material","10 min","Open the clinic's Google Business Profile and About page. Save three photos — the dentist's face, the room, one result — and copy the paragraph where they describe themselves. That paragraph is your script source.","Never use stock photos of models. Patients spot them and it kills the trust you are selling."),
   ("Write 65 words, not 200","5 min","Thirty seconds of speech is about 65 words. Paste their About text into the chat with prompt 1 on the next page and ask for exactly 65 words in plain English at a sixth-grade reading level.",""),
   ("Build five scenes","15 min","Split the 65 words into five beats of six seconds. Scene 1 is the dentist's face, scene 5 is the action. Describe each beat to the AI and let it lay out the motion, the text and the timing.","If a scene needs two ideas, it is two scenes. One idea per six seconds."),
   ("Caption it in their colour","5 min","Pull the clinic's main colour straight off their website logo and use it for the caption highlight. It takes two minutes and it is the single thing that makes the clip look commissioned rather than generic.",""),
   ("Export two sizes","5 min","9:16 for Reels and a 1:1 for their Google Business Profile. Send both. Nobody else sends both, and the square one is the reason they reply.","")],
 cta5=("Stuck on any step? That is what the community is for","Post what you made and get it fixed the same day."),

 # ---- page 7 ----
 prompt_sub="Three prompts. Paste them into Claude, ChatGPT or whatever you use. Replace the orange parts with the clinic's real words.",
 prompts=[("the script","Turn their About page into 65 words",
   "You write short video scripts for dental clinics. Here is the clinic's own About text: [paste it]. Write a 30-second script, exactly 65 words, spoken by the dentist in first person. Sixth-grade reading level. No jargon, no 'state of the art', no 'passionate about smiles'. Open with the single thing a nervous patient is most afraid of. Close with one action: [book online / call the clinic]. Give me the script only."),
  ("the hooks","Ten openings, under three seconds each",
   "Here is my 30-second dental script: [paste it]. Write 10 alternative opening lines, each under 8 words, that a person would stop scrolling for. Mix these angles: the fear, the price, the time it takes, the thing they got wrong. No puns, no 'Did you know'. Number them and mark the one you would bet on."),
  ("the review clip","One written review, one 20-second video",
   "Here is a real patient review for a dental clinic: [paste the review]. Build me a 20-second vertical video from it with no filming: 4 text cards of 5 seconds each. Card 1 is the patient's fear in their own words, card 4 is the result. Keep their wording, cut the filler. Give me the on-screen text, the timing and one line of motion direction per card.")],

 prompt_rule="never paste the prompt and walk away. Read what comes back out loud. If you would not say it to a patient, ask for it again, shorter.",
 cta_pr=("The full prompt pack is 40+ prompts","One for every video type, niche by niche, updated as the models change."),
 columns=["Clinic name and suburb","Owner's first name","Rating and review count","What is weak (site / IG / no video)","Score out of 5"],
 price_rule="If they flinch at $800, offer 4 videos at $450 - never 8 videos at $450. Cutting the price teaches them your work was overpriced.",

 # ---- page 8 ----
 rules_sub="Six things that separate a clip a clinic posts from a clip a clinic pays for. Every one of them is free to apply.",
 rules=[("user-round","A face in frame one","A human face in the [first frame] beats a logo every time. Open on the dentist, never on the building.","Frame 1"),
   ("captions","Captions always on","Most of these are watched with [the sound off] in a waiting room or a bed at 11pm. No captions, no views.","Silent"),
   ("map-pin","Say the city out loud","\"in [city]\" beats \"near you\". It is the difference between a view and a booking, and it costs you one word.","One word"),
   ("focus","One idea per video","If the script needs the word [and], you have two videos. Split it and charge for both.","Split it"),
   ("eye-off","Never show the drill","No instruments, no needles, no open mouths in the [first three seconds]. You are selling calm, not clinical.","First 3s"),
   ("megaphone","One action at the end","'Call or book or DM us' gets [none of the three]. Pick one and repeat it on screen and out loud.","Pick one"),
   ("clock","Post at 8pm, not 9am","People book dentists at night, lying in bed, when the tooth hurts. Deliver the clips ready to post in the evening slot and say so when you hand them over — it is the kind of detail that gets you kept on.","")],
 cta6=("Rules like these for every niche","We keep a tested list for dentists, realtors, gyms and more.","Members get the current one each month, with the examples that prove it."),

 # ---- pages 9-10 ----
 hooks=[("Nervous about the dentist? Watch this first.","Names the feeling that stops people booking.","Video 01",5),
   ("This is what [treatment] actually costs in [city].","Price plus place beats every clever line.","Video 05",5),
   ("Your first visit, start to finish - in 40 seconds.","Removes the fear of the unknown.","Video 06",5),
   ("3 things we wish every patient knew.","Numbered lists hold attention to the end.","Video 07",4),
   ("We fixed this in one appointment.","A result in the first second.","Video 04",3),
   ("You don't need [the scary option]. Here's why.","Relief, immediately.","Video 07",4),
   ("POV: you finally stopped putting it off.","Fits how people already scroll.","Video 01",4),
   ("A patient asked us this yesterday.","Real, current, human.","Video 03",3),
   ("Why your teeth hurt when you drink something cold.","A symptom they have right now.","Video 02",5),
   ("Booked out until [month]. Here's how to get in sooner.","Scarcity, said plainly.","Video 08",5)],
 cta7=("Want the hooks that are working this week?","Members get a tested hook set every week, plus the template to build them."),

 # ---- page 11 ----
 find_sub="Twenty is the number. Fewer and you will take a bad client out of fear; more and you will never send anything. Build the list in one sitting, in a spreadsheet, and work down it.",
 searches=["dentist [city name]","cosmetic dentist near [suburb]","invisalign provider [city name]","emergency dentist [city name]"],
 score=[("star","Rating between [4.3 and 4.8]","sweet spot"),
   ("message-square","More than [80] Google reviews","has budget"),
   ("camera","Instagram quiet for [2+ months]","has a gap"),
   ("image","Website hero is a stock photo","needs you"),
   ("megaphone","Already running Google Ads","spends money")],
 green=["Reviews mention [nervous], [anxious] or [gentle] - that is your video angle, written for you",
   "The owner's name is on the door. One decision maker, one yes",
   "They post photos but no video at all",
   "They sell one high-value treatment: implants, aligners, veneers"],
 red=["Under [20 reviews] - no patients means no budget",
   "A corporate chain — the decision sits three cities away",
   "A video agency already credited in their bio",
   "Rating under [4.0] - your video will not fix their real problem"],
 cta8=("Finding the list is the easy half","Members get the spreadsheet, the scoring sheet and the city picked with them.","Then we check the first ten before anyone sends a message."),

 # ---- page 12 ----
 packages=[("Starter","The sample set","$450","one-off",["3 finished videos","Captions and brand colours","Delivered in 5 days","You keep the files"],False),
   ("Monthly","The one most clinics take","$800","per month",["8 videos a month","Hooks written for each","Two revision rounds","Posted to their schedule"],True),
   ("Growth","Video plus ads","$1,500","per month",["12 videos a month","Two openings tested per ad","Meta ads set up and managed","Monthly results report"],False)],
 addons=[("Extra video, same month","$90 each"),("Meta ads management","$400 / month"),("Website hero video","$350 one-off"),("Rush delivery, 48 hours","+30%"),("Monthly report and call","$120 / month")],
 cta9=("Not sure what your city supports?","Members price their first client with us, on a call.","Plus the proposal, the contract and the delivery checklist, all done for you."),

 # ---- page 13 ----
 obj_sub="Every one of these is a real sentence you will hear in your first ten conversations. Learn the reply, not the theory.",
 objections=[("How much is it?","asked before they have seen anything","The sample is free — I will make it whether or not we work together. If you like it, packages start at [$450]. Want me to go ahead?"),
   ("We already have someone doing our marketing.","the most common one, and it is not a no","Good, I am not replacing them. I make the video, they post it. Want me to send one so they have something to post this week?"),
   ("We tried video and it did nothing.","almost always a clinic tour","Was it a tour of the practice? Those never work. The ones that work answer a question a patient types at 11pm. Let me show you one."),
   ("Send me a proposal.","usually a soft no","Sure — one page, in your inbox today. I am also sending a second video for [the treatment you are promoting] so there is something to look at."),
   ("We don't have time to film.","the fear behind most of the no's","You film nothing. I need three photos and ten minutes on the phone, once. Everything after that happens without you.")],
 cta10=("Hearing these out loud is the hard part","Members run the call with us before they run it with a clinic."),

 # ---- page 14 ----
 msg_sub="Send the sample first. All three of these assume the video is already made and attached.",
 msg_dont=["Don't open with your price","Don't attach a PDF they must open","Don't send Monday morning","Don't follow up more than twice"],
 messages=[("send","Message 1 · Instagram DM","The sample-first DM","Hi [name], I made a short video for [clinic] using one of your recent posts — cut it clean and added captions so it holds attention. It's attached, free to use, no strings. Want me to do your next three?"),
   ("mail","Message 2 · Cold email","Subject: a video for [clinic], already made","Hi [name], I work with dental clinics on short video. Rather than pitch you, I made one: [link]. It's yours to post whether or not we ever speak. If you'd like eight a month like it, I'll send the options. — [your name]"),
   ("clock","Message 3 · The follow-up (day 4)","One line, no pressure","Hi [name], just checking the video reached you. Happy to make two more for the [treatment] you're promoting — no charge until you're happy with them.")],

 # ---- page 15 ----
 f30_sub="Winning the first month is a sample and a message. Winning the second month is everything below. Most people lose the client here, not at the pitch.",
 first30=[("Day 1 — ask once, ask for little","One form: logo file, brand colour, five photos, and the one treatment they want to fill this month. Never go back for more.","Setup"),
   ("Day 3 — deliver early, not perfect","Send two videos four days before you promised. Early beats polished, and it buys you the whole month.","2 videos"),
   ("Day 7 — ask what got saved","Saves and shares, not views. Then make two more like whichever one won.","Check in"),
   ("Day 14 — three numbers, no dashboard","Posted, views, saves. One line in an email. A dashboard makes them feel audited; three numbers make them feel informed.","Report"),
   ("Day 21 — offer the thing that worked","If the price clip got saved, offer the payment-plan series. Sell the next thing off the evidence, not off a menu.","Upsell"),
   ("Day 30 — renew in one sentence","\"Same again next month, or do you want to swap in something new?\" Never book a renewal meeting. Meetings give them a place to say no.","Renew")],
 cta11=("Month two is where the income actually starts","Members bring their first delivery month in and we pull it apart together.","Templates, the report format and the renewal line, all written for you."),

 # ---- page 16 ----
 week_sub="Seven days, seven jobs, about an hour each. Do them in order and do not skip day 1 — the list is what makes the rest of the week possible.",
 week=[("Pick one city, list 20 clinics","Use the searches and scorecard on page 11. Spreadsheet, [five columns], one sitting.","target: 20 rows"),
   ("Make the 'Meet the dentist' clip","For your [top-scoring] clinic only. Follow the five steps on page 6.","target: 1 finished clip"),
   ("Send message 1 to five clinics","Video attached, [no price] mentioned. [Evening], not morning.","target: 5 DMs sent"),
   ("Make two more clips while you wait","Video 02 and 03 from page 4. [Different clinics], so you have samples ready.","target: 3 clips total"),
   ("Send the cold email to ten more","Message 2 on page 14. The [subject line] matters more than the body.","target: 10 emails"),
   ("Follow up with everyone from day 3","One line, no pressure. Then stop - [two follow-ups] is the limit.","target: 5 follow-ups"),
   ("Book one call and quote a package","Use the prices on page 12 and the answers on page 13. [One booked call] is a successful week.","target: 1 call booked")],
 cta12=("You don't have to do week one alone","Post your first clip and get it fixed the same day","Members send their work in and get it pulled apart, kindly, by people doing exactly the same thing."),
)

if __name__=='__main__':
    os.makedirs(B+'out',exist_ok=True); os.makedirs(B+'html',exist_ok=True)
    h=B+'html/nichepack-dentists.html'; open(h,'w').write(build_pack(DENTIST))
    out=B+'out/AIVEB Niche Pack - Dental Clinics.pdf'
    asyncio.run(render([(h,out)])); print(out)

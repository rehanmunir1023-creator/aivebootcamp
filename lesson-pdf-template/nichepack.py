# AIVEB template #3 — Niche Pack (sales-led giveaway for US local businesses)
import asyncio, os
from builder import (B, OR, INK, G, CC, qr, ic, E, mkl, MARK, LOGO, CSS, page, H, foot, closing, render, GRADS)
from breakdown import EXTRA as BD_EXTRA, wrap, NOTES
from np_visuals import thumb, dm, GR

SKOOL="https://www.skool.com/ai-video-editing-bootcamp-1248/about"

EXTRA = BD_EXTRA + '''
.npcov{background:linear-gradient(155deg,#FFF1E6 0%,#FBFAF8 42%,#EAF1FF 100%)}
.npkick{display:inline-flex;align-items:center;gap:8px;background:INK;color:#fff;border-radius:30px;padding:7px 14px;font-size:10.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase}
.nph{position:absolute;left:52px;top:128px;right:300px}
.nph h1{font-family:'Inter Display';font-size:62px;font-weight:800;letter-spacing:-.04em;line-height:.98;margin:14px 0 12px}
.nph h1 span{color:OR}
.nph p{font-size:16.5px;line-height:1.5;color:GRY}
.npav{position:absolute;right:10px;top:150px;height:300px;filter:drop-shadow(0 20px 28px rgba(120,50,10,.2));-webkit-mask-image:linear-gradient(180deg,#000 82%,transparent 100%)}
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
/* clip cards */
.clipw{display:grid;grid-template-columns:1fr 1fr;gap:12px;flex:1;grid-auto-rows:1fr}
.clip{background:#fff;border:1px solid #ececef;border-radius:18px;padding:14px;box-shadow:0 8px 20px rgba(0,0,0,.04);display:flex;gap:12px}
.clipn{width:34px;height:34px;border-radius:11px;flex:none;display:flex;align-items:center;justify-content:center;font-family:'Inter Display';font-weight:800;font-size:15px;color:#fff}
.clip b{display:block;font-size:14.5px;letter-spacing:-.01em}
.clip p{font-size:12px;line-height:1.5;color:#3a3a3c;margin-top:3px}
.clip .meta{display:flex;gap:6px;margin-top:8px;flex-wrap:wrap}
.clip .meta i{font-style:normal;font-size:9.5px;font-weight:700;background:#F4F4F7;border-radius:20px;padding:3px 8px;color:#4b5548}
/* hooks */
.hookw{display:grid;grid-template-columns:1fr 1fr;gap:10px;flex:1;grid-auto-rows:1fr}
.hook{background:#fff;border:1px solid #ececef;border-radius:16px;padding:13px 15px;display:flex;flex-direction:column;justify-content:center}
.hook q{font-size:14px;font-weight:650;letter-spacing:-.01em;quotes:'"' '"'}
.hook span{display:block;font-size:11px;color:GRY;margin-top:5px}
.hookn{font-size:10px;font-weight:800;color:OR;letter-spacing:.1em}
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
/* week plan */
.weekw{display:grid;gap:9px;flex:1;grid-auto-rows:1fr}
.wk{display:flex;align-items:center;gap:14px;background:#fff;border:1px solid #ececef;border-radius:16px;padding:12px 16px}
.wkd{width:74px;flex:none;font-size:10px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:OR}
.wk b{flex:1;font-size:14px}
.wk .box{margin-left:auto}
'''.replace('OR',OR).replace('INK',INK).replace('GRY',G).replace('CC',CC)

def ctab(k,b,s,btn="Join the Bootcamp"):
    return f'<a class="ctab" href="{SKOOL}">{qr(SKOOL)}<div class="cb"><div class="ck">{E(k)}</div><b>{E(b)}</b><span>{E(s)}</span></div><span class="go">{btn} {ic("arrow-right",14,"#fff")}</span></a>'
def cbar(b,s,btn="See the Bootcamp"):
    return f'<a class="cbar" href="{SKOOL}"><div><b>{E(b)}</b><br><span>{E(s)}</span></div><span class="mini">{btn} →</span></a>'

def build_pack(d):
    total=9+3; nm=d['niche']
    stats=''.join(f'<div class="npg"><div class="ici">{ic(i,16,OR)}</div><b>{b}</b><span>{E(s)}</span></div>' for i,b,s in d['stats'])
    p1=f'''<div class="pg npcov"><div class="orb o1"></div><div class="grid"></div>
<div class="ph">{LOGO}<span class="crumb">Niche Pack · {E(nm)}</span></div>
<div class="nph"><span class="npkick">{ic("crown",13,"#fff")} Free niche pack</span>
<h1>{E(d["h1a"])}<br><span class="ser">{E(d["h1b"])}</span></h1><p>{E(d["sub"])}</p></div>
<img class="npav" src="{B}av/point.png">
<div class="npstrip">{''.join(thumb(k,i,du,c,person=(k==0),w=104) for k,(i,du,c) in enumerate(d['cover_thumbs']))}
<div class="npsnote"><b>{E(d['strip_h'])}</b><span>{E(d['strip_s'])}</span></div></div>
<div class="npgrid">{stats}</div>
<div style="position:absolute;left:52px;right:52px;bottom:118px">{ctab(d["cta1"][0],d["cta1"][1],d["cta1"][2],"Get the full system")}</div>
{foot(1,total)}</div>'''
    why=''.join(f'<div class="why2"><div class="wi" style="background:{GR[k%len(GR)]}">{ic(i,22,"#fff")}</div><b>{E(t)}</b><p>{mkl(p)}</p><div class="sl">{ic("banknote",15,"#12A150")}{E(sl)}</div></div>' for k,(i,t,p,sl) in enumerate(d['why'][:4]))
    p2=page(2,total,H('Why clinics','buy video','what they really want')
      +wrap(f'<div class="whyw">{why}</div>'+ctab(d["cta2"][0],d["cta2"][1],d["cta2"][2]),False),'Niche Pack · '+nm)
    def clipcards(items,off):
        return ''.join(f'<div class="clip2">'+thumb(off+k,ic_,mt[0],cap,person=(off+k==0))+f'<div class="cb2"><span class="no">VIDEO {off+k+1:02d}</span><b>{E(t2)}</b><p>{mkl(p)}</p><div class="meta">'+''.join(f'<i>{E(m)}</i>' for m in mt)+'</div></div></div>' for k,(t2,p,mt,ic_,cap) in enumerate(items))
    p3=page(3,total,H('The 8 videos','to make','start with number 1')
      +wrap(f'<p class="sub" style="margin-bottom:12px">{E(d["clips_sub"])}</p><div class="clipw2">{clipcards(d["clips"][:4],0)}</div>',False),'Niche Pack · '+nm)
    p3b=page(4,total,H('The 8 videos','to make','four more')
      +wrap(f'<div class="clipw2">{clipcards(d["clips"][4:],4)}</div>'+cbar(d["cta3b"][0],d["cta3b"][1]),False),'Niche Pack · '+nm)
    def hookcards(items,off):
        return ''.join(f'<div class="hook2"><div class="hkn" style="background:{GR[(off+k)%len(GR)]}">{off+k+1:02d}</div><div><q>{E(h)}</q><span>{E(w)}</span></div></div>' for k,(h,w) in enumerate(items))
    p4=page(5,total,H('Hooks that','stop the scroll','your first 3 seconds')
      +wrap(f'<p class="sub" style="margin-bottom:10px">Read it out loud. Longer than 3 seconds, cut it.</p><div class="hookw2">{hookcards(d["hooks"][:5],0)}</div>',False),'Niche Pack · '+nm)
    p4b=page(6,total,H('Five more','hooks','mix and match')
      +wrap(f'<div class="hookw2">{hookcards(d["hooks"][5:],5)}</div>'+cbar(d["cta3"][0],d["cta3"][1]),False),'Niche Pack · '+nm)
    pr=''.join(f'<div class="price{" best" if bst else ""}">{"<span class=tagbest>MOST TAKEN</span>" if bst else ""}<div class="pk">{E(k)}</div><h4>{E(t)}</h4><div class="amt">{E(a)} <small>{E(per)}</small></div><ul>'+''.join(f'<li>{E(x)}</li>' for x in items)+'</ul></div>' for k,t,a,per,items,bst in d['packages'])
    addon=''.join(f'<div class="addrow"><span>{E(a)}</span><b>{E(b)}</b></div>' for a,b in d['addons'])
    p5=page(7,total,H('What to sell','and for how much','suggested prices')
      +'<div class="pagefill">'+f'<p class="sub" style="margin-bottom:12px">Suggested starting points for a US city. Check what your area supports before you quote.</p><div class="pricew">{pr}</div><div class="addrow h" style="margin:16px 52px 0;position:relative;z-index:2;border-radius:14px 14px 0 0"><span>Add-ons</span><b>Typical price</b></div><div class="addon" style="margin-top:0;border-radius:0 0 18px 18px">{addon}</div>'
      +'<div style="flex:1;min-height:10px"></div>'+ctab(d["cta4"][0],d["cta4"][1],d["cta4"][2])+'</div>','Niche Pack · '+nm)
    msgs=''.join(dm('r',t,k,mkl(b),i) for i,k,t,b in d['messages'])
    p6=page(8,total,H('The messages','that get replies','swap the orange bits')
      +wrap(f'<p class="sub" style="margin-bottom:12px">{E(d["msg_sub"])}</p>'+msgs
      +'<div class="ncw" style="margin:8px 0 0">'+''.join(f'<div class="nc">{ic("x",14,"#C2410C")}{E(x)}</div>' for x in d['msg_dont'])+'</div>',True),'Niche Pack · '+nm)
    wk=''.join(f'<div class="wk"><span class="wkd">{E(a)}</span><b>{E(b)}</b><div class="box"></div></div>' for a,b in d['week'])
    p7=page(9,total,H('Your first','week','tick them off')
      +wrap(f'<div class="weekw">{wk}</div>'+ctab(d["cta5"][0],d["cta5"][1],d["cta5"][2],"Start today"),False),'Niche Pack · '+nm)
    return '<!DOCTYPE html><html><head><meta charset="utf-8"><style>'+CSS+EXTRA+'</style></head><body class="pack">'+p1+p2+p3+p3b+p4+p4b+p5+p6+p7+''.join(closing(10,total))+'</body></html>'

DENTIST=dict(
 niche="Dental clinics", who="dental clinics", h1a="The dental clinic", h1b="video pack.",
 sub="8 videos a dental clinic will pay for, the hooks that make people watch, what to charge, and the messages that get a reply. Everything made by chatting with AI — no camera crew, no editing software.",
 stats=[("film","8","videos mapped out"),("zap","10","hooks ready to use"),("banknote","3","packages to sell"),("mail","3","messages to send")],
 cta1=("Made by the AI Video Editing Bootcamp","Every video in this pack takes about 15 minutes to make.","We teach the exact method, with templates and feedback on your work."),
 why=[("smile","They sell trust, not teeth","People choose a clinic they already feel safe with. Video is the fastest way for a nervous patient to meet the dentist before booking.","Sell: the sample clip first, free"),
   ("phone-call","One new patient pays for months","A single implant or aligner case is worth more than a year of your fee. That maths makes video an easy yes.","Sell: a monthly package, not one video"),
   ("calendar-check","They have gaps to fill","Quiet mornings and cancellations are lost money. Short video about a specific treatment fills specific chairs.","Sell: one clip per treatment they want to fill"),
   ("star","Reviews are already there","Good clinics sit on hundreds of written reviews nobody reads. Turning them into video is new content with zero filming.","Sell: a review series, no filming needed"),
   ("building-2","Competitors look identical","Same stock photos, same waiting-room shots. The first clinic with real short video in the area stands out immediately.","Sell: being first in their city"),
   ("clock","They have no time to edit","The dentist is in surgery all day. They don't want software, they want finished clips in their inbox.","Sell: done-for-you, delivered ready to post")
 ],
 clips_sub="Make number 1 first and send it free. It is the sample that starts the conversation.",
 clips=[("Meet the dentist","A 30-second introduction: name, why they do this work, what a nervous patient can expect. Warm, no jargon.",["30s","9:16","Reels + website"],"user-round","MEET DR. [NAME]"),
   ("One treatment explained","Pick the treatment they most want to sell. Explain it in plain words with simple on-screen steps.",["45s","Captions","Reels"],"smile","HOW IT WORKS"),
   ("A review brought to life","Take one written review and build it as a quote card sequence with calm motion. Nothing to film.",["20s","No filming","Reels + Stories"],"quote","REAL PATIENT"),
   ("Before and after","Their own case photos, revealed with a clean wipe. Only with the patient's written permission.",["15s","Photos only","Reels"],"star","BEFORE / AFTER"),
   ("Price and payment plans","The question everyone asks and nobody answers publicly. Clear figures, no surprises.",["30s","Text-led","Reels + site"],"banknote","WHAT IT COSTS"),
   ("What to expect on day one","Walk through the first visit, step by step, so the fear drops before they call.",["45s","Captions","Site + ads"],"calendar-check","YOUR FIRST VISIT"),
   ("The myth buster","One common belief about dental work, answered in 20 seconds by the dentist.",["20s","Series","Reels"],"flame","IS THIS TRUE?"),
   ("The offer clip","Whatever they are pushing this month: a check-up offer, whitening, free consultation. One clear action.",["20s","Ad-ready","Meta ads"],"megaphone","THIS MONTH ONLY")],
 cover_thumbs=[("user-round","0:30","MEET DR. [NAME]"),("smile","0:45","HOW IT WORKS"),("star","0:15","BEFORE / AFTER")],
 strip_h="This is what you hand them.",
 strip_s="Three finished clips, made by chatting with AI. No camera, no editing software, about 15 minutes each.",
 cta3b=("All 8 of these are one template each","Members get the template, the prompt and the feedback."),
 hooks=[("Nervous about the dentist? Watch this first.","Names the feeling that stops people booking."),
   ("This is what [treatment] actually costs in [city].","Price plus place beats every clever line."),
   ("Your first visit, start to finish — in 40 seconds.","Removes the fear of the unknown."),
   ("3 things we wish every patient knew.","Numbered lists hold attention to the end."),
   ("We fixed this in one appointment.","A result in the first second."),
   ("You don't need [the scary option]. Here's why.","Relief, immediately."),
   ("POV: you finally stopped putting it off.","Fits how people already scroll."),
   ("A patient asked us this yesterday.","Real, current, human."),
   ("Why your teeth hurt when you drink something cold.","A symptom they have right now."),
   ("Booked out until [month]. Here's how to get in sooner.","Scarcity, said plainly.")],
 packages=[("Starter","The sample set","$450","one-off",["3 finished videos","Captions and brand colours","Delivered in 5 days","You keep the files"],False),
   ("Monthly","The one most clinics take","$800","per month",["8 videos a month","Hooks written for each","Two revision rounds","Posted to their schedule"],True),
   ("Growth","Video plus ads","$1,500","per month",["12 videos a month","Two openings tested per ad","Meta ads set up and managed","Monthly results report"],False)],
 addons=[("Extra video, same month","$90 each"),("Meta ads management","$400 / month"),("Website hero video","$350 one-off"),("Rush delivery, 48 hours","+30%"),("Monthly report and call","$120 / month")],
 msg_dont=["Don't open with your price","Don't attach a PDF they must open","Don't send Monday morning","Don't follow up more than twice"],
 msg_sub="Send the sample first. These three messages assume the video is already made and attached.",
 messages=[("send","Message 1 · Instagram DM","The sample-first DM","Hi [name], I made a short video for [clinic] using one of your recent posts — cut it clean and added captions so it holds attention. It's attached, free to use, no strings. Want me to do your next three?"),
   ("mail","Message 2 · Cold email","Subject: a video for [clinic], already made","Hi [name], I work with dental clinics on short video. Rather than pitch you, I made one: [link]. It's yours to post whether or not we ever speak. If you'd like eight a month like it, I'll send the options. — [your name]"),
   ("clock","Message 3 · The follow-up (day 4)","One line, no pressure","Hi [name], just checking the video reached you. Happy to make two more for the [treatment] you're promoting — no charge until you're happy with them.")],
 week=[("Day 1","Pick one city and list 20 clinics with weak video"),("Day 2","Make the 'Meet the dentist' clip for your top pick"),
   ("Day 3","Send message 1 to 5 clinics with the video attached"),("Day 4","Make 2 more clips while you wait for replies"),
   ("Day 5","Send message 2 (cold email) to 10 more clinics"),("Day 6","Follow up with everyone from day 3"),
   ("Day 7","Book one call. Use the package prices on page 5")],
 cta2=("Where this pack comes from","We teach people to make all 8 of these by chatting with AI.","No editing software, no camera. Templates, prompts and feedback inside the Bootcamp."),
 cta3=("Want the hooks that are working this week?","Members get a tested hook set every week, plus the template to build them."),
 cta4=("Not sure what to charge in your city?","Members price their first client with us, on a call.","Plus the proposal, the contract and the delivery checklist, all done for you."),
 cta5=("You don't have to do week one alone","Post your first clip and get it fixed the same day","Members send their work in and get it pulled apart, kindly, by people doing the same thing."),
)

if __name__=='__main__':
    os.makedirs(B+'out',exist_ok=True)
    h=B+'html/nichepack-dentists.html'; open(h,'w').write(build_pack(DENTIST))
    out=B+'out/AIVEB Niche Pack - Dental Clinics.pdf'
    asyncio.run(render([(h,out)])); print(out)

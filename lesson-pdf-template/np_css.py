# Niche Pack v3 stylesheet additions
from builder import OR, INK, G, CC
NP = '''
/* ---------- 3D components ---------- */
.p3d{position:relative;overflow:hidden;border-radius:16px;height:98px;display:flex;align-items:center;justify-content:center;
     box-shadow:inset 0 1px 0 rgba(255,255,255,.4),0 14px 28px rgba(0,0,0,.16)}
.p3d.tall{height:122px}.p3d.sq{height:100%;min-height:86px}
.p3d .btgl{width:54px;height:54px;border-radius:17px}
.n3d{position:relative;border-radius:16px;display:flex;align-items:center;justify-content:center;flex:none;overflow:hidden;
     box-shadow:inset 0 1px 0 rgba(255,255,255,.45),0 10px 20px rgba(0,0,0,.2)}
.n3d:after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,255,255,.16),rgba(0,0,0,.2))}
.n3d span{position:relative;z-index:2;font-family:'Inter Display';font-weight:800;font-size:21px;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.35);letter-spacing:-.03em}
.n3d.sm{border-radius:13px}.n3d.sm span{font-size:16px}
/* ---------- handwriting ---------- */
.hinl{font-size:21px;transform:rotate(-2deg);line-height:1.05}
.hinl.r{transform:rotate(2deg)}
.hcirc{position:relative;display:inline-block;padding:1px 11px;white-space:nowrap;font-family:Caveat;font-weight:700;color:OR;font-size:1.06em}
.hcirc svg{position:absolute;left:-7px;top:-6px;width:calc(100% + 14px);height:calc(100% + 12px);overflow:visible}
.hul{display:block;margin-top:-3px}
.harr{display:block}.harr.fl{transform:scaleX(-1)}
/* ---------- start-here page ---------- */
.usew{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:0 52px;position:relative;z-index:2}
.use b{display:block;font-size:14.5px;letter-spacing:-.015em;margin:10px 0 4px}
.use span{display:block;font-size:12px;line-height:1.45;color:GRY}
.idxw{display:grid;grid-template-columns:repeat(3,1fr);gap:9px;margin:0 52px;position:relative;z-index:2;flex:1;grid-auto-rows:1fr}
.idx{background:#fff;border:1px solid #ececef;border-radius:15px;padding:11px 13px;display:flex;align-items:center;gap:10px;box-shadow:0 6px 16px rgba(0,0,0,.04)}
.idx .ii{width:30px;height:30px;border-radius:10px;flex:none;display:flex;align-items:center;justify-content:center}
.idx b{display:block;font-size:12.8px;letter-spacing:-.01em;line-height:1.2}
.idx span{display:block;font-size:10.5px;color:GRY;margin-top:2px}
.idx .pgn{margin-left:auto;font-family:'Inter Display';font-weight:800;font-size:15px;color:#d8d8dd;letter-spacing:-.03em}
/* ---------- make-it steps ---------- */
.mkw{display:flex;flex-direction:column;gap:11px;flex:1;margin:0 52px;position:relative;z-index:2}
.mk{background:#fff;border:1px solid #ececef;border-radius:18px;padding:13px 16px;display:flex;gap:14px;align-items:flex-start;
    box-shadow:0 10px 24px rgba(0,0,0,.05);flex:1;min-height:0}
.mk .mkb{flex:1}
.mk .mkt{display:flex;align-items:center;gap:9px}
.mk b{font-size:16.5px;letter-spacing:-.02em}
.mk .min{font-size:10px;font-weight:800;letter-spacing:.08em;background:#FFF1E6;color:#C2410C;border-radius:20px;padding:3px 9px}
.mk p{font-size:13px;line-height:1.5;color:#3a3a3c;margin-top:5px}
.mk .warn{display:flex;align-items:center;gap:6px;margin-top:7px;font-size:11.5px;font-weight:650;color:#B42318}
/* ---------- rules ---------- */
.rulw{display:grid;grid-template-columns:repeat(3,1fr);gap:11px;margin:0 52px;position:relative;z-index:2}
.rul{background:#fff;border:1px solid #ececef;border-radius:18px;padding:12px;box-shadow:0 10px 24px rgba(0,0,0,.05)}
.rul .p3d{height:74px;margin-bottom:10px}
.rul b{display:block;font-size:14.5px;letter-spacing:-.015em;padding:0 3px}
.rul span{display:block;font-size:12px;line-height:1.45;color:GRY;margin-top:4px;padding:0 3px}
.bigrule{display:flex;align-items:center;gap:18px;margin:12px 52px 0;background:INK;color:#fff;border-radius:20px;padding:16px 20px;position:relative;z-index:2;overflow:hidden}
.bigrule:after{content:"";position:absolute;right:-60px;top:-80px;width:230px;height:230px;border-radius:50%;background:radial-gradient(circle,rgba(255,106,19,.4),transparent 65%)}
.bigrule .n3d{z-index:1}
.bigrule .brb{position:relative;flex:1}
.bigrule b{display:block;font-family:'Inter Display';font-size:19px;font-weight:800;letter-spacing:-.02em}
.bigrule span{display:block;font-size:12.5px;color:#c7c7cc;margin-top:3px}
/* ---------- prospecting ---------- */
.prow{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:0 52px;position:relative;z-index:2}
.pcard{background:#fff;border:1px solid #ececef;border-radius:20px;padding:16px 18px;box-shadow:0 10px 24px rgba(0,0,0,.05)}
.pcard .ph3{display:flex;align-items:center;gap:9px;margin-bottom:11px}
.pcard .ph3 b{font-size:16px;letter-spacing:-.02em}
.srch{background:linear-gradient(180deg,#FFF9F4,#FFF4EC);border:1px solid #FFE3CF;border-radius:12px;padding:9px 12px;font-size:12.5px;font-weight:600;margin-bottom:7px;display:flex;align-items:center;gap:8px}
.srch:last-child{margin-bottom:0}
.scr{display:flex;align-items:center;gap:10px;padding:6px 0;border-bottom:1px dashed #ededf1;font-size:12.5px}
.scr:last-child{border:0}
.scr i{font-style:normal;margin-left:auto;font-size:10px;font-weight:800;color:OR;background:rgba(255,106,19,.1);border-radius:20px;padding:3px 8px;white-space:nowrap}
.flagw{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:12px 52px 0;position:relative;z-index:2}
.flg{border-radius:18px;padding:14px 16px}
.flg.go{background:#ECFDF3;border:1px solid #BBF7D0}
.flg.no{background:#FEF3F2;border:1px solid #FECDCA}
.flg .fh{display:flex;align-items:center;gap:7px;font-size:12.5px;font-weight:800;margin-bottom:9px}
.flg.go .fh{color:#15803D}.flg.no .fh{color:#B42318}
.flg div.r{display:flex;align-items:flex-start;gap:7px;font-size:12px;line-height:1.4;margin-bottom:6px;color:#3a3a3c}
.flg div.r:last-child{margin-bottom:0}
/* ---------- objections ---------- */
.objw{display:flex;flex-direction:column;gap:10px;margin:0 52px;flex:1;position:relative;z-index:2}
.obj{background:#fff;border:1px solid #ececef;border-radius:18px;padding:12px 15px;display:flex;gap:13px;align-items:center;box-shadow:0 8px 20px rgba(0,0,0,.04);flex:1;min-height:0}
.obj .oq{flex:0 0 235px}
.obj .oq q{display:block;font-size:13.5px;font-weight:650;line-height:1.35;color:INK;quotes:'"' '"'}
.obj .oq span{display:block;font-size:10.5px;color:GRY;margin-top:4px}
.obj .oarr{flex:none;opacity:.5}
.obj .oa{flex:1;background:linear-gradient(145deg,#FF8A3D,#FF5A00);color:#fff;border-radius:14px 14px 14px 4px;padding:10px 13px;font-size:12.8px;line-height:1.45;font-weight:500;box-shadow:0 8px 18px rgba(255,106,19,.26)}
/* ---------- 30 days ---------- */
.tlw{position:relative;margin:0 52px;flex:1;display:flex;flex-direction:column;gap:9px;z-index:2}
.tlw:before{content:"";position:absolute;left:26px;top:20px;bottom:20px;width:2px;background:linear-gradient(180deg,#FFD0AE,#FF6A13,#FFD0AE)}
.tl{display:flex;align-items:center;gap:14px;flex:1;min-height:0;position:relative}
.tl .tlb{flex:1;background:#fff;border:1px solid #ececef;border-radius:16px;padding:11px 15px;box-shadow:0 8px 20px rgba(0,0,0,.04);display:flex;align-items:center;gap:12px}
.tl b{font-size:14px;letter-spacing:-.015em;display:block}
.tl p{font-size:12px;color:GRY;line-height:1.4;margin-top:2px}
.tl .wn{margin-left:auto;flex:none;font-size:10px;font-weight:800;letter-spacing:.06em;border-radius:20px;padding:4px 10px;background:#F4F4F7;color:#4b5548;white-space:nowrap}
/* ---------- week ---------- */
.wkw{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:0 52px;flex:1;grid-auto-rows:1fr;position:relative;z-index:2}
.wk2{background:#fff;border:1px solid #ececef;border-radius:18px;padding:12px 14px;display:flex;gap:12px;align-items:center;box-shadow:0 8px 20px rgba(0,0,0,.05)}
.wk2 .wb{flex:1}
.wk2 b{display:block;font-size:13.8px;letter-spacing:-.015em;line-height:1.25}
.wk2 span{display:block;font-size:11.5px;color:GRY;margin-top:4px;line-height:1.35}
.wk2 .box{width:22px;height:22px;border:2px solid #dcdce1;border-radius:7px;flex:none}
.wk2.span2{grid-column:span 2}

/* why card quote */
.why2 .wq{margin-top:10px;background:#FAFAFB;border-left:3px solid OR;border-radius:0 12px 12px 0;padding:9px 12px;font-size:12.3px;line-height:1.45;color:#3a3a3c;font-style:italic}
.why2 .wq b{font-style:normal;font-size:9.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:OR;display:block;margin-bottom:3px}
/* clip extras */
.clip2 .need{display:flex;align-items:center;gap:6px;margin-top:9px;font-size:11.5px;color:#4b5548;background:#FAFAFB;border:1px solid #f0f0f3;border-radius:10px;padding:6px 9px;line-height:1.3}
.clip2 .sells{display:flex;align-items:center;gap:6px;margin-top:7px;font-size:12px;font-weight:700;color:#12A150;line-height:1.3}
/* hook extras */
.hook2 .hkx{margin-left:auto;flex:none;width:124px;text-align:right}
.hook2 .hkt{display:inline-block;font-size:9.5px;font-weight:800;letter-spacing:.06em;background:#F4F4F7;color:#4b5548;border-radius:20px;padding:4px 9px;white-space:nowrap}
.hook2 .hkm{display:flex;gap:3px;justify-content:flex-end;margin-top:9px}
.hook2 .hkm i{display:block;width:13px;height:6px;border-radius:3px;background:#e8e8ed}
.hook2 .hkm i.on{background:OR}
.hook2 .hks{display:block;font-size:9.5px;color:#a1a1a6;margin-top:6px;font-weight:700;letter-spacing:.04em}
/* small strip */
.strip5{display:grid;grid-template-columns:repeat(5,1fr);gap:9px;margin:12px 52px 0;position:relative;z-index:2}
.st5{background:#fff;border:1px solid #ececef;border-radius:14px;padding:10px 11px;box-shadow:0 6px 16px rgba(0,0,0,.04)}
.st5 b{display:block;font-size:9.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:OR;margin-bottom:4px}
.st5 span{display:block;font-size:11.5px;line-height:1.35;color:#3a3a3c}
.ruleline{display:flex;align-items:center;gap:10px;margin:12px 52px 0;background:#FFF6EF;border:1px solid #FFE3CF;border-radius:14px;padding:11px 16px;font-size:12.8px;color:#7c3a0c;position:relative;z-index:2;line-height:1.4}
.ruleline b{color:#C2410C}
.findnote{position:absolute;left:52px;right:52px;top:790px;display:flex;align-items:flex-end;justify-content:center;gap:10px;z-index:3}
.findnote .hand{font-size:21px;transform:rotate(-2deg);text-align:center;line-height:1.15}
.findnote .harr{transform:rotate(14deg)}
/* tighter prompt cards inside the pack */
.pack .pc{margin-bottom:12px;padding:15px}
.pack .ptxt{padding:14px 16px;font-size:14.5px;line-height:1.62}
.pack .pch{margin-bottom:11px}
/* body emphasis: orange word, not a yellow block */
mark{background:transparent;color:OR;font-weight:700;padding:0}
.srch mark{background:OR;color:#fff;border-radius:6px;padding:1px 7px;font-weight:700}
.oa mark{background:#fff;color:OR;border-radius:6px;padding:1px 7px;font-weight:700}
.ruleline mark{color:#C2410C}
.wkc mark,.rul mark,.flg mark,.scr mark{color:#C2410C}
/* highlighter handwritten tag (first-guide signature) */
.hitag{display:inline-block;font-family:Caveat;font-weight:700;font-size:19px;line-height:1;color:#2a2318;
  background:linear-gradient(180deg,#FFF3C4,#FFE9A3);border-radius:5px;padding:5px 12px 6px;margin-bottom:8px;
  box-shadow:0 2px 6px rgba(180,140,20,.18);position:relative;z-index:3;white-space:nowrap;margin-left:52px}
.hitag.b{background:linear-gradient(180deg,#FFE3CF,#FFD2B2)}
/* week plate cards */
.wk3{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:0 52px;position:relative;z-index:2;flex:1;grid-auto-rows:1fr}
.wkc{background:#fff;border:1px solid #ececef;border-radius:18px;padding:11px 11px 13px;box-shadow:0 10px 26px rgba(0,0,0,.06);display:flex;flex-direction:column}
.wkc .p3d{height:72px;margin-bottom:9px}
.wkc b{display:block;font-size:14.5px;letter-spacing:-.015em;padding:0 3px;line-height:1.2}
.wkc span.d{display:block;font-size:11.5px;line-height:1.4;color:GRY;margin-top:5px;padding:0 3px}
.wkc .tgt{display:inline-block;margin-top:auto;padding-top:9px;font-size:9.5px;font-weight:800;letter-spacing:.06em;color:#C2410C}
.wkend{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:6px;padding:10px}
.wkend .hand{font-size:22px;line-height:1.15;transform:rotate(-2deg)}
/* week target chip */
.wk2 .tgt{display:inline-block;margin-top:7px;font-size:9.5px;font-weight:800;letter-spacing:.06em;background:#FFF1E6;color:#C2410C;border-radius:20px;padding:3px 9px}
'''.replace('OR',OR).replace('INK',INK).replace('GRY',G).replace('CC',CC)

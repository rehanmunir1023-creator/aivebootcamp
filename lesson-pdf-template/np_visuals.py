# visual components for the Niche Pack
from builder import ic, E, OR, INK, G, CC
GR=['linear-gradient(160deg,#FFB27F,#FF6A13 55%,#7a2f08)','linear-gradient(160deg,#8FC2FF,#0A84FF 55%,#0b2a5a)',
    'linear-gradient(160deg,#C4B5FF,#7B5CFF 55%,#1e1440)','linear-gradient(160deg,#8EF0C6,#1FBF7A 55%,#0d3a2a)',
    'linear-gradient(160deg,#FF9AA8,#FF3B5C 55%,#3a0f18)','linear-gradient(160deg,#FFE08A,#F5A400 55%,#3a2a05)',
    'linear-gradient(160deg,#9BE7FF,#00A6C8 55%,#06303a)','linear-gradient(160deg,#FFC2A0,#FF7A3D 55%,#5a2408)']
def thumb(k, icon, dur, cap, person=False, w=118):
    h=int(w*16/9)
    fig=('<img class="tav" src="av/point.png">' if person else f'<div class="tic">{ic(icon,30,"#fff")}</div>')
    bars=''.join(f'<i style="width:{x}%"></i>' for x in ([92,64] if len(cap)>14 else [78]))
    return f'''<div class="thumb" style="width:{w}px;height:{h}px;background:{GR[k%len(GR)]}">
<div class="tdots"></div>{fig}<span class="tdur">{dur}</span>
<div class="tplay">{ic('play',13,'#fff')}</div>
<div class="tcap"><b>{E(cap)}</b><div class="tbars">{bars}</div></div></div>'''
def dm(side, who, sub, body, icon='send'):
    return f'''<div class="dmsg"><div class="dmhd"><div class="dmav">{ic(icon,16,'#fff')}</div><div><b>{E(who)}</b><span>{E(sub)}</span></div><span class="cp">Copy</span></div>
<div class="dmbub">{body}</div><div class="dmfoot">delivered</div></div>'''

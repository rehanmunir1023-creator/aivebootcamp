# visual components for the Niche Pack
from builder import ic, E, OR, INK, G, CC, B
GR=['linear-gradient(160deg,#FFB27F,#FF6A13 55%,#7a2f08)','linear-gradient(160deg,#8FC2FF,#0A84FF 55%,#0b2a5a)',
    'linear-gradient(160deg,#C4B5FF,#7B5CFF 55%,#1e1440)','linear-gradient(160deg,#8EF0C6,#1FBF7A 55%,#0d3a2a)',
    'linear-gradient(160deg,#FF9AA8,#FF3B5C 55%,#3a0f18)','linear-gradient(160deg,#FFE08A,#F5A400 55%,#3a2a05)',
    'linear-gradient(160deg,#9BE7FF,#00A6C8 55%,#06303a)','linear-gradient(160deg,#FFC2A0,#FF7A3D 55%,#5a2408)']
# deeper "3D plate" gradients — light source top-left, dark floor bottom-right
P3=['radial-gradient(120% 95% at 28% 0%,#FFC79E,#FF6A13 44%,#4a1c05 100%)',
    'radial-gradient(120% 95% at 28% 0%,#A9D2FF,#0A84FF 44%,#07203f 100%)',
    'radial-gradient(120% 95% at 28% 0%,#D3C7FF,#7B5CFF 44%,#160f33 100%)',
    'radial-gradient(120% 95% at 28% 0%,#A6F5D4,#1FBF7A 44%,#07291d 100%)',
    'radial-gradient(120% 95% at 28% 0%,#FFB1BC,#FF3B5C 44%,#2d0b12 100%)',
    'radial-gradient(120% 95% at 28% 0%,#FFE9A8,#F5A400 44%,#2d2004 100%)',
    'radial-gradient(120% 95% at 28% 0%,#B6EEFF,#00A6C8 44%,#04242c 100%)',
    'radial-gradient(120% 95% at 28% 0%,#FFD2B8,#FF7A3D 44%,#431a05 100%)']

def thumb(k, icon, dur, cap, person=False, w=118):
    h=int(w*16/9)
    fig=(f'<img class="tav" src="{B}av/point.png">' if person else f'<div class="tic">{ic(icon,30,"#fff")}</div>')
    bars=''.join(f'<i style="width:{x}%"></i>' for x in ([92,64] if len(cap)>14 else [78]))
    return f'''<div class="thumb" style="width:{w}px;height:{h}px;background:{GR[k%len(GR)]}">
<div class="tdots"></div>{fig}<span class="tdur">{dur}</span>
<div class="tplay">{ic('play',13,'#fff')}</div>
<div class="tcap"><b>{E(cap)}</b><div class="tbars">{bars}</div></div></div>'''

def dm(side, who, sub, body, icon='send'):
    return f'''<div class="dmsg"><div class="dmhd"><div class="dmav">{ic(icon,16,'#fff')}</div><div><b>{E(who)}</b><span>{E(sub)}</span></div><span class="cp">Copy</span></div>
<div class="dmbub">{body}</div><div class="dmfoot">delivered</div></div>'''

# ---------- 3D components ----------
def plate(icon,k=0,num=None,chip=None,cls=''):
    """A 3D gradient plate with a tilted glass icon tile, dotted depth and a corner glow."""
    n=f'<div class="btnum">{num}</div>' if num else ''
    c=f'<div class="btchip">{E(chip)}</div>' if chip else ''
    return (f'<div class="p3d {cls}" style="background:{P3[k%len(P3)]}"><div class="btg"></div>'
            f'<div class="btglow"></div>{n}{c}<div class="btgl">{ic(icon,26,"#fff")}</div></div>')

def numtile(n,k=0,size=52):
    """A small 3D numbered tile."""
    r=max(10,int(size*0.3)); fs=max(14,int(size*0.42))
    return (f'<div class="n3d" style="background:{P3[k%len(P3)]};width:{size}px;height:{size}px;border-radius:{r}px">'
            f'<div class="btg"></div><span style="font-size:{fs}px">{n}</span></div>')

# ---------- handwritten marks ----------
def harrow(w=96,h=58,flip=False,color=OR):
    """Hand-drawn curved arrow."""
    return (f'<svg class="harr{" fl" if flip else ""}" width="{w}" height="{h}" viewBox="0 0 96 58" fill="none">'
            f'<path d="M5 9c23-7 49 1 62 16 6 7 7 15 3 21-4 6-14 7-18 1-3-5 0-11 7-12 13-2 25 6 30 17" '
            f'stroke="{color}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M89 52l-3-13M89 52l-12 3" stroke="{color}" stroke-width="2.6" stroke-linecap="round"/></svg>')

def hul(w=150,color=OR):
    """Hand-drawn underline scribble."""
    a,b,c=int(w*.3),int(w*.62),w-4
    return (f'<svg class="hul" width="{w}" height="11" viewBox="0 0 {w} 11" fill="none" preserveAspectRatio="none">'
            f'<path d="M3 7C{a} 1 {b} 10 {c} 3" stroke="{color}" stroke-width="3" stroke-linecap="round" opacity=".6"/></svg>')

def hcirc(text):
    """A word circled by hand."""
    return (f'<span class="hcirc">{E(text)}<svg viewBox="0 0 120 44" preserveAspectRatio="none">'
            f'<path d="M60 4C92 4 116 11 116 22s-26 18-56 18S4 33 4 22 28 4 60 4" stroke="{OR}" '
            f'stroke-width="2.2" fill="none" stroke-linecap="round"/></svg></span>')

def hnote(text,cls=''):
    """Inline handwritten margin note."""
    return f'<div class="hand hinl {cls}">{E(text)}</div>'

def hitag(text,rot=-1.6):
    """Pale-yellow highlighter tag in handwriting, the first guide's signature mark."""
    return f'<div class="hitag" style="transform:rotate({rot}deg)">{E(text)}</div>'

def h3(a,b):
    """Sub-heading with the key word in orange Instrument Serif italic."""
    return f'<div class="h3">{E(a)} <span class="ser" style="color:{OR}">{E(b)}</span></div>'

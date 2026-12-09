import sys; sys.path.insert(0,'/tmp/claude-0/s/748581466097/scratchpad/bi')
from brand import *
from board6 import logo_vert, bottle_paths
PD=open(D+'patrizia.path').read().split('\n',1)[1]
PW,PH=1328,1528
def patrizia(h,fg,cls=''):
    return f'<svg class="{cls}" viewBox="0 0 {PW} {PH}" height="{h}" width="{h*PW/PH:.0f}" aria-hidden="true"><path d="{PD}" fill="{fg}" fill-rule="evenodd"/></svg>'
def vlogo(L,fg):
    g,th=logo_vert(0,0,L,fg)
    return f'<svg viewBox="-2 -2 {th+4:.0f} {L+4:.0f}" width="{th:.0f}" height="{L}" role="img" aria-label="Olio Patrizia evo">{g}</svg>'
def logo(h,fg): return logo_svg(h,fg)
def symbol(h,fg): return bottle_svg(h,fg)
def olive(size,fg,deg=10,ring=True):
    d=egg(0,0,60,80,deg)+(' '+egg(0,0,22,44,deg,k=.05,dy=-4,rev=True) if ring else '')
    return f'<svg viewBox="-75 -100 150 200" height="{size}" width="{size*.75:.0f}" aria-hidden="true"><path d="{d}" fill="{fg}"/></svg>'
def olives_row(n,fg,size=22):
    return ''.join(olive(size,fg,(-1)**i*12,i%3!=1) for i in range(n))
GRAIN="data:image/svg+xml;utf8,"+"<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"
STONE="data:image/svg+xml;utf8,"+"<svg xmlns='http://www.w3.org/2000/svg' width='600' height='600'><filter id='s'><feTurbulence type='fractalNoise' baseFrequency='.012 .02' numOctaves='5' seed='4'/><feDiffuseLighting lighting-color='%23fff' surfaceScale='3'><feDistantLight azimuth='45' elevation='55'/></feDiffuseLighting><feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -1 0 0 0 1'/></filter><rect width='100%' height='100%' filter='url(%23s)' opacity='.5'/></svg>"
HEAD='''<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Olio Patrizia · {title}</title>
<style>
@font-face{{font-family:Unbounded;font-weight:500;src:url(assets/unb500.ttf)}}@font-face{{font-family:Unbounded;font-weight:600;src:url(assets/unb600.ttf)}}
@font-face{{font-family:Jost;font-weight:400;src:url(assets/jost400.ttf)}}@font-face{{font-family:Jost;font-weight:500;src:url(assets/jost500.ttf)}}
:root{{--t:#9C4A2C;--v:#2F3B24;--o:#B08A2E;--c:#F3EEE3;--p:#D9CFBD;--k:#1C1C17}}
*{{box-sizing:border-box}} body{{margin:0;font:400 17px/1.6 Jost,sans-serif;color:var(--k);background:var(--c)}} a{{color:inherit;text-decoration:none}}
h1,h2,h3{{font-family:Unbounded;font-weight:600;margin:0;letter-spacing:-.02em;line-height:1.02}}
.lab{{font:500 12px/1.4 Jost;letter-spacing:.22em;text-transform:uppercase}}
.btn{{display:inline-flex;align-items:center;gap:10px;font:500 15px Jost;padding:15px 26px;border-radius:40px;background:var(--t);color:var(--c)}}
.btn.o{{background:none;border:2px solid currentColor;color:inherit}}
/* photo placeholder: shot list for the shoot */
.ph{{position:relative;overflow:hidden;background:var(--bg,#7d6a52);color:#F3EEE3}}
.ph::before{{content:"";position:absolute;inset:0;background:url("{grain}");mix-blend-mode:overlay;opacity:.9}}
.ph::after{{content:"";position:absolute;inset:0;background:linear-gradient(160deg,rgba(255,255,255,.12),rgba(0,0,0,.35))}}
.ph .cap{{position:absolute;left:16px;bottom:14px;right:16px;z-index:2;font:500 11px/1.45 Jost;letter-spacing:.14em;text-transform:uppercase;opacity:.9}}
.ph .cap b{{display:block;font-weight:500;letter-spacing:.22em;opacity:.7;margin-bottom:3px}}
.ph.vid .play{{position:absolute;z-index:2;left:50%;top:50%;transform:translate(-50%,-50%);width:74px;height:74px;border-radius:50%;border:2px solid #F3EEE3;display:flex;align-items:center;justify-content:center}}
.ph.vid .play::after{{content:"";border-left:18px solid #F3EEE3;border-top:11px solid transparent;border-bottom:11px solid transparent;margin-left:5px}}
img.photo{{display:block;width:100%;height:100%;object-fit:cover}}
{extra}
</style></head><body>'''
def head(title,extra): return HEAD.format(title=title,grain=GRAIN,extra=extra)
def ph(caption,kind='FOTO',bg='#7d6a52',cls='',style=''):
    play='<div class="play"></div>' if kind=='VIDEO' else ''
    return f'<div class="ph {"vid" if kind=="VIDEO" else ""} {cls}" style="--bg:{bg};{style}">{play}<div class="cap"><b>{kind}</b>{caption}</div></div>'

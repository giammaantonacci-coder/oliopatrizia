import sys,math; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from brand import *
from board1 import lab, panel
def oliva(cx,cy,s=1,deg=10,ring=True):
    d=egg(cx,cy,60*s,80*s,deg)
    if ring: d+=' '+egg(cx,cy,22*s,44*s,deg,k=0.05,dy=-4*s,rev=True)
    return d
def osvg(size,fg,ring=True,deg=10):
    return f'<svg viewBox="-75 -100 150 200" height="{size}" width="{size*.75}" style="display:block"><path d="{oliva(0,0,1,deg,ring)}" fill="{fg}"/></svg>'
def bottle_g(x,y,s,fg,bg):
    b,d=bottle_paths(); return f'<g transform="translate({x} {y}) scale({s}) translate(-165 440)"><path d="{b}" fill="{fg}" fill-rule="evenodd"/><path d="{d}" fill="{fg}"/></g>'
def swatch(pid, tile, w, h, bg, inner, H=300):
    return f'<svg width="100%" height="{H}" style="display:block;border-radius:16px"><defs><pattern id="{pid}" width="{w}" height="{h}" patternUnits="userSpaceOnUse">{inner}</pattern></defs><rect width="100%" height="100%" fill="{bg}"/><rect width="100%" height="100%" fill="url(#{pid})"/></svg>'
# 1 Oliveto: ordered grid, alternate tilt
p1=swatch('p1',0,90,110,C,f'<path d="{oliva(22,28,.26,-14)}" fill="{T}"/><path d="{oliva(67,83,.26,14)}" fill="{T}"/>')
# 2 Raccolta: scattered, full and ring, verde on olio
import random; random.seed(7); g=''
cells=[(c,r) for c in range(4) for r in range(4)]
for i,(c,r) in enumerate(cells):
    x=30+c*60+random.uniform(-9,9)+(r%2)*0; y=30+r*60+random.uniform(-9,9); s=random.uniform(.2,.27); dg=random.uniform(-45,45); ring=random.random()<.55
    for ox in (-240,0,240):
        for oy in (-240,0,240): g+=f'<path d="{oliva(x+ox,y+oy,s,dg,ring)}" fill="{V}"/>'
p2=swatch('p2',0,240,240,O,g)
# 3 Bottiglie: offset rows, one upside down
p3=swatch('p3',0,84,130,V,bottle_g(21,33,.07,C,V)+bottle_g(63,98,.07,C,V))
# 4 Righe: awning stripes
p4=swatch('p4',0,72,10,C,f'<rect width="36" height="10" fill="{T}"/>')
# divider: row of olives
div=''.join(f'<path d="{oliva(30+i*46,30,.2,(-1)**i*12, i%3!=1)}" fill="{T}"/>' for i in range(12))
divider=f'<svg viewBox="0 0 560 60" width="100%" style="display:block">{div}</svg>'
# photo masks
def mask(shape,lbl,bg=P):
    return f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px"><svg viewBox="0 0 160 200" width="130"><path d="{shape}" fill="{bg}"/><text x="80" y="108" text-anchor="middle" font-family="Jost" font-size="13" fill="#6B655B">foto</text></svg><div style="font-size:13px;color:{K}">{lbl}</div></div>'
arch='M10 200 L10 80 A70 70 0 0 1 150 80 L150 200 Z'
ol=egg(80,100,72,96,0,k=0.06)
rr='M30 10 L130 10 Q150 10 150 30 L150 180 Q150 200 130 200 L30 200 Q10 200 10 180 L10 30 Q10 10 30 10 Z'
# vertical "olio" device
def vtext(word,fg,H=170):
    d,L=glyphs(U5,word,x0=0,y0=0,s=1,rot=True); W=570
    return f'<svg viewBox="-10 {-L-10} {W+20} {L+20}" height="{H}" width="{H*(W+20)/(L+20):.1f}" style="display:block"><path d="{d}" fill="{fg}" transform="translate({W},0)"/></svg>'
vdev=f'''<div style="display:flex;gap:26px;align-items:stretch">
<div style="background:{T};border-radius:14px;padding:18px 14px;display:flex;align-items:flex-end">{vtext('olio',C,150)}</div>
<div style="flex:1;background:{P};border-radius:14px;display:flex;align-items:center;justify-content:center;color:#6B655B;font-size:13px">foto</div>
<div style="background:{V};border-radius:14px;padding:18px 14px;display:flex;align-items:flex-end">{vtext('raccolta',C,180)}</div></div>'''
# stickers in olive shape
def sticker(t1,t2,bg,fg):
    return f'<svg viewBox="-80 -104 160 208" width="120" style="display:block"><path d="{egg(0,0,74,98,8,k=.06)}" fill="{bg}"/><text text-anchor="middle" font-family="Unbounded" font-weight="600" fill="{fg}" transform="rotate(8)"><tspan x="0" y="-6" font-size="19">{t1}</tspan><tspan x="0" y="20" font-size="13" font-family="Jost" font-weight="500" letter-spacing="1.5">{t2}</tspan></text></svg>'
stick=f'<div style="display:flex;gap:22px;justify-content:center;align-items:center">{sticker("2026","RACCOLTA",T,C)}{sticker("100%","ITALIANO",V,C)}{sticker("n. 001","LOTTO",O,K)}</div>'
# element panel
elem=f'''<div style="display:flex;gap:30px;align-items:flex-end;justify-content:center;padding:10px 0">{osvg(170,T)}{osvg(120,V)}{osvg(120,O,False)}{osvg(80,K,True,-14)}</div>'''
h=f'''<!doctype html><html lang="it"><head><meta charset="utf-8"><style>@font-face{{font-family:Unbounded;font-weight:500;src:url(unb500.ttf)}}@font-face{{font-family:Unbounded;font-weight:600;src:url(unb600.ttf)}}@font-face{{font-family:Jost;font-weight:400;src:url(jost400.ttf)}}@font-face{{font-family:Jost;font-weight:500;src:url(jost500.ttf)}}
body{{margin:0;background:{P};font-family:Jost;color:{K};width:1600px;padding:56px;box-sizing:border-box}} .g{{display:grid;gap:20px;margin-bottom:20px}} .t{{font-size:14px;line-height:1.5}}
.cap{{display:flex;justify-content:space-between;font-size:13px;margin-top:-8px}}</style></head><body>
<div style="display:flex;justify-content:space-between;align-items:end;margin-bottom:36px"><div><div style="font-family:Unbounded;font-weight:600;font-size:44px;color:{T}">Elementi grafici e pattern</div><div style="font-size:18px;margin-top:8px">Passo 2 · un alfabeto di forme che nasce dall’oliva e dalla bottiglia</div></div>
<div style="font-size:13px;letter-spacing:.22em;color:#6B655B">OLIO PATRIZIA · BRAND IDENTITY</div></div>
<div class="g" style="grid-template-columns:1.25fr 1fr">
{panel(lab("L’elemento base: l’oliva")+elem+'<div class="t">La stessa oliva dell’etichetta diventa la forma madre di tutto il sistema. Due varianti, con il foro e piena; si inclina liberamente, mai deformata.</div>',C)}
{panel(lab("Divisore")+divider+'<div class="t">Una fila di olive al posto della solita linea: tra le sezioni del sito, in fondo alle etichette, nelle email.</div>'+lab("Maschere per le foto")+f'<div style="display:flex;justify-content:space-around">{mask(arch,"arco")}{mask(ol,"oliva")}{mask(rr,"tondo")}</div>',C)}
</div>
<div class="g" style="grid-template-columns:repeat(4,1fr)">
{panel(lab("Pattern 1 · Oliveto")+p1+'<div class="t">Ordinato e regolare. Carta velina, interno della scatola, sfondo del sito.</div>',C,28)}
{panel(lab("Pattern 2 · Raccolta")+p2+'<div class="t">Olive sparse, piene e vuote. Più vivace: shopper, social, eventi.</div>',C,28)}
{panel(lab("Pattern 3 · Bottiglie")+p3+'<div class="t">Il simbolo in serie, a file sfalsate. Nastro adesivo, scatole da spedizione.</div>',C,28)}
{panel(lab("Pattern 4 · Righe")+p4+'<div class="t">Righe larghe come una tenda al sole. Fondi, nastri, carta regalo.</div>',C,28)}
</div>
<div class="g" style="grid-template-columns:1fr 1fr">
{panel(lab("Le parole in verticale")+f'{vdev}'+'<div class="t">Come il logo in verticale sull’etichetta, una parola girata in verticale fa da etichetta laterale: accanto a foto, prezzi, titoli di sezione.</div>',C)}
{panel(lab("Bollini a forma di oliva")+stick+'<div class="t">Annata, lotto, provenienza: piccole informazioni dentro la forma dell’oliva, da stampare come adesivi o usare sul sito.</div>',C)}
</div></body></html>'''
open(D+'board2.html','w').write(h)

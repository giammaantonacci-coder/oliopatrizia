import sys,math; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from brand import *
from board1 import lab, panel
W,H,PD=open(D+'patrizia.path').read().split('\n',1)[0].split()+[None]
PW,PH=int(W),int(H); PDATA=open(D+'patrizia.path').read().split('\n',1)[1]
def patrizia(h,fg,bg=None):
    w=h*PW/PH
    return f'<svg viewBox="0 0 {PW} {PH}" height="{h}" width="{w:.0f}" style="display:block">{f"<rect width=\'100%\' height=\'100%\' fill=\'{bg}\'/>" if bg else ""}<path d="{PDATA}" fill="{fg}" fill-rule="evenodd"/></svg>'
SW=5.2
def spot(inner,fg=T,size=170):
    return f'<svg viewBox="0 0 200 200" width="{size}" height="{size}" style="display:block" fill="none" stroke="{fg}" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round">{inner}</svg>'
def ol(cx,cy,s,deg,ring=True):
    return f'<path d="{egg(cx,cy,60*s,80*s,deg)}"/>'+(f'<path d="{egg(cx,cy,22*s,44*s,deg,k=.05,dy=-4*s)}"/>' if ring else '')
def leafo(x1,y1,x2,y2,w): return f'<path d="{leaf_path(x1,y1,x2,y2,w)}"/><path d="M{x1} {y1} Q{(x1+x2)/2} {(y1+y2)/2+2} {x2} {y2}" stroke-width="{SW*.6}"/>'
# 1 ramo
ramo=('<path d="M24 150 C70 120 110 92 178 44"/>'+leafo(60,126,40,82,13)+leafo(92,104,120,62,13)+leafo(126,82,104,40,12)+leafo(150,64,184,72,11)
      +'<path d="M76 116 L80 132"/>'+ol(82,152,.26,-10)+'<path d="M134 76 L146 92"/>'+ol(150,114,.26,14))
# 2 bruschetta
brus=('<path d="M30 120 C26 96 48 82 76 84 C100 70 140 70 164 86 C182 98 178 124 160 134 C130 150 70 152 44 142 C34 138 31 130 30 120 Z"/>'
      '<path d="M50 112 C70 104 90 116 112 106 C132 98 148 108 160 102" stroke-width="3.4"/>'
      +ol(78,110,.16,-20)+ol(116,118,.16,10)+ol(146,112,.14,30)+leafo(98,92,84,62,9)+leafo(102,92,126,64,9))
# 3 bicchierino da assaggio
bicc=('<path d="M58 54 L142 54 L132 160 C130 170 70 170 68 160 Z"/><path d="M64 110 C84 104 116 116 136 110"/>'
      '<path d="M100 132 L100 146" stroke-width="3.4"/><path d="M86 136 L86 144" stroke-width="3.4"/><path d="M114 136 L114 144" stroke-width="3.4"/>')
# 4 bottiglia che versa (our bottle, tilted)
b,dpath=bottle_paths()
import math as _m
_a=_m.radians(118); _s=0.16; _tx,_ty=46,40
def _P(x,y):
    x,y=(x-165)*_s,(y+430)*_s
    return _tx+x*_m.cos(_a)-y*_m.sin(_a), _ty+x*_m.sin(_a)+y*_m.cos(_a)
_mx,_my=_P(148,-846)
_cx,_cy=_tx,_ty
_tx+=150-_mx; _ty+=118-_my
_mx,_my=_P(148,-846)
bott=(f'<g transform="translate({_tx:.1f} {_ty:.1f}) rotate(118) scale({_s}) translate(-165 430)"><path d="{b}" stroke-width="{SW/_s:.1f}"/><path d="{dpath}" stroke-width="{SW/_s:.1f}"/></g>'
      f'<path d="M{_mx:.1f} {_my+6:.1f} C{_mx+2:.1f} {_my+30:.1f} {_mx-2:.1f} {_my+44:.1f} {_mx:.1f} 172"/><path d="M{_mx-40:.1f} 176 C{_mx-20:.1f} 168 {_mx+20:.1f} 168 {_mx+40:.1f} 176"/>')
# 5 cassetta di olive
cass=('<path d="M30 108 L170 108 L162 170 L38 170 Z"/><path d="M36 132 L166 132"/><path d="M76 108 L76 170" stroke-width="3.4"/><path d="M124 108 L124 170" stroke-width="3.4"/>'
      +ol(52,92,.2,-20,False)+ol(80,84,.2,10)+ol(108,90,.2,-6,False)+ol(136,84,.2,24)+ol(156,96,.18,-12,False)+ol(94,66,.18,18)+ol(124,64,.18,-14,False))
# 6 ciotola con olio e pane
ciot=('<path d="M28 104 C30 150 64 170 100 170 C136 170 170 150 172 104 Z"/><path d="M44 116 C70 124 130 124 156 116" stroke-width="3.4"/>'
      '<path d="M120 100 C116 70 132 40 158 36 C176 34 184 50 176 64 L140 104"/><path d="M146 52 L154 60 M136 66 L144 74" stroke-width="3.4"/>')
spots=[('Ramo',ramo),('Bruschetta',brus),('Bicchiere d’assaggio',bicc),('Bottiglia che versa',bott),('Cassetta della raccolta',cass),('Pane e olio',ciot)]
spotrow=''.join(f'<div style="background:{C};border-radius:18px;padding:22px;display:flex;flex-direction:column;align-items:center;gap:8px">{spot(s)}<div style="font-size:14px">{n}</div></div>' for n,s in spots)
rules=[('Un solo tratto','Linea continua, sempre dello stesso spessore, con le punte arrotondate.'),
       ('Un solo colore','Terracotta su pietra o calce; calce su terracotta o verde. Mai sfumature.'),
       ('Gli occhi chiusi','Patrizia annusa, assaggia, ascolta: gli occhi chiusi dicono che si sta godendo il momento.'),
       ('Tagliata dal bordo','La figura esce dal riquadro, come nella versione verticale del logo: sembra sorpresa da vicino.'),
       ('Pochi dettagli','Niente ombre, niente tratteggi. Le olive sono le stesse O del simbolo.')]
rl=''.join(f'<div style="display:flex;gap:14px"><div style="font-family:Unbounded;font-weight:600;color:{T};font-size:15px;min-width:22px">{i+1}</div><div><div style="font-family:Unbounded;font-weight:500;font-size:15px;margin-bottom:3px">{a}</div><div class="t">{b}</div></div></div>' for i,(a,b) in enumerate(rules))
colors=''.join(f'<div style="background:{bg};border-radius:14px;overflow:hidden;display:flex;justify-content:flex-end;height:250px">{patrizia(250,fg)}</div>' for bg,fg in [(P,T),(T,C),(V,C),(O,K)])
scenes=[('La raccolta','Patrizia tra i rami, una mano tesa a cogliere le olive.','Sito, sezione “chi siamo”'),
        ('Il frantoio','Davanti alla macina, con la cassetta di olive appena colte.','Racconto della produzione'),
        ('L’assaggio','Il bicchierino sotto il naso, occhi chiusi: l’olio nuovo.','Pagina prodotto, social'),
        ('In cucina','Versa l’olio su un piatto di pasta o di verdure.','Ricette, newsletter'),
        ('A tavola','Porge il pane con l’olio a qualcuno fuori dal riquadro.','Regali, eventi'),
        ('Con la bottiglia','Stringe la bottiglia al petto, orgogliosa.','Etichetta, scatola, shopper')]
sc=''.join(f'<div style="background:{C};border-radius:18px;padding:20px;display:flex;flex-direction:column;gap:10px"><div style="height:110px;border:2px dashed {P};border-radius:12px;display:flex;align-items:center;justify-content:center;color:#8A8274;font-size:13px">da disegnare</div><div style="font-family:Unbounded;font-weight:500;font-size:15px;color:{T}">{a}</div><div class="t">{b}</div><div style="font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#6B655B">{c}</div></div>' for a,b,c in scenes)
vert_logo=f'''<div style="background:{P};border-radius:18px;overflow:hidden;position:relative;height:536px">
<div style="position:absolute;left:40px;top:34px;transform-origin:left top;transform:rotate(90deg) translate(0,-100%)">{logo_svg(76,T)}</div>
<div style="position:absolute;right:0;bottom:0">{patrizia(380,T)}</div></div>'''
h=f'''<!doctype html><html lang="it"><head><meta charset="utf-8"><style>@font-face{{font-family:Unbounded;font-weight:500;src:url(unb500.ttf)}}@font-face{{font-family:Unbounded;font-weight:600;src:url(unb600.ttf)}}@font-face{{font-family:Jost;font-weight:400;src:url(jost400.ttf)}}@font-face{{font-family:Jost;font-weight:500;src:url(jost500.ttf)}}
body{{margin:0;background:{P};font-family:Jost;color:{K};width:1600px;padding:56px;box-sizing:border-box}} .g{{display:grid;gap:20px;margin-bottom:20px}} .t{{font-size:14px;line-height:1.5}}</style></head><body>
<div style="display:flex;justify-content:space-between;align-items:end;margin-bottom:36px"><div><div style="font-family:Unbounded;font-weight:600;font-size:44px;color:{T}">Le illustrazioni di Patrizia</div><div style="font-size:18px;margin-top:8px">Passo 3 · la persona dietro l’olio, disegnata con un solo tratto</div></div>
<div style="font-size:13px;letter-spacing:.22em;color:#6B655B">OLIO PATRIZIA · BRAND IDENTITY</div></div>
<div class="g" style="grid-template-columns:1fr 1.1fr">
{panel(lab("Patrizia, il riferimento")+f'<div style="display:flex;gap:24px;align-items:flex-end"><div style="background:{P};border-radius:16px;overflow:hidden;display:flex;justify-content:flex-end">{patrizia(400,T)}</div><div class="t" style="max-width:200px">Il tuo disegno, ricostruito in vettoriale: si può ingrandire e ricolorare senza perdere qualità. È il modello per tutte le altre scene.</div></div>',C)}
{panel(lab("Le regole del tratto")+f'<div style="display:flex;flex-direction:column;gap:16px">{rl}</div>',C)}
</div>
<div class="g" style="grid-template-columns:1.6fr 1fr">
{panel(lab("Nei colori del brand")+f'<div style="display:grid;grid-template-columns:repeat(2,1fr);gap:14px">{colors}</div>'+'<div class="t">Sempre un colore su un fondo pieno della palette.</div>',C)}
{panel(lab("Con il logo")+vert_logo+'<div class="t">Il logo in verticale e Patrizia che entra dal bordo: copertine, poster, prima schermata del sito.</div>',C)}
</div>
<div style="margin:6px 0 14px">{lab("Piccoli disegni · stesso tratto, per icone, menù, ricette, etichette")}</div>
<div class="g" style="grid-template-columns:repeat(6,1fr)">{spotrow}</div>
<div style="margin:6px 0 14px">{lab("Le scene da disegnare · la storia di Patrizia in sei momenti")}</div>
<div class="g" style="grid-template-columns:repeat(6,1fr)">{sc}</div>
</body></html>'''
open(D+'board3.html','w').write(h)

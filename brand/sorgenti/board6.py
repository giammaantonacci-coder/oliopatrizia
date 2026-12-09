import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from brand import *
from board1 import lab, panel, seal
from board2 import oliva, bottle_g, p1, p2, p3, divider
from board3 import patrizia, spot, ramo, brus
GLASS='#1E2419'
def jost(t,x,y,s,fill,w=400,ls=0,anchor='middle',extra=''):
    return f'<text x="{x}" y="{y}" font-family="Jost" font-weight="{w}" font-size="{s}" letter-spacing="{ls}" fill="{fill}" text-anchor="{anchor}" {extra}>{t}</text>'
def unb(t,x,y,s,fill,w=600,anchor='middle'):
    return f'<text x="{x}" y="{y}" font-family="Unbounded" font-weight="{w}" font-size="{s}" fill="{fill}" text-anchor="{anchor}">{t}</text>'
def logo_g(x,y,h,fg,evo=True,olio=True):
    parts,W=logo_parts(evo,olio); top=-880; bottom=40+570*.37+10 if evo else 10; s=h/(bottom-top)
    g=''
    for k,a,b in parts:
        if k=='olio': g+=f'<path d="{a}" transform="translate({b},0)"/>'
        elif k=='evo': g+=f'<path d="{b}" transform="translate({a[0]:.1f},{a[1]:.1f})"/>'
        elif k=='b': g+=f'<path d="{a}" fill-rule="evenodd"/>'
        elif a: g+=f'<path d="{a}"/>'
    return f'<g fill="{fg}" transform="translate({x-W*s/2:.1f} {y-top*s:.1f}) scale({s:.4f})">{g}</g>', W*s
# ---------- bottle front & back (generic dorica-ish dark glass)
BOT='M120 30 L160 30 L160 118 L206 168 Q212 174 212 184 L212 552 Q212 566 198 566 L82 566 Q68 566 68 552 L68 184 Q68 174 74 168 L120 118 Z'
def bottle_front():
    lg,_=logo_g(140,330,22,T)
    return f'''<svg viewBox="0 0 280 600" width="230"><path d="{BOT}" fill="{GLASS}"/><rect x="114" y="14" width="52" height="34" rx="5" fill="{T}"/>
<rect x="74" y="250" width="132" height="250" rx="4" fill="{C}"/>
{jost('EXTRAVERGINE',140,280,9.5,V,500,2.4)}{jost('DI OLIVA',140,293,9.5,V,500,2.4)}
{lg}
<path d="{oliva(140,420,.36,10)}" fill="{T}"/>
{jost('RACCOLTA 2026',140,474,8.5,K,500,1.8)}{jost('500 ml',140,488,8.5,'#6B655B')}
{jost('L’OLIO CHE HA UN NOME',140,218,7,O,500,1.6)}</svg>'''
def bottle_back():
    lines=['Ciao, sono Patrizia.','Queste olive le abbiamo','raccolte a [mese 2026]','in Puglia, a [paese].','Senti l’erba e il carciofo?','È l’olio nuovo.']
    t=''.join(jost(l,140,286+i*13,8.6,K,400,0) for i,l in enumerate(lines))
    legal=['Olio extravergine di oliva','categoria superiore ottenuto direttamente','dalle olive e unicamente mediante','procedimenti meccanici.','Origine: [da definire]','Lotto n. 001 · da consumarsi entro [data]','Conservare al riparo da luce e calore.']
    lg=''.join(jost(l,140,388+i*10,6.4,'#4A463F',400,0) for i,l in enumerate(legal))
    return f'''<svg viewBox="0 0 280 600" width="230"><path d="{BOT}" fill="{GLASS}"/><rect x="114" y="14" width="52" height="34" rx="5" fill="{T}"/>
<rect x="74" y="250" width="132" height="250" rx="4" fill="{C}"/>
<g transform="translate(0 0)">{t}</g><line x1="92" y1="370" x2="188" y2="370" stroke="{P}" stroke-width="1.2"/>{lg}
<rect x="96" y="466" width="88" height="22" fill="{K}"/>{''.join(f'<rect x="{98+i*3.4:.1f}" y="468" width="{1.2 if i%3 else 2.2}" height="18" fill="{C}"/>' for i in range(25))}</svg>'''
# ---------- tin (latta)
def tin():
    lg,_=logo_g(130,150,40,C)
    return f'''<svg viewBox="0 0 260 360" width="210"><defs><clipPath id="tc"><rect x="20" y="30" width="220" height="310" rx="14"/></clipPath>
<pattern id="tp" width="46" height="56" patternUnits="userSpaceOnUse"><path d="{oliva(12,15,.14,-14)}" fill="#B5603F"/><path d="{oliva(35,43,.14,14)}" fill="#B5603F"/></pattern></defs>
<rect x="20" y="30" width="220" height="310" rx="14" fill="{T}"/><rect x="20" y="30" width="220" height="310" fill="url(#tp)" clip-path="url(#tc)"/>
<rect x="44" y="96" width="172" height="150" rx="10" fill="{T}"/>{lg}{jost('EXTRAVERGINE DI OLIVA',130,214,9,C,500,2.2)}{jost('3 litri · raccolta 2026',130,232,9,C)}
<rect x="96" y="12" width="68" height="22" rx="4" fill="{K}"/><rect x="30" y="300" width="200" height="0"/></svg>'''
# ---------- gift box
def box():
    return f'''<svg viewBox="0 0 420 300" width="380"><defs><pattern id="bp" width="50" height="74" patternUnits="userSpaceOnUse">{bottle_g(12,22,.045,C,V)}{bottle_g(37,59,.045,C,V)}</pattern></defs>
<path d="M60 90 L260 40 L380 80 L180 130 Z" fill="#3A4830"/><path d="M60 90 L180 130 L180 270 L60 230 Z" fill="{V}"/><path d="M60 90 L180 130 L180 270 L60 230 Z" fill="url(#bp)" opacity=".9"/>
<path d="M180 130 L380 80 L380 220 L180 270 Z" fill="{T}"/>
<g transform="translate(205 150) skewY(-14)">{logo_g(78,0,38,C)[0]}{jost('L’OLIO CHE HA UN NOME',78,70,8.5,C,500,2.4)}</g>
<g transform="translate(272 46) scale(.42) skewX(-35)">{seal(220,O,V)[seal(220,O,V).index('>')+1:-6]}</g></svg>'''
# ---------- tote bag
def tote():
    return f'''<svg viewBox="0 0 300 380" width="250"><path d="M100 70 C100 10 200 10 200 70" fill="none" stroke="#C8BCA6" stroke-width="12"/>
<rect x="30" y="64" width="240" height="300" rx="6" fill="#E9E1D0"/><g transform="translate(118 132) scale(.115)"><path d="{open(D+'patrizia.path').read().split(chr(10),1)[1]}" fill="{T}" fill-rule="evenodd"/></g>
{logo_g(150,108,26,T)[0]}{jost('L’olio che ha un nome',150,348,11,V,500)}</svg>'''
# ---------- business card
def card_front():
    return f'<svg viewBox="0 0 340 200" width="300"><rect width="340" height="200" rx="10" fill="{T}"/>{logo_g(170,80,46,C)[0]}{jost("L’OLIO CHE HA UN NOME",170,160,9,C,500,2.6)}</svg>'
def card_back():
    return f'''<svg viewBox="0 0 340 200" width="300"><rect width="340" height="200" rx="10" fill="{C}"/><g transform="translate(250 30) scale(.17) translate(0 880)"><path d="{bottle_paths()[0]}" fill="{T}" fill-rule="evenodd"/><path d="{bottle_paths()[1]}" fill="{T}"/></g>
{unb('Patrizia [Cognome]',30,64,16,T,600,'start')}{jost('Olivicoltrice · Puglia',30,86,11,K,400,0,'start')}
{jost('+39 [telefono]',30,134,11,K,400,0,'start')}{jost('ciao@oliopatrizia.it',30,152,11,K,400,0,'start')}{jost('oliopatrizia.it',30,170,11,K,400,0,'start')}</svg>'''
# ---------- instagram
def ig(kind):
    if kind==1: inner=f'<rect width="300" height="300" fill="{T}"/>{unb("L’olio che",26,70,26,C,600,"start")}{unb("ha un nome.",26,104,26,C,600,"start")}<g transform="translate(150 118) scale(.12)"><path d="{open(D+"patrizia.path").read().split(chr(10),1)[1]}" fill="{C}" fill-rule="evenodd"/></g>'
    elif kind==2: inner=f'<rect width="300" height="300" fill="{O}"/><g transform="translate(0 0)"><rect width="300" height="300" fill="url(#ig2)"/></g><rect x="60" y="70" width="180" height="160" rx="90" fill="{C}"/>{unb("2026",150,150,34,T)}{jost("L’ANNATA È PRONTA",150,176,10,V,500,2.4)}'
    else: inner=f'<rect width="300" height="300" fill="{P}"/><rect x="24" y="24" width="252" height="190" rx="12" fill="#CBBFA9"/>{jost("foto: la raccolta",150,124,12,"#6B655B")}{jost("Stamattina il frantoio, stasera pane e olio.",24,248,12.5,K,400,0,"start")}{jost("@oliopatrizia",24,270,11,T,500,0,"start")}'
    return f'''<svg viewBox="0 0 300 300" width="200" style="border-radius:14px"><defs><pattern id="ig2" width="60" height="60" patternUnits="userSpaceOnUse"><path d="{oliva(15,18,.18,-20)}" fill="{V}"/><path d="{oliva(45,48,.18,25,False)}" fill="{V}"/></pattern></defs>{inner}</svg>'''
# ---------- website hero
def site():
    pd=open(D+'patrizia.path').read().split(chr(10),1)[1]
    return f'''<svg viewBox="0 0 900 520" width="100%" style="display:block;border-radius:14px;box-shadow:0 0 0 1px #D2C8B5">
<rect width="900" height="520" fill="{C}"/><rect width="900" height="30" fill="#E6DFD1"/>{''.join(f'<circle cx="{18+i*16}" cy="15" r="5" fill="#CFC5B2"/>' for i in range(3))}
<rect x="300" y="8" width="300" height="14" rx="7" fill="{C}"/>{jost('oliopatrizia.it',450,19,9,'#8A8274')}
<defs><clipPath id="ac"><path d="M540 520 L540 290 A150 150 0 0 1 840 290 L840 520 Z"/></clipPath></defs><path d="M540 520 L540 290 A150 150 0 0 1 840 290 L840 520 Z" fill="{P}"/><g clip-path="url(#ac)"><g transform="translate(590 222) scale(.2)"><path d="{pd}" fill="{T}" fill-rule="evenodd"/></g></g>{logo_g(110,72,30,T)[0]}{''.join(jost(t,520+i*90,76,13,K,500,0) for i,t in enumerate(['L’olio','La storia','Ricette']))}
<rect x="800" y="56" width="72" height="30" rx="15" fill="{T}"/>{jost('Ordina',836,76,12,C,500)}
{unb('L’olio che',60,200,50,T,600,'start')}{unb('ha un nome.',60,260,50,T,600,'start')}
{jost('Olive di Puglia, raccolte a [mese] e frante entro [24 ore].',60,304,16,K,400,0,'start')}{jost('Un olio, una persona: Patrizia.',60,328,16,K,400,0,'start')}
<rect x="60" y="358" width="170" height="46" rx="23" fill="{T}"/>{jost('Assaggia l’annata 2026',145,387,13,C,500)}
<rect x="246" y="358" width="130" height="46" rx="23" fill="none" stroke="{V}" stroke-width="2"/>{jost('La storia',311,387,13,V,500)}

<g transform="translate(0 470)">{''.join(f'<path d="{oliva(80+i*44,22,.17,(-1)**i*12,i%3!=1)}" fill="{T}"/>' for i in range(9))}</g></svg>'''
cell=lambda title,svg,txt,bg=C: panel(lab(title)+f'<div style="display:flex;justify-content:center;align-items:flex-end;gap:18px;flex-wrap:wrap;padding:6px 0">{svg}</div>'+f'<div class="t">{txt}</div>',bg)
h=f'''<!doctype html><html lang="it"><head><meta charset="utf-8"><style>@font-face{{font-family:Unbounded;font-weight:500;src:url(unb500.ttf)}}@font-face{{font-family:Unbounded;font-weight:600;src:url(unb600.ttf)}}@font-face{{font-family:Jost;font-weight:400;src:url(jost400.ttf)}}@font-face{{font-family:Jost;font-weight:500;src:url(jost500.ttf)}}
body{{margin:0;background:{P};font-family:Jost;color:{K};width:1600px;padding:56px;box-sizing:border-box}} .g{{display:grid;gap:20px;margin-bottom:20px}} .t{{font-size:14px;line-height:1.5}} b{{font-weight:500}}</style></head><body>
<div style="display:flex;justify-content:space-between;align-items:end;margin-bottom:36px"><div><div style="font-family:Unbounded;font-weight:600;font-size:44px;color:{T}">Applicazioni</div><div style="font-size:18px;margin-top:8px">Passo 6 · il sistema messo al lavoro, dalla bottiglia al sito</div></div>
<div style="font-size:13px;letter-spacing:.22em;color:#6B655B">OLIO PATRIZIA · BRAND IDENTITY</div></div>
<div class="g" style="grid-template-columns:1.35fr .65fr">
{cell('Bottiglia · fronte e retro',bottle_front()+bottle_back(),'Vetro scuro contro la luce, tappo terracotta. Davanti: logo, oliva, annata. Dietro: Patrizia che racconta, poi le diciture obbligatorie (origine da definire).')}
<div style="display:grid;gap:20px">{cell('Latta',tin(),'Per i formati grandi: tutta terracotta con il pattern Oliveto.')}</div>
</div>
<div class="g" style="grid-template-columns:1.2fr 1fr">
{cell('Scatola regalo',box(),'Lato verde con il pattern Bottiglie, fronte terracotta con logo e claim, sigillo olio nuovo sul coperchio.')}
{cell('Shopper',tote(),'Cotone naturale, Patrizia in terracotta, logo e claim. Da regalare con l’ordine.')}
</div>
<div class="g" style="grid-template-columns:1fr">{panel(lab("Sito · prima schermata")+site()+'<div class="t">Claim grande, testo concreto, due pulsanti; Patrizia dentro la maschera ad arco; il divisore di olive in fondo.</div>',C)}</div>
<div class="g" style="grid-template-columns:1.4fr 1fr">
{cell('Instagram',ig(1)+ig(2)+ig(3),'Tre tipi di post che si alternano: frase con illustrazione, annuncio su pattern, foto con didascalia.')}
{cell('Biglietto da visita',f'<div style="display:flex;flex-direction:column;gap:16px">{card_front()}{card_back()}</div>','Fronte terracotta pieno; retro calce con i contatti e il simbolo.')}
</div></body></html>'''
open(D+'board6.html','w').write(h)

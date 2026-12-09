import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from brand import *
from board1 import lab, panel, seal
from board2 import oliva, bottle_g, p1, p2, p3, divider
from board3 import patrizia, spot, ramo, brus, SW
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
# ---------- bottle front & back: clear glass, wooden cap, cream label (as in the reference)
def logo_vert(X0,Y0,L,fg):
    parts,W=logo_parts(True,True); top=-880; bottom=40+570*.37+10; s=L/W
    g=''
    for k,a,b in parts:
        if k=='olio': g+=f'<path d="{a}" transform="translate({b},0)"/>'
        elif k=='evo': g+=f'<path d="{b}" transform="translate({a[0]:.1f},{a[1]:.1f})"/>'
        elif k=='b': g+=f'<path d="{a}" fill-rule="evenodd"/>'
        elif a: g+=f'<path d="{a}"/>'
    return f'<g fill="{fg}" transform="translate({X0+bottom*s:.1f} {Y0}) rotate(90) scale({s:.4f})">{g}</g>', (bottom-top)*s
BOT='M112 92 L168 92 L168 150 Q168 168 186 182 Q222 208 222 262 L222 612 Q222 630 204 630 L76 630 Q58 630 58 612 L58 262 Q58 208 94 182 Q112 168 112 150 Z'
OIL='M58 300 L222 300 L222 612 Q222 630 204 630 L76 630 Q58 630 58 612 Z'
def glass_bottle(label,w=250,extra=""):
    return f"""<svg viewBox="0 0 280 650" width="{w}" {extra}><defs><linearGradient id="oil" x1="0" x2="1"><stop offset="0" stop-color="#8E7413"/><stop offset=".45" stop-color="#C9A21E"/><stop offset="1" stop-color="#806810"/></linearGradient>
<linearGradient id="gl" x1="0" x2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".28"/><stop offset=".5" stop-color="#FFFFFF" stop-opacity=".04"/><stop offset="1" stop-color="#FFFFFF" stop-opacity=".22"/></linearGradient>
<clipPath id="bc"><path d="{BOT}"/></clipPath></defs>
<path d="{BOT}" fill="#EEEAE0"/><g clip-path="url(#bc)"><path d="M40 176 Q140 170 240 176 L240 650 L40 650 Z" fill="url(#oil)"/></g>
<path d="{BOT}" fill="url(#gl)" stroke="#BDB49E" stroke-width="1.5"/><rect x="74" y="250" width="8" height="340" rx="4" fill="#fff" opacity=".35"/>
<rect x="116" y="92" width="48" height="24" fill="#D9C29A"/><path d="M104 40 Q104 22 122 22 L158 22 Q176 22 176 40 L176 96 L104 96 Z" fill="#C79E6C"/><path d="M104 84 L176 84" stroke="#B48A5A" stroke-width="2"/>
{label}</svg>"""
def bottle_front(w=250,extra=""):
    lg,th=logo_vert(72,318,250,T)
    pd=open(D+'patrizia.path').read().split(chr(10),1)[1]
    txt=''.join(jost(l,150,330+i*13,10.5,T,500,0.6,'start') for i,l in enumerate(['OLIO','EXTRA','VERGINE','DI OLIVA']))
    return glass_bottle(f"""<rect x="62" y="300" width="156" height="296" fill="#F1E6CF"/>
{lg}{txt}<line x1="150" y1="392" x2="206" y2="392" stroke="{T}" stroke-width="1"/>
{jost('100%',150,410,8.5,T,500,.6,'start')}{jost('ITALIANO',150,421,8.5,T,500,.6,'start')}
<g transform="translate(146 426) scale(.17)" fill="none" stroke="{T}" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round">{ramo}</g>
<g transform="translate(138 478) scale(.052)"><path d="{pd}" fill="{T}" fill-rule="evenodd"/></g>
<line x1="88" y1="584" x2="114" y2="584" stroke="{T}" stroke-width="1"/><text x="140" y="587" font-family="Jost" font-weight="500" font-size="9" fill="{T}" text-anchor="middle">500 ml <tspan font-family="DejaVu Sans">℮</tspan></text><line x1="166" y1="584" x2="192" y2="584" stroke="{T}" stroke-width="1"/>""",w,extra)
def bottle_back():
    lines=['Raccolta 2026.','Olive raccolte','a [mese 2026] in Puglia,','a [paese].','Senti l’erba e il carciofo?','È l’olio nuovo.']
    t=''.join(jost(l,140,332+i*13,8.8,T,500 if i==0 else 400,0) for i,l in enumerate(lines))
    legal=['Olio extravergine di oliva','Olio d’oliva di categoria superiore','ottenuto direttamente dalle olive e','unicamente mediante procedimenti meccanici.','100% italiano','Lotto n. 001 · da consumarsi entro [data]','Conservare al riparo da luce e calore.']
    lg=''.join(jost(l,140,436+i*10.5,6.5,'#4A463F',400,0) for i,l in enumerate(legal))
    return glass_bottle(f"""<rect x="62" y="300" width="156" height="296" fill="#F1E6CF"/>{t}<line x1="96" y1="418" x2="184" y2="418" stroke="{T}" stroke-width="1"/>{lg}
<rect x="100" y="526" width="80" height="24" fill="#F1E6CF"/>{''.join(f'<rect x="{102+i*3.1:.1f}" y="528" width="{1.1 if i%3 else 2}" height="20" fill="{K}"/>' for i in range(25))}
{jost('oliopatrizia.it',140,572,8,T,500)}""")
def bottle_at(x,y,h):
    return bottle_front(250,f'x="{x}" y="{y}" height="{h}" width="{h*280/650:.1f}"').replace('width="250" ','',1)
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
    return f'''<svg viewBox="0 0 520 300" width="470"><defs><pattern id="bp" width="50" height="74" patternUnits="userSpaceOnUse">{bottle_g(12,22,.045,C,V)}{bottle_g(37,59,.045,C,V)}</pattern></defs>
<path d="M60 90 L260 40 L380 80 L180 130 Z" fill="#3A4830"/><path d="M60 90 L180 130 L180 270 L60 230 Z" fill="{V}"/><path d="M60 90 L180 130 L180 270 L60 230 Z" fill="url(#bp)" opacity=".9"/>
<path d="M180 130 L380 80 L380 220 L180 270 Z" fill="{T}"/>
<g transform="translate(205 150) skewY(-14)">{logo_g(78,0,38,C)[0]}{jost('L’OLIO CHE HA UN NOME',78,70,8.5,C,500,2.4)}</g>
{bottle_at(400,30,262)}<g transform="translate(272 46) scale(.42) skewX(-35)">{seal(220,O,V)[seal(220,O,V).index('>')+1:-6]}</g></svg>'''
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
    else: inner=f'<rect width="300" height="300" fill="{P}"/><rect x="24" y="24" width="252" height="196" rx="12" fill="{T}"/>{bottle_at(122,34,180)}{jost("Stamattina il frantoio, stasera pane e olio.",24,248,12.5,K,400,0,"start")}{jost("@oliopatrizia",24,270,11,T,500,0,"start")}'
    return f'''<svg viewBox="0 0 300 300" width="200" style="border-radius:14px"><defs><pattern id="ig2" width="60" height="60" patternUnits="userSpaceOnUse"><path d="{oliva(15,18,.18,-20)}" fill="{V}"/><path d="{oliva(45,48,.18,25,False)}" fill="{V}"/></pattern></defs>{inner}</svg>'''
# ---------- website hero
def site():
    pd=open(D+'patrizia.path').read().split(chr(10),1)[1]
    return f'''<svg viewBox="0 0 900 520" width="100%" style="display:block;border-radius:14px;box-shadow:0 0 0 1px #D2C8B5">
<rect width="900" height="520" fill="{C}"/><rect width="900" height="30" fill="#E6DFD1"/>{''.join(f'<circle cx="{18+i*16}" cy="15" r="5" fill="#CFC5B2"/>' for i in range(3))}
<rect x="300" y="8" width="300" height="14" rx="7" fill="{C}"/>{jost('oliopatrizia.it',450,19,9,'#8A8274')}
<defs><clipPath id="ac"><path d="M540 520 L540 290 A150 150 0 0 1 840 290 L840 520 Z"/></clipPath></defs><path d="M540 520 L540 290 A150 150 0 0 1 840 290 L840 520 Z" fill="{P}"/>{bottle_at(624,236,300)}<g transform="translate(748 392) scale(.083)"><path d="{pd}" fill="{T}" fill-rule="evenodd"/></g>{logo_g(110,72,30,T)[0]}{''.join(jost(t,520+i*90,76,13,K,500,0) for i,t in enumerate(['L’olio','La storia','Ricette']))}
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
{cell('Bottiglia · fronte e retro',bottle_front()+bottle_back(),'Vetro trasparente, l’olio in vista, tappo di legno. Etichetta calce: logo in verticale, denominazione, 100% italiano, Patrizia che assaggia. Dietro: il racconto dell’annata e le diciture obbligatorie.')}
<div style="display:grid;gap:20px">{cell('Latta',tin(),'Per i formati grandi: tutta terracotta con il pattern Oliveto.')}</div>
</div>
<div class="g" style="grid-template-columns:1.2fr 1fr">
{cell('Scatola regalo',box(),'Lato verde con il pattern Bottiglie, fronte terracotta con logo e claim, sigillo olio nuovo sul coperchio. Dentro, la bottiglia trasparente.')}
{cell('Shopper',tote(),'Cotone naturale, Patrizia in terracotta, logo e claim. Da regalare con l’ordine.')}
</div>
<div class="g" style="grid-template-columns:1fr">{panel(lab("Sito · prima schermata")+site()+'<div class="t">Claim grande, testo concreto, due pulsanti; la bottiglia dentro la maschera ad arco, con Patrizia accanto; il divisore di olive in fondo.</div>',C)}</div>
<div class="g" style="grid-template-columns:1.4fr 1fr">
{cell('Instagram',ig(1)+ig(2)+ig(3),'Tre tipi di post che si alternano: frase con illustrazione, annuncio su pattern, prodotto con didascalia.')}
{cell('Biglietto da visita',f'<div style="display:flex;flex-direction:column;gap:16px">{card_front()}{card_back()}</div>','Fronte terracotta pieno; retro calce con i contatti e il simbolo.')}
</div></body></html>'''
open(D+'board6.html','w').write(h)

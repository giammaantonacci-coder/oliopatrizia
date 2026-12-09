import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from brand import *
from board1 import lab, panel
def Lum(h):
    r,g,b=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    f=lambda c:c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def cr(a,b): x,y=sorted([Lum(a),Lum(b)]); return (y+0.05)/(x+0.05)
def rgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def cmyk(h):
    r,g,b=[v/255 for v in rgb(h)]; k=1-max(r,g,b)
    if k==1: return (0,0,0,100)
    return tuple(round(100*v) for v in ((1-r-k)/(1-k),(1-g-k)/(1-k),(1-b-k)/(1-k),k))
cols=[('Terracotta',T,'primario','La terra, il coccio, il sole. Il colore che si riconosce da lontano.',C),
      ('Verde frantoio',V,'secondario','Le foglie d’ulivo all’ombra. Fondi profondi, testi lunghi su chiaro.',C),
      ('Olio nuovo',O,'accento','L’olio appena franto. Solo superfici e forme grandi, mai testo piccolo.',K),
      ('Calce',C,'fondo','Il muro bianco a calce. Lo sfondo principale.',K),
      ('Pietra',P,'fondo','La pietra a secco. Fondo alternativo, separa le sezioni.',K),
      ('Inchiostro',K,'testi','Testi correnti e stampa a un colore.',C)]
sw=''.join(f'''<div style="border-radius:18px;overflow:hidden;background:{C};display:flex;flex-direction:column">
<div style="background:{h};height:170px;padding:18px;color:{fg};font-family:Unbounded;font-weight:600;font-size:20px;display:flex;align-items:flex-end;{'box-shadow:inset 0 0 0 1px #CFC6B4;' if h in (C,P) else ''}">{n}</div>
<div style="padding:16px 18px;font-size:13px;line-height:1.7"><div style="font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:#6B655B;margin-bottom:6px">{r}</div>
<b>HEX</b> {h}<br><b>RGB</b> {' '.join(map(str,rgb(h)))}<br><b>CMYK*</b> {' '.join(map(str,cmyk(h)))}<div class="t" style="margin-top:8px;font-size:13px">{d}</div></div></div>''' for n,h,r,d,fg in cols)
prop=[(C,46,'Calce'),(P,16,'Pietra'),(T,20,'Terracotta'),(V,10,'Verde'),(O,5,'Olio'),(K,3,'Inchiostro')]
bar=''.join(f'<div style="flex:{p};background:{h};height:80px;{"box-shadow:inset 0 0 0 1px #E3DCCD;" if h==C else ""}"></div>' for h,p,n in prop)
barl=''.join(f'<div style="flex:{p};font-size:12px;padding-top:8px;white-space:nowrap;overflow:visible">{n if p>4 else ""}</div>' for h,p,n in prop)
ok=[(T,C),(C,T),(V,C),(C,V),(T,P),(V,P),(K,O),(K,C),(K,P),(C,K)]
no=[(O,C),(C,O),(T,V),(T,O),(V,K),(O,P)]
def pair(fg,bg,good):
    r=cr(fg,bg); note=('Sì · testi' if r>=4.5 else 'Titoli grandi') if good else 'No'
    if (fg,bg)==(T,P): note='Titoli grandi'
    mark=f'<span style="font-family:Jost;font-weight:500;font-size:11px;letter-spacing:.1em;text-transform:uppercase;background:{C if bg!=C else P};color:{K};border-radius:20px;padding:3px 9px;white-space:nowrap">{note} · {r:.1f}:1</span>'
    return f'<div style="background:{bg};color:{fg};border-radius:14px;padding:16px;display:flex;flex-direction:column;gap:10px;{"box-shadow:inset 0 0 0 1px #E3DCCD;" if bg==C else ""}"><div style="font-family:Unbounded;font-weight:600;font-size:20px;white-space:nowrap">Aa olio</div><div style="font-size:13px">Raccolta a mano.</div><div>{mark}</div></div>'
okg=''.join(pair(f,b,True) for f,b in ok)
nog=''.join(pair(f,b,False) for f,b in no)
scale=[('Titolo grande','Unbounded 600','56 / 60 px · -2%',56,'Unbounded',600,'-0.02em'),
       ('Titolo','Unbounded 600','40 / 46 px · -1%',40,'Unbounded',600,'-0.01em'),
       ('Sottotitolo','Unbounded 500','24 / 32 px',24,'Unbounded',500,'0'),
       ('Testo','Jost 400','17 / 28 px',17,'Jost',400,'0'),
       ('Etichetta','Jost 500 maiuscolo','13 px · +22%',13,'Jost',500,'0.22em')]
sample={'Titolo grande':'L’olio di Patrizia','Titolo':'Dalla pianta alla tavola','Sottotitolo':'Raccolta 2026, olive italiane','Testo':'Le olive vengono raccolte a mano e portate al frantoio in giornata. Il risultato è un olio verde, profumato, con il piccante giusto.','Etichetta':'EXTRAVERGINE DI OLIVA'}
sc=''.join(f'''<div style="display:grid;grid-template-columns:200px 1fr;gap:24px;align-items:baseline;padding:16px 0;border-top:1px solid {P}">
<div style="font-size:13px;line-height:1.5"><b>{a}</b><br>{b}<br><span style="color:#6B655B">{c}</span></div>
<div style="font-family:{f};font-weight:{w};font-size:{s}px;line-height:1.25;letter-spacing:{t};color:{T if f=='Unbounded' else K};{'max-width:620px' if a=='Testo' else ''}">{sample[a]}</div></div>''' for a,b,c,s,f,w,t in scale)
rules=[('Sì','Maiuscola solo all’inizio, come nel logo: “Dalla pianta alla tavola”.'),
       ('Sì','Unbounded per titoli brevi, Jost per tutto il resto.'),
       ('Sì','Titoli in terracotta o verde; testi in inchiostro o verde.'),
       ('No','Unbounded per paragrafi lunghi: stanca la lettura.'),
       ('No','Titoli tutti in maiuscolo: il maiuscolo è solo per le etichette in Jost, spaziate.'),
       ('No','Altri caratteri, corsivi finti, ombre o contorni sul testo.')]
rl=''.join(f'<div style="display:flex;gap:12px;align-items:flex-start;padding:8px 0"><span style="font-family:Unbounded;font-weight:600;font-size:13px;color:{C};background:{V if a=="Sì" else T};border-radius:20px;padding:3px 10px;min-width:22px;text-align:center">{a}</span><span class="t">{b}</span></div>' for a,b in rules)
h=f'''<!doctype html><html lang="it"><head><meta charset="utf-8"><style>@font-face{{font-family:Unbounded;font-weight:500;src:url(unb500.ttf)}}@font-face{{font-family:Unbounded;font-weight:600;src:url(unb600.ttf)}}@font-face{{font-family:Jost;font-weight:400;src:url(jost400.ttf)}}@font-face{{font-family:Jost;font-weight:500;src:url(jost500.ttf)}}
body{{margin:0;background:{P};font-family:Jost;color:{K};width:1600px;padding:56px;box-sizing:border-box}} .g{{display:grid;gap:20px;margin-bottom:20px}} .t{{font-size:14px;line-height:1.5}} b{{font-weight:500}}</style></head><body>
<div style="display:flex;justify-content:space-between;align-items:end;margin-bottom:36px"><div><div style="font-family:Unbounded;font-weight:600;font-size:44px;color:{T}">Colori e caratteri</div><div style="font-size:18px;margin-top:8px">Passo 4 · le regole per usare la palette e i due caratteri sempre allo stesso modo</div></div>
<div style="font-size:13px;letter-spacing:.22em;color:#6B655B">OLIO PATRIZIA · BRAND IDENTITY</div></div>
<div class="g" style="grid-template-columns:repeat(6,1fr)">{sw}</div>
<div style="font-size:12px;color:#6B655B;margin:-8px 0 22px">* CMYK indicativi, calcolati dai valori a schermo: vanno tarati con lo stampatore su una prova di stampa, insieme agli eventuali Pantone.</div>
<div class="g" style="grid-template-columns:1fr">{panel(lab("Le proporzioni")+f'<div style="display:flex;border-radius:12px;overflow:hidden">{bar}</div><div style="display:flex;margin-top:-14px">{barl}</div>'+'<div class="t">Tanto fondo chiaro, la terracotta come voce principale, il verde a sostegno, l’olio nuovo come un tocco. Così la terracotta resta riconoscibile e non stanca.</div>',C)}</div>
<div class="g" style="grid-template-columns:minmax(0,1fr) 520px">
{panel(lab("Abbinamenti che funzionano")+f'<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:12px">{okg}</div>'+'<div class="t">Il numero è il contrasto: da 4,5:1 in su va bene anche per il testo piccolo, come chiedono le regole di accessibilità del web.</div>',C)}
{panel(lab("Da evitare")+f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px">{nog}</div>'+'<div class="t">Colori troppo vicini di luminosità: il testo non si legge. L’olio nuovo regge solo l’inchiostro.</div>',C)}
</div>
<div class="g" style="grid-template-columns:1.5fr 1fr">
{panel(lab("La scala dei caratteri · sito")+f'<div>{sc}</div>',C)}
{panel(lab("I due caratteri")+f'<div style="font-family:Unbounded;font-weight:600;font-size:64px;color:{T};line-height:1">Aa</div><div class="t"><b>Unbounded</b> · 500 e 600. Largo, tondo, deciso: è il carattere del logo. Solo per titoli e numeri.</div><div style="font-family:Jost;font-size:64px;line-height:1;margin-top:10px">Aa</div><div class="t"><b>Jost</b> · 400 e 500. Geometrico e leggibile: testi, menù, etichette.</div><div class="t" style="color:#6B655B">Entrambi gratuiti su Google Fonts, licenza libera anche per la stampa.</div>'+lab("Regole")+f'<div>{rl}</div>',C)}
</div></body></html>'''
open(D+'board4.html','w').write(h)

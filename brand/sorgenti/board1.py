import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from brand import *
import math
def seal(size=220, fg=T, bg=C, text='OLIO PATRIZIA · EXTRAVERGINE DI OLIVA · '):
    r=88
    return f'''<svg viewBox="0 0 220 220" width="{size}" height="{size}" xmlns="http://www.w3.org/2000/svg" style="display:block"><circle cx="110" cy="110" r="108" fill="{fg}"></circle><circle cx="110" cy="110" r="70" fill="none" stroke="{bg}" stroke-width="2"></circle>
<defs><path id="cp{size}{fg[1:]}" d="M110 110 m-{r} 0 a{r} {r} 0 1 1 {2*r} 0 a{r} {r} 0 1 1 -{2*r} 0"></path></defs>
<text font-family="Unbounded" font-weight="500" font-size="14" fill="{bg}"><textPath href="#cp{size}{fg[1:]}" textLength="{2*math.pi*r-4:.1f}" lengthAdjust="spacing">{text}</textPath></text>
<g transform="translate(110 110) scale(0.12) translate(-165 440)">{bottle_inner(bg)}</g></svg>'''
def bottle_inner(fg, simple=False):
    b,d=bottle_paths(0,simple)
    return f'<path d="{b}" fill="{fg}" fill-rule="evenodd"></path>'+(f'<path d="{d}" fill="{fg}"></path>' if d else '')
def stamp(fg=T, w=260):
    return f'''<div style="border:3px solid {fg};border-radius:14px;padding:14px 18px;display:flex;align-items:center;gap:16px;color:{fg};width:{w}px;box-sizing:border-box;transform:rotate(-4deg)">{bottle_svg(70,fg)}<div style="font-family:Unbounded;font-weight:600;line-height:1.1"><div style="font-size:12px;font-weight:500;letter-spacing:.2em">RACCOLTA</div><div style="font-size:34px">2026</div><div style="font-family:Jost;font-size:12px;font-weight:500;letter-spacing:.15em">LOTTO N. 001</div></div></div>'''
def cap(size=170):
    return f'''<svg viewBox="0 0 200 200" width="{size}" height="{size}" style="display:block"><circle cx="100" cy="100" r="98" fill="{T}"></circle><circle cx="100" cy="100" r="86" fill="none" stroke="{C}" stroke-width="2" stroke-dasharray="3 6"></circle><g transform="translate(100 100) scale(0.14) translate(-165 440)">{bottle_inner(C)}</g></svg>'''
def lab(t,c='#6B655B'): return f'<div style="font-family:Jost;font-weight:500;font-size:13px;letter-spacing:.22em;text-transform:uppercase;color:{c}">{t}</div>'
def panel(inner,bg,pad=36,style=''): return f'<div style="background:{bg};border-radius:24px;padding:{pad}px;display:flex;flex-direction:column;gap:22px;{style}">{inner}</div>'
icon=lambda s,simple=False: f'<div style="width:{s}px;height:{s}px;border-radius:{s*0.24:.0f}px;background:{T};display:flex;align-items:center;justify-content:center">{bottle_svg(s*0.66,C,simple=simple)}</div>'
h=f'''<!doctype html><html lang="it"><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;600&family=Jost:wght@400;500&display=swap"></head>
<body style="margin:0;background:{P};padding:56px;font-family:Jost;color:{K};width:1600px;box-sizing:border-box">
<div style="display:flex;justify-content:space-between;align-items:end;margin-bottom:34px"><div><div style="font-family:Unbounded;font-weight:600;font-size:40px;color:{T}">Logo e simbolo</div><div style="font-size:18px;margin-top:8px">Passo 1 · il logo della latta in vettoriale e la bottiglietta come simbolo autonomo</div></div>{lab('Olio Patrizia · brand identity')}</div>
<div style="display:grid;grid-template-columns:1.5fr 1fr;gap:20px">
{panel(lab('Logo principale',P)+f'<div style="display:flex;justify-content:center;padding:50px 0">{logo_svg(190,C)}</div>',T)}
{panel(lab('Il simbolo')+f'<div style="display:flex;align-items:end;justify-content:center;gap:50px;padding:20px 0">{bottle_svg(250,T)}{bottle_svg(150,T,simple=True)}</div><div style="font-size:15px;line-height:1.5">La “i” di Patrizia diventa il segno del brand. Sull’etichetta c’è l’oliva, disegnata come una O morbida: dice subito “olio” e non “vino”, anche senza scritte. Sotto i 24&nbsp;px l’oliva diventa piena.</div>',C)}
</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-top:20px">
{panel(lab('Positivo')+f'<div style="padding:30px 0">{logo_svg(64,T)}</div>',C)}
{panel(lab('Su verde',P)+f'<div style="padding:30px 0">{logo_svg(64,C)}</div>',V)}
{panel(lab('Su olio nuovo',K)+f'<div style="padding:30px 0">{logo_svg(64,K)}</div>',O)}
{panel(lab('Inchiostro, un colore',P)+f'<div style="padding:30px 0">{logo_svg(64,C)}</div>',K)}
</div>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:20px;margin-top:20px">
{panel(lab('Sigillo')+f'<div style="display:flex;justify-content:center">{seal(220)}</div><div style="font-size:14px">Per collarino, chiusura della scatola, adesivi.</div>',C)}
{panel(lab('Tappo')+f'<div style="display:flex;justify-content:center;padding:25px 0">{cap(170)}</div><div style="font-size:14px">Il simbolo sul tappo: si riconosce anche dall’alto, sullo scaffale.</div>',C)}
{panel(lab('Timbro annata')+f'<div style="display:flex;justify-content:center;padding:40px 0">{stamp()}</div><div style="font-size:14px">Raccolta e lotto: racconta che ogni annata è unica.</div>',C)}
{panel(lab('Icona social e favicon')+f'<div style="display:flex;align-items:end;gap:18px;justify-content:center;padding:30px 0">{icon(120)}{icon(64)}{icon(32,True)}{icon(18,True)}</div><div style="font-size:14px">Da 32&nbsp;px in giù si usa la versione con l’oliva piena.</div>',C)}
</div>
<div style="display:grid;grid-template-columns:1.3fr 1fr;gap:20px;margin-top:20px">
{panel(lab('Area di rispetto e dimensione minima')+f'<div style="display:flex;align-items:center;gap:60px"><div style="position:relative;padding:44px;border:1.5px dashed {T}">{logo_svg(80,T)}<span style="position:absolute;left:0;top:0;width:44px;height:44px;background:rgba(156,74,44,.15)"></span></div><div style="display:flex;flex-direction:column;gap:16px">{logo_svg(28,T)}<div style="font-size:14px">Minimo: 28&nbsp;px di altezza (12&nbsp;mm in stampa). Spazio libero attorno: quanto la larghezza della bottiglietta.</div></div></div>',C)}
{panel(lab('Come sulla latta')+f'<div style="display:flex;align-items:center;gap:40px;padding:20px 0">{logo_svg(60,T)}</div><div style="font-size:14px">Un solo logo: “Patrizia”, lo stesso dell’etichetta della latta. Sito, social, stampa e confezioni usano sempre questo, per dare coerenza.</div>',C)}
</div></body></html>'''
open('/tmp/claude-0/s/748581466097/scratchpad/bi/board1.html','w').write(h)

"""Genera le pagine del sito Olio Patrizia in /sito. Uso: python3 sito/sorgenti/build.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(SITE, '..', 'brand', 'sorgenti'))
from brand import egg, T, V, O, C, P, K  # noqa: E402

def olive(size, fg, deg=10, ring=True):
    d = egg(0, 0, 60, 80, deg) + (' ' + egg(0, 0, 22, 44, deg, k=.05, dy=-4, rev=True) if ring else '')
    return f'<svg viewBox="-75 -100 150 200" height="{size}" width="{size*.75:.0f}" aria-hidden="true"><path d="{d}" fill="{fg}"/></svg>'

def olives(n, fg, size=22):
    return '<div class="olives" aria-hidden="true">' + ''.join(olive(size, fg, (-1)**i * 12, i % 3 != 1) for i in range(n)) + '</div>'

def media(cap, kind='FOTO', bg='#7d6a52', video=None, img=None, alt='', cls='', style=''):
    """Segnaposto foto/video con la descrizione dello scatto. img= mostra una foto vera; video= nome file in assets/video."""
    if img:
        return f'<div class="media {cls}" style="{style}"><img src="assets/img/{img}" alt="{alt}" loading="lazy"></div>'
    v = ''
    if video:
        v = f'<video autoplay muted loop playsinline preload="metadata" aria-hidden="true"><source src="assets/video/{video}" type="video/mp4"></video>'
    play = '<div class="play" aria-hidden="true"></div>' if kind == 'VIDEO' else ''
    return f'<div class="media ph {cls}" style="--bg:{bg};{style}" role="img" aria-label="{cap}">{v}{play}<div class="cap"><b>{kind}</b>{cap}</div></div>'

NAV = [('olio.html', 'L’olio'), ('terra.html', 'La terra'), ('patrizia.html', 'Patrizia'), ('bottega.html', 'Bottega')]

def page(file, title, desc, body, active=None, over=False):
    links = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in NAV)
    head = f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/bottiglia.jpg">
<meta name="theme-color" content="#9C4A2C">
<link rel="icon" href="assets/img/icona-social.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/unb600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<a class="skip" href="#main">Vai al contenuto</a>
<header class="top{' over' if over else ''}"><div class="in">
<a class="logo" href="index.html" aria-label="Olio Patrizia, home"><img class="on-light" src="assets/img/logo-terracotta.svg" alt="Olio Patrizia evo" width="200" height="40"><img class="on-dark" src="assets/img/logo-calce.svg" alt="" width="200" height="40"></a>
<nav aria-label="Principale"><ul>{links}</ul><a class="btn m" href="bottega.html#ordina">Ordina</a></nav>
<a class="btn" href="bottega.html#ordina">Ordina</a>
<button class="burger" aria-label="Menù" aria-expanded="false"><span></span><span></span><span></span></button>
</div></header>
<main id="main">'''
    foot = f'''</main>
<section class="closing"><div class="huge rv">Pane e olio.<br>Il resto viene dopo.</div></section>
<footer class="foot">
<a href="index.html"><img src="assets/img/logo-terracotta.svg" alt="Olio Patrizia evo" width="200" height="40"></a>
<ul class="lab"><li><a href="bottega.html#ordina">Ordina</a></li><li><a href="bottega.html#spedizioni">Spedizioni</a></li><li><a href="https://instagram.com/[profilo]">Instagram</a></li><li><a href="mailto:ciao@oliopatrizia.it">ciao@oliopatrizia.it</a></li></ul>
<span class="lab muted">Puglia · [P. IVA]</span>
</footer>
<script src="js/main.js" defer></script>
</body>
</html>
'''
    with open(os.path.join(SITE, file), 'w') as f:
        f.write(head + body + foot)

MARQ = ['Terra rossa', 'Ulivi storti', 'Sole a picco', 'Pietra a secco', 'Olio nuovo', 'Annata 2026', 'Puglia']
def marquee():
    items = ''.join(f'<span>{w}</span><i>●</i>' for w in MARQ * 2)
    return f'<div class="marq" aria-hidden="true"><div class="track">{items}{items}</div></div>'

def product_cards():
    return f'''<section class="cards" aria-label="Prodotti">
<article class="card rv">{media('', img='bottiglia.jpg', alt='Bottiglia di Olio Patrizia su un muretto, con uliveti e un paese bianco sullo sfondo')}<div class="lab" style="color:var(--t)">Bottiglia</div><h3>Extravergine 500 ml</h3><p class="muted">Per la tavola. Vetro chiaro: vedi cosa compri.</p><div class="row"><span class="pr">€ [—]</span><a class="btn" href="bottega.html#ordina">Ordina</a></div></article>
<article class="card rv">{media('La latta terracotta su un gradino di pietra', bg='#8f4d30')}<div class="lab" style="color:var(--t)">Latta</div><h3>Extravergine 3 litri</h3><p class="muted">Per chi lo finisce in fretta.</p><div class="row"><span class="pr">€ [—]</span><a class="btn" href="bottega.html#ordina">Ordina</a></div></article>
<article class="card rv">{media('Scatola regalo aperta, bottiglia e carta velina con il pattern', bg='#3d4a30')}<div class="lab" style="color:var(--t)">Regalo</div><h3>Scatola con bottiglia</h3><p class="muted">Per chi se lo merita.</p><div class="row"><span class="pr">€ [—]</span><a class="btn" href="bottega.html#ordina">Ordina</a></div></article>
</section>'''

def band(title, text, cta=None):
    c = f'<a class="btn o" href="{cta[0]}">{cta[1]}</a>' if cta else ''
    return f'''<section class="band"><div class="txt rv"><div class="lab">Patrizia</div><h2 style="margin:22px 0">{title}</h2><p>{text}</p>{c}</div>
<div class="ill"><img src="assets/img/patrizia-assaggio-calce.svg" alt="Illustrazione: Patrizia assaggia pane e olio a occhi chiusi" width="620" height="713"></div></section>'''

# ---------------- HOME ----------------
home = f'''
<section class="hero">{media('A tutto schermo, 12 s in loop, al rallentatore: vento tra gli ulivi, terra rossa, polvere nella luce del tramonto', 'VIDEO', '#5a3a28', video='hero.mp4')}<div class="veil"></div>
<div class="copy"><div class="lab" style="margin-bottom:24px;color:var(--p)">Olio extravergine · Puglia · raccolta 2026</div>
<h1>L’olio che<br>ha un <em>nome.</em></h1>
<div class="sub"><p class="lead">Ulivi storti, terra rossa, sole che non perdona. Ne esce un olio verde e piccante, con un nome sopra.</p><a class="btn" href="bottega.html#ordina">Ordina l’annata 2026 →</a></div></div></section>
{marquee()}
<section class="split"><div class="txt"><div class="rv"><div class="lab" style="color:var(--p)">01 · La terra</div><h2 style="margin-top:24px">Qui la terra è rossa e dura.</h2></div>
<div class="rv"><p>Pietra sotto, sole sopra, vento di traverso. Gli ulivi crescono come possono: storti, piantati, testardi. L’olio prende da loro. Amaro quanto basta, piccante in gola.</p><a class="btn o" href="terra.html">Guarda dove nasce →</a></div></div>
{media('Ulivo secolare a tutta altezza, ombra netta sulla terra rossa, ore 13', bg='#6a4532')}</section>
<section class="sec year"><div class="big" aria-hidden="true">2026</div><div class="lab rv" style="color:var(--t);position:relative">02 · L’annata</div><h2 class="rv" style="margin-top:20px">Si raccoglie una volta l’anno. Il resto lo decide l’albero.</h2>
<div class="g3">{media('Reti stese sotto gli alberi all’alba', bg='#4f5a3a', cls='rv')}{media('L’olio nuovo che esce dal separatore, verde e torbido', 'VIDEO', '#55551f', video='frantoio.mp4', cls='rv')}{media('Bottiglie appena etichettate in fila sul tavolo di pietra', bg='#8b7140', cls='rv')}</div></section>
{product_cards()}
{band('Un olio, una persona.', 'Patrizia pota, raccoglie, porta le olive al frantoio e assaggia prima di imbottigliare. Se un’annata non la convince, non esce.', ('patrizia.html', 'Chi è Patrizia →'))}
'''
page('index.html', 'Olio Patrizia · L’olio che ha un nome', 'Olio extravergine di oliva dalla Puglia. Raccolta 2026: verde, amaro, piccante. Ordina la bottiglia, la latta o la confezione regalo.', home, over=True)

# ---------------- L'OLIO ----------------
olio = f'''
<section class="phero"><div class="txt"><div class="lab" style="color:var(--v)">L’olio · annata 2026</div><h1>Verde. Amaro. Piccante.</h1><p class="lead" style="max-width:520px">Extravergine di olive pugliesi, spremuto a freddo poche ore dopo la raccolta. Niente di aggiunto, niente di tolto.</p><div><a class="btn" href="bottega.html#ordina">Ordina · € [prezzo]</a></div></div>
{media('', img='bottiglia.jpg', alt='Bottiglia di Olio Patrizia, vetro trasparente e tappo di legno')}</section>
<section class="sec"><div class="two"><div class="rv"><div class="lab" style="color:var(--t)">Scheda</div><h2 style="margin-top:18px;color:var(--v)">Tutto quello che c’è dentro. Cioè olive.</h2></div>
<div class="spec rv"><div><span class="lab">Categoria</span><span>Olio extravergine di oliva</span></div><div><span class="lab">Origine</span><span>100% italiano</span></div><div><span class="lab">Cultivar</span><span>[da definire]</span></div><div><span class="lab">Raccolta</span><span>[mese] 2026</span></div><div><span class="lab">Estrazione</span><span>A freddo, entro [24 ore]</span></div><div><span class="lab">Acidità</span><span>[≤ 0,3 %]</span></div><div><span class="lab">Formati</span><span>500 ml · 3 litri</span></div></div></div></section>
<section class="sec" style="background:var(--c)"><div class="lab rv" style="color:var(--t)">Come si sente</div><h2 class="rv" style="margin-top:18px;color:var(--v);max-width:860px">Prima il naso, poi la bocca, poi la gola.</h2>
<div class="notes">
<div class="note rv"><img src="assets/img/ramo.svg" alt="" width="120" height="120"><h3>Al naso</h3><p>Erba appena tagliata, foglia di pomodoro, carciofo.</p></div>
<div class="note rv"><img src="assets/img/bicchiere-assaggio.svg" alt="" width="120" height="120"><h3>In bocca</h3><p>Amaro deciso, poi mandorla verde. Pieno, mai grasso.</p></div>
<div class="note rv"><img src="assets/img/bruschetta.svg" alt="" width="120" height="120"><h3>In gola</h3><p>Il pizzico che fa tossire. È il segno dell’olio nuovo.</p></div>
</div></section>
<section class="split rev"><div class="txt v"><div class="rv"><div class="lab" style="color:var(--p)">Come conservarlo</div><h2 style="margin-top:24px">Al buio, al fresco, e non per sempre.</h2></div>
<div class="rv"><p>Lontano dai fornelli e dalla finestra, con il tappo chiuso. L’olio nuovo dà il meglio nei primi mesi: aprilo, usalo, finiscilo entro l’anno.</p><a class="btn o" href="bottega.html#ordina">Ordina l’annata →</a></div></div>
{media('Bottiglia aperta su un tavolo di legno, luce di taglio dalla finestra', bg='#7a5a2e')}</section>
'''
page('olio.html', 'L’olio · Olio Patrizia', 'Olio extravergine di oliva pugliese, annata 2026: scheda, profumi, sapori e come conservarlo.', olio, active='olio.html')

# ---------------- LA TERRA ----------------
months = ['Gen', 'Feb', 'Mar', 'Apr', 'Mag', 'Giu', 'Lug', 'Ago', 'Set', 'Ott', 'Nov', 'Dic']
on = {1: 'on2', 2: 'on2', 4: 'on2', 9: 'on', 10: 'on', 11: 'on'}
cal = ''.join(f'<div class="{on.get(i, "")}">{m}</div>' for i, m in enumerate(months))
terra = f'''
<section class="phero"><div class="txt"><div class="lab" style="color:var(--v)">La terra · Puglia</div><h1>Pietra, sole e vento.</h1><p class="lead" style="max-width:520px">Una terra che non fa sconti a nessuno. Nemmeno agli ulivi.</p></div>
{media('Uliveto a perdita d’occhio, muretto a secco in primo piano, cielo bianco di caldo', 'VIDEO', '#6a4a32', video='terra.mp4')}</section>
{marquee()}
<section class="sec"><div class="steps">
<div class="step rv">{media('Terra rossa smossa, vista dall’alto', bg='#8f4d30')}<div class="n">01</div><h3>Terra rossa</h3><p>Ferro e argilla sopra la roccia calcarea. Trattiene poco, e gli alberi scavano a fondo per bere.</p></div>
<div class="step rv">{media('Muretto a secco, pietre messe a mano', bg='#a59a84')}<div class="n">02</div><h3>Pietra a secco</h3><p>Muretti tirati su a mano, senza cemento, pietra sopra pietra. Dividono i campi da secoli.</p></div>
<div class="step rv">{media('Tronco d’ulivo contorto, in controluce', bg='#5b5140')}<div class="n">03</div><h3>Ulivi storti</h3><p>Il vento li piega, il sole li secca. Crescono lenti e durano più di chiunque li pianti.</p></div>
<div class="step rv">{media('Paese bianco sulla collina, luce dura di mezzogiorno', bg='#b3a68c')}<div class="n">04</div><h3>Sole a picco</h3><p>Estati lunghe e asciutte. Le olive maturano piano e si caricano di amaro e di piccante.</p></div>
</div></section>
<section class="sec" style="background:var(--c)"><div class="lab rv" style="color:var(--t)">L’anno dell’ulivo</div><h2 class="rv" style="margin-top:18px;color:var(--v);max-width:900px">Dodici mesi per una raccolta.</h2>
<div class="cal rv" role="list">{cal}</div>
<p class="muted" style="margin-top:16px"><span style="color:var(--v)">■</span> potatura e cura degli alberi &nbsp; <span style="color:var(--t)">■</span> raccolta e frantoio · date indicative, da confermare</p></section>
<section class="split"><div class="txt"><div class="rv"><div class="lab" style="color:var(--p)">Il frantoio</div><h2 style="margin-top:24px">Dalla pianta alla bottiglia in un giorno.</h2></div>
<div class="rv"><p>Le olive raccolte la mattina arrivano al frantoio entro [24 ore]. Si lavano, si frangono, si spremono a freddo. L’olio esce verde e torbido.</p></div></div>
{media('Macine in funzione e olio che cola, primo piano', 'VIDEO', '#4a4428', video='frantoio.mp4')}</section>
'''
page('terra.html', 'La terra · Olio Patrizia', 'La Puglia dove nasce Olio Patrizia: terra rossa, pietra a secco, ulivi storti e sole a picco.', terra, active='terra.html')

# ---------------- PATRIZIA ----------------
patr = f'''
<section class="band" style="min-height:640px"><div class="txt"><div class="lab">Patrizia</div><h1 style="margin:22px 0;font-size:clamp(46px,7vw,110px)">Un olio, una persona.</h1><p class="lead">L’olio porta il suo nome perché ogni passaggio passa dalle sue mani.</p></div>
<div class="ill"><img src="assets/img/patrizia-assaggio-calce.svg" alt="Illustrazione: Patrizia assaggia pane e olio a occhi chiusi" width="620" height="713"></div></section>
<section class="sec"><div class="two"><div class="rv"><div class="lab" style="color:var(--t)">Chi è</div><h2 style="margin-top:18px;color:var(--v)">[Nome del paese], Puglia.</h2></div>
<div class="rv lead"><p>Patrizia [cognome] segue gli ulivi di [paese] da [anni]. Pota a febbraio, guarda il cielo a maggio, raccoglie quando le olive cambiano colore.</p><p>Al frantoio ci va di persona, e prima di imbottigliare assaggia. Se un’annata non la convince, non esce.</p><p class="muted" style="font-size:15px">[Da completare con la sua storia vera: quanti alberi, da quando, perché.]</p></div></div></section>
<section class="sec" style="padding-top:0"><div class="g3" style="margin-top:0">{media('Ritratto di Patrizia tra gli ulivi, luce naturale, di tre quarti', bg='#6b5a45', cls='rv')}{media('Le sue mani che sgranano un rametto di olive', 'VIDEO', '#5f6a2e', video='mani.mp4', cls='rv')}{media('Patrizia al frantoio con la cassetta di olive', bg='#4d5a3a', cls='rv')}</div></section>
<section class="sec" style="background:var(--c)"><div class="lab rv" style="color:var(--t)">Come lavora</div><h2 class="rv" style="margin-top:18px;color:var(--v)">Quattro passaggi, nessuna scorciatoia.</h2>
<div class="steps">
<div class="step rv"><div class="n">01</div><h3>La raccolta</h3><p>A [mese], quando le olive cambiano colore. Reti sotto gli alberi, ramo per ramo.</p></div>
<div class="step rv"><div class="n">02</div><h3>Il frantoio</h3><p>Entro [24 ore] dalla raccolta, a freddo. Niente attese, niente olive ammaccate.</p></div>
<div class="step rv"><div class="n">03</div><h3>L’assaggio</h3><p>Naso, bocca, gola. Se manca qualcosa, quell’olio non diventa Olio Patrizia.</p></div>
<div class="step rv"><div class="n">04</div><h3>La bottiglia</h3><p>Vetro chiaro, tappo di legno, l’annata sull’etichetta. E il suo nome.</p></div>
</div></section>
'''
page('patrizia.html', 'Patrizia · Olio Patrizia', 'Chi c’è dietro Olio Patrizia: la persona che segue gli ulivi, la raccolta e il frantoio.', patr, active='patrizia.html')

# ---------------- BOTTEGA ----------------
bott = f'''
<section class="phero" style="min-height:520px"><div class="txt"><div class="lab" style="color:var(--v)">Bottega · annata 2026</div><h1>Prendila finché c’è.</h1><p class="lead" style="max-width:520px">Una raccolta all’anno, bottiglie contate. Quando finisce, si aspetta la prossima.</p></div>
{media('Bottiglie e latte in fila su una mensola di pietra', bg='#8b7140')}</section>
{product_cards()}
<section class="sec" id="ordina"><div class="lab rv" style="color:var(--t)">Come ordinare</div><h2 class="rv" style="margin-top:18px;color:var(--v)">Scrivi, e la bottiglia parte.</h2>
<div class="order">
<div class="box rv"><h3>WhatsApp</h3><p>Scrivi cosa ti serve e dove spedire. Risposta in giornata con il totale e i dati per il bonifico.</p><a class="btn" href="https://wa.me/[numero]?text=Ciao%2C%20vorrei%20ordinare%20Olio%20Patrizia">Scrivi su WhatsApp</a></div>
<div class="box rv"><h3>Email</h3><p>Stessa cosa, per chi preferisce la posta. Per ordini grandi, regali aziendali e ristoranti.</p><a class="btn v" href="mailto:ciao@oliopatrizia.it?subject=Ordine%20Olio%20Patrizia">ciao@oliopatrizia.it</a></div>
</div></section>
<section class="sec faq" id="spedizioni" style="background:var(--c)"><div class="wrap"><div class="lab" style="color:var(--t)">Domande</div><h2 style="margin:18px 0 30px;color:var(--v)">Prima di ordinare.</h2>
<details><summary>Quanto ci mette ad arrivare?</summary><p>[2–3] giorni lavorativi in Italia dalla conferma del pagamento.</p></details>
<details><summary>Quanto costa la spedizione?</summary><p>€ [—] in Italia. Gratis sopra € [—].</p></details>
<details><summary>Spedite all’estero?</summary><p>[Sì, in Europa, con costi a parte / No, per ora solo in Italia.]</p></details>
<details><summary>Come arriva la bottiglia?</summary><p>In una scatola di cartone con protezioni, pensata per non rompersi. Se succede, si rimanda.</p></details>
<details><summary>Quanto dura l’olio?</summary><p>Il termine è sull’etichetta. Ma l’olio nuovo dà il meglio nei primi mesi: tienilo al buio e finiscilo entro l’anno.</p></details>
</div></section>
'''
page('bottega.html', 'Bottega · Olio Patrizia', 'Ordina Olio Patrizia: bottiglia da 500 ml, latta da 3 litri e confezione regalo. Spedizione in Italia.', bott, active='bottega.html')

# ---------------- 404 ----------------
e404 = '''<section class="phero" style="min-height:70vh;grid-template-columns:1fr"><div class="txt" style="justify-content:center"><div class="lab" style="color:var(--v)">Errore 404</div><h1>Pagina finita.</h1><p class="lead">Come l’olio dell’anno scorso. Torna alla bottega, quello nuovo c’è.</p><div><a class="btn" href="index.html">Torna alla home</a> <a class="btn o" style="color:var(--t)" href="bottega.html">Vai alla bottega</a></div></div></section>'''
page('404.html', 'Pagina non trovata · Olio Patrizia', 'Pagina non trovata.', e404)
print('ok')

"""Genera le pagine del sito Olio Patrizia in /sito. Uso: python3 sito/sorgenti/build.py

Stile: palette del brand, Unbounded (titoli), Space Grotesk (testi), illustrazioni a pastello
(assets/img/ill/*.svg, generate da brand/sorgenti/illustrazioni-pastello.py).
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)


def ill(name, alt='', calce=False, cls='ill', w=300):
    f = f'{name}-calce' if calce else name
    return f'<img class="{cls}" src="assets/img/ill/{f}.svg" alt="{alt}" width="{w}" height="{w}" loading="lazy">'


def media(cap='', kind='FOTO', video=None, img=None, alt='', cls=''):
    """Foto vera (img=), video (video= file in assets/video, img fa da copertina) o segnaposto con lo scatto da fare."""
    inner, label = '', ''
    if img:
        inner += f'<img src="assets/img/{img}" alt="{alt}" loading="lazy">'
    if video:
        inner += (f'<video autoplay muted loop playsinline preload="metadata" aria-hidden="true">'
                  f'<source src="assets/video/{video}" type="video/mp4"></video>')
    if not img:
        label = f' role="img" aria-label="{cap}"'
        inner += f'<div class="cap"><b>{kind}</b>{cap}</div>'
    has = ' has-img' if img else ''
    return f'<div class="media{has} {cls}"{label}>{inner}</div>'


ARROW = ('<svg class="arrow" viewBox="0 0 220 70" aria-hidden="true"><path d="M6 50 C40 10 120 4 150 30 '
         'C166 44 150 62 136 52 C124 42 150 22 206 30 M190 18 L208 30 L192 42" fill="none" stroke="currentColor" '
         'stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

NAV = [('olio.html', 'L’olio'), ('terra.html', 'La terra'), ('patrizia.html', 'Patrizia'), ('bottega.html', 'Bottega')]


def page(file, title, desc, body, active=None):
    links = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in NAV)
    html = f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/bottiglia.jpg">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="assets/img/icona-social.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/unb500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/sg300.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<a class="skip" href="#main">Vai al contenuto</a>
<header class="top"><div class="in">
<a class="logo" href="index.html" aria-label="Olio Patrizia, home"><img src="assets/img/logo-terracotta.svg" alt="Olio Patrizia evo" width="200" height="40"></a>
<nav aria-label="Principale"><ul>{links}</ul><a class="btn" href="bottega.html#ordina">Ordina</a></nav>
<button class="burger" aria-label="Menù" aria-expanded="false"><span></span><span></span><span></span></button>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot">
<div class="closing rv">Pane e olio.<br><em>Il resto viene dopo.</em></div>
<div class="cols">
<a href="index.html"><img src="assets/img/logo-calce.svg" alt="Olio Patrizia evo" width="200" height="40"></a>
<ul><li><a href="olio.html">L’olio</a></li><li><a href="terra.html">La terra</a></li><li><a href="patrizia.html">Patrizia</a></li><li><a href="bottega.html#ordina">Ordina</a></li><li><a href="bottega.html#spedizioni">Spedizioni</a></li><li><a href="https://instagram.com/[profilo]">Instagram</a></li><li><a href="mailto:ciao@oliopatrizia.it">ciao@oliopatrizia.it</a></li></ul>
</div>
<p class="legal">Olio Patrizia · Puglia · [P. IVA]</p>
</footer>
<script src="js/main.js" defer></script>
</body>
</html>
'''
    with open(os.path.join(SITE, file), 'w') as f:
        f.write(html)


def hero(lab, title, lead, cta, pic, doodle='rametto'):
    c = f'<div><a class="btn" href="{cta[0]}">{cta[1]}</a></div>' if cta else ''
    d = ill(doodle, cls='doodle') if doodle else ''
    return f'''<section class="hero"><div class="txt"><div class="lab" style="color:var(--t)">{lab}</div><h1>{title}</h1><p class="lead">{lead}</p>{c}</div>
<div class="pic">{pic}{d}</div></section>'''


def product_cards():
    return f'''<section class="band o" aria-label="Prodotti"><div class="cards">
<article class="card rv">{ill('bottiglia-olive')}<h3>La bottiglia</h3><p>500 ml, vetro chiaro e tappo di legno. Per la tavola di tutti i giorni.</p><a class="lnk" href="bottega.html#ordina">Ordina</a></article>
<article class="card rv">{ill('latta-rametto')}<h3>La latta</h3><p>3 litri, al riparo dalla luce. Per chi lo finisce in fretta.</p><a class="lnk" href="bottega.html#ordina">Ordina</a></article>
<article class="card rv">{ill('cassetta-olive')}<h3>Il regalo</h3><p>La bottiglia nella sua scatola. Per chi se lo merita.</p><a class="lnk" href="bottega.html#ordina">Ordina</a></article>
</div></section>'''


# ---------------- HOME ----------------
home = f'''
{hero('Olio extravergine · Puglia · raccolta 2026', 'L’olio che<br>ha un <em>nome.</em>',
      'Ulivi storti, terra rossa, sole che non perdona. Ne esce un olio verde e piccante, con un nome sopra.',
      ('bottega.html#ordina', 'Ordina l’annata 2026 →'),
      media(img='bottiglia.jpg', video='hero.mp4', alt='Bottiglia di Olio Patrizia su un muretto, con uliveti e un paese bianco sullo sfondo'))}
{product_cards()}
<section class="split">{media('Ulivo secolare a tutta altezza, ombra netta sulla terra rossa, ore 13')}
<div class="panel t"><div class="num">1</div><h2 class="rv">Qui la terra è rossa e dura.</h2><p class="rv">Pietra sotto, sole sopra, vento di traverso. Gli ulivi crescono come possono: storti, piantati, testardi. L’olio prende da loro.</p><a class="btn c" href="terra.html">Guarda dove nasce</a></div></section>
<section class="strip"><h2 class="rv">Dall’albero alla tavola.</h2>
<ul class="row">
<li class="rv">{ill('ulivo', 'Ulivo')}<span>L’ulivo</span></li>
<li class="rv">{ill('cassetta-olive', 'Cassetta di olive')}<span>La raccolta</span></li>
<li class="rv">{ill('bottiglia-olive', 'Bottiglia')}<span>La bottiglia</span></li>
<li class="rv">{ill('versa-sul-pane', 'Olio versato sul pane')}<span>Il filo d’olio</span></li>
<li class="rv">{ill('pane-e-olio', 'Pane e olio')}<span>Pane e olio</span></li>
</ul></section>
<section class="band v"><div class="duo"><div class="txt rv"><div class="big">Raccolta<br>2026</div>{ARROW}<h3>L’olio nuovo è arrivato.</h3><p>Verde, amaro, piccante in gola. Si raccoglie una volta l’anno: quando finisce, finisce.</p><div><a class="btn" href="bottega.html#ordina">Prendilo finché c’è</a></div></div>
{media(img='bottiglia-dettaglio.jpg', alt='Dettaglio dell’etichetta di Olio Patrizia', cls='sq rv')}</div></section>
<section class="band"><div class="duo"><div class="rv">{ill('patrizia', 'Illustrazione: Patrizia annusa un rametto di olive a occhi chiusi', w=400)}</div>
<div class="txt rv"><div class="lab" style="color:var(--t)">Patrizia</div><h2>Un olio,<br>una persona.</h2><p>Patrizia pota, raccoglie, porta le olive al frantoio e assaggia prima di imbottigliare. Se un’annata non la convince, non esce.</p><a class="lnk" href="patrizia.html">Chi è Patrizia →</a></div></div></section>
<section class="band p"><div class="duo"><div class="parcel rv">{ill('versa-sul-pane', calce=True, cls='')}<div class="w">olio Patrizia</div><div class="s">FOTO · la scatola di spedizione in cartone, stampa bianca</div></div>
<div class="txt rv"><h2>Arriva a casa, intero.</h2><p>Cartone spesso, bottiglie ferme, nessuna sorpresa. Si ordina con un messaggio, si paga con un bonifico.</p><div><a class="btn k" href="bottega.html#ordina">Come si ordina</a></div></div></div></section>
'''
page('index.html', 'Olio Patrizia · L’olio che ha un nome', 'Olio extravergine di oliva dalla Puglia. Raccolta 2026: verde, amaro, piccante. Ordina la bottiglia, la latta o la confezione regalo.', home)

# ---------------- L'OLIO ----------------
olio = f'''
{hero('L’olio · annata 2026', 'Verde. Amaro.<br><em>Piccante.</em>',
      'Extravergine di olive pugliesi, spremuto a freddo poche ore dopo la raccolta. Niente di aggiunto, niente di tolto.',
      ('bottega.html#ordina', 'Ordina · € [prezzo]'),
      media(img='bottiglia.jpg', alt='Bottiglia di Olio Patrizia, vetro trasparente e tappo di legno'), doodle='bottiglia-olive')}
<section class="band c"><div class="duo"><div class="txt rv"><div class="lab" style="color:var(--t)">Scheda</div><h2>Tutto quello che c’è dentro. Cioè olive.</h2></div>
<div class="spec rv"><div><span>Categoria</span><span>Olio extravergine di oliva</span></div><div><span>Origine</span><span>100% italiano</span></div><div><span>Cultivar</span><span>[da definire]</span></div><div><span>Raccolta</span><span>[mese] 2026</span></div><div><span>Estrazione</span><span>A freddo, entro [24 ore]</span></div><div><span>Acidità</span><span>[≤ 0,3 %]</span></div><div><span>Formati</span><span>500 ml · 3 litri</span></div></div></div></section>
<section class="band o"><div class="head center"><h2 class="rv">Prima il naso, poi la bocca, poi la gola.</h2></div>
<div class="cards">
<div class="card rv">{ill('rametto')}<h3>Al naso</h3><p>Erba appena tagliata, foglia di pomodoro, carciofo.</p></div>
<div class="card rv">{ill('pane-e-olio')}<h3>In bocca</h3><p>Amaro deciso, poi mandorla verde. Pieno, mai grasso.</p></div>
<div class="card rv">{ill('versa-sul-pane')}<h3>In gola</h3><p>Il pizzico che fa tossire. È il segno dell’olio nuovo.</p></div>
</div></section>
<section class="split photo-last"><div class="panel v"><div class="num">✓</div><h2 class="rv">Al buio, al fresco, e non per sempre.</h2><p class="rv">Lontano dai fornelli e dalla finestra, con il tappo chiuso. L’olio nuovo dà il meglio nei primi mesi: aprilo, usalo, finiscilo entro l’anno.</p><a class="btn" href="bottega.html#ordina">Ordina l’annata</a></div>
{media('Bottiglia aperta su un tavolo di legno, luce di taglio dalla finestra')}</section>
'''
page('olio.html', 'L’olio · Olio Patrizia', 'Olio extravergine di oliva pugliese, annata 2026: scheda, profumi, sapori e come conservarlo.', olio, active='olio.html')

# ---------------- LA TERRA ----------------
months = ['Gen', 'Feb', 'Mar', 'Apr', 'Mag', 'Giu', 'Lug', 'Ago', 'Set', 'Ott', 'Nov', 'Dic']
on = {1: 'on2', 2: 'on2', 4: 'on2', 9: 'on', 10: 'on', 11: 'on'}
cal = ''.join(f'<div class="{on.get(i, "")}">{m}</div>' for i, m in enumerate(months))
terra = f'''
{hero('La terra · Puglia', 'Pietra, sole<br>e <em>vento.</em>', 'Una terra che non fa sconti a nessuno. Nemmeno agli ulivi.', None,
      media('Uliveto a perdita d’occhio, muretto a secco in primo piano, cielo bianco di caldo', 'VIDEO', video='terra.mp4'), doodle='ulivo')}
<section class="band c"><div class="steps">
<div class="step rv">{media('Terra rossa smossa, vista dall’alto')}<div class="n">01</div><h3>Terra rossa</h3><p>Ferro e argilla sopra la roccia calcarea. Trattiene poco, e gli alberi scavano a fondo per bere.</p></div>
<div class="step rv">{media('Muretto a secco, pietre messe a mano')}<div class="n">02</div><h3>Pietra a secco</h3><p>Muretti tirati su a mano, senza cemento, pietra sopra pietra. Dividono i campi da secoli.</p></div>
<div class="step rv">{media('Tronco d’ulivo contorto, in controluce')}<div class="n">03</div><h3>Ulivi storti</h3><p>Il vento li piega, il sole li secca. Crescono lenti e durano più di chiunque li pianti.</p></div>
<div class="step rv">{media('Paese bianco sulla collina, luce dura di mezzogiorno')}<div class="n">04</div><h3>Sole a picco</h3><p>Estati lunghe e asciutte. Le olive maturano piano e si caricano di amaro e di piccante.</p></div>
</div></section>
<section class="band"><div class="head"><div class="lab" style="color:var(--t)">L’anno dell’ulivo</div><h2 class="rv">Dodici mesi per una raccolta.</h2></div>
<div class="cal rv" style="--w:var(--c)">{cal}</div>
<p class="legend"><i style="background:var(--v)"></i>potatura e cura degli alberi &nbsp; <i style="background:var(--t)"></i>raccolta e frantoio · date indicative, da confermare</p></section>
<section class="split"><div class="panel t">{ill('cassetta-olive', calce=True)}<h2 class="rv">Dalla pianta alla bottiglia in un giorno.</h2><p class="rv">Le olive raccolte la mattina arrivano al frantoio entro [24 ore]. Si lavano, si frangono, si spremono a freddo. L’olio esce verde e torbido.</p></div>
{media('Macine in funzione e olio che cola, primo piano', 'VIDEO', video='frantoio.mp4')}</section>
'''
page('terra.html', 'La terra · Olio Patrizia', 'La Puglia dove nasce Olio Patrizia: terra rossa, pietra a secco, ulivi storti e sole a picco.', terra, active='terra.html')

# ---------------- PATRIZIA ----------------
patr = f'''
<section class="band o"><div class="duo"><div class="txt"><div class="lab">Patrizia</div><h1>Un olio,<br>una persona.</h1><p class="lead">L’olio porta il suo nome perché ogni passaggio passa dalle sue mani.</p></div>
<div>{ill('patrizia', 'Illustrazione: Patrizia annusa un rametto di olive a occhi chiusi', w=400)}</div></div></section>
<section class="band"><div class="duo"><div class="txt rv"><div class="lab" style="color:var(--t)">Chi è</div><h2>[Nome del paese], Puglia.</h2></div>
<div class="txt rv"><p class="lead">Patrizia [cognome] segue gli ulivi di [paese] da [anni]. Pota a febbraio, guarda il cielo a maggio, raccoglie quando le olive cambiano colore.</p><p>Al frantoio ci va di persona, e prima di imbottigliare assaggia. Se un’annata non la convince, non esce.</p><p class="small muted">[Da completare con la sua storia vera: quanti alberi, da quando, perché.]</p></div></div></section>
<section class="band" style="padding-top:0"><div class="cards">{media('Ritratto di Patrizia tra gli ulivi, luce naturale, di tre quarti', cls='rv')}{media('Le sue mani che sgranano un rametto di olive', 'VIDEO', video='mani.mp4', cls='rv')}{media('Patrizia al frantoio con la cassetta di olive', cls='rv')}</div></section>
<section class="band c"><div class="head"><div class="lab" style="color:var(--t)">Come lavora</div><h2 class="rv">Quattro passaggi, nessuna scorciatoia.</h2></div>
<div class="steps">
<div class="step rv">{ill('cassetta-olive')}<div class="n">01</div><h3>La raccolta</h3><p>A [mese], quando le olive cambiano colore. Reti sotto gli alberi, ramo per ramo.</p></div>
<div class="step rv">{ill('ulivo')}<div class="n">02</div><h3>Il frantoio</h3><p>Entro [24 ore] dalla raccolta, a freddo. Niente attese, niente olive ammaccate.</p></div>
<div class="step rv">{ill('pane-e-olio')}<div class="n">03</div><h3>L’assaggio</h3><p>Naso, bocca, gola. Se manca qualcosa, quell’olio non diventa Olio Patrizia.</p></div>
<div class="step rv">{ill('bottiglia-olive')}<div class="n">04</div><h3>La bottiglia</h3><p>Vetro chiaro, tappo di legno, l’annata sull’etichetta. E il suo nome.</p></div>
</div></section>
'''
page('patrizia.html', 'Patrizia · Olio Patrizia', 'Chi c’è dietro Olio Patrizia: la persona che segue gli ulivi, la raccolta e il frantoio.', patr, active='patrizia.html')

# ---------------- BOTTEGA ----------------
bott = f'''
{hero('Bottega · annata 2026', 'Prendila<br>finché <em>c’è.</em>', 'Una raccolta all’anno, bottiglie contate. Quando finisce, si aspetta la prossima.', ('#ordina', 'Come si ordina ↓'),
      media('Bottiglie e latte in fila su una mensola di pietra'), doodle='cassetta-olive')}
<section class="band c" aria-label="Prodotti"><div class="prods">
<article class="prod rv">{media(img='bottiglia.jpg', alt='Bottiglia di Olio Patrizia su un muretto')}<div class="lab">Bottiglia</div><h3>Extravergine 500 ml</h3><p>Per la tavola. Vetro chiaro: vedi cosa compri.</p><div class="row"><span class="pr">€ [—]</span><a class="btn" href="#ordina">Ordina</a></div></article>
<article class="prod rv">{media('La latta su un gradino di pietra')}<div class="lab">Latta</div><h3>Extravergine 3 litri</h3><p>Per chi lo finisce in fretta.</p><div class="row"><span class="pr">€ [—]</span><a class="btn" href="#ordina">Ordina</a></div></article>
<article class="prod rv">{media('Scatola regalo aperta, bottiglia e carta velina con il pattern')}<div class="lab">Regalo</div><h3>Scatola con bottiglia</h3><p>Per chi se lo merita.</p><div class="row"><span class="pr">€ [—]</span><a class="btn" href="#ordina">Ordina</a></div></article>
</div></section>
<section class="band o" id="ordina"><div class="head"><h2 class="rv">Scrivi, e la bottiglia parte.</h2></div>
<div class="order">
<div class="box rv"><h3>WhatsApp</h3><p>Scrivi cosa ti serve e dove spedire. Risposta in giornata con il totale e i dati per il bonifico.</p><a class="btn" href="https://wa.me/[numero]?text=Ciao%2C%20vorrei%20ordinare%20Olio%20Patrizia">Scrivi su WhatsApp</a></div>
<div class="box rv"><h3>Email</h3><p>Stessa cosa, per chi preferisce la posta. Per ordini grandi, regali aziendali e ristoranti.</p><a class="btn v" href="mailto:ciao@oliopatrizia.it?subject=Ordine%20Olio%20Patrizia">ciao@oliopatrizia.it</a></div>
</div></section>
<section class="band" id="spedizioni"><div class="duo" style="align-items:start"><div class="txt"><div class="lab" style="color:var(--t)">Domande</div><h2>Prima di ordinare.</h2>{ill('versa-sul-pane', w=220)}</div>
<div class="faq">
<details><summary>Quanto ci mette ad arrivare?</summary><p>[2–3] giorni lavorativi in Italia dalla conferma del pagamento.</p></details>
<details><summary>Quanto costa la spedizione?</summary><p>€ [—] in Italia. Gratis sopra € [—].</p></details>
<details><summary>Spedite all’estero?</summary><p>[Sì, in Europa, con costi a parte / No, per ora solo in Italia.]</p></details>
<details><summary>Come arriva la bottiglia?</summary><p>In una scatola di cartone con protezioni, pensata per non rompersi. Se succede, si rimanda.</p></details>
<details><summary>Quanto dura l’olio?</summary><p>Il termine è sull’etichetta. Ma l’olio nuovo dà il meglio nei primi mesi: tienilo al buio e finiscilo entro l’anno.</p></details>
</div></div></section>
'''
page('bottega.html', 'Bottega · Olio Patrizia', 'Ordina Olio Patrizia: bottiglia da 500 ml, latta da 3 litri e confezione regalo. Spedizione in Italia.', bott, active='bottega.html')

# ---------------- 404 ----------------
e404 = hero('Errore 404', 'Pagina<br><em>finita.</em>', 'Come l’olio dell’anno scorso. Torna alla bottega: quello nuovo c’è.', ('bottega.html', 'Vai alla bottega'),
            f'<div style="max-width:380px;margin:0 auto">{ill("pane-e-olio", w=380)}</div>', doodle=None)
page('404.html', 'Pagina non trovata · Olio Patrizia', 'Pagina non trovata.', e404)
print('ok')

# Genera la prova della nuova landing in italiano e in inglese da un unico modello.
# Uso: python3 sorgenti/genera-prova.py  (dalla cartella sito)
import urllib.parse, html

WA = '393283994438'
SITE = 'https://spark-five-eosin.vercel.app'

# Prezzi: identici a quelli del sito attuale (totale con imballaggio e spedizione)
PREZZI = {
    'it': [(5, 95), (10, 170), (15, 245), (20, 310)],          # Italia
    'eu': [(10, 185), (15, 225), (20, 290), (30, 390)],         # Europa
}
PROMO = {('eu', 30)}   # dicitura già presente sul sito: "Promo Passaparola"

def eur(v, lang):
    s = f'{v:,.2f}'
    if lang == 'it':
        s = s.replace(',', 'X').replace('.', ',').replace('X', '.')
    if s.endswith(',00') or s.endswith('.00'):
        s = s[:-3]
    return s

def eur2(v, lang):  # sempre due decimali (prezzo al litro)
    s = f'{v:.2f}'
    return s.replace('.', ',') if lang == 'it' else s

ICONS = {
 'latta': '<rect pathLength="1" x="13" y="13" width="30" height="36" rx="3"/><path pathLength="1" d="M17 13V9.5h9V13"/><path pathLength="1" d="M31 13l3-5.5h6l2 5.5"/><path pathLength="1" d="M19 24h18v15H19z"/><path pathLength="1" d="M24.5 34.5c2-3.6 5-5.6 8-6.4-1 3.5-3.6 6-8 6.4z"/>',
 'conferma': '<path pathLength="1" d="M14 7.5h21.5l7 7V46a2.5 2.5 0 0 1-2.5 2.5H14A2.5 2.5 0 0 1 11.5 46V10A2.5 2.5 0 0 1 14 7.5z"/><path pathLength="1" d="M35.5 7.5v7h7"/><path pathLength="1" d="M18 19h11M18 25.5h17"/><path pathLength="1" d="M19.5 37.2l4.6 4.3 9.4-9.5"/>',
 'pacco': '<path pathLength="1" d="M28 7.5 46.5 16v22L28 47.5 9.5 38V16z"/><path pathLength="1" d="M9.5 16 28 25l18.5-9"/><path pathLength="1" d="M28 25v22.5"/><path pathLength="1" d="M18.8 11.8 37.2 20.6v7.6"/>',
 'oliva': '<path pathLength="1" d="M10 46C20 36 30 26 46 10"/><path pathLength="1" d="M24 32c-1-6 2-11 8-13 1 6-2 11-8 13z"/><path pathLength="1" d="M33 22c3-5 8-7 13-6-2 5-7 8-13 6z"/><ellipse pathLength="1" cx="18" cy="30" rx="5" ry="6.5" transform="rotate(-30 18 30)"/>',
 'goccia': '<path pathLength="1" d="M28 8c7 10 13 17 13 25a13 13 0 0 1-26 0c0-8 6-15 13-25z"/><path pathLength="1" d="M22 35c0 3 2.5 5.5 5.5 6"/>',
 'ombra': '<circle pathLength="1" cx="22" cy="22" r="7"/><path pathLength="1" d="M22 8v4M22 32v4M8 22h4M32 22h4M12 12l2.8 2.8M29.2 29.2 32 32M12 32l2.8-2.8M29.2 14.8 32 12"/><path pathLength="1" d="M10 46 46 10"/>',
 'foglia': '<path pathLength="1" d="M44 9C26 9 13 18 13 32c0 4 1.3 7.6 3.5 10.4"/><path pathLength="1" d="M44 9c3 24-2 38-15 38-4 0-7.5-1.4-10.4-3.6"/><path pathLength="1" d="M12 47c6-9 14-18 24-27"/>',
 'chat': '<rect pathLength="1" x="8" y="9" width="22" height="38" rx="4.5"/><path pathLength="1" d="M16 42.5h6"/><path pathLength="1" d="M27 18.5c0-3 2.4-5.4 5.4-5.4h11.2c3 0 5.4 2.4 5.4 5.4v6.6c0 3-2.4 5.4-5.4 5.4h-5.8l-5.3 4.4v-4.6c-3-.4-5.5-2.7-5.5-5.6z" fill="var(--bg,#fff)"/>',
}
def ico(name, cls='ico'):
    return (f'<svg class="{cls}" viewBox="0 0 56 56" aria-hidden="true" fill="none" stroke="currentColor" '
            f'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" filter="url(#mano)">{ICONS[name]}</svg>')

T = {
'it': dict(
  lang='it', file='prova-landing.html', other='prova-landing-en.html',
  title='Olio Patrizia · Olio extravergine pugliese in latta da 5 litri',
  desc='Olio extravergine di oliva da olive di agricoltura pugliese, in latta sigillata da 5 litri. Prezzi finiti con imballaggio protettivo e spedizione inclusi, in Italia e in Europa.',
  skip='Vai al contenuto', home='Olio Patrizia, inizio pagina', navlab='Principale', langlab='Lingua',
  nav=[('storia','La nostra storia'),('olio','Il nostro olio'),('acquista','Acquista'),('faq','FAQ')],
  buy='Acquista', open='Apri il menu',
  h1='La Puglia,<br><span>da versare.</span>',
  lead='Olio extravergine da olive di agricoltura pugliese. Il carattere della nostra terra, racchiuso in una latta da 5 litri.',
  cta1='Scopri i formati', cta2='Conosci Patrizia',
  heroalt='Una mano disegnata sorregge la latta di Olio Patrizia da 5 litri',
  band=[('oliva','Olive di agricoltura pugliese'),('goccia','Olio extravergine di oliva'),('pacco','Spedizione inclusa')],
  st_lab='La nostra storia', st_h='Una storia<br><span>di terra.</span>',
  st_p=['In Puglia gli ulivi fanno parte del paesaggio quanto il mare: file lunghe, tronchi contorti, terra rossa tra le radici e sole per gran parte dell’anno.',
        'Da quelle olive nasce il nostro olio. Patrizia è il volto che lo racconta, disegnato su ogni latta: gli occhi chiusi, le olive tra le mani, un attimo prima di sentirne il profumo.',
        'È un olio pensato per la tavola di tutti i giorni, quella mediterranea, dove un filo d’olio a crudo basta a dare sapore al pane, alle verdure, a un piatto semplice.'],
  st_alt='Illustrazione di Patrizia che, a occhi chiusi, tiene tra le mani una manciata di olive',
  emo='Il sapore delle<br>cose semplici.', emo_alt='La latta di Olio Patrizia sorretta da una mano tra i rami di un ulivo carico di olive',
  ol_lab='Il nostro olio', ol_h='Una latta,<br><span>cinque litri.</span>',
  ol_p='Un solo formato, pensato per la dispensa di casa. La latta sigillata protegge l’olio dalla luce e dall’aria fino all’apertura.',
  ol_alt='La latta di Olio Patrizia: etichetta crema con logo e illustrazione verdi, tappo verde e maniglia',
  feats=[('oliva','Provenienza','Olive di agricoltura pugliese.'),
         ('goccia','Categoria','Olio extravergine di oliva: ottenuto direttamente dalle olive, unicamente con procedimenti meccanici.'),
         ('latta','Formato','Latta sigillata da 5 litri.'),
         ('ombra','Conservazione','Al riparo dalla luce e da fonti di calore, ben chiusa dopo l’uso.'),
         ('pacco','Imballaggio','Protettivo per l’Italia, rinforzato per le spedizioni in Europa.'),
         ('foglia','100% vegetale','Un solo ingrediente, l’olio extravergine di oliva: adatto a un’alimentazione vegana.')],
  ac_lab='Acquista', ac_h='Porta la Puglia<br><span>a casa.</span>',
  ac_p='Prezzi finiti: imballaggio protettivo e spedizione sono già compresi. Si ordina con un messaggio su WhatsApp.',
  dest=[('it','Italia'),('eu','Europa')], destlab='Destinazione della spedizione',
  dest_in={'it':'in Italia','eu':'in Europa'}, dest_to={'it':'Italia','eu':'Europa'},
  tins=lambda n: f'{n} latt{"a" if n==1 else "e"} da 5 L', litres='litri', perl='al litro', shipinc='Spedizione inclusa',
  order='Ordina su WhatsApp', promo='Promo Passaparola',
  wamsg=lambda l,n,d,p: f'Ciao, vorrei ordinare {l} litri di Olio Patrizia ({n} latt{"a" if n==1 else "e"} da 5 L), spedizione {d}, totale {p} €.',
  ordlabel=lambda l,d,p: f'Ordina {l} litri, spedizione {d}, {p} euro, su WhatsApp',
  eu_note='Per l’Europa si parte da 10 litri.',
  co_lab='Come ordinare', co_h='Tre passaggi,<br><span>nessun carrello.</span>',
  steps=[('latta','Scegli il formato.','Indica quanti litri vuoi e dove spedirli.'),
         ('conferma','Conferma il tuo ordine.','Su WhatsApp ricevi il riepilogo con il totale e i dati per il pagamento.'),
         ('pacco','Ricevi Olio Patrizia a casa.','Le latte partono con imballaggio protettivo, rinforzato per l’Europa.')],
  co_cta='Scrivici su WhatsApp', wagen='Ciao, vorrei informazioni su Olio Patrizia.',
  faq_lab='Domande frequenti', faq_h='FAQ',
  faq=[('Da dove vengono le olive?','Da agricoltura pugliese: il nostro olio extravergine nasce da olive coltivate in Puglia.'),
       ('Come si conserva l’olio?','In un luogo fresco e asciutto, lontano dalla luce e da fonti di calore, con la latta ben chiusa dopo ogni utilizzo. La latta protegge già l’olio dalla luce.'),
       ('Quali formati sono disponibili?','Un solo formato: la latta sigillata da 5 litri. Si possono ordinare più latte insieme: da 5 a 20 litri per l’Italia, da 10 a 30 litri per l’Europa.'),
       ('Dove spedite e quanto costa la spedizione?','Spediamo in Italia e in Europa. Il costo della spedizione e dell’imballaggio è già compreso nel prezzo indicato: non ci sono costi aggiunti alla consegna.'),
       ('Come si paga?','Dopo il tuo messaggio su WhatsApp ricevi il riepilogo dell’ordine con il totale e i dati per il pagamento.'),
       ('Quali sono i valori nutrizionali?', None)],
  nu_cap='Valori medi per 100 ml',
  nu=[('Energia','3389 kJ / 824 kcal',''),('Grassi','92 g',''),('di cui saturi','14 g','sub'),('di cui monoinsaturi','69 g','sub'),
      ('di cui polinsaturi','9 g','sub'),('Carboidrati','0 g',''),('di cui zuccheri','0 g','sub'),('Proteine','0 g',''),('Sale','0 g','')],
  nu_ing=('Ingredienti','Olio extravergine di oliva'),
  ft_claim='Dalla terra di Puglia<br>alla vostra tavola.', ft_contact='Contatti', ft_info='Informazioni',
  ft_links=['Informazioni aziendali','Condizioni di vendita','Privacy'], ft_soon='in preparazione',
  sticky='Scopri i formati', credit='Designed by',
),
'en': dict(
  lang='en', file='prova-landing-en.html', other='prova-landing.html',
  title='Olio Patrizia · Apulian extra virgin olive oil in a 5 litre tin',
  desc='Extra virgin olive oil from olives of Apulian farming, in a sealed 5 litre tin. Final prices with protective packaging and shipping included, across Italy and Europe.',
  skip='Skip to content', home='Olio Patrizia, back to top', navlab='Main', langlab='Language',
  nav=[('storia','Our story'),('olio','Our oil'),('acquista','Shop'),('faq','FAQ')],
  buy='Shop', open='Open menu',
  h1='Apulia,<br><span>ready to pour.</span>',
  lead='Extra virgin olive oil from olives of Apulian farming. The character of our land, sealed in a 5 litre tin.',
  cta1='See the sizes', cta2='Meet Patrizia',
  heroalt='A drawn hand holding the 5 litre tin of Olio Patrizia',
  band=[('oliva','Olives of Apulian farming'),('goccia','Extra virgin olive oil'),('pacco','Shipping included')],
  st_lab='Our story', st_h='A story<br><span>of land.</span>',
  st_p=['In Apulia, olive trees are as much a part of the landscape as the sea: long rows, twisted trunks, red earth between the roots and sunshine for most of the year.',
        'Our oil comes from those olives. Patrizia is the face that tells its story, drawn on every tin: eyes closed, olives in her hands, a moment before taking in their scent.',
        'It is an oil made for the everyday Mediterranean table, where a drizzle of raw oil is enough to bring flavour to bread, vegetables, a simple dish.'],
  st_alt='Illustration of Patrizia, eyes closed, holding a handful of olives',
  emo='The taste of<br>simple things.', emo_alt='The Olio Patrizia tin held by a hand among the branches of an olive tree full of olives',
  ol_lab='Our oil', ol_h='One tin,<br><span>five litres.</span>',
  ol_p='One size only, made for your pantry. The sealed tin protects the oil from light and air until you open it.',
  ol_alt='The Olio Patrizia tin: cream label with green logo and illustration, green cap and handle',
  feats=[('oliva','Origin','Olives of Apulian farming.'),
         ('goccia','Category','Extra virgin olive oil: obtained directly from olives, solely by mechanical means.'),
         ('latta','Size','Sealed 5 litre tin.'),
         ('ombra','Storage','Keep away from light and heat, tightly closed after use.'),
         ('pacco','Packaging','Protective for Italy, reinforced for shipping across Europe.'),
         ('foglia','100% plant-based','A single ingredient, extra virgin olive oil: suitable for a vegan diet.')],
  ac_lab='Shop', ac_h='Bring Apulia<br><span>home.</span>',
  ac_p='Final prices: protective packaging and shipping are already included. You order with a WhatsApp message.',
  dest=[('it','Italy'),('eu','Europe')], destlab='Shipping destination',
  dest_in={'it':'to Italy','eu':'to Europe'}, dest_to={'it':'Italy','eu':'Europe'},
  tins=lambda n: f'{n} × 5 L tin{"" if n==1 else "s"}', litres='litres', perl='per litre', shipinc='Shipping included',
  order='Order on WhatsApp', promo='Word-of-mouth offer',
  wamsg=lambda l,n,d,p: f"Hello, I'd like to order {l} litres of Olio Patrizia ({n} × 5 L tin{'' if n==1 else 's'}), shipping {d}, total €{p}.",
  ordlabel=lambda l,d,p: f'Order {l} litres, shipping {d}, {p} euros, on WhatsApp',
  eu_note='Orders to Europe start from 10 litres.',
  co_lab='How to order', co_h='Three steps,<br><span>no cart.</span>',
  steps=[('latta','Choose your size.','Tell us how many litres you want and where to ship them.'),
         ('conferma','Confirm your order.','On WhatsApp you receive a summary with the total and payment details.'),
         ('pacco','Receive Olio Patrizia at home.','The tins ship in protective packaging, reinforced for Europe.')],
  co_cta='Message us on WhatsApp', wagen="Hello, I'd like some information about Olio Patrizia.",
  faq_lab='Frequently asked questions', faq_h='FAQ',
  faq=[('Where do the olives come from?','From Apulian farming: our extra virgin olive oil is made from olives grown in Apulia.'),
       ('How should I store the oil?','In a cool, dry place, away from light and heat, with the tin tightly closed after each use. The tin already protects the oil from light.'),
       ('Which sizes are available?','One size only: the sealed 5 litre tin. You can order several tins together: from 5 to 20 litres for Italy, from 10 to 30 litres for Europe.'),
       ('Where do you ship and how much does shipping cost?','We ship to Italy and Europe. Shipping and packaging are already included in the price shown: there are no extra costs on delivery.'),
       ('How do I pay?','After your WhatsApp message you receive an order summary with the total and payment details.'),
       ('What are the nutrition facts?', None)],
  nu_cap='Average values per 100 ml',
  nu=[('Energy','3389 kJ / 824 kcal',''),('Fat','92 g',''),('of which saturates','14 g','sub'),('of which mono-unsaturates','69 g','sub'),
      ('of which polyunsaturates','9 g','sub'),('Carbohydrate','0 g',''),('of which sugars','0 g','sub'),('Protein','0 g',''),('Salt','0 g','')],
  nu_ing=('Ingredients','Extra virgin olive oil'),
  ft_claim='From the land of Apulia<br>to your table.', ft_contact='Contact', ft_info='Information',
  ft_links=['Company information','Terms of sale','Privacy'], ft_soon='coming soon',
  sticky='See the sizes', credit='Designed by',
),
}

def wa(text):
    return f'https://wa.me/{WA}?text=' + urllib.parse.quote(text, safe='')

def page(t):
    L = t['lang']
    it_cur = ' aria-current="page"' if L == 'it' else ''
    en_cur = ' aria-current="page"' if L == 'en' else ''
    sw = (f'<div class="sw" role="group" aria-label="{t["langlab"]}"><a href="prova-landing.html" hreflang="it" lang="it"{it_cur}>ITA</a>'
          f'<a href="prova-landing-en.html" hreflang="en" lang="en"{en_cur}>ENG</a></div>')
    nav = ''.join(f'<li><a href="#{a}">{b}</a></li>' for a, b in t['nav'])
    band = ''.join(f'<li>{ico(i)}<span>{s}</span></li>' for i, s in t['band'])
    st = ''.join(f'<p>{p}</p>' for p in t['st_p'])
    feats = ''.join(f'<li>{ico(i)}<div><h3>{h}</h3><p>{p}</p></div></li>' for i, h, p in t['feats'])
    # listini
    tabs = ''
    lists = ''
    for i, (k, name) in enumerate(t['dest']):
        sel = 'true' if i == 0 else 'false'
        tabs += (f'<button type="button" role="tab" id="tab-{k}" aria-controls="lst-{k}" aria-selected="{sel}" '
                 f'tabindex="{0 if i==0 else -1}">{name}</button>')
        rows = ''
        for litri, tot in PREZZI[k]:
            n = litri // 5
            p = eur(tot, L)
            perl = eur2(tot / litri, L)
            msg = t['wamsg'](litri, n, t['dest_in'][k], p)
            promo = f'<span class="tag">{t["promo"]}</span>' if (k, litri) in PROMO else ''
            rows += (f'<li class="opt" data-totale="{tot}" data-litri="{litri}">'
                     f'<div class="q"><b>{litri}</b><span>{t["litres"]}</span></div>'
                     f'<div class="d"><p class="tins">{t["tins"](n)}{promo}</p><p class="inc">{t["shipinc"]}</p></div>'
                     f'<div class="pr"><p class="tot">{p} €</p><p class="perl"><span class="v">{perl}</span> € {t["perl"]}</p></div>'
                     f'<a class="btn" href="{html.escape(wa(msg))}" aria-label="{t["ordlabel"](litri, t["dest_in"][k], p)}">{t["order"]}</a></li>')
        note = f'<p class="note">{t["eu_note"]}</p>' if k == 'eu' else ''
        hid = '' if i == 0 else ' hidden'
        lists += f'<div class="lst" role="tabpanel" id="lst-{k}" aria-labelledby="tab-{k}" tabindex="0"{hid}><ul>{rows}</ul>{note}</div>'
    steps = ''.join(f'<li class="rv">{ico(i,"ico big")}<p class="n">0{j+1}</p><h3>{h}</h3><p>{p}</p></li>' for j, (i, h, p) in enumerate(t['steps']))
    nu = ''.join(f'<tr class="{c}"><th scope="row">{a}</th><td>{b}</td></tr>' for a, b, c in t['nu'])
    nu_table = (f'<table class="nutri"><caption>{t["nu_cap"]}</caption><tbody>{nu}'
                f'<tr class="ing"><th scope="row">{t["nu_ing"][0]}</th><td>{t["nu_ing"][1]}</td></tr></tbody></table>')
    faq = ''
    for q, a in t['faq']:
        body = f'<p>{a}</p>' if a else nu_table
        faq += f'<details><summary><span>{q}</span><i aria-hidden="true"></i></summary><div class="ans">{body}</div></details>'
    links = ''.join(f'<li><span class="soon">{x} <em>· {t["ft_soon"]}</em></span></li>' for x in t['ft_links'])
    wagen = html.escape(wa(t['wagen']))
    return f'''<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<meta name="robots" content="noindex">
<link rel="alternate" hreflang="it" href="{SITE}/prova-landing.html">
<link rel="alternate" hreflang="en" href="{SITE}/prova-landing-en.html">
<link rel="alternate" hreflang="x-default" href="{SITE}/prova-landing.html">
<meta property="og:type" content="website">
<meta property="og:locale" content="{"it_IT" if L=="it" else "en_GB"}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:image" content="{SITE}/assets/img/latta-mano.jpg">
<meta name="theme-color" content="#2F3B24">
<link rel="icon" href="assets/img/icona-verde.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/icona-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/unb600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/sg300.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/img/latta-mano-disegno.webp?v=6" as="image" type="image/webp">
<link rel="stylesheet" href="css/prova.css">
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="mano" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="1.4"/></filter></svg>

<header class="top"><div class="in">
  <a class="logo" href="{t["file"]}" aria-label="{t["home"]}"><img src="assets/img/logo-patrizia-latta.svg" alt="Patrizia" width="170" height="44"></a>
  <nav aria-label="{t["navlab"]}">
    <ul id="menu">{nav}<li class="m">{sw}</li></ul>
  </nav>
  <div class="act">{sw}<a class="btn sm" href="#acquista">{t["buy"]}</a>
  <button class="burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="{t["open"]}"><span></span><span></span></button></div>
</div></header>

<main id="main">

<section class="hero">
  <div class="txt">
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <div class="ctas"><a class="btn" href="#acquista">{t["cta1"]}<span class="ar" aria-hidden="true">→</span></a><a class="btn o" href="#storia">{t["cta2"]}</a></div>
  </div>
  <picture class="pic">
    <source srcset="assets/img/latta-mano-disegno.webp?v=6" type="image/webp">
    <img src="assets/img/latta-mano-disegno.png?v=6" alt="{t["heroalt"]}" width="900" height="1159" fetchpriority="high">
  </picture>
</section>

<ul class="band">{band}</ul>

<section class="story" id="storia">
  <figure class="ill"><img src="assets/img/ill/patrizia-mani-verde.svg" alt="{t["st_alt"]}" width="560" height="596" loading="lazy"></figure>
  <div class="txt rv">
    <p class="lab">{t["st_lab"]}</p>
    <h2>{t["st_h"]}</h2>
    {st}
  </div>
</section>

<section class="emo" aria-label="{t["emo"].replace("<br>"," ")}">
  <picture><source srcset="assets/img/latta-mano.webp" type="image/webp"><img src="assets/img/latta-mano.jpg" alt="{t["emo_alt"]}" width="1208" height="1302" loading="lazy"></picture>
  <p class="cap rv">{t["emo"]}</p>
</section>

<section class="oil" id="olio">
  <div class="photo rv"><picture><source srcset="assets/img/latta-studio.webp" type="image/webp"><img src="assets/img/latta-studio.jpg" alt="{t["ol_alt"]}" width="1448" height="1086" loading="lazy"></picture></div>
  <div class="txt">
    <div class="rv"><p class="lab">{t["ol_lab"]}</p><h2>{t["ol_h"]}</h2><p class="intro">{t["ol_p"]}</p></div>
    <ul class="feats rv">{feats}</ul>
  </div>
</section>

<section class="buy" id="acquista">
  <div class="head rv"><p class="lab">{t["ac_lab"]}</p><h2>{t["ac_h"]}</h2><p>{t["ac_p"]}</p></div>
  <div class="shop rv">
    <div class="seg" role="tablist" aria-label="{t["destlab"]}">{tabs}<span class="knob" aria-hidden="true"></span></div>
    {lists}
  </div>
</section>

<section class="how" id="ordina">
  <div class="head rv"><p class="lab">{t["co_lab"]}</p><h2>{t["co_h"]}</h2></div>
  <ol class="steps">{steps}</ol>
  <p class="howcta rv"><a class="btn o" href="{wagen}">{t["co_cta"]}</a></p>
</section>

<section class="faq" id="faq">
  <div class="head rv"><p class="lab">{t["faq_lab"]}</p><h2>{t["faq_h"]}</h2></div>
  <div class="acc rv">{faq}</div>
</section>

</main>

<footer class="foot">
  <p class="claim rv">{t["ft_claim"]}</p>
  <img class="biglogo" src="assets/img/logo-patrizia-latta-crema.svg" alt="Patrizia" width="1200" height="311" loading="lazy">
  <div class="cols">
    <div><p class="lab">{t["ft_contact"]}</p><ul><li><a href="https://wa.me/{WA}">WhatsApp · +39 328 399 4438</a></li></ul></div>
    <div><p class="lab">{t["ft_info"]}</p><ul>{links}</ul></div>
    <div><p class="lab">{t["langlab"]}</p>{sw}</div>
  </div>
  <p class="credit">{t["credit"]} <a href="https://gianmarcoantonaccidesigner.it" target="_blank" rel="noopener">Gianmarco Antonacci</a></p>
</footer>

<a class="sticky" href="#acquista" tabindex="-1" aria-hidden="true">{t["sticky"]}<span aria-hidden="true">→</span></a>

<script src="js/prova.js" defer></script>
</body>
</html>
'''

for k, t in T.items():
    open(t['file'], 'w', encoding='utf-8').write(page(t))
    print('scritto', t['file'])

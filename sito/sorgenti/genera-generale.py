# Prova generale: parte dal sito attuale (landing.html / en.html) e applica solo le modifiche richieste.
# NOTA: --live va eseguito una sola volta (landing.html/en.html diventano il risultato).
# Uso:  python3 genera-generale.py          -> scrive prova-generale.html / prova-generale-en.html
#       python3 genera-generale.py --live   -> sovrascrive landing.html / en.html (dopo conferma)
import html, re, sys, urllib.parse
from pathlib import Path

D = Path(__file__).resolve().parent.parent
LIVE = '--live' in sys.argv
WA = 'https://wa.me/393283994438'

T = {
'it': dict(
  src='landing.html', out='landing.html' if LIVE else 'prova-generale.html',
  other='en.html' if LIVE else 'prova-generale-en.html',
  ctas=('Scopri i Formati', 'Conosci Patrizia'), buy='Acquista',
  st_lab='La nostra storia', st_h='Una Storia <span>di Terra.</span>',
  st_p=['In Puglia gli ulivi fanno parte del paesaggio quanto il mare: file lunghe, tronchi contorti, terra rossa tra le radici e sole per gran parte dell’anno.',
        'Da quelle olive nasce il nostro olio. Patrizia è il volto che lo racconta, disegnato su ogni latta: gli occhi chiusi, le olive tra le mani, un attimo prima di sentirne il profumo.',
        'È un olio pensato per la tavola di tutti i giorni, quella mediterranea, dove un filo d’olio a crudo basta a dare sapore al pane, alle verdure, a un piatto semplice.'],
  seg=('Italia', 'Europa'), seglab='Destinazione della spedizione',
  faq_nav='FAQ', faq_lab='FAQ', faq_h='Domande <span>Frequenti.</span>',
  faq=[('Da dove vengono le olive?', 'Da agricoltura pugliese: il nostro olio extravergine nasce da olive coltivate in Puglia.'),
       ('Come si conserva l’olio?', 'In un luogo fresco e asciutto, lontano dalla luce e da fonti di calore, con la latta ben chiusa dopo ogni utilizzo. La latta protegge già l’olio dalla luce.'),
       ('Quali formati sono disponibili?', 'Un solo formato: la latta sigillata da 5 litri. Si possono ordinare più latte insieme: da 5 a 20 litri per l’Italia, da 10 a 30 litri per l’Europa.'),
       ('Dove spedite e quanto costa la spedizione?', 'Spediamo in Italia e in Europa. Il costo della spedizione e dell’imballaggio è già compreso nel prezzo indicato: non ci sono costi aggiunti alla consegna.'),
       ('Come si paga?', 'Dopo il tuo messaggio su WhatsApp ricevi il riepilogo dell’ordine con il totale e i dati per il pagamento.')],
),
'en': dict(
  src='en.html', out='en.html' if LIVE else 'prova-generale-en.html',
  other='landing.html' if LIVE else 'prova-generale.html',
  ctas=('See the Sizes', 'Meet Patrizia'), buy='Shop',
  st_lab='Our story', st_h='A Story <span>of Land.</span>',
  st_p=['In Apulia, olive trees are as much a part of the landscape as the sea: long rows, twisted trunks, red earth between the roots and sunshine for most of the year.',
        'Our oil comes from those olives. Patrizia is the face that tells its story, drawn on every tin: eyes closed, olives in her hands, a moment before taking in their scent.',
        'It is an oil made for the everyday Mediterranean table, where a drizzle of raw oil is all it takes to bring flavour to bread, vegetables, a simple dish.'],
  seg=('Italy', 'Europe'), seglab='Shipping destination',
  faq_nav='FAQ', faq_lab='FAQ', faq_h='Frequently <span>Asked Questions.</span>',
  faq=[('Where do the olives come from?', 'From Apulian farming: our extra virgin olive oil is made from olives grown in Apulia.'),
       ('How should I store the oil?', 'In a cool, dry place, away from light and heat, with the tin tightly closed after each use. The tin already protects the oil from light.'),
       ('Which sizes are available?', 'One size only: the sealed 5 litre tin. You can order several tins together: from 5 to 20 litres for Italy, from 10 to 30 litres for Europe.'),
       ('Where do you ship and how much does shipping cost?', 'We ship to Italy and Europe. Shipping and packaging are already included in the price shown: there are no extra costs on delivery.'),
       ('How do I pay?', 'After your WhatsApp message you receive an order summary with the total and payment details.')],
),
}

def sub1(s, pat, rep, flags=re.S):
    n = len(re.findall(pat, s, flags))
    assert n == 1, (pat, n)
    return re.sub(pat, rep if callable(rep) else (lambda m: rep), s, count=1, flags=flags)

for k, t in T.items():
    s = (D / t['src']).read_text(encoding='utf-8')
    if not LIVE:
        s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)

    # 1. CTA dell'apertura
    s = sub1(s, r'<div class="ctas">.*?</div>',
             f'<div class="ctas">\n      <a class="btn" href="#prezzi">{t["ctas"][0]}</a>\n      <a class="btn o" href="#patrizia">{t["ctas"][1]}</a>\n    </div>')

    # 2. "Acquista" nella barra in alto
    s = sub1(s, r'(</ul>\s*<a class="btn" href="#prezzi">)[^<]*(</a>)', lambda m: m.group(1) + t['buy'] + m.group(2))

    # 3. Nuova storia di Patrizia (stessa sezione e stessa illustrazione)
    st = ''.join(f'\n      <p>{p}</p>' for p in t['st_p'])
    s = sub1(s, r'(<section class="band v" id="patrizia">.*?<div class="txt rv">).*?(\n    </div>\n  </div>\n</section>)',
             lambda m: m.group(1) + f'\n      <p class="lab">{t["st_lab"]}</p>\n      <h2>{t["st_h"]}</h2>{st}' + m.group(2))

    # 4. Prezzi: sezione verde, selettore Italia/Europa, card invariate
    s = sub1(s, r'<section class="band" id="prezzi">', '<section class="band pz" id="prezzi">')
    seg = (f'<div class="seg" role="tablist" aria-label="{t["seglab"]}">'
           f'<button type="button" role="tab" id="tab-it" aria-controls="pc-it" aria-selected="true">{t["seg"][0]}</button>'
           f'<button type="button" role="tab" id="tab-eu" aria-controls="pc-eu" aria-selected="false" tabindex="-1">{t["seg"][1]}</button>'
           f'<span class="knob" aria-hidden="true"></span></div>')
    s = sub1(s, r'<div class="prices">', f'<div class="segw rv">{seg}</div>\n  <div class="prices tabbed">')
    s = s.replace('<div class="pcard rv"><h3>', '<div class="pcard rv" role="tabpanel" id="pc-it" aria-labelledby="tab-it"><h3>', 1)
    s = s.replace('<div class="pcard rv"><h3>', '<div class="pcard rv" role="tabpanel" id="pc-eu" aria-labelledby="tab-eu" hidden><h3>', 1)
    assert 'id="pc-eu"' in s

    # 5. FAQ dopo "Come ordinare", voce nel menu
    items = ''.join(f'<details><summary><span>{q}</span><i aria-hidden="true"></i></summary><div class="ans"><p>{a}</p></div></details>' for q, a in t['faq'])
    faq = (f'\n<section class="band" id="faq">\n  <div class="head rv">\n    <p class="lab">{t["faq_lab"]}</p>\n    <h2>{t["faq_h"]}</h2>\n  </div>\n'
           f'  <div class="acc rv">{items}</div>\n</section>\n')
    s = sub1(s, r'\n</main>', faq + '\n</main>')
    s = sub1(s, r'(<li><a href="#ordina">[^<]*</a></li>)', lambda m: m.group(1) + f'<li><a href="#faq">{t["faq_nav"]}</a></li>')

    # 6. Footer verde editoriale (come la prima prova, senza colonna lingua: resta il FAB)
    F = dict(it=('Dalla terra di Puglia<br>alla vostra tavola.', 'Contatti', 'Informazioni',
                 ['Informazioni aziendali', 'Condizioni di vendita', 'Privacy'], 'in preparazione'),
             en=('From the land of Apulia<br>to your table.', 'Contact', 'Information',
                 ['Company information', 'Terms of sale', 'Privacy'], 'coming soon'))[k]
    soon = ''.join(f'<li><span class="soon">{x} <em>· {F[4]}</em></span></li>' for x in F[3])
    foot = (f'<footer class="foot fv">\n  <p class="claim rv">{F[0]}</p>\n'
            f'  <img class="biglogo" src="assets/img/logo-patrizia-latta-crema.svg" alt="Patrizia" width="1200" height="311" loading="lazy">\n'
            f'  <div class="fcols">\n    <div><p class="lab">{F[1]}</p><ul><li><a href="{WA}">WhatsApp · +39 328 399 4438</a></li></ul></div>\n'
            f'    <div><p class="lab">{F[2]}</p><ul>{soon}</ul></div>\n  </div>\n'
            f'  <p class="credit">Designed by <a href="https://gianmarcoantonaccidesigner.it" target="_blank" rel="noopener">Gianmarco Antonacci</a></p>\n</footer>')
    s = sub1(s, r'<footer class="foot">.*?</footer>', foot)

    # 7. Latta "169 Fl Oz" e logo con le "a" a goccia
    # 8. Nuove immagini fornite (latta in mano, latta in studio, latta tra le olive)
    s = s.replace('latta-mano-disegno.webp?v=6', 'latta-mano-disegno-v2.webp').replace('latta-mano-disegno.png?v=6', 'latta-mano-disegno-v2.png')
    s = s.replace('width="900" height="1159"', 'width="1015" height="1309"')
    for nome in ('latta-studio', 'latta-olive'):
        s = sub1(s, r'<img src="assets/img/' + nome + r'\.jpg"([^>]*)>',
                 lambda m, n=nome: f'<picture><source srcset="assets/img/{n}-v2.webp" type="image/webp"><img src="assets/img/{n}-v2.jpg"{m.group(1)}></picture>')
    s = s.replace('content="assets/img/latta-mano.jpg"', 'content="assets/img/latta-studio-v2.jpg"')
    # logo: lo stesso della latta (logo-patrizia-latta*.svg), in alto e nel footer

    # FAB lingua tra le pagine di prova; script del selettore
    if not LIVE:
        s = s.replace('href="landing.html" lang="it"', f'href="{"prova-generale.html"}" lang="it"')
        s = s.replace('href="en.html" lang="en"', f'href="{"prova-generale-en.html"}" lang="en"')
    s = sub1(s, r'<script src="js/landing-anim.js" defer></script>', '<script src="js/landing-anim.js" defer></script>\n<script src="js/prezzi.js" defer></script>')
    (D / t['out']).write_text(s, encoding='utf-8')
    print('scritto', t['out'])

"""Etichette Olio Patrizia nello stile a pastello: tre proposte, piatte e sulla bottiglia.
Uso: python3 brand/sorgenti/etichetta-pastello.py  -> brand/etichetta/*.svg e etichette.html (da renderizzare)
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
BR = os.path.dirname(HERE)
OUT = os.path.join(BR, 'etichetta'); os.makedirs(OUT, exist_ok=True)
ILL = os.path.join(BR, '..', 'sito', 'assets', 'img', 'ill')
T, V, O, C, P, K = '#9C4A2C', '#2F3B24', '#B08A2E', '#F3EEE3', '#D9CFBD', '#1C1C17'
LW, LH = 700, 1330                       # etichetta 70 x 133 mm (1 unità = 0,1 mm)

logo_src = open(os.path.join(BR, 'logo', 'logo-terracotta.svg')).read()
LOGO_VB = tuple(float(v) for v in re.search(r'viewBox="([^"]+)"', logo_src).group(1).split())
LOGO_PATHS = re.findall(r'<path [^>]*?/>|<path [^>]*?></path>', logo_src)

def logo(x, y, w, fg, rot=False, evo_gap=0):
    s = w / LOGO_VB[2]
    body = ''.join(LOGO_PATHS).replace('#9C4A2C', fg)
    if evo_gap:   # più respiro tra "Patrizia" ed "evo"
        body = body.replace('translate(4241.4,250.9)', f'translate(4241.4,{250.9 + evo_gap})')
    if rot:   # verticale, si legge dall'alto in basso
        return (f'<g transform="translate({x} {y}) rotate(90) scale({s:.5f}) '
                f'translate({-LOGO_VB[0]} {-LOGO_VB[1] - LOGO_VB[3]})">{body}</g>')
    return f'<g transform="translate({x} {y}) scale({s:.5f}) translate({-LOGO_VB[0]} {-LOGO_VB[1]})">{body}</g>'

def ill(name, x, y, w, calce=False, uid='', col=None):
    src = open(os.path.join(ILL, f'{name}{"-calce" if calce else ""}.svg')).read()
    if col:
        src = src.replace('#1C1C17', col)
    vb = re.search(r'viewBox="([^"]+)"', src).group(1)
    vw, vh = [float(v) for v in vb.split()[2:]]
    inner = re.search(r'<svg[^>]*>(.*)</svg>', src, re.S).group(1)
    m = re.search(r'filter id="([^"]+)"', inner)
    if m:
        inner = inner.replace(m.group(1), m.group(1) + uid)
    return f'<svg x="{x}" y="{y}" width="{w}" height="{w*vh/vw:.1f}" viewBox="{vb}" overflow="visible">{inner}</svg>'

from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FONTDIR = os.path.join(BR, '..', 'sito', 'assets', 'fonts')
_F = {}
def _font(w):
    path = {300: 'sg300.woff2', 400: 'sg400.woff2', 500: 'sg500.woff2', 'U300': 'unb300.woff2', 'U400': 'unb400.woff2', 'U600': 'unb600.woff2', 'E': '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'}[w]
    if w not in _F:
        f = TTFont(path if path.startswith('/') else os.path.join(FONTDIR, path))
        _F[w] = (f, f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm, f['hmtx'])
    return _F[w]

def txt(t, x, y, size, fill, w=400, ls=0, anchor='start'):
    """Testo convertito in tracciati (Space Grotesk; il segno ℮ da DejaVu Sans): pronto per la stampa."""
    runs, width = [], 0
    for ch in t:
        f, gs, cmap, upm, hmtx = _font('E' if ch == '℮' else w)
        g = cmap.get(ord(ch))
        if g is None:
            continue
        k = size / upm
        runs.append((gs, g, width, k))
        width += hmtx[g][0] * k + ls
    width -= ls if runs else 0
    x0 = x - (width if anchor == 'end' else width / 2 if anchor == 'middle' else 0)
    d = ''
    for gs, g, off, k in runs:
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x0 + off, y)))
        d += pen.getCommands()
    return f'<path d="{d}" fill="{fill}"/>'

E = '℮'

ARROW = ('<path d="M6 50 C40 10 120 4 150 30 C166 44 150 62 136 52 C124 42 150 22 206 30 M190 18 L208 30 L192 42" '
         'fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')

def label_a(uid='a', pat_y=725):
    """A · Classica: logo verticale, testi a destra, Patrizia con la base allineata al logo.
    Il fondo resta libero per la quantità (500 ml ℮), che viene aggiunta in stampa."""
    g = f'<rect width="{LW}" height="{LH}" fill="{C}"/>'
    g += logo(46, 70, 1060, T, rot=True)
    g += ill('patrizia', 262, pat_y, 420, uid=uid + 'p')
    return g

def olive_lines(cx, cy, rx, ry, deg, col, n=7, sw=7):
    """Oliva astratta: contorni curvi concentrici, aperti e sfalsati, con la forma dell'oliva del logo."""
    import math
    a = math.radians(deg); out = ''
    for i in range(n):
        f = 1 - i * 0.135
        ox, oy = i * 4.5, -i * 7          # il centro sale un poco: le linee si addensano in basso
        start = 200 + i * 47; span = 290 - (i % 3) * 25
        pts = []
        for j in range(0, 97):
            t = math.radians(start + span * j / 96)
            x = rx * f * math.cos(t) * (1 + 0.08 * math.sin(t)); y = ry * f * math.sin(t)
            pts.append((cx + ox + x * math.cos(a) - y * math.sin(a), cy + oy + x * math.sin(a) + y * math.cos(a)))
        out += '<path d="M' + ' L'.join(f'{px:.1f} {py:.1f}' for px, py in pts) + f'" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>'
    return out

def label_a_full(uid='af', base=1125.7):
    """A completa: logo verticale verde oliva, denominazione di vendita e origine a destra (Reg. UE 2022/2104,
    L. 9/2013: origine nel campo visivo principale, x-height >= 1,2 mm), in basso Patrizia con le olive nelle mani unite,
    base allineata al logo. Quantità nominale da aggiungere in stampa nello stesso campo visivo della denominazione."""
    g = f'<rect width="{LW}" height="{LH}" fill="{C}"/>'
    g += logo(64, 70, 1060, V, rot=True, evo_gap=90)
    # testi nello stesso font del logo (Unbounded) in semibold; denominazione completa: il logo non dice più "olio"
    for i, l in enumerate(['OLIO', 'EXTRA', 'VERGINE', 'DI OLIVA']):
        g += txt(l, 330, 122 + i * 58, 42, V, 'U600', 1)
    g += f'<line x1="330" y1="358" x2="640" y2="358" stroke="{V}" stroke-width="3"/>'
    g += txt('100% ITALIANO', 330, 410, 30, V, 'U600', 1)
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', open(os.path.join(ILL, 'patrizia-mani.svg')).read()).group(1).split()]
    w = 356; k = w / vb[2]
    g += ill('patrizia-mani', 310, base - (vb[3] - 4) * k, w, uid=uid + 'p', col=V)   # base del disegno = base del logo
    return g

HW, HH = 1330, 700                       # versione orizzontale: 133 x 70 mm

def label_h(uid='h', base=620):
    """Orizzontale: logo in alto a sinistra, denominazione e origine in basso a sinistra,
    Patrizia a destra. Le basi di testo e illustrazione stanno sulla stessa linea."""
    g = f'<rect width="{HW}" height="{HH}" fill="{C}"/>'
    g += logo(70, 74, 720, V, evo_gap=90)
    g += txt('OLIO EXTRA VERGINE DI OLIVA', 70, 538, 34, V, 'U600', 1)
    g += txt('100% ITALIANO', 70, base, 30, V, 'U600', 1)
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', open(os.path.join(ILL, 'patrizia-mani.svg')).read()).group(1).split()]
    top = 92.3                                     # cima della P di Patrizia: la testa parte da qui
    k = (base - top) / (vb[3] - 8); w = vb[2] * k
    g += ill('patrizia-mani', HW - 50 - w, top - 4 * k, w, uid=uid + 'p', col=V)
    return g

def label_b(uid='b'):
    """B · Patrizia: calce, logo orizzontale in alto, Patrizia grande al centro, fascia ocra in basso."""
    g = f'<rect width="{LW}" height="{LH}" fill="{C}"/>'
    g += logo(60, 80, 580, T)
    g += txt('OLIO EXTRA VERGINE DI OLIVA', 350, 290, 30, K, 500, 3, 'middle')
    g += txt('100% italiano', 350, 336, 30, K, 300, 0, 'middle')
    g += ill('patrizia', 110, 400, 480, uid=uid + 'p')
    g += txt('raccolta 2026', 120, 440, 30, T, 500)
    g += f'<g transform="translate(150 462) rotate(52) scale(.55)">{ARROW.format(c=K)}</g>'
    g += f'<rect y="1150" width="{LW}" height="{LH-1150}" fill="{O}"/>'
    g += txt('olio nuovo · Puglia', 60, 1252, 32, K, 500, 1)
    g += txt(f'500 ml {E}', 640, 1252, 32, K, 500, 1, 'end')
    return g

def label_c(uid='c'):
    """C · Ocra: etichetta piena color ocra, ulivo storto a pastello, logo in inchiostro."""
    g = f'<rect width="{LW}" height="{LH}" fill="{O}"/>'
    g += logo(60, 80, 580, K)
    g += f'<line x1="60" y1="270" x2="640" y2="270" stroke="{K}" stroke-width="3"/>'
    g += txt('OLIO EXTRA VERGINE DI OLIVA', 60, 326, 30, K, 500, 3)
    g += txt('100% italiano · raccolta 2026', 60, 372, 30, K, 300)
    g += ill('ulivo', 80, 400, 560, uid=uid + 'u')
    g += ill('bottiglia-olive', 420, 900, 200, uid=uid + 'b') if False else ''
    g += f'<line x1="60" y1="1200" x2="640" y2="1200" stroke="{K}" stroke-width="3"/>'
    g += txt('Olio pugliese · raccolta 2026', 60, 1262, 28, K, 300)
    g += txt(f'500 ml {E}', 640, 1262, 30, K, 500, 1, 'end')
    return g


def barcode(x, y, w, h, fg):
    import random
    rnd = random.Random(7); bars = ''; cx = x
    while cx < x + w - 4:
        bw = rnd.choice([3, 3, 5, 7]); 
        bars += f'<rect x="{cx}" y="{y}" width="{bw}" height="{h}" fill="{fg}"/>'
        cx += bw + rnd.choice([3, 4, 6])
    return f'<rect x="{x-14}" y="{y-12}" width="{w+28}" height="{h+60}" fill="#fff"/>' + bars + txt('8 000000 000000', x + w/2, y + h + 34, 21, fg, 400, 0, 'middle')

def label_back(uid='r'):
    """Retro dell'etichetta A. Testi a 25 unità (2,5 mm): x-height oltre 1,2 mm come chiede il Reg. UE 1169/2011."""
    g = f'<rect width="{LW}" height="{LH}" fill="{C}"/>'
    g += logo(60, 64, 330, T)
    story = [('Raccolta 2026.', 500), ('Olive raccolte a [mese]', 300), ('e spremute a freddo', 300), ('in giornata.', 300), ('Senti l’erba e il carciofo?', 300), ('È l’olio nuovo.', 300)]
    for i, (l, w) in enumerate(story):
        g += txt(l, 60, 200 + i * 35, 30, K, w)
    g += ill('rametto', 470, 130, 180, uid=uid + 'v')
    g += f'<line x1="60" y1="414" x2="640" y2="414" stroke="{T}" stroke-width="3"/>'
    legal = [('OLIO EXTRA VERGINE DI OLIVA', 500), ('Olio d’oliva di categoria superiore ottenuto', 300),
             ('direttamente dalle olive e unicamente', 300), ('mediante procedimenti meccanici.', 300),
             ('100% italiano. Campagna di raccolta 2026/2027.', 300), ('Conservare in luogo fresco, al riparo', 300),
             ('dalla luce e da fonti di calore.', 300)]
    for i, (l, w) in enumerate(legal):
        g += txt(l, 60, 456 + i * 32, 25, K, w)
    # nutrition table
    y0 = 690
    rows = [('Valori nutrizionali medi', 'per 100 ml', 500), ('Energia', '3378 kJ / 822 kcal', 300), ('Grassi', '91 g', 300),
            ('di cui acidi grassi saturi', '13 g', 300), ('Carboidrati', '0 g', 300), ('di cui zuccheri', '0 g', 300),
            ('Proteine', '0 g', 300), ('Sale', '0 g', 300)]
    g += f'<rect x="60" y="{y0}" width="580" height="{len(rows)*32+14}" fill="none" stroke="{K}" stroke-width="2"/>'
    for i, (a, b, w) in enumerate(rows):
        yy = y0 + 32 + i * 32
        ind = 24 if a.startswith('di cui') else 0
        g += txt(a, 76 + ind, yy, 25, K, w) + txt(b, 624, yy, 25, K, w, 0, 'end')
        if i in (0,):
            g += f'<line x1="60" y1="{yy+10}" x2="640" y2="{yy+10}" stroke="{K}" stroke-width="2"/>'
    y1 = y0 + len(rows) * 32 + 50
    for i, l in enumerate(['Prodotto e imbottigliato da [ragione sociale],', '[indirizzo], [CAP] [comune] ([prov.])',
                           'Da consumarsi preferibilmente entro:', '[gg/mm/aaaa] · Lotto [L26-001]']):
        g += txt(l, 60, y1 + i * 32, 25, K, 300)
    # bottom: barcode + recycling
    g += barcode(74, 1170, 180, 78, K)
    for i, l in enumerate(['Bottiglia GL 70 · Raccolta vetro', 'Tappo [materiale] · Raccolta [—]', 'Etichetta PAP 22 · Raccolta carta', 'Verifica le disposizioni del tuo Comune.']):
        g += txt(l, 640, 1180 + i * 26, 19, K, 300, 0, 'end')
    g += txt('oliopatrizia.it', 640, 1300, 28, T, 500, 1, 'end')
    return g

LABELS = [('a-classica', 'A · Classica', label_a), ('b-patrizia', 'B · Patrizia', label_b), ('c-ocra', 'C · Ocra', label_c)]

BOT = 'M112 92 L168 92 L168 150 Q168 168 186 182 Q222 208 222 262 L222 612 Q222 630 204 630 L76 630 Q58 630 58 612 L58 262 Q58 208 94 182 Q112 168 112 150 Z'
def bottle(label, uid, w=300):
    lw = 156; lh = lw * LH / LW
    return f'''<svg viewBox="0 0 280 650" width="{w}" xmlns="http://www.w3.org/2000/svg"><defs>
<linearGradient id="oil{uid}" x1="0" x2="1"><stop offset="0" stop-color="#8E7413"/><stop offset=".45" stop-color="#C9A21E"/><stop offset="1" stop-color="#806810"/></linearGradient>
<linearGradient id="gl{uid}" x1="0" x2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".28"/><stop offset=".5" stop-color="#FFFFFF" stop-opacity=".04"/><stop offset="1" stop-color="#FFFFFF" stop-opacity=".22"/></linearGradient>
<linearGradient id="sh{uid}" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".16"/><stop offset=".2" stop-color="#000" stop-opacity="0"/><stop offset=".8" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".2"/></linearGradient>
<clipPath id="bc{uid}"><path d="{BOT}"/></clipPath></defs>
<path d="{BOT}" fill="#EEEAE0"/><g clip-path="url(#bc{uid})"><path d="M40 176 Q140 170 240 176 L240 650 L40 650 Z" fill="url(#oil{uid})"/></g>
<path d="{BOT}" fill="url(#gl{uid})" stroke="#BDB49E" stroke-width="1.5"/><rect x="74" y="230" width="8" height="40" rx="4" fill="#fff" opacity=".35"/>
<rect x="116" y="92" width="48" height="24" fill="#D9C29A"/><path d="M104 40 Q104 22 122 22 L158 22 Q176 22 176 40 L176 96 L104 96 Z" fill="#C79E6C"/><path d="M104 84 L176 84" stroke="#B48A5A" stroke-width="2"/>
<svg x="62" y="{612-lh-8:.1f}" width="{lw}" height="{lh:.1f}" viewBox="0 0 {LW} {LH}">{label}</svg>
<rect x="62" y="{612-lh-8:.1f}" width="{lw}" height="{lh:.1f}" fill="url(#sh{uid})"/>
</svg>'''

def flat(label, w=420):
    return f'<svg viewBox="0 0 {LW} {LH}" width="{w}" xmlns="http://www.w3.org/2000/svg">{label}</svg>'

FONTS = '../../sito/assets/fonts'
head = f'''<!doctype html><html lang="it"><head><meta charset="utf-8"><title>Etichette Olio Patrizia</title><style>
@font-face{{font-family:Unbounded;src:url({FONTS}/unb500.woff2);font-weight:500}}
@font-face{{font-family:'Space Grotesk';src:url({FONTS}/sg300.woff2);font-weight:300}}
@font-face{{font-family:'Space Grotesk';src:url({FONTS}/sg400.woff2);font-weight:400}}
@font-face{{font-family:'Space Grotesk';src:url({FONTS}/sg500.woff2);font-weight:500}}
body{{margin:0;background:#fff;font:300 18px 'Space Grotesk';color:{K}}}
.wrap{{padding:60px 70px}} h1{{font:500 44px Unbounded;margin:0 0 6px;letter-spacing:-.02em}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:40px;margin-top:40px}}
.col h2{{font:500 22px Unbounded;margin:0 0 4px}} .col p{{margin:0 0 20px;font-size:15px;min-height:44px}}
.pair{{display:flex;gap:18px;align-items:flex-end;background:#F6F3EC;border-radius:18px;padding:28px 22px}}
.pair svg{{display:block;box-shadow:0 1px 0 rgba(0,0,0,.04)}}
</style></head><body><div class="wrap"><h1>Etichetta · tre proposte</h1><div>Fronte, 70 × 133 mm. Illustrazioni a pastello, Unbounded e Space Grotesk, colori del brand.</div><div class="grid">'''
DESC = {'a-classica': 'La struttura della tua foto: logo verticale, testi a destra, Patrizia in basso.',
        'b-patrizia': 'Patrizia protagonista al centro, logo in alto, fascia ocra con il formato.',
        'c-ocra': 'Etichetta piena color ocra con l’ulivo storto: si riconosce da lontano.'}
cols = ''
for key, name, fn in LABELS:
    lab = fn(key[0])
    open(os.path.join(OUT, f'etichetta-{key}.svg'), 'w').write(flat(lab, LW))
    cols += f'<div class="col"><h2>{name}</h2><p>{DESC[key]}</p><div class="pair">{flat(fn(key[0] + "f"), 230)}{bottle(fn(key[0] + "b"), key[0], 190)}</div></div>'
open(os.path.join(OUT, 'etichette.html'), 'w').write(head + cols + '</div></div></body></html>')
# fronte e retro della proposta scelta (A)
open(os.path.join(OUT, 'etichetta-a-retro.svg'), 'w').write(flat(label_back('r'), LW))
fr = head.replace('Etichetta · tre proposte', 'Etichetta A · fronte e retro').replace('repeat(3,1fr)', 'repeat(2,1fr)')
pair = lambda lab, uid: f'<div class="pair" style="justify-content:center">{flat(lab, 330)}{bottle(lab.replace("filter id=\"", "filter id=\"z"+uid).replace("url(#", "url(#z"+uid), "z"+uid, 270)}</div>'
open(os.path.join(OUT, 'etichetta-a-fronte-retro.html'), 'w').write(fr + f'<div class="col"><h2>Fronte</h2><p>Logo verticale, denominazione, origine, formato.</p>{pair(label_a("F"), "f")}</div><div class="col"><h2>Retro</h2><p>Racconto, diciture di legge, valori nutrizionali, lotto, scadenza, raccolta differenziata.</p>{pair(label_back("R"), "r")}</div></div></div></body></html>')
open(os.path.join(OUT, 'etichetta-a-fronte-completa.svg'), 'w').write(flat(label_a_full(), LW).replace('width="700"', 'width="70mm" height="133mm"', 1))
open(os.path.join(OUT, 'etichetta-orizzontale.svg'), 'w').write(
    f'<svg viewBox="0 0 {HW} {HH}" width="133mm" height="70mm" xmlns="http://www.w3.org/2000/svg">{label_h()}</svg>')
print('ok')

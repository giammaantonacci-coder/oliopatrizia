"""Etichetta della latta da 5 L, 100 x 140 mm (1 unità = 0,1 mm).
Logo Unbounded (solo "Patrizia" con la bottiglietta), Patrizia con le olive, denominazione, origine, quantità.
Testi convertiti in tracciati. Uso: python3 brand/sorgenti/etichetta-latta.py -> brand/etichetta/latta-5l/
"""
import os, re
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
HERE = os.path.dirname(os.path.abspath(__file__)); BR = os.path.dirname(HERE)
OUT = os.path.join(BR, 'etichetta', 'latta-5l'); os.makedirs(OUT, exist_ok=True)
FONTS = os.path.join(BR, '..', 'sito', 'assets', 'fonts')
ILL = os.path.join(BR, '..', 'sito', 'assets', 'img', 'ill')
V, C = '#2F3B24', '#F3EEE3'
W, H, BLEED = 1000, 1400, 30            # 100 x 140 mm, abbondanza 3 mm

_F = {}
def font(k):
    p = {'U600': os.path.join(FONTS, 'unb600.woff2'), 'S500': os.path.join(FONTS, 'sg500.woff2'),
         'E': '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'}[k]
    if k not in _F:
        f = TTFont(p); _F[k] = (f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm, f['hmtx'])
    return _F[k]

def txt(t, x, y, size, w='U600', ls=0, anchor='start', fill=V):
    runs, width = [], 0
    for ch in t:
        gs, cmap, upm, hmtx = font('E' if ch == '℮' else w)
        g = cmap.get(ord(ch))
        if g is None: continue
        k = size / upm; runs.append((gs, g, width, k)); width += hmtx[g][0] * k + ls
    width -= ls if runs else 0
    x0 = x - (width if anchor == 'end' else width / 2 if anchor == 'middle' else 0)
    d = ''
    for gs, g, off, k in runs:
        pen = SVGPathPen(gs); gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x0 + off, y))); d += pen.getCommands()
    return f'<path d="{d}" fill="{fill}"/>', width

def logo(cx, y, w):
    src = open(os.path.join(BR, 'logo', 'logo-verde.svg')).read()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', src).group(1).split()]
    body = ''.join(re.findall(r'<path [^>]*?></path>|<path [^>]*?/>', src))
    s = w / vb[2]
    return f'<g transform="translate({cx - w/2:.1f} {y}) scale({s:.5f}) translate({-vb[0]} {-vb[1]})">{body}</g>', vb[3] * s

def ill(name, cx, y, w):
    src = open(os.path.join(ILL, name + '.svg')).read()
    vb = re.search(r'viewBox="([^"]+)"', src).group(1); vw, vh = [float(v) for v in vb.split()[2:]]
    inner = re.search(r'<svg[^>]*>(.*)</svg>', src, re.S).group(1)
    return f'<svg x="{cx - w/2:.1f}" y="{y}" width="{w}" height="{w*vh/vw:.1f}" viewBox="{vb}" overflow="visible">{inner}</svg>', w * vh / vw

def label():
    cx, M = W / 2, 70
    g = f'<rect x="{-BLEED}" y="{-BLEED}" width="{W+2*BLEED}" height="{H+2*BLEED}" fill="{C}"/>'
    lg, lh = logo(cx, 110, 780); g += lg
    il, ih = ill('patrizia-mani-verde', cx, 110 + lh + 50, 600); g += il
    y = 110 + lh + 50 + ih + 95
    # denominazione completa: il logo non dice "olio"; si adatta alla larghezza utile
    size = 52
    while txt('OLIO EXTRA VERGINE DI OLIVA', 0, 0, size, ls=1)[1] > W - 2 * M: size -= 1
    g += txt('OLIO EXTRA VERGINE DI OLIVA', cx, y, size, ls=1, anchor='middle')[0]
    y2 = y + 72
    t, tw = txt('100% ITALIANO', cx, y2, 32, ls=2, anchor='middle'); g += t
    ly = y2 - 12
    g += f'<line x1="{M}" y1="{ly}" x2="{cx - tw/2 - 30:.1f}" y2="{ly}" stroke="{V}" stroke-width="3"/>'
    g += f'<line x1="{cx + tw/2 + 30:.1f}" y1="{ly}" x2="{W - M}" y2="{ly}" stroke="{V}" stroke-width="3"/>'
    # quantità nominale: cifre alte almeno 6 mm (oltre 1000 ml)
    g += txt('5 L ℮', M, H - 75, 88, 'S500')[0]
    g += txt('169 Fl Oz', W - M, H - 75, 88, 'S500', anchor='end')[0]
    return g

g = label()
open(os.path.join(OUT, 'etichetta-latta-5l.svg'), 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100mm" height="140mm">{g}</svg>')
open(os.path.join(OUT, 'etichetta-latta-5l-abbondanza-3mm.svg'), 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-BLEED} {-BLEED} {W+2*BLEED} {H+2*BLEED}" width="106mm" height="146mm">{g}</svg>')
print('ok')

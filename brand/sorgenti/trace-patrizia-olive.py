"""Vettorializza un'illustrazione fornita (linea rossa su crema) in un tracciato unico.
Uso: python3 brand/sorgenti/trace-patrizia-olive.py [nome]  -> brand/sorgenti/<nome>-src.png  ->  <nome>.path
(default: patrizia-olive)"""
import os, sys
from PIL import Image, ImageFilter
import numpy as np, potrace
HERE = os.path.dirname(os.path.abspath(__file__))
NAME = sys.argv[1] if len(sys.argv) > 1 else 'patrizia-olive'
im = Image.open(os.path.join(HERE, NAME + '-src.png')).convert('RGB')
k = 3
im = im.resize((im.width * k, im.height * k), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.5))
a = np.asarray(im).astype(int)
ink = np.sqrt(((a - [170, 40, 20]) ** 2).sum(2)); bg = np.sqrt(((a - [248, 242, 230]) ** 2).sum(2))
mask = ink < bg
bmp = potrace.Bitmap(~mask)   # pypotrace traccia i pixel a zero
path = bmp.trace(turdsize=40, alphamax=1.1, opticurve=True, opttolerance=0.3)
d = ''
for curve in path:
    s = curve.start_point; d += f'M{s.x/k:.1f} {s.y/k:.1f}'
    for seg in curve.segments:
        if seg.is_corner:
            d += f' L{seg.c.x/k:.1f} {seg.c.y/k:.1f} L{seg.end_point.x/k:.1f} {seg.end_point.y/k:.1f}'
        else:
            d += f' C{seg.c1.x/k:.1f} {seg.c1.y/k:.1f} {seg.c2.x/k:.1f} {seg.c2.y/k:.1f} {seg.end_point.x/k:.1f} {seg.end_point.y/k:.1f}'
    d += 'Z'
ys, xs = np.nonzero(mask)
bbox = (xs.min() / k, ys.min() / k, xs.max() / k, ys.max() / k)
open(os.path.join(HERE, NAME + '.path'), 'w').write(' '.join(f'{v:.1f}' for v in bbox) + '\n' + d)
print(bbox, len(d))

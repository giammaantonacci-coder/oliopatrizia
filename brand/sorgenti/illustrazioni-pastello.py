# Olio Patrizia - crayon line illustrations (hand-coded paths + grain filter)
import os, re, math
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'sito', 'assets', 'img', 'ill')
os.makedirs(OUT, exist_ok=True)

def filt(fid, seed=3, wob=2.6, grain=True):
    g = (f'<feTurbulence type="fractalNoise" baseFrequency="1.4" numOctaves="1" seed="{seed+7}" result="g"/>'
         '<feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.4 2.05" result="ga"/>'
         '<feComposite in="d" in2="ga" operator="in"/>') if grain else ''
    return (f'<filter id="{fid}" x="-5%" y="-5%" width="110%" height="110%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="{seed}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="{wob}" xChannelSelector="R" yChannelSelector="G" result="d"/>'
            f'{g}</filter>')

def svg(name, paths, vb='0 0 300 300', sw=5, color='#1C1C17', fills=(), w=600):
    fid = 'c' + re.sub(r'\W', '', name)
    body = ''.join(f'<path d="{d}"/>' for d in paths)
    fb = ''.join(f'<path d="{d}" fill="{c}" stroke="none"/>' for d, c in fills)
    vbw, vbh = [float(v) for v in vb.split()[2:]]
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{w*vbh/vbw:.0f}">'
         f'<defs>{filt(fid)}</defs><g filter="url(#{fid})">{fb}'
         f'<g fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{body}</g></g></svg>')
    open(os.path.join(OUT, name + '.svg'), 'w').write(s)
    if color == '#1C1C17':
        open(os.path.join(OUT, name + '-calce.svg'), 'w').write(s.replace('#1C1C17', '#F3EEE3'))
    return s

def oval(cx, cy, rx, ry, a=0):
    # closed olive-ish loop drawn as one stroke with slight overshoot
    pts = []
    for i in range(0, 380, 20):
        t = math.radians(i)
        x, y = rx * math.cos(t), ry * math.sin(t) * (1 + 0.08 * math.cos(t))
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        pts.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)

def leaf(x, y, L, a, wdt=0.32):
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    P = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    p1, c1, c2, c3 = P(L, 0), P(L * .5, -L * wdt), P(L * .5, L * wdt), P(L * .55, 0)
    return (f'M{x:.1f} {y:.1f} Q{c1[0]:.1f} {c1[1]:.1f} {p1[0]:.1f} {p1[1]:.1f} '
            f'Q{c2[0]:.1f} {c2[1]:.1f} {x:.1f} {y:.1f}')

# 1. ulivo storto -------------------------------------------------------------
tree = [
 'M112 272 C130 240 96 220 112 190 C124 166 156 166 146 132 C140 112 120 106 126 84',
 'M170 272 C160 240 178 220 166 196 C156 176 152 164 160 146 C168 128 186 120 184 98',
 'M146 132 C160 128 166 140 160 146',
 'M100 272 C112 270 128 274 140 271 C156 268 172 274 196 270',
 'M126 200 C132 206 130 214 124 218', 'M164 222 C158 228 160 236 166 240',
 # crown: loose cloud of strokes
 'M64 118 C46 100 62 74 90 76 C92 50 128 40 146 58 C160 38 200 42 206 68 C236 64 258 92 240 112 C256 132 232 154 210 140 C200 160 170 158 160 142 C140 160 110 152 106 134 C86 146 54 138 64 118',
]
for (x, y, a) in [(96, 92, -30), (120, 76, 200), (150, 70, -60), (176, 86, 20), (204, 100, 160), (128, 118, 30), (188, 124, -150), (88, 120, 170), (220, 120, 10), (160, 108, 120)]:
    tree.append(leaf(x, y, 20, a))
svg('ulivo', tree)

# 2. bottiglia con olive che rotolano ---------------------------------------
bot = [
 'M128 40 L156 38 L158 92 C158 100 164 104 172 108 C188 116 192 132 192 150 L193 268 C193 274 189 277 183 277 L103 277 C97 277 93 274 93 268 L93 150 C93 132 98 116 113 108 C121 104 126 100 126 92 Z',
 'M126 52 L158 50', 'M127 62 L157 61',
 'M104 168 L182 162 L183 240 L110 240 Z',
 oval(150, 202, 17, 22, 12), oval(150, 199, 6, 12, 12),
 'M100 196 C98 214 98 232 100 250',  # glass highlight
 oval(222, 258, 14, 18, -60), 'M232 246 C236 240 240 238 246 238',
 oval(250, 270, 12, 15, 30),
 'M206 236 C212 232 216 232 220 234', 'M262 250 C266 246 270 246 274 248',
]
svg('bottiglia-olive', bot)

# 3. cassetta piena di olive -----------------------------------------------
crate = [
 'M40 132 L164 104 L262 132 L140 166 Z',
 'M40 132 L42 236 L140 274 L140 166', 'M262 132 L258 232 L140 274',
 'M42 168 L140 204 L259 168', 'M42 202 L140 240 L258 202',
 'M80 204 C86 200 96 200 100 206 C96 212 86 212 80 204',
 'M182 214 C188 208 198 208 204 212 C200 220 188 222 182 214',
]
import random
random.seed(4)
for i in range(22):
    x = 70 + (i % 7) * 28 + random.uniform(-6, 6)
    y = 118 + (i // 7) * 13 + random.uniform(-3, 3) - (i % 7 - 3) ** 2 * 0.3
    crate.append(oval(x, y, 9, 6.5, random.uniform(-40, 40)))
crate += [leaf(196, 112, 26, -40), leaf(204, 108, 22, -95), 'M178 124 C188 118 196 112 206 102']
svg('cassetta-olive', crate)

# 4. mano che versa olio sul pane -------------------------------------------
pour = [
 'M150 40 L166 24 L206 64 C210 68 216 68 222 68 C238 68 252 78 260 92 L290 124 C294 128 294 134 290 138 L268 158 C264 162 258 162 254 158 L222 126 C210 114 204 102 206 88 C206 80 204 76 200 72 Z',
 'M156 50 L172 34',
 'M222 104 L250 132', 
 'M152 46 C140 76 136 120 138 160 C139 180 140 196 142 206',
 # bread slice, seen from the side, rustic
 'M40 250 C34 226 50 204 80 200 C96 186 128 182 150 192 C178 186 214 196 222 220 C232 246 214 266 186 266 L70 266 C50 266 42 260 40 250',
 'M56 248 C54 232 66 218 86 216 C100 204 126 202 146 210 C170 204 198 212 204 228 C210 242 200 252 186 252 L70 252',
 'M92 236 C96 232 102 232 104 236', 'M128 226 C132 222 138 222 140 226', 'M166 238 C170 234 176 234 178 238', 'M112 244 L116 244',
 'M128 210 C136 214 148 214 156 210',
]
svg('versa-sul-pane', pour)

# 5. latta con rametto -----------------------------------------------------
can = [
 'M86 92 L206 92 L210 274 L82 274 Z',
 'M86 92 L104 74 L188 74 L206 92', 'M120 74 L120 60 L148 60 L148 74',
 'M114 60 L154 60',
 'M84 124 L208 124', 'M83 244 L209 244',
 'M108 150 L186 150 L186 220 L108 220 Z',
 'M100 80 C110 40 182 40 192 80',
 'M126 210 C140 190 156 176 176 160',
]
for (x, y, a) in [(136, 196, -120), (146, 186, -20), (158, 176, -130), (168, 168, -30)]:
    can.append(leaf(x, y, 18, a))
can += [oval(132, 172, 7, 9, 20)]
svg('latta-rametto', can)

# 6. rametto con olive (piccolo, per icone) ---------------------------------
br = ['M40 250 C90 200 150 140 260 60']
for (x, y, a, L) in [(78, 213, -110, 44), (96, 194, -10, 40), (128, 164, -120, 42), (146, 148, -20, 40), (178, 120, -125, 40), (198, 104, -25, 38), (226, 82, -115, 34)]:
    br.append(leaf(x, y, L, a))
br += [oval(112, 210, 13, 17, 20), oval(170, 158, 12, 16, 30), 'M108 190 L104 182', 'M168 140 L166 132']
svg('rametto', br)

# 7. pane e olio (ciotola) -------------------------------------------------
bowl = [
 'M40 170 C40 230 96 262 150 262 C204 262 260 230 260 170 Z',
 'M58 170 C80 160 120 156 150 156 C180 156 220 160 242 170',
 'M96 166 C116 172 144 172 168 166',
 'M120 262 L116 276 L184 276 L180 262',
 # bread chunk dipping (irregular, with crust)
 'M168 164 C160 136 168 110 184 96 C196 76 222 70 240 80 C258 88 266 108 258 126 C252 142 236 152 222 160',
 'M180 158 C176 138 184 120 196 110 C206 96 224 92 236 98',
 'M200 132 C203 129 207 129 208 132', 'M218 118 C221 115 225 115 226 118', 'M214 142 C217 139 221 139 222 142', 'M236 128 L238 128',
]
svg('pane-e-olio', bowl)

print(sorted(os.listdir(OUT)))

# Patrizia (from the vectorised drawing) in both colours.
# The source drawing was cropped at x=160 (elbow) and x=1328 (hair): the hard edges are clipped away
# and the elbow and the hair are completed with strokes of the same weight.
src = open(os.path.join(os.path.dirname(__file__), 'patrizia-src.svg')).read()
ds = re.findall(r' d="([^"]+)"', src)
PAT_ADD = [
    # elbow: closes the forearm (cut at y~924) with the underside of the arm (cut at y~1397)
    'M186 908 C 90 960, 0 1070, -22 1180 C -40 1290, 50 1384, 186 1398',
    # hair, outer contour: from the cut at the shoulder down behind the back
    'M1290 630 C 1390 700, 1450 880, 1440 1040 C 1432 1170, 1390 1270, 1300 1316',
    # hair, inner strand that ends inside the lock
    'M1296 1132 C 1352 1168, 1386 1214, 1398 1262',
]
for nm, col in (('patrizia', '#1C1C17'), ('patrizia-calce', '#F3EEE3')):
    body = ''.join(f'<path d="{x}"/>' for x in ds)
    add = ''.join(f'<path d="{x}"/>' for x in PAT_ADD)
    open(os.path.join(OUT, nm + '.svg'), 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-70 40 1560 1500" width="560" height="538"><defs>{filt("cp", seed=5, wob=9)}'
        f'<clipPath id="pc"><rect x="190" y="0" width="1100" height="1600"/></clipPath></defs>'
        f'<g filter="url(#cp)"><g fill="{col}" clip-path="url(#pc)">{body}</g>'
        f'<g fill="none" stroke="{col}" stroke-width="34" stroke-linecap="round" stroke-linejoin="round">{add}</g></g></svg>')

# 8. la bottiglia del logo che versa sul pane ---------------------------------
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brand import bottle_paths as _bp
def _versa_logo():
    body_label, olive = _bp(0, simple=True)
    th = math.radians(-120); s = 0.15
    R = lambda x, y: (x * math.cos(th) - y * math.sin(th), x * math.sin(th) + y * math.cos(th))
    base = (159, 0); mouth_l = (150, -846)
    # posizione: la bocca della bottiglia sta sopra il centro del pane
    mx, my = R(mouth_l[0] - base[0], mouth_l[1] - base[1])
    tx, ty = 124 - s * mx, 108 - s * my         # bocca a (124, 108)
    rot = f'translate({tx:.1f} {ty:.1f}) scale({s}) rotate(-120) translate({-base[0]} {-base[1]})'
    sw = 5 / s
    bottle = (f'<g transform="{rot}" fill="none" stroke="#1C1C17" stroke-width="{sw:.1f}" stroke-linecap="round" stroke-linejoin="round">'
              f'<path d="{body_label}"/><path d="{olive}"/></g>')
    bread = [
        'M40 250 C34 226 50 204 80 200 C96 186 128 182 150 192 C178 186 214 196 222 220 C232 246 214 266 186 266 L70 266 C50 266 42 260 40 250',
        'M56 248 C54 232 66 218 86 216 C100 204 126 202 146 210 C170 204 198 212 204 228 C210 242 200 252 186 252 L70 252',
        'M84 236 L90 233', 'M176 230 L183 233', 'M150 244 L156 243', 'M104 246 L108 246',
        'M124 114 C123 140 122 175 124 206',      # filo d'olio
        'M110 207 C116 213 132 213 138 207',     # pozza sul pane
    ]
    paths = ''.join(f'<path d="{d}"/>' for d in bread)
    for nm, col in (('versa-logo', '#1C1C17'), ('versa-logo-calce', '#F3EEE3')):
        svgs = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="20 0 280 280" width="560" height="560">'
                f'<defs>{filt("cversalogo")}</defs><g filter="url(#cversalogo)">'
                f'{bottle.replace("#1C1C17", col)}'
                f'<g fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{paths}</g></g></svg>')
        open(os.path.join(OUT, nm + '.svg'), 'w').write(svgs)
_versa_logo()

# 9. Patrizia con le mani unite a coppa piene di olive piccole -------------------------------
# Mano alzata e bruschetta vengono cancellate con una maschera; dal polsino partono due mani unite
# a coppa davanti al petto, con un mucchietto di olive. La bocca viene ridisegnata chiusa.
OLV_ERASE = ('M110 250 L600 250 L616 380 L734 384 L734 494 L676 494 L640 494 L630 560 L626 655 '
             'L560 660 L480 686 L330 774 L110 774 Z')
# Mani unite, palmi in su verso chi guarda (come un'offerta): dita in alto, pollici in fuori,
# le olive raccolte davanti ai palmi. Coordinate locali: 0,0 = centro in basso tra i polsi.
def _hand():
    tips = [(-38, -150), (-74, -184), (-110, -186), (-142, -160)]     # mignolo -> indice
    valleys = [(-56, -120), (-92, -128), (-126, -122)]
    d = 'M-14 0 C -16 -50, -20 -100, -24 -128'
    pts = [(-24, -128)]
    seq = []
    for i, (tx, ty) in enumerate(tips):
        seq.append((tx, ty))
        if i < 3:
            seq.append(valleys[i])
    prev = (-24, -128)
    for j, (x, y) in enumerate(seq):
        if j % 2 == 0:   # salita alla punta del dito e discesa
            d += f' C {prev[0]-2} {y-26}, {x-8} {y-26}, {x} {y}' if False else f' C {prev[0]} {y-24}, {x-14} {y-24}, {x-16} {y+4}'
        else:
            d += f' L {x} {y}'
        prev = (x - 16, y + 4) if j % 2 == 0 else (x, y)
    d += ' C -164 -130, -168 -108, -166 -92'                                    # lato dell'indice
    d += ' C -186 -106, -214 -122, -226 -110 C -236 -98, -214 -76, -186 -50'    # pollice
    d += ' C -170 -34, -158 -16, -154 4'                                        # polso, lato esterno
    seps = [f'M{x} {y} C {x+1} {y+14}, {x+1} {y+26}, {x} {y+38}' for x, y in valleys]
    return [d] + seps
mirror = lambda d: re.sub(r'(-?\d+(?:\.\d+)?) (-?\d+(?:\.\d+)?)', lambda m: f'{-float(m.group(1)):g} {m.group(2)}', d)
HANDS = _hand() + [mirror(x) for x in _hand()] + [
    'M14 0 C 18 30, 22 60, 26 90', 'M154 4 C 158 36, 162 64, 166 90',          # avambraccio dell'altra mano
    'M8 30 C 60 46, 120 46, 172 30',                                            # suo polsino
]
HSIL = ('M-160 30 L-240 -110 L-150 -210 L0 -200 L150 -210 L240 -110 L160 30 Z')
OLV_FIX = [
    'M658 378 C 664 390, 664 402, 658 412 C 654 418, 654 424, 658 430 C 663 438, 662 450, 656 458 C 648 468, 650 490, 662 512',  # labbra chiuse
]
HT = 'translate(366 796) scale(1.32)'   # il polso sinistro entra nel polsino
def _olives():
    import random
    rnd = random.Random(11)
    spots = []
    rows = [(-20, [-90, -54, -18, 18, 54, 90]), (-50, [-72, -36, 0, 36, 72]), (-80, [-54, -18, 18, 54]), (-108, [-18, 18])]
    for cy, xs in rows:
        for cx in xs:
            spots.append((cx + rnd.uniform(-3, 3), cy + rnd.uniform(-3, 3), rnd.choice([-40, -25, 25, 40])))
    out_line, out_fill = '', ''
    for i, (cx, cy, r) in enumerate(spots):
        rx, ry = 13 + rnd.uniform(-1, 1), 18 + rnd.uniform(-1, 1.5)
        e = f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx:.1f}" ry="{ry:.1f}" transform="rotate({r} {cx:.0f} {cy:.0f})"/>'
        if i % 3 == 1:
            out_fill += e
        else:
            out_line += e + f'<path d="M{cx-5:.0f} {cy-9:.0f} q 4 -5 8 -3" transform="rotate({r} {cx:.0f} {cy:.0f})"/>'
    return out_line, out_fill
for nm, col in (('patrizia-olive', '#1C1C17'), ('patrizia-olive-calce', '#F3EEE3')):
    body = ''.join(f'<path d="{x}"/>' for x in ds)
    add = ''.join(f'<path d="{x}"/>' for x in PAT_ADD + OLV_FIX)
    ol, of = _olives()
    open(os.path.join(OUT, nm + '.svg'), 'w').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-70 40 1560 1500" width="560" height="538"><defs>{filt("cpo", seed=5, wob=9)}'
        f'<clipPath id="pco"><rect x="190" y="0" width="1100" height="1600"/></clipPath>'
        f'<mask id="pmo" maskUnits="userSpaceOnUse" x="-100" y="0" width="1700" height="1600">'
        f'<rect x="-100" y="0" width="1700" height="1600" fill="#fff"/><path d="{OLV_ERASE}" fill="#000"/><path d="{HSIL}" transform="{HT}" fill="#000"/></mask>'
        f'<mask id="hmo" maskUnits="userSpaceOnUse" x="-300" y="-300" width="600" height="400"><rect x="-300" y="-300" width="600" height="400" fill="#fff"/>'
        f'<g fill="#000" stroke="#000" stroke-width="14">{ol.replace("<path", "<path fill=\"none\"")}{of}</g></mask></defs>'
        f'<g filter="url(#cpo)"><g mask="url(#pmo)"><g fill="{col}" clip-path="url(#pco)">{body}</g></g>'
        f'<g fill="none" stroke="{col}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round">{add}'
        f'<g transform="{HT}" stroke-width="{30/1.32:.1f}" mask="url(#hmo)">' + ''.join(f'<path d="{x}"/>' for x in HANDS) + '</g></g>'
        f'<g transform="{HT}"><g fill="none" stroke="{col}" stroke-width="9" stroke-linecap="round">{ol}</g>'
        f'<g fill="{col}">{of}</g></g></g></svg>')

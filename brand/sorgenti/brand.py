from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import os; D=os.path.dirname(os.path.abspath(__file__))+'/'
U6=TTFont(D+'unb600.ttf'); U5=TTFont(D+'unb500.ttf')
T='#9C4A2C'; V='#2F3B24'; O='#B08A2E'; C='#F3EEE3'; P='#D9CFBD'; K='#1C1C17'
def glyphs(font, text, x0=0, y0=0, s=1.0, track=0, rot=False):
    gs=font.getGlyphSet(); cm=font.getBestCmap(); x=0; d=''
    for ch in text:
        g=cm[ord(ch)]; pen=SVGPathPen(gs)
        if rot:   # rotate -90: text reads bottom-to-top
            m=(0,-s,-s,0,x0,y0-x*s)
        else:
            m=(s,0,0,-s,x0+x*s,y0)
        gs[g].draw(TransformPen(pen,m)); d+=pen.getCommands(); x+=gs[g].width+track
    return d,(x-track)*s
# --- the bottle (the "i"), font units, baseline y=0, y down ---
BW=330
import math
def _rot(px,py,cx,cy,a):
    c,s_=math.cos(a),math.sin(a); dx,dy=px-cx,py-cy
    return cx+dx*c-dy*s_, cy+dx*s_+dy*c
def olive_path(cx,cy,rx,ry,deg):
    a=math.radians(deg); k=0.5523
    pts=[(cx+rx,cy),(cx,cy+ry),(cx-rx,cy),(cx,cy-ry)]
    ctr=[((cx+rx,cy+k*ry),(cx+k*rx,cy+ry)),((cx-k*rx,cy+ry),(cx-rx,cy+k*ry)),
         ((cx-rx,cy-k*ry),(cx-k*rx,cy-ry)),((cx+k*rx,cy-ry),(cx+rx,cy-k*ry))]
    R=lambda p:'%.1f %.1f'%_rot(p[0],p[1],cx,cy,a)
    d='M'+R(pts[0])
    for i in range(4): d+=' C'+R(ctr[i][0])+' '+R(ctr[i][1])+' '+R(pts[(i+1)%4])
    return d+' Z'
def leaf_path(x1,y1,x2,y2,w):
    mx,my=(x1+x2)/2,(y1+y2)/2; dx,dy=x2-x1,y2-y1; L=math.hypot(dx,dy); nx,ny=-dy/L*w,dx/L*w
    return f'M{x1:.1f} {y1:.1f} Q{mx+nx:.1f} {my+ny:.1f} {x2:.1f} {y2:.1f} Q{mx-nx:.1f} {my-ny:.1f} {x1:.1f} {y1:.1f} Z'
def egg(cx,cy,rx,ry,deg,k=0.08,n=96,dy=0,rev=False):
    a=math.radians(deg); pts=[]
    for i in range(n):
        t=2*math.pi*i/n; x=rx*math.cos(t)*(1+k*math.sin(t)); y=ry*math.sin(t)+dy
        pts.append((cx+x*math.cos(a)-y*math.sin(a), cy+x*math.sin(a)+y*math.cos(a)))
    if rev: pts=pts[::-1]
    return 'M'+' L'.join('%.1f %.1f'%p for p in pts)+' Z'
def bottle_paths(x0=0, simple=False):
    X=lambda v: v+x0
    body=(f'M{X(108)} -842 L{X(188)} -850 L{X(194)} -575 Q{X(196)} -548 {X(222)} -535 '
          f'Q{X(292)} -500 {X(294)} -400 L{X(296)} -18 Q{X(296)} 0 {X(278)} 0 L{X(46)} 0 Q{X(28)} 0 {X(28)} -18 '
          f'L{X(22)} -395 Q{X(22)} -500 {X(88)} -535 Q{X(112)} -548 {X(112)} -575 Z')
    label=f'M{X(70)} -318 L{X(250)} -334 L{X(252)} -92 L{X(82)} -92 Z'
    cx,cy,deg=X(162),-206,10
    o=egg(cx,cy,60,80,deg)                      # the olive: low, round, like the O of the reference
    if not simple: o+=' '+egg(cx,cy,22,44,deg,k=0.05,dy=-4,rev=True)   # counter (nonzero hole)
    return body+' '+label, o
def bottle_svg(h=100, fg=T, simple=False, pad=0, bg=None, r=0):
    b,dr=bottle_paths(0,simple)
    vb=f'{-pad} {-880-pad} {BW+2*pad} {880+2*pad}'
    w=h*(BW+2*pad)/(880+2*pad)
    back=f'<rect x="{-pad}" y="{-880-pad}" width="{BW+2*pad}" height="{880+2*pad}" rx="{r}" fill="{bg}"></rect>' if bg else ''
    return f'<svg viewBox="{vb}" width="{w:.1f}" height="{h}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="display:block;flex-shrink:0">{back}<path d="{b}" fill="{fg}" fill-rule="evenodd"></path>{f"<path d=\'{dr}\' fill=\'{fg}\'></path>" if dr else ""}</svg>'
def logo_parts(evo=True, olio=True, track=-12):
    out=[]; x=0
    if olio:
        s=0.335; d,L=glyphs(U5,'olio',x0=0+570*s*0.0,y0=0,s=s,rot=True)
        # rotated glyphs: x' = -y*s ... shift so column sits at x in [0, ~190]
        out.append(('olio',d,570*s)); x=570*s+48
    d1,w1=glyphs(U6,'Patriz',x0=x,y0=0,track=track); x+=w1+track+8
    bb,bd=bottle_paths(x); x+=BW+8
    d2,w2=glyphs(U6,'a',x0=x,y0=0); x+=w2
    out+= [('w',d1,0),('b',bb,0),('d',bd,0),('w',d2,0)]
    if evo:
        s=0.37; ev,we=glyphs(U5,'evo',x0=0,y0=0,s=s)
        out.append(('evo',(x-we,40+570*s),ev))
    return out,x
def logo_svg(h=80, fg=T, evo=True, olio=True):
    parts,W=logo_parts(evo,olio)
    top=-880; bottom=40+570*0.37+10 if evo else 10
    g=''
    for kind,a,b in parts:
        if kind=='olio': g+=f'<path d="{a}" fill="{fg}" transform="translate({b+0},{0})"></path>'
        elif kind=='evo': g+=f'<path d="{b}" fill="{fg}" transform="translate({a[0]:.1f},{a[1]:.1f})"></path>'
        elif kind=='b': g+=f'<path d="{a}" fill="{fg}" fill-rule="evenodd"></path>'
        else: g+=f'<path d="{a}" fill="{fg}"></path>'
    H=bottom-top
    return f'<svg role="img" aria-label="Olio Patrizia evo" viewBox="-6 {top} {W+12:.0f} {H:.0f}" height="{h}" width="{h*(W+12)/H:.1f}" xmlns="http://www.w3.org/2000/svg" style="display:block;flex-shrink:0">{g}</svg>'
if __name__=='__main__':
    h=f'<body style="margin:0;background:{T};padding:40px;display:flex;flex-direction:column;gap:30px">{logo_svg(160,C)}<div style="display:flex;gap:30px;background:{C};padding:30px">{logo_svg(60,T)}{bottle_svg(120,T)}{bottle_svg(120,T,simple=True)}</div></body>'
    open(D+'t.html','w').write(h)

# ------------------------------------------------------------------
# Logo e simbolo come sulla latta (sostituiscono quelli costruiti col font).
# Tracciato da sito/assets/img/logo-patrizia-latta.svg, portato nel sistema
# di coordinate di sopra: linea di base y=0, cima della bottiglia y=-880.
import re as _re
_LATTA = D + '../../sito/assets/img/logo-patrizia-latta.svg'
_d = _re.search(r' d="([^"]+)"', open(_LATTA).read()).group(1)
_SUBS = [x for x in _re.split(r'(?=M)', _d.strip()) if x.strip()]
_BASE, _TOP, _X0 = 930.0, 14.0, 27.0
_K = 880.0 / (_BASE - _TOP)
def _tx(sp, dx=0.0):
    nums = iter(_re.findall(r'[A-Z]|-?\d+\.?\d*', sp)); out = []
    for t in nums:
        if t.isalpha(): out.append(t); continue
        x = (float(t) - _X0) * _K + dx; y = (float(next(nums)) - _BASE) * _K
        out.append('%.1f %.1f' % (x, y))
    return ' '.join(out)
# indici dei sottotracciati: 6 bottiglia, 8 etichetta, 11 oliva, 12 foro dell'oliva
_BOT = (6, 8, 11, 12)
_BX0 = 2756.0
LOGO_D = ''.join(_tx(s) for s in _SUBS)
LOGO_W = (3620.0 - _X0) * _K
def logo_parts(evo=True, olio=True, track=-12):
    # un solo logo: "Patrizia" come sulla latta (niente "olio" ed "evo")
    return [('b', LOGO_D, 0)], LOGO_W
def bottle_paths(x0=0, simple=False):
    idx = _BOT[:-1] if simple else _BOT        # simple: oliva piena
    dx = -(_BX0 - _X0) * _K + x0 + 8
    return ''.join(_tx(_SUBS[i], dx) for i in idx), ''
BW = (3044.0 - _BX0) * _K + 16
def logo_svg(h=80, fg=T, evo=True, olio=True):
    top, bottom = -880, 14
    H = bottom - top
    return (f'<svg role="img" aria-label="Patrizia" viewBox="-6 {top} {LOGO_W+12:.0f} {H}" height="{h}" width="{h*(LOGO_W+12)/H:.1f}" '
            f'xmlns="http://www.w3.org/2000/svg" style="display:block;flex-shrink:0"><path d="{LOGO_D}" fill="{fg}" fill-rule="evenodd"></path></svg>')

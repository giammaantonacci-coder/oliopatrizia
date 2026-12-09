from PIL import Image, ImageFilter
import numpy as np, potrace
im=Image.open('/tmp/claude-0/-home-user-Spark/4446fa30-9dbf-5d87-afd8-0712f66646bc/images/1.png').convert('RGB')
c=im.crop((250,1135,416,1326))
c=c.resize((c.width*8,c.height*8),Image.BICUBIC).filter(ImageFilter.GaussianBlur(5))
a=np.asarray(c).astype(int)
# terracotta ~ (156,74,44); background pietra (217,207,189)
dist=np.sqrt(((a-[156,74,44])**2).sum(2)); bg=np.sqrt(((a-[217,207,189])**2).sum(2))
mask=dist<bg
# drop the logo letters on the left (x<~60 px of original crop*8) except the hand area
mask[:, :int(8*20)]=False; mask=~mask
bmp=potrace.Bitmap(mask)
path=bmp.trace(turdsize=60,alphamax=1.1,opticurve=True,opttolerance=0.4)
d=''
for curve in path:
    s=curve.start_point; d+=f'M{s.x:.1f} {s.y:.1f}'
    for seg in curve.segments:
        if seg.is_corner: d+=f' L{seg.c.x:.1f} {seg.c.y:.1f} L{seg.end_point.x:.1f} {seg.end_point.y:.1f}'
        else: d+=f' C{seg.c1.x:.1f} {seg.c1.y:.1f} {seg.c2.x:.1f} {seg.c2.y:.1f} {seg.end_point.x:.1f} {seg.end_point.y:.1f}'
    d+=' Z '
W,H=mask.shape[1],mask.shape[0]
open('patrizia.path','w').write(f'{W} {H}\n{d}')
open('patr.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W//3}"><rect width="100%" height="100%" fill="#D9CFBD"/><path d="{d}" fill="#9C4A2C" fill-rule="evenodd"/></svg>')
print(W,H,len(d))

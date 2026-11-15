import math, io, base64, subprocess, os
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
W=os.path.dirname(os.path.abspath(__file__))
class Font:
    def __init__(s,fam,wt):
        tt=TTFont(f"{W}/node_modules/@fontsource/{fam}/files/{fam}-latin-{wt}-normal.woff2")
        tt.flavor=None; b=io.BytesIO(); tt.save(b); s.data=b.getvalue()
        s.tt=TTFont(io.BytesIO(s.data)); s.gs=s.tt.getGlyphSet(); s.order=s.tt.getGlyphOrder()
        s.hb=hb.Font(hb.Face(s.data)); s.upm=s.tt['head'].unitsPerEm; s.cap=s.tt['OS/2'].sCapHeight
    def shape(s,txt):
        buf=hb.Buffer(); buf.add_str(txt); buf.guess_segment_properties(); hb.shape(s.hb,buf,{"kern":True})
        return [(s.order[i.codepoint],p.x_advance) for i,p in zip(buf.glyph_infos,buf.glyph_positions)]
    def width(s,txt,cap,tr=0):
        k=cap/s.cap; g=s.shape(txt)
        return sum(a for _,a in g)*k+tr*cap*(len(g)-1)
    def path(s,txt,cap,x=0,y=0,tr=0,adj=None):
        """cap=cap height px; (x,y)=left baseline; tr=tracking in cap-heights; adj={index:extra px*cap after glyph}"""
        k=cap/s.cap; pen=SVGPathPen(s.gs, lambda v: f"{v:.2f}".rstrip('0').rstrip('.')); cx=x
        for i,(gn,a) in enumerate(s.shape(txt)):
            s.gs[gn].draw(TransformPen(pen,(k,0,0,-k,cx,y))); cx+=a*k+tr*cap+((adj or {}).get(i,0)*cap)
        return pen.getCommands(), cx-x-tr*cap
    def fit_tr(s,txt,cap,target):
        return (target-s.width(txt,cap))/(cap*(len(txt)-1))
def render(svg,png,w):
    subprocess.run(["node",f"{W}/render.js",svg,png,str(w)],check=True)
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()

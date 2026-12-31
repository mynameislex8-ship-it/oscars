"a heavy and a thin cut of the app's own serif, drawn from its own outlines: the stems change, the fine strokes stay fine"
import sys,re,base64,io,freetype as FT
import ctypes
from freetype.raw import FT_Outline_EmboldenXY as EM
EM.argtypes=None
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
sys.path.insert(0,'tools'); import home as H
src=re.findall(r"font-family:'Instrument Serif';src:url\(data:[^,]*,([^)]*)\)",H.FONTS)[0]; raw=base64.b64decode(src)
def cut(dx,dy,out):
    f=TTFont(io.BytesIO(raw)); f.flavor=None
    if 'glyf' not in f:
        from fontTools.pens.cu2quPen import Cu2QuPen; raise SystemExit('cff')
    gs=f.getGlyphSet(); G={}
    for n in f.getGlyphOrder():
        p=TTGlyphPen(None); d=DecomposingRecordingPen(gs); gs[n].draw(d); d.replay(p); G[n]=p.glyph()
    for n,g in G.items(): f['glyf'][n]=g
    for t in ('fpgm','prep','cvt ','gasp','hdmx','LTSH','VDMX'):
        if t in f: del f[t]
    b=io.BytesIO(); f.save(b); b.seek(0); face=FT.Face(b)
    for i,n in enumerate(f.getGlyphOrder()):
        g=f['glyf'][n]
        if g.numberOfContours<1: continue
        face.load_glyph(i,FT.FT_LOAD_NO_SCALE|FT.FT_LOAD_NO_BITMAP); o=face.glyph.outline; EM(ctypes.byref(o._FT_Outline),ctypes.c_long(int(dx)),ctypes.c_long(int(dy))); q=o.points
        assert len(q)==len(g.coordinates),n
        for k,(x,y) in enumerate(q): g.coordinates[k]=(x,y-dy//2)
        g.recalcBounds(f['glyf']); a,l=f['hmtx'][n]; f['hmtx'][n]=(max(0,round(a+dx*.86)) if a else 0,g.xMin)
    f.flavor='woff2'; f.save(out); print(out,f['head'].unitsPerEm)
cut(*map(int,sys.argv[1:3]),'assets/ser-heavy.woff2'); cut(*map(int,sys.argv[3:5]),'assets/ser-thin.woff2'); open('assets/ser.woff2','wb').write(raw)

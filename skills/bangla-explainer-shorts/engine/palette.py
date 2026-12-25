#!/usr/bin/env python3
"""color-palette skill method: 11-shade HSL scale per brand hex, light mode, WCAG checks.
usage: palette.py name=#hex ... --ink NAME --accent NAME --highlight NAME     -> $VID_HOME/project/palette.json
ink = darkest text colour family, accent = warnings/quiz/progress bar, highlight = subtitle word box."""
import sys, os, json, colorsys
SH={50:(97,.8),100:(94,.8),200:(87,.85),300:(75,.9),400:(62,.95),500:(48,1),600:(40,1),700:(33,1),800:(27,1),900:(20,1),950:(10,1)}
def scale(hx):
    r,g,b=[int(hx[i:i+2],16)/255 for i in (1,3,5)]; h,l,s=colorsys.rgb_to_hls(r,g,b)
    return {k:'#%02x%02x%02x'%tuple(round(x*255) for x in colorsys.hls_to_rgb(h,l_/100,s*m)) for k,(l_,m) in SH.items()}
def lum(hx):
    c=[int(hx[i:i+2],16)/255 for i in (1,3,5)]; c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
def contrast(a,b):
    x,y=sorted([lum(a),lum(b)],reverse=True); return (x+.05)/(y+.05)
def purple(hx):
    r,g,b=[int(hx[i:i+2],16)/255 for i in (1,3,5)]; h,l,s=colorsys.rgb_to_hls(r,g,b); return 250<=h*360<=320 and s>0.15
args=sys.argv[1:]; roles={}; brand={}
while args:
    a=args.pop(0)
    if a.startswith('--'): roles[a[2:]]=args.pop(0)
    else: k,v=a.split('='); brand[k]=v
assert set(roles)=={'ink','accent','highlight'}, 'give --ink, --accent and --highlight'
bad=[k for k,v in brand.items() if purple(v)]
assert not bad, 'purple is banned by the user: %s'%bad
P={k:scale(v) for k,v in brand.items()}
I=P[roles['ink']][950]; fail=0
for n,a,b in (('white on ink','#ffffff',I),('ink on highlight400',I,P[roles['highlight']][400]),('white on accent600','#ffffff',P[roles['accent']][600]),('white on ink700','#ffffff',P[roles['ink']][700])):
    r=contrast(a,b); print(n,round(r,2),'ok' if r>=4.5 else 'FAIL'); fail+=r<4.5
assert not fail, 'contrast below 4.5:1, pick other hexes'
home=os.environ.get('VID_HOME','/tmp/vid')
json.dump({'brand':brand,'roles':roles,'scales':P},open(home+'/project/palette.json','w'),indent=1)

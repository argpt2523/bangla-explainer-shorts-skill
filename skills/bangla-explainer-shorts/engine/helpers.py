import math
from lib import *
TAU=2*math.pi
OK_COL=P[ROLES['ink']][600]
def arrow(c,x0,y0,x1,y1,col,lw=16,a=1.0):
    ang=math.atan2(y1-y0,x1-x0); h=lw*2.0
    path(c,[(x0,y0),(x1-h*0.6*math.cos(ang),y1-h*0.6*math.sin(ang))]); stroke(c,col,lw,a)
    path(c,[(x1,y1),(x1-h*math.cos(ang-0.55),y1-h*math.sin(ang-0.55)),(x1-h*math.cos(ang+0.55),y1-h*math.sin(ang+0.55))],True); fill(c,col,a)

def cross(c,x,y,r,p,col=None,lw=18):
    col=col or ACC[600]
    if p<=0: return
    a=clamp(p*2); b=clamp(p*2-1)
    path(c,[(x-r,y-r),(x-r+2*r*a,y-r+2*r*a)]); stroke(c,col,lw)
    if b>0: path(c,[(x+r,y-r),(x+r-2*r*b,y-r+2*r*b)]); stroke(c,col,lw)

def check(c,x,y,r,p,col=WHITE,lw=9):
    if p<=0: return
    a=clamp(p*2.5); b=clamp((p-0.4)*1.7)
    path(c,[(x-r,y),(x-r+r*0.65*a,y+r*0.62*a)]); stroke(c,col,lw)
    if b>0: path(c,[(x-r*0.35,y+r*0.62),(x-r*0.35+r*1.35*b,y+r*0.62-r*1.3*b)]); stroke(c,col,lw)

def badge(c,x,y,ok,p,r=46):
    k=pop(p,0,0.34) if p>0 else 0
    if k<=0: return
    with At(c,x,y,k):
        disc(c,0,0,r+7,WHITE); disc(c,0,0,r,OK_COL if ok else ACC[600])
        if ok: check(c,0,0,r*0.5,clamp(p*3),WHITE,10)
        else: cross(c,0,0,r*0.36,clamp(p*3),WHITE,11)

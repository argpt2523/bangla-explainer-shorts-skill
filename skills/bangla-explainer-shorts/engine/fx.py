"generic drawing helpers used by every video: background, lines, clouds, crack draw-on, tension flow, glow, headline pill"
import math, random
from lib import *
TAU=2*math.pi

def bg(c,top,bot):
    c.rectangle(-700,-500,2120,2280); vgrad(c,0,1280,top,bot); c.fill()

def poly(c,pts,col,a=1.0): path(c,pts,True); fill(c,col,a)

def line(c,pts,col,lw,a=1.0): path(c,pts); stroke(c,col,lw,a)

def cloud(c,x,y,s=1.0,a=1.0,col=WHITE):
    with At(c,x,y,s):
        c.new_path()
        for dx,dy,r in ((-70,8,38),(-25,-14,54),(36,-6,46),(80,12,30)): c.new_sub_path(); c.arc(dx,dy,r,0,TAU)
        c.rectangle(-72,8,154,38); c.set_source_rgba(*rgb(col,a)); c.fill()

def sky(c,t,speed=22,a=1.0,y0=120,n=6):
    for i in range(n):
        x=((i*233-t*speed*(1+i%3*0.5))%1100)-190
        cloud(c,x,y0+(i*173)%760,0.55+0.18*(i%4),0.85*a)

def crack(c,pts,p,col=None,lw=9):
    if p<=0: return
    n=len(pts)-1; q=p*n; out=[pts[0]]
    for i in range(n):
        if q>=i+1: out.append(pts[i+1])
        elif q>i:
            f=q-i; out.append((lerp(pts[i][0],pts[i+1][0],f),lerp(pts[i][1],pts[i+1][1],f))); break
    line(c,out,col or ACC[700],lw)

def glow(c,x,y,r,a=1.0,col=None):
    g=cairo.RadialGradient(x,y,2,x,y,r)
    g.add_color_stop_rgba(0,*rgb(col or ACC[500],0.85*a)); g.add_color_stop_rgba(1,*rgb(col or ACC[500],0))
    c.set_source(g); c.arc(x,y,r,0,TAU); c.fill()

def headline(c,txt,y,t,t0,size=52,bg_=None,fg=WHITE,x=360):
    pill(c,txt,x,y,size,bg_ or INK,fg,s=pop(t,t0,0.34),pad=32)


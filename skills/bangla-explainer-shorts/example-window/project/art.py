import math, random
from lib import *
from helpers import *
from lib import P
RA,SK,AM,SR,LN=(P[k] for k in ('rasp','sky','amber','spruce','linen'))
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

def jet(c,x,y,s=1.0,rot=0.0,windows=True,squarish=True,roof=True,part=None,col=None,a=1.0):
    "early jet airliner, side view, nose right; x,y = fuselage centre; fuselage about 600 x 96"
    body=col or WHITE
    with At(c,x,y,s,rot):
        if part=='front': c.rectangle(-20,-200,500,400); c.clip()
        elif part=='back': c.rectangle(-480,-200,460,400); c.clip()
        # tail fin and tailplane
        poly(c,[(-262,-30),(-312,-148),(-266,-152),(-176,-42)],SR[600],a)
        line(c,[(-292,-132),(-270,-136)],AM[400],10,a)
        # far wing
        poly(c,[(-30,-20),(-118,-112),(-80,-114),(50,-22)],SR[300],a)
        c.new_path(); c.move_to(-322,-16); c.curve_to(-250,-44,-190,-48,-120,-48); c.line_to(210,-48)
        c.curve_to(270,-46,316,-18,318,6); c.curve_to(314,34,272,48,212,48); c.line_to(-120,48)
        c.curve_to(-200,44,-270,16,-322,-16); c.close_path(); fill(c,body,a)
        c.new_path(); c.move_to(-322,-16); c.curve_to(-250,-44,-190,-48,-120,-48); c.line_to(210,-48)
        c.curve_to(270,-46,316,-18,318,6); c.curve_to(314,34,272,48,212,48); c.line_to(-120,48)
        c.curve_to(-200,44,-270,16,-322,-16); c.close_path(); stroke(c,SR[800],4,a)
        line(c,[(-240,20),(290,20)],RA[500],9,a)
        # cockpit glass
        poly(c,[(258,-32),(288,-18),(292,-6),(260,-8)],SR[800],a); poly(c,[(234,-36),(251,-34),(252,-10),(234,-10)],SR[800],a)
        if windows:
            for k in range(11):
                wx=-180+k*36
                box(c,wx,-18,20,24,5 if squarish else 10,SK[600],a)
                box(c,wx+4,-14,5,9,2,SK[200],a)
        if roof: box(c,20,-53,34,9,3,SR[800],a)
        # near wing with buried engines
        poly(c,[(70,14),(-92,128),(-142,128),(-82,14)],SR[200],a)
        line(c,[(70,14),(-92,128),(-142,128),(-82,14)],SR[800],4,a)
        ell(c,-14,26,62,17,-0.05); fill(c,SR[500],a)
        ell(c,42,23,9,13); fill(c,SR[900],a)

def seat(c,x,y,s=1.0):
    with At(c,x,y,s):
        rr(c,-120,-260,180,300,56); fill(c,SR[500])
        rr(c,-96,-236,132,100,34); fill(c,SR[300])
        rr(c,-134,24,260,70,30); fill(c,SR[600])
        rr(c,-70,-304,104,70,26); fill(c,SR[700])
        line(c,[(96,8),(126,8)],SR[800],22)
        box(c,-80,94,20,90,8,SR[800]); box(c,60,94,20,90,8,SR[800])

def porthole(c,x,y,w,h,r,t,view=True,frame=None):
    "cabin window with sky inside; r = corner radius (small = square)"
    shadow(c,x-w/2-34,y-h/2-34,w+68,h+68,min(r+34,(w+68)/2),22,0.2,14)
    rr(c,x-w/2-34,y-h/2-34,w+68,h+68,r+30); fill(c,frame or WHITE)
    rr(c,x-w/2-12,y-h/2-12,w+24,h+24,r+10); fill(c,LN[200])
    c.save(); rr(c,x-w/2,y-h/2,w,h,r); c.clip()
    vgrad(c,y-h/2,y+h/2,SK[400],SK[100]); c.paint()
    if view:
        for i in range(5):
            cx=x-w/2-120+((i*157-t*46*(1+i%2))%(w+240))
            cloud(c,cx,y-h*0.3+i*h*0.17,0.55+0.12*i)
        poly(c,[(x-w/2-10,y+h*0.28),(x+w*0.34,y+h*0.12),(x+w*0.40,y+h*0.17),(x-w/2-10,y+h*0.52)],SR[200])
        line(c,[(x-w/2-10,y+h*0.29),(x+w*0.34,y+h*0.13)],SR[700],5)
    c.restore()
    rr(c,x-w/2,y-h/2,w,h,r); stroke(c,SR[800],7)
    line(c,[(x-w/2+22,y-h/2+min(r,h/3)+8),(x-w/2+22,y+h/2-min(r,h/3)-30)],WHITE,9,0.7)

def crack(c,pts,p,col=None,lw=9):
    if p<=0: return
    n=len(pts)-1; q=p*n; out=[pts[0]]
    for i in range(n):
        if q>=i+1: out.append(pts[i+1])
        elif q>i:
            f=q-i; out.append((lerp(pts[i][0],pts[i+1][0],f),lerp(pts[i][1],pts[i+1][1],f))); break
    line(c,out,col or RA[700],lw)

def flowlines(c,cx,cy,w,h,r,t,p=1.0,n=5,span=300):
    "tension lines running left-right that bend around a hole; sharp corners make them bunch and glow"
    sharp=clamp(1-r/(min(w,h)/2))
    for side in (-1,1):
        for k in range(n):
            off=18+k*24
            top=cy+side*(h/2+off*(1-0.62*sharp*(1-k/n)))
            y0=cy+side*(22+k*(h/2+40)/n)
            hw=w/2+(8+k*5 if sharp<0.5 else 2+k*3)
            ramp=lerp(150,46,sharp)
            c.new_path(); c.move_to(cx-span,y0)
            c.curve_to(cx-hw-ramp,y0,cx-hw-ramp*0.35,top,cx-hw*(1-0.45*(1-sharp)),top)
            c.line_to(cx+hw*(1-0.45*(1-sharp)),top)
            c.curve_to(cx+hw+ramp*0.35,top,cx+hw+ramp,y0,cx+span,y0)
            c.set_dash([26,16],-t*70)
            stroke(c,RA[500] if (sharp>0.5 and k<2) else SR[500],7,p*(1-k*0.1))
            c.set_dash([])

def glow(c,x,y,r,a=1.0,col=None):
    g=cairo.RadialGradient(x,y,2,x,y,r)
    g.add_color_stop_rgba(0,*rgb(col or RA[500],0.85*a)); g.add_color_stop_rgba(1,*rgb(col or RA[500],0))
    c.set_source(g); c.arc(x,y,r,0,TAU); c.fill()

def headline(c,txt,y,t,t0,size=52,bg_=None,fg=WHITE,x=360):
    pill(c,txt,x,y,size,bg_ or INK,fg,s=pop(t,t0,0.34),pad=32)

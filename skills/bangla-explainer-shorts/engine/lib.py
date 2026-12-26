import os, math, json, functools, random
from options import subtitles
import numpy as np
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SC = 720, 1280, 30, 1.5
HOME = os.environ.get('VID_HOME', '/tmp/vid')
SUBS = subtitles(HOME)
SPAN = [0.0, 1e9]                                  # start and end of the scene being drawn (set by render.py)
FD = HOME + '/fonts/'
FONT = {'bl': FD+'NotoSerifBengali-Black.ttf', 'xb': FD+'NotoSerifBengali-ExtraBold.ttf', 'b': FD+'NotoSerifBengali-Bold.ttf', 'sb': FD+'NotoSerifBengali-SemiBold.ttf'}
# palette.json is written by palette.py: brand hexes, 11-shade scales and the roles ink / accent / highlight
_J = json.load(open(HOME + '/project/palette.json'))
P = {k: {int(n): v for n, v in s.items()} for k, s in _J['scales'].items()}
ROLES = _J['roles']
INK = P[ROLES['ink']][950]; INK2 = P[ROLES['ink']][700]; WHITE = '#ffffff'
ACC = P[ROLES['accent']]; BUT = P[ROLES['highlight']][400]
def rgb(h, a=1.0):
    h=h.lstrip('#'); return (int(h[0:2],16)/255, int(h[2:4],16)/255, int(h[4:6],16)/255, a)
def mix(a,b,t):
    x,y=rgb(a),rgb(b); return '#%02x%02x%02x'%tuple(round((x[i]*(1-t)+y[i]*t)*255) for i in range(3))
def clamp(x,a=0.0,b=1.0): return max(a,min(b,x))
def prog(t,t0,d): return clamp((t-t0)/d) if d>0 else float(t>=t0)
def lerp(a,b,p): return a+(b-a)*p
def eo(p): return 1-(1-p)**4                       # fast start, soft landing
def io(p): return p*p*(3-2*p)
def back(p,s=1.5):
    p-=1; return p*p*((s+1)*p+s)+1
def pop(t,t0,d=0.42):
    p=prog(t,t0,d); return 0.0 if p<=0 else back(p)
def ease(t,t0,d=0.5): return eo(prog(t,t0,d))

def rr(c,x,y,w,h,r):
    r=max(0.01,min(r,w/2,h/2)); c.new_sub_path()
    c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2)
    c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def fill(c,col,a=1.0): c.set_source_rgba(*rgb(col,a)); c.fill()
def vgrad(c,y0,y1,c0,c1,a=1.0):
    g=cairo.LinearGradient(0,y0,0,y1); g.add_color_stop_rgba(0,*rgb(c0,a)); g.add_color_stop_rgba(1,*rgb(c1,a)); c.set_source(g)
def box(c,x,y,w,h,r,col,a=1.0): rr(c,x,y,w,h,r); fill(c,col,a)
def ell(c,x,y,rx,ry,rot=0.0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(max(rx,.01),max(ry,.01)); c.new_sub_path(); c.arc(0,0,1,0,2*math.pi); c.restore()
def disc(c,x,y,r,col,a=1.0):
    c.new_path(); c.arc(x,y,max(r,.01),0,2*math.pi); fill(c,col,a)
def stroke(c,col,lw,a=1.0):
    c.set_source_rgba(*rgb(col,a)); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def path(c,pts,closed=False):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    if closed: c.close_path()
def bez(c,p0,p1,p2,p3): c.new_path(); c.move_to(*p0); c.curve_to(*p1,*p2,*p3)

def _surf(im):
    arr=np.array(im).astype(np.float32); al=arr[...,3:4]/255; arr[...,:3]*=al
    w,h=im.size; stride=cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32,w)
    buf=bytearray(stride*h); mv=np.frombuffer(buf,np.uint8).reshape(h,stride)
    mv[:,:w*4]=arr[...,[2,1,0,3]].astype(np.uint8).reshape(h,w*4)
    return cairo.ImageSurface.create_for_data(buf,cairo.FORMAT_ARGB32,w,h,stride), buf

@functools.lru_cache(maxsize=512)
def _shadow(w,h,r,blur):
    pad=blur*3
    im=Image.new('L',((w+2*pad)//2,(h+2*pad)//2),0)
    ImageDraw.Draw(im).rounded_rectangle([pad//2,pad//2,(pad+w)//2,(pad+h)//2],radius=max(1,r//2),fill=255)
    im=im.filter(ImageFilter.GaussianBlur(blur/2))
    rgba=Image.new('RGBA',im.size,(20,35,60,0)); rgba.putalpha(im)
    return _surf(rgba), pad
def shadow(c,x,y,w,h,r,blur=18,a=0.22,dy=12):
    (s,_),pad=_shadow(int(w),int(h),int(r),int(blur))
    c.save(); c.translate(x-pad,y-pad+dy); c.scale(2,2); c.set_source_surface(s,0,0); c.paint_with_alpha(a); c.restore()
def card(c,x,y,w,h,r=30,col=WHITE,a=1.0,sh=0.2):
    if a<=0: return
    shadow(c,x,y,w,h,r,22,sh*a,16); box(c,x,y,w,h,r,col,a)

@functools.lru_cache(maxsize=4096)
def timg(txt,size,color,weight):
    f=ImageFont.truetype(FONT[weight],int(size*2),layout_engine=ImageFont.Layout.RAQM)
    l,t_,r,b=f.getbbox(txt,language='bn'); asc,desc=f.getmetrics()
    w,h=r-l+16,asc+desc+16
    im=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(im).text((8-l,8),txt,font=f,fill=color,language='bn')
    rl,rt,rr_,rb=f.getbbox('অক',language='bn')
    s,buf=_surf(im)
    return s,w,h,8+(rt+rb)/2,buf
def text(c,txt,x,y,size,color=INK,weight='xb',align='c',a=1.0,s=1.0):
    if a<=0.005 or s<=0.01: return
    surf,w,h,vc,_=timg(txt,size,color,weight)
    c.save(); c.translate(x,y); c.scale(s/2,s/2)
    ox={'c':-w/2,'l':-8,'r':-w+8}[align]
    c.set_source_surface(surf,ox,-vc); c.paint_with_alpha(a); c.restore()
def tw(txt,size,weight='xb'): return (timg(txt,size,WHITE,weight)[1]-16)/2

def _plain(w): return ''.join(ch for ch in w if ch.isalnum() or '\u0981'<=ch<='\u09e3' or ch in '\u200c\u200d')

@functools.lru_cache(maxsize=1024)
def _echo(txt,a,b):
    said=[_plain(w['w']) for w in json.load(open(HOME+'/words.json'))['words'] if a-0.5<=w['t0']<b]
    mine=[x for x in map(_plain,txt.split()) if x]
    hit=sum(any(m==n or (min(len(m),len(n))>=3 and (m.startswith(n) or n.startswith(m))) for n in said) for m in mine)
    return bool(mine) and hit*2>=len(mine)

def echoes(txt):
    "True when subtitles are on and this scene's voice says these words, so writing them again would repeat the subtitle"
    return SUBS and _echo(txt,SPAN[0],SPAN[1])

def headline(c,txt,y,t,t0,size=52,bg_=None,fg=WHITE,x=360):
    if not echoes(txt): pill(c,txt,x,y,size,bg_ or INK,fg,s=pop(t,t0,0.34),pad=32)

def pill(c,txt,x,y,size=30,bg=WHITE,fg=INK,s=1.0,a=1.0,pad=26,w=None,sh=0.2):
    if s<=0.01 or a<=0.01: return
    w=w or tw(txt,size)+pad*2; h=size*1.5+18
    c.save(); c.translate(x,y); c.scale(s,s)
    shadow(c,-w/2,-h/2,w,h,h/2,14,sh*a,9); box(c,-w/2,-h/2,w,h,h/2,bg,a)
    text(c,txt,0,0,size,fg,'xb','c',a); c.restore()

class At:
    "local transform: translate, scale, rotate"
    def __init__(s,c,x=0,y=0,sc=1.0,rot=0.0): s.c=c; s.v=(x,y,sc,rot)
    def __enter__(s):
        x,y,sc,rot=s.v; s.c.save(); s.c.translate(x,y); s.c.rotate(rot); s.c.scale(max(sc,1e-3),max(sc,1e-3))
    def __exit__(s,*a): s.c.restore()

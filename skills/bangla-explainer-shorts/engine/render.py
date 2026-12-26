import sys, os, subprocess, re
HOME=os.environ.get('VID_HOME','/tmp/vid'); sys.path.insert(0,HOME+'/project')
import lib
from lib import *
from timing import D
from scenes import SCENES, DUR
WORDS=D['words']
FS,GAP,MAXW,SUB_Y=40,13,640,1096
def _fits(c): return sum(tw(WORDS[j]['w'],FS) for j in c)+GAP*(len(c)-1)+60<=MAXW
def chunks_():
    lines={}
    for i,w in enumerate(WORDS): lines.setdefault(w['line'],[]).append(i)
    out=[]
    for li in sorted(lines):
        ph,cur=[],[]
        for i in lines[li]:
            cur.append(i)
            if re.search(r'[,।?!.…]$',WORDS[i]['w']): ph.append(cur); cur=[]
        if cur: ph.append(cur)
        mg=[]
        for p in ph:
            if mg and (len(p)==1 or len(mg[-1])==1) and len(mg[-1])+len(p)<=4 and _fits(mg[-1]+p): mg[-1]=mg[-1]+p
            else: mg.append(p)
        for p in mg:
            n=len(p); k=max(1,-(-n//4))
            while True:
                sizes=[n//k+(1 if r<n%k else 0) for r in range(k)]; parts=[]; q=0
                for s in sizes: parts.append(p[q:q+s]); q+=s
                if all(_fits(x) for x in parts): break
                k+=1
            out+=parts
    spans=[]
    for k,c in enumerate(out):
        t0=WORDS[c[0]]['t0']; t1=WORDS[c[-1]]['t1']
        nxt=WORDS[out[k+1][0]]['t0'] if k+1<len(out) else t1+1.0
        spans.append((0 if k==0 else t0-0.04, nxt-0.04 if nxt-t1<0.8 else t1+0.4, c))
    return spans
CHUNKS=chunks_()
def subs(c,t):
    for t0,t1,ch in CHUNKS:
        if t0<=t<t1: break
    else: return
    ws=[WORDS[j] for j in ch]; wd=[tw(w['w'],FS) for w in ws]
    total=sum(wd)+GAP*(len(ws)-1); pw,ph=total+46,72
    sc=1.0 if t0<=0 else 0.92+0.08*back(prog(t,t0,0.16))
    al=1.0 if t0<=0 else prog(t,t0,0.07)
    with At(c,360,SUB_Y,sc):
        shadow(c,-pw/2,-ph/2,pw,ph,22,16,0.25*al,8); box(c,-pw/2,-ph/2,pw,ph,22,INK,0.93*al)
        cur=-1
        for k,w in enumerate(ws):
            if w['t0']<=t: cur=k
        if t0<=0: cur=max(cur,0)
        x=-total/2
        for k,w in enumerate(ws):
            cx=x+wd[k]/2
            if k==cur:
                hp=back(prog(t,w['t0'],0.14),2.2); bw=wd[k]+16
                with At(c,cx,0,0.85+0.15*hp): box(c,-bw/2,-27,bw,54,12,BUT,al)
                text(c,w['w'],cx,1,FS,INK,'xb',a=al)
            else: text(c,w['w'],cx,1,FS,WHITE,'xb',a=al*(1 if k<cur else 0.48))
            x+=wd[k]+GAP

TR=0.45
def draw_scene(c,i,t):
    c.save()
    a=SCENES[i][0]; b=SCENES[i+1][0] if i+1<len(SCENES) else DUR
    z=1.0+0.025*prog(t,a,b-a)
    lib.SPAN[:]=[a,b]
    if not SUBS: c.translate(360,630); c.scale(1.05,1.05); c.translate(-360,-540)   # no subtitle: centre the scene in the whole frame
    c.translate(360,600); c.scale(z,z); c.translate(-360,-600)
    SCENES[i][1](c,t); c.restore()
def frame(c,t):
    i=0
    for k,(a,_,_) in enumerate(SCENES):
        if t>=a: i=k
    a,_,tr=SCENES[i]
    c.save(); c.scale(SC,SC)
    if tr and t<a+TR:
        p=eo(prog(t,a,TR)); kind=tr[0]
        if kind=='iris':
            draw_scene(c,i-1,t)
            x,y=tr[1],tr[2]; r=1500*io(prog(t,a,TR))
            c.save(); c.new_path(); c.arc(x,y,r+1,0,7); c.clip(); draw_scene(c,i,t); c.restore()
            c.new_path(); c.arc(x,y,r+1,0,7); stroke(c,WHITE,26*(1-p))
        elif kind in ('up','left'):
            dx,dy=(0,1) if kind=='up' else (1,0)
            c.save(); c.translate(-dx*720*p,-dy*1280*p); c.rectangle(0,0,720,1280); c.clip(); draw_scene(c,i-1,t); c.restore()
            c.save(); c.translate(dx*720*(1-p),dy*1280*(1-p)); c.rectangle(0,0,720,1280); c.clip(); draw_scene(c,i,t); c.restore()
        else:
            c.save(); c.translate(360,600); c.scale(1+1.6*p,1+1.6*p); c.translate(-360,-600); draw_scene(c,i-1,t); c.restore()
            c.push_group(); c.save(); c.translate(360,600); c.scale(0.6+0.4*p,0.6+0.4*p); c.translate(-360,-600); draw_scene(c,i,t); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(clamp(p*1.4))
    else: draw_scene(c,i,t)
    if SUBS: subs(c,t)
    box(c,0,0,720,8,0,INK,0.12); box(c,0,0,720*clamp(t/DUR),8,0,ACC[500])
    c.restore()
def render(t,surf):
    frame(cairo.Context(surf),t); surf.flush()
if __name__=='__main__':
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1080,1920)
    if sys.argv[1]=='still':
        for ts in sys.argv[2:]:
            render(float(ts),s); s.write_to_png(f'{HOME}/out/still_{float(ts):06.2f}.png')
    else:
        k,n=int(sys.argv[2]),int(sys.argv[3]); NF=int(DUR*FPS); per=(NF+n-1)//n
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1080x1920','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p',f'{HOME}/out/part_{k:02d}.mp4'],stdin=subprocess.PIPE)
        for f in range(k*per,min(NF,(k+1)*per)):
            render(f/FPS,s); p.stdin.write(bytes(s.get_data()))
        p.stdin.close(); p.wait()

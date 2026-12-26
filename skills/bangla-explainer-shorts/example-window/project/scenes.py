from art import *
import json
from timing import D, T
DUR=70.0
BN='০১২৩৪৫৬৭৮৯'
def bn(n): return ''.join(BN[int(ch)] if ch.isdigit() else ch for ch in str(n))
def shake(t,t0,d=0.4,amp=9):
    p=prog(t,t0,d); return math.sin(p*38)*amp*(1-p) if 0<p<1 else 0.0

def cabin(c):
    bg(c,LN[100],LN[50])
    for x in (30,690): line(c,[(x,-200),(x,1400)],LN[200],6)
    box(c,-300,880,1320,700,0,LN[200]); box(c,-300,872,1320,14,0,LN[300])

# 1 hook: would you sit beside a square window? ---------------------------
def s_hook(c,t):
    sq=ease(t,T(1,5)-0.12,0.4); ask=T(1,7)-0.1
    cabin(c)
    for x in (-40,760): porthole(c,x,500,200,300,95,t)
    w=lerp(290,360,sq); r=lerp(140,6,sq)
    with At(c,shake(t,T(1,5),0.5,8),0):
        porthole(c,360,500,w,390-30*sq,r,t)
        if sq>0.6:
            for k,(sx,sy) in enumerate(((-1,-1),(1,1))):
                px,py=360+sx*w/2,500+sy*180
                glow(c,px,py,80,0.6+0.4*math.sin(t*9+k))
                crack(c,[(px,py),(px+sx*30,py+sy*22),(px+sx*22,py+sy*58),(px+sx*62,py+sy*86),(px+sx*58,py+sy*130)],ease(t,T(1,6)-0.1+k*0.15,0.7))
    with At(c,110,930,0.55): seat(c,0,0)
    if t<T(1,5)-0.12: headline(c,'আপনার পাশের জানালা',150,t,-0.4,46)
    else: headline(c,'যদি চৌকো হতো?',150,t,T(1,5)-0.12,58,RA[600])
    if t>=ask:
        for i,(lab,col) in enumerate((('বসবো',SR[600]),('কখনো না',RA[600]))):
            x=300+i*220; hot=int((t-ask)*3.4)%2==i
            pill(c,lab,x,810,38,col,WHITE,s=pop(t,ask+i*0.12,0.32)*(1.09 if hot else 0.96),pad=30)

# 2 1954, Comet ------------------------------------------------------------
def datecard(c,x,y,day,month,t,t0):
    p=pop(t,t0,0.36)
    with At(c,x,y,p,0.02*math.sin(t*3+x)):
        card(c,-135,-105,270,210,30,WHITE)
        box(c,-135,-105,270,62,30,RA[600]); box(c,-135,-70,270,27,0,RA[600])
        text(c,month,0,-74,34,WHITE,'bl'); text(c,day,0,14,74,INK,'bl'); text(c,'১৯৫৪',0,76,30,SR[600],'b')
def s_comet(c,t):
    name=T(2,3)-0.1; comet=T(2,7)-0.1; twice=T(2,8)-0.1; brk=T(2,11)-0.1; dead=T(2,13)-0.15
    bg(c,SK[300],SK[50]); sky(c,t,60)
    if t<name:
        k=ease(t,4.62,0.5)
        with At(c,360,470,pop(t,4.7,0.45)):
            card(c,-220,-190,440,380,52,WHITE)
            box(c,-220,-190,440,100,52,RA[600]); box(c,-220,-130,440,40,0,RA[600])
            for x in (-130,130): box(c,x-12,-226,24,70,12,SR[700])
            text(c,'সাল',0,-140,44,WHITE,'bl')
            year=int(lerp(1900,1954,eo(prog(t,4.8,1.0))))
            text(c,bn(year),0,50,150,INK,'bl')
        jet(c,lerp(-420,1150,prog(t,4.6,1.9)),830,0.7,-0.06)
    elif t<twice:
        x=lerp(-380,360,ease(t,name,0.9)); y=520+math.sin(t*2.6)*14
        for k in range(3): line(c,[(x-250-k*40-120,y-30+k*44),(x-250-k*40,y-30+k*44)],WHITE,10,0.9)
        jet(c,x,y,1.02,-0.03)
        headline(c,'দুনিয়ার প্রথম',170,t,name,48,WHITE,INK)
        headline(c,'যাত্রীবাহী জেট',275,t,T(2,5)-0.05,62)
        if t>=comet:
            with At(c,360,800,pop(t,comet,0.36),-0.03): card(c,-210,-72,420,144,44,AM[400]); text(c,'কমেট',0,0,86,INK,'bl')
    elif t<dead:
        headline(c,'দুইবার!',150,t,twice,62,RA[600])
        datecard(c,205,330,'১০','জানুয়ারি',t,twice+0.05); datecard(c,515,330,'৮','এপ্রিল',t,twice+0.3)
        q=ease(t,brk,1.2); y=650
        if t<brk: jet(c,360+shake(t,brk-0.4,0.4,10),y,0.95)
        else:
            jet(c,360-70*q,y+90*q,0.95,-0.22*q,part='back'); jet(c,360+80*q,y+40*q,0.95,0.17*q,part='front')
            for i in range(14):
                an=i*2.4; d=30+170*q*(0.4+(i%4)/5)
                box(c,360+math.cos(an)*d-6,y+math.sin(an)*d*0.8+60*q*q,12+i%3*5,9,3,(SR[500],RA[500],LN[400])[i%3],1-0.5*q)
            headline(c,'মাঝ আকাশে ভেঙে পড়ল',900,t,brk+0.1,40,WHITE,INK)
    else:
        c.rectangle(-700,-500,2120,2280); fill(c,WHITE,0.82*ease(t,dead,0.3))
        headline(c,'প্রাণ হারালেন',230,t,dead,48)
        n=int(round(56*eo(prog(t,T(2,15)-0.2,0.7))))
        text(c,bn(max(n,1)),360,440,200,RA[600],'bl',s=pop(t,T(2,15)-0.2,0.3))
        text(c,'জন মানুষ',360,590,46,INK,'bl')
        for i in range(56):
            col,row=i%14,i//14
            p=ease(t,dead+0.15+i*0.016,0.25)
            if p>0:
                x=106+col*39; yy=690+row*62
                disc(c,x,yy,9*p,SR[600]); box(c,x-11,yy+12,22,28*p,10,SR[600])

# 3 cabin pressure balloon --------------------------------------------------
def s_balloon(c,t):
    air=T(3,3)-0.1; rise=T(3,8)-0.15; bal=T(3,12)-0.1; swell=T(3,15)-0.15; down=T(3,16)-0.1
    up=ease(t,rise,1.6)*(1-ease(t,down,0.9))
    bg(c,mix(SK[50],SK[300],up),mix(LN[50],SK[100],up)); sky(c,t,30,up,y0=90)
    gy=990+420*up; box(c,-300,gy,1320,500,0,SR[200]); box(c,-300,gy,1320,16,0,SR[400])
    cx,cy=360,560; inf=ease(t,swell,0.5)*(1-ease(t,down+0.1,0.6))
    R=190*(1+0.13*inf+0.008*math.sin(t*6)*inf)
    if inf>0.05:
        c.new_path(); c.arc(cx,cy,190,0,TAU); c.set_dash([16,14]); stroke(c,SR[600],5,inf); c.set_dash([])
    disc(c,cx,cy,R+22,SR[800]); disc(c,cx,cy,R+12,WHITE); disc(c,cx,cy,R-8,LN[100])
    # cabin floor and seats inside the cross section
    box(c,cx-R*0.86,cy+R*0.42,R*1.72,16,8,SR[700])
    for sx in (-0.52,0.52):
        with At(c,cx+sx*R,cy+R*0.42-52,0.27): seat(c,0,0)
    rnd=random.Random(5); n=int(10+34*ease(t,air,1.6))
    for i in range(n):
        an=rnd.uniform(0,TAU); d=rnd.uniform(0.15,0.86)*R
        x=cx+math.cos(an)*d+math.sin(t*5+i)*6; y=cy+math.sin(an)*d*0.8-18+math.cos(t*4+i*2)*6
        disc(c,x,y,9,SK[500],0.85)
    if inf>0:
        for k in range(8):
            an=k*TAU/8+0.39
            arrow(c,cx+math.cos(an)*(R+34),cy+math.sin(an)*(R+34),cx+math.cos(an)*(R+34+52*inf),cy+math.sin(an)*(R+34+52*inf),RA[500],13,inf)
    if t>=down and t<down+1.0:
        for k in range(8):
            an=k*TAU/8+0.39
            arrow(c,cx+math.cos(an)*(R+90),cy+math.sin(an)*(R+90),cx+math.cos(an)*(R+40),cy+math.sin(an)*(R+40),SR[600],13,1-prog(t,down+0.5,0.5))
    # altitude gauge
    card(c,628,330,66,480,33,WHITE); box(c,648,356,26,400,13,LN[200])
    box(c,648,756-380*up-16,26,380*up+16,13,AM[500])
    with At(c,661,756-380*up-14,0.13): jet(c,0,0,1.0,-0.25*(1 if t<down else -1)*(1 if 0.05<up<0.95 else 0),windows=False)
    if t<rise: headline(c,'ভেতরে চেপে রাখা বাতাস',160,t,air,44)
    elif t<bal: headline(c,'বিমান উপরে উঠছে',160,t,rise,48)
    elif t<down: headline(c,'গা ফুলে ওঠে, বেলুনের মতো',160,t,bal,42,RA[600])
    else: headline(c,'নামলে আবার চুপসে যায়',160,t,down,44,SR[700])
    if t>=swell and t<down: headline(c,'একটু ফোলে',900,t,swell,38,WHITE,INK,x=250)

# 4 stress gathers at corners, chips packet ----------------------------------
def packet(c,cx,cy,t,tear):
    W_,H_=340,430
    def body():
        pts=[(-W_/2,-H_/2)]
        for i in range(1,18): pts.append((-W_/2+i*W_/17,-H_/2+(18 if i%2 else 0)))
        for i in range(17,-1,-1): pts.append((-W_/2+i*W_/17,H_/2-(18 if i%2 else 0)))
        return pts
    notch=(0,-H_/2+18)
    seam=[notch,(14,-130),(-10,-60),(16,10),(-8,90),(10,150),(0,H_/2)]
    yb=seam[1:]
    for side in (-1,1):
        with At(c,cx+side*tear*70,cy+tear*20,1.0,side*tear*0.2):
            c.save(); c.new_path()
            edge=[(0,-260)]+seam+[(0,260)]
            c.move_to(*edge[0])
            for p in edge[1:]: c.line_to(*p)
            c.line_to(side*260,260); c.line_to(side*260,-260); c.close_path(); c.clip()
            poly(c,body(),AM[500])
            box(c,-W_/2,-60,W_,130,0,RA[500]); text(c,'চিপস',0,6,92,WHITE,'bl')
            for k in range(5): ell(c,-110+k*55,130+(k%2)*24,30,21,0.5*k); fill(c,AM[200])
            line(c,[(-W_/2+24,-150),(-W_/2+24,150)],WHITE,14,0.6)
            c.restore()
            if tear>0.02: line(c,seam,SR[800],4,0.8)
def s_stress(c,t):
    crowd=T(4,3)-0.15; corner=T(4,5)-0.1; chips=T(4,6)-0.15; notch=T(4,9)-0.1; rip=T(4,12)-0.1
    bg(c,LN[50],LN[100])
    if t<chips:
        headline(c,'টানটা কোথায় যায়?',160,t,21.95,50)
        card(c,40,300,640,560,48,WHITE)
        flowlines(c,360,580,230,230,6,t,ease(t,22.0,0.5),5,285)
        box(c,245,465,230,230,8,SK[200]); rr(c,245,465,230,230,8); stroke(c,SR[800],8)
        if t>=crowd:
            k=ease(t,crowd,0.4)
            for x in (245,475):
                for y in (465,695): glow(c,x,y,86,k*(0.75+0.25*math.sin(t*11+x+y)))
        if t>=corner: headline(c,'কোণায় ভিড় করে!',920,t,corner,46,RA[600])
    else:
        headline(c,'যেমন চিপসের প্যাকেট',160,t,chips,48)
        tear=ease(t,rip,0.55)
        packet(c,360,600,t,tear)
        if t>=notch and t<rip:
            glow(c,360,403,95,0.9)
            with At(c,360,315+math.sin(t*9)*9,pop(t,notch,0.3)): arrow(c,0,-60,0,40,RA[700],18)
            headline(c,'ছোট্ট খাঁজ',905,t,notch,44,WHITE,INK)
        if t>=rip:
            headline(c,'ফড়ফড়!',905,t,rip,66,RA[600])

# 5 quiz --------------------------------------------------------------------
def fus(c,which,p):
    "little fuselage diagram for the quiz cards"
    jet(c,0,0,0.42,roof=False)
    if which==0:
        disc(c,-28,-2,30,AM[400],0.45); c.new_path(); c.arc(-28,-2,30+4*math.sin(p*7),0,TAU); stroke(c,RA[600],6)
    else:
        box(c,6,-26,24,9,3,SR[900]); c.new_path(); c.arc(18,-22,30+4*math.sin(p*7),0,TAU); stroke(c,RA[600],6)
def s_quiz(c,t):
    first=T(5,2)-0.1; o1=T(5,6)-0.1; o2=T(5,9)-0.15; n3,n2,n1=T(5,13),T(5,14),T(5,15)
    bg(c,AM[100],AM[50])
    for i in range(22):
        x=(i*181)%720; y=1320-((t*(34+i%5*12)+i*131)%1420)
        text(c,'?',x,y,40+(i%4)*17,AM[600],'bl',a=0.16)
    headline(c,'কুইজ!',115,t,T(5,0)-0.1,60,RA[600])
    if echoes('কুইজ!') and t<first:      # the headline is left out (the subtitle says it), so fill the wait with a big mark
        with At(c,360,540,pop(t,T(5,0)-0.1,0.4)): disc(c,0,0,170,WHITE); text(c,'?',0,0,220,RA[600],'bl')
    with At(c,360,240,pop(t,first,0.4)):
        card(c,-312,-66,624,132,44); text(c,'প্রথম ফাটল কোথায়?',0,0,50,INK,'bl')
    for i,(lab,t0) in enumerate((('যাত্রীর জানালা',o1),('ছাদের অ্যান্টেনার জানালা',o2))):
        y=455+i*260
        pulse=(t>=n3 and int((t-n3)*3.2)%2==i)
        with At(c,360,y,pop(t,first+0.25+i*0.15,0.4)*(1+0.035*pulse)):
            card(c,-312,-112,624,224,46,AM[200] if pulse else WHITE)
            disc(c,-256,-52,36,INK); text(c,'ক' if i==0 else 'খ',-256,-52,40,WHITE,'bl')
            if t>=t0:
                with At(c,30,-24,ease(t,t0,0.3)): fus(c,i,t)
                text(c,lab,0,72,38,INK,'bl')
            else: text(c,'?',0,0,110,SR[400],'bl')
    for num,t0,t1 in (('৩',n3,n2),('২',n2,n1),('১',n1,38.05)):
        if t0<=t<t1:
            p=prog(t,t0,t1-t0)
            disc(c,360,935,74,WHITE)
            c.new_path(); c.arc(360,935,74,-math.pi/2,-math.pi/2+TAU*(1-p)); stroke(c,RA[500],15)
            text(c,num,360,935,92,INK,'bl',s=pop(t,t0,0.3))

# 6 reveal: the roof antenna window -----------------------------------------
def s_reveal(c,t):
    many=T(6,2)-0.15; no=T(6,6)-0.1; but=T(6,9)-0.15; sq=T(6,12)-0.15
    bg(c,SK[200],SK[50]); sky(c,t,18,0.8)
    if t<many:
        z=ease(t,38.4,0.9)
        with At(c,360,620,lerp(1.0,3.4,z)):
            jet(c,lerp(0,-37,z),lerp(0,53,z),1.0)
        if z>0.5:
            px,py=360,620
            glow(c,px,py,120,0.7+0.3*math.sin(t*9))
            crack(c,[(px+54,py-4),(px+100,py+10),(px+138,py-6),(px+190,py+14),(px+240,py)],ease(t,38.8,0.8),lw=10)
        headline(c,'ছাদের ওপরে!',170,t,38.1,70,RA[600])
    elif t<but:
        jet(c,360,590,1.0)
        headline(c,'অনেকে ভাবেন…',170,t,many,50,WHITE,INK)
        c.new_path(); c.arc(330,586,128,0,TAU); stroke(c,AM[600],10,ease(t,T(6,4)-0.1,0.3))
        pill(c,'যাত্রীর জানালা',330,780,40,WHITE,INK,s=pop(t,T(6,4)-0.1,0.3))
        cross(c,330+shake(t,no),590,92,prog(t,no,0.4),RA[600],24)
        if t>=no:
            pill(c,'আসলে তা না',360,900,46,RA[600],WHITE,s=pop(t,no,0.3))
            arrow(c,395,390,388,520,SR[700],16,ease(t,no+0.3,0.3)); pill(c,'ফাটল শুরু এখানে',395,340,34,INK,WHITE,s=pop(t,no+0.35,0.3))
    else:
        headline(c,'তবে দোষটা একই',170,t,but,52)
        for i,(lab,x,w,h) in enumerate((('যাত্রীর জানালা',195,150,190),('অ্যান্টেনার জানালা',525,200,130))):
            with At(c,x,560,pop(t,but+0.15+i*0.2,0.4)):
                card(c,-150,-190,300,380,44,WHITE)
                box(c,-w/2,-h/2-25,w,h,16,SK[300] if i==0 else LN[300]); rr(c,-w/2,-h/2-25,w,h,16); stroke(c,SR[800],7)
                text(c,lab,0,140,29,INK,'bl')
                if t>=sq:
                    for dx in (-w/2,w/2):
                        for dy in (-h/2-25,h/2-25): glow(c,dx,dy,48,ease(t,sq+i*0.15,0.3)*(0.8+0.2*math.sin(t*10)))
        if t>=sq:
            headline(c,'চৌকোমতো কোণা',880,t,sq,60,RA[600])

# 7 water tank test ---------------------------------------------------------
def s_tank(c,t):
    body=T(7,3)-0.15; water=T(7,5)-0.15; dunk=T(7,7)-0.2; again=T(7,8)-0.1; burst=T(7,11)-0.05; from_=T(7,14)-0.15
    bg(c,LN[50],SR[50]); box(c,-300,930,1320,600,0,SR[200]); box(c,-300,930,1320,14,0,SR[400])
    shadow(c,40,370,640,560,34,26,0.18,14)
    level=ease(t,water-0.3,0.9)
    box(c,40,370,640,560,34,WHITE,0.75)
    wy=920-500*level
    fy=lerp(345,640,ease(t,dunk,0.8))
    def plane_in():
        br=(1+0.018*math.sin((t-again)*11)) if again<=t<burst else 1.0
        with At(c,360+shake(t,burst,0.6,16),fy,br):
            jet(c,0,0,0.86,roof=True)
            box(c,86,-34,34,40,6,SK[800]); rr(c,86,-34,34,40,6); stroke(c,SR[900],3)
    plane_in()
    c.save(); rr(c,40,370,640,560,34); c.clip()
    c.move_to(30,wy)
    for i in range(0,681,20): c.line_to(30+i,wy+math.sin(i/55+t*4)*7)
    c.line_to(720,940); c.line_to(30,940); c.close_path(); fill(c,SK[400],0.42)
    for i in range(22):
        x=70+(i*97)%580; y=920-((t*(60+i%4*22)+i*83)%max(40,920-wy))
        c.new_path(); c.arc(x,y,4+i%3*3,0,TAU); stroke(c,WHITE,3,0.8*level)
    c.restore()
    rr(c,40,370,640,560,34); stroke(c,SR[700],10)
    bx,by=360+88*0.86+14,fy-14*0.86
    if t>=burst:
        k=ease(t,burst,0.7)
        glow(c,bx,by,150,1-0.45*k)
        for i,pts in enumerate((((0,0),(34,-22),(62,-14),(104,-44)),((0,0),(-30,26),(-22,54),(-66,82)),((0,0),(36,30),(78,34),(112,66)),((0,0),(-38,-18),(-80,-6),(-128,-30)))):
            crack(c,[(bx+x,by+y) for x,y in pts],ease(t,burst+i*0.05,0.45),lw=8)
        for i in range(26):
            an=-math.pi/2+(i-13)*0.13; d=40+260*k*(0.3+(i%5)/6)
            c.new_path(); c.arc(bx+math.cos(an)*d,by+math.sin(an)*d-40*k,7+i%3*4,0,TAU); stroke(c,SK[700],4,1-0.7*k)
    # pressure cycle counter
    if again-0.1<=t<burst:
        pass
        with At(c,360,265,pop(t,again-0.1,0.3)):
            card(c,-270,-62,540,124,40,WHITE); text(c,'ওড়া আর নামার মতো চাপ',0,0,38,INK,'bl')
        ang=-math.pi*0.9+math.pi*1.2*(0.5+0.5*math.sin((t-again)*11))
        disc(c,610,390,52,WHITE); c.new_path(); c.arc(610,390,52,0,TAU); stroke(c,SR[800],7)
        line(c,[(610,390),(610+36*math.cos(ang),390+36*math.sin(ang))],RA[600],8); disc(c,610,390,8,INK)
    if t<water: headline(c,'ইঞ্জিনিয়ারদের পরীক্ষা',135,t,45.6,48)
    elif t<again: headline(c,'পানির ট্যাংকে আস্ত কমেট',160,t,water,44)
    elif t<burst: headline(c,'বারবার চাপ',140,t,again,50,SR[700])
    elif t<from_: headline(c,'ফেটে গেল!',170,t,burst,72,RA[600])
    else:
        headline(c,'চৌকোমতো জানালার',150,t,from_,46,WHITE,INK)
        headline(c,'কোণা থেকে!',255,t,from_+0.3,60,RA[600])
        pill(c,'জরুরি দরজার জানালা',360,985,32,INK,WHITE,s=pop(t,from_+0.5,0.3))
        arrow(c,bx+4,950,bx,by+70,SR[800],14,ease(t,from_+0.6,0.3))

# 8 round vs square, today's windows ----------------------------------------
def s_round(c,t):
    stay=T(8,3)-0.2; around=T(8,8)-0.1; so=T(8,13)-0.15; rnd_=T(8,18)-0.15
    bg(c,SK[50],LN[50])
    if t<so:
        for i,(lab,r,y,col) in enumerate((('চৌকো কোণা',6,350,RA[600]),('গোল কোণা',95,715,SR[600]))):
            k=pop(t,54.75+i*0.2,0.4)
            foc=1.0 if (i==1 or t<stay-0.2) else 1-0.55*ease(t,around,0.3)
            with At(c,360,y,k):
                card(c,-320,-168,640,336,44,WHITE)
                c.save(); rr(c,-320,-168,640,336,44); c.clip()
                flowlines(c,0,18,190,190,r,t*(1.6 if i else 1.0),1.0,4,330)
                rr(c,-95,-77,190,190,max(r,6)); fill(c,SK[200]); rr(c,-95,-77,190,190,max(r,6)); stroke(c,SR[800],8)
                c.restore()
                if i==0:
                    for x in (-95,95):
                        for yy in (-77,113): glow(c,x,yy,64,0.8+0.2*math.sin(t*10+x))
                pill(c,lab,-190,-150,30,col,WHITE)
                if i==0 and t>=around: cross(c,250,-90,34,prog(t,around,0.4),RA[600],14)
                if i==1 and t>=around: badge(c,250,-90,True,t-around,40)
        if t<stay: headline(c,'এবার দেখুন তফাত',115,t,54.75,44)
        elif t<around: headline(c,'টান জমতে পারে না',115,t,stay,46,SR[700])
        else: headline(c,'চারপাশ দিয়ে সরে যায়',115,t,around,44,SR[700])
    else:
        sky(c,t,70)
        pan=ease(t,so,2.6)
        with At(c,360,560,lerp(1.05,2.5,pan)):
            jet(c,lerp(0,-10,pan),0,1.05,squarish=False,roof=False)
        headline(c,'তাই এখন যাত্রীবাহী বিমানের',150,t,so,40,WHITE,INK)
        headline(c,'জানালা গোলমতো',260,t,rnd_-0.3,62,SR[700])
        if t>=rnd_:
            with At(c,360,850,pop(t,rnd_,0.4)):
                porthole(c,0,0,150,200,74,t)
            badge(c,515,850,True,t-rnd_-0.25,44)

# 9 like, subscribe, thank the round corner ----------------------------------
def thumb_icon(c,x,y,s,col):
    with At(c,x,y,s):
        box(c,-34,-4,18,40,6,col)
        c.new_path(); c.move_to(-10,0); c.curve_to(2,-8,6,-22,6,-36); c.curve_to(20,-40,26,-26,20,-10); c.line_to(34,-10)
        c.curve_to(44,-8,42,8,36,10); c.curve_to(42,18,36,28,30,28); c.curve_to(32,38,22,38,14,36); c.line_to(-10,34); c.close_path(); fill(c,col)
def bell(c,x,y,col,ang):
    with At(c,x,y,1.0,ang):
        c.new_path(); c.move_to(-30,18); c.curve_to(-18,6,-24,-30,0,-30); c.curve_to(24,-30,18,6,30,18); c.close_path(); fill(c,col)
        disc(c,0,27,8,col); disc(c,0,-32,5,col)
def tap(c,x,y,t,t0):
    p=prog(t,t0,0.45)
    if 0<p<1:
        c.new_path(); c.arc(x,y,20+84*p,0,TAU); stroke(c,SR[500],9,1-p)
        disc(c,x,y,24*(1-p),SR[300],0.85)
def heart(c,x,y,s,col,a=1.0):
    with At(c,x,y,s):
        c.new_path(); c.move_to(0,18); c.curve_to(-40,-8,-22,-42,0,-18); c.curve_to(22,-42,40,-8,0,18); c.close_path(); fill(c,col,a)
def s_end(c,t):
    like=T(9,2); subw=T(9,4); nxt=T(9,6)-0.1; round_=T(9,12)-0.15; thanks=T(9,15)-0.1
    liked=t>=like+0.25; sub=t>=subw+0.3
    cabin(c)
    for x in (-40,760): porthole(c,x,520,200,300,95,t)
    z=ease(t,nxt,0.8)
    porthole(c,360,lerp(620,520,z),lerp(250,320,z),lerp(320,420,z),lerp(122,156,z),t)
    with At(c,110,935,0.52): seat(c,0,0)
    if t<nxt:
        headline(c,'ভালো লাগলে',130,t,63.45,50)
        with At(c,190,270,pop(t,like-0.2,0.35)*(1+0.12*math.sin(math.pi*prog(t,like+0.25,0.35)))):
            card(c,-135,-60,270,120,60,AM[400] if liked else WHITE)
            thumb_icon(c,-68,-2,1.0,INK); text(c,'লাইক',38,0,42,INK,'bl')
        with At(c,495,270,pop(t,subw-0.15,0.35)*(1+0.1*math.sin(math.pi*prog(t,subw+0.3,0.35)))):
            card(c,-160,-60,320,120,60,INK if sub else RA[600])
            bell(c,-108,-2,AM[400] if sub else WHITE,0.45*math.sin(t*28)*(1-prog(t,subw+0.3,0.9)) if sub else 0)
            text(c,'সাবস্ক্রাইবড' if sub else 'সাবস্ক্রাইব',34,0,36,WHITE,'bl')
        tap(c,200,285,t,like+0.25); tap(c,500,285,t,subw+0.3)
    else:
        headline(c,'পরের বার জানালার পাশে',140,t,nxt,44)
        if t>=round_:
            for dx,dy in ((-1,-1),(1,-1),(-1,1),(1,1)):
                glow(c,360+dx*115,520+dy*165,70,ease(t,round_,0.3)*(0.7+0.3*math.sin(t*8)),AM[400])
            headline(c,'গোল কোণাটাকে',245,t,round_,48,WHITE,INK)
        if t>=thanks:
            headline(c,'একটা ধন্যবাদ!',850,t,thanks,58,RA[600])
            for i in range(9):
                p=((t-thanks)*0.9+i/9)%1
                heart(c,120+i*60+math.sin(i*3+t*3)*14,800-p*520,0.6+0.25*(i%3),RA[400],ease(t,thanks,0.2)*(1-p))

SCENES=[(0.0,s_hook,None),(4.6,s_comet,('zoom',)),(13.88,s_balloon,('left',)),(21.75,s_stress,('up',)),
 (27.85,s_quiz,('iris',360,600)),(38.02,s_reveal,('zoom',)),(45.5,s_tank,('left',)),(54.65,s_round,('up',)),(63.35,s_end,('iris',360,620))]

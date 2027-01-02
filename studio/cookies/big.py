# big places: festival, stadium, map room, factory, moon. Needs rooms.py loaded first
BOXY=lambda c,s=1:None
def extra_(x,y,z,c,sk,hc,s=1,r=0,up=0):      # tiny simple townsperson for far crowds (real characters stand in front)
    e=E((x,y,z),None,(0,0,r),s); rb((0,0,1.1),(1.0,.55,1.1),c,.06,par=e,seg=2); rb((0,0,.3),(.95,.5,.65),"2f3d5c",.04,par=e,seg=2); cyl((0,0,2.0),.36,.66,sk,bev=.12,par=e,n=18); ball((0,.05,2.28),.42,hc,(1,1,.62),e,12); [rb((g*.72,0,1.25+.45*up),(.42,.42,1.0),c,.05,(0,g*-18*up,0),e,2) for g in (-1,1)]; [ball((g*.13,-.35,2.02),.055,"0a0a0a",(.8,.3,1.2),e,8) for g in (-1,1)]; rb((0,-.36,1.84),(.16,.02,.05),"0a0a0a",.01,par=e,seg=1)
SKS=[v for v in SKIN.values()]; CLS=("e2574c","5d9fe0","f4bf4f","7cc35a","8d84cf","ef7d6a","3fa6a0","fffaf0","e27d92","f4a04a"); HCS=("3a2622","8a5a3a","1f191b","e0a24a","b9693a","5a3a2a")
def crowd_row(n,x0,x1,y,z,seed,s=1,r=0): q=random.Random(seed); [extra_(x0+(x1-x0)*(i+.5)/n,y,z,q.choice(CLS),q.choice(SKS),q.choice(HCS),s,r,q.random()<.4) for i in range(n)]
def stall(x,y,c,t_,r=0,seed=0):
    e=E((x,y,0),None,(0,0,r)); rb((0,0,1.1),(4.4,1.8,2.2),c,.07,par=e); [rb((-1.76+i*.88,-.92,1.1),(.8,.08,1.8),("fffaf0",c)[i%2],.03,par=e) for i in range(5)]; rb((0,0,2.3),(4.8,2.1,.2),WD,.06,par=e); [rb((g*2.15,b,3.6),(.16,.16,2.6),"fffaf0",.03,par=e) for g in (-1,1) for b in (-.8,.8)]; rb((0,.85,3.5),(4.2,.1,2.4),"f6e3c0",.03,par=e)
    for i in range(8): u=-2.1+i*.6; cc="fffaf0" if i%2 else c; rb((u,0,5.15),(.6,2.9,.14),cc,.03,(14,0,0),e); cyl((u,-1.42,4.72),.3,.08,cc,bev=.02,rot=(90,0,0),par=e,n=16)
    rb((0,-1.3,5.75),(3.3,.18,.85),NV,.08,par=e); text(t_,(0,-1.42,5.75),.5,"ffe08a",par=e,ex=.03,bev=.01); q=random.Random(seed); [ball((-1.7+i*.58,-.3+(i%2)*.45,2.62),.24,q.choice(CLS),par=e,n=14) for i in range(7)]; [rb((-1.5+i*1.0,.7,3.4+j*.8),(.55,.14,.55),q.choice(CLS),.06,par=e) for i in range(4) for j in range(2)]
def wheel(x,y,R_=11,h=13.5):      # Ferris wheel, returns the turning part and its cabins
    e=E((x,y,h)); [tube([(R_*q*cos(a),g*.8,R_*q*sin(a)) for a in [i*pi/24 for i in range(49)]],.17,(CO,"fffaf0")[q<1],e) for g in (-1,1) for q in (1,.72)]; n=12
    for i in range(n): a=i*2*pi/n; [tube([(0,g*.8,0),(R_*cos(a),g*.8,R_*sin(a))],.09,"fffaf0",e) for g in (-1,1)]; ball((R_*cos(a),-1.0,R_*sin(a)),.3,GLOW("ffe08a",1.5),par=e,n=12)
    cyl((0,0,0),1.1,2.2,GOLD,bev=.15,rot=(90,0,0),par=e); cb=[]
    for i in range(n): a=i*2*pi/n; c=E((R_*cos(a),0,R_*sin(a)),e); cl_=CLS[i%8]; rb((0,0,-1.5),(1.8,1.4,1.0),cl_,.2,par=c); cyl((0,0,-.35),1.15,.3,cl_,.5,.08,par=c,n=24); [rb((g*.75,0,-.8),(.1,.1,.9),"fffaf0",.02,par=c) for g in (-1,1)]; cb.append(c)
    for g in (-1,1): [tube([(x,y+g*1.6,h),(x+b*6,y+g*2.2,0)],.34,BL) for b in (-1,1)]
    return e,cb
def tents(y,L): [(cyl((x,y,2.2*s),3.2*s,4.4*s,c,bev=.05,n=28),cyl((x,y,5.9*s),3.9*s,3.0*s,c2,.12,.08,n=28),ball((x,y,7.5*s),.3*s,GOLD,n=12),[rb((x+3.25*s*sin(a),y-3.25*s*cos(a),2.2*s),(.75*s,.1,4.3*s),"fffaf0",.03,(0,0,math.degrees(a))) for a in [i*pi/5-.94 for i in range(4)]]) for x,s,c,c2 in L]
def festival(wc=True):
    rb((0,20,-.3),(140,110,.6),"8fcf72",.02); rb((0,4,.0),(70,26,.12),"efd9b0",.03); [rb((x,4-12+y*3.2,.05),(.05,3.1,.06),"dcc193",.01) for x in range(-33,34,3) for y in range(9)]; [rb((0,-8+y*3.2,.05),(68,.05,.06),"dcc193",.01) for y in range(9)]
    for i,(x,c,t_) in enumerate(((-17.5,CO,"CANDY"),(-11.5,BL,"DRINKS"),(-5.5,"7cc35a","TOYS"),(6.0,GOLD,"CORN"),(12,"8d84cf","GAMES"),(18,CO,"CAKES"))): stall(x,12.5,c,t_,0,i)
    global FW,FWC; FW,FWC=wheel(1.5,27); tents(24,((-20,1.15,CO,CO),(-11.5,.9,BL,BL),(17,1.1,GOLD,GOLD)))
    [tree((x,y,0),s,k%3) for k,(x,y,s) in enumerate(((-26,15,1.2),(-29,24,1.5),(25,16,1.25),(28,25,1.5),(10,22,1.0),(-5,21,.95),(23,33,1.4)))]
    q=random.Random(4); [tower(x+q.uniform(-1,1),52+q.uniform(-3,8),8.5,8,15+(i*7%5)*4.5,("e9c98a","d98f7a","8fb0d9","a6cf9a","c9a0d0")[i%5],0,i) for i,x in enumerate(range(-50,51,10))]
    [bunting((-22+i*11,2.5+(i%2)*3,8.6),(-11+i*11,5.5-(i%2)*3,8.6),1.2,13) for i in range(4)]; [(cyl((-22+i*11,2.5+(i%2)*3,4.3),.14,8.6,"fffaf0",bev=.03),ball((-22+i*11,2.5+(i%2)*3,8.75),.3,GOLD,n=14)) for i in range(5)]
    for i,(x,y,rt) in enumerate(((-18.5,9.2,170),(-15.6,9.4,195),(-8.6,10.0,150),(-4.4,9.6,180),(4.2,9.8,200),(7.6,9.5,170),(12.6,9.9,185),(17,9.4,160),(-11.5,16,20),(9,17,-15),(21,8.5,120),(-22.5,10,210))): extra_(x,y,.06,CLS[(i*3)%10],SKS[i%5],HCS[i%6],1.72,rt,i%4==0)
    for x,y,i in ((-9.5,8.6,0),(9.0,8.4,1),(14.5,7.2,2)): balloons(x,y,i)
def balloons(x,y,i=0,h=5.4): [(ball((x+a,y+b,h+c),.62,M(CLS[(i*3+k)%10],.18,.5),(1,1,1.2),n=20),tube([(x+a,y+b,h+c-.72),(x+a*.3,y,3.2),(x,y,.5)],.02,"fffaf0")) for k,(a,b,c) in enumerate(((-.6,0,0),(.6,.1,.1),(0,.2,.9),(-.1,-.3,-.5)))]; rb((x,y,.35),(.5,.5,.5),NV,.08)
def toilets(x,y): # the blue cabins our table ends up behind
    for i in range(4): e=E((x+i*2.7,y,0)); rb((0,0,2.7),(2.4,2.4,5.2),"4f9fd6",.12,par=e); rb((0,0,5.5),(2.6,2.6,.45),"fffaf0",.14,par=e); rb((0,-1.2,2.5),(1.8,.1,4.3),"7fc0ea",.05,par=e); rb((.6,-1.28,2.5),(.14,.12,.5),NV,.03,par=e); rb((0,-1.27,4.1),(.95,.06,.7),"fffaf0",.04,par=e); text("WC",(0,-1.32,4.1),.42,NV,par=e,ex=.01,bev=.004); [rb((g*.2,-1.27,1.2+.22*k),(.9,.04,.08),"4f9fd6",.01,par=e) for g in (0,) for k in range(3)]
def cookietable(x=0,y=0): # our striped table with cookies
    e=E((x,y,0)); rb((0,0,2.3),(6,2.1,.2),WD,.07,par=e); [rb((-2.7+i*.6,-1.06,1.85),(.6,.08,.9),("ef9a9a","fffaf0")[i%2],.03,par=e) for i in range(10)]; [cyl((-2.7+i*.6,-1.05,1.4),.3,.06,("ef9a9a","fffaf0")[i%2],bev=.02,rot=(90,0,0),par=e,n=16) for i in range(10)]; [rb((a*2.7,b*.8,1.1),(.22,.22,2.2),WDD,.04,par=e) for a in (-1,1) for b in (-1,1)]
    for g in (-1.6,1.6): rb((g,0,2.45),(2.2,1.4,.1),"c6d3da",.04,par=e); [obj(cmesh()[0],None,e,(g-.72+.48*(i%4),-.3+.5*(i//4),2.56+.0*i),(4,0,i*50),.3) for i in range(8)]; [obj(cmesh()[0],None,e,(g-.45+.48*i,-.05,2.68),(4,0,i*50),.3) for i in range(3)]
    return e
def stadium():
    rb((0,0,-.3),(90,70,.6),"3f9a54",.02); [rb((-30+i*7.5,4,.02),(3.75,44,.05),"52b266",.01) for i in range(9)]; rb((0,4,.06),(60,.25,.04),"fffaf0",.01); tube([(6*cos(a),4+6*sin(a),.07) for a in [i*pi/20 for i in range(41)]],.11,"fffaf0")
    for r in range(8): z=1.9+r*1.45; y=23+r*2.0; rb((0,y,z/2),(72,2.0,z),("5d7fb8","6f92c9")[r%2],.03); rb((0,y-1.02,z-.05),(72,.08,.16),"fffaf0",.02); crowd_row(36,-33,33,y-.1,z,r,.86)
    rb((0,21.6,1.2),(74,.5,2.4),NV,.06); [(rb((-31+i*8.9,21.3,1.25),(8.3,.1,1.7),(CO,TL,GOLD,BL)[i%4],.05),text(("GO TEAM!","LEO'S COOKIES","SNACKS","GOAL!")[i%4],(-31+i*8.9,21.2,1.25),.85,"fffaf0",ex=.02,bev=.006)) for i in range(8)]
    rb((0,40,19.5),(22,1,7.6),NV,.25); rb((0,39.4,19.5),(20.8,.3,6.5),"14223c",.1); text("HOME  2",(-5.3,39.1,20.9),1.7,GLOW("ffe08a",1.6),ex=.03,bev=.01); text("AWAY  2",(5.3,39.1,20.9),1.7,GLOW("ffe08a",1.6),ex=.03,bev=.01); global SBT; SBT=text("01:00",(0,39.1,18.0),2.4,GLOW("ff6a5a",1.8),ex=.03,bev=.01); [cyl((g*8,40.3,9),.5,18,"8fa3af",bev=.05) for g in (-1,1)]
    for g in (-1,1): cyl((g*27,39,14),.5,28,"c6d3da",bev=.05); rb((g*27,38.6,28.5),(7.5,.8,4.2),NV,.15); [ball((g*27-2.7+i*1.8,38.0,27.4+j*2.1),.72,GLOW("fffbe6",2.5),(1,.3,1),n=14) for i in range(4) for j in range(2)]
    for g in (-1,1):
        for r in range(6): z=1.9+r*1.45; x=g*(37+r*2); rb((x,2,z/2),(2.0,40,z),("5d7fb8","6f92c9")[r%2],.03); [extra_(x,-16+i*1.9,z,CLS[(i*3+r)%10],SKS[(i+r)%5],HCS[(i*2+r)%6],.86,g*-90*-1,(i+r)%3==0) for i in range(19)]
    [(rb((g*19,19.2,2.2),(.2,.2,4.2),"fffaf0",.04)) for g in ()]
def maproom():
    room("f1c7a0","e9d9bd","c98f63",MTD,strip="2f6a5c",ceil="f6ecd6")
    rb((-.6,6.9,5.7),(12.4,.3,6.9),WD,.12); rb((-.6,6.76,5.7),(11.8,.14,6.3),"a9dcf2",.05); q=random.Random(2)
    melt([((-.6+a,6.7,5.7+b),s_,(1,.06,.8)) for a,b,s_ in ((-4,1.2,1.6),(-2.4,.2,1.9),(-3.6,-1.2,1.5),(-.6,1.1,1.7),(.6,-.6,1.9),(2.4,.9,1.8),(3.9,-.4,1.6),(2.4,-1.6,1.1),(4.4,1.4,1.1))],M("9fd08a",.7,0),None,.07,4)
    [tube([(-5+.5*i,6.57,z0+.45*sin(i*.6+z0)) for i in range(18)],.05,"fffaf0") for z0 in (4.9,6.3)]; tube([(-.4+.3*sin(i*.7),6.57,3.9+.3*i) for i in range(12)],.05,"fffaf0"); global PINS; PINS=[]
    for i in range(46): x,z=-5.6+(i*3.77)%10.1,3.6+(i*1.93)%4.3; p=E((x,6.5,z)); cyl((0,.02,.0),.03,.3,"c6d3da",bev=.005,rot=(90,0,0),par=p,n=8); ball((0,-.15,0),.15,(CO,GOLD,BL,TL)[i%4],par=p,n=14); PINS.append(p)
    sign_(-.6,6.85,9.35,6.4,.95,TLD,"OUR SHOPS",.58); clock_(7.4,8.0,9,0); rb((7.4,6.95,5.9),(1.5,.06,1.8),"fffaf0",.03); rb((7.4,6.9,6.6),(1.5,.06,.44),CO,.03); text("MAY",(7.4,6.85,6.6),.34,"fffaf0",ex=.01,bev=.004); [rb((6.87+.177*(i%7),6.9,6.16-.22*(i//7)),(.12,.03,.13),"cfd8df" if i>16 else CO,.01) for i in range(28)]
    rb((8.9,6.2,2.0),(3.6,1.2,4.0),WD,.08); [rb((7.5+.33*i,5.6,1.0+1.25*j),(.26,.3,.85+.1*(i*3%3)),CLS[(i+j*3)%10],.03) for i in range(9) for j in range(2)]; plant_(-9.3,5.4)
    rb((0,.4,1.15),(9.6,2.4,2.3),TLD,.08); rb((0,.4,2.42),(10.2,2.9,.24),WD,.09); [rb((-3.2+i*3.2,-.84,1.15),(2.9,.08,1.8),"2f7a72",.05) for i in range(3)]
    phone_(3.4,.1,2.55); [rb((-3.6,.2,2.6+.14*i),(1.7,1.2,.12),("fffaf0","d8ecff","fff3c4")[i%3],.02,(0,0,i*7-8)) for i in range(5)]; cyl((-1.9,.9,2.95),.3,.8,NV,bev=.06,n=24); [tube([(-1.9+.1*i,.9,3.1),(-1.9+.22*i,.9,4.0)],.05,(CO,GOLD,BL)[i+1]) for i in (-1,0,1)]; rb((.6,-.2,2.56),(1.5,1.1,.06),"fffaf0",.02,(0,0,6)); [lamp_(x,.4,c) for x,c in ((-5,GOLD),(5,GOLD))]
def plant_(x,y,s=1): e=E((x,y,0),None,(0,0,0),s); cyl((0,0,.8),.6,1.5,"c9684a",.8,.08,par=e); [ball((.55*cos(i*1.26),.55*sin(i*1.26),2.6+.5*(i%3)),.34,("3f9a54","5fb45a")[i%2],(.55,.3,3.0),e,18,(math.degrees(.45*sin(i*1.26))*-1,math.degrees(.45*cos(i*1.26)),i*72)) for i in range(7)]
def phone_(x,y,z): e=E((x,y,z)); rb((0,0,.25),(1.4,1.1,.5),CO,.14,par=e); [cyl((-.28+.28*(i%3),-.18+.22*(i//3)-.1,.52),.085,.06,"fffaf0",bev=.02,par=e,n=14) for i in range(9)]; global PHR; PHR=E((0,.3,.72),e); rb((0,0,0),(1.7,.3,.24),"c9473f",.1,par=PHR); [cyl((g*.68,0,-.1),.24,.26,"c9473f",bev=.07,par=PHR,n=20) for g in (-1,1)]
def factory():
    room("cfe0e6","d7e2e6","b7c7cf",NV,w=40,h=16,strip="5d9fb8",ceil="b7c7cf")
    [rb((-15+i*6,6.95,12.2),(4.4,.14,3.2),NV,.06) for i in range(6)]; [rb((-15+i*6+a,6.86,12.2),(1.3,.1,2.8),M("a9dcf2",.5,0,.7),.03) for i in range(6) for a in (-1.42,0,1.42)]
    # the dough mixer as big as a pool, seen from a little above
    cyl((-7,4.6,2.6),4.3,5.0,TL,4.9,.16,n=72); cyl((-7,4.6,4.9),5.02,.5,"fffaf0",bev=.12,n=72); cyl((-7,4.6,3.4),4.75,.5,GOLD,4.86,.05,n=72); cyl((-7,4.6,5.12),4.55,.12,"d9a566",bev=.03,n=72)
    melt([((-7+r_*cos(a),4.6+r_*sin(a),5.05),.95,(1,1,.34)) for r_,k in ((1.2,5),(2.5,9),(3.6,13)) for a in [i*2*pi/k+r_ for i in range(k)]],M("e9bd7e",.5,.15),None,.12,6); [rock((-7+3.9*((i*.618)%1)**.5*cos(i*2.4),4.6+3.9*((i*.618)%1)**.5*sin(i*2.4),5.36),.17,M("4a2a1c",.3,.3),(1,1,.7),None,1) for i in range(40)]
    sign_(2.0,6.85,10.6,8.6,2.0,TL,"LEO'S FACTORY",1.0,"fffaf0",GOLD,.6); spin(obj(cmesh()[0],None,None,(-1.45,6.4,10.6),(90,0,0),.8))
    global MIX; cyl((-7,4.6,11.5),.45,8,"8fa3af",bev=.05); rb((-7,4.6,15),(3,3,1.6),NV,.2); MIX=E((-7,4.6,6.6)); [tube([(0,0,1.5),(g*2.4,0,1.2),(g*3.1,0,-.3),(g*1.6,0,-1.2)],.17,M("dfe7ec",.2,.5,0,.5),MIX) for g in (-1,1)]; ball((0,0,1.5),.6,"dfe7ec",par=MIX,n=20)
    text("DOUGH",(-7,-.35,2.9),1.1,"fffaf0",ex=.06,bev=.02); rb((-7,-.1,2.9),(5.4,.5,1.6),NV,.14); ladder_(-1.7,3.6)
    # two belts with tidy rows of cookies going through the red oven into boxes
    global BELT; BELT=[]
    for y,z in ((1.2,2.0),(5.0,3.6)):
        rb((8.6,y,z-.25),(19,2.1,.5),NV,.16); rb((8.6,y,z+.02),(18.7,1.7,.1),"4b5b6b",.03); rb((8.6,y-1.02,z-.2),(18.8,.08,.16),GOLD,.03); [rb((.6+i*4,y+b,(z-.5)/2),(.3,.3,z-.5),"8fa3af",.04) for i in range(5) for b in (-.7,.7)]; [cyl((-.3+i*1.06,y-1.06,z-.25),.15,.06,"c6d3da",bev=.02,rot=(90,0,0),n=14) for i in range(18)]
        for i in range(17): o=obj(cmesh()[0 if y<3 else 2],None,None,(-.2+i*1.08,y-.4,z+.2),(0,0,i*50),.4); p=obj(cmesh()[0 if y<3 else 2],None,None,(.3+i*1.08,y+.42,z+.2),(0,0,i*80),.4); BELT+=[o,p]
    rb((8.2,3.2,3.9),(4.6,6.3,3.2),CO,.3); rb((8.2,.02,3.9),(4.0,.1,2.5),"c9473f",.1); [rb((6.9+i*1.3,-.06,4.4),(.9,.1,.7),GLOW("ffb04a",1.2),.06) for i in range(3)]; rb((8.2,-.03,2.75),(4.0,.2,.14),GOLD,.03); text("BAKE",(8.2,-.06,3.35),.6,"fffaf0",ex=.03,bev=.01); [cyl((7+i*2.4,4,8.8),.5,7,"c6d3da",bev=.05) for i in range(2)]; [cyl((7+i*2.4,4,z),.58,.24,GOLD,bev=.05) for i in range(2) for z in (6.2,9.5)]
    [crate(15.5+1.9*(i%2),5.6-.2*(i%3),1.75*(i//2)) for i in range(6)]; [crate(-15.5+1.9*(i%2),5.9,1.75*(i//2)) for i in range(6)]
    for z,c in ((10.1,CO),(9.3,GOLD)): tube([(-19,6.4,z),(-13,6.4,z),(-12.6,6.4,z-.4),(-12.6,6.4,z-2.2)],.26,c); tube([(11.6,6.4,z),(19,6.4,z)],.26,c)
def ladder_(x,y): [rb((x+g*.5,y,3),(.14,.14,6.2),GOLD,.03,(0,0,0)) for g in (-1,1)]; [rb((x,y,.5+i*.62),(1.0,.1,.1),GOLD,.02) for i in range(9)]
def crate(x,y,z): rb((x,y,z+.85),(1.75,1.6,1.65),"d9a566",.05); rb((x,y-.82,z+.85),(.3,.03,1.6),"f0cf95",.01); cyl((x,y-.83,z+.85),.5,.05,TL,bev=.02,rot=(90,0,0),n=28); spin(obj(cmesh()[0],None,None,(x,y-.88,z+.85),(90,0,z*40),.3))
def moon():
    G="c9ccd6"; melt([((a,b,-3.2),s_,(1.6,1.5,.9)) for a,b,s_ in ((0,6,4.0),(-9,8,4.2),(9,8,4.1),(-18,12,5),(18,12,5),(0,16,5),(-5,1,3.9),(5,1,3.9),(13,1,4),(-13,1,4),(-9,20,5.3),(9,20,5.3))],M(G,.9,0),None,.28,10); rb((0,20,-.2),(160,90,.5),G,.02)
    for x,y,s_ in ((-8,1.5,1.3),(9.5,-.5,1.0),(-14,9,2),(14,7,1.7),(4.6,-3,.6),(-3.5,-4,.7)): tube([(x+s_*cos(a),y+s_*.8*sin(a),.55) for a in [i*pi/12 for i in range(25)]],.3*s_**.5,M("dcdfe8",.9,0)); cyl((x,y,.5),s_*.95,.12,"a9adbb",bev=.03,n=36)
    q=random.Random(3); [rock((q.uniform(-24,24),q.uniform(-4,22),.5),q.uniform(.2,.7),"b4b8c6",(1,1,.7),None,1) for i in range(34)]; [ball((q.uniform(-95,95),100,q.uniform(5,75)),q.uniform(.12,.34),GLOW("fffbe6",5),n=6) for i in range(170)]
    ball((-26,80,37),12,M("4f9fe0",.5,.2,.35),n=64); EY=lambda a,b:80-max(0,144-a*a-b*b)**.5; melt([((-26+a,EY(a,b)+.35*s_,37+b),s_,(1.1,.5,.9)) for a,b,s_ in ((-5,4,2.6),(-2.6,5.6,2.2),(-4.2,1.6,1.8),(3,1,2.7),(5,-1.6,2.3),(4,3.4,1.8),(-4.5,-4.5,2.2),(-2.4,-6.2,1.8),(5.4,6,1.6))],M("7cc35a",.7,0,.3),None,.25,5); [melt([((-26+a+i*1.3,EY(a+i*1.3,b)-.2,37+b+.25*(i%2)),.75,(1.5,.5,.6)) for i in range(4)],M("ffffff",.8,0,.5),None,.14,4) for a,b in ((-8,-1),(0,-3.2),(-1.5,8.6))]
    # shop 301 under a glass dome
    e=E((1.2,9.5,.3)); rb((0,0,2.5),(9.5,5.5,5.0),CR,.15,par=e); rb((0,-2.9,5.6),(10.3,.4,1.7),TL,.14,par=e); text("LEO'S COOKIES",(.35,-3.18,5.6),.98,"fffaf0",par=e,ex=.07,bev=.02); obj(cmesh()[0],None,e,(-4.35,-3.2,5.6),(90,0,0),.6)
    [rb((-4.2+i*1.05,-3.3,4.35),(1.05,1.5,.14),("fffaf0",CO)[i%2],.03,(24,0,0),e) for i in range(9)]; [cyl((-4.2+i*1.05,-3.98,4.02),.525,.1,("fffaf0",CO)[i%2],bev=.02,rot=(90,0,0),par=e,n=18) for i in range(9)]; [(rb((g*3.1,-2.78,2.1),(2.6,.12,2.6),NV,.06,par=e),rb((g*3.1,-2.86,2.1),(2.3,.08,2.3),GLOW("ffe3a0",.9),.03,par=e),[spin(obj(cmesh()[(j+i)%4],None,e,(g*3.1-.7+.7*i,-2.95,1.55+.95*j),(85,0,i*60),.27)) for i in range(3) for j in range(2)]) for g in (-1,1)]; rb((0,-2.8,1.85),(2.0,.16,3.6),TLD,.06,par=e); rb((0,-2.9,2.2),(1.5,.08,2.4),GLOW("bfeaf2",.5),.03,par=e); rb((.6,-3.0,1.8),(.1,.1,.7),GOLD,.03,par=e); cyl((-3.1,-2.97,3.0),.0001,.01,GOLD,par=e,n=3)
    rb((6.6,-2.0,3.0),(.16,.16,5.4),"c6d3da",.03,par=e); rb((7.5,-2.0,5.0),(1.9,.1,1.2),GOLD,.05,par=e); text("301",(7.5,-2.08,5.0),.66,NV,par=e,ex=.02,bev=.006)
    r=E((-11.5,13,.6)); cyl((0,0,4.2),1.7,5.6,"fffaf0",1.5,.1,par=r); cyl((0,0,8.5),1.5,3.2,CO,.08,.06,par=r); cyl((0,0,1.9),1.75,.5,CO,bev=.06,par=r); cyl((0,-1.55,5.2),.68,.25,GOLD,bev=.06,rot=(90,0,0),par=r); cyl((0,-1.64,5.2),.52,.2,GLOW("8fd6f2",.6),bev=.04,rot=(90,0,0),par=r); [rb((1.9*cos(a),1.9*sin(a),1.3),(1.6,.25,2.8),CO,.1,(0,24,math.degrees(a)),r) for a in (0,2.09,4.19)]; cyl((0,0,.9),.8,.9,NV,1.1,.06,par=r)
def mlight(): sky("0b1030","1a2350",.35); light("SUN",(-30,-34,40),(0,0,0),3.0,(1,.97,.9),6); light("AREA",(0,-9,8),(0,6,3),900,(.9,.93,1),12); sc.view_settings.exposure=.05
def dlight(k=1): sky("6fa9e0","cfe0ee",1.05); light("SUN",(-22,-44,44),(0,0,0),3.1*k,(1,.955,.88),9); light("AREA",(0,-9,7),(0,6,3.4),1100*k,(1,.97,.93),12); sc.view_settings.exposure=.06; haze("bcd6ea",45,260,.3)
# ------------------------------------------------ Leo's bedroom (piggy bank; later the setup stands here)
def bedroom(done=False):
    room("8fb9dc","e0b98a","d9ae7c",CR,w=22,strip="6f9cc6",ceil="eaf1f5")
    rb((6.6,4.3,.75),(4.6,5.0,1.0),WD,.1); rb((6.6,4.2,1.45),(4.3,4.8,.7),"fffaf0",.2); rb((6.6,3.2,1.72),(4.5,3.3,.5),CO,.2); [rb((6.6,1.9+i*.85,1.99),(4.4,.3,.04),"fffaf0",.02) for i in range(3)]; rb((6.6,6.0,2.05),(2.4,1.2,.6),"fffaf0",.25); rb((6.6,6.85,2.2),(4.9,.35,3.2),WDD,.15)
    rb((0,7.05,6.0),(4.6,.4,3.8),CR,.1); rb((0,6.86,6.0),(4.1,.1,3.3),M("a9dcf2",.5,0,.75),.02); [rb((a,6.8,4.4+h/2),(w,.05,h),c,.02) for a,w,h,c in ((-1.3,.9,1.7,"e98f86"),(-.2,.8,1.1,"f0b27a"),(1.1,.9,2.1,"9fb7e6"))]; rb((0,6.76,6.0),(.13,.12,3.3),CR,.03); rb((0,6.76,6.1),(4.1,.12,.13),CR,.03); [rb((g*2.75,6.6,6.0),(.95,.25,4.3),"f4bf4f",.12) for g in (-1,1)]; cyl((0,6.55,8.25),.07,6.9,NV,bev=.02,rot=(0,90,0),n=14)
    for x,z,c,c2,k in ((5.2,7.2,PU,CY,0),(7.9,7.0,CO,GOLD,1)): rb((x,6.95,z),(1.9,.1,2.3),c,.04); ball((x,6.88,z+.15),.5,c2,(1,.1,1),n=20); rb((x,6.87,z-.8),(1.2,.03,.16),"fffaf0",.02)
    rack(-8.3,3.9,4.2,2,1.5,WD,lambda r,i,x,z:box_(x,6.35,z,CLS[(r*3+i)%10],"fffaf0",.9,.5,(r+i)%4)); clock_(-4.3,8.0,5,0,.7)
    if done: setup_(-5.4,5.2,0)
    else: rb((-6.2,5.7,2.3),(6.6,2.0,.2),WD,.06); [rb((-6.2+g*3.0,5.7,1.1),(.3,1.7,2.2),WDD,.05) for g in (-1,1)]; lampd_(-8.6,5.8,2.4); [rb((-6.9,5.8,2.5+.2*i),(1.2,.85,.18),CLS[i*2],.03,(0,0,i*9-8)) for i in range(4)]; ball((-4.0,5.6,2.85),.42,"fffaf0",n=28); [ball((-4.0+.3*cos(a),5.6-.36,2.85+.3*sin(a)),.09,NV,n=8) for a in (0,2.1,4.2)]
    cyl((-.6,.6,.06),3.6,.1,"fff3dc",bev=.03,n=64); cyl((-.6,.6,.1),2.9,.1,"f4bf4f",bev=.03,n=64); cyl((-.6,.6,.14),2.1,.1,"fff3dc",bev=.03,n=64); sign_(0,6.9,9.0,2.6,.7,BL,"LEO",.42)
def lampd_(x,y,z): cyl((x,y,z+.06),.34,.12,NV,bev=.03); cyl((x,y,z+.6),.05,1.1,NV,bev=.01); cyl((x,y,z+1.25),.5,.55,GOLD,.28,.05); ball((x,y,z+1.05),.2,GLOW("fff0c0",2),n=14)
def piggy(x,y,z,s=1,r=0): e=E((x,y,z),None,(0,0,r),s); melt([((0,0,.85),.8,(1.25,1,.95)),((-.85,0,.95),.42),((-1.15,0,.88),.24,(.7,1,.9)),((-.75,.32,1.5),.18,(.6,1,1.3)),((-.75,-.32,1.5),.18,(.6,1,1.3))]+[((a,b,.18),.22,(1,1,1.2)) for a in (-.5,.55) for b in (-.4,.4)],M("ff9eb5",.25,.5),e,.05,5); [ball((-1.06,g*.3,1.18),.07,"0a0a0a",(.5,1,1.2),e,10) for g in (-1,1)]; [ball((-1.32,g*.09,.9),.045,"c9567a",(.4,1,1),e,8) for g in (-1,1)]; rb((.05,0,1.63),(.5,.1,.06),"7a3550",.02,par=e); return e
def coins(x,y,z,n=12): [cyl((x+.9*((i*.618)%1)*cos(i*2.4),y+.6*((i*.618)%1)*sin(i*2.4),z+.05+.07*(i%3)),.2,.07,GOLD,bev=.02,n=20,rot=(6*(i%3),0,0)) for i in range(n)]
def fireworks(): [[tube([(x+s_*.35*cos(a),60,z+s_*.35*sin(a)),(x+s_*cos(a),60,z+s_*sin(a))],.16,GLOW(c,4)) for a in [i*pi/8 for i in range(16)]]+[ball((x+s_*1.12*cos(a),60,z+s_*1.12*sin(a)),.3,GLOW("fff3c4",5),n=8) for a in [i*pi/8 for i in range(16)]] for x,z,s_,c in ((-22,30,6,"ff7ac0"),(-6,36,5,"ffe08a"),(13,31,7,"4fd6e8"),(27,37,5,"ff8a5a"))]
def nlight(): sky("141c46","4a3f78",.55); light("AREA",(-4,-9,8),(0,5,3.4),1200,(1,.86,.68),9); light("AREA",(8,4,9),(0,10,2),900,(1,.8,.6),9); light("AREA",(-14,6,9),(-10,11,2),700,(.8,.75,1),9); sc.view_settings.exposure=.1

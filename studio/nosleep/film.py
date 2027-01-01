# The Town Where Nobody Sleeps: every picture. Each scene is drawn by its own clock and a bit longer than needed, so it can be cut to the real voice later (cut.py).
# blender -b -P film.py -- <out> <width> <samples> shots <0-1> <all|list> [part parts]   one preview per scene -> <out>/NNN.jpg
#                          <out> <width> <samples> film <part> <parts> [list]             all pictures -> <out>/NNN/NNNN.jpg (30 a second, skips finished ones)
import sys,os,re; HD=os.path.dirname(os.path.abspath(__file__)); exec(open(HD+"/nlib.py").read().replace("__file__",repr(HD+"/nlib.py")))
_ps=Actor.pose
def _pose(s,p,yaw=0,face="smile",**k): k["lean"]=-k.get("lean",0); return _ps(s,p,yaw,face,**k)      # here + leans forward
Actor.pose=_pose; LEANS=-1
FADE=2.95      # when the last scene goes dark: just after the real last word
LINES=[l.strip() for l in open(HD+"/lines.txt") if l.strip()]; GUESS=[.155+.0416*len(t)+.396*len(re.findall(r"[.,!?]+",t)) for t in LINES]
sin,cos=math.sin,math.cos; L=lambda a,b,u:tuple(mix(x,y,cl(u)) for x,y in zip(a,b)); HY=HILL[1]; Z0=.1; hyb=lambda t,k=9,w=26:math.exp(-k*max(0,t))*cos(w*t)*(t>=0)
DN=((4,6),(4,6)); UP=((165,16),(165,16)); HIDE=[]
R1["Mailman"]=dict(skin="TAN",shirt=NS+"mail.png",pants=SC+"cast/"+json.load(open(NS+"cl.json"))[33],acc=[]); Actor("Kid"); Actor("Mailman"); A=ACT; K,G,MM=A["Kid"],A["Grandpa"],A["Mailman"]
# ------------------------------------------------ things
CAPB=M((44,84,170),.6); o=[cone((0,0,1.28),.74,.42,CAPB,.68,28,par=MM.neck,smooth=True),cone((0,0,1.56),.84,.2,CAPB,.55,28,par=MM.neck,smooth=True),bx((0,-.78,1.12),(1.1,.6,.1),INK,(rad(8),0,0),par=MM.neck),bx((0,-.74,1.36),(.36,.08,.24),GOLD,par=MM.neck)]+[ball((g*.57,.12,.72),.17,CHOC,(.7,1.3,1.5),MM.neck) for g in (-1,1)]; MM.all+=o; MM.show(False)
def mugp(): cone((0,0,.55),.5,1.1,TRIM,.56,28,smooth=True); cone((0,0,1.08),.5,.04,CHOC,.5,28); [limb((.55+.3*sin(a),0,.55+.33*cos(a)),(.55+.3*sin(a+.4),0,.55+.33*cos(a+.4)),.14,TRIM) for a in [i*.4 for i in range(8)]]; ball((0,-.52,.55),.2,CHOC,(1,.3,1.3))
MUGS=[G_("mugp",mugp)]; MUGS+=[prop(link(MUGS[0].copy())) for _ in range(4)]
STEAM=[prop(ball((0,0,0),.2,flat((255,255,255),.9),seg=12)) for _ in range(5)]
def steam(p,T,k=1): [put(o,(p[0]+.2*sin(T*2+i*2),p[1],p[2]+((T*.7+i/5)%1)*1.6*k),(0,0,0),k*(1-((T*.7+i/5)%1))) for i,o in enumerate(STEAM)]
def cactus():
    c=M((70,160,96),.8); cone((0,0,.7),1.15,1.4,M((206,112,74),.8),1.35,24,smooth=True); ball((0,0,2.5),.95,c,(1,1,1.5)); limb((.7,0,2.4),(1.6,0,2.6),.55,c); ball((1.65,0,3.1),.36,c,(1,1,1.7)); limb((-.7,0,2),(-1.5,0,2.2),.5,c); ball((-1.55,0,2.7),.33,c,(1,1,1.6)); r=random.Random(1)
    for i in range(60): a,b=r.uniform(0,6.28),r.uniform(-.9,1.5); x,y,z=.95*cos(a)*cos(b),.95*sin(a)*cos(b),2.5+1.42*sin(b); limb((x,y,z),(x*1.22,y*1.22,2.5+(z-2.5)*1.15),.045,TRIM)
    ball((.1,0,3.98),.26,M((255,120,170)))
CACT=G_("cactus",cactus)
def icec(i):
    def f(): cone((0,0,.5),.05,1.1,M((226,166,92),.8),.36,16,smooth=True); ball((0,0,1.2),.44,M(((255,150,190),(150,224,190),(150,110,80))[i],.6)); ball((.05,0,1.75),.35,M(((255,240,210),(255,160,120),(255,200,220))[i],.6)); ball((0,0,2.1),.12,CHER)
    return f
ICE=[G_("ice",icec(i)) for i in range(3)]
HEARTM=M((240,50,80),.35,.8,coat=.6)
def heart(): mesh([(x*.1,y,z*.1) for y in (-.25,.25) for x,z in [(16*sin(t)**3,13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t)) for t in [i*math.tau/40 for i in range(40)]]],[tuple(range(40)),tuple(range(79,39,-1))]+[(i,40+i,40+(i+1)%40,(i+1)%40) for i in range(40)],None,HEARTM)
HEART=G_("heart",heart)
def letter(): bx((0,0,0),(1.1,.06,.72),TRIM,bev=.01); limb((-.52,-.05,.33),(0,-.05,-.04),.05,RED); limb((.52,-.05,.33),(0,-.05,-.04),.05,RED)
LETR=[G_("letter",letter)]; LETR+=[prop(link(LETR[0].copy())) for _ in range(9)]
def snail(): ball((0,.1,.5),.55,M((214,130,80),.5),(.7,1,1)); ball((0,-.1,.18),.32,M((240,214,160),.6),(.8,2.6,.6)); [limb((x,-.75,.3),(x*1.6,-.95,.75),.07,M((240,214,160),.6)) or ball((x*1.6,-.95,.78),.09,INK) for x in (-.13,.13)]
SNAIL=G_("snail",snail)
NA,NB=[prop(curl(.9,1.2,imgmat(NS+n,.3))) for n in ("note_a.png","note_b.png")]; BIGA,BIGB,BIGC=[prop(curl(9,12,imgmat(NS+n,.55))) for n in ("note_a.png","note_b.png","note_c.png")]
def torn(): r=random.Random(8); mesh([(x,0,z) for i in range(25) for x,z in ((-4.5,-6+i*.5),(-4.5-r.uniform(.1,.55),-6+i*.5))],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(24)],None,M((250,236,204),.9,.55))
TORN=G_("torn",torn)
GLOWP=flat((196,130,255),1.5)
def dframe(): fr=M((120,70,190),.4,coat=.5); [bx((x,0,3.6),(.5,.8,7.4),fr) for x in (-1.98,1.98)]; bx((0,0,7.4),(4.7,.85,.6),fr); bx((0,-.1,-.05),(4.7,1.3,.3),fr); bx((0,.15,3.55),(3.5,.06,7.1),GLOWP,bev=0)
def dleaf(): l=M((160,96,220),.4,coat=.5); bx((1.72,0,3.55),(3.4,.24,7),l); [bx((1.72,-.15,z),(2.4,.14,2.3),M((126,70,184),.4,coat=.5),bev=.06) for z in (1.9,5.1)]; ball((3,-.3,3.5),.22,GOLD); limb((2.6,-.16,3.2),(3.3,-.16,3.5),.12,INK)
DFR,DLF=G_("dfr",dframe),G_("dlf",dleaf)
def pdoor(p,yaw=0,op=0,s=1): a=rad(yaw); put(DFR,p,(0,0,yaw),s); x,y=-1.75*s,-.1*s; put(DLF,(p[0]+x*cos(a)-y*sin(a),p[1]+x*sin(a)+y*cos(a),p[2]),(0,0,yaw-op),s)
SUND=prop(ball((0,0,0),1,flat((255,170,80),3.2),seg=40)); SUND.visible_shadow=False
SBAG=[prop(ball((0,0,0),1,flat((255,250,225),5),seg=10)) for _ in range(44)]
CF=[(g*3.1+2.1*cos(a),2+2.1*sin(a)) for g in (-1,1) for a in [i*math.tau/11 for i in range(11)]]+[(x,-1.6-.9*abs(sin(x*1.05))) for x in [-3.6+i*.72 for i in range(11)]]+[(x,-4.6+.13*x*x) for x in (-2.4,-1.2,0,1.2,2.4)]
def constell(p,s,t,T): [put(o,(p[0]+x*s,p[1],p[2]+z*s),(0,0,0),s*.13*(1+.3*sin(T*3+i*1.9))*back((t-i*.022)/.25)+.001) for i,(o,(x,z)) in enumerate(zip(SBAG,CF))]
# the book in the clouds
CBK=M((236,232,255),1,.35); CBS=[]
def leafm(g,im):
    W=[];U=[]
    for i in range(13):
        u=i/12
        for z in (0,1): W.append((g*u*1.0,-.02-.16*sin(min(1,u*1.2)*math.pi*.6),(z-.5)*1.36)); U.append((u if g>0 else 1-u,z))
    return prop(mesh(W,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(12)],U,imgmat(NS+"page_%d.png"%im,.42),True))
CB=[leafm(-1,0),leafm(1,1),leafm(1,0)]
def cbook(p,s,q,look=(0,0)):      # q 0-1: how far the page has turned
    put(CB[0],p,look+(0,),s); put(CB[1],p,look+(0,),s); put(CB[2],(p[0],p[1]-.03*s,p[2]),look+(-180*q,),s); CB[2].hide_render=not 0<q<1
    for i in range(8): put(VC[i],(p[0]+s*(-1.05+.3*i),p[1]+s*.1,p[2]-s*(.72+.08*sin(i*2))),(0,0,i*40),s*.026)
# pixels: a bark made of little squares
BM=dict(W=["10001","10001","10101","10101","01010"],O=["01110","10001","10001","10001","01110"],F=["11111","10000","11110","10000","10000"]); PXM=[M(c,.5,.45) for c in ((255,90,110),(255,210,80),(90,220,140),(90,170,255))]
PX=[(prop(bx((0,0,0),(1,1,1),PXM[i%4],bev=0)),i*6+c,4-r_) for i,l in enumerate("WOOF") for r_,row in enumerate(BM[l]) for c,b in enumerate(row) if b=="1"]
# a paper side and a clay side for the main street
WHT=M((252,250,244),.95); PAPER=[]; CLAYH=[]
def whit(me):
    q=me.copy(); [q.materials.__setitem__(i,WHT) for i in range(len(q.materials))]; return q
ws={}
for o,src,x,y,yaw in MAINB:
    if not -62<y<66: continue
    if x<0:
        if src.name not in ws: ws[src.name]=whit(src.data)
        a=prop(link(src.copy())); b=prop(link(src.copy())); b.data=ws[src.name]; PAPER.append((o,a,b,x,y,yaw,o.scale[0]))
    elif yaw is not None: CLAYH.append((o,chouse(CLC[len(CLAYH)%6],CLC[(len(CLAYH)+2)%6]),x,y,yaw))
    else: CLAYH.append((o,None,x,y,0))
def cloff(): [setattr(q,"hide_render",True) for o,h,*_ in CLAYH if h for q in h.children]
cloff()
def papers(e,T):      # e(y) 0-1 for every building
    n=int(T*9)
    for i,(o,a,b,x,y,yaw,s) in enumerate(PAPER):
        q=e(y)
        if q<=0: continue
        o.hide_render=True; HIDE.append(o); k=back(q); w=yaw if yaw is not None else 60; w=w-34+2*sin(n*3+i)
        for c,g,d in ((a,1,0),(b,1.055,.35)): r_=rad(w); put(c,(x-d*sin(r_)+2.5,y+d*cos(r_),.2),(0,2*sin(n*2+i),w),(s*g*k,s*.035,s*g*k))
def clays(e,T):
    n=int(T*9)
    for i,(o,h,x,y,yaw) in enumerate(CLAYH):
        q=e(y)
        if q<=0: continue
        o.hide_render=True; HIDE.append(o)
        if not h: continue
        k=back(q); h.location=(x-2,y,5.2*k); h.rotation_euler=(0,rad(2.5*sin(n*3+i)),rad(yaw+4*sin(n*2+i))); h.scale=(6.6*(2-k) if k>.5 else 6.6,6.6,max(.01,7*k)); [setattr(c,"hide_render",False) for c in h.children]
# Grandpa's bedroom
GRM=coll("GrandpaRoom"); cur[0]=GRM; WL=M((226,190,140),.9); WL2=M((236,204,158),.9)
bx((0,0,-.25),(26,24,.5),M((150,98,62),.4,coat=.3)); [bx((-12+i*3,0,.01),(.05,24,.02),M((104,66,42)),bev=0) for i in range(9)]; bx((0,12,6.5),(26,.5,13.5),WL); bx((-13,0,6.5),(.5,24,13.5),WL2); bx((13,0,6.5),(.5,24,13.5),WL2); bx((0,-12,6.5),(26,.5,13.5),WL); bx((0,0,13),(26,24,.5),TRIM); bx((0,0,.08),(11,9,.12),M((150,50,70),.95,bump=(6,.4)),bev=.04); bx((0,0,.12),(9,7,.12),M((226,196,140),.95,bump=(6,.4)),bev=.04)
bx((-8,7,1.2),(7,9.4,1.1),WOOD); bx((-8,7,2.1),(6.5,9,1),TRIM,bev=.3); bx((-8,5.6,2.6),(6.8,6.6,.7),M((70,96,150),.9,bump=(3,.3)),bev=.3); bx((-8,10.4,2.9),(4.4,1.8,.9),TRIM,bev=.35); bx((-8,11.5,3.2),(7.2,.5,6),WOOD)
bx((-2.6,10.3,1.5),(2.6,2.4,3),WOOD); cone((-2.6,10.3,3.6),.5,1.2,GOLD,.3,20,smooth=True); cone((-2.6,10.3,4.9),1.25,1.5,M((255,214,150),.8,1.6),.8,24,smooth=True)
for x in (3.6,): bx((x,11.7,7),(5.4,.3,6),TRIM); bx((x,11.55,7),(4.7,.2,5.3),flat((196,226,255),2.2),bev=0); bx((x,11.4,7),(.2,.15,5.3),TRIM); bx((x,11.4,7),(4.7,.15,.2),TRIM); [bx((x+g*3.2,11.2,7),(1.5,.4,7),M((150,50,70),.9),bev=.15) for g in (-1,1)]
def pic(x,z,f): bx((x,11.7,z),(3.2,.25,3.6),WOOD); bx((x,11.55,z),(2.6,.15,3),M((190,226,240))); f(x,z)
def frogp(x,z): ball((x,11.45,z-.2),.85,PINE2,(1,.1,.8)); [ball((x+s*.5,11.4,z+.5),.3,PINE2,(1,.3,1)) or ball((x+s*.5,11.3,z+.52),.18,INK,(1,.3,1)) for s in (-1,1)]
pic(9.4,8,frogp); pic(-2.6,8.6,frogp)
MIRM=M((240,245,255),.0,metal=1,spec=1); bx((10.6,2,5),(.5,5.4,9.4),GOLD); MIRO=bx((10.32,2,5),(.06,4.7,8.6),MIRM,bev=0); bx((10.9,2,.3),(2,5.6,.6),GOLD)
bx((9.5,9,1.6),(4,4,.6),M((120,70,60),.8),bev=.2); bx((9.5,10.8,3.6),(4,.6,4.4),M((120,70,60),.8),bev=.25)
cur[0]=sc.collection; bpy.context.view_layer.update()
def groom(T=0): townoff(); GRM.hide_render=False; world((.62,.60,.80),.42); sun(0,(1,1,1),(0,0,0)); area(0,(3.6,11,8),(0,-2,3),1300,(1,.92,.80),4.6); area(1,(-4,-9,11),(0,4,3),900,(1,.84,.64),5); point(0,(-2.6,9,5),160,(1,.66,.34),.5)
# ------------------------------------------------ people on the street
LN=(-9.2,7.4,-6.0,9.4,5.6,-7.6)
def crowd(T,c=-30,n=14,skip=(),face=None,span=92,seed=0):
    N_=[f for f in FOLK if f not in skip]
    for i in range(min(n,len(N_))):
        m=N_[(i*5+seed)%len(N_)] if len(N_)%5 else N_[(i*7+seed)%len(N_)]; d=(-1,1)[i%2]; v=3+.5*(i%4); y=c+((i*span/n*1.0+d*T*v)%span)-12; x=LN[i%6]; A[m].walk((x,y,.27 if abs(x)>6.3 else Z0),180 if d>0 else 0,T+i,7+.4*(i%3),30,face=face or ("smile","ok_flat","happy_flat","warm","smirk","stare")[i%6])
def day(T,c=-30,n=14,skip=(),mood="day",**k): bigtown(mood,T); far(T); crowd(T,c,n,skip,**k) if n else None
def zzz(p,t,s=1): [put(ZZ[i],(p[0]+.5*i*s+.2*sin(t*3+i),p[1],p[2]+(.6+.75*i)*s),(0,10*sin(t*2+i),0),s*(.7+.35*i)*cl((t-i*.18)*5)) for i in range(3)]
ZZ=[prop(text("Z",(0,0,0),.9,flat((150,200,255),1.6))) for _ in range(3)]
def poof(p,t,T,r=2.2): 
    if t>=0: sparks(p,T,r,5); sc.view_settings.exposure+=2.2*math.exp(-9*t)
def hill(mood,T=0): bigtown(mood,T); far(T); swingset(); swing(0,3*sin(T*.9)); swing(1,2.4*sin(T*.8+1))
def warmfill(e=5200,c=(1,.72,.48)): area(0,(-9,HY+24,SWZ+14),(0,HY,SWZ+4),e,c,8)
HZ=lambda x,y:gh(x,y)
def note(o,p,rot=(0,0,0),s=1): put(o,p,rot,s)
SHOTS=[]; SH_=SHOTS
def S(i,a=0.0):      # line number, and where in the line it starts (0-1)
    def d(f): SHOTS.append((i,a,f)); return f
    return d
# ================================================================= the town that never sleeps
@S(0)
def _(t,T,u): e=ease(t/2.3); day(T,-40,16); cam(L((-64,-330,150),(3,-76,6.5),e),L((20,20,-10),(0,-20,8),e),mix(17,15,e),.01)
@S(0,.60)
def _(t,T,u):
    day(T,-20,10,("Dad","Pink")); pl_=(0,-50,Z0); put(BENP,(0,-50,Z0)); s=.55; f=("sleep","sleep") if t<s else ("shock_o","shock_flat")
    for m,x,g,fc in (("Dad",-1.25,1,f[0]),("Pink",1.25,-1,f[1])): A[m].pose((x,-50.3,-.45+(.5*abs(sin(T*11)) if t>s else 0)),0,fc,arms=((20,4),(20,4)) if t<s else ((70,50),(70,50)),legs=(80,80),head=(-18,0,10*g) if t<s else (4,-34*g,0),T=T)
    if t<s: zzz((-.6,-51,5.6),t+.4,.9)
    poof((0,-50.5,2),t-s,T,3); cam((.4,-60.5+.6*u,4),(0,-50,3.4),21,.06,(0,-51,4))
@S(1)
def _(t,T,u):
    day(T,0,8,("Denim","Orange","Teacher","Sunhat","Curly","Green","Violet"),"night",face="stare")
    for i,(m,x,y) in enumerate((("Denim",0,-52),("Orange",-3.1,-49),("Teacher",3.2,-49.5),("Sunhat",-5.4,-45),("Curly",5.6,-45),("Green",-1.5,-45),("Violet",1.8,-44))): A[m].pose((x,y,Z0),8*sin(i*2),"stare",arms=DN,head=(0,6*sin(T*1.4+i),5*sin(T*1.1+i)),sq=1+.01*sin(T*20+i),T=T)
    area(0,(4,-64,9),(0,-48,4),1500,(1,.78,.5),4); cam((0,mix(-64,-60.6,u),4.6),(0,-46,5.4),17,.05,(0,-51,4.6))
@S(2)
def _(t,T,u): day(T,-20,10,("Baker",)); a=ease((t-.1)*4); A["Baker"].pose((0,-50,Z0),0,"ok_o" if t<.25 else "joy",arms=((112,-22),(112,-22)),head=(mix(0,20,a),0,0),T=T); put(MUGS[0],(0,-51.75,3.7+.35*a),(-38*a,0,0),1.75); steam((0,-51.6,5.8),T,1.2); [put(MUGS[i],((i-2.5)*2.9+(.6 if i>2 else -.6),-49.5-.3*i,Z0),(0,0,40*i),1.3) for i in (1,2,3,4)]; cam((-.8,-59.8,4.3),(0,-50.4,3.9),23,.07,(0,-51,4.4))
@S(2,.27)
def _(t,T,u): day(T,-20,10,("Denim","Coral")); w=(t*3.4)%1; h=max(0,sin(w*6.28)); hit=w>.25 and w<.6; A["Denim"].pose((-.3,-50,Z0),6,"yell" if hit else "stare",arms=((96+50*h,-46*h+24),(8,8)),head=(0,26*(1 if hit else 0),10*(1 if hit else 0)),T=T); A["Coral"].pose((4,-46,Z0),-20,"stare",arms=((8,8),(110+50*max(0,sin(T*17)),-30)),T=T); cam((.9,-58.6,4.6),(0,-50,4.3),25,.07,(0,-50.6,4.6),.05 if hit else 0,T)
@S(2,.52)
def _(t,T,u):
    day(T,-20,8,("Teacher",)); s=.62; z=5.6-9*max(0,t-.15)**2*4; z=max(2.15,z) if t<s else 2.15+16*(t-s)-26*(t-s)**2; z=max(z,2.1); b=t>s; put(CACT,(0,-49.6,Z0),(0,0,10),1.05); A["Teacher"].pose((0,-49.7,z-1.2),0,"ok_flat" if not b else "scream",arms=((30,10),(30,10)) if not b else ((150+20*sin(T*30),40),(150-20*sin(T*30),40)),legs=(78,78) if not b else (40+20*sin(T*25),40-20*sin(T*25)),T=T); cam((.8,-60.6,4.2),(0,-49.6,mix(4.2,6.6,ease((t-s)*4))),21,.06,(0,-50,4.5),.08 if 0<t-s<.3 else 0,T)
@S(3)
def _(t,T,u): day(T,-40,0); e=cl(t/2.1); MM.pose((9.0,-35.5,.3),-28,"ok_flat" if t<.55 else "meh" if t<1.0 else "sleep",arms=((16,6),(6,6)),head=(-26*ease((t-.8)*2),0,12*ease((t-.8)*2)),lean=-5,T=T); put(LETR[0],(8.1,-36.6,3-.0),(0,20,-30)); put(MBAG,(8.3,-35.3,.9),(0,0,0),1); t>1.05 and zzz((8.9,-37,6.2),t-1.05); [setattr(o,"hide_render",True) for o in FAR]; area(0,(1,-46,9),(9,-35.5,4),1500,(1,.9,.76),5); cam((3.4,-45.4+.8*u,4.5),(8.8,-34.6,5.0),21,.06,(9,-35.6,4.6))
DL=(("",0),)
def dog_(p,yaw=0,T=0,run=0,cap=1,bag=1,s=1.15,pitch=0):
    z=p[2]+.55*abs(sin(T*11))*run; r=(pitch+7*sin(T*11)*run,0,yaw); put(DOG,(p[0],p[1],z),r,s); put(DLEG,(p[0],p[1],z),r,s); cap and put(MCAP,(p[0],p[1],z),r,s); bag and put(MBAG,(p[0],p[1],z),r,s)
@S(4)
def _(t,T,u): day(T,-20,10); h=max(0,1.6*t*3-9*t*t); dog_((-1.3,-51,Z0+h),8+14*sin(t*9),T,0,0,0,1.25,8*sin(t*14)); MM.pose((2.6,-47.6,1.75),14,"grin",arms=((80,6),(80,6)),legs=(80,80),lean=80,head=(52,10*sin(T*9),12*sin(T*7)),up=0,T=T); poof((-.6,-50,1),t,T,3); cam((.3,-60.5,3.4),(.2,-50,3.0),21,.06,(-1,-51.6,3))
@S(4,.34)
def _(t,T,u): 
    day(T,-40,12); y=-30-9.5*t; dog_((0,y,Z0),0,T,1); put(LETR[0],(0,y-2.55,2.5+.5*abs(sin(T*11))),(0,8*sin(T*11),0),1.2); MM.pose((3.6,y+7,1.75+.25*abs(sin(T*12))),10*sin(T*3),"joy",arms=((80+30*sin(T*12),6),(80-30*sin(T*12),6)),legs=(80-30*sin(T*12),80+30*sin(T*12)),lean=80,head=(52,0,0),T=T); cam((1.6,y-11.5,2.7),(0,y,3.1),20,.07,(0,y-1,3))
@S(5)
def _(t,T,u):
    day(T,-50,8,("Girl","Knit","Ginger","Scarlet")); y=-20-17*t; dog_((.6,y,Z0),0,T*1.3,1)
    for i,o in enumerate(LETR): q=(t*2.2+i*.31)%1; g=(-1,1)[i%2]; put(o,(.6+g*(1+8.6*q),y+1+4*q,3+6.5*q*(1-q)*2),(200*q+40*i,300*q,60*i),.95)
    [A[m].pose((x,-34+yy,.27),yw,"joy",arms=((165,20+20*sin(T*13+i)),(165,20-20*sin(T*13+i))),up=.4*abs(sin(T*8+i)),T=T) for i,(m,x,yy,yw) in enumerate((("Girl",-6.8,0,50),("Knit",7,-3,-50),("Ginger",-7,-9,60),("Scarlet",7,-12,-60)))]; cam((-.8,y-10.4,3.8),(.4,y,3.4),17,.05,(.6,y-1,3))
# ================================================================= the swap
def kroom(T=0): townoff(); room("night",T=T,town_on=False); iG.hide_render=True; [setattr(o,"hide_render",True) for o in (gf,gf2)]; point(1,(-3,-11,FL+6),170,(1,.7,.4),.6); point(2,(2,-17,FL+6),260,(.6,.7,1),1); sc.view_settings.exposure+=.5
@S(6)
def _(t,T,u): kroom(T); e=ease((t-.5)/1.0); K.pose((-5.4,-14,FL+.72),90,("stare" if t<.45 else "ok_flat" if t<.9 else "meh"),arms=((66,-16),(66,-16)),legs=(84,84),head=(-10*e+3*sin(t*6)*e,0,8*e),T=T); put(MUGS[0],(-3.7,-14,FL+2.9),(0,0,90),1.1); steam((-3.7,-14,FL+4.3),T,.6); cam((5.8-.8*u,-16.4,FL+4.3),(-5.2,-13.8,FL+3.6),25,.05,(-5,-14,FL+4))
@S(6,.60)
def _(t,T,u): kroom(T); s=t>.55; K.pose((-5.4,-14,FL+.72),90,"meh" if not s else "sleep",arms=((66,-16),(66,-16)),legs=(84,84),head=(-6-16*ease((t-.5)*4),0,10*ease((t-.5)*4)),T=T); s and zzz((-4.2,-15,FL+5.8),t-.55,.8); cam((.6,-15.0,FL+4.6),(-5,-14,FL+4.5),30,.07,(-4.7,-14,FL+4.5)); sc.view_settings.exposure-=9*ease((t-1.15)/.35)
@S(7)
def _(t,T,u): groom(T); e=back((t-.25)/.3); G.pose((-8,mix(7.2,5.4,cl(e)),mix(1.9,1.4,cl(e))),20,"sleep" if t<.25 else "shocked" if t<.8 else "sorry",arms=((30,10),(30,10)) if t<.9 else ((-40,20),(-34,20)),legs=(84,84),lean=mix(-70,0,cl(e)) if t<.55 else 0,head=(6*hyb(t-.5),0,0),T=T); cam((-3.0,-6.4,5.2),(-7.6,5.6,4.5),21,.06,(-8,5,5))
@S(7,.55)
def _(t,T,u): groom(T); G.pose((-3.4,2,0),-14+30*ease(t*2),"sorry" if t<.3 else "wobble",arms=((-46,24),(10,10)),lean=18+4*sin(T*9),head=(10,0,8),T=T); cam((-.4,-7.4,4.6),(-3.2,2,3.9),22,.06,(-3.4,1.4,4.4))
@S(8)
def _(t,T,u): groom(T); w=sin(T*22); G.pose((0,1,0),0,"dread",legs=(8+9*w,8-9*w),arms=((34,-10),(34,-10)),lean=16,T=T); cam((1.2,-5.4,1.1),(0,.6,mix(1.3,2.4,u)),22,.08,(0,.5,1.2),.04,T)
@S(8,.47)
def _(t,T,u): groom(T); h=.25*abs(sin(t*15)); G.pose((0,1,0),0,"fear",arms=((168,-10+20*h),(168,-10+20*h)),head=(0,0,6*sin(t*14)),T=T); cam((.3,-6.4,5.8),(0,1,5.3),33,.08,(0,.3,5.2),.05,T)
@S(9)
def _(t,T,u): groom(T); e=ease(t/.8); G.pose((mix(1.4,5.6,e),2,.05*abs(sin(t*12))*(t<.8)),90,"unsure",arms=DN,T=T); point(3,(9.4,-1.2,8.4),1500,(1,.9,.75),.6); cam((-1.9,-1.6,5.5),(10.3,3.0,4.6),21,.03,(14.5,2,4.6))
@S(9,.50)
def _(t,T,u): groom(T); G.pose((6.2,2,0),90,"ok_flat" if t<.1 else "scream",arms=((150,40),(150,40)) if t>.1 else DN,T=T); point(3,(9.4,-1.2,8.4),1500,(1,.9,.75),.6); cam((mix(2.2,3.6,ease(t*3)),-3.0,5.2),(14.2,2.1,4.7),30,.03,(14.2,2,4.8),.1*math.exp(-3*t),T)
@S(10)
def _(t,T,u): groom(T); q=.1*sin(T*16); G.pose((1,1,0),-4,"gasp",arms=((118+6*sin(T*10),-26),(118-6*sin(T*10),-26)),head=(0,10*sin(t*5),0),T=T); cam((1.6-1.2*u,-7.2,4.9),(1,1,4.6),27,.08,(1,.4,4.9))
@S(11)
def _(t,T,u): groom(T); G.pose((0,1,0),mix(40,0,ease((t-.9)*4)),"ok_flat" if t<.9 else "ok_o",arms=((110,-30),(6,6)) if t<1.4 else ((40,40),(40,40)),head=(10*(t<.9),0,8*(t<.9)),T=T); cam((0,mix(-8.6,-5.0,ease((t-1.2)/.8)),5),(0,1,4.8),27,.08,(0,.4,4.9))
# ================================================================= the chase
GH=(17.8,-35)     # Grandpa's house is a real one on the main street side
@S(12)
def _(t,T,u): day(T,-40,8,("Mayor",)); e=cl(t/1.6); G.pose((mix(2.4,.6,e),-50,Z0),-30,"yell",arms=((60+30*sin(T*9),10),(60-30*sin(T*9),10)),legs=(-26*sin(T*9),26*sin(T*9)),lean=16,up=.1*abs(cos(T*9)),T=T); pdoor((-8.6,12,.3),20); put(CANE,(mix(2.4,.6,e)-1.7,-51.2,Z0),(8*sin(T*9),0,0),1.1); cam((-1.0,-60.6,4),(.9,-50,3.9),22,.06,(1,-50.6,4.4))
@S(12,.45)
def _(t,T,u): day(T,-20,8,("Girl","Kid")); G.walk((mix(.9,.1,cl(t/2)),-49,Z0),-90,T,3.2,13,face="wobble",lean=9); put(CANE,(mix(.9,.1,cl(t/2))-1.9,-50.3,Z0),(0,-10*sin(T*3),-90),1.1); put(SNAIL,(mix(3.9,-3.6,cl(t/2)),-53.4,Z0),(0,0,-90),1.3); A["Girl"].walk((7-9*t,-45,Z0),-90,T,11,34,face="grin"); cam((0,-60.5,2.6),(0,-49,3.3),20,.06,(0,-51,3))
@S(13)
def _(t,T,u): day(T,6,8); e=ease(t/1); K.pose((1.5,-42,Z0+.9*abs(sin(T*8))),200*t,"joy",arms=UP,T=T); G.pose((-3.0,-50,Z0),180,"shock_flat",arms=((20,24),(20,24)),head=(4,0,0)); cam((-.2,mix(-59,-56.6,e),5.2),(.4,-43,4.4),20,.05,(1.5,-42,4))
@S(13,.36)
def _(t,T,u): day(T,-20,8); K.pose((0,-50,Z0),14*sin(t*6),"grin",arms=((40,-34),(40,-34)),T=T); cam((1.2,-56.6,mix(2.4,3.8,u)),(0,-50,mix(2.6,3.7,u)),25,.09,(0,-50.5,3.4))
@S(13,.68)
def _(t,T,u): day(T,-20,8); K.pose((0,-50,Z0),0,"laugh",arms=((160,-14),(160,-14)),head=(0,0,10*sin(t*12)),T=T); cam((-.8,-57.0,6.2),(0,-50,5.4),28,.09,(0,-50.5,5.2))
@S(14)
def _(t,T,u): day(T,-60,10); y=-20-24*t; K.walk((0,y,Z0),0,T,17,64,face="joy",lean=12); cam((1.8,y-8.6,2.8),(0,y,3.9),19,.06,(0,y-.5,4),.05,T)
@S(14,.26)
def _(t,T,u): day(T,-20,8,("Mayor","Spots")); q=cl(t/.9); [A[m].pose((x,-50,-.45+Z0),0,"ok_o",legs=(80,80),arms=DN,head=(40*min(1,q*2),0,0),T=T) for m,x in (("Mayor",-1.2),("Spots",1.2))]; put(BENP,(0,-49.7,Z0)); z=5.6*4*q*(1-q); K.pose((0,mix(-42,-57,q),Z0+.3+1.45*z),T*0,"laugh",arms=((120,70),(120,70)),legs=(50,-40),lean=20*cos(q*3.1),T=T); cam((2.6,-62.6,2.2),(0,-49,mix(4.4,6.0,sin(q*3.1))),18,.05,(0,-50,4))
@S(14,.50)
def _(t,T,u): day(T,-20,8); w=sin(T*15); K.pose((0,-50,Z0),0,("laugh","gasp")[int(T*7)%2],arms=((112+10*w,-16),(112-10*w,-16)),head=(0,12*w,6*w),T=T); [put(o,p,(r,0,a),1.15) for o,p,r,a in zip(ICE,((-1.85,-51.5+.2*w,3.4),(0,-51.9,1.55-.2*w),(1.85,-51.5-.2*w,3.4)),(-12,-20,-12),(0,0,0))]; cam((.6,-58.8+.6*u,4.9),(0,-50,4.5),25,.08,(0,-51,4.7))
@S(15)
def _(t,T,u): day(T,-20,12,face="shock_flat"); j=abs(sin(T*12)); G.pose((0,-50,Z0+.25*j),0,"yell" if t<.55 or t>1.0 else "mad~",arms=((150+14*sin(T*18),14),(20,10)) if t<.9 else ((92,4),(20,10)),lean=8,T=T); put(CANE,(-1.75,-50.6,6.2+.25*j),(0,18*sin(T*18),0),1.1) if t<.9 else None; cam((.3,mix(-57.4,-58.6,u),4.2),(0,-50,4.7),24,.07,(0,-50.6,4.8),.1*math.exp(-3*t),T)
@S(16)
def _(t,T,u): day(T,-20,10); r=ease((t-.38)*6); y=-50+26*max(0,t-.5)**1.3*1.6; K.pose((0,y,Z0+.1*abs(sin(T*17))*(t>.5)),180*r,"shock_flat" if t<.4 else "grin",arms=((60*sin(T*17)*r,8),(-60*sin(T*17)*r,8)),legs=(-55*sin(T*17)*r,55*sin(T*17)*r),lean=14*r,T=T); [put(o,((i-1)*1.3,-51.4,max(.3,3.4-14*max(0,t-.45)**2*3)),(160*max(0,t-.45)*(i+1),90*max(0,t-.45),0),1.1) for i,o in enumerate(ICE)]; cam((.7,-60.4,3.7),(0,-49,4.0),22,.06,(0,-50,4))
def chase(t,T,x,y0,d,bx_,cy,lens=17,cz=5,gap=9.5,v=11):
    y=y0+d*v*t; K.walk((x,y+d*gap,Z0),180 if d>0 else 0,T,17,62,face="joy",lean=12); G.walk((x,y,Z0),180 if d>0 else 0,T,7,28,face="yell",lean=18,arms=((150+15*sin(T*14),14),(40*sin(T*7),8)))
@S(17)
def _(t,T,u):
    day(T,-60,0); x=25+11*t; K.walk((x+8.5,10,.1),90,T,17,62,face="joy",lean=12); G.walk((x,10.6,.1),90,T,7,30,face="yell",lean=18,arms=((150+15*sin(T*14),14),(40*sin(T*7),8))); put(CANE,(x+.4,8.9,6.1),(20*sin(T*14),0,90),1)
    [A[m].pose((a,15.5,.27),b,"shock_flat",arms=DN,T=T) for m,a,b in (("Flannel",25,20),("Girl",33,-10),("Bangs",44,-20))]; cam((x+3.5,-4.6,4.4),(x+4.5,30,9.0),16,.03,(x+4,10,4))
@S(17,.52)
def _(t,T,u): day(T,-60,0); y=-50+14*t; K.walk((-5,y+8.5,Z0),180,T,17,62,face="joy",lean=12); G.walk((-5.2,y,Z0),180,T,7,30,face="yell",lean=18,arms=((150+15*sin(T*14),14),(40*sin(T*7),8))); [A[m].pose((-9,a,.27),b,"shock_flat",arms=((120,-30),(120,-30)),T=T) for m,a,b in (("Baker",-36,60),("Sporty",-29,80),("Coral",-42,70))]; cam((5.0,y-1,4.9),(-9,y+5.2,5.6),12,.03,(-5,y+4,4))
@S(18)
def _(t,T,u): day(T,-20,10); z=mix(1.0,-.45,ease(t*5)); G.pose((0,-50.2,z+Z0+.06*sin(T*14)),0,"sorry" if int(T*4)%2 else "ok_o",legs=(80,80),arms=((16,24),(16,24)),head=(14*sin(T*7),0,0),lean=-4,T=T); put(BENP,(0,-49.9,Z0)); cam((.9,-59.4,3.6),(0,-50,3.5),23,.07,(0,-50.6,4))
@S(18,.50)
def _(t,T,u): day(T,-20,8); z=mix(.6,-1.75,ease(t*6)); G.pose((0,-50.2,z+Z0+.06*sin(T*14)),-16,"wobble",legs=(86,86),arms=((-30,24),(-30,24)),head=(20,0,10),lean=-14,T=T); put(SNAIL,(3.2-1.6*t,-53,Z0),(0,0,-90),1.3); cam((-.8,-59.2,2.3),(0,-50,2.2),23,.07,(0,-50.6,3))
# ================================================================= the swings
@S(19)
def _(t,T,u): bigtown("dusk",T); far(T); swingset(); th=26*sin(T*2.1); sit(K,0,th,face="laugh",legs=(78+20*sin(T*2.1),)*2); swing(1,3*sin(T)); y=mix(HY+28,HY+22,u); G.walk((8.6,y,HZ(8.6,y)),12,T,4,20,face="sad_flat",lean=14); warmfill(9000); cam((6.6,HY+39,SWZ+5.5),(.6,HY,SWZ+4.4),16,.03,(0,HY,SWZ+4))
@S(19,.52)
def _(t,T,u): hill("dusk",T); th=28*sin(T*2.1); sit(K,0,th,face="laugh",legs=(78+20*sin(T*2.1),)*2); warmfill(); cam((1.5,HY+15-1*u,SWZ+2.8),(-2.2,HY,SWZ+5.0),18,.05,(-2.5,HY,SWZ+4))
GP=(3.6,HY+3.6); 
def gst(T,face,f=((8,8),(8,8)),**k): k.setdefault("yaw",-114); k.setdefault("lean",8); yw=k.pop("yaw"); G.pose((GP[0],GP[1],HZ(*GP)),yw,face,arms=f,T=T,**k)
@S(20)
def _(t,T,u): hill("dusk",T); sit(K,0,20*sin(T*2),face="laugh"); gst(T,"sad~",((40,14),(8,8))); warmfill(); cam((-3.6,HY+10.4,SWZ+4.9),(3.4,HY+3.2,SWZ+4.3),28,.08,(GP[0],GP[1],SWZ+4.6))
@S(21)
def _(t,T,u): hill("dusk",T); th=20*sin(T*2)*math.exp(-1.6*t); sit(K,0,th,face="laugh" if t<.35 else "happy_flat" if t<.75 else "sad_flat",head=(-16*ease((t-.6)*2),-30*ease((t-.3)*3),0)); gst(T,"sad_flat"); warmfill(); cam((-1.4,HY+9.6-.6*u,SWZ+4.6),(-2.9,HY,SWZ+4.1),26,.08,(-2.5,HY,SWZ+4.5))
@S(22)
def _(t,T,u): hill("dusk",T); sit(K,0,3*sin(T*1.3),face="sad~",head=(-14,-24,0)); gst(T,"unsure"); warmfill(); cam((6.4,HY+12.5,SWZ+5.6),(-1.6,HY,SWZ+4),24,.07,(-2.5,HY,SWZ+4.5))
@S(22,.48)
def _(t,T,u): hill("dusk",T); sit(K,0,3*sin(T*1.3),face="sad~",head=(-4,-34,4)); warmfill(); cam((-.6,HY+8.2-.5*u,SWZ+4.8),(-3,HY,SWZ+4.5),30,.09,(-2.5,HY-.3,SWZ+4.8))
@S(23)
def _(t,T,u): bigtown("dusk",T); far(T); x=9-11*t; K.walk((x,HY+13,HZ(x,HY+13)+.2),-60,T,14,58,face="laugh",lean=8,arms=((120,60),(120,60))); sparks((x+2,HY+13,SWZ-1),T,2.4,5,14); cam((.5,HY+1.5,SWZ+3.4),(.5,HY+30,SWZ+1.4),17,.04,(3,HY+13,SWZ+2))
@S(23,.55)
def _(t,T,u): hill("dusk",T); sit(K,0,2*sin(T*1.3),face="cry~",head=(-16,-20,0)); warmfill(); cam((-1.8,HY+8.4,SWZ+4),(-2.5,HY,SWZ+4.3),29,.09,(-2.5,HY-.3,SWZ+4.6))
@S(24)
def _(t,T,u): hill("dusk",T); sit(K,0,2*sin(T*1.3),face="sad_flat",head=(-10,0,0)); gst(T,"ok_flat" if t<.4 else "dread",((74,-52),(8,8)),yaw=-160,lean=mix(4,12,ease((t-.3)*3))); warmfill(); cam((.4,HY+14.4,SWZ+5),(3.2,HY+3.4,SWZ+4.2),25,.08,(GP[0],GP[1],SWZ+4.6))
@S(25)
def _(t,T,u): 
    hill("dusk",T); b=(t%1.25)/1.25; q=1+.28*math.exp(-9*b)+.16*math.exp(-10*abs(b-.2)); gst(T,"dread",((70,-50),(8,8)),yaw=180,lean=2,head=(-20,0,0)); HEARTM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=.3+2.4*math.exp(-6*b); put(HEART,(GP[0]+.1,GP[1]+.95,SWZ+3.1),(0,0,180),.34*q); point(0,(GP[0],GP[1]+1.9,SWZ+3.2),120*math.exp(-5*b)+8,(1,.25,.35),.3); warmfill(3200); cam((GP[0]-.4,GP[1]+mix(7.6,6.4,u),SWZ+4),(GP[0],GP[1],SWZ+3.8),25,.09,(GP[0],GP[1]+.6,SWZ+3.6))
@S(25,.55)
def _(t,T,u): hill("dusk",T); gst(T,"wobble" if t<.9 else "sorry",((70,-50),(8,8)),yaw=-170,lean=10+2*sin(T*2),head=(-12,0,8)); warmfill(3600); cam((1.0,HY+12,SWZ+4.4),(3.5,GP[1],SWZ+4.3),29,.09,(GP[0],GP[1],SWZ+4.7))
@S(26)
def _(t,T,u): hill("dusk",T); sit(K,0,2*sin(T*1.3),face="sad_flat",head=(-4,-38,0)); gst(T,"sad~",((36,10),(8,8)),lean=14); warmfill(); cam((-.4+.8*u,HY+17.4,SWZ+5.4),(.3,HY,SWZ+4.0),22,.05,(0,HY+2,SWZ+4.4))
@S(27)
def _(t,T,u): hill("dusk",T); sit(K,0,1.5*sin(T*1.1),face="sad_flat" if t<.7 else "sorry",head=(mix(0,-26,ease(t/.9)),mix(-34,0,ease(t/.9)),0)); warmfill(4000); cam((-2.2,HY+8.2,SWZ+4.2),(-2.5,HY,SWZ+4.1),28,.09,(-2.5,HY-.3,SWZ+4.5))
@S(28)
def _(t,T,u): hill("dusk",T); w=3*sin(T*2); sit(K,0,1.2*sin(T*1.1),face="teary",arms=((66+w,-10),(66-w,-10)),head=(-26,0,0)); warmfill(4000); cam((-3.0,HY+6.4,SWZ+6.8),(-2.5,HY+.6,SWZ+3.5),26,.08,(-2.5,HY+1.3,SWZ+3.6))
@S(29)
def _(t,T,u): hill("dusk",T); sit(K,0,1.2*sin(T*1.1),face="teary",head=(-6,-40*ease(t*2),0)); gst(T,"sad~",((52,0),(40,10)),lean=18,yaw=-104); warmfill(); cam((-7.6,HY+10.4,SWZ+5.6),(1.4,HY+1.8,SWZ+4.3),24,.07,(GP[0],GP[1],SWZ+4.7))
@S(29,.55)
def _(t,T,u): hill("dusk",T); gst(T,"sob" if False else "cry~",((60,-20),(60,-20)),lean=12,yaw=-150); warmfill(4200); cam((.2,HY+11.4-.5*u,SWZ+4.9),(3.5,GP[1],SWZ+4.6),31,.09,(GP[0],GP[1],SWZ+4.8))
@S(30)
def _(t,T,u): hill("dusk",T); sit(K,0,1.2*sin(T*1.1),face="softcry" if t>.5 else "warm",head=(0,26*sin(t*5.5)*math.exp(-.5*t),0)); warmfill(4200); cam((-1.6,HY+8.2-.5*u,SWZ+4.7),(-2.5,HY,SWZ+4.4),30,.09,(-2.5,HY-.3,SWZ+4.8))
@S(31)
def _(t,T,u): hill("dusk",T); sit(K,0,1.2*sin(T*1.1),face="happy~",head=(0,-40,0),arms=((60,46),(158,9))); gst(T,"teary",lean=12,yaw=-104); warmfill(); cam((5.0,HY+13.6,SWZ+5.2),(-.8,HY+1,SWZ+4.1),23,.06,(-2.5,HY,SWZ+4.6))
@S(31,.52)
def _(t,T,u): hill("dusk",T); sit(K,0,1.2*sin(T*1.1),face="happy~",head=(4,-22,0)); warmfill(4600); cam((.2,HY+8.6-.8*u,SWZ+4.6),(-3,HY,SWZ+4.5),30,.09,(-2.5,HY-.3,SWZ+4.8))
@S(32)
def _(t,T,u): hill("dusk",T); th=4*sin(T*1.3); sit(K,0,th,face="warm",head=(0,-26,0)); s=ease((t-.35)*3); sit(G,1,-3*s+2*sin(T*1.2)*s,face="unsure" if t<.8 else "warm",head=(0,26*s,0)); G.root.location.z+=1.0*(1-s); warmfill(); cam((0,HY+19-1*u,SWZ+5),(0,HY,SWZ+4.6),19,.05,(0,HY,SWZ+4.4))
@S(33)
def _(t,T,u): bigtown("dusk",T); far(T); swingset(); sit(K,0,10*sin(T*1.5),face="smile"); sit(G,1,10*sin(T*1.5+.5),face="warm"); put(SUND,(0,1150,mix(330,190,cl(t/2.6))),(0,0,0),125); cam((0,HY-19+1.4*u,SWZ+9.4),(0,HY+30,SWZ+3.2),16,.02,(0,HY,SWZ+4))
@S(34)
def _(t,T,u): hill("late",T); e=ease(t/.8); sit(K,0,1*sin(T),face="warm",arms=((14,mix(8,52,e)),(158,9)),head=(0,-20,0)); sit(G,1,1*sin(T),face="warm",arms=((158,9),(14,mix(8,52,e))),head=(0,20,0)); area(0,(0,HY+15,SWZ+9),(0,HY,SWZ+4),1700,(1,.66,.5),6); cam((0,HY+10.8-.8*u,SWZ+4.6),(0,HY,SWZ+3.9),21,.07,(0,HY+.3,SWZ+4))
@S(34,.42)
def _(t,T,u): hill("late",T); f="warm" if t<.5 else "blink"; sit(K,0,1*sin(T),face=f,arms=((14,52),(158,9)),head=(-10*ease((t-.4)*2),0,-12*ease((t-.4)*2))); sit(G,1,1*sin(T),face=f,arms=((158,9),(14,52)),head=(-10*ease((t-.4)*2),0,12*ease((t-.4)*2))); area(0,(0,HY+15,SWZ+9),(0,HY,SWZ+4),1500,(1,.66,.5),6); cam((0,HY+15.4+2*u,SWZ+5.2),(0,HY,SWZ+4.5),21,.06,(0,HY,SWZ+4.4)); sc.view_settings.exposure-=8*ease((t-1.75)/.5)
# ================================================================= the morning after
SLP=dict(face="blink",head=(-10,0,10),arms=((158,9),(12,10)))
@S(35)
def _(t,T,u): hill("dawn",T); sit(G,1,0,**SLP); sit(K,0,2*sin(T),face="sleep" if t<.45 else "ok_flat" if t<.9 else "shock_flat" if t<1.3 else "grin",head=(mix(-14,0,ease((t-.4)*4)),0,0),arms=((158,9),(20,20)) if t<.9 else ((74+6*sin(T*9),-4),(74-6*sin(T*9),-4))); sc.view_settings.exposure+=-7*(1-ease(t/.5)); area(0,(-8,HY+18,SWZ+12),(0,HY,SWZ+4),3600,(1,.84,.66),7); cam((-1.2,HY+10,SWZ+4.8),(-2.9,HY,SWZ+4.2),25,.08,(-2.5,HY,SWZ+4.6))
@S(36)
def _(t,T,u): hill("dawn",T); sit(G,1,0,**SLP); sit(K,0,3*sin(T*5),face="happy~",head=(2,-44,0),arms=((70+10*sin(T*13),46),(158,9))); area(0,(-8,HY+18,SWZ+12),(0,HY,SWZ+4),3600,(1,.84,.66),7); cam((1.2,HY+17-.6*u,SWZ+5),(.2,HY,SWZ+4.2),21,.05,(0,HY,SWZ+4.4))
@S(37)
def _(t,T,u): hill("dawn",T); sit(G,1,0,**SLP); sit(K,0,0,face="grin" if t<.5 else "happy_flat" if t<1.0 else "dread",head=(0,-28,0)); area(0,(-8,HY+18,SWZ+12),(0,HY,SWZ+4),3000,(1,.84,.66),7); cam((-.4,HY+mix(13.5,11.2,u),SWZ+4.8),(-.1,HY,SWZ+4.3),21,.05,(0,HY,SWZ+4.5))
def ask(T,t,who,n=6,**k): day(T,-20,n,(who,),"grey"); K.pose((-2,-50,Z0),62,"sad~",arms=((50,10),(8,8)),T=T)
@S(38)
def _(t,T,u): day(T,-20,7,(),"grey"); MM.pose((2.1,-47.8,1.75),-24,"grin",arms=((80,6),(80,6)),legs=(80,80),lean=80,head=(50,0,16*sin(T*6)),T=T); K.pose((-2.3,-50,Z0),58,"sad~",arms=((60,14),(8,8)),lean=10,T=T); cam((.4,-60.2,4),(0,-50,3.6),22,.06,(-1,-50.5,4))
@S(38,.33)
def _(t,T,u): day(T,-20,7,("Mayor",),"grey"); A["Mayor"].pose((2.1,-49.6,Z0),-44,"unsure",arms=((20,16),(20,16)),head=(0,22*sin(t*7),0),T=T); K.pose((-2.1,-50,Z0),62,"sad~",arms=((110,20),(8,8)),head=(8,0,0),T=T); cam((-.5,-59.8,4.8),(.2,-50,4.4),22,.06,(-1,-50.5,4.4))
@S(38,.64)
def _(t,T,u): day(T,-20,7,(),"grey"); dog_((1.9,-50,Z0),-40,T,0,1,1,1.2); DOG.rotation_euler[1]=DLEG.rotation_euler[1]=MBAG.rotation_euler[1]=rad(12*sin(t*3)); MCAP.rotation_euler[1]=rad(12*sin(t*3)); K.pose((-1.9,-50,Z0-.9),68,"cry~",arms=((74,4),(30,4)),legs=(70,-20),lean=6,T=T); cam((.2,-58.6,3.2),(.1,-50,2.9),23,.07,(-1,-50.5,3))
@S(39)
def _(t,T,u):
    sk=("Flannel","Sunhat","Orange","Violet","Teacher","Curly"); day(T,0,8,sk,"grey"); y=-34-6.0*t
    for i,m in enumerate(sk): g=(-1,1)[i%2]; yy=-35-3.1*i; d=abs(yy-y); A[m].pose((g*3.7,yy,Z0),g*-52,"unsure",head=(0,24*sin(T*7+i) if d<5 else 0,0),arms=DN,T=T)
    K.walk((0,y,Z0),40*sin(t*3.6),T,9,36,face="cry~"); cam((.5,y-11.4,5),(0,y,4.3),21,.06,(0,y-.5,4.5))
@S(40)
def _(t,T,u): day(T,-5,14,(),"grey",face="sad_flat"); K.pose((0,-50,Z0),0,"dread" if t<.5 else "sorry",head=(-16*ease(t*2),0,0),T=T); e=ease(t/1.3); .75<t<1.05 and skyeyes((0,700,330),24); cam((0,mix(-58,-68,e),mix(4.6,13,e)),(0,-50,3.8),21,.05,(0,-50,4))
@S(41)
def _(t,T,u): hill("grey",T); p=(0,HY+9,HZ(0,HY+9)); e=ease((t-.55)*3); K.pose(p,180,"sad_flat" if t<.9 else "ok_o",arms=((mix(24,70,e),-18),(mix(8,70,e),-18)),head=(-14,0,0),T=T); t>.55 and note(NA,(0,HY+9+mix(.7,1.75,e),p[2]+mix(2.6,3.5,e)),(0,0,180)); area(0,(-6,HY+26,SWZ+9),(0,HY+9,SWZ+2),1800,(1,.9,.8),6); cam((.9,HY+18.4-.7*u,p[2]+4.7),(0,HY+9,p[2]+3.9),25,.07,(0,HY+10,p[2]+4.3))
@S(42)
def _(t,T,u): hill("grey",T); note(BIGA,(0,HY+14,SWZ+22),(-4,0,3+2*sin(t))); area(0,(-8,HY,SWZ+34),(0,HY+14,SWZ+22),5200,(1,.9,.76),8); cam((mix(-.6,.5,u),HY-6.5+1.2*u,SWZ+22),(0,HY+14,SWZ+21.6),22,.03)
@S(42,.56)
def _(t,T,u): hill("grey",T); p=(0,HY+9,HZ(0,HY+9)); K.pose(p,180,"softcry" if t>.4 else "teary",arms=((72,-18),(72,-18)),head=(-12,0,0),T=T); note(NA,(0,HY+10.75,p[2]+3.3),(0,0,180)); area(0,(-6,HY+26,SWZ+9),(0,HY+9,SWZ+2),1800,(1,.9,.8),6); cam((-.5,HY+17-.7*u,p[2]+4.9),(0,HY+9,p[2]+4.3),29,.08,(0,HY+9.8,p[2]+4.6))
# ================================================================= every night
def nfill(e=1500,c=(.62,.74,1)): area(0,(-8,HY+18,SWZ+13),(0,HY,SWZ+4),e,c,7); area(1,(8,HY-12,SWZ+12),(0,HY,SWZ+4),900,(1,.72,.45),5)
@S(43)
def _(t,T,u): bigtown("night",T); far(T); swingset(); swing(0,2*sin(T)); swing(1,2*sin(T+1)); y=mix(HY+30,HY+17,cl(t/2.6)); K.walk((0,y,HZ(0,y)),0,T,6,26,face="sad_flat"); nfill(2200); cam((0,HY-15,SWZ+8.6),(0,HY+22,SWZ+.6),17,.03,(0,y,SWZ))
@S(44)
def _(t,T,u): hill("night",T); sit(K,0,4*sin(T*1.3),face="sad_flat",head=(-6,0,0)); swing(1,2*sin(T)); nfill(); cam((-1.0,HY+12-.6*u,SWZ+4.7),(-2.6,HY,SWZ+4.3),24,.07,(-2.5,HY,SWZ+4.5))
@S(44,.45)
def _(t,T,u): hill("night",T); a=sin(T*1.9); sit(K,0,2*sin(T*1.3),face="sad_flat" if t<1 else "softcry",head=(-2,-42,0),arms=((30+14*a,60),(158,9))); swing(1,22*sin(T*1.9-.5)); nfill(); cam((1.4,HY+18,SWZ+5),(.3,HY,SWZ+4.6),20,.05,(0,HY,SWZ+4.4))
@S(45)
def _(t,T,u): bigtown("night",T); far(T); swingset(); sit(K,0,2*sin(T*1.3),face="sad_flat"); swing(1,16*sin(T*1.9)); cam((0,HY-24+2*u,SWZ+13.5),(0,HY+40,SWZ+2),16,.02,(0,HY,SWZ+4))
@S(46)
def _(t,T,u): bigtown("night",T,0); swingset(); sit(K,0,2*sin(T*1.3),face="warm",head=(24,0,0)); swing(1,10*sin(T*1.9)); constell((0,720,960),58,t-.25,T); cam((0,HY-15,SWZ+2.5),(0,HY+30,mix(SWZ+20,SWZ+40,ease(t/1.2))),14,.02,(0,HY,SWZ+5))
# ================================================================= the page
@S(47)
def _(t,T,u): hill("night",T); p=(-2.5,HY+1.75,SWZ+3.6); q=ease((t-.8)*2.6); sit(K,0,0,face="sad_flat" if t<1.2 else "unsure",arms=((72,-18),(72,-18)),head=(-12,0,0)); o=NA if q<.5 else NB; note(o,p,(0,0,180+(180*q if q<.5 else 180*q-180))); nfill(); point(0,(-2.5,HY+4.5,SWZ+6),60,(1,.8,.5),.5); cam((-1.6,HY+9.4-.7*u,SWZ+5),(-3.0,HY,SWZ+4.1),26,.07,(-2.5,HY+.6,SWZ+4.3))
def page(t,T,c,d,z,ln=26,yw=0,pg=None): bigtown("night",T,0); P=(0,HY+20,SWZ+40); note(pg or BIGC,P,(0,0,2*sin(t*.8)+yw)); put(TORN,P,(0,0,2*sin(t*.8)+yw)); area(0,(-7,P[1]-14,P[2]+10),P,4200,(1,.86,.66),7); cam((c[0],P[1]-d,P[2]+z+c[1]),(c[0],P[1],P[2]+z),ln,.05)
@S(48)
def _(t,T,u): page(t,T,(0,0),mix(24,21,u),0,22,10*math.exp(-3*t))
@S(48,.45)
def _(t,T,u): bigtown("night",T,0); P=(0,HY+20,SWZ+40); note(BIGC,P); put(TORN,P); area(0,(-9,P[1]-12,P[2]+8),P,4200,(1,.86,.66),7); cam((mix(-7.4,-5.6,u),P[1]-8.6,P[2]+.2),(-3.5,P[1],P[2]-.2),20,.06,(-4.5,P[1],P[2]+2))
@S(49)
def _(t,T,u): page(t,T,(0,0),mix(15,13,cl(u)),mix(1.1,.3,cl(u)),25)
@S(49,.30)
def _(t,T,u): page(t,T,(-.4,0),9.2,mix(-.45,-.55,cl(u)),25); HL(0,0,t)
@S(49,.52)
def _(t,T,u): page(t,T,(-.4,0),9.2,mix(-.55,-.65,cl(u)),25); HL(1,0,t)
@S(49,.72)
def _(t,T,u): page(t,T,(-.4,0),9.2,mix(-.65,-.8,cl(u)),25); HL(2,0,t)
@S(50)
def _(t,T,u): hill("night",T); sit(K,0,0,face="unsure" if t<.7 else "dread",arms=((72,-18),(72,-18)),head=(-12,0,0)); note(NB,(-2.5,HY+1.75,SWZ+3.5),(0,0,180)); nfill(); point(0,(-2.5,HY+4.5,SWZ+5),60,(1,.8,.5),.5); cam((-3.3,HY+7.6-1*u,SWZ+5),(-2.5,HY,SWZ+4.6),30,.08,(-2.5,HY,SWZ+4.8))
@S(51)
def _(t,T,u): page(t,T,(-.1,0),mix(14,9.2,ease(t/1.6)),mix(-3.2,-4.55,ease(t/1.2)),25,pg=BIGB)
@S(52)
def _(t,T,u): hill("night",T); K.pose((-1,HY+9,HZ(-1,HY+9)),180,"shock_flat" if t<.55 else "mad_flat",arms=((30,10),(30,10)),T=T); note(NB,(-2.9,HY+10.6,SWZ+2.4),(0,0,150)); nfill(2000); z=HZ(-1,HY+9); cam((-.8,HY+mix(18.4,15.4,ease(t/.8)),z+4.6),(-1,HY+9,z+4.6),28,.08,(-1,HY+9.6,z+4.7))
@S(53)
def _(t,T,u): hill("night",T); z=HZ(0,HY+12); K.pose((0,HY+12,z),180,"mad_flat",head=(34*ease(t*2),0,0),T=T); nfill(1800); cbook((0,900,640),300,0,(28,0)); [setattr(o,"hide_render",True) for o in CB]; cam((-.4,HY+4.2,z+2.0),(0,HY+22,z+mix(7,12,ease(t/1))),16,.03,(0,HY+12,z+4))
@S(54)
def _(t,T,u): hill("night",T); z=HZ(0,HY+12); K.pose((0,HY+12,z),180,"cry_talk" if int(T*7)%2 and t<1 else "cry_flat",head=(20,0,0),arms=((16,14),(16,14)),T=T); area(0,(-7,HY+30,z+13),(0,HY+12,z+4),2000,(.66,.76,1),7); area(1,(8,HY+4,z+9),(0,HY+12,z+4),900,(1,.7,.45),5); cam((.3,HY+20.6-1*u,z+6.4),(0,HY+12,z+4.9),27,.08,(0,HY+12.5,z+5))
@S(55)
def _(t,T,u): bigtown("night",T,0); cbook((0,640,480),205,ease((t-.5)/1.5),(30,0)); area(2,(-60,420,620),(0,640,470),2600000,(.74,.80,1),70); cam((0,HY+12,SWZ+4),(0,640,mix(440,470,ease(t/1.5))),20,.01,(0,640,480))
# ================================================================= things get weird
def weird(T,pe=0,ce=0,n=6,**k): day(T,-15,n,("Flannel","Pink"),"weird",**k); pe and papers(pe,T); ce and clays(ce,T)
wave=lambda t,v=70:(lambda y:cl((t*v-(y+60))/14)); ALL=lambda y:1
@S(56)
def _(t,T,u): weird(T,n=10,face="shock_flat"); k=ease(t/.5); K.pose((0,-50,Z0+.12*abs(sin(T*38))*k),0,"ok_flat" if t<.35 else "scared_flat",arms=((20,30),(20,30)),head=(0,24*sin(t*6),0),T=T); cam((.5,-59.5,4.4),(0,-50,4.6),21,.06,(0,-50.5,4.5),.32*k,T)
@S(57)
def _(t,T,u): weird(T,wave(t),0); K.pose((1.5,-50,Z0),150,"gasp",arms=((8,24),(8,24)),head=(6,20,0),T=T); cam((4.6,-63,6),(-9,-30,6.6),16,.03,(-9,-40,6),.08*math.exp(-2*t),T)
@S(58)
def _(t,T,u): weird(T,ALL,wave(t)); K.pose((-1.5,-50,Z0),210,"gasp",arms=((8,24),(8,24)),head=(6,-20,0),T=T); cam((-5.4,-63,6.4),(8,-34,6.0),16,.03,(9,-40,6),.08*math.exp(-2*t),T)
@S(59)
def _(t,T,u): 
    weird(T,ALL,ALL,5); q=.3*abs(sin(t*9)); dog_((-.2,-49,Z0),14,T,0,1,1,1.3,10*abs(sin(t*9)))
    for i,(o,cx,cz) in enumerate(PX): e=cl((t-.55-.012*i)/.35); g=back(e); s=.30*g; a=(-.2,-51.6,3.3); b=((cx-11.5)*.33,-53.2,6.0+cz*.33+.08*sin(T*6+cx)); put(o,tuple(mix(x,y,g) for x,y in zip(a,b)),(0,0,0),max(.001,s))
    cam((.4,-62.5,4.4),(0,-50,4.9),20,.03,(0,-52,5))
@S(60)
def _(t,T,u): weird(T,ALL,ALL,4,face="shock_flat"); K.pose((0,-50,Z0+.15*abs(sin(T*12))),0,"yell" if int(T*6)%3 else "scared_o",arms=((120,-4),(120,-4)),head=(0,20*sin(t*7),0),T=T); e=ease(t/1.2); cam((0,mix(-57.6,-66,e),mix(4.6,7.6,e)),(0,mix(-50,-40,e),mix(4.7,6.4,e)),mix(22,17,e),.04,(0,-50,4.5),.06,T)
DP=(5.6,HY-11)
def dhill(T,op=0,mood="weird",n=1): bigtown(mood,T); far(T); swingset(); swing(0,1*sin(T)); swing(1,3*sin(T*1.3)); pdoor((DP[0],DP[1],HZ(*DP)+.1),180,op); point(0,(DP[0],DP[1]+4,HZ(*DP)+5),420+6*op,(.72,.42,1),.8)
@S(61)
def _(t,T,u): bigtown("weird",T); far(T); swingset(); swing(0,1*sin(T)); swing(1,3*sin(T)); p=(0,HY+12); z=HZ(*p); K.pose((*p,z),mix(180,40,ease((t-.3)*3)),"scared_flat" if t<.5 else "ok_o",arms=((14,14),(14,14)),T=T); nfill(2600,(.9,.7,1)); cam((-1.2,HY+20.5,z+5),(0,HY+11,z+4.4),25,.07,(0,HY+12.4,z+4.6))
@S(61,.42)
def _(t,T,u): dhill(T); nfill(2200,(.9,.7,1)); p=(-1.4,HY+10); K.pose((*p,HZ(*p)),20,"ok_o",T=T); cam((-2.4,HY+21-1.5*u,SWZ+4.6),(3.2,HY,SWZ+4.2),18,.04,(DP[0],DP[1],SWZ+4))
@S(62)
def _(t,T,u): dhill(T); nfill(2200,(.9,.7,1)); FRAME.hide_render=SEAT[0].hide_render=SEAT[1].hide_render=True; z=HZ(*DP); cam((DP[0]-3+1.0*u,DP[1]+17-2.4*u,z+3.2),(DP[0],DP[1],z+4.1),21,.04)
@S(62,.55)
def _(t,T,u): dhill(T); FRAME.hide_render=SEAT[0].hide_render=SEAT[1].hide_render=True; z=HZ(*DP); cam((DP[0]+19-3*u,DP[1]+31,z+10),(DP[0],DP[1],z+4),22,.02)
@S(63)
def _(t,T,u): dhill(T); nfill(2400,(.9,.7,1)); FRAME.hide_render=SEAT[0].hide_render=SEAT[1].hide_render=True; z=HZ(*DP); K.pose((DP[0]-3.9,DP[1]+2.6,z),mix(66,150,ease((t-.9)*3)),"unsure",arms=((96,-24),(8,8)),head=(4,0,8),T=T); cam((DP[0]-2.6,DP[1]+14.4-.8*u,z+4.9),(DP[0]-1.4,DP[1],z+4.0),22,.05,(DP[0]-3.5,DP[1]+2.6,z+4.4))
@S(64)
def _(t,T,u): dhill(T); FRAME.hide_render=SEAT[0].hide_render=SEAT[1].hide_render=True; z=HZ(*DP); p=(DP[0]-1,DP[1]+6); e=ease((t-.3)*2); K.pose((*p,HZ(*p)),170,"sad_flat" if t<.9 else "mad_flat",arms=((mix(70,20,e),-20),(mix(70,20,e),-20)),head=(-10*(1-e),0,0),T=T); t<1.05 and note(NA,(p[0],p[1]+mix(1.7,.75,e),HZ(*p)+mix(3.4,2.3,e)),(0,0,180)); nfill(2600,(.9,.7,1)); cam((p[0]+1,p[1]+9.4-.8*u,z+4.7),(p[0]+.3,p[1],z+4.0),24,.07,(p[0],p[1]+.5,z+4.3))
@S(64,.57)
def _(t,T,u): op=104*ease(t/.6); dhill(T,op); FRAME.hide_render=SEAT[0].hide_render=SEAT[1].hide_render=True; z=HZ(*DP); y=mix(DP[1]+6.5,DP[1]-.2,cl((t-.25)/1.1)); K.walk((DP[0],y,z+.1),0,T,9,34,face="mad_flat"); K.show(t<1.33); flashp=max(0,t-1.3); sc.view_settings.exposure+=3*math.exp(-8*flashp)*(t>1.3); cam((DP[0]-1.6+1.2*u,DP[1]+15-2*u,z+5),(DP[0],DP[1],z+4),22,.05)
@S(65)
def _(t,T,u): townoff(); NSKY.hide_render=True; world((.01,.008,.03),.5); sun(0,(1,1,1),(0,0,0)); put(FLOOR,(0,0,-.4)); K.pose((0,0,0),12*sin(t*2),"scared_flat",arms=((20,14),(20,14)),head=(6,26*sin(t*2.4),0),T=T); area(0,(0,-1,17),(0,0,0),1500,(.72,.62,1),2.4,40); area(1,(-6,-14,6),(0,0,4),520,(.7,.62,1),4); e=ease(t/1.8); cam((0,mix(-12.5,-17,e),5),(0,0,mix(4.4,5.6,e)),22,.05,(0,0,4.4)); sc.view_settings.exposure+=-6*(1-ease(t/.5))
@S(66)
def _(t,T,u):
    townoff(); NSKY.hide_render=True; world((.01,.008,.03),.5); sun(0,(1,1,1),(0,0,0)); put(FLOOR,(0,0,-.4)); K.pose((0,0,0),180,"scared_flat",arms=((20,14),(20,14)),head=(30*ease(t*2),0,0),T=T); area(0,(0,-1,17),(0,0,0),1500,(.72,.62,1),2.4,40); o=back((t-.45)/.3); bl=.06 if 1.5<t<1.6 else 1
    if t>.45: [put(SKE[4+i],(g*6.4,40,20.5),(0,0,0),(3.0,.3,4.4*max(.02,o)*bl)) or put(SKE[i],(g*6.4,39,20.0),(0,0,0),(1.25,.3,1.8*max(.02,o)*bl)) for i,g in enumerate((-1,1))]
    cam((0,-17.5+1.5*u,3.2),(0,10,mix(5.5,9.2,ease(t/1))),17,.03,(0,0,4.4)); sc.view_settings.exposure-=10*ease((t-FADE)/.6)
# more things used above
BENP=prop(link(BEN.copy()))
HLB=[prop(bx((0,0,0),(1,.02,.62),flat((235,40,50),.8),bev=0)) for _ in range(3)]
def HL(i,z,t):
    for k in range(i+1): zz=(.66,-.14,-1.44)[k]; w=6.3 if k<i else 6.3*ease((t-.1)*3)+.01; put(HLB[k],(-3.5+w/2,HY+20-.85,SWZ+40+zz),(0,0,0),(w,1,.15))
dye_=None
def start_(j): i,a,_=SHOTS[j]; return sum(GUESS[:i])+a*GUESS[i]
def dur(j): return (start_(j+1) if j+1<len(SHOTS) else sum(GUESS))-start_(j)
def frame(j,t):
    for o in HIDE: o.hide_render=False
    HIDE.clear(); i,a,f=SHOTS[j]; T=start_(j)+t; NOW[0]=T; reset(); NR.show(False); TALL.show(False); clayoff(False); cloff(); townoff(); GRM.hide_render=True; BTL.exclude=False; SKY.hide_render=True; sc.render.film_transparent=False; f(t,T,t/dur(j))
if __name__=="__main__":
    Z=sys.argv[sys.argv.index("--")+1:]; O=Z[0]; os.makedirs(O,exist_ok=True); setup(int(Z[1]),int(Z[2])); t0=time.time(); n=0
    json.dump(dict(shots=[(i,a) for i,a,_ in SHOTS],guess=GUESS,lines=LINES),open(O+"/shots.json","w"))
    if Z[3]=="shots": J=range(len(SHOTS)) if Z[5]=="all" else list(map(int,Z[5].split(","))); TT=[(j,dur(j)*float(Z[4]),"%s/%03d.jpg"%(O,j)) for j in J]; TT=TT[int(Z[6])::int(Z[7])] if len(Z)>6 else TT
    elif Z[3]=="move": J=range(len(SHOTS)) if Z[5]=="all" else list(map(int,Z[5].split(","))); TT=[(j,dur(j)*q,"%s/%03d_%d.jpg"%(O,j,k)) for j in J for k,q in enumerate(map(float,Z[4].split(",")))]; TT=TT[int(Z[6])::int(Z[7])]
    else: J=range(len(SHOTS)) if len(Z)<7 else list(map(int,Z[6].split(","))); TT=sorted([(j,k/30,"%s/%03d/%04d.jpg"%(O,j,k)) for j in J for k in range(int((dur(j)*1.25+.35)*30))],key=lambda q:(q[1]>dur(q[0])+.1,q[0],q[1]))[int(Z[4])::int(Z[5])]      # the likely length first, the spare pictures last
    for j,t,fn in TT:
        if Z[3]=="film" and os.path.exists(fn): continue
        try: frame(j,t)
        except Exception as e: import traceback; print("BAD",j,SHOTS[j][0],t); traceback.print_exc(); continue
        os.makedirs(os.path.dirname(fn),exist_ok=True); tmp=O+"/tmp%d.jpg"%os.getpid(); sc.render.filepath=tmp; bpy.ops.render.render(write_still=True); os.replace(tmp,fn); n+=1
    print("DONE",len(SHOTS),"scenes",n,"of",len(TT),"pictures",round((time.time()-t0)/max(1,n),2),"s each",flush=True)

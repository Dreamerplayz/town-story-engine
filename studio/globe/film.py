# blender -b -P studio/globe/film.py -- <out folder> <width> <samples> <fps> <part> <parts> | -- <out folder> <width> <samples> at <t1,t2,..> : The Snow Globe, every picture
import sys; exec(open(__import__("os").path.dirname(__import__("os").path.abspath(__file__))+"/lib.py").read())
FO=["Teacher","Pink","Green","Grey","Flannel","Orange","Rainbow","Denim","Stripe","Baker","Knit","Dad"]
for n in ["Kid","Mayor","Girl"]+FO: Actor(n)
Actor("Big","Kid",1/gs); Actor("BigGirl","Girl",1/gs); Actor("Tiny","Kid",gs); K,MA,GI,BIG,BG_,TI=[ACT[n] for n in ("Kid","Mayor","Girl","Big","BigGirl","Tiny")]
HAND={}
for n in ["Kid","Mayor"]+FO:
    a=ACT[n]; o=link(LANT.copy()); o.parent=a.arm[1]; o.location=(0,-.25,-2.35); o.scale=(1.1,)*3; a.held.append(o); HAND[n]=o; o.hide_render=True
def hold(n): HAND[n].hide_render=False
def car():
    r=M((226,60,60),.25,coat=1); g=M((140,190,230),.1); bx((0,0,1.3),(4.4,8.6,1.5),r,bev=.4); bx((0,.4,2.7),(3.8,4.4,1.6),g,bev=.4); bx((0,.4,3.6),(3.9,4.2,.4),r,bev=.2); bx((0,.4,3.95),(3.7,4,.4),SNOW,bev=.2)
    for x in (-2,2):
        for y in (-2.8,2.8): cone((x,y,.8),.85,.6,INK,.85,20,rot=(0,math.pi/2,0))
    for x in (-1.4,1.4): bx((x,-4.3,1.5),(.8,.2,.5),WARM); bx((x,4.3,1.5),(.8,.2,.5),r)
def cow():
    w=M((248,246,240)); k=M((36,34,40)); pk=M((246,170,176)); bx((0,0,2.9),(2.4,4.6,2.4),w,bev=.3); bx((.9,.7,3.4),(.7,1.6,1.5),k,bev=.2); bx((-.95,-.8,2.9),(.6,1.4,1.4),k,bev=.2); bx((-.3,1.2,4),(1.3,1.2,.3),k); bx((0,-3,4.2),(1.7,1.6,1.8),w,bev=.25); bx((0,-3.85,3.75),(1.5,.5,.8),pk,bev=.15); bx((.55,-3.4,4.8),(.7,.9,.8),k,bev=.1)
    for x in (-.45,.45): ball((x,-3.86,4.62),.24,M((255,255,255),.3)); ball((x,-4.05,4.62),.12,INK); ball((x*.8,-4.1,3.8),.09,k); cone((x*1.7,-2.9,5.3),.14,.6,M((230,214,180)),n=12); bx((x*2.6,-2.8,4.7),(.7,.2,.45),w)
    for x in (-.8,.8):
        for y in (-1.7,1.7): bx((x,y,.9),(.65,.65,1.8),w); bx((x,y,.15),(.7,.7,.35),k)
    bx((0,0,1.6),(1,1,.5),pk,bev=.2); limb((0,2.3,3.6),(0,3.1,2),.16,k)
def beach():
    c=[M((250,90,90)),M((255,250,240))]; limb((-2.6,1,0),(-2.6,1,7.4),.2,TRIM)
    for i in range(12): a,b=rad(30*i),rad(30*i+30); mesh([(-2.6,1,8.3),(-2.6+4.6*math.cos(a),1+4.6*math.sin(a),6.9),(-2.6+4.6*math.cos(b),1+4.6*math.sin(b),6.9)],[(0,1,2)],None,c[i%2])
    ball((-2.6,1,7.95),2.5,SNOW,(1,1,.28)); bx((0,.9,1.1),(2.8,5.4,.3),M((70,180,210)),(rad(-8),0,0)); bx((0,4.1,2.4),(2.8,.3,3.4),M((70,180,210)),(rad(-35),0,0)); [bx((x,y,.5),(.2,.2,1),TRIM) for x in (-1.2,1.2) for y in (-1.4,3)]
CAR,COW,BEACH=[prop(group(n,f)) for n,f in (("car",car),("cow",cow),("beach",beach))]
def shades(): [bx((x,-.66,.72),(.46,.08,.34),INK,bev=.06) for x in (-.27,.27)]; bx((0,-.66,.8),(.2,.06,.08),INK); [bx((x,-.33,.8),(.05,.7,.07),INK) for x in (-.6,.6)]
SH=prop(group("shades",shades)); SH.parent=ACT["Orange"].neck; SH2=prop(link(SH.copy())); SH2.parent=K.neck
PILE=prop(ball((0,0,0),.95,SNOW,(1,1,.62))); STAR=[prop(bx((0,0,0),(.42,.1,.42),M((255,226,80),.4,1.6),bev=.04)) for _ in range(5)]
def note(): bx((0,0,0),(1.5,.03,.8),M((255,244,170)),bev=.01); text("DO NOT",(0,-.03,.17),.27,M((200,40,40))); text("SHAKE!",(0,-.03,-.16),.29,M((200,40,40)))
NOTE=prop(group("note",note)); TEAR=[prop(ball((0,0,0),.09,M((130,200,255),.1,.3),(1,1,1.4))) for _ in range(4)]
RIPPLE=[prop(o) for o in ()]
def shake(T,k=1,c=(0,0)):      # the Big Shake: houses hop and lean
    for i,h in enumerate(HOUSES): h.location.z=-.2+abs(math.sin(T*9+i*1.7))*2.6*k; h.rotation_euler[0]=math.sin(T*8+i)*.12*k; h.rotation_euler[1]=math.cos(T*7+i*2)*.12*k
def tumble(n,T,i,c,r=13,h=11,face="scream"):
    a=i*2.4; w=T*1.5+i*.9; z=2+abs(math.sin(w))*h*(.6+.4*((i*7)%5)/5); ACT[n].pose((c[0]+r*math.cos(a+T*.3)*(.4+.6*((i*3)%4)/3),c[1]+r*.8*math.sin(a),z),i*70+T*160,face,arms=((60+50*math.sin(T*14+i),60),(60+50*math.cos(T*13+i),60)),legs=(40*math.sin(T*12+i),-40*math.sin(T*12+i)),lean=T*190+i*50,roll=20*math.sin(T*4+i))
def stars(p,T,r=1.3):
    for i,o in enumerate(STAR): a=T*4+i*1.257; put(o,(p[0]+r*math.cos(a),p[1]+r*math.sin(a),p[2]+.2*math.sin(a*2)),(0,T*200+i*30,math.degrees(a)))
def big(p,face,A=BIG,lit=1,hat=True,**k): 
    giant(); A.pose((p[0]/gs,p[1]/gs,(FL+p[2])/gs),180,face,**k)
    for o in A.acc: o.hide_render=not hat
    if lit: area(0,(40,20,170),(0,p[1]/gs,40),230000*lit,(1,.84,.66),70)
def lamps(E=240,ids=range(4)):
    for j,i in enumerate(ids): point(j,(*LAMPS[i],6.2),E)
L=lambda a,b,u:tuple(mix(x,y,u) for x,y in zip(a,b))
SHOTS=[]
def S(t0):
    def d(f): SHOTS.append((t0,f)); return f
    return d
G=lambda x,y:(x,y,gz(x,y))
@S(0)
def _(t,T,u): town("day"); snowfall((0,-22,0),T+3); e=out(t/1.15); K.pose((0,-30,.1+abs(math.sin(T*8))*.9),mix(200,360,out(t/1)),"joy",arms=((30,130+15*math.sin(T*16)),(30,130-15*math.sin(T*16))),T=T); cam(L((12,-84,46),(1.6,-40.5,3.4),e),L((0,20,4),(0,-28,4.6),e),17,.07,(0,-30,4))
@S(1.25)
def _(t,T,u):
    town("day"); snowfall((0,-22,0),T+3); hit=.72; f="happy~" if t<hit else "meh"; k=1-.18*math.exp(-9*(t-hit))*math.cos(30*(t-hit)) if t>hit else 1; K.pose((0,-30,0),6,f,arms=((14,24),(14,24)),head=(8 if t<hit else -4,0,0),sq=k,T=T); put(PILE,(0,-30,max(5.75*k,5.75+(hit-t)*16) if t<hit+.01 else 5.75*k+.02)); cam((1.5-.3*u,-37.6+.5*u,4.7),(0,-29,4.9),20,.09,(0,-30.5,4.5))
@S(2.75)
def _(t,T,u): town("day"); snowfall((-1,-24,0),T); put(BEACH,(1,-26,0),(0,0,14)); a=ACT["Orange"]; a.pose((1.55,-27.2,-.55),14,"smirk",arms=((40,30),(160,30)),legs=(74,80),lean=-32,head=(4,0,0),T=T); SH.hide_render=False; cam((2.6-.8*u,-36.4+1*u,4.6),(.6,-26,3.6),21,.06,(1,-27,3))
@S(3.95)
def _(t,T,u): town("day"); snowfall((0,-22,0),T); k=ease(t/1.1); shake(T,.10*k); K.pose((0,-30,.12*abs(math.sin(T*40))*k),0,"ok_flat" if t<.45 else "unsure",arms=((5,14+26*k),(5,14+26*k)),head=(-14*k,18*math.sin(t*5),0),T=T); put(PILE,(0,-30,5.75)); cam((-1.6,-38,3),(0,-29,4.4),20,.06,(0,-30,4.4),.07*k,T)
@S(5.2)
def _(t,T,u): town("day"); snowfall((0,-14,3),T*1.5,2.5,1.5); shake(T,1); [tumble(n,T,i,(0,-14)) for i,n in enumerate(FO[:9])]; put(COW,(8*math.sin(T*2),-6,12+4*math.sin(T*3)),(T*200,T*90,40)); put(CAR,(-7,-16,9+4*math.cos(T*3)),(T*120,T*160,30)); K.pose((0,-30,1.6+1.4*math.sin(T*7)),T*300,"scream",arms=((90,70),(90,70))); cam((3,-49,13),(0,-14,8.4),18,.05,(0,-20,8),.45,T,6*math.sin(T*6))
@S(6.8)
def _(t,T,u):
    town("day"); snowfall((0,-22,0),T*1.6,3,1.2); shake(T,.5)
    for i,(n,f) in enumerate((("Knit","scream"),("Baker","laugh"),("Flannel","fear"))):
        x,y=((-6.2,-32),(-6.2,-32),(-7,-8))[i]; z=(1.1,4.7,3)[i]; a=ACT[n]; r=-88+9*math.sin(T*15+i*2); a.pose((x+6.1,y-.1,z),0,f,arms=((178,2),(178,2)),legs=(20*math.sin(T*22+i),-20*math.sin(T*22+i)),roll=r)
    dupL.hide_render=False; cam((-1.6+.8*u,-42.6+1*u,4.2),(-2.2,-30,4.2),21,.05,(-3,-32,4),.2,T)
@S(8.6)
def _(t,T,u): town("day"); snowfall((0,-22,0),T*1.6,3,1); shake(T,.6); x=mix(15,-13,u); put(CAR,(x,-25,5.5+4*math.sin(u*3.1)),(18*math.sin(T*7),14*math.sin(T*9),-90+20*math.sin(T*3))); ACT["Denim"].pose((x+2,-24.6,6.8+4*math.sin(u*3.1)),-30,"yell",arms=((150,40),(150,40)),lean=20); K.pose((1.5,-31,-.4),0,"shocked",arms=((165,10),(165,10)),legs=(60,60),head=(26,0,0),up=-.9); cam((0,-43,3.4),(0,-26,6.4),18,.05,(0,-27,6),.2,T)
@S(9.72)
def _(t,T,u): town("day"); snowfall((0,-22,0),T*1.6,3,1); shake(T,.6); x=mix(-9,8,u); put(COW,(x,-29,5+3*math.sin(u*3.1)),(20*math.sin(T*5),30*math.sin(T*3),55+u*60),1.15); cam((0,-42,4),(x*.45,-28,7.4),18,.06,(x,-29,6),.16,T)
@S(10.85)
def _(t,T,u): town("day"); snowfall((0,44,16),T); w=math.sin(T*12); ACT["Teacher"].pose((0,51.6,18.8),0,"scared~",arms=((20+20*w,70+20*w),(20-20*w,70-20*w)),legs=(5*w,-5*w),roll=5*w,T=T); cam(L((5,16,7),(3,33,21),ease(u*1.15)),L((0,58,12),(0,52,22),ease(u*1.15)),20,.06,(0,51.6,21))
@S(12.93)
def _(t,T,u): town("day"); snowfall((0,44,16),T); w=math.sin(T*18); ACT["Teacher"].pose((0,51.6,23.6),0,"meh",arms=((10,60),(10,60)),legs=(30*w,-30*w),roll=180); put(PILE,(0,51.4,19.1),(0,0,0),(2.6,2.4,1.6)); cam((3.4,36,21.6),(0,52,21.4),22,.06,(0,51,21))
@S(13.75)
def _(t,T,u): town("day"); snowfall((8,8,0),T); MA.pose((12.4,8,0),-90,"ok~" if t>.1 else "smile",arms=((26+10*math.sin(T*6),18),(26-10*math.sin(T*5),18)),head=(3,6*math.sin(T*2),0),T=T); z=max(0,24-46*max(0,t-.55)**2*1.2); b=.35*math.exp(-6*max(0,t-1.2)) if z<=0 else 0; put(COW,(13.8,2.6,z-.2),(0,0,-75),(1.05+b,1.05+b,1.05-b)); cam((.6+.6*u,11.2,4.2),(13,5.4,4.6),23,.07,(12.4,8,4.6),.25*math.exp(-7*(t-1.2)) if t>1.2 else 0,T)
@S(15.9)
def _(t,T,u): town("day"); snowfall((8,8,0),T); e=back(t/.35); MA.pose((12.4,8,0),-90,"ok_talk" if t<1.1 and int(T*9)%2 else "smug",arms=((10,8),(168*e,8)),head=(2,0,4),lean=6,T=T); cam((6.4+.8*u,7.2,4.9),(12.4,7.9,5.1),24,.08,(11.8,8,4.7))
@S(17.35)
def _(t,T,u): town("day"); snowfall((-4,-46,0),T); sc.view_settings.exposure=.15; k=1+.05*math.exp(-8*t); cam((mix(-1.5,-5.4,ease(u)),mix(-33,-39,ease(u)),mix(4.4,3.9,u)),(-6.3,-48,4.1),22/k,.07,(-6.4,-48,4))
@S(19.7)
def _(t,T,u): town("day"); snowfall((-4,-46,0),T); K.pose((-1.2,-47,0),180-14,"unsure" if t<.5 else "smirk",arms=((8,8),(8,8)),head=(6 if t<.5 else 0,-34*(1-ease((t-.35)*5)),0),T=T); cam((-1.8,-38.4+.5*u,4.2),(-3.2,-48,4.2),21,.07,(-1.2,-46.6,4.4))
@S(21.05)
def _(t,T,u): town("day"); snowfall((-4,-50,0),T); y=mix(-46.4,-53.4,u); K.walk((-1.4,y,0),0,T,8,30,face="smug",arms=((60,16),(60,16)),lean=10+4*math.sin(T*8),head=(0,30*math.sin(t*7),0)); cam((2.6,y-9.4,2.5),(-2.6,y+2,4),20,.07,(-1.4,y,4))
@S(22.75)
def _(t,T,u): town("day"); snowfall((8,-68,0),T,1.2); y=mix(-61,-71,u); K.walk((0,y,gz(0,y)),0,T,9,30,face="ok_flat"); [put(o,(.35*(-1)**i,y+1.6+i*1.5,gz(0,y+2+i)+.03),(0,0,0),(1.2,6,.3)) for i,o in enumerate(STAR[:0])]; cam((24,y-3,6),(0,y+.5,4.8),23,.05,(0,y,3))
@S(24.65)
def _(t,T,u): town("day"); snowfall((0,-84,0),T); y=mix(-76.5,-84,u); K.walk((0,y,gz(0,y)),0,T,9,34,face="smile" if t<.6 else "ok_o",head=(4,12*math.sin(T*4),0)); cam((1.4,y-7,4),(0,y,4.3),20,.08,(0,y,4.6))
@S(25.72)
def _(t,T,u): 
    town("day",glassy=True); SKY.hide_render=True; snowfall((0,-80,0),T); q=.5+.5*math.exp(-9*t)*math.cos(26*t); K.pose((0,-92.35+.3*(1-q),gz(0,-92)-.4*t),0,"wobble" if t>.12 else "shocked",arms=((8,120),(8,120)),legs=(0,0),head=(0,0,8*math.sin(t*9))); K.root.scale=(1.22,.3,.97); stars((0,-92,6.7-.4*t),T,1.1); cam((.4,-101.4,4),(0,-92,3.9),20,.04,(0,-92.6,4),.3*math.exp(-8*t),T)
@S(26.5)
def _(t,T,u): town("day"); snowfall((0,-84,0),T); K.pose((0,-88,gz(0,-88)-.1),180,"sorry" if t<.95 else "shock_o",arms=((165+8*math.sin(T*16),-6),(10,20)),legs=(8,8),head=(mix(-6,34,ease((t-.8)*3)),0,6),T=T); stars((0,-88,7.1),T,1.4); cam((1.4,-79.6,2.2),(0,-89,mix(4.6,6.2,ease((t-.8)*2))),20,.07,(0,-88,4.8))
@S(28.1)
def _(t,T,u): town("day",glassy=True); snowfall((3,-84,0),T); h=abs(math.sin(t*9)); skyd.inputs[1].default_value=(0,-93,5.5); skyq.inputs[1].default_value=2.4; K.pose((1.2,-89.6,gz(0,-89.4)),74,"shock_o",arms=((96+22*h,-34),(14,10)),head=(4,-30,0)); cam((9.6-.6*u,-83.5,4.6),(.6,-91,4.7),22,.07,(1.2,-89.4,4.6),.04*(h<.2),T)
def edge(hole,at=(0,-93,6.5)): town("day",glassy=True); giant(); skyd.inputs[1].default_value=at; skyq.inputs[1].default_value=hole; sun(2.6,(1,.88,.74),(50,14,34),.05)
@S(29.45)
def _(t,T,u): edge(1.3+6.2*ease(u*1.05)); snowfall((3,-80,0),T); a=t*11; K.pose((2.6,-89.2,gz(0,-89.2)),36,"ok_o",arms=((8,8),(118+26*math.sin(a),20*math.cos(a)-6)),head=(10,-16,0)); area(0,(20,-160,60),(0,-240,40),90000,(1,.7,.4),60); cam((7.4,-80.4,4.2),(.6,-92,5.8),20,.07,(2.6,-89.2,4.6))
@S(31.0)
def _(t,T,u): edge(6.4,(0,-93,4.6)); snowfall((0,-78,0),T); e=out(t/.4); K.pose((0,mix(-88,-91.4,e),gz(0,-91)),0,"stare" if t>.5 else "ok_o",arms=((128*e,-10),(128*e,-10)),head=(0,16*math.sin(t*6),0)); cam((.5,-100.4+.6*u,4.8),(0,-92,4.6),20,.05,(0,-91.6,4.7))
@S(32.2)
def _(t,T,u): edge(9.4,(0,-92.6,9)); e=ease((t-.15)/.7); big((mix(1.6,.27,e),-2.55,-.42),"sleep",lit=.8*e,hat=False); K.pose((3.4,-87.6,gz(3,-87.6)),mix(30,14,u),"gasp",arms=((8,20),(8,20)),head=(14,-10,0)); cam((4.6,-78.6,3.2),(.8,-92,7.6),19,.05,(2,-90,6))
@S(33.75)
def _(t,T,u): edge(13.5 if t<1.2 else 17,(0,-91.4,12)); big((.27,-2.5,-.34),"sleep" if t<.4 or 1.55<t<1.68 else "shocked",lit=1,hat=False); y=mix(-86,-82,ease((t-1.1)*2)); K.pose((1.6,y,gz(1.6,y)),mix(10,170,ease((t-.9)*3)),"scream",arms=((20,mix(20,120,ease((t-1.1)*4))),)*2,head=(8,0,0)); cam((.4,mix(-70,-66,u),mix(3.6,4.4,u)),(.4,-92,11.4),19,.05,(0,-90,8),.12*(t>.4)*math.exp(-3*(t-.4)),T)
@S(36.35)
def _(t,T,u): town("day"); snowfall((0,-34,0),T); y=mix(-46,-25,u); K.walk((1.6*math.sin(t*3),y,.1),180,T,20,50,face="scream",arms=((30,150+20*math.sin(T*22)),(30,150-20*math.sin(T*22))),lean=8); cam((.6,y+8.6,3.4),(0,y,4.3),19,.07,(0,y,4.4),.07,T)
@S(37.9)
def _(t,T,u): town("day"); snowfall((0,2,0),T); K.pose((-2.5,-1.6+abs(math.sin(T*11))*0,abs(math.sin(T*11))*.5),38,"shock~",arms=((60,110+20*math.sin(T*15)),(60,110-20*math.sin(T*15))),T=T); MA.pose((2.4,-1,0),-34,"unsure",arms=((6,6),(6,6)),lean=-8*back(t/.3)); cam((.2,-12.4+.6*u,4.2),(0,-1,4.4),20,.05,(0,-1.4,4.4))
@S(39.12)
def _(t,T,u): town("day",glassy=True); SKY.hide_render=True; bigglass.hide_render=True; iG.hide_render=False; iG.scale=(1/gs,)*3; iG.location=(0,0,0); iG.rotation_euler=(0,0,0); snowfall((0,-40,6),T,1.5); world((.03,.05,.16),.9); area(1,(150,-60,160),(0,0,10),500000,(.5,.68,1),70); area(0,(-120,-190,190),(0,0,10),900000,(1,.86,.7),90); e=ease(u*1.1); cam(L((10,-88,14),(36,-262,62),e),L((0,-20,10),(0,0,2),e),20,mix(.1,1.2,e),(0,-60,10))
@S(40.25)
def _(t,T,u): town("day"); snowfall((0,2,0),T); f="unsure" if t<.55 else "dread"; MA.pose((1.2,-1,0),-12,f,head=(mix(2,-8,ease(t)),0,0)); cam((-.6,mix(-10.4,-7.6,ease(u)),4.9),(1.2,-1,4.9),23,.08,(1.1,-1.6,4.7))
@S(42.1)
def _(t,T,u): town("day"); snowfall((0,2,0),T); MA.pose((1.2,-1,0),-20,"sad~" if t<1.1 else "sad_flat",arms=((10,8),(10,8)),head=(-6,-8,0),T=T); K.pose((-2.6,-3.6,0),70,"shock_flat",head=(4,0,0)); cam((-1.4,-12,4.3),(.2,-1,4.5),23,.07,(1.2,-1.6,4.6))
@S(43.7)
def _(t,T,u): town("day"); snowfall((0,2,0),T); MA.pose((1.2,-1,0),32,"sad~",arms=((70*ease(t*2),0),(4,6)),head=(30*ease(t*1.6),0,0),T=T); cam((-2.4,-8.2,3.2),(1.2,-1,5),23,.07,(1,-1.4,4.7))
@S(45.0)
def _(t,T,u): town("day"); snowfall((0,-2,4),T); d=math.exp(-((u-.55)/.2)**2); sun(3.3*(1-.85*d),(1,.88,.74),(50,14,34),.05); world((.34,.52,.95),.62*(1-.5*d)); K.pose((-1.8,-3,0),0,"fear",head=(44,-6,0),arms=((8,12),(8,12))); MA.pose((1.9,-2.2,0),0,"dread",head=(42,8,0),arms=((8,8),(8,8))); cam((.4,-10.5+.8*u,13.4),(0,-1.4,3.6),20,.07,(0,-3,5))
@S(47.35)
def _(t,T,u): town("day"); snowfall((0,-22,0),T); e=back((t-.25)/.35); K.pose((0,-30,0),4,"ok~" if t<.8 else "smirk",arms=((8,14),(172*cl(e),6)),head=(4,0,-6),up=.25*math.exp(-5*max(0,t-.3))*(t>.3),T=T); cam((-1.2+.3*u,-37.4+.6*u,4.6),(0,-30,4.9),21,.08,(0,-30.5,4.6))
@S(48.7)
def _(t,T,u):
    town("night"); snowfall((0,-22,0),T); lamps(110)
    for i,n in enumerate(("Pink","Denim","Mayor","Teacher","Orange")):
        a=ACT[n]; on=t>.15+i*.22; x=(-6,-3,0,3,6)[i]; e=back((t-.15-i*.22)/.3); a.pose((x,-28+abs(x)*-.35,0),-x*2.5,"smile" if on else "sleep",arms=((6,8),(64*cl(e),6)),head=(3,0,0)); 
        if on: hold(n); point(i,(x+1.2,-31.6+abs(x)*-.35,4),60,(1,.6,.26),.3)
    cam((mix(-2.5,2,ease(u)),-42,4.2),(0,-28,4.7),19,.06,(0,-29,4.5))
@S(50.2)
def _(t,T,u): town("night"); snowfall((0,-22,0),T); lamps(110); e=back(t/.35); K.pose((0,-30,0),-6,"smile",arms=((8,10),(128*cl(e),4)),head=(6,0,0)); hold("Kid"); point(4,(1.6,-32.4,5.6),95,(1,.6,.26),.3); cam((-1.4,-38.4+.7*u,4),(.5,-30,5),20,.08,(0,-30.6,4.6))
@S(51.4)
def _(t,T,u):
    town("night"); snowfall((0,-54,0),T); y=mix(-46,-51,u)
    for i,n in enumerate(("Kid","Mayor","Baker","Green","Knit","Rainbow","Stripe")):
        x=(0,-3.6,3.6,-7,7.2,-2,2)[i]; dy=(0,1.6,1.4,3.4,3.2,6,6)[i]; ACT[n].walk((x,y+dy,gz(x,y+dy)),0,T+i*.2,7,24,face="ok_flat",arms=((10,6),(62,6))); hold(n)
    for i,x in enumerate((-6,-2.6,1.2,4.8,8)): point(i,(x,y-1.6+abs(x)*.4,3.6),60,(1,.6,.26),.3)
    cam((.8,y-11.6,2.6),(0,y,4.4),19,.06,(0,y,4.4))
@S(52.62)
def _(t,T,u):
    town("night",stop=.12+.88*ease(u*1.15)); snowfall((0,-66,14),T); 
    for i,n in enumerate(FO): x=-27+i*4.9; ACT[n].pose((x,-75.5-(i%2)*1.5,gz(x,-76)),180,"smile",arms=((6,8),(60,6)),head=(20,0,0)); hold(n)
    e=ease(u); cam(L((16,-104+16,9),(4,-92,40),e),L((-6,-64,1),(0,-64,0),e),19,.09,(0,-66,1))
@S(54.33)
def _(t,T,u):
    town("night",stop=1); snowfall((0,-66,24),T)
    for i,n in enumerate(FO): x=-27+i*4.9; ACT[n].pose((x,-76-(i%2)*1.5,gz(x,-76)),180,"smile",arms=((6,8),(60,6)),head=(50,0,0)); hold(n)
    cam((0,-73,mix(70,66,out(t*4))-2*u),(0,-64.6,0),20,.1,None,.5*math.exp(-9*t),T)
def night_giant(y,z,face,lit,x=0,**k): town("night",glassy=True,stop=1); SKY.hide_render=True; big((x,y,z),face,lit=lit,**k); world((.045,.085,.24),.5)
GLOW=[prop(ball((x*.24,-.6,.68),.13,flat((255,244,214),2.4),(1,.25,1.5),par=BIG.neck)) for x in (-1,1)]
def dark(blink=False):      # only a black shape with two shining eyes in front of a moonlit wall
    BIG.face.hide_render=True; world((.03,.06,.2),.35)
    for o in GLOW: o.hide_render=blink
    area(1,(0,-860,-60),(0,-1300,170),1500000,(.40,.58,1),200,150); area(2,(0,-66,24),(0,-78.5,2),1500,(1,.66,.38),6,70)
def crowd(T,f="fear"):
    for i,n in enumerate(("Pink","Grey","Mayor","Stripe","Dad","Baker")): x=(-11,-7.4,-4,5.2,8.6,12)[i]; ACT[n].pose((x,-76.5-(i%2)*1.6,gz(x,-77)),180-x*5+(24 if i%2 else -30),f,arms=((10,16),(60,8)),head=(16,0,0)); hold(n)
@S(55.25)
def _(t,T,u): e=ease(u); night_giant(mix(-13,-8.4,e),0,"stare",.0,hat=False); dark(t<.35 or .95<t<1.07); crowd(T); snowfall((0,-72,0),T); cam((1,-61.5,3),(0,-84,mix(5.5,6.5,e)),18,.05,(0,-77,4.4),.08*(math.sin(T*9)>.8),T)
@S(56.97)
def _(t,T,u): e=back(t/.45); night_giant(mix(-8.4,-6,e),0,"stare",.0,hat=False); dark(); crowd(T,"dread"); snowfall((0,-72,0),T); cam((0,-63.5,3),(0,-84,7.4),19,.05,(0,-77,4.4),.4*math.exp(-6*t),T)
@S(57.62)
def _(t,T,u): e=back(t/.45); night_giant(mix(-6,-3.9,e),-.1,"stare",.0,hat=False); dark(); crowd(T,"scream"); snowfall((0,-72,0),T); cam((0,-65.5,3),(0,-84,8.6),20,.05,(0,-77,4.4),.5*math.exp(-6*t),T)
@S(58.67)
def _(t,T,u): night_giant(-3.9,1.75,"stare",1); K.pose((-2.2,-84,gz(-2,-84)),24,"shocked",head=(24,0,0),arms=((8,18),(8,18))); snowfall((0,-78,0),T); hh=mix(3.2,4.3,u); cam((0,-69,4),(0,-3.9/gs,(FL+hh)/gs),25,.05,(0,-150,30))
@S(59.97)
def _(t,T,u): night_giant(-3.9,.2,"stare",1); K.pose((-2.6,-85,gz(-2,-86)),150,"shock_flat",arms=((8,18),(8,18))); snowfall((0,-78,0),T); e=ease(u); cam((mix(-3,3,e),-71,4),(0,-3.9/gs,(FL+5.45)/gs),30,.02,(0,-3.3/gs,60))
@S(61.12)
def _(t,T,u): night_giant(-3.5,-.12,"gasp",1.15); K.pose((-3,-79.6,gz(-3,-79)),180-20,"gasp",arms=((14,30),(14,30)),sq=1+.1*math.exp(-6*t)*math.cos(t*24)); point(2,(1.5,-73,5),240,(1,.8,.6),1); snowfall((0,-76,0),T); cam((.8,mix(-67.6,-68.6,out(t*3)),3.1),(-.4,-95,8.6),mix(17,18.4,out(t*3)),.08,(-3,-79,4),.4*math.exp(-8*t),T)
@S(62.25)
def _(t,T,u): town("night"); snowfall((0,-76,0),T,.6); K.pose((0,-76,gz(0,-76)),0,"shock_flat" if not .62<t<.74 else "blink",arms=((6,8),(6,8)),head=(4,0,0)); point(0,(2,-81,6),420,(1,.72,.45),1); cam((0,mix(-83.4,-81.4,ease(u)),4.8),(0,-76,4.8),22,.08,(0,-76.6,4.7))
@S(63.67)
def _(t,T,u): room("day",T=T); e=ease(t*1.4); y=mix(-9,-3.3,e); K.walk((1.25,y,FL),180,T if e<1 else 0,12,30,face="smile") if e<.98 else K.pose((1.25,y,FL),180,"joy",head=(-8,4,0)); cam((-1.7,2.1,1.75-.2*u),(.35,-3,.25),20,.035,mix(2.6,6.0,1-ease((t-.7)*2)))
@S(65.8)
def _(t,T,u): w=math.sin(T*21); g=(.32*w,-1.9,.2+.2*math.sin(T*27)); room("day",g,(8*math.sin(T*19),16*w,0),flake=3.2,T=T); K.pose((0,-4.05,FL),180,"laugh" if int(T*3)%2 else "joy",arms=((92+8*math.sin(T*27),-13),(92+8*math.sin(T*27),-13)),head=(0,0,8*w),up=.12*w); cam((1.2,2.1,1.1),(0,-3,.55),18,.03,(0,-3.4,.9),.02,T)
@S(67.82)
def _(t,T,u): room("night",T=T); y=mix(-17.5,-5.6,u); K.walk((mix(2.6,.4,u),y,FL),180,T,20,46,face="scared_o",lean=10); cam((-1.6,2.0,.9),(1.2*(1-u)+.1,y,.2-.6*(1-u)),19,.025,(1.4,y,0),.015,T)
@S(69.12)
def _(t,T,u): room("night",stop=True,T=T); e=out(t/.5); K.pose((0,mix(-4.6,-2.75,e),FL),180,"stare" if t<.8 else "gasp",arms=((30,20),(30,20)),lean=9*e,head=(-6,0,0)); cam((.5,2.15-.2*u,.62),(0,-1.4,.42),21,.022,(0,-1.9,.8))
def mini(p,l,lens,ap,f,T): room("night",stop=True,T=T); area(1,(-3,-5,4),(0,0,0),110,(.45,.62,1),2); cam(p,l,lens,ap,f)
@S(70.47)
def _(t,T,u): a=rad(mix(-118,-78,ease(u))); mini((2.5*math.cos(a),2.5*math.sin(a),1.15-.2*u),(0,0,.12),20,.012,(0,-.3,.0),T)
@S(71.97)
def _(t,T,u): mini((mix(-.35,.1,u),mix(-1.5,-1.38,u),.5),(0,-.62,.0),20,.007,(0,-.8,0),T)
@S(73.52)
def _(t,T,u): e=out(t*3); mini((0,mix(-2.1,-1.95,e)-.0,mix(1.35,1.2,e)),(0,-1.05,0),mix(22,25,e),.008,(0,-1.07,0),T)
@S(75.27)
def _(t,T,u): room("night",stop=True,T=T); K.pose((0,-2.9,FL),180,"softcry" if t<.12 or t>1.65 else "sad~",arms=((62,-6),(62,-6)),head=(-10,0,5),lean=5,T=T); area(2,(.8,1.6,1.4),(0,-2.6,1),26,(1,.74,.5),.6); q=(t*1.1)%1.4; put(TEAR[0],(.36,-2.18-.02,.95-q*.8),(0,0,0),.55); cam((-.5,1.75-.35*u,1.06),(0,-2.6,.82),25,.03,(0,-2.4,.9))
@S(77.42)
def _(t,T,u): e=ease((t-.3)/2.0); z=mix(.95,0,e); room("night",(0,mix(-.7,0,e),z),(0,0,0),stop=True,T=T); K.pose((0,mix(-3.0,-2.6,e),FL),180,"sad_flat" if t<1.4 else "sleep",arms=((mix(98,72,e),-12),)*2,lean=mix(0,7,e),head=(-9,0,0)); area(2,(2.6,1.6,2.6),(0,-1.6,.2),60,(1,.78,.55),1); cam((mix(3.5,3.2,u),mix(1.3,1.0,u),1.0),(0,-1.15,mix(.62,.2,e)),18,.02,(0,-1.2,.3))
@S(80.32)
def _(t,T,u):
    town("night"); lamps(150); fr=cl(1-t/1.0); snowfall((0,-22,0),80.32+t*fr*.9,1)
    for i,n in enumerate(("Baker","Denim","Grey","Pink")): x=(-5.6,-2,2,5.6)[i]; ACT[n].pose((x,-28,0),-x*2,"unsure" if t<.7 else "surprised" if False else "ok_o",arms=((6,8),(6,8)),head=(18*ease(t*2),20*math.sin(t*4+i),0))
    cam((0,-39.6,3.8),(0,-28,5.2),21,.05,(0,-28,4.6))
@S(81.52)
def _(t,T,u): town("night"); lamps(150); z=0 if t<.55 else (t-.55)**2*9; snowfall((0,-26,-z),50,1); K.pose((0,-30,0),8,"ok_o" if t<.7 else "smile",arms=((8,10),(92,-4)),head=(-8 if t<.55 else 20*ease((t-.55)*4),-10,0)); point(4,(-3,-36,7),200,(1,.72,.45),1); cam((-1.4,-37.6,4.6),(.3,-30,4.7),20,.07,(0,-30.8,4.5))
@S(82.77)
def _(t,T,u):
    town("sun"); e=ease(t/1.6); sun(5.2*e,(1,mix(.55,.82,e),mix(.25,.6,e)),(mix(80,56,e),0,-38),.02); world(L((.10,.16,.36),(.36,.56,1),e),mix(.6,.75,e)); sky(L((.4,.3,.42),(1,.80,.56),e),L((.04,.10,.32),(.16,.44,.98),e))
    for i,n in enumerate(("Teacher","Flannel","Kid","Stripe","Rainbow")): x=(-6.4,-3.2,0,3.2,6.4)[i]; ACT[n].pose((x,-27-(i==2)*2.4+abs(math.sin(T*9+i))*.5*(t>1.3),0),-x*2,"shock_o" if t<1.1 else ("joy","laugh","smile","joy","laugh")[i],arms=(((6,8),(6,8)) if t<1.3 else ((30,140),(30,140))),head=(20*e*(t<1.4),0,0))
    cam((mix(-1,1,u),mix(-44,-41,u),3.4),(0,-26,mix(9,6,ease(u))),18,.05,(0,-28,4.6))
@S(85.32)
def _(t,T,u): town("sun"); MA.pose((12.4,8,0),-90,"crying" if int(T*5)%2 else "sob",arms=((130,-14),(20,14)),head=(4,0,6*math.sin(T*8)),up=.08*math.sin(T*16)); cam((5.2+.6*u,7.4,4.8),(12.4,7.9,5),23,.07,(11.8,8,4.7))
@S(86.6)
def _(t,T,u): town("sun"); d=max(0,t-.62); MSNOW.location.z=-min(13,14*d*d); MA.pose((10.6,3.6,0),mix(100,228,ease((t-1.1)*4)),"shock_o" if t<1.2 else "joy",arms=((8,10),(8,10)) if t<1.2 else ((30,140),(30,140)),up=abs(math.sin(T*10))*.4*(t>1.2)); cam((mix(.8,-.8,u),12.2,5.2),(17,6,6.4),19,.05,(16,7,6),.22*math.exp(-5*(t-1.1)) if t>1.1 else 0,T)
@S(88.55)
def _(t,T,u): room("day",T=T,flake=0); w=22*math.sin(T*13); TI.pose((.10,-1.1,gz(6,-65)*gs),180-10,"joy",arms=((8,10),(20,140+w))); K.pose((-.15,-3.05,FL+.12),180,"joy",arms=((8,10),(24,142+w)),lean=5,head=(-5,0,5)); point(0,(.3,-.7,.35),.55,(1,.86,.7),.1); cam((.20,-.79,.062),(-.0,-1.6,.12),18,.0035,(.10,-1.1,.07))
@S(90.77)
def _(t,T,u): town("sun",glassy=True); SKY.hide_render=True; w=22*math.sin(T*13); big((0,-3.5,-.1),"laugh",lit=1.1,arms=((8,10),(24,142+w)),head=(-6,0,4*math.sin(T*6))); K.pose((-3,-79.6,gz(-3,-79)),160,"laugh",arms=((8,10),(20,140-w))); ACT["Denim"].pose((3.8,-82,gz(3.8,-82)),190,"smile",arms=((8,10),(20,140+w))); cam((.6,-67.4,3.2),(0,-95,8.8),17.5,.07,(-2,-80,4))
@S(92.67)
def _(t,T,u):
    town("sun")
    for i,n in enumerate(("Pink","Green","Mayor","Orange","Knit","Baker")): x=(-6,-3.6,-1.2,1.6,4.2,6.6)[i]; w=math.sin(T*10+i); ACT[n].pose((x,-27+(i%2)*2.4,abs(w)*.7),12*w-x*2,("joy","laugh","smile")[i%3],arms=((40,120+30*w),(40,120-30*w)),legs=(20*w,-20*w))
    put(BEACH,(9,-22,0),(0,0,20)); cam((-3+2*u,-40.5,3.6),(0,-26,5),21,.05,(0,-27,4.5))
@S(93.95)
def _(t,T,u): room("day",T=T,flake=0); b=back(t/.3); put(NOTE,(0,-1.75,DT+.55),(-14,0,3),b*.95+.01); area(2,(1,-7,2.5),(.8,-1,0),160,(1,.85,.68),1.5); K.pose((3.3,-2.5,FL),16,"smirk",arms=((16,34),(16,34)),head=(0,-6,0)); cam((.7,-8.6+.5*u,.8),(1.15,0,.4),23,.03,(0,-1.7,0))
@S(95.05)
def _(t,T,u): room("day",T=T,flake=0); y=mix(-14.5,-5.6,u); GI.walk((mix(3,1.9,u),y,FL),180,T,13,34,face="smile",k=.8,arms=((14*math.sin(T*13),26),(-14*math.sin(T*13),26)),head=(0,16*math.sin(t*3),0)); put(NOTE,(0,-1.75,DT+.55),(-14,0,3),.96); cam((-1.5+.3*u,2.1,1.5),(mix(1.9,1.1,u),y,-.9+.6*u),22,.025,(1,y,0))
@S(97.72)
def _(t,T,u): e=ease(t/.8); room("day",T=T,flake=0); GI.pose((0,mix(-4.6,-2.6,e),FL+.75),180,"happy~" if t>.45 else "surprised" if False else "ok_o",k=.86,arms=((60+20*e,mix(20,-4,e)),)*2,head=(-6,0,8*math.sin(t*3)),lean=8*e,T=T); cam((.35,2.1-.25*u,.78),(0,-1.6,.5),20,.022,(0,-1.9,.6))
@S(99.7)
def _(t,T,u): town("sun",glassy=True); SKY.hide_render=True; big((0,-3.1,.15),"grin",BG_,lit=1.1,arms=((78,-2),(78,-2)),head=(-4,0,6+5*math.sin(t*9))); K.pose((-2.6,-79.6,gz(-3,-79)),180-20,"shocked",arms=((14,40),(14,40)),head=(0,0,0)); cam((.8,-67.6,3.1),(-.2,-95,8.8),17.5,.07,(-3,-80,4),.03,T)
@S(100.36)
def _(t,T,u): town("sun"); snowfall((0,-20,3),T*1.5,2.5,1.5); shake(T,1.1); [tumble(n,T,i,(0,-12)) for i,n in enumerate(FO[:9])]; put(COW,(6*math.sin(T*2),-22,9+3*math.sin(T*3)),(T*200,T*90,40)); K.pose((.3*math.sin(T*20),-36,3+.8*math.sin(T*9)),20*math.sin(T*8),"scream",arms=((90,100+30*math.sin(T*20)),(90,100-30*math.sin(T*20))),legs=(30*math.sin(T*18),-30*math.sin(T*18)),roll=26*math.sin(T*6)); cam((0,-46.5,6),(0,-20,8),18,.05,(0,-36,7),.4,T,8*math.sin(T*7))
END=101.3
dupL=prop(dup(L0,(-6.2,-32,0))) 
def frame(T):
    i=max(j for j,(a,_) in enumerate(SHOTS) if a<=T+1e-6); a,f=SHOTS[i]; b=SHOTS[i+1][0] if i+1<len(SHOTS) else END; NOW[0]=T; reset(); f(T-a,T,(T-a)/(b-a)); return i
if __name__=="__main__":
    A=sys.argv[sys.argv.index("--")+1:]; O=A[0]; os.makedirs(O,exist_ok=True); setup(int(A[1]),int(A[2])); t0=time.time(); n=0
    if A[3]=="shots": TT=[(j,SHOTS[j][0]+((SHOTS[j+1][0] if j+1<len(SHOTS) else END)-SHOTS[j][0])*float(A[4])) for j in (range(len(SHOTS)) if A[5]=="all" else map(int,A[5].split(",")))]; TT=TT[int(A[6])::int(A[7])] if len(A)>6 else TT
    else:
        fps=int(A[3]); p,q=int(A[4]),int(A[5]); N=int(END*fps); TT=[(k,k/fps) for k in range(p,N,q)] if q>0 else [(k,k/fps) for k in range(p,-q)]
    for k,T in TT:
        fn=O+"/%05d.jpg"%k
        if os.path.exists(fn) and A[3]!="shots": continue
        try: frame(T)
        except Exception as e: import traceback; print("BAD",k,T); traceback.print_exc(); continue
        sc.render.filepath=O+"/tmp%d.jpg"%os.getpid(); bpy.ops.render.render(write_still=True); os.replace(sc.render.filepath,fn); n+=1
    print("DONE",len(SHOTS),"shots",n,"pictures",round((time.time()-t0)/max(1,n),2),"s each",flush=True)

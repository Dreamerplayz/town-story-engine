# movement test: the fan scene. blender -b -P move.py -- <folder> <width> <samples> <first> <step> [only these pictures, e.g. 5,60]
import sys; HD0=__file__.rsplit("/",1)[0]; exec(open(HD0+"/guys.py").read().split("SET=A[3]")[0].replace("__file__",'(HD0+"/guys.py")')); exec(open(HD0+"/places.py").read()); OUT=A[0]; os.makedirs(OUT,exist_ok=True)
exec(open(HD0+"/street.py").read()); weld(); FPS=24
# ---------------- people
def who(i,**k): g=G2[i]; return Toy(g[0],g[1],g[2],sleeve=g[3],mood=g[4],hair=g[5],extra=g[6],frk=g[7])
LEO=who(0); BEN=who(5)
def ghat(c): return lambda p:(cyl((0,.02,1.2),.62,.55,c,.54,.14,par=p,n=48),cyl((0,.02,.98),.98,.1,c,bev=.05,par=p,n=48),cyl((0,.02,1.06),.64,.14,"2f5c3a",bev=.03,par=p,n=48),melt([((.6*cos(a),.03+.6*sin(a),.78+.02*sin(a*9)),.11,(1,1,1.7)) for a in [-.25+i*.24 for i in range(16)]],M("eeeae2",.6,0),p,.025,5))
def half(par): o=real(105815102574582,"6b3f26",.05)(par); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b,geom=[f for f in b.faces if f.calc_center_median().x>.02],context="FACES"); b.to_mesh(o.data); b.free(); melt([((.06,.06,.99),.63,(1,1,.5))],M("6b3f26",.6,0),par,.03,4)
def coat(c): return lambda s:(rb((0,-.51,1),(.08,.05,1.98),c,.02,par=s.body),[cyl((.25,-.52,z),.06,.05,c,bev=.02,n=20,rot=(90,0,0),par=s.body) for z in (1.5,1.0,.5)],rb((-.55,-.51,1.3),(.5,.06,.45),c,.03,par=s.body))
def bag(s): b=s.body; rb((1.0,-.1,.35),(.5,1.2,.9),"8a5a34",.1,par=b); o=rb((0,-.5,1.05),(.2,.08,2.5),"8a5a34",.03,(0,-38,0),b); rb((-.6,-.51,1.5),(.5,.05,.3),"ffffff",.02,par=b)
TOWN=dict(barber=Toy("tan","ffffff","3a4a6b",sleeve=1.0,mood="happy",hair=real(6187500468,"2c2226",.06),extra=coat("4fb3a5")),
 half=Toy("pale","f4bf4f","5a4a3f",sleeve=.5,mood="happy",hair=half,frk=None),
 gramps=Toy("peach","c98a5a","5b4a3e",sleeve=1.0,mood="happy",hair=ghat("4f9a5b"),extra=zipc("a66a3e")),
 mail=Toy("brown","4f86d6","2f4470",sleeve=.55,mood="happy",hair=H_cap("3f6fb8","ffffff"),extra=bag),
 girl=Toy("pale","ff9eb5","6a5aa0",sleeve=.5,mood="joy",hair=real(74692916709346,"ef7436",.04,gain=1.3)),
 twin1=Toy("tan","ff8a5c","2f6f78",sleeve=.5,mood="joy",hair=real(81345323348471,None,.03,bright=1.25),extra=bands("ffe0a8"),frk="8f5636"),
 lady=Toy("deep","b48be0","3c3550",sleeve=1.0,mood="happy",hair=H_long("2a1e22")),
 blond=Toy("peach","3fb58f","40466b",sleeve=1.0,mood="happy",hair=real(98986249321859,"f0cf85",.24,gain=1.25),extra=zipc("2f9b78")),
 fire=Toy("brown","e2574c","2b2f45",sleeve=.95,mood="happy",hair=H_spike("201a20"),extra=lambda s:[rb((0,0,z),(2.03,1.03,.16),"ffe15a",.03,par=s.body) for z in (.5,1.2)]),
 purp=Toy("pale","7fb8f0","3d3a52",sleeve=.5,mood="happy",hair=real(95060019567687,"5b3a8a",.05) if 0 else H_bun("8a4a2c")))
ALL=dict(leo=LEO,ben=BEN,**TOWN)
# ---------------- things
T=E((0,3.0,.34)); rb((0,0,2.1),(5.6,1.7,.2),WD,.07,par=T); [rb((x,y,1.0),(.24,.24,2.0),WD2,.05,par=T) for x in (-2.5,2.5) for y in (-.6,.6)]; rb((0,-.72,1.72),(5.3,.1,.5),PK,.04,par=T)
n=13; [rb(((i-6)*.43,-.86,1.78),(.43,.1,.72),"fffaf0" if i%2 else PK,.05,par=T) for i in range(n)]; [cyl(((i-6)*.43,-.853,1.42),.215,.1,"fffaf0" if i%2 else PK,bev=.03,rot=(90,0,0),par=T,n=20) for i in range(n)]
SG=E((0,-.98,1.0),T,(0,-3,0)); rb((0,0,0),(3.0,.14,1.15),"6b4a3a",.06,par=SG); rb((0,-.05,0),(2.75,.1,.92),"fff3df",.05,par=SG); text("COOKIES",(-.02,-.14,.17),.46,"c4553f",par=SG,ex=.03); text("$1",(0,-.14,-.25),.4,"4fb36a",par=SG,ex=.03)
P=protos(); q=random.Random(4)
def tray(x,y=0,par=T):
    e=E((x,y,2.2),par); rb((0,0,.04),(2.1,1.3,.1),"b9c3cc",.04,par=e)
    for i,(a,b,z) in enumerate([(-.62,-.3,.18),(0,-.32,.18),(.62,-.28,.18),(-.6,.3,.18),(.02,.3,.18),(.62,.3,.18),(-.3,0,.29),(.32,.02,.29),(0,0,.40)]): c=inst(P["c0"],(a,b,z),(q.uniform(-5,5),q.uniform(-5,5),q.uniform(0,360)),.36); c.parent=e
    return e
TR=tray(-1.35); JAR=E((.35,.1,2.2),T); cyl((0,0,.5),.42,1.0,M("dff3f7",.05,.6),bev=.12,par=JAR); cyl((0,0,1.05),.45,.14,PK,bev=.04,par=JAR); [rb((.06*sin(i*9),.05*cos(i*7),.2+.13*i),(.5,.34,.05),"6fca7a",.02,(8*sin(i*3),10*cos(i*4),i*50),JAR) for i in range(4)]
FAN=E((4.35,.35,0),T,(0,0,-50),1.25); cyl((0,.1,.07),.75,.16,"4b87c9",bev=.06,par=FAN); cyl((0,.2,1.2),.1,2.3,"e8eef2",par=FAN); HEAD=E((0,0,2.45),FAN); cyl((0,.22,0),.34,.55,"4b87c9",.24,.1,rot=(90,0,0),par=HEAD)
for r,y in ((1.08,-.16),(1.08,.12),(.74,-.24),(.4,-.28)): tube([(r*cos(i*pi/12),y,r*sin(i*pi/12)) for i in range(25)],.035 if r<1 else .055,"f4f7f9",HEAD)
[tube([(.12*cos(a),-.29,.12*sin(a)),(.74*cos(a),-.25,.74*sin(a)),(1.08*cos(a),-.15,1.08*sin(a))],.018,"f4f7f9",HEAD) for a in [i*pi/8 for i in range(16)]]; cyl((0,-.3,0),.18,.1,"ff8a5c",bev=.03,rot=(90,0,0),par=HEAD)
BL=E((0,-.03,0),HEAD); [melt([((.5*cos(a),0,.5*sin(a)),.4,(1.0,.1,.62),(0,-math.degrees(a),0))],M("7cc4f2",.3,.3),BL,.04,2) for a in [i*pi/2 for i in range(4)]]
def ribbon(k):      # the smell: a soft cream swirl that flies along
    m=bpy.data.materials.get("smell")
    if not m: m=bpy.data.materials.new("smell"); m.use_nodes=True; I=m.node_tree.nodes["Principled BSDF"].inputs; I["Base Color"].default_value=(*lin(H("fff0d2")),1); I["Emission Color"].default_value=(*lin(H("ffe9c0")),1); I["Emission Strength"].default_value=.55; I["Alpha"].default_value=.62; I["Roughness"].default_value=1
    c=bpy.data.curves.new("s","CURVE"); c.dimensions="3D"; c.bevel_depth=1; c.bevel_resolution=3; c.use_fill_caps=True; s=c.splines.new("NURBS"); s.points.add(23); s.use_endpoint_u=True; s.order_u=4; c.materials.append(m); o=bpy.data.objects.new("s",c); sc.collection.objects.link(o); return o
SM=[ribbon(i) for i in range(5)]
def smell(path,t,w=.1,on=True,L=.3):      # path(u) 0..1 -> place; five swirls follow each other
    for i,o in enumerate(SM):
        o.hide_render=not on
        if not on: continue
        h=(t*.62+i/5)%1.25
        for j,q in enumerate(o.data.splines[0].points):
            v=j/23; u=max(0,min(1,h-L*(1-v))); x,y,z=path(u); a=u*24-t*4+i*2.1; r=.12+.4*min(1,u*2); q.co=(x,y+r*.6*cos(a)+(i-2)*.22,z+r*sin(a)+(i%3-1)*.34,1); q.radius=max(.001,w*sin(pi*v)**.7*(.45+.9*u)*min(1,(1-u)*6)*min(1,u*9))
def bus():
    e=E(); b=E((0,0,0),e); Y="ffc83d"; rb((0,0,2.35),(11,3.3,3.5),Y,.5,par=b,seg=7); rb((0,0,1.15),(11.1,3.36,.5),"d9822b",.12,par=b); rb((0,0,4.15),(10.2,2.9,.3),"fff3df",.14,par=b)
    for g in (-1,1): [rb((x,g*1.6,2.95),(1.55,.16,1.25),M("3d6478",.08,.8),.14,par=b) for x in (-2.9,-1.1,.7,2.5,4.3)]; rb((-4.55,g*1.62,2.35),(1.1,.14,2.5),M("3d6478",.08,.8),.12,par=b)
    rb((-5.45,0,2.95),(.2,2.75,1.5),M("3d6478",.08,.8),.2,par=b); rb((-5.55,0,4.02),(.2,1.9,.42),"2a2730",.06,par=b); text("TOWN BUS",(-5.68,0,4.02),.32,M("ffd76a",.4,0,1.2),(90,0,-90),b,.01,.003); rb((-5.6,0,.95),(.3,3.2,.4),"e9e4da",.14,par=b)
    for y in (-1.15,1.15): cyl((-5.55,y,1.55),.3,.16,M("fff3c4",.2,.3,1.3),bev=.05,rot=(0,90,0),par=b)
    for g in (-.2,): tube([(-5.66,g-.55+.11*i,1.62-.16*sin(i/10*pi)) for i in range(11)],.05,"2a2730",b)
    w=[]
    for x in (-3.4,3.2):
        for y in (-1.45,1.45): h=E((x,y,.72),e); cyl((0,0,0),.72,.5,"2a2730",bev=.14,rot=(90,0,0),par=h); cyl((0,(.1 if y>0 else -.1)*2,0),.38,.2,"e9e4da",bev=.06,rot=(90,0,0),par=h); [rb((.2*cos(a),(.32 if y>0 else -.32),.2*sin(a)),(.1,.06,.1),"8b95a0",.02,par=h) for a in [i*2*pi/5 for i in range(5)]]; w.append(h)
    return e,b,w
BUS,BB,BW=bus(); CARS=[]
def bill(): e=E(); rb((0,0,0),(1.15,.03,.56),"5fc46e",.02,par=e); rb((0,-.012,0),(1.02,.03,.44),"8ee09a",.02,par=e); cyl((0,-.02,0),.17,.03,"5fc46e",bev=.005,rot=(90,0,0),par=e,n=24); text("$",(0,-.045,0),.26,"ffffff",par=e,ex=.004,bev=0); return e
BILLS=[bill() for i in range(12)]; HC=cookie(None,(0,0,0),s=.42,seed=9,bite=True)
def vis(e,on): [setattr(o,"hide_render",not on) for o in e.children_recursive]
# ---------------- poses that glide into each other
F0=dict(p=(0,0,.34),yaw=0,a=(4,9,0),b=(4,9,0),l=(0,0),h=(0,0,0),lean=0,up=0)
def vec(d): return np.array([*d["p"],d["yaw"],*(tuple(d["a"])+(0,))[:3],*(tuple(d["b"])+(0,))[:3],*d["l"],*d["h"],d["lean"],d["up"]],float)
def glide(u,o=1.15): u=cl(u); return 1+(o+1)*(u-1)**3+o*(u-1)**2 if u<1 else 1     # quick start, a tiny bit too far, settle
def soft_(u): u=cl(u); return u*u*u*(u*(6*u-15)+10)
def track(keys,t):      # keys: (time, changes[, how long])
    d=dict(F0); d.update(keys[0][1]); v=vec(d)
    for k in keys[1:]:
        d=dict(d); d.update(k[1]); L=k[2] if len(k)>2 else .34; u=(t-k[0])/L
        if u<=0: break
        w=vec(d); n_=mix(v,w,soft_(u)*.35+glide(u,.9)*.65); u2=cl((u+.22)); n_[12:15]=mix(v,w,glide(u2,.7) if u2<1 else 1)[12:15]; v=n_     # the head goes first
    return v
def act(s,keys,t,faces,blinks=(),seed=0,k=.86):
    v=track(keys,t); q=seed*1.7; v[4:10]+=np.array([2.2*sin(t*2.6+q),1.6*sin(t*2.1+q),0,2.2*sin(t*2.4+q+1),1.6*sin(t*2.2+q+2),0]); v[12:15]+=np.array([1.2*sin(t*2.3+q),1.8*sin(t*1.5+q),1.6*sin(t*1.9+q+1)]); v[16]+=.012*sin(t*4+q)
    s.show(True); s.pose(v[:3],v[3],arms=(v[4:7],v[7:10]),legs=v[10:12],head=v[12:15],lean=v[15],up=v[16],k=k); f=[m for a,m in faces if a<=t+1e-6][-1]; s.look(f,any(b<=t<b+.11 for b in blinks))
def talk(t0,seq,step=.125): return [(t0+i*step,f) for i,f in enumerate(seq)]
def walker(s,p,yaw,t,sp=1,run=False,face="happy",hand=None,ph=0,k=.84,bl=()):
    w=t*(17 if run else 10)*sp+ph; A_=46 if run else 30; l=A_*sin(w); arm=-A_*.95*sin(w); a=(arm,10); b=(-arm,10)
    if hand=="up": a=(150+14*sin(w),-10); b=(150-14*sin(w),-10)
    if hand=="one": b=(152+12*sin(w*.8),-9)
    s.show(True); s.pose((p[0],p[1],p[2]+(.3 if run else .09)*abs(cos(w))),yaw,arms=(a,b),legs=(l,-l),head=(3*sin(w*2),4*sin(w),3*sin(w)),lean=9 if run else 2,k=k); s.look(face,any(x<=t<x+.11 for x in bl))
def cams(t,a,b,L,c,d,lens=26,l2=None,f=2.2,focus=None):      # camera glides the whole shot, never stops dead
    vis(FAN,FANON); u=cl(t/L); u=.72*u+.28*ease(u); s=lambda q:.02*sin(t*1.3+q); cam([mix(x,y,u)+s(i*2) for i,(x,y) in enumerate(zip(a,b))],[mix(x,y,u) for x,y in zip(c,d)],mix(lens,l2 or lens,u),f,focus)
LP=(-1.25,4.95,.34); BP=(1.75,5.15,.34)
PATH=lambda u:(mix(3.4,-24,u**1.2),mix(2.7,-1.0,u),mix(3.3,3.9,u)+.35*sin(u*6))
def s1(t,L):
    act(LEO,[(0,dict(p=LP,a=(8,10),b=(20,10))),(.12,dict(b=(152,-10),h=(6,0,5)),.4),(.55,dict(b=(150,14))),(.8,dict(b=(152,-12))),(1.05,dict(b=(150,14))),(1.35,dict(b=(70,6,20),a=(70,6,20),h=(2,0,-4),up=.05)),(1.9,dict(a=(25,18),b=(25,18),h=(0,8,3)))],t,[(0,"smile"),*talk(.15,["happy","talk","happy","talk","happy","smile","happy","talk","joy"]),(1.5,"joy"),(1.95,"smile")],(2.15,),1)
    act(BEN,[(0,dict(p=BP,yaw=6,a=(10,9),b=(30,8))),(.5,dict(h=(-4,-30,0),yaw=-6)),(.95,dict(a=(62,-6,10),h=(-14,-26,0),lean=8)),(1.5,dict(h=(3,8,0),a=(118,-30,0),lean=0))],t,[(0,"smile"),(.6,"smug"),(1.55,"yum")],(.3,1.3),2)
    HC.hide_render=True; vis(HC,t>1.0); o=BEN.arms[0]; HC.parent=o; HC.location=(0,-.62,-.62); HC.rotation_euler=(rad(90),0,0)
    walker(TOWN["lady"],(-9+t*2.0,7.4,.34),90,t,.8); walker(TOWN["mail"],(9-t*1.8,7.2,.34),-90,t,.8,ph=2)
    cams(t,(-1.4,-4.9,4.1),(.1,-3.3,3.75),L,(.3,5,3.3),(.15,5,3.35),25)
def s2(t,L):
    act(LEO,[(0,dict(p=LP,a=(30,16),b=(30,16),h=(2,-26,0))),(.3,dict(h=(2,24,0)),.8),(1.15,dict(h=(-12,0,6),a=(2,5),b=(2,5),up=-.05),.45)],t,[(0,"smile"),(.45,"flat"),(1.2,"sad")],(.75,1.5),1)
    act(BEN,[(0,dict(p=BP,yaw=-4,a=(8,8),b=(8,8),h=(0,20,0))),(.5,dict(h=(0,-22,0)),.6),(1.15,dict(yaw=-14,h=(3,-16,-6),b=(8,8),a=(95,12,-20)))],t,[(0,"flat"),(1.0,"smug"),*talk(1.2,["talk","flat","talk","flat","smug"])],(.9,),2)
    walker(TOWN["gramps"],(-6.4+t*4.2,1.15,.34),90,t,.95,face="flat"); walker(TOWN["barber"],(7.6-t*4.6,.55,.34),-90,t,1.05,face="smile",ph=1); walker(TOWN["purp"],(-12+t*4.7,.8,.34),90,t,1,face="smile",ph=2)
    cams(t,(-.5,-7.4,4.3),(.1,-6.2,4.2),L,(.2,5,3.35),(.1,5,3.4),33,f=1.8)
def s3(t,L):
    act(LEO,[(0,dict(p=(.9,4.95,.34),yaw=8,a=(20,10),b=(60,6,0),h=(-4,18,0),lean=4)),(.3,dict(b=(88,12,0),h=(-8,26,0),lean=7),.25),(.6,dict(b=(40,10),h=(4,0,4),lean=-2,a=(150,-12)),.4)],t,[(0,"smug"),(.62,"joy")],(.2,),1)
    act(BEN,[(0,dict(p=(-2.1,5.3,.34),yaw=14,a=(20,10),b=(20,10),h=(0,24,0))),(.55,dict(lean=-7,a=(120,-16),b=(120,-16),h=(5,14,0)),.35)],t,[(0,"huh"),(.55,"shock"),(1.15,"joy")],(.3,),2)
    w=max(0,t-.42); BL.rotation_euler=(0,-(9*w*w if w<1 else 9+18*(w-1))*3.2,0); HEAD.rotation_euler=(rad(1.5*sin(t*60)*min(1,w*3)),0,rad(4*sin(t*2)))
    smell(PATH,max(0,t-.3),.1,t>.62); cams(t,(-1.9,-4.0,4.2),(-1.0,-2.7,3.9),L,(1.7,3.9,3.25),(1.9,3.9,3.3),24,f=3,focus=(0,4.2,4))
def s4(t,L):
    u=cl(t/.95); x=mix(30,1.5,1-(1-u)**2.1); nose=(-3.4*sin(cl((t-.45)/.5)*pi/2)*(1-cl((t-.95)/.2)) if t<1.15 else 1.6*math.exp(-(t-1.1)*5)*cos((t-1.1)*17)); BUS.location=(x,-2.6,.05); BB.rotation_euler=(0,rad(nose),0); BB.scale=(1,1,1+.012*nose)
    for h in BW: h.rotation_euler=(0,-x/.72,0)
    vis(BUS,True); act(TOWN["gramps"],[(0,dict(p=(-2.6,3.1,.34),yaw=58,a=(5,9),b=(5,9))),(.35,dict(h=(6,-20,0),a=(60,12),b=(60,12),up=.0)),(1.0,dict(h=(12,-30,0),a=(132,-12),b=(132,-12)))],t,[(0,"smile"),(.3,"shock"),(1.05,"yum")],(.15,),3)
    act(TOWN["girl"],[(0,dict(p=(-5.2,4.3,.34),yaw=58,a=(5,9),b=(5,9))),(.5,dict(h=(8,-14,0),b=(140,-10))),(1.1,dict(a=(140,-10),up=.25),.2),(1.35,dict(up=0),.2)],t,[(0,"smile"),(.5,"shock"),(1.0,"joy")],(.3,),4)
    smell(lambda u:(mix(5,-16,u),mix(1.0,.2,u),4.2+.4*sin(u*6)),t+.7,.1,True); cams(t,(-10.5,1.5,2.9),(-9.3,.9,3.1),L,(0,-.6,3.0),(0,-.6,3.1),22,f=3.5,focus=(-4.5,0,3))
CR_=[("barber",-1.2,0,"up","joy"),("half",1.4,.9,"up","happy"),("gramps",-3.9,1.6,"one","yum"),("mail",4.2,1.9,"up","joy"),("girl",.1,3.3,"up","joy"),("twin1",-2.5,4.0,"one","happy"),("lady",3.0,4.4,"up","happy"),("blond",-5.6,4.6,"up","joy"),("fire",5.9,5.0,"up","happy"),("purp",.9,6.4,"up","joy")]
def s5(t,L):
    for i,(n_,x,d,h,f) in enumerate(CR_): y=mix(-12.5-d*.95,.9-d*.95,cl(t/1.75)**.92); walker(TOWN[n_],(x*(1.15-.18*cl(t/1.7)),y,.05+.29*ease((y-1.0)/.8+.5)),180+x*-2,t,.9+.03*(i%4),True,f,h,ph=i*1.3)
    act(LEO,[(0,dict(p=(-3.7,4.4,.34),yaw=168,a=(10,10),b=(10,10))),(.5,dict(a=(58,24),b=(58,24),lean=-5)),(1.25,dict(a=(150,-10),b=(150,-10),lean=0))],t,[(0,"shock")],(),1); act(BEN,[(0,dict(p=(3.75,4.4,.34),yaw=196,a=(10,10),b=(10,10))),(.65,dict(a=(70,20),b=(70,20),lean=-6))],t,[(0,"shock")],(),2)
    BUS.location=(9.5,-5.6,.05); BUS.rotation_euler=(0,0,rad(-8)); vis(BUS,True); cams(t,(-.2,8.1,5.6),(.3,7.5,5.2),L,(0,-4,2.7),(0,-3,2.6),22,f=2.8,focus=(0,-2.5,3))
def s6(t,L):
    act(LEO,[(0,dict(p=LP,a=(55,18),b=(55,18),h=(0,14,0))),(.32,dict(h=(0,-22,0)),.3),(.72,dict(h=(-8,0,0),up=-.14,a=(20,20),b=(20,20)),.2),(.93,dict(up=.75,a=(160,-12),b=(160,-12),h=(12,0,5),l=(-22,26)),.24),(1.2,dict(up=0,l=(0,0)),.2),(1.42,dict(up=.5,h=(10,0,-6),l=(24,-18)),.22),(1.66,dict(up=0,l=(0,0),h=(6,0,0)),.2)],t,[(0,"shock"),(.85,"joy")],(.3,),1)
    act(BEN,[(0,dict(p=BP,yaw=-6,a=(118,-30,0),b=(10,9),h=(0,-10,0))),(.55,dict(h=(4,-24,0),b=(60,16))),(1.1,dict(up=.55,b=(158,-10),h=(10,-8,-6),l=(20,-20)),.24),(1.36,dict(up=0,l=(0,0)),.22)],t,[(0,"yum"),(.5,"shock"),(1.05,"joy")],(.35,),2)
    HC.parent=BEN.arms[0]; HC.location=(0,-.62,-.62); HC.rotation_euler=(rad(90),0,0); vis(HC,True)
    for i,(n_,x,y,yw) in enumerate((("barber",-4.3,1.2,150),("half",4.6,1.1,212),("girl",-6.3,2.9,125),("mail",6.6,3.2,236))): walker(TOWN[n_],(x,y,.34+.16*abs(sin(t*6+i))),yw,t,.45,False,"joy","up",ph=i*2)
    for i,b in enumerate(BILLS): vis(b,t>.55); u=t-.6-.03*i; r=random.Random(i); b.location=(r.uniform(-5,5),r.uniform(1.6,5.6),8.6+r.uniform(0,3.2)-u*3.0); b.rotation_euler=(rad(40*sin(u*5+i)),rad(50*sin(u*4+i*2)),rad(40*i+u*90))
    smell(PATH,t,.1,False); cams(t,(.15,-2.9,3.6),(.1,-4.4,3.9),L,(.2,5,3.8),(.15,5,4.1),25,f=2.4)
SH=[(s1,56),(s2,46),(s3,44),(s4,44),(s5,46),(s6,52)]; N=sum(n for _,n in SH)
sky("5fbcf5","fff6ec",1.12); light("SUN",(-34,-44,46),(0,0,0),3.0,(1,.955,.87),9); light("AREA",(-9,-9,11),(0,4,3),700,(1,.97,.93),9); sc.view_settings.exposure=.12; haze()
FANON=True
def frame(i):
    global FANON; FANON=i>=sum(n for _,n in SH[:2])
    for f,n in SH:
        if i<n: break
        i-=n
    for s in ALL.values(): s.show(False)
    HC.parent=None; vis(BUS,False); vis(HC,False); [vis(b,False) for b in BILLS]; [setattr(o,"hide_render",True) for o in SM]; BUS.rotation_euler=(0,0,0); f(i/FPS,n/FPS)
if __name__=="__main__":
    import time; L=[int(x) for x in A[5].split(",")] if len(A)>5 else range(int(A[3]),N,int(A[4]))
    for i in L:
        fn="%s/%04d.jpg"%(OUT,i)
        if os.path.exists(fn) and len(A)<6: continue
        t0=time.time(); frame(i); t1=time.time(); shoot(fn); print("PIC",i,round(t1-t0,2),round(time.time()-t1,2),flush=True)

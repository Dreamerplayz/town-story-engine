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
def badge(s,c="fffaf0",x=.55): rb((x,-.52,1.35),(.5,.05,.4),c,.03,par=s.body)
def collar(s,c): [rb((g*.28,-.47,1.93),(.5,.16,.2),c,.05,(0,g*24,g*8),s.body) for g in (-1,1)]; [cyl((0,-.52,z),.05,.04,"fffaf0",bev=.01,n=12,rot=(90,0,0),par=s.body) for z in (1.6,1.15,.7)]
def neckl(s): tube([(.42*sin(a),-.53,2.0-.5*cos(a)*1.0) for a in [-1.3+i*.26 for i in range(11)]],.03,"ffe08a",s.body); ball((0,-.56,1.48),.09,"fff3c4",par=s.body,n=12)
def packb(s): rb((0,.85,1.05),(1.5,.75,1.6),"3f78c9",.2,par=s.body); rb((0,1.25,.75),(1.1,.2,.7),"5d9fe0",.08,par=s.body); [rb((g*.62,-.5,1.1),(.2,.1,1.8),"2b559c",.03,par=s.body) for g in (-1,1)]
def num(t_,c="fffaf0"): return lambda s:(text(t_,(0,-.53,1.1),.95,c,par=s.body,ex=.01,bev=.004),rb((0,0,.12),(2.04,1.04,.2),c,.03,par=s.body))
def apr(c): return lambda s:(rb((0,-.53,.8),(1.5,.07,1.55),c,.04,par=s.body),[rb((g*.55,-.5,1.75),(.16,.1,.55),c,.03,par=s.body) for g in (-1,1)],rb((0,-.58,.5),(.8,.05,.5),"fffaf0",.03,par=s.body))
def vest(c): return lambda s:([rb((g*.68,-.03,1.02),(.7,1.06,1.98),c,.06,par=s.body) for g in (-1,1)],badge(s))
EX=[("tan","ef8f6b","3d4f73",H_quiff("2f2320"),lambda s:(collar(s,"fff3df"),glasses(s)),.5),("deep","63c0a8","4a3f5e",H_curl("231a1c"),neckl,.5),("pale","c98ae0","2f4a66",H_long("b9693a"),neckl,.95),("brown","f4bf4f","2f5f5a",H_tails("2a1d1e"),num("7","c9553d"),.5),("peach","5d9fe0","4b3f38",H_side("8a5a3a"),packb,.5),("pale","7cc35a","33405f",H_fluff("e0a24a"),lambda s:collar(s,"e8f6dc"),.5),("tan","e27d92","2d3a5a",H_mop("3a2622"),lambda s:(badge(s),glasses(s)),1.0),("deep","fffaf0","5a7284",H_spikes2("1f191b"),apr("2f8f5f"),.5),("peach","8d84cf","3a3340",H_bcap("e2574c","c2443a"),num("3"),.5),("brown","3fa6a0","473a55",H_beanie("f4bf4f","e0a035"),vest("2b6f80"),1.0),("pale","ffb199","6a4f86",puffs("8a4a2c"),neckl,.5),("tan","4f6fb5","2f2f40",H_baker("4a3024"),apr("fffaf0"),.95)]
for i,(k_,t_,l_,h_,e_,s_) in enumerate(EX): TOWN["x%d"%i]=Toy(k_,t_,l_,sleeve=s_,mood="happy",hair=h_,extra=e_,cuff="fffaf0" if s_<.9 and i%2 else None,frk="8f5636" if i%3==0 else None)
ALL=dict(leo=LEO,ben=BEN,**TOWN)
# ---------------- things
T=E((0,6.2,.34)); solid(-2.9,2.9,5.15,7.1); solid(3.3,5.4,5.6,7.6); rb((0,0,2.1),(5.6,1.7,.2),WD,.07,par=T); [rb((x,y,1.0),(.24,.24,2.0),WD2,.05,par=T) for x in (-2.5,2.5) for y in (-.6,.6)]; rb((0,-.72,1.72),(5.3,.1,.5),PK,.04,par=T)
n=13; [rb(((i-6)*.43,-.86,1.78),(.43,.1,.72),"fffaf0" if i%2 else PK,.05,par=T) for i in range(n)]; [cyl(((i-6)*.43,-.853,1.42),.215,.1,"fffaf0" if i%2 else PK,bev=.03,rot=(90,0,0),par=T,n=20) for i in range(n)]
SG=E((0,-.98,1.18),T,(0,-3,0),.92); rb((0,0,0),(3.0,.14,1.15),"6b4a3a",.06,par=SG); rb((0,-.05,0),(2.75,.1,.92),"fff3df",.05,par=SG); text("COOKIES",(-.02,-.14,.17),.46,"c4553f",par=SG,ex=.03); text("$1",(0,-.14,-.25),.4,"4fb36a",par=SG,ex=.03)
P=protos(); q=random.Random(4)
def tray(x,y=0,par=T):
    e=E((x,y,2.2),par); rb((0,0,.04),(2.1,1.3,.1),"b9c3cc",.04,par=e)
    for i,(a,b,z) in enumerate([(-.62,-.3,.18),(0,-.32,.18),(.62,-.28,.18),(-.6,.3,.18),(.02,.3,.18),(.62,.3,.18),(-.3,0,.29),(.32,.02,.29),(0,0,.40)]): c=inst(P["c0"],(a,b,z),(q.uniform(-5,5),q.uniform(-5,5),q.uniform(0,360)),.36); c.parent=e
    return e
TR=tray(-1.35); JAR=E((.35,.1,2.2),T); cyl((0,0,.5),.42,1.0,M("dff3f7",.05,.6),bev=.12,par=JAR); cyl((0,0,1.05),.45,.14,PK,bev=.04,par=JAR); [rb((.06*sin(i*9),.05*cos(i*7),.2+.13*i),(.5,.34,.05),"6fca7a",.02,(8*sin(i*3),10*cos(i*4),i*50),JAR) for i in range(4)]
BG=E((2.15,.1,2.2),T,(0,0,-14)); [(rb((i*.28-.2,i*.16,.42),(.55,.34,.8),"d9a566",.03,par=BG),rb((i*.28-.2,i*.16-.19,.45),(.34,.02,.34),"fffaf0",.02,par=BG),rb((i*.28-.2,i*.16,.84),(.57,.36,.06),"b9713a",.02,(0,0,0),BG)) for i in range(3)]
for g,cs_ in ((2.72,("7cc35a","ff9eb5","5d9fe0")),):
    for i,c_ in enumerate(cs_): a_,b_=g+(i-1)*.42,5.1+.5*(i%2)+.15*i; ball((a_,.1,b_),.42,M(c_,.18,.5),(1,1,1.18),T,24); cyl((a_,.1,b_-.5),.07,.1,c_,bev=.02,par=T,n=10); tube([(a_,.1,b_-.5),(g+(i-1)*.2,.1,3.6),(g,.0,2.2)],.014,"fffaf0",T)
FAN=E((4.35,.35,0),T,(0,0,-50),1.25); cyl((0,.1,.07),.75,.16,"4b87c9",bev=.06,par=FAN); cyl((0,.2,1.2),.1,2.3,"e8eef2",par=FAN); HEAD=E((0,0,2.45),FAN); cyl((0,.22,0),.34,.55,"4b87c9",.24,.1,rot=(90,0,0),par=HEAD)
for r,y in ((1.08,-.16),(1.08,.12),(.74,-.24),(.4,-.28)): tube([(r*cos(i*pi/12),y,r*sin(i*pi/12)) for i in range(25)],.035 if r<1 else .055,"f4f7f9",HEAD)
[tube([(.12*cos(a),-.29,.12*sin(a)),(.74*cos(a),-.25,.74*sin(a)),(1.08*cos(a),-.15,1.08*sin(a))],.018,"f4f7f9",HEAD) for a in [i*pi/8 for i in range(16)]]; cyl((0,-.3,0),.18,.1,"ff8a5c",bev=.03,rot=(90,0,0),par=HEAD)
BL=E((0,-.03,0),HEAD); [melt([((.5*cos(a),0,.5*sin(a)),.4,(1.0,.1,.62),(0,-math.degrees(a),0))],M("7cc4f2",.3,.3),BL,.04,2) for a in [i*pi/2 for i in range(4)]]
def ribbon(k):      # the smell: a soft cream swirl that flies along
    m=bpy.data.materials.get("smell")
    if not m: m=bpy.data.materials.new("smell"); m.use_nodes=True; I=m.node_tree.nodes["Principled BSDF"].inputs; I["Base Color"].default_value=(*lin(H("fff0d2")),1); I["Emission Color"].default_value=(*lin(H("ffe9c0")),1); I["Emission Strength"].default_value=.55; I["Alpha"].default_value=.5; I["Roughness"].default_value=1
    c=bpy.data.curves.new("s","CURVE"); c.dimensions="3D"; c.bevel_depth=1; c.bevel_resolution=3; c.use_fill_caps=True; s=c.splines.new("NURBS"); s.points.add(23); s.use_endpoint_u=True; s.order_u=4; c.materials.append(m); o=bpy.data.objects.new("s",c); sc.collection.objects.link(o); return o
SM=[ribbon(i) for i in range(6)]
def smell(path,t,w=.055,on=True,L=.3):      # path(u) 0..1 -> place; five swirls follow each other
    for i,o in enumerate(SM):
        o.hide_render=not on
        if not on: continue
        h=(t*.62+i/5)%1.25
        for j,q in enumerate(o.data.splines[0].points):
            v=j/23; u=max(0,min(1,h-L*(1-v))); x,y,z=path(u); a=u*24-t*4+i*2.1; r=.12+.4*min(1,u*2); q.co=(x,y+r*.6*cos(a)+(i-2)*.22,z+r*sin(a)+(i%3-1)*.34,1); q.radius=max(.001,w*sin(pi*v)**.7*(.6+.5*u)*min(1,(1-u)*6)*min(1,u*9))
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
BILLS=[bill() for i in range(8)]; HC=cookie(None,(0,0,0),s=.42,seed=9,bite=True)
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
LP=(-1.85,8.1,.34); BP=(1.7,8.2,.34)
PATH=lambda u:(mix(3.2,-22,u**1.2),mix(5.6,2.6,u),mix(2.95,4.2,u)+.1*sin(u*9))
def bg(t,L):      # the rest of the town goes about its day. L: (who, start x, lane, speed, face[, arm])
    for i,(n_,x,y,v,f,*h) in enumerate(L):
        s=TOWN[n_]; z=.34 if y>1.8 or y<-9.7 else .07
        if v: walker(s,(x+v*t,y,z),90 if v>0 else -90,t,abs(v)/2.3,face=f,ph=i*1.7,k=.8,hand=h[0] if h else None,bl=(.4+i*.3,))
        else: act(s,[(0,dict(p=(x,y,z),yaw=h[0],a=(8,9),b=(8,9))),(.3+.2*(i%4),dict(a=(70,10,10),h=(4,12,4)),.4),(1.0+.2*(i%3),dict(a=(20,12),b=(64,10,10),h=(2,-10,-4)),.4)],t,[(0,f),*talk(.3+.2*(i%2),["talk",f,"talk",f] if i%2 else [f]),(1.2,f)],(.5+.3*(i%3),),i+5,k=.8)
FAR=[("x0",-9,-12.1,0,"happy",60),("x1",-5.4,-12.1,0,"joy",-60),("x2",3.2,-12.3,2.1,"smile"),("x5",-17,-14.6,2.3,"happy"),("x6",13,-14.6,-2.2,"smile")]
def s1(t,L):
    act(LEO,[(0,dict(p=LP,a=(8,10),b=(20,10))),(.12,dict(b=(152,-10),h=(6,0,5)),.4),(.55,dict(b=(150,14))),(.8,dict(b=(152,-12))),(1.05,dict(b=(150,14))),(1.35,dict(b=(70,6,20),a=(70,6,20),h=(2,0,-4),up=.05)),(1.9,dict(a=(25,18),b=(25,18),h=(0,8,3)))],t,[(0,"smile"),*talk(.15,["happy","talk","happy","talk","happy","smile","happy","talk","joy"]),(1.5,"joy"),(1.95,"smile")],(2.15,),1)
    act(BEN,[(0,dict(p=BP,yaw=6,a=(10,9),b=(30,8))),(.5,dict(h=(-4,-30,0),yaw=-6)),(.95,dict(a=(62,-6,10),h=(-14,-26,0),lean=6)),(1.5,dict(h=(3,8,0),a=(118,-30,0),lean=0))],t,[(0,"smile"),(.6,"smug"),(1.55,"yum")],(.3,1.3),2)
    vis(HC,t>1.0); HC.parent=BEN.arms[0]; HC.location=(0,-.62,-.62); HC.rotation_euler=(rad(90),0,0)
    bg(t,[("lady",-10.6,10.15,2.2,"smile"),("x4",6.4,10.15,2.2,"happy")])
    cams(t,(-1.9,-2.3,3.5),(-.5,-1.0,3.5),L,(.25,8,3.45),(.1,8,3.4),25)
STAR=E((0,0,0),T); [ball((0,0,0),.3,M("ffffff",.5,0,1.6),q,STAR,12) for q in ((.14,.08,1),(1,.08,.14),(.34,.1,.34))]; vis(STAR,False)
def s1b(t,L):      # quick close-up of the sign, like the reference does with objects
    act(LEO,[(0,dict(p=LP,a=(25,18),b=(25,18)))],t,[(0,"smile")],(),1); act(BEN,[(0,dict(p=BP,a=(30,10),b=(10,8)))],t,[(0,"yum")],(),2)
    bg(t,[("x4",5.6,10.15,2.2,"happy")])
    k=sin(pi*cl((t-.3)/.65)); vis(STAR,0<k and t>.3); STAR.location=(1.35,-1.25,1.75); STAR.scale=(max(k,.01),)*3; STAR.rotation_euler=(0,t*1.2,0)
    cams(t,(-.9,.6,3.0),(-.6,1.1,2.9),L,(.05,5.2,2.15),(.05,5.2,2.1),30,f=5,focus=(0,5.2,1.6))
# ---- pop-up effects like the reference: one clear one at a time, they spring up, wobble, and go
def dashes(par,c,n=3,r0=.0,l=.42,sp=32): [rb((r0*sin(rad(a_)),0,r0*cos(rad(a_))),(.13,.1,l),M(c,.4,.3,.7),.05,(0,a_,0),par) for a_ in [(i-(n-1)/2)*sp for i in range(n)]]
QM=E(); text("?",(0,0,0),1.9,M("ffc93c",.22,.7,.25),par=QM,ex=.16,bev=.05)
BU=E(); ball((0,0,.55),.55,M("ffe27a",.12,.8,1.1),(1,1,1.05),BU,28); cyl((0,0,.02),.27,.16,M("ffe27a",.12,.8,1.1),bev=.05,par=BU,n=24); [cyl((0,0,-.12-.13*i),.25-.03*i,.1,"5a7284",bev=.03,par=BU,n=24) for i in range(3)]; tube([(-.16,-.54,.35),(-.18,-.57,.68),(-.06,-.58,.52),(0,-.58,.7),(.06,-.58,.52),(.18,-.57,.68),(.16,-.54,.35)],.03,"ef7d4a",BU); BD=E((0,0,.55),BU); dashes(BD,"ffd24d",7,.95,.26,36)
WOW=[E() for _ in range(2)]; [dashes(e,"ffc93c",3,.7,.55,34) for e in WOW]
PF=[E() for _ in range(8)]; [[ball(p_,r_,M("dfe4e6",1,0,.12,0,.05),(1,.85,.85),e,16) for p_,r_ in (((0,0,0),.42),((.38,.05,-.08),.33),((-.36,.03,-.1),.31),((.1,.05,.26),.3))] for e in PF]
ST=[E() for _ in range(3)]; [[ball((0,0,0),.34,M("ffffff",.5,0,1.6),q,e,12) for q in ((.14,.08,1),(1,.08,.14),(.34,.1,.34))] for e in ST]
WD=[E() for _ in range(5)]; [rb((0,0,0),(.9,.03,.035),M("ffffff",.5,0,.9),.015,par=e) for e in WD]
FX=[QM,BU,*WOW,*PF,*ST,*WD]
def fx(e,t,a,d,p,s=1,wob=6):      # shows e from time a for d seconds at p, turned to the camera (call after cams)
    u=t-a; on=0<=u<d; vis(e,on)
    if not on: return
    k=min(1,u/.2); k=1+2.7*(k-1)**3+1.7*(k-1)**2; k*=min(1,(d-u)/.12); c=sc.camera.location; e.location=(p[0],p[1],p[2]+.06*sin(u*5)); e.scale=(max(k,.01)*s,)*3; e.rotation_euler=(0,rad(wob*sin(u*9)),math.atan2(c[0]-p[0],-(c[1]-p[1])))
def puff(t,a,L,d=.6):      # little clouds of dust: (x,y,z,drift x)
    for e,(x,y,z,dx,dl) in zip(PF,L): u=(t-a-dl)/d; vis(e,0<u<1); e.location=(x+dx*(1-(1-cl(u))**2),y,z+.7*cl(u)); e.scale=(max(.01,sin(pi*cl(u)**.6)),)*3; e.rotation_euler=(0,u*1.2,0)
CK=E((10,2.3,.34)); cyl((0,0,2.1),.13,4.2,"22344e",bev=.04,par=CK); cyl((0,0,.2),.42,.4,"22344e",bev=.08,par=CK); CF=E((0,0,5.1),CK)
cyl((0,0,0),1.22,.5,"22344e",bev=.12,rot=(90,0,0),par=CF); cyl((0,-.2,0),1.1,.2,"f4bf4f",bev=.05,rot=(90,0,0),par=CF); cyl((0,-.26,0),1.0,.16,"f6f1e4",bev=.03,rot=(90,0,0),par=CF)
for i in range(1,13): a_=i*pi/6; text(str(i),(.76*sin(a_),-.36,.76*cos(a_)-.01),.27,"22344e",par=CF,ex=.012,bev=.005)
for i in range(60): a_=i*pi/30; rb((.945*sin(a_),-.35,.945*cos(a_)),(.022 if i%5 else .045,.02,.05),"22344e" if i%5 else "e2574c",.005,(0,i*6,0),CF)
CM=E((0,-.41,0),CF); rb((0,0,.34),(.07,.04,.82),"22344e",.02,par=CM); CH=E((0,-.38,0),CF); rb((0,0,.22),(.1,.04,.56),"e2574c",.02,par=CH); cyl((0,-.45,0),.08,.06,"f4bf4f",bev=.02,rot=(90,0,0),par=CF); solid(9.6,10.4,1.9,2.7)
def sck(t,L):      # "In ten minutes": the town clock really moves ten minutes
    u=ease(cl((t-.12)/1.0)); CM.rotation_euler=(0,rad(60*u+1.5*sin(t*40)*(1-u)*(t>.12)),0); CH.rotation_euler=(0,rad(300+5*u),0); CF.rotation_euler=(0,rad(3*sin(t*22)*max(0,1-abs(t-1.12)*5)),0)
    bg(t,[("x4",12.6,10.15,-3.0,"joy","up"),("x3",18.4,10.15,-3.0,"happy")])
    cams(t,(8.9,-3.6,5.0),(9.3,-2.5,5.2),L,(10.25,2.3,5.3),(10.15,2.3,5.38),36,f=4,focus=(10,2.1,5.4))
    fx(ST[0],t,1.02,.24,(11.0,1.6,6.2),.9)
def s2(t,L):
    act(LEO,[(0,dict(p=LP,a=(30,16),b=(30,16),h=(2,-26,0))),(.3,dict(h=(2,24,0)),.8),(1.15,dict(h=(-12,0,6),a=(2,5),b=(2,5),up=-.05),.45)],t,[(0,"smile"),(.45,"flat"),(1.2,"sad")],(.75,1.5),1)
    act(BEN,[(0,dict(p=BP,yaw=-4,a=(8,8),b=(8,8),h=(0,-20,0))),(.5,dict(h=(0,22,0)),.6),(1.15,dict(yaw=-7,h=(3,-22,-6),b=(8,8),a=(95,12,-20)))],t,[(0,"flat"),(1.0,"smug"),*talk(1.2,["talk","flat","talk","flat","smug"])],(.9,),2)
    bg(t,[("gramps",-2.3,3.5,4.0,"flat"),("x9",-8.9,10.15,-2.4,"happy"),("x6",9.5,10.15,-2.4,"joy")])
    cams(t,(-7.2,-1.0,3.9),(-5.0,1.3,3.9),L,(.9,8,3.5),(-.3,8,3.5),27,f=3.2,focus=(-1,7.8,3.4))
    fx(QM,t,1.12,.9,(-.35,7.6,5.15),.9)
def s3(t,L):
    act(LEO,[(0,dict(p=(1.1,8.1,.34),yaw=8,a=(20,10),b=(60,6,0),h=(-4,18,0),lean=3)),(.3,dict(b=(88,12,0),h=(-8,26,0),lean=6),.25),(.6,dict(b=(40,10),h=(4,0,4),lean=-2,a=(150,-12)),.4)],t,[(0,"smug"),(.62,"joy")],(.2,),1)
    act(BEN,[(0,dict(p=(-2.5,8.25,.34),yaw=14,a=(20,10),b=(20,10),h=(0,24,0))),(.55,dict(lean=-5,a=(120,-16),b=(120,-16),h=(5,14,0)),.35)],t,[(0,"huh"),(.55,"shock"),(1.15,"joy")],(.3,),2)
    w=max(0,t-.42); BL.rotation_euler=(0,-(9*w*w if w<1 else 9+18*(w-1))*3.2,0); HEAD.rotation_euler=(rad(1.5*sin(t*60)*min(1,w*3)),0,rad(4*sin(t*2)))
    bg(t,[("x3",9.6,8.6,0,"happy",-50)])
    smell(PATH,max(0,t-.3),.055,t>.62); cams(t,(-2.1,-1.4,4.6),(-1.1,.1,4.2),L,(1.5,7.3,3.05),(1.7,7.3,3.15),24,f=4,focus=(0,7.6,4))
    fx(BU,t,.0,.55,(1.15,8.0,5.75),.9)
    for i,e in enumerate(WD): u=((t-.55)*1.7+i*.37)%1; vis(e,t>.6 and u<.9); e.location=(3.3-4.2*u,5.9+.3*(i%3),2.75+.24*i); e.scale=(max(.01,sin(pi*cl(u/.9))),1,1); e.rotation_euler=(0,0,.05)
def s4(t,L):
    u=cl(t/.95); x=-13.2-mix(34,0,1-(1-u)**2.1); nose=(3.2*sin(cl((t-.45)/.5)*pi/2)*(1-cl((t-.95)/.2)) if t<1.15 else -1.5*math.exp(-(t-1.1)*5)*cos((t-1.1)*17)); BUS.location=(x,-1.45,.07); BUS.rotation_euler=(0,0,pi); BB.rotation_euler=(0,rad(-nose),0); BB.scale=(1,1,1+.01*nose)
    for h in BW: h.rotation_euler=(0,x/.72,0)
    vis(BUS,True)
    act(LEO,[(0,dict(p=LP,yaw=-5,a=(20,10),b=(20,10),h=(0,-16,0))),(.5,dict(a=(150,-10),b=(150,-10),h=(6,-20,0)),.3)],t,[(0,"happy"),(.5,"shock"),(1.15,"joy")],(.3,),1); act(BEN,[(0,dict(p=(1.7,8.2,.34),yaw=-3,a=(20,10),b=(20,10),h=(0,-16,0))),(.6,dict(a=(120,-14),b=(120,-14)),.3)],t,[(0,"smile"),(.55,"shock")],(.2,),2)
    act(TOWN["gramps"],[(0,dict(p=(-6.0,4.2,.34),yaw=20,a=(5,9),b=(5,9))),(.3,dict(h=(6,-30,0),a=(60,12),b=(60,12),yaw=-20)),(1.0,dict(h=(10,-10,0),a=(132,-12),b=(132,-12),yaw=10))],t,[(0,"smile"),(.3,"shock"),(1.05,"yum")],(.15,),3)
    act(TOWN["girl"],[(0,dict(p=(6.9,4.4,.34),yaw=-50,a=(5,9),b=(5,9))),(.5,dict(h=(8,-14,0),b=(140,-10))),(1.1,dict(a=(140,-10),up=.25),.2),(1.35,dict(up=0),.2)],t,[(0,"smile"),(.5,"shock"),(1.0,"joy")],(.3,),4)
    bg(t,[("barber",-11.5,10.4,1.6,"joy"),("x4",6.2,10.15,-1.6,"smile"),("x5",12.8,10.15,-1.6,"happy")])
    smell(lambda u:(mix(2,-13,u),mix(5.5,1.2,u),mix(3.0,4.6,u)+.3*sin(u*7)),t+.9,.055,True); cams(t,(6.3,-8.4,5.4),(5.2,-7.9,5.0),L,(-4.2,4,4.2),(-4.9,4,4.0),21,f=7,focus=(-6,2,3))
    fx(WOW[0],t,.52,.55,(-1.85,8.0,5.1),1.1,3); fx(WOW[1],t,.62,.5,(1.7,8.0,5.0),1.0,3); puff(t,.62,[(-9.6,-3.1,.45,1.5,0),(-9.2,.2,.45,1.3,.06),(-16.8,-3.1,.45,-1.2,.03),(-16.6,.2,.5,-1.5,.1),(-10.6,-3.2,.5,.8,.14)],.7)
CR_=[("barber",-4.1,0),("half",0,0),("gramps",4.1,0),("mail",-5.6,1),("girl",-1.9,1),("twin1",1.9,1),("lady",5.7,1),("x3",-4.1,2),("blond",0,2),("fire",4.1,2)]      # full, NOT clustered: clear gaps, every face seen
def s5(t,L):
    for i,(n_,x,d) in enumerate(CR_): y=mix(-3.4,2.6,cl(t/1.9)**.95)-d*3.2; z=.07 if -9.4<y<1.1 else .34; z=mix(.07,.34,ease((y-.6)/1.0)) if y>.3 else z; walker(TOWN[n_],(x,y,z),180,t,.9+.02*(i%4),True,("joy","happy","joy","yum")[i%4],("up",None,"one",None)[i%4],ph=i*1.3,k=.84)
    act(LEO,[(0,dict(p=(-4.5,8.3,.34),yaw=160,a=(10,10),b=(10,10))),(.5,dict(a=(50,20),b=(50,20),lean=-4)),(1.25,dict(a=(150,-10),b=(150,-10),lean=0))],t,[(0,"shock")],(),1); act(BEN,[(0,dict(p=(4.3,9.2,.34),yaw=200,a=(10,10),b=(10,10))),(.65,dict(a=(60,16),b=(60,16),lean=-4))],t,[(0,"shock")],(),2)
    SUN1.hide_render=True; SUN2.hide_render=AR2.hide_render=False; BUS.location=(-13.2,-1.45,.07); BUS.rotation_euler=(0,0,pi); vis(BUS,True); cams(t,(-.3,7.9,5.5),(.3,7.7,5.1),L,(0,-3.0,3.0),(0,-2.4,3.0),21,f=6,focus=(0,1,3))
    puff(t,.0,[(x,y-1.3,.35,dx,dl) for x,y,dx,dl in ((-4.1,-2.6,-.9,.1),(0,-1.8,.6,.3),(4.1,-1.2,.9,.5),(-6.2,-4,-.8,.7),(-4.1,.0,-.9,.9),(4.1,.6,.9,1.15),(0,1,.7,1.3))],.55)
def s6(t,L):
    act(LEO,[(0,dict(p=LP,a=(55,18),b=(55,18),h=(0,14,0))),(.32,dict(h=(0,-22,0)),.3),(.72,dict(h=(-8,0,0),up=-.14,a=(20,20),b=(20,20)),.2),(.93,dict(up=.75,a=(160,-12),b=(160,-12),h=(12,0,5),l=(-22,26)),.24),(1.2,dict(up=0,l=(0,0)),.2),(1.42,dict(up=.5,h=(10,0,-6),l=(24,-18)),.22),(1.66,dict(up=0,l=(0,0),h=(6,0,0)),.2)],t,[(0,"shock"),(.85,"joy")],(.3,),1)
    act(BEN,[(0,dict(p=BP,yaw=-6,a=(118,-30,0),b=(10,9),h=(0,-10,0))),(.55,dict(h=(4,-24,0),b=(60,16))),(1.1,dict(up=.55,b=(158,-10),h=(10,-8,-6),l=(20,-20)),.24),(1.36,dict(up=0,l=(0,0)),.22)],t,[(0,"yum"),(.5,"shock"),(1.05,"joy")],(.35,),2)
    HC.parent=BEN.arms[0]; HC.location=(0,-.62,-.62); HC.rotation_euler=(rad(90),0,0); vis(HC,True)
    for i,(n_,x,y,yw) in enumerate((("girl",-6.4,7.6,95),("x1",5.6,10.9,-20))): walker(TOWN[n_],(x,y,.34+.16*abs(sin(t*6+i))),yw,t,.45,False,("joy","happy")[i%2],"up",ph=i*2,k=.82)
    for i,b in enumerate(BILLS): vis(b,t>.55); u=t-.6-.03*i; r=random.Random(i); b.location=(r.uniform(-5,5),r.uniform(5,8.6),8.6+r.uniform(0,3.2)-u*3.0); b.rotation_euler=(rad(40*sin(u*5+i)),rad(50*sin(u*4+i*2)),rad(40*i+u*90))
    cams(t,(-3.0,1.2,3.5),(-2.5,-.4,3.8),L,(-.1,8,3.9),(-.1,8,4.1),27,f=4,focus=(0,8,3.5))
    fx(WOW[0],t,.02,.5,(-1.85,8.0,5.05),1.0,3); fx(ST[0],t,1.0,.6,(-4.2,8.0,5.6),1.0); fx(ST[1],t,1.3,.6,(3.5,8.4,5.9),.8); fx(ST[2],t,1.6,.5,(.1,8.3,5.55),.75)
SH=[(s1,40),(s1b,28),(s2,46),(s3,44),(s4,44),(s5,46),(s6,52),(sck,30)]; N=sum(n for _,n in SH)
sky("6fa9e0","cfe0ee",1.05); SUN1=light("SUN",(-22,-44,44),(0,0,0),3.1,(1,.955,.88),9); SUN2=light("SUN",(-42,22,54),(0,0,0),3.3,(1,.955,.88),9); light("AREA",(0,-7,6),(0,8,3.4),1100,(1,.97,.93),11); AR2=light("AREA",(0,13,9),(0,0,2.5),900,(1,.97,.93),10); sc.view_settings.exposure=.08; haze("bcd6ea",45,260,.3)
FANON=True
def frame(i):
    global FANON; FANON=i>=sum(n for _,n in SH[:3])
    for f,n in SH:
        if i<n: break
        i-=n
    for s in ALL.values(): s.show(False)
    HC.parent=None; SUN1.hide_render=False; SUN2.hide_render=AR2.hide_render=True; vis(BUS,False); vis(STAR,False); [vis(e,False) for e in FX]; vis(HC,False); [vis(b,False) for b in BILLS]; [setattr(o,"hide_render",True) for o in SM]; BUS.rotation_euler=(0,0,0); f(i/FPS,n/FPS)
def boxes(i):
    frame(i); o=[]
    for n_,s in ALL.items():
        if s.off: continue
        x,y,_=s.root.location; a=s.root.rotation_euler[2]; k=s.root.scale[0]; o.append((n_,x,y,cos(a),sin(a),1.98*k,.55*k))
    for j,(x0,x1,y0,y1) in enumerate(SOLID): o.append(("thing%d(%.0f,%.0f)"%(j,(x0+x1)/2,(y0+y1)/2),(x0+x1)/2,(y0+y1)/2,1,0,(x1-x0)/2,(y1-y0)/2))
    if not BB.children[0].hide_render: o.append(("bus",BUS.location[0],BUS.location[1],1,0,5.8,1.7))
    return o
def hit(a,b):      # two turned boxes: how deep they overlap
    d=9
    for c,s in ((a[3],a[4]),(-a[4],a[3]),(b[3],b[4]),(-b[4],b[3])):
        ra,rb_=[q[5]*abs(c*q[3]+s*q[4])+q[6]*abs(-c*q[4]+s*q[3]) for q in (a,b)]; d=min(d,ra+rb_-abs((a[1]-b[1])*c+(a[2]-b[2])*s))
        if d<=0: return 0
    return d
if len(A)>5 and A[5]=="check":
    bad={}
    for i in range(0,N,3):
        B_=boxes(i); P_=[b for b in B_ if b[0] in ALL or b[0]=="bus"]
        for q,a in enumerate(P_):
            for b in P_[q+1:]+[b for b in B_ if b[0] not in ALL and b[0]!="bus"]:
                h=hit(a,b)
                if h>.12: k=(a[0],b[0]); bad[k]=max(bad.get(k,(0,0)),(round(h,2),i))
    print("PIC CHECK",len(bad),"bumps",flush=True); [print("PIC  ",k,"deep %.2f at picture %d"%v) for k,v in sorted(bad.items(),key=lambda q:q[1][1])]
elif __name__=="__main__":
    import time; L=[int(x) for x in A[5].split(",")] if len(A)>5 else range(int(A[3]),N,int(A[4]))
    for i in L:
        fn="%s/%04d.jpg"%(OUT,i)
        if os.path.exists(fn) and len(A)<6: continue
        t0=time.time(); frame(i); t1=time.time(); shoot(fn); print("PIC",i,round(t1-t0,2),round(time.time()-t1,2),flush=True)

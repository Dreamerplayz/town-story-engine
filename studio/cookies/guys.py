# six main-character ideas, numbered
import sys; exec(open(__file__.replace("guys.py","toy.py")).read()); A=sys.argv[sys.argv.index("--")+1:]; setup(int(A[1]),int(A[2]))
def strings(s,c="ffffff"): [tube([(g*.2,-.5,1.97),(g*.24,-.56,1.7),(g*.2,-.55,1.3)],.035,c,s.body) for g in (-1,1)]
def pocket(s,c): rb((0,-.5,.5),(1.15,.1,.62),c,.05,par=s.body)
def hoodie(c): return lambda s:(strings(s),pocket(s,c),rb((0,.42,1.92),(1.5,.6,.45),c,.2,par=s.body))
def apron(c,c2):
    def f(s): b=s.body; rb((0,-.53,.72),(1.5,.08,1.5),c,.035,par=b); rb((0,-.58,.42),(.95,.08,.5),c2,.035,par=b); [rb((g*.6,-.5,1.72),(.17,.1,.62),c,.03,par=b) for g in (-1,1)]; rb((0,0,.62),(2.05,1.05,.16),c2,.04,par=b); cookie(b,(0,-.58,1.15),(90,0,0),.24,seed=4)
    return f
def overalls(c,c2):
    def f(s): b=s.body; rb((0,-.5,.85),(1.35,.12,1.05),c,.05,par=b); rb((0,0,.3),(2.06,1.06,.62),c,.06,par=b); rb((0,-.57,.95),(.7,.07,.45),c2,.03,par=b); [rb((g*.62,-.5,1.65),(.24,.12,.75),c,.04,par=b) for g in (-1,1)]; [cyl((g*.62,-.58,1.36),.085,.06,"ffd35a",bev=.02,rot=(90,0,0),par=b) for g in (-1,1)]
    return f
def jacket(c,c2,l):
    def f(s): b=s.body; rb((0,-.5,1),(.62,.05,1.98),"ffffff",.02,par=b); [rb((g*.34,-.52,1),(.1,.07,1.98),c2,.02,par=b) for g in (-1,1)]; rb((0,0,.07),(2.06,1.06,.18),c2,.05,par=b); text(l,(.68,-.53,1.4),.5,c2,par=b,ex=.02)
    return f
def glasses(s):
    for g in (-1,1): x=g*.215; decal(tuple([[(x+r*cos(t),.545+r*sin(t)) for r,t in ((.135,i*pi/16),(.135,(i+1)*pi/16),(.17,(i+1)*pi/16),(.17,i*pi/16))] for i in range(32)]),M("3a2a24",.3),s.neck,6)
    decal(stroke(lambda u:((u-.5)*.1,.57),.016),M("3a2a24",.3),s.neck,6)
def stripes(c): return lambda s:([rb((0,0,z),(2.03,1.03,.2),c,.03,par=s.body) for z in (.45,1.0,1.55)],glasses(s))
fl=lambda a,b,n,seed:[((a*cos(i*2*pi/n),a*sin(i*2*pi/n)*.95+.03,b+.05*random.Random(seed+i).random()),.24,(.8,.8,1.15)) for i in range(n)]
def H_fluff(c): return hr(c,cap_()+[((x,-.5-.05*abs(x),1.02),.2,(.75,.7,1.35),(0,-x*50,0)) for x in (-.5,-.28,-.05,.2,.44)]+[((.55*cos(i*.9),.5*sin(i*.9)+.05,1.28),.27) for i in range(7)],.024,3)
def H_quiff(c): return hr(c,cap_()+[((-.35+.2*i,-.42,1.28+.07*i),.27,(.8,1,1.1),(0,30,0)) for i in range(5)]+[((.1,-.2,1.45),.36,(1.3,1,.6),(0,-18,0))],.024,3)
def H_mop(c): return hr(c,cap_()+fl(.58,1.0,12,3)+fl(.35,1.3,7,9),.024,2)
def H_spikes2(c): return hr(c,cap_()+[((x,y,1.32+.1*(1-abs(x))),.17,(.75,.75,2),(-20*y,35*x,0)) for x in (-.45,-.15,.15,.45) for y in (-.35,0,.35)],.022,2)
def H_bcap(c,c2): return lambda par:(cyl((0,.02,1.1),.69,.48,c,.6,.16,par=par),rb((0,.78,.95),(.95,.6,.09),c2,.045,par=par),melt([((x,-.52,.96),.17,(1,.8,.9)) for x in (-.36,-.12,.14,.38)]+[((g*.58,.05,.78),.16,(.7,1.3,1.4)) for g in (-1,1)],M("6b3f26",.38,.25),par,.024,2))
def H_baker(c): return lambda par:(H_fluff(c)(par),cyl((0,.1,1.5),.52,.32,"ffffff",bev=.06,par=par),melt([((.38*cos(i*pi/3),.1+.38*sin(i*pi/3),1.86),.34) for i in range(6)]+[((0,.1,1.95),.42)],M("ffffff",.6,0),par,.04,4))
G=[("pale","fff3df","3f6fb5",.5,"happy",H_mop("e2703a"),apron("3aa796","2c8577"),"b9704c"),("tan","e5484d","2b3350",1.0,"smug",H_spikes2("201c26"),jacket("e5484d","ffffff","C"),None),("peach","ffd24a","4a7fd0",.55,"joy",H_quiff("f3c84b"),overalls("4a7fd0","3a68b5"),None),("pale","ffffff","5b4636",.95,"yum",H_baker("7a4a2c"),apron("f08a84","d96f6a"),None),("tan","8b6be0","30334a",1.0,"wink",H_bcap("ffb52e","f08c1e"),hoodie("7a5ad0"),"8f5636"),("brown","ffb44a","5a4334",1.0,"smile",H_curl("2e211f"),stripes("fff1d8"),None)]
# hair with real bangs: many locks hanging from the crown, so the forehead is covered. front/side/back = how low the locks end
def bangs(c,n=17,front=.74,side=.5,back=.2,w=.15,flick=0,part=None,seed=1,top=(),vox=.02,jag=.05,puff=0,rings=((.66,1.22,1),(.48,1.37,.8)),sweep=.28,lean=0,flat=.55):
    r=random.Random(seed); P=[((0,.05,.98),.71+puff*.6,(1.0,1.0,.66)),((0,.17,.72),.62,(1.06,.98,.95))]
    for ring,(rr,zt,k) in enumerate(rings):
        m=int(n*(1 if ring==0 else .7))
        for i in range(m):
            a=2*pi*(i+.5*ring)/m; fx,fy=sin(a),-cos(a); f=cl((-fy+.15)/.6) if fy<0 else 0; b=cl(fy/.7); end=mix(mix(side,front,f),back,b)+r.uniform(-jag,jag)
            if ring: end=max(end,.92)+.06
            sw=lean*f+(0 if part is None else (1 if fx>part else -1)*sweep*f)+r.uniform(-.05,.05); L=zt-end; q=rr+.07+puff
            for j in range(9): u=j/8; h=q+.06*sin(u*pi)+flick*u**3; P.append(((fx*h+sw*u**1.3,fy*h+.03,zt-L*u*.95),w*(1.08-.72*u**1.7),(1.2,flat,1.15),(0,0,math.degrees(a))))
    P+=[(p,q,*x) for p,q,*x in top]
    return lambda par:melt(P,M(c,.46,.1),par,vox,3)
def puffs(c,seed=1):      # big soft curls, also over the forehead
    r=random.Random(seed); P=[((0,.05,.98),.7,(1,1,.66)),((0,.17,.72),.62,(1.06,.98,.95))]
    for m,rr,z,q in ((11,.68,.95,.235),(9,.55,1.22,.25),(5,.26,1.42,.27)): P+=[((rr*cos(i*2*pi/m+rr),rr*sin(i*2*pi/m+rr)+.03,z+r.uniform(-.03,.05)),q*r.uniform(.92,1.1)) for i in range(m)]
    P+=[((g*.66,.1,.72),.19) for g in (-1,1)]; return lambda par:melt(P,M(c,.46,.1),par,.02,2)
TOP_MESS=[((.3*cos(i*1.9),.3*sin(i*1.9),1.42+.05*(i%3)),.17,(.8,.8,1.5),(25*sin(i*1.9)*-1,25*cos(i*1.9),0)) for i in range(8)]
def beanie_bangs(c,c2,h): return lambda par:(bangs(h,15,.745,.42,.25,.15,seed=5,rings=((.6,1.02,1),),jag=.03,lean=.1)(par),ball((0,.05,1.12),.8,c,(1,1,.78),par,48),cyl((0,.05,1.0),.83,.27,c2,bev=.11,par=par,n=64),melt([((.1*cos(i*2.4),.05+.1*sin(i*2.4),1.8+.07*sin(i*1.7)),.1) for i in range(9)],M(c2,.7,0),par,.02,2))
def tee(c): return lambda s:(cookie(s.body,(0,-.5,1.1),(90,0,0),.5,seed=5),rb((0,-.5,1.93),(.7,.08,.12),c,.04,par=s.body))
def denim(s): b=s.body; rb((0,-.5,1),(.5,.05,1.98),"fffaf0",.02,par=b); [(rb((g*.62,-.51,1.25),(.5,.07,.36),"7fb0e6",.04,par=b),rb((g*.34,-.45,1.9),(.42,.3,.2),"a9ccf3",.06,(16,g*12,g*20),b)) for g in (-1,1)]; rb((0,0,.06),(2.05,1.05,.16),"7fb0e6",.04,par=b)
def bands(c): return lambda s:[rb((0,0,z),(2.03,1.03,.22),c,.03,par=s.body) for z in (.35,.85,1.35)]
def zipc(c): return lambda s:(strings(s),rb((0,-.51,.95),(.07,.05,1.85),"ffffff",.02,par=s.body),rb((0,.42,1.92),(1.5,.6,.45),c,.2,par=s.body))
G2=[("pale","6ec3ff","2f3a5c",1.0,"happy",bangs("6a3d26",13,.73,.5,.15,.19,.03,part=-.34,sweep=.3,seed=2,jag=.02,puff=.02),hoodie("50a9ea"),"b9704c"),
("peach","2f3142","6a7bb0",.5,"smug",bangs("f3dc9c",15,.73,.46,.15,.17,.13,seed=4,jag=.07,puff=.02,top=[((.34*cos(i*1.05),.34*sin(i*1.05)+.05,1.5),.15,(.75,.75,1.9),(-32*sin(i*1.05),32*cos(i*1.05),0)) for i in range(6)]+[((0,.05,1.55),.16,(.8,.8,1.8))]),tee("3f4258"),None),
("tan","38b98a","2b3350",1.0,"smile",bangs("2b2431",30,.735,.52,.3,.12,0,jag=.006,seed=3,flat=.5),zipc("2c9c74"),None),
("pale","fff3df","6b4a36",.55,"joy",puffs("ea6a34",3),apron("ffb52e","ea9416"),"b9704c"),
("peach","ffffff","3d4f8a",.95,"wink",bangs("4f86f0",13,.72,-.02,-.25,.19,.07,lean=-.2,seed=8,jag=.06,puff=.01),bands("ff6b6b"),None),
("brown","92bdf0","4b3a34",1.0,"yum",beanie_bangs("ff8a5c","e86d3f","3a2722"),denim,None)]
SET=A[3] if len(A)>3 else "1"; BASE=0
if SET=="2": G=G2; BASE=6
B=("ffd58f","a9d8fb","ffb5ac","a9e8cf","ffe48a","dcc0fa"); rb((0,3.2,4),(80,.5,30),"fffaf3",.02)
for i,(k,t,l,sl,f,h,e,fr) in enumerate(G):
    x=(i%3-1)*6.5; z0=(1-i//3)*5.0; rb((x,2.2,z0+4.35),(6.25,.3,4.75),B[i],.16); q=Toy(k,t,l,sleeve=sl,mood=f,hair=h,extra=e,frk=fr).pose((x,0,z0),(x*-.6),arms=[((12,6),(150,-16)),((14,8),(14,8)),((158,-12),(158,-12)),((70,2),(10,8)),((10,6),(128,-10)),((12,8),(40,10))][i],head=(0,0,(4,-4)[i%2])); LG=q.legs; [setattr(o,"hide_render",True) for o in bpy.data.objects if o.parent in LG]; rb((x-2.62,1.6,z0+6.15),(.8,.6,.75),"5b3524",.14); text(str(i+1+BASE),(x-2.62,1.25,z0+6.17),.5,"ffffff",ex=.02)
world("ffffff",.8); light("AREA",(-15,-16,15),(0,0,3),4300,(1,.97,.93),8); light("AREA",(14,-14,8),(0,0,3),700,(.9,.95,1),8); sc.view_settings.exposure=.0; cam((0,-40,6.9),(0,0,6.9),50); CAM.data.type="ORTHO"; CAM.data.ortho_scale=19.9; shoot(A[0])

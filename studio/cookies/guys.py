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
B=("ffd58f","a9d8fb","ffb5ac","a9e8cf","ffe48a","dcc0fa"); rb((0,3.2,4),(80,.5,30),"fffaf3",.02)
for i,(k,t,l,sl,f,h,e,fr) in enumerate(G):
    x=(i%3-1)*8.1; z0=(1-i//3)*5.0; rb((x,2.2,z0+4.35),(7.8,.3,4.75),B[i],.16); q=Toy(k,t,l,sleeve=sl,mood=f,hair=h,extra=e,frk=fr).pose((x,0,z0),(x*-.6),arms=[((12,6),(150,-16)),((14,8),(14,8)),((158,-12),(158,-12)),((70,2),(10,8)),((10,6),(128,-10)),((12,8),(40,10))][i],head=(0,0,(4,-4)[i%2])); LG=q.legs; [setattr(o,"hide_render",True) for o in bpy.data.objects if o.parent in LG]; rb((x-3.0,1.6,z0+2.7),(1.2,.6,1.0),"5b3524",.14); text(str(i+1),(x-3.0,1.25,z0+2.72),.75,"ffffff",ex=.02)
world("ffffff",.8); light("AREA",(-15,-16,15),(0,0,3),4300,(1,.97,.93),8); light("AREA",(14,-14,8),(0,0,3),700,(.9,.95,1),8); sc.view_settings.exposure=.0; cam((0,-40,6.9),(0,0,6.9),50); CAM.data.type="ORTHO"; CAM.data.ortho_scale=24.4; shoot(A[0])

# places for the cookie story: the shop and the town street
exec(open(HD+"/toy.py").read()) if "Toy" not in globals() else None
CR="fbf6ec"; PK="f2a19a"; CO="b9713a"; DK="5b3524"; TE="4fb3a5"; WD="d99a62"; WD2="b87545"
def inst(o,p,r=(0,0,0),s=1):      # cheap copy of something already built (an empty with parts)
    n=E(p,None,r,s)
    for c in o.children: k=c.copy(); sc.collection.objects.link(k); k.parent=n; k.matrix_parent_inverse=c.matrix_parent_inverse
    return n
def protos():
    P={}; far=(0,0,-500)
    for i,(d,c) in enumerate((("d99a52","4a2a1c"),("6b3f28","f4e3c8"),("efc98a","e0556a"),("d98a74","ffffff"))): P["c%d"%i]=cookie(None,far,s=1,seed=i+2,dough=d,chip=c)
    def jar(c,lid): e=E(far); cyl((0,0,.62),.5,1.15,"fff6e6",bev=.14,par=e); cyl((0,0,.6),.515,.5,c,bev=.02,par=e); cyl((0,0,1.27),.44,.2,lid,bev=.06,par=e); ball((0,0,1.43),.11,lid,par=e); cyl((0,-.5,.6),.2,.05,"fff6e6",bev=.015,rot=(90,0,0),par=e); cyl((0,-.53,.6),.13,.05,CO,bev=.015,rot=(90,0,0),par=e); return e
    for i,(a,b) in enumerate(((PK,"d9776f"),(TE,"37897e"),("f4bf4f","cf9528"),("8fb7e8","5c86c4"))): P["j%d"%i]=jar(a,b)
    def box(c,c2): e=E(far); rb((0,0,.6),(1.0,.7,1.2),c,.05,par=e); rb((0,0,1.08),(1.03,.73,.26),c2,.04,par=e); cyl((0,-.36,.5),.3,.03,"fff3df",bev=.01,rot=(90,0,0),par=e); cyl((0,-.38,.5),.2,.05,"d99a52",bev=.02,rot=(90,0,0),par=e); [rock((x,-.41,.5+z),.035,DK,par=e,n=1) for x,z in ((-.08,.05),(.07,.08),(.02,-.08),(-.05,-.06),(.1,-.03))]; return e
    for i,(a,b) in enumerate((("7cc35a","4f9440"),("ef7d72","c9544c"),("5d9fe0","3a73b5"))): P["b%d"%i]=box(a,b)
    return P
def shelf(P,p,r=0,n=6,rows=4,w=8,sign="COOKIES",c=TE,cs=None,seed=0):
    e=E(p,None,(0,0,r)); q=random.Random(seed); rb((0,.55,3.3),(w,.2,6.6),"f0d3aa",.05,par=e)
    for g in (-1,1): rb((g*w/2,0,3.3),(.24,1.3,6.7),WD2,.07,par=e)
    for i in range(rows):
        z=.5+i*1.55; rb((0,0,z),(w,1.3,.18),WD,.06,par=e); rb((0,-.68,z),(w,.08,.3),c,.03,par=e); k=q.choice(["c","j","b"]) if cs is None else cs[i]; v=q.randrange(3)
        for x in range(n): 
            a=(x-(n-1)/2)*(w-.9)/(n-1)
            if x%3==1: rb((a,-.74,z),(.5,.05,.18),"fffaf0",.02,par=e)
            if k=="c": o=inst(P["c%d"%((v+i)%4)],(a,.1,z+.62),(78,0,q.uniform(0,360)*0),.52)
            else: o=inst(P[k+"%d"%((v+(x//2 if k=="j" else 0))%3)],(a,0,z+.09),(0,0,q.uniform(-5,5)),.92)
            o.parent=e
    rb((0,-.1,6.95),(w+.3,1.5,.85),c,.1,par=e); text(sign,(0,-.9,6.95),.62,"fff8ea",par=e); return e
def plant(p,s=1):
    e=E(p,None,(0,0,0),s); cyl((0,0,.6),.55,1.2,"fff3df",.72,.1,par=e); cyl((0,0,1.0),.74,.16,TE,bev=.04,par=e)
    for i in range(13): a=i*2.4; t=18+i%4*13; ball((.5*sin(a)*t/40,.5*cos(a)*t/40,1.9-.01*t),.75,("57b04f","3f9447","7ecb5e")[i%3],(.2,.07,1),e,16,(-t*cos(a),t*sin(a),0))
def pend(p,c=PK): cyl((p[0],p[1],p[2]+3),.03,6,DK,bev=.005); cyl(p,.85,.75,c,.28,.06); ball((p[0],p[1],p[2]-.38),.3,M("ffe2a8",.4,0,4))
def tree(p,s=1,c=0):
    e=E(p,None,(0,0,p[0]*37%360),s); G=(("5fbf55","8bdc6a","47a650"),("86cf5b","aee67a","66b84a"),("f2a3b4","ffc6cf","e0829b"))[c]; cyl((0,0,1.4),.34,2.8,"9a5f3c",.24,.05,par=e)
    for i,(x,y,z,r) in enumerate(((0,0,4,1.5),(1,.3,3.4,1.1),(-1,-.2,3.5,1.15),(.2,-.8,3.3,1),(.1,.2,5.1,1.0))): rock((x,y,z),r,M(G[i%3],.55,.05),par=e,n=2)
def house(p,w,h,c,c2,r=0,d=9,roof=None,win=3,floors=2,shop=None,aw=None):
    e=E(p,None,(0,0,r)); rb((0,d/2,h/2),(w,d,h),c,.18,par=e); rb((0,d/2,h+.15),(w+.7,d+.7,.6),c2,.14,par=e); rb((0,d/2,.3),(w+.3,d+.3,.6),c2,.1,par=e); z0=5.2 if shop else 1.0
    for f in range(floors):
        z=z0+1.7+f*(h-z0-1)/max(1,floors)
        for i in range(win): x=(i-(win-1)/2)*w/win; rb((x,-.05,z),(w/win*.62,.3,2.1),"fffaf0",.07,par=e); rb((x,-.16,z),(w/win*.62-.35,.2,1.75),M("9fdcf2",.12,.5),.04,par=e); rb((x,-.28,z),(.1,.1,1.75),"fffaf0",.02,par=e); rb((x,-.35,z-1.15),(w/win*.7,.6,.2),c2,.05,par=e)
    if shop:
        rb((0,-.1,2.5),(w*.9,.3,3.9),M("bfe6ef",.06,.7),.06,par=e); [rb((x*w*.9/2,-.2,2.5),(.22,.35,4),c2,.05,par=e) for x in (-1,-.33,.33,1)]; rb((0,-.35,6.0),(w*.86,.3,1.5),c2,.12,par=e); text(shop,(0,-.56,6.0),min(1.15,w*1.12/len(shop)),"fffaf0" if c2 in ("b9713a","6ba04f") else "5b3524",par=e,ex=.08)
        n=int(w*.9/.9); [rb(((i-(n-1)/2)*.9,-1.0,4.75),(.9,2.1,.16),aw or PK if i%2 else "fffaf0",.05,(24,0,0),e) for i in range(n)]; [cyl(((i-(n-1)/2)*.9,-1.97,4.25),.45,.13,aw or PK if i%2 else "fffaf0",bev=.03,rot=(90,0,0),par=e,n=24) for i in range(n)]
    if roof: 
        for g in (-1,1): a=math.atan2(w*.34,w/2+.5); rb((g*(w/4+.1),d/2,h+w*.17+.45),((w/2+.6)/cos(a),d+1.3,.5),roof,.12,(0,g*math.degrees(a),0),e)
        me=bpy.data.meshes.new("g"); me.from_pydata([(-w/2,0,h),(w/2,0,h),(0,0,h+w*.33),(-w/2,d,h),(w/2,d,h),(0,d,h+w*.33)],[],[(0,1,2),(4,3,5)]); obj(me,c,e,smooth=False); cyl((0,-.05,h+w*.13),.7,.25,"fffaf0",bev=.05,rot=(90,0,0),par=e); cyl((0,-.15,h+w*.13),.5,.2,M("9fdcf2",.12,.5),bev=.03,rot=(90,0,0),par=e)
    return e
def car(p,c,r=0,s=1.45):
    e=E(p,None,(0,0,r),s); rb((0,0,1.0),(5.4,2.5,1.1),c,.38,par=e,seg=6); rb((-.25,0,1.95),(3.1,2.2,1.15),M("35586b",.1,.7),.34,par=e,seg=6); rb((-.25,0,2.5),(2.7,2.05,.24),c,.11,par=e); [rb((x,0,2.0),(.2,2.26,1.1),c,.06,par=e) for x in (-.3,)]
    for x in (-1.65,1.65):
        for y in (-1.15,1.15): cyl((x,y,.58),.58,.42,"2a2730",bev=.12,rot=(90,0,0),par=e); cyl((x,y*1.12,.58),.32,.3,"e9e4da",bev=.06,rot=(90,0,0),par=e)
    for y in (-.8,.8): rb((2.65,y,1.1),(.2,.5,.36),M("fff3c4",.2,.3,1.2),.08,par=e); rb((-2.65,y,1.1),(.2,.5,.3),"e2574c",.08,par=e)
    rb((2.68,0,.72),(.22,2.3,.28),"e9e4da",.1,par=e)
def lamp(p): cyl((p[0],p[1],3),.12,6,"37464f",bev=.02); cyl((p[0],p[1],.2),.32,.4,"37464f",bev=.08); rock((p[0],p[1],6.3),.45,M("ffe9bd",.3,.2,1.5),n=3); cyl((p[0],p[1],6.75),.5,.16,"37464f",.2,.03)

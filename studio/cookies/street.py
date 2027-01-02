# the main street: crisp, colourful, full of small things. Every building has dark edges, window shines, ledges, signs, roof boxes.
R=random.Random(8); NV="21384a"; CRM="f3ecdc"; GL="63c0d6"; GL2="8fdcea"; GOLD="eebb4d"; SOLID=[]      # SOLID: (x0,x1,y0,y1) things nobody may walk into
def solid(x0,x1,y0,y1): SOLID.append((x0,x1,y0,y1))
def shine(e,x,y,z,h=1.5): [rb((x+a,y,z+b),(.09,.03,l),"e9fbff",.01,(0,24,0),e) for a,b,l in ((-.12,0,h*.62),(.14,.08,h*.34))]
def pane(e,x,z,w,h,y=0,c=GL,fr=NV,bar=False,s=True):
    rb((x,y-.03,z),(w,.16,h),fr,.04,par=e); rb((x,y-.1,z),(w-.24,.08,h-.24),M(c,.22,.3),.02,par=e); rb((x,y-.13,z+h*.3),(w-.24,.05,h*.4-.24),M(GL2,.22,.3),.02,par=e)
    if bar: rb((x,y-.15,z),(.1,.08,h-.1),fr,.02,par=e); rb((x,y-.15,z),(w-.1,.08,.1),fr,.02,par=e)
    if s: shine(e,x-w*.2,y-.17,z-h*.05,min(1.6,h*.8))
def goods(e,x,z,w,h,seed,cs):      # a lit shop window with shelves of stuff
    q=random.Random(seed); rb((x,.0,z),(w,.2,h),NV,.04,par=e); rb((x,-.09,z),(w-.22,.06,h-.22),M("ffe9bd",.6,0,.35),.02,par=e)
    for k in range(3):
        y0=z-h/2+.3+k*(h-.4)/3; rb((x,-.28,y0),(w-.24,.42,.09),"fffaf0",.02,par=e); n=max(3,int((w-.3)/.48)); t=q.randrange(3)
        for i in range(n):
            a=x+(i-(n-1)/2)*(w-.55)/max(1,n-1); c=cs[(i+k)%len(cs)]
            if t==0: rb((a,-.3,y0+.32),(.34,.28,.52),c,.05,par=e); rb((a,-.45,y0+.32),(.22,.03,.18),"fffaf0",.02,par=e)
            elif t==1: ball((a,-.3,y0+.24),.2,c,par=e,n=16)
            else: cyl((a,-.3,y0+.28),.16,.46,c,.12,.04,par=e,n=16); cyl((a,-.3,y0+.54),.1,.08,"fffaf0",bev=.02,par=e,n=12)
    rb((x,-.52,z),(w-.2,.03,h-.2),M("bfeaf2",.05,.5),.01,par=e).hide_render=True; rb((x,-.5,z-h/2+.1),(w,.12,.2),NV,.03,par=e); rb((x,-.5,z+h/2-.1),(w,.12,.2),NV,.03,par=e); [rb((x+g*(w/2-.08),-.5,z),(.16,.12,h),NV,.03,par=e) for g in (-1,1)]
def door(e,x,z0,h,c="2f8f83",w=2.6):
    rb((x,-.05,z0+h/2),(w+.3,.3,h+.15),NV,.05,par=e)
    for g in (-1,1): rb((x+g*w/4,-.22,z0+h/2),(w/2-.06,.14,h-.1),c,.04,par=e); rb((x+g*w/4,-.3,z0+h*.62),(w/2-.42,.05,h*.5),M(GL2,.2,.3),.03,par=e); shine(e,x+g*w/4,-.34,z0+h*.62,1.2); rb((x+g*.2,-.42,z0+h*.45),(.12,.14,1.2),GOLD,.05,par=e); rb((x+g*w/4,-.3,z0+.45),(w/2-.4,.05,.4),"246e66",.03,par=e)
    rb((x,-.9,.06),(w+.2,1.3,.1),"8b5a3c",.03,par=e); text("WELCOME",(x,-.9,.12),.34,"f3ecdc",(0,0,0),e,.01,0)
def disc(e,x,y,z,r,c,t=None,t2=None,tc="f7f3e6"):
    cyl((x,y,z),r,.07,NV,bev=.02,rot=(90,0,0),par=e,n=48); cyl((x,y-.03,z),r*.94,.07,c,bev=.02,rot=(90,0,0),par=e,n=48)
    if t: text(t,(x,y-.09,z+(r*.28 if t2 else 0)),r*.5,tc,par=e,ex=.01,bev=.004)
    if t2: text(t2,(x,y-.09,z-r*.32),r*.62,"ffe9a0",par=e,ex=.01,bev=.004)
def icon(e,k,x,y,z,s=1):
    e=E((x,y,z),e,s=s)
    if k=="cookie": cookie(e,(0,0,0),(90,0,0),.7,seed=6)
    elif k=="bread": melt([((a*.34,0,.12-abs(a)*.08),.34,(1,.5,.9)) for a in (-1.4,-.5,.5,1.4)],M("dc9a52",.6,0),e,.04,4); [rb((a*.34,-.2,.2),(.07,.06,.34),"f6d9a6",.03,(0,25,0),e) for a in (-1,0,1)]
    elif k=="cut": [tube([(0,0,0),(g*.3,0,.45),(g*.38,0,.85)],.07,"cfd8de",e) for g in (-1,1)]; [tube([(g*-.32+.22*cos(i*pi/8),0,-.38+.22*sin(i*pi/8)) for i in range(17)],.065,"e2574c",e) for g in (-1,1)]
    elif k=="pad": melt([((g*.5,0,-.08),.34,(1,.5,1.05)) for g in (-1,1)]+[((0,0,.05),.4,(1.5,.42,.72))],M("39435c",.4,.2),e,.04,4); rb((-.48,-.2,.06),(.3,.08,.1),"fffaf0",.02,par=e); rb((-.48,-.2,.06),(.1,.08,.3),"fffaf0",.02,par=e); [cyl((.48+a,-.2,.06+b),.07,.08,c,bev=.02,rot=(90,0,0),par=e,n=16) for a,b,c in ((.13,0,"e2574c"),(-.13,0,"5d9fe0"),(0,.13,"7cc35a"),(0,-.13,"f4bf4f"))]
    elif k=="book": [rb((g*.34,0,0),(.66,.12,.9),"e2574c",.04,(0,0,g*-14),e) for g in (-1,1)]; [rb((g*.33,-.08,.02),(.56,.08,.76),"fffaf0",.03,(0,0,g*-14),e) for g in (-1,1)]; [rb((g*.33,-.14,.2-.16*i),(.38,.02,.05),"9aa6b0",.01,(0,0,g*-14),e) for g in (-1,1) for i in range(3)]
    elif k=="note": [ball((x_,0,-.4),.2,"fffaf0",(1.15,.5,.85),e) for x_ in (-.3,.42)]; [rb((x_+.17,0,.1),(.09,.1,.95),"fffaf0",.03,par=e) for x_ in (-.3,.42)]; rb((.23,0,.58),(.8,.1,.2),"fffaf0",.04,(0,-8,0),e)
    elif k=="flower": [ball((.34*cos(a),0,.34*sin(a)),.24,"ff9eb5",(1,.45,1),e,20) for a in [i*pi/3 for i in range(6)]]; ball((0,-.1,0),.2,"ffd35a",(1,.6,1),e,20)
    elif k=="pizza": rb((0,0,.42),(1.1,.16,.2),"c98a46",.08,par=e); me=bpy.data.meshes.new("z"); me.from_pydata([(-.5,-.06,.38),(.5,-.06,.38),(0,-.06,-.6),(-.5,.06,.38),(.5,.06,.38),(0,.06,-.6)],[],[(0,2,1),(3,4,5),(0,3,5,2),(1,2,5,4)]); obj(me,"ffd05a",e,smooth=False); [cyl((a,-.08,b),.11,.06,"d9483b",bev=.02,rot=(90,0,0),par=e,n=18) for a,b in ((-.2,.2),(.2,.15),(0,-.16))]
    elif k=="mail": rb((0,0,0),(1.1,.12,.76),"fffaf0",.05,par=e); [rb((g*.26,-.08,.12),(.66,.04,.07),"e2574c",.02,(0,g*34,0),e) for g in (-1,1)]
    elif k=="duck": ball((0,0,-.12),.4,"ffd23f",(1.2,.6,.8),e); ball((.28,0,.3),.27,"ffd23f",(1,.8,1),e); rb((.58,0,.27),(.24,.2,.1),"f08a3c",.04,par=e); ball((.36,-.2,.38),.045,"1d1a22",par=e,n=12)
    elif k=="tooth": melt([((-.2,0,.15),.3,(1,.6,1)),((.2,0,.15),.3,(1,.6,1)),((-.24,0,-.3),.15,(1,.7,1.8)),((.24,0,-.3),.15,(1,.7,1.8))],M("fffaf0",.3,.3),e,.04,4)
def flowers(e,x,y,z,w,seed=0): q=random.Random(seed); rb((x,y,z),(w,.42,.34),"8b5a3c",.05,par=e); n=int(w/.2); [ball((x+(i-(n-1)/2)*w/n,y+q.uniform(-.1,.1),z+.24+q.uniform(0,.1)),.15,"4fa84f",par=e,n=10) for i in range(n)]; [ball((x+(i-(n-1)/2)*w/n,y-.1+q.uniform(-.08,.05),z+.36+q.uniform(0,.1)),.085,q.choice(("ff7f9a","ffd35a","fffaf0","e2574c","b48be0")),par=e,n=10) for i in range(n)]
def aw_(e,w,c,z=5.72,d=1.75,c2="fffaf0"):
    n=max(5,int(w/.95)|1); s=w/n
    for i in range(n): k=c if i%2==0 else c2; x=(i-(n-1)/2)*s; rb((x,-d/2-.1,z),(s,d+.2,.14),k,.03,(15,0,0),e); rb((x,-d-.08,z-.38),(s,.12,.34),k,.03,par=e); cyl((x,-d-.075,z-.53),s/2,.12,k,bev=.03,rot=(90,0,0),par=e,n=24)
    rb((0,-.1,z+.42),(w+.1,.3,.16),NV,.04,par=e)
def shop(x,y,r,w,h,c,sign,ic,sc_,aw,cs,trim=NV,floors=2,seed=0,d=10,tc="f7f3e6",brick=None):
    e=E((x,y,0),None,(0,0,r)); q=random.Random(seed*7+3); H0=7.9; rb((0,d/2,h/2),(w,d,h),c,.08,par=e); rb((0,d/2-.02,.28),(w+.16,d+.1,.56),NV,.05,par=e); (solid(x-w/2,x+w/2,y,y+d) if r==0 else solid(x-w/2,x+w/2,y-d,y) if r==180 else None)
    for g in (-1,1): rb((g*(w/2-.22),-.12,H0/2),(.5,.4,H0),trim if trim!=NV else CRM,.06,par=e); rb((g*(w/2-.22),-.14,.5),(.62,.5,1.0),NV,.06,par=e)
    # ground floor: windows with things in them, a door, a round sticker
    n=4 if w>12.5 else 3; pw=(w-1.4)/n; dk=q.randrange(1,n-1) if n>2 else 1
    for i in range(n):
        px=(i-(n-1)/2)*pw
        if i==dk: door(e,px,.3,4.5,sc_ if sc_ not in("fffaf0",) else "2f8f83",min(2.7,pw-.3)); rb((px,-.1,5.0),(pw-.1,.2,.42),NV,.04,par=e)
        elif (i+seed)%2==0: goods(e,px,2.85,pw-.16,4.5,seed*5+i,cs)
        else: pane(e,px,2.85,pw-.16,4.5); disc(e,px,-.2,2.7,min(.95,pw*.32),NV if seed%2 else sc_ if sc_!="fffaf0" else "e2574c","OPEN","24/7" if seed%3==0 else "9-5")
    rb((0,-.28,5.32),(w-.9,.12,.1),M("fffbe8",.5,0,2.2),.03,par=e); rb((0,-.3,5.85),(w+.1,.75,.3),GOLD if trim==NV else trim,.06,par=e)
    # big sign
    rb((0,-.28,7.05),(w*.86,.34,1.95),NV,.1,par=e); rb((0,-.42,7.05),(w*.86-.26,.2,1.69),sc_,.07,par=e); L=len(sign)*.98*.86; ts=min(1.25,(w*.86-3.0)/(len(sign)*.78)); text(sign,(.75,-.58,7.02),ts,tc,par=e,ex=.07,bev=.015); icon(e,ic,-(len(sign)*ts*.39+.25),-.62,7.05,.95)
    if aw: aw_(e,w-.5,aw)
    [(cyl((a,-.95,8.35),.07,.5,NV,bev=.02,par=e,n=12),rb((a,-.7,8.55),(.1,.6,.1),NV,.03,par=e),cyl((a,-1.0,8.1),.28,.2,NV,.12,.03,par=e,n=20),ball((a,-1.0,8.0),.13,M("fff3c4",.4,0,3),par=e,n=12)) for a in (-w*.28,0,w*.28)]
    # upper floors
    f=floors-1; rb((0,-.12,8.45),(w+.2,.36,.22),CRM,.05,par=e)
    for k in range(f):
        fh=(h-9.0)/f; z=9.0+fh*(k+.5)-.1; m=3 if w>12.5 else 2
        for i in range(m):
            px=(i-(m-1)/2)*(w-1.6)/m; ww=min(2.5,(w-1.6)/m-.7); wh=min(2.5,fh-1.0); pane(e,px,z,ww,wh,-.06,bar=True); rb((px,-.26,z-wh/2-.1),(ww+.4,.5,.16),CRM,.04,par=e); rb((px,-.16,z+wh/2+.14),(ww+.3,.3,.2),trim if trim!=NV else CRM,.05,par=e)
            if q.random()<.55: flowers(e,px,-.52,z-wh/2+.08,ww*.9,seed+i+k)
        for _ in range(9): bx,bz=q.uniform(-w/2+.8,w/2-.8),z+q.uniform(-fh/2+.2,fh/2-.2); (rb((bx,-.03,bz),(.55,.1,.2),brick or c,.03,par=e),rb((bx+.62*q.choice((-1,1))*.5,-.03,bz+.26),(.55,.1,.2),brick or c,.03,par=e))
        k and rb((0,-.08,9.0+fh*k-.1),(w+.1,.24,.16),CRM,.04,par=e)
    [rb((g*(w/2-.2),-.08,(h+8.4)/2),(.42,.3,h-8.4),CRM,.05,par=e) for g in (-1,1)]; tube([(w/2-.62,-.14,h),(w/2-.62,-.14,8.6)],.09,NV,e)
    # roof
    rb((0,d/2,h+.1),(w+.5,d+.5,.36),CRM,.08,par=e); rb((0,d/2,h+.42),(w+.7,d+.7,.36),NV,.09,par=e)
    for i in range(3): a=(i-1)*w*.3+q.uniform(-.5,.5); k=q.randrange(3); (lambda:(rb((a,2.6,h+1.1),(1.7,1.5,1.1),"c9d2d8",.08,par=e),cyl((a,2.6,h+1.72),.5,.16,NV,bev=.04,par=e,n=24),[rb((a,1.82,h+.85+.2*j),(1.3,.05,.07),NV,.01,par=e) for j in range(4)]),lambda:(cyl((a,2.8,h+1.5),.34,1.9,"b9553f",bev=.05,par=e,n=20),cyl((a,2.8,h+2.45),.42,.24,NV,bev=.05,par=e,n=20)),lambda:(cyl((a,3.2,h+1.9),.95,1.7,"a8744a",bev=.05,par=e,n=28),cyl((a,3.2,h+3.0),1.05,.7,NV,.12,.05,par=e,n=28),[rb((a+u,3.2+v,h+.7),(.12,.12,1.0),NV,.02,par=e) for u in (-.6,.6) for v in (-.6,.6)],[cyl((a,3.2,h+1.4+.5*j),.98,.08,NV,bev=.02,par=e,n=28) for j in range(3)]))[k]()
    return e
def tower(x,y,w,d,h,c,r=0,seed=0):
    e=E((x,y,0),None,(0,0,r)); q=random.Random(seed); rb((0,d/2,h/2),(w,d,h),c,.1,par=e); rb((0,d/2,h+.15),(w+.6,d+.6,.5),"dfe3e2",.1,par=e); rb((w*.15,d/2,h+.75),(w*.42,d*.4,.8),"9fb0ba",.1,par=e); rb((0,d/2,.5),(w+.2,d+.2,1),NV,.08,par=e)
    if q.random()<.4: cyl((-w*.28,d/2,h+1.9),.08,3.4,NV,bev=.02,par=e,n=10); ball((-w*.28,d/2,h+3.6),.2,"e2574c",par=e,n=10)
    n=int((h-3)/2.7)
    for k in range(n):
        z=3.1+k*2.7
        for sx,sy,rt,l in ((0,0,0,w),(-w/2,d/2,-90,d),(w/2,d/2,90,d)):
            s=E((sx,sy,z),e,(0,0,rt)); rb((0,-.06,0),(l*.78,.2,1.35),NV,.05,par=s); m=3; [rb(((i-1)*l*.25,-.17,0),(l*.25-.16,.08,1.05),M(GL if (i+k)%4 else "ffe6a6",.22,.3),.03,par=s) for i in range(m)]; rb((0,-.12,-.82),(l*.84,.3,.12),"dfe3e2",.03,par=s)
def tree(p,s=1,c=0,pot=False):
    e=E(p,None,(0,0,p[0]*37%360),s); G=(("3fae5c","8ed044","63bf4a"),("2f9e62","6cc653","4db25a"),("f08fae","ffbccb","e57a9c"))[c]; cyl((0,0,1.5),.3,3.0,"8a5234",.22,.05,par=e,n=14); [cyl((g*.35,0,2.7),.14,1.5,"8a5234",.1,.03,24,(0,g*32,0),e) for g in (-1,1)]
    for i,(x,y,z,r,k) in enumerate(((0,0,4.5,1.45,0),(1.15,.3,3.7,1.15,1),(-1.15,-.2,3.8,1.2,0),(.2,-1.0,3.6,1.1,1),(-.3,1.0,3.8,1.1,2),(.3,.2,5.4,1.0,1),(-.7,-.5,4.9,.8,2))): rock((x,y,z),r,M(G[k],.6,0),par=e,n=2,).data.polygons.foreach_set("use_smooth",[False]*320)
    if pot: rb((0,0,.15),(2.3,2.3,.5),CRM,.08,par=e); rb((0,0,.3),(1.9,1.9,.3),"6b4630",.05,par=e); [ball((.75*cos(a),.75*sin(a),.5),.24,"4fa84f",par=e,n=10) for a in [i*pi/3 for i in range(6)]]; solid(p[0]-1.15*s,p[0]+1.15*s,p[1]-1.15*s,p[1]+1.15*s)
def lamp2(x,y): cyl((x,y,.3),.34,.6,NV,bev=.08,n=20); cyl((x,y,3.4),.11,6.2,NV,bev=.02,n=12); rb((x,y-.55,6.5),(.14,1.3,.14),NV,.04); rb((x,y-1.1,6.36),(.55,.9,.22),NV,.07); rb((x,y-1.1,6.23),(.42,.74,.08),M("fff3c4",.4,0,2.5),.02); rb((x+.5,y,4.7),(.8,.07,1.5),"e2574c",.03); cookie(None,(x+.5,y-.06,4.75),(90,0,0),.3,seed=3); solid(x-.3,x+.3,y-.3,y+.3)
def bollard(x,y): cyl((x,y,.75),.17,1.1,NV,bev=.06,n=16); [cyl((x,y,z),.18,.12,GOLD,bev=.02,n=16) for z in (.75,1.05)]; solid(x-.18,x+.18,y-.18,y+.18)
def bench(x,y,r=0): e=E((x,y,.3),None,(0,0,r)); [rb((0,-.35+.3*i,.85),(3.2,.24,.12),"c98a4f",.04,par=e) for i in range(3)]; [rb((0,.48,1.25+.34*i),(3.2,.12,.26),"c98a4f",.04,(-10,0,0),e) for i in range(3)]; [rb((g*1.35,0,.42),(.16,1.0,.84),NV,.04,par=e) for g in (-1,1)]; solid(x-1.7,x+1.7,y-.7,y+.7)
def bin_(x,y,c="3f9a64"): cyl((x,y,.95),.5,1.3,c,.56,.08,n=24); cyl((x,y,1.68),.62,.2,NV,bev=.06,n=24); cyl((x,y,.9),.57,.12,CRM,bev=.02,n=24); solid(x-.6,x+.6,y-.6,y+.6)
def hydrant(x,y): cyl((x,y,.8),.27,1.0,"e2574c",bev=.05,n=18); ball((x,y,1.3),.29,"e2574c",n=16); cyl((x,y,1.62),.1,.16,GOLD,bev=.03,n=12); [cyl((x+g*.3,y,.95),.14,.2,GOLD,bev=.03,rot=(0,90,0),n=12) for g in (-1,1)]; cyl((x,y,.4),.38,.16,"c2443a",bev=.04,n=18); solid(x-.4,x+.4,y-.4,y+.4)
def post(x,y): rb((x,y,1.5),(1.1,.9,1.7),"3f78c9",.14); cyl((x,y,2.35),.45,1.1,"3f78c9",bev=.05,rot=(90,0,0),n=24).scale=(1.2,.9,.8); [rb((x+g*.4,y,.45),(.14,.6,.5),NV,.03) for g in (-1,1)]; rb((x,y-.47,2.0),(.7,.06,.14),NV,.02); rb((x,y-.47,1.45),(.55,.04,.38),"fffaf0",.03); solid(x-.6,x+.6,y-.5,y+.5)
def car(p,c,r=0,s=1.5,solid_=True):
    e=E(p,None,(0,0,r),s); rb((0,0,.98),(5.3,2.4,.95),c,.3,par=e,seg=5); rb((0,0,.58),(5.1,2.44,.3),NV,.1,par=e); rb((-.3,0,1.85),(3.0,2.1,1.1),NV,.3,par=e,seg=5); rb((-.3,0,2.4),(2.55,1.95,.22),c,.1,par=e)
    for g in (-1,1): rb((-.95,g*1.03,1.88),(1.1,.08,.66),M(GL,.2,.3),.08,par=e); rb((.35,g*1.03,1.88),(1.1,.08,.66),M(GL,.2,.3),.08,par=e); rb((-.3,g*1.06,1.85),(.16,.08,1.0),c,.03,par=e); rb((-.3,g*1.21,1.25),(.34,.05,.1),NV,.02,par=e); rb((.95,g*1.2,1.62),(.2,.34,.24),c,.06,par=e); [rb((-.95+1.3*i+.1,g*1.08,1.9),(.06,.03,.5),"e9fbff",.01,(0,24,0),e) for i in range(2)]
    rb((1.13,0,1.88),(.1,1.7,.7),M(GL,.2,.3),.05,(0,-12,0),e); rb((-1.76,0,1.88),(.1,1.7,.6),M(GL,.2,.3),.05,(0,8,0),e)
    for x in (-1.6,1.6):
        for y in (-1.08,1.08): cyl((x,y,.56),.56,.4,"262b33",bev=.1,rot=(90,0,0),par=e,n=28); cyl((x,y*1.13,.56),.32,.2,"dfe3e2",bev=.04,rot=(90,0,0),par=e,n=20); cyl((x,y*1.2,.56),.12,.1,c,bev=.02,rot=(90,0,0),par=e,n=12)
    for y in (-.78,.78): rb((2.6,y,1.12),(.14,.5,.3),M("fff3c4",.3,.2,1),.06,par=e); rb((-2.6,y,1.12),(.14,.5,.26),M("e2574c",.3,.2,.3),.06,par=e)
    rb((2.62,0,.66),(.2,2.2,.24),"dfe3e2",.07,par=e); rb((-2.62,0,.66),(.2,2.2,.24),"dfe3e2",.07,par=e); rb((2.66,0,.98),(.06,.7,.16),NV,.02,par=e); rb((-2.7,0,.86),(.06,.7,.24),"fffaf0",.02,par=e)
    if solid_: solid(p[0]-2.8*s,p[0]+2.8*s,p[1]-1.3*s,p[1]+1.3*s)
    return e
def bunting(a,b,sag=1.1,n=15): 
    pt=lambda u:V(a).lerp(V(b),u)-V((0,0,sag*4*u*(1-u))); tube([pt(i/20) for i in range(21)],.03,"f3ecdc")
    for i in range(n):
        u=(i+.5)/n; p=pt(u); me=bpy.data.meshes.new("f"); me.from_pydata([(-.3,0,0),(.3,0,0),(0,0,-.66),(-.3,.04,0),(.3,.04,0),(0,.04,-.66)],[],[(0,2,1),(3,4,5),(0,3,5,2),(1,2,5,4),(0,1,4,3)]); dv=V(b)-V(a); obj(me,("e2574c","f4bf4f","5d9fe0","7cc35a","b48be0","fffaf0")[i%6],None,p,(0,0,math.degrees(math.atan2(dv.y,dv.x))),smooth=False)
# ---- ground
SW="dcd9cf"; rb((0,60,-.5),(700,500,1),M("9bd06f",.8,0),.01); rb((0,-4,.02),(260,11.4,.1),M("7690a0",.8,0),.02)
for y,yy in ((1.55,7),(-9.55,-13.2)): rb((0,y,.19),(260,.5,.42),"f4f1e8",.07)
rb((0,7.1,.15),(260,10.9,.36),SW,.04); rb((0,-13.35,.15),(260,7.3,.36),SW,.04)
[rb((x*3.1,7.1,.335),(.05,10.6,.012),"bcb8ac",0) for x in range(-20,21)]; [rb((0,y,.335),(130,.05,.012),"bcb8ac",0) for y in (4.2,6.9,9.6)]; [rb((x*3.1,-13.35,.335),(.05,7,.012),"bcb8ac",0) for x in range(-20,21)]; rb((0,-13.2,.335),(130,.05,.012),"bcb8ac",0)
[rb((x*4.4,-4,.075),(2.5,.2,.02),"f4d98a",.005) for x in range(-22,23)]; [rb((0,y,.075),(130,.12,.02),"e9edf0",.005) for y in (1.0,-9.0)]; [rb((-9.6+i*1.25,-4,.08),(.72,9.4,.02),"f4f1e8",.005) for i in range(5)]
[cyl((x,y,.08),.55,.03,"5d7686",bev=.01,n=28) for x,y in ((5.5,-5.5),(-22,-2),(27,-6))]; [rb((x,y,.34),(R.uniform(.5,.9),.05,.01),"b0ac9f",0,(0,0,R.uniform(0,180))) for x,y in [(R.uniform(-40,40),R.choice((R.uniform(2.5,11),R.uniform(-16,-10.5)))) for _ in range(40)]]; [rb((R.uniform(-45,45),R.uniform(-9,1),.076),(R.uniform(.5,1.4),.05,.01),"66808f",0,(0,0,R.uniform(0,180))) for _ in range(36)]
# ---- shops (front row faces us at y=12.5, the row across the road at y=-16.9)
CS=(("e2574c","f4bf4f","5d9fe0","7cc35a"),("d99a52","f6d9a6","b9713a","fffaf0"),("b48be0","ff9eb5","63c0d6","ffd35a"),("3f78c9","e2574c","fffaf0","f4bf4f"))
FR=[(0,15,15.5,"f7d99a","BAKERY","bread","b5533c","e2574c",CS[1],2),(-15.2,13.6,18,"6fb9c4","BARBER","cut","fffaf0",None,CS[3],3),(15,13.4,19,"8d84cf","GAMES","pad","2b2f58","f4bf4f",CS[2],3),(29,13,15,"ec9478","PIZZA","pizza","2f8f5f","2f8f5f",CS[0],2),(-29,12.6,15.5,"7cb56a","FLOWERS","flower","3a7a52","ff9eb5",CS[2],2),(43,13.6,18,"7fabe0","TOYS","duck","e2574c","f4bf4f",CS[0],3),(-43,14,18.5,"e58079","MUSIC","note","2b2f58",None,CS[3],3)]
for i,(x,w,h,c,t,ic,s_,a,cs,f) in enumerate(FR): shop(x,12.5,0,w,h,c,t,ic,s_,a,cs,floors=f,seed=i,tc=NV if s_=="fffaf0" else "f7f3e6")
BK=[(0,14.6,18,"a394dc","BOOKS","book","2b2f58","63c0d6",CS[3],3),(-15,13.8,15.5,"e8975a","POST","mail","3f78c9","3f78c9",CS[0],2),(15,13.8,15.5,"5fb59a","CAKES","bread","b5533c","e2574c",CS[1],2),(29,12.6,18.5,"e27d92","DENTIST","tooth","3f9aa8",None,CS[2],3),(-29,12.6,18,"7fabe0","TOYS","duck","e2574c","f4bf4f",CS[0],3),(43,13.6,15.5,"f0c560","FLOWERS","flower","3a7a52","7cc35a",CS[2],2),(-43,13.6,15.5,"c9605a","PIZZA","pizza","2f8f5f",None,CS[0],2)]
for i,(x,w,h,c,t,ic,s_,a,cs,f) in enumerate(BK): shop(x,-16.9,180,w,h,c,t,ic,s_,a,cs,floors=f,seed=i+11)
# both ends of the road are closed by buildings, so there is never an empty hole
for g in (-1,1): [shop(g*58,y,(-90 if g>0 else 90),w,h,c,t,ic,s_,a,CS[(k+1)%4],floors=f,seed=30+k+g) for k,(y,w,h,c,t,ic,s_,a,f) in enumerate(((-4,14,19,"e8b04f","CINEMA","note","b5533c","e2574c",3),(11,13,16,"5fa8a0","CAFE","bread","2b2f58","f4bf4f",2),(-19,13,17,"d9788a","TOYS","duck","3f78c9",None,2)))]
# ---- street things
for x,c in ((-22.5,0),(22,1),(36,0),(-36,1)): tree((x,3.3,.3),1.05,c,True)
for x,c in ((-22,1),(-8,0),(8,2),(22,0),(36,1),(-36,0)): tree((x,-10.9,.3),.95,c,True)
for x in (-14.2,14.2,29,-29): lamp2(x,2.5)
for x in (-16.5,-15,16.5,18,31,-31.5): bollard(x,2.3)
for x in (-11.5,11.5,18,-18,28): bollard(x,-10)
bench(-16,10.9); bench(25.5,10.9); bench(-15,-15.6,180); bench(15,-15.6,180); bin_(-21,11.4); bin_(21,11.4,"3f78c9"); bin_(4.3,-15.6); hydrant(18,3.2); hydrant(-26,3); post(-19.4,3.2); post(-11,-15.5)
bunting((-22,12,9.4),(-7.6,-16.6,9.6)); bunting((7.8,12,9.5),(7.4,-16.6,9.6)); bunting((22,12,9.4),(22,-16.6,9.6)); bunting((-7.4,12.1,8.9),(7.4,12.1,8.9),.5,19)
for x,y,c,r in ((-26,-7.9,"e2574c",0),(-40,-7.9,"f4bf4f",0),(30,-7.9,"5d9fe0",0),(42,-7.9,"7cc35a",180),(-15,-7.9,"fffaf0",0)): car((x,y,.05),c,r,1.35)
CL=melt([((a,0,h),r_,(1.15,.8,.92)) for a,h,r_ in ((-2.4,.0,.42),(-1.7,.12,.62),(-.8,.3,.85),(.2,.45,1.0),(1.2,.25,.8),(2.0,.05,.58),(2.6,-.05,.38))],M("f4f5f3",.95,0,.35),E((0,0,-600)),.09,6)
def cloud(x,y,z,s,seed): o=CL.copy(); sc.collection.objects.link(o); o.parent=E((x,y,z),None,(0,0,0 if abs(y)>100 else 90),s); o.scale=(1+.2*(seed%3),1,1-.1*(seed%2))
for i,(x,y,z,s) in enumerate(((-70,150,82,8),(-20,170,96,9),(36,150,84,9),(84,170,98,8),(-118,170,92,9),(125,150,84,8),(-60,-150,80,8),(0,-160,92,9),(62,-150,82,8),(150,0,84,9),(160,-50,94,8),(150,60,92,8),(-150,0,84,9),(-155,50,92,8))): cloud(x,y,z,s,i)
# ---- the city behind (last: thousands of pieces)
TC=("e9c98a","6f93b5","d98a7a","5f7f86","c9a4b8","8fb59a","e6b07a","7a86b8","b9605a")
TW=[pack(lambda:tower(0,0,(9.5,8.2,10)[i%3],(8,9,7.5)[i%3],20+(i*17%19)*2.1,TC[i%9],0,i)) for i in range(18)]; TH=[20+(i*17%19)*2.1 for i in range(18)]
def put(x,y,r,lo,hi): L=[i for i in range(18) if lo<=TH[i]<=hi]; o=obj(TW[R.choice(L)],None,None,(x,y,0),(0,0,r),smooth=False)
for row,(y,h0,h1) in enumerate(((28,20,32),(41,26,44),(57,30,52),(77,36,64))):
    for i in range(-5-row,6+row): put(i*12.5+(row%2)*6+R.uniform(-1,1),y+R.uniform(-1,1),0,h0,h1)
for row,(y,h0,h1) in enumerate(((-38,20,32),(-52,26,46),(-70,36,64))):
    for i in range(-5-row,6+row): put(i*12.5+(row%2)*6+R.uniform(-1,1),y+R.uniform(-1,1),180,h0,h1)
for g in (-1,1):
    for k in range(3):
        for j in range(5): put(g*(76+k*14),-34+j*15+k*5,g*-90,20,36+k*12)

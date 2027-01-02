# more places for the cookie story (needs street.py's helpers and kitchen.py loaded first). Everyone stands at y~2, camera at y<-5, back wall y=7
GLOW=lambda c,g=1.6:M(c,.4,0,g)
def room(wall,a,b,trim=CR,w=24,h=10.4,strip=None,ceil=CR):
    rb((0,0,-.2),(w,20,.4),b,.02); n=int(w/2); [rb((x*2-n+1,y*2-9,.01),(1.95,1.95,.06),a if (x+y)%2 else b,.03) for x in range(n) for y in range(9)]
    rb((0,7.3,h/2),(w,.5,h+.6),wall,.02); [rb((g*(w/2-.4),0,h/2),(.5,15,h+.6),wall,.02) for g in (-1,1)]; rb((0,0,h),(w,15,.4),ceil,.02); rb((0,6.98,.35),(w-1,.2,.7),trim,.05); rb((0,6.95,h-.6),(w-1,.3,.45),trim,.08); rb((0,6.96,h-.92),(w-1,.18,.12),GOLD,.03)
    if strip: rb((0,7.0,1.9),(w-1,.14,2.7),strip,.03); rb((0,6.93,3.3),(w-1,.2,.14),GOLD,.03)
def lamp_(x,y,c,z=7.9): cyl((x,y,z+1.3),.035,2.3,NV,bev=.005); cyl((x,y,z),.85,.6,c,.28,.06); ball((x,y,z-.3),.26,GLOW("ffe9b0",2.2),n=18)
def sign_(x,y,z,w,h,c,t_,s=None,tc="fffaf0",fr=NV,dx=0): rb((x,y,z),(w,.3,h),fr,.1); rb((x,y-.12,z),(w-.22,.2,h-.22),c,.07); text(t_,(x+dx,y-.27,z),s or h*.55,tc,ex=.07,bev=.02)
def board(x,z,w,h,title,lines): # chalk board menu
    rb((x,6.95,z),(w,.16,h),WD,.06); rb((x,6.86,z),(w-.28,.1,h-.28),"27403f",.03); text(title,(x,6.79,z+h*.5-.75),.42,"ffe08a",ex=.01,bev=.004); n=len(lines)
    for i,(l,p) in enumerate(lines): q=z+h*.5-1.3-i*.55; text(l,(x-w*.5+.35,6.79,q),.29,"f6f1e4",ex=.008,bev=.003,align="LEFT"); text(p,(x+w*.5-.35,6.79,q),.29,"9fe0b0",ex=.008,bev=.003,align="RIGHT")
def clock_(x,z,hh,mm,r=.8,y=6.95,c=NV):
    cyl((x,y,z),r,.2,c,bev=.06,rot=(90,0,0)); cyl((x,y-.09,z),r*.85,.14,"fffaf0",bev=.03,rot=(90,0,0)); [rb((x+r*.68*sin(i*pi/6),y-.18,z+r*.68*cos(i*pi/6)),(.05,.03,.12),NV if i%3 else CO,.01,(0,i*30,0)) for i in range(12)]
    a=E((x,y-.2,z),None,(0,mm*6,0)); rb((0,0,r*.25),(.06,.04,r*.6),NV,.015,par=a); b=E((x,y-.22,z),None,(0,hh*30+mm/2,0)); rb((0,0,r*.16),(.08,.04,r*.42),CO,.015,par=b); cyl((x,y-.25,z),.06,.05,GOLD,bev=.01,rot=(90,0,0),n=14); return a,b
def cmesh(): 
    global CKS
    if "CKS" not in globals(): CKS=[pack(lambda:cookie(None,(0,0,0),seed=i,dough=d,chip=c)) for i,(d,c) in enumerate((("d99a52","4a2a1c"),("dfa45c","4a2a1c"),("8a5636","fff3df"),("f0c98c","e2574c")))]
    return CKS
def spin(o): o.rotation_mode="ZYX"; return o      # turn the cookie round itself first, then tip it
def cks(x0,x1,y,z,n,k=0,s=.3,tilt=18,rows=1): [spin(obj(cmesh()[k%4],None,None,(x0+(x1-x0)*(i+.5)/n,y+j*.42,z+j*.14),(tilt,0,i*53),s)) for i in range(n) for j in range(rows)]
def rack(x,z0,w,rows,step,c,things,y=6.45,d=1.0,back=None):      # wall shelf packed with tidy rows; things(row,i,x,z)
    H_=rows*step+.3; rb((x,y+.42,z0+H_/2),(w,.2,H_),back or c,.03); [rb((x+g*w/2,y,z0+H_/2),(.2,d,H_),c,.05) for g in (-1,1)]; rb((x,y,z0+H_),(w+.2,d+.1,.22),c,.06)
    for r in range(rows): z=z0+.1+r*step; rb((x,y,z),(w,d,.16),c,.04); rb((x,y-d/2,z),(w,.05,.2),"fffaf0",.02); n=int((w-.3)/.86); [(things(r,i,x-w/2+(w)*(i+.5)/n,z+.08),rb((x-w/2+w*(i+.5)/n,y-d/2-.03,z),(.3,.02,.1),NV,.01)) for i in range(n)]
def box_(x,y,z,c,c2,h=.95,w=.66,ic=0):
    rb((x,y,z+h/2),(w,.34,h),c,.04); rb((x,y-.18,z+h*.8),(w*.84,.03,h*.2),c2,.02)
    if ic==0: ball((x,y-.18,z+h*.38),h*.2,c2,(1,.12,1),n=14)
    elif ic==1: rb((x,y-.19,z+h*.38),(h*.34,.03,h*.34),c2,.02,(0,45,0))
    elif ic==2: [rb((x,y-.19,z+h*.38),s_,c2,.02) for s_ in ((h*.42,.03,h*.14),(h*.14,.03,h*.42))]
    else: cyl((x,y-.18,z+h*.38),h*.2,.04,c2,bev=.01,rot=(90,0,0),n=3)
# ------------------------------------------------ 1. the game store: the dream setup on its stage
PU="6a5acd"; PUD="3b3578"; PUL="a99cf0"; CY="4fd6e8"; PKN="ff7ac0"
def gamestore():
    room("8478dc","9a8fe6","857ad6","4b44a0",strip="5b52b4",ceil="4b44a0"); cs=(("e2574c","ffe08a"),("3f78c9","c9f0ff"),("3f9a64","fff3c4"),("f4a04a","fffaf0"),("8d84cf","ffd0e6"),("22344e","4fd6e8"))
    for g in (-1,1): rack(g*7.6,.7,6.0,4,1.42,PUD,lambda r,i,x,z:box_(x,6.3,z,*cs[(r*2+(g>0)+i//2)%6],ic=(r+i//2)%4),back="2b2760"); sign_(g*7.6,6.7,7.15,4.6,.95,(CO if g<0 else BL),"NEW" if g<0 else "GAMES",.55)
    sign_(0,6.9,8.3,6.2,1.5,PUD,"DREAM SETUP",.72,"ffe08a",GOLD); [ball((x,6.72,z),.1,GLOW("fff0b0",3),n=10) for x in [i*.62-3.1 for i in range(11)] for z in (7.5,9.1)]
    [rb((g*3.9,6.85,4.2),(.14,.14,6.0),GLOW(c,2.2),.05) for g,c in ((-1,CY),(1,PKN))]
    cyl((0,3.9,.25),4.3,.5,PUD,bev=.1,n=64); cyl((0,3.9,.5),4.05,.14,PUL,bev=.05,n=64); [ball((4.22*cos(a),3.9+4.22*sin(a),.27),.09,GLOW(CY if i%2 else PKN,2.5),n=10) for i,a in enumerate([j*pi/16 for j in range(32)])]
    for x,c,c2 in ((-1.9,CY,"2d63c8"),(0,GOLD,"ef7d6a"),(1.9,PKN,"5d4fd0")): rb((x,6.95,6.2),(1.5,.12,1.9),c,.05); rb((x,6.88,6.2),(1.34,.08,1.74),c2,.04); ball((x,6.84,6.35),.4,c,(1,.1,1),n=20); rb((x,6.83,5.6),(.9,.03,.14),"fffaf0",.02)
    setup_(0,4.3,.56); [lamp_(x,1.0,PKN if x<0 else CY) for x in (-6,6)]
    e=E((0,-.9,0),None,(0,0,0)); cyl((0,0,.6),.07,1.1,NV,bev=.02,par=e); cyl((0,0,.07),.5,.14,NV,bev=.04,par=e); rb((0,-.06,1.6),(2.3,.16,1.1),GOLD,.08,par=e); rb((0,-.15,1.6),(2.1,.08,.9),"fffaf0",.05,par=e); text("$3,000",(0,-.21,1.6),.55,"e2574c",par=e,ex=.03,bev=.01)
def setup_(x,y,z):      # three screens, glowing keys, spaceship chair
    e=E((x,y,z)); rb((0,0,1.95),(6.2,1.7,.2),"2b2f4a",.06,par=e); [rb((g*2.8,0,.95),(.22,1.4,1.9),PUD,.05,par=e) for g in (-1,1)]; rb((0,-.86,1.95),(6.1,.05,.08),GLOW(CY,2),.02,par=e)
    for a,r,c,c2 in ((-2.0,20,"5d4fd0","ff9ad5"),(0,0,"2d63c8","7fe3ff"),(2.0,-20,"5d4fd0","ff9ad5")):
        m=E((a,.25-abs(a)*.1,3.15),e,(0,0,r)); rb((0,0,0),(2.05,.14,1.35),"1d2136",.07,par=m); rb((0,-.08,.02),(1.88,.04,1.17),GLOW(c,.9),.03,par=m); rb((0,.1,-.85),(.16,.1,.6),"1d2136",.03,par=m); rb((0,0,-1.08),(.8,.5,.06),"1d2136",.02,par=m)
        if a: [rb((-.55+i*.38,-.115,-.1+.12*i),(.13,.02,.8),GLOW(c2,1.3),.01,(0,24,0),m) for i in range(3)]
        else: rb((0,-.115,-.42),(1.86,.02,.28),GLOW("7ddb6a",1),.01,par=m); ball((-.3,-.12,-.1),.15,GLOW("ffd24d",1.6),(1,.1,1),m,14); [rb((.25+i*.28,-.12,-.2+.16*i),(.24,.02,.1),GLOW("fffaf0",1.2),.01,par=m) for i in range(3)]
    rb((0,-.45,2.09),(2.1,.62,.1),"1d2136",.04,par=e); [rb((-.9+i*.2,-.63+j*.18,2.16),(.16,.14,.06),GLOW((PKN,CY,"ffe08a","8ef0a0")[(i+j)%4],1.5),.02,par=e) for i in range(10) for j in range(3)]; ball((1.45,-.45,2.13),.16,"1d2136",(1,1.5,.6),e,16); rb((1.45,-.55,2.22),(.05,.14,.03),GLOW(CY,2),.01,par=e)
    rb((2.55,.1,2.75),(.75,1.2,1.5),"1d2136",.07,par=e); [(cyl((2.55,-.52,2.4+k*.62),.25,.05,GLOW((PKN,CY)[k],1.8),bev=.01,rot=(90,0,0),par=e,n=24),cyl((2.55,-.55,2.4+k*.62),.17,.05,"1d2136",bev=.01,rot=(90,0,0),par=e,n=24)) for k in range(2)]
    c=E((-3.1,-1.75,0),e,(0,0,128)); cyl((0,0,.12),.75,.14,NV,bev=.05,par=c); cyl((0,0,.55),.12,.9,"c6d3da",bev=.02,par=c); rb((0,0,1.1),(1.5,1.4,.35),"fffaf0",.16,par=c); rb((0,-.05,1.3),(1.1,1.1,.16),CO,.08,par=c); rb((0,.62,2.3),(1.45,.35,2.3),"fffaf0",.17,(-8,0,0),c); rb((0,.45,2.3),(1.0,.2,1.9),CO,.09,(-8,0,0),c); [(rb((g*.85,.55,2.5),(.2,.6,1.5),CO,.09,(-10,0,g*10),c),rb((g*.8,-.05,1.65),(.22,1.0,.16),NV,.06,par=c),ball((g*.85,.2,3.35),.12,GLOW(CY,2.5),par=c,n=12)) for g in (-1,1)]; return e
# ------------------------------------------------ 2. the pizza shop with the giant oven
BR="c8654a"; BRD="a84f3a"
def pizzashop():
    room("f3dcae","f6ead0","d8745c",CR,strip="8fb573",ceil="f3e6c8")
    # the oven: a big brick dome with fire inside
    e=E((1.2,6.1,0)); rb((0,0,1.2),(6.6,2.6,2.4),BR,.08,par=e); [rb((-2.9+i*.84+(.42 if j%2 else 0),-1.31,.35+j*.42),(.78,.08,.36),("d5745a","c8654a",BRD)[(i*2+j)%3],.03,par=e) for j in range(5) for i in range(8-(j%2))]; rb((0,-.25,2.5),(7.0,2.9,.28),CR,.08,par=e)
    melt([((x_,0,3.5),1.7,(1.1,.8,1.05)) for x_ in (-1.3,0,1.3)]+[((0,0,4.1),1.7,(1.3,.75,.9))],M("e9d2a8",.7,0),e,.09,8)
    n=13; [rb((1.62*cos(pi*(i+.5)/n),-1.42,2.7+1.5*sin(pi*(i+.5)/n)),(.38,.5,.46),("d5745a",BRD)[i%2],.05,(0,90-180*(i+.5)/n,0),e) for i in range(n)]; d_=[(1.42*cos(a),1.3*sin(a)) for a in [i*pi/20 for i in range(21)]]
    me=bpy.data.meshes.new("om"); me.from_pydata([(a,0,b) for a,b in d_],[],[list(range(21))]); obj(me,M("2a1712",.9,0),e,(0,-1.45,2.68)); [ball((x_,-1.5,2.85+h_*.5),h_,GLOW(c,g_*.42),(.55,.12,1),e,16) for x_,h_,c,g_ in ((-.75,.38,"ff5a14",2),(-.3,.55,"ff7a1a",2.2),(.2,.46,"ff5a14",2),(.65,.34,"ffb04a",2.4),(-.1,.32,"ffe08a",3))]; [cyl((x_,-1.52,2.75),.11,1.3,WDD,bev=.03,rot=(0,90,8*g),par=e,n=12) for x_,g in ((-.3,1),(.35,-1))]
    cyl((0,.2,7.6),.75,4.6,"e9d2a8",bev=.06,par=e); [cyl((0,.2,z),.82,.2,BR,bev=.04,par=e) for z in (5.9,7.4)]
    # counter in front with a pizza, boxes and the till
    rb((-.4,.1,1.2),(11,1.9,2.4),"8fb573",.08); [rb((-5.2+i*1.07,-.87,1.25),(.95,.1,2.0),("a3c98a","fff6e0")[i%2],.04) for i in range(10)]; rb((-.4,.05,2.5),(11.5,2.4,.26),WD,.09); pizza(-3.9,-.1,2.66,1.0); [rb((3.7+.03*i,.1,2.75+.2*i),(1.7,1.7,.17),("fffaf0","f6ead0")[i%2],.03,(0,0,i*4)) for i in range(5)]; text("PIZZA",(3.75,-.78,3.02),.3,CO,ex=.01,bev=.003)
    # shelf of tomato tins on the left, menu, clock at seven, sign, peels, garlic
    rack(-8.0,.7,5.2,4,1.3,WD,lambda r,i,x,z:(cyl((x,6.3,z+.45),.31,.86,(CO,"8fb573","fffaf0")[r%3],bev=.04,n=22),cyl((x,6.3,z+.45),.32,.42,("fffaf0","fffaf0","e27d5a")[r%3],bev=.01,n=22),ball((x,5.99,z+.45),.13,(CO,"5fa04e","fffaf0")[r%3],(1,.15,1),n=12)) if r<3 else box_(x,6.3,z,"f4d58a","c8654a",.8))
    sign_(-8.0,6.7,7.2,4.4,1.1,CO,"PIZZA",.66); board(7.6,5.6,4.0,4.3,"MENU",(("Cheese","$8"),("Mushroom","$9"),("Pepperoni","$9"),("Everything","$12"))); clock_(4.95,7.9,7,0)
    for i,x in enumerate((9.9,10.6)): rb((x,6.7,2.6),(.14,.14,3.4),WDD,.04); rb((x,6.7,4.6),(.62,.08,1.0),WD,.1)
    [sack(6.1+i*1.45,5.9,1+.05*i) for i in range(2)]; [lamp_(x,.8,c) for x,c in ((-5.5,CO),(5.5,"5fa04e"))]
def sack(x,y,s=1): e=E((x,y,0),None,(0,0,x*40),s); melt([((a,0,h),r_,(1,.8,1)) for a,h,r_ in ((-.25,.45,.5),(.25,.45,.5),(-.2,1.1,.48),(.2,1.1,.48),(0,1.5,.36))],M("efe0c0",.9,0),e,.06,5); rb((0,-.46,.85),(.72,.04,.5),"c8654a",.02,par=e); text("FLOUR",(0,-.5,.77),.2,"fffaf0",par=e,ex=.006,bev=.002); cyl((0,0,1.72),.26,.12,"c8654a",bev=.03,par=e)
def pizza(x,y,z,s=1,r=0): e=E((x,y,z),None,(0,0,r),s); cyl((0,0,.03),1.05,.06,"c6d3da",bev=.02,par=e,n=40); cyl((0,0,.1),.95,.1,"d99a52",bev=.04,par=e,n=40); tube([(.88*cos(a),.88*sin(a),.17) for a in [i*pi/14 for i in range(29)]],.1,"d99a52",e); cyl((0,0,.17),.84,.06,"ffd76e",bev=.02,par=e,n=40); [cyl((q*cos(a),q*sin(a),.22),.16,.05,"d1472f",bev=.02,par=e,n=18) for q,a in [(.55,i*1.05) for i in range(6)]+[(0,0)]]; [rb((.33*cos(i*1.05+.5),.33*sin(i*1.05+.5),.22),(.12,.06,.03),"5fa04e",.01,(0,0,i*50),e) for i in range(6)]; return e
# ------------------------------------------------ 3. Leo's Cookies, the smallest shop in town
TL="3fa7a0"; TLD="23605f"; TLL="bfe6df"
def leoshop(big=False):
    room("f8ead0","fbf1dc","bfe0d6",TLD,w=18,strip=TL,ceil="f6ecd6")
    sign_(0,6.85,8.35,7.6,1.5,TL,"LEO'S COOKIES",.78,"fffaf0",GOLD,.45); obj(cmesh()[0],None,None,(-3.2,6.5,8.35),(90,0,0),.58)
    # wall of cookies and paper bags with a stamp
    for g in (-1,1): rack(g*5.0,.7,5.4,4,1.45,WD,lambda r,i,x,z:(rb((x,6.3,z+.5),(.66,.42,1.0),"e6c08c",.04),rb((x,6.3,z+1.02),(.68,.3,.08),"cfa063",.02),cyl((x,6.07,z+.48),.2,.04,TL,bev=.01,rot=(90,0,0),n=20)) if r in (1,3) else spin(obj(cmesh()[(r//2+(g>0)*2)%4],None,None,(x,6.25,z+.42),(78,0,i*47),.42)),back="e8b678")
    board(0,5.0,3.4,4.0,"TODAY",(("Chocolate","$1"),("Double","$1"),("Berry","$1"))); 
    # glass case, lit inside, rows of cookies
    rb((-1.0,.2,.55),(9.4,1.9,1.1),TL,.07); [rb((-5.1+i*1.17,-.78,.55),(1.05,.08,.85),TLL,.05) for i in range(8)]; rb((-1.0,.35,2.05),(9.2,1.4,1.9),"fff6e4",.03); rb((-1.0,.2,3.12),(9.6,2.1,.22),WD,.08); [rb((-1.0+x,-.68,2.05),(.12,.14,1.95),TLD,.03) for x in (-4.7,-1.57,1.57,4.7)]; rb((-1.0,-.68,1.14),(9.5,.16,.14),GOLD,.03)
    for j,z in enumerate((1.3,2.2)): rb((-1.0,-.38,z-.07),(9.0,.62,.07),"fffaf0",.02); [cks(-5.5+s*3.12,-2.7+s*3.12,-.42,z+.14,5,s+j,.27,35) for s in range(3)]; [rb((-4.1+s*3.12,-.7,z-.05),(.7,.03,.17),"fffaf0",.02) for s in range(3)]
    rb((-1.0,-.62,2.98),(9.0,.06,.06),GLOW("fff0c8",2.5),.01); till(2.5,.2,3.23); jar_(-4.9,.2,3.23)
    # the door that hits the counter
    d=E((8.45,2.2,0)); rb((0,0,3.6),(.2,3.4,7.3),TLD,.06,par=d); o=E((-.1,-1.5,0),d,(0,0,42)); rb((0,1.45,3.5),(.16,2.9,6.8),CO,.06,par=o); rb((-.08,1.45,4.6),(.1,2.0,3.2),M("a9dcf2",.3,.2,.5),.03,par=o); cyl((-.2,1.45,4.9),.62,.06,"fffaf0",bev=.02,rot=(0,90,0),par=o); ball((-.2,2.6,3.2),.16,GOLD,par=o,n=14); ball((-.35,.5,6.6),.2,GOLD,par=o,n=14)
    rb((-8.5,2.4,5.2),(.16,3.4,3.2),CR,.06); rb((-8.42,2.4,5.2),(.1,3.0,2.8),M('a9dcf2',.5,0,.7),.03); rb((-8.36,2.4,5.2),(.1,.12,2.8),CR,.02); rb((-8.36,2.4,5.2),(.1,3.0,.12),CR,.02); [rb((8.5,y_,5.6),(.12,1.1,1.4),c_,.04) for y_,c_ in ((4.9,CO),(5.9,GOLD))]
    [lamp_(x,.6,c,7.7) for x,c in ((-4.4,CO),(3.4,CO))]
def till(x,y,z): e=E((x,y,z)); rb((0,0,.28),(1.25,1.0,.55),NV,.08,par=e); rb((0,.1,.72),(1.1,.7,.42),"fffaf0",.08,(18,0,0),e); [rb((-.3+i*.2,-.22+j*.18,.86+j*.06),(.15,.13,.06),(CO,"d7e2e6",GOLD)[(i+j)%3],.02,(18,0,0),e) for i in range(4) for j in range(3)]; rb((0,.42,1.35),(1.0,.14,.55),NV,.06,par=e); rb((0,.34,1.35),(.84,.04,.38),GLOW("8ef0a0",.8),.02,par=e); text("$1.00",(0,.3,1.26),.25,"14332a",par=e,ex=.006,bev=.002); return e
def jar_(x,y,z): e=E((x,y,z)); cyl((0,0,.55),.5,1.1,M("cfeaf2",.15,.6),bev=.14,par=e); cyl((0,0,1.18),.47,.2,"ff9eb5",bev=.06,par=e); rb((0,-.5,.55),(.6,.04,.44),"fffaf0",.02,par=e); [rb((-.17+.17*i,-.53,.6),(.15,.02,.15),PU,.01,par=e) for i in range(3)]; rb((0,-.53,.43),(.3,.02,.05),NV,.01,par=e); return e
def rlight(k=1,c=(1,.97,.92),sk=.75): sky("8fc8ee","e6f2f6",sk); light("AREA",(-3,-10,7),(0,3,3.6),1400*k,c,9); light("AREA",(6,-6,9.3),(1,4,3),620*k,c,6); light("AREA",(0,1.5,9.9),(0,2.5,0),380*k,c,9); sc.view_settings.exposure=.03

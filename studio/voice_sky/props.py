# things for the story: cake, dog, bus, pie, eyes in the sky, doors, worlds, the Tall One, vending machine, the list
CREAM=M((255,244,226),.6); CHOC=M((120,70,44),.5); CHER=M((226,40,60),.25,coat=1); PLATE=M((236,240,250),.3); YEL=M((255,190,40),.35,coat=.6); DGLASS=M((70,110,160),.08,spec=1); RED=M((214,46,54),.3,coat=.7); FUR=M((206,144,84),.9); FUR2=M((250,232,204),.9)
def imgmat(p,glow=.25): m=bpy.data.materials.new("im"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(p); nt.links.new(t.outputs[0],b.inputs["Base Color"]); nt.links.new(t.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=glow; b.inputs["Roughness"].default_value=.9; m.cycles.emission_sampling="NONE"; return m
def G_(n,f): return prop(group(n,f))
def cake():
    cone((0,0,.05),1.1,.1,PLATE,1.1,32,smooth=True); cone((0,0,.5),.9,.8,M((255,150,180)),.9,32,smooth=True); cone((0,0,.95),.93,.2,CREAM,.9,32,smooth=True); cone((0,0,1.35),.6,.6,M((150,214,240)),.6,32,smooth=True); cone((0,0,1.68),.63,.16,CREAM,.6,32,smooth=True); ball((0,0,1.9),.2,CHER)
    for i in range(10): a=i*.628; ball((.86*math.cos(a),.86*math.sin(a),1.05),.14,CREAM)
CAKE=G_("cake",cake)
def splat():
    r=random.Random(2); [ball((r.uniform(-1.3,1.3),r.uniform(-1.3,1.3),.08),r.uniform(.3,.75),(CREAM,M((255,150,180)),M((150,214,240)))[i%3],(1,1,.35)) for i in range(16)]; ball((.2,.1,.5),.2,CHER); cone((-.6,.3,.35),.8,.5,M((255,150,180)),.7,20,(.5,.3,0))
SPLAT=G_("splat",splat)
def dog():
    bx((0,.3,1.3),(1.5,2.2,1.5),FUR,bev=.3); bx((0,-.75,2.6),(1.7,1.5,1.5),FUR,bev=.3); bx((0,-1.6,2.3),(.9,.7,.75),FUR2,bev=.2); ball((0,-1.98,2.55),.2,INK,(1.2,.7,.9)); [ball((x,-1.52,2.85),.17,INK,(1,.5,1.3)) or ball((x+.05,-1.61,2.93),.06,TRIM) or bx((x*2.6,-.7,2.65),(.32,.8,1.35),CHOC,(0,rad(-10 if x>0 else 10),0),.14) for x in (-.36,.36)]; bx((0,-1.78,1.92),(.4,.25,.5),M((255,120,140)),bev=.1); [bx((x,-1.4,1.5),(.45,1.1,.45),FUR,(rad(12),0,0),.15) for x in (-.55,.55)]; bx((0,-.3,1.9),(1.55,1.4,.26),RED,bev=.08); ball((0,-1.05,1.75),.18,GOLD)
DOG=G_("dog",dog)
def bus():
    bx((0,0,1.7),(5.4,16,2.2),YEL,bev=.3); bx((0,0,6.6),(5.4,16,.8),YEL,bev=.35); bx((0,2,4.5),(5.2,12,3.4),DGLASS,bev=.1); [bx((x,y,4.5),(.3,.5,3.6),YEL,bev=.05) for x in (-2.6,2.6) for y in (-7.7,-4,-.6,2.8,6.2,7.7)]; bx((0,0,2.9),(5.5,16.1,.3),INK,bev=.05); bx((0,0,1.6),(5.5,16.1,.2),INK,bev=.05); bx((0,-7.95,6.6),(3.4,.4,.7),M((250,250,252)),bev=.05); text("SCHOOL BUS",(0,-8.2,6.6),.5,INK); [cone((x,y,.95),.98,.6,INK,.98,20,(0,math.pi/2,0)) for x in (-2.5,2.5) for y in (-5,5)]; [ball((x,-8.05,1.7),.42,WARM,(1,.4,1)) for x in (-1.9,1.9)]; bx((0,-8.1,1.2),(2.6,.3,.5),INK); cone((0,-6.9,3.7),.75,.12,INK,.75,20,(rad(65),0,0))
BUS=G_("bus",bus)
def pie(): cone((0,0,.5),2.9,1.1,M((214,150,80),.7),3.4,40,smooth=True); [ball((3.2*math.cos(i*.262),3.2*math.sin(i*.262),1.05),.45,M((226,166,92),.7)) for i in range(24)]; ball((0,0,1),2.9,CREAM,(1,1,.55),seg=32); [ball((2.0*math.cos(i*.785),2.0*math.sin(i*.785),1.9),.62,CREAM) for i in range(8)]; ball((0,0,2.75),.5,CHER)
PIE=G_("pie",pie)
def mess(): r=random.Random(5); [ball((x,-.62+.25*abs(x),z),r.uniform(.14,.34),CREAM,(1.2,.35,1)) for x,z in [(r.uniform(-.75,.75),r.uniform(-1.6,1.5)) for _ in range(46)] if not(abs(x)<.52 and .42<z<.98)]; ball((.35,-.75,1.35),.17,CHER)
MESS=G_("mess",mess)
def rulesign(): [bx((x,0,2.4),(.4,.4,5),WOOD) for x in (-2.9,2.9)]; bx((0,-.1,5.2),(8,.4,4.2),M((236,214,170))); bx((0,-.02,5.2),(8.5,.3,4.7),RED); text("THE ONE RULE",(0,-.36,6.55),.78,M((60,40,40))); text("DON'T ANSWER",(0,-.36,5.35),.98,RED); text("THE VOICE!",(0,-.36,4.15),1.12,RED)
RSIGN=G_("rsign",rulesign)
SKE=[prop(ball((0,0,0),1,flat((34,20,66),1),(1,.1,1.5))) for _ in (0,1)]+[prop(ball((0,0,0),1,flat((255,255,255),1.6),(1,.1,1))) for _ in (0,1)]+[prop(ball((0,0,0),1,flat((255,255,255),1.6),(1,.1,1.5))) for _ in (0,1)]
def skyeyes(p,s,look=(0,0),shut=0,wide=0):
    for i,g in enumerate((-1,1)):
        x=p[0]+g*s*1.7
        if wide: put(SKE[4+i],(x,p[1]+2,p[2]),(0,0,0),(s*1.35,s*.1,s*1.95*(1-shut)+.01)); put(SKE[i],(x+look[0]*s*.6,p[1],p[2]+look[1]*s*.6),(0,0,0),(s*.5,s*.1,s*.7*(1-shut)+.01))
        else: put(SKE[i],(x,p[1],p[2]),(0,0,0),(s,s*.1,s*1.5*(1-shut)+.01)); put(SKE[2+i],(x+s*(.3+look[0]*.3),p[1]-2,p[2]+s*(.6+look[1]*.3)),(0,0,0),(s*.32,s*.05,s*.32*(1-shut)+.01))
SPK=[prop(bx((0,0,0),(.22,.22,.22),M((255,214,90),.4,6),bev=.03)) for _ in range(26)]
def sparks(c,T,r=2,h=5,n=26):
    for i,o in enumerate(SPK[:n]): a=i*2.4+T*(2+i%3); q=((i*.37+T*.45)%1); put(o,(c[0]+r*(.5+.5*((i*7)%5)/4)*math.cos(a),c[1]+r*(.5+.5*((i*7)%5)/4)*math.sin(a),c[2]+h*q),(T*200+i*40,T*150,0),.5+.9*math.sin(q*3.1))
# doors
DC=[((232,72,72),(255,120,70)),((60,140,230),(90,220,255)),((90,186,96),(190,255,110)),((250,176,50),(255,236,120)),((160,96,220),(230,130,255)),((240,120,176),(255,170,200))]
def door(c,g,op,dk=False):
    def f():
        fr=M((250,240,226),.4) if op is not None else M(c,.4,.35); [bx((x,0,3.6),(.45,.7,7.4),fr) for x in (-1.95,1.95)]; bx((0,0,7.35),(4.5,.75,.5),fr); bx((0,-.1,-.05),(4.5,1.2,.3),fr)
        if op is None: return
        bx((0,.2,3.55),(3.5,.08,7.1),flat(g,1.7) if op and not dk else flat((14,8,26),1),bev=0); e=E((-1.75,-.1,0)); a=rad(-op); l=M(c,.4,coat=.5)
        old=set(bpy.data.objects); bx((1.72,-.05,3.55),(3.4,.24,7),l,par=e); [bx((1.72,-.2,z),(2.4,.14,2.3),M(tuple(int(v*.82) for v in c),.4,coat=.5),par=e,bev=.06) for z in (1.9,5.1)]; ball((3,-.36,3.5),.22,GOLD,par=e); e.rotation_euler=(0,0,a)
    return group("door",f)
DOORT=[door(c,g,72) for c,g in DC]; DOORS=[]
for i in range(100): DOORS.append(prop(link(DOORT[i%6].copy())))
for o in DOORT: prop(o)
SHUT=[prop(door(*DC[0],0)),prop(door(*DC[1],0))]; AJAR=prop(door(*DC[4],46,True))
def kdoor():
    fr=GOLD; [bx((x,0,4.6),(.6,1,9.4),fr,bev=.12) for x in (-2.7,2.7)]; bx((0,0,9.4),(6.2,1.1,.7),fr,bev=.12); bx((0,-.1,-.05),(6.4,1.7,.4),fr); l=M((46,30,70),.35,coat=.7); bx((0,-.1,4.5),(4.9,.3,9.1),l); [bx((0,-.3,z),(3.6,.16,2.6),M((62,42,96),.35,coat=.7),bev=.08) for z in (2,)]; bx((0,-.35,5.0),(4.5,.14,1.15),GOLD,bev=.05); text("FROG KID",(0,-.46,5.0),.8,M((40,20,60))); ball((0,-.32,7.1),1.05,PINE2,(1,.25,.85)); [ball((x*.62,-.4,7.95),.38,PINE2,(1,.5,1)) or ball((x*.62,-.62,8),.22,INK,(1,.5,1)) for x in (-1,1)]; bx((0,-.6,6.85),(1.1,.06,.1),INK); ball((1.9,-.45,3.7),.26,GOLD)
KDOOR=G_("kdoor",kdoor)
def doorpos(i,T): a=i*.74+T*.12; r=17+(i%5)*4+i*.12; return (r*math.cos(a),14+r*math.sin(a)*.9,-9+i*.52+1.2*math.sin(T*1.1+i))
def doors(T,t=9,gap=.012):
    for i,o in enumerate(DOORS):
        p=doorpos(i,T); s=back((t-i*gap)/.35)
        if t<i*gap or (abs(p[0])<9 and p[1]<8): o.hide_render=True; continue
        put(o,p,(0,6*math.sin(T+i),math.degrees(math.atan2(p[0],14-p[1]-26))*-0+18*math.sin(i*1.7)),max(.01,s))
# space
bpy.ops.mesh.primitive_uv_sphere_add(radius=950,segments=48,ring_count=24); VOID=take(); VOID.data.materials.append(SPACE); VOID.visible_diffuse=VOID.visible_shadow=False; prop(VOID)
FLOOR=prop(cone((0,0,-.4),15,.8,M((30,22,74),.10,spec=1,coat=1),15.4,72,smooth=True)); RIM=prop(cone((0,0,-.55),15.7,.5,GOLDR:=M((255,190,90),.4,1.6),15.7,72,smooth=True))
def void(floor=True):
    VOID.hide_render=False; world((.16,.13,.42),.7); sun(1.5,(1,.86,.72),(46,8,34),.08); area(0,(-26,30,26),(0,0,3),16000,(.62,.45,1),14)
    if floor: put(FLOOR,(0,0,-.4)); put(RIM,(0,0,-.62))
# worlds in space
VISL=coll("Visl"); cur[0]=VISL
def rock(c):
    n=48; W=[(0,0,-46)]; F=[]; pr=[(88,-.4),(84,-7),(60,-20),(30,-34)]
    for r,z in pr: W+=[(r*math.cos(a:=2*math.pi*j/n)*(1+.08*Nz.noise(V((math.cos(a)*3,math.sin(a)*3,z*.1)))),r*math.sin(a)*(1+.08*Nz.noise(V((math.cos(a)*3,math.sin(a)*3,z*.1)))),z+3*Nz.noise(V((math.cos(a)*5,math.sin(a)*5,z)))) for j in range(n)]
    for i in range(len(pr)-1): F+=[(1+i*n+j,1+i*n+(j+1)%n,1+(i+1)*n+(j+1)%n,1+(i+1)*n+j)[::-1] for j in range(n)]
    F+=[(1+(len(pr)-1)*n+j,0,1+(len(pr)-1)*n+(j+1)%n) for j in range(n)]; return mesh(W,F,None,c,False)
rock(M((132,92,76),.95,bump=(.2,.4))); cone((0,0,-.2),88,1.2,GRASS,87,72)
for o in list(VT.objects):
    if o.type=="MESH" and len(o.data.polygons)!=8100 and o.location.z>-40 and math.hypot(o.location.x,o.location.y)<82 and o.dimensions.y<100: VISL.objects.link(o)
bx((0,-10,.45),(11,140,.16),ROAD,bev=.02)
RK=coll("Rk"); cur[0]=RK; rk=rock(M((120,140,186),.9,bump=(.2,.4))); rk.scale=(1.06,1.06,1); rk.location.z=-1
cur[0]=sc.collection; IG_,IS_,IR_=prop(inst(VISL)),prop(inst(TOWN)),prop(inst(RK))
for n in ("Visl","Rk"): bpy.context.view_layer.layer_collection.children[n].exclude=True
def isle(kind,p,s,rot=(0,0,0)):
    if kind=="green": put(IG_,p,rot,s)
    else: put(IS_,p,rot,s); put(IR_,p,rot,s)
HALO=prop(ball((0,0,0),1,flat((255,250,240),6),seg=32)); HALO.visible_shadow=False
# the Tall One (from his own video)
TSK=M((120,126,190),.6); TCO=M((30,34,66),.9); TEY=M((255,236,170),.3,7); 
class Tall:
    def __init__(s):
        s.root=E(); s.hip=E((0,0,30),s.root); s.th=[]; s.sh=[]
        for g in (-1,1): a=E((g*1.7,0,30),s.root); bx((0,0,-7.5),(1.7,1.7,15.4),TSK,par=a,bev=.25); b=E((0,0,-15),a); bx((0,0,-7.3),(1.4,1.4,15),TSK,par=b,bev=.2); bx((0,-1,-14.7),(2.4,5,1.3),INK,par=b,bev=.3); s.th.append(a); s.sh.append(b)
        bx((0,0,8),(4.6,2.8,17),TCO,par=s.hip,bev=.4); bx((0,-1.42,13),(2.2,.3,4.4),M((196,202,220)),par=s.hip); bx((0,-1.62,12),(.8,.3,6.4),RED,par=s.hip); bx((0,-1.66,15),(1.1,.4,.9),RED,par=s.hip); bx((0,0,17.4),(1.2,1.2,3),TSK,par=s.hip); s.neck=E((0,0,18.4),s.hip); N=s.neck
        bx((0,0,2.7),(5.4,4.3,5.2),TSK,par=N,bev=1.1); [bx((x,.3*(i%2),5.8+.4*(i%2)),(.9,1.4,2.2),INK,(rad(-10+7*i),rad(x*9),0),par=N) for i,x in enumerate((-1.8,-.9,0,.9,1.8))]; s.eye=[]
        for g in (-1,1):
            s.eye.append(bx((g*1.12,-2.12,3.1),(1.2,.4,1.5),TEY,par=N,bev=.18)); bx((g*1.12,-2.36,3.05),(.42,.2,.62),INK,par=N,bev=.08); limb((g*.5,-2.3,4.75),(g*1.9,-2.3,4.45),.3,INK,N)
            for k in range(14): b0,b1=k/14*6.283,(k+1)/14*6.283; f=lambda b:(g*1.12+1.05*math.cos(b),-2.5,3.1+1.05*math.sin(b)); limb(f(b0),f(b1),.17,GOLD,N)
        limb((-.1,-2.5,3.1),(.1,-2.5,3.1),.17,GOLD,N); [limb(((k-3)*.42,-2.2,1.1+((k-3)*.42)**2*.2),((k-2)*.42,-2.2,1.1+((k-2)*.42)**2*.2),.2,INK,N) for k in range(6)]
        s.arm=[];s.fore=[]
        for g in (-1,1):
            a=E((g*3.1,0,16),s.hip); bx((0,0,-5.5),(1.5,1.5,12),TCO,par=a,bev=.25); f=E((0,0,-11.4),a); bx((0,0,-5.4),(1.15,1.15,11.4),TSK,par=f,bev=.2); bx((0,0,-11.8),(2,.8,1.9),TSK,par=f,bev=.2); [bx(((j-1.5)*.5,0,-14),(.42,.42,3.2),TSK,(0,rad((1.5-j)*5),0),.12,f) for j in range(4)]; s.arm.append(a); s.fore.append(f)
        s.all=[o for o in s.root.children_recursive if o.type=="MESH"]; s.show(False)
    def show(s,on):
        for o in s.all: o.hide_render=not on
    def pose(s,p,yaw=0,bend=0,head=(0,0,0),arms=((0,4,0),(0,4,0)),legs=((0,0),(0,0)),T=0):
        s.show(True); s.root.location=p; s.root.rotation_euler=(0,0,rad(yaw)); s.hip.rotation_euler=(rad(bend),0,0); s.neck.rotation_euler=(rad(-head[0]),rad(head[2]+2*math.sin(T)),rad(head[1]))
        for a,f,(x,o,e),g in zip(s.arm,s.fore,arms,(1,-1)): a.rotation_euler=(rad(-x-bend),rad(o)*g,0); f.rotation_euler=(rad(-e),0,0)
        for a,b,(x,e) in zip(s.th,s.sh,legs): a.rotation_euler=(rad(-x),0,0); b.rotation_euler=(rad(e),0,0)
TALL=Tall()
def vend():
    bx((0,0,5),(6.2,4.4,10),RED,bev=.3); bx((-.8,-2.2,5.9),(4,.2,6.6),INK); bx((0,-2.2,9.35),(5.6,.25,.95),M((255,240,200),.4,1.2)); text("COPIES!",(0,-2.36,9.35),.86,RED); bx((2.15,-2.25,6),(1.2,.2,4.4),M((60,50,70))); [bx((2.15,-2.4,7.4-i*.6),(.7,.15,.34),M(DC[i][1],.4,1.6),bev=.04) for i in range(6)]; bx((-.8,-2.25,1.4),(4,.3,1.8),INK); [bx((-.8,-2.35,z),(3.9,.3,.14),TRIM,bev=.02) for z in (3.2,5.4,7.5)]
VEND=G_("vend",vend)
def snack(c,n): 
    def f(): bx((0,0,.6),(1,.34,1.3),M(c,.25,coat=1),bev=.14); bx((0,-.18,.65),(.72,.05,.42),CREAM,bev=.02); text(n,(0,-.215,.65),.24,INK)
    return f
SNK=[G_("snack",snack(c,n)) for c,n in (((255,150,40),"CHIPS"),((60,150,240),"POP"),((230,60,90),"YUM"))]
def flag(): bx((0,0,4),(.24,.24,8),WOOD); bx((1.9,0,6.7),(3.6,.12,2.5),YEL,bev=.03); ball((1.9,-.08,6.6),.75,PINE2,(1,.12,.8)); [ball((1.9+x*.5,-.12,7.25),.28,PINE2,(1,.4,1)) or ball((1.9+x*.5,-.24,7.28),.15,INK,(1,.4,1)) for x in (-1,1)]
FLAG=G_("flag",flag)
# the list
def curl(w,h,m):
    n=16; W=[];U=[]
    for i in range(n+1):
        for x in (0,1): W.append(((x-.5)*w,-.05*h*math.sin(i/n*math.pi*1.2),(i/n-.5)*h)); U.append((x,i/n))
    return mesh(W,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],U,m,True)
LIST=prop(curl(10,17,imgmat(TMP+"list.png",.35))); LIST0=prop(curl(10,17,imgmat(TMP+"list0.png",.35))); LISTB=prop(curl(10,17,imgmat(TMP+"list0.png",.3))); PAPB=prop(curl(10,17,M((250,232,196),.9,.15)))
def stampf(): m=M((206,24,36),.6,.5); [bx((0,0,z),(4.6,.05,.13),m,bev=0) for z in (-.62,.62)]; [bx((x,0,0),(.13,.05,1.36),m,bev=0) for x in (-2.25,2.25)]; text("ERASED",(0,-.02,0),.98,m)
STAMP=[G_("stamp",stampf)]; STAMP+=[prop(link(STAMP[0].copy())) for _ in range(8)]

# The Town Where Nobody Sleeps: the BIG town, Grandpa, the dog mailman, the swings. Loads voice_sky/vlib.py and props.py first (characters, clay world, doors, dog...).
import os; ND=os.path.dirname(os.path.abspath(__file__)); VD=os.path.join(ND,"../voice_sky/"); _f=os.path.abspath(VD+"vlib.py")
_l=os.path.abspath(os.path.join(ND,"../globe/lib.py")); _s=open(_l).read().replace("def limb(",open(os.path.join(ND,"fast.py")).read()+"def limb(",1); _q="bpy.ops.mesh.primitive_cylinder_add(radius=.6,depth=1.2,vertices=36,location=(0,0,.6)); h=take()"; assert _q in _s
exec(_s.replace(_q,"h=cone((0,0,.6),.6,1.2,SNOW_,.6,36); h.data.materials.clear()").replace("class Actor:","SNOW_=M((1,1,1))\nclass Actor:").replace("__file__",repr(_l)))
_v=open(_f).read(); _v=_v[_v.index("TMP=SC"):]; exec(_v.replace("__file__",repr(_f))); exec(open(VD+"props.py").read())
NS=SC+"ns/"; RC=random.Random(11); hyp=math.hypot; _t=[time.time()]
def tick(n): print("  %s: %.0f s"%(n,time.time()-_t[0])); _t[0]=time.time()
tick("start");
# ------------------------------------------------ the people
R1.update(json.load(open(NS+"people.json"))); FOLK=["Mayor","Teacher","Dad","Pink","Green","Grey","Flannel","Orange","Rainbow","Denim","Knit","Baker","Girl","Bob","Blondie","Sunhat","Sporty","Curly","Ginger","Coral","Sandy","Violet","Bangs","Scarlet","Spots","Phones"]
for _n in FOLK: Actor(_n)
FARP=coll("FarPeople"); cur[0]=FARP; FAR=[]
def still(nm,ph):      # one person as a single thing, in the middle of a step or standing
    old=set(bpy.data.objects); a=Actor(nm); ACT.pop(nm); w=28*math.sin(ph); a.pose((0,0,0),0,("smile","ok_flat","happy_talk","warm")[int(ph*7)%4],arms=((w,5),(-w,5)) if ph%1<.7 else ((150,18),(8,8)),legs=(-w,w)); bpy.context.view_layer.update(); o=uvjoin(a.all,nm); [bpy.data.objects.remove(q) for q in list(bpy.data.objects) if q not in old and q!=o]; return o
def uvjoin(objs,name):      # like join(), but keeps the clothes pictures in place
    dg=bpy.context.evaluated_depsgraph_get(); vs=[];fs=[];mi=[];uv=[];mats=[];n=0
    for o in objs:
        me=o.evaluated_get(dg).to_mesh(); W=o.matrix_world; vs+=[tuple(W@v.co) for v in me.vertices]; m=o.data.materials[0]; mats.append(m); u=me.uv_layers.active
        for p in me.polygons: fs.append(tuple(i+n for i in p.vertices)); mi.append(len(mats)-1); uv+=[tuple(u.data[k].uv) if u else (0,0) for k in p.loop_indices]
        n+=len(me.vertices); o.evaluated_get(dg).to_mesh_clear()
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); [me.materials.append(m) for m in mats]; me.polygons.foreach_set("material_index",mi); l=me.uv_layers.new(); l.data.foreach_set("uv",[x for q in uv for x in q]); me.update(); return link(bpy.data.objects.new(name,me))
for i in range(26): FAR.append(still("Far%d"%i,i*.77+.2))
cur[0]=sc.collection
def far(T,main=True):      # the far away crowd walks along the pavements of the town
    for i,o in enumerate(FAR):
        o.hide_render=False; g=(-1,1)[i%2]; d=(-1,1)[(i//2)%2]; v=2.6+.7*(i%4); s=(i*37.3+T*v)%250-125; x=(0,0,0,-70,70)[i%5]+g*(7.6+.5*(i%3)); y=s*d; o.location=(x,y,.3+.12*abs(math.sin(T*8+i))); o.rotation_euler=(0,rad(3*math.sin(T*8+i)),0 if d<0 else math.pi)
def crowd(L,T,c=(0,0),skip=(),walk=True,**k):      # people close to the camera: (name, x, y, yaw, kind)
    pass
tick("people")
# ------------------------------------------------ the land
sm=lambda a,b,x:(lambda u:u*u*(3-2*u))(cl((x-a)/(b-a)))
LAKE=(330,30,88); HILL=(0,-312); MUG=(0,318)
def gh(x,y):      # how high the ground is
    d=max(abs(x),abs(y)); r=hyp(x,y); k=sm(150,290,d); z=k*(6+10*Nz.noise(V((x*.007,y*.007,2)))+1.2*Nz.noise(V((x*.03,y*.03,5)))); z+=sm(520,740,r)*(95+70*Nz.noise(V((x*.007,y*.007,8))))
    q=hyp(x-HILL[0],(y-HILL[1])); z=mix(z,34,1-sm(20,92,q)) if q<92 else z; q=hyp(x-MUG[0],y-MUG[1]); z=mix(z,24,1-sm(26,90,q)) if q<90 else z
    q=hyp(x-LAKE[0],y-LAKE[1]); z=mix(-5,z,sm(LAKE[2]*.86,LAKE[2]*1.35,q)); return z if d>150 else 0
BT=coll("BigTown"); cur[0]=BT; _S=SNOW
GR1=M((112,186,84),.95,bump=(.25,.3)); ROADM=M((84,88,108),.85,bump=(5,.12)); PAVEM=M((214,206,196),.85); LINE=M((246,240,226),.7); PATH=M((214,182,134),.95); WATER=M((40,128,190),.06,spec=.8,coat=1); WIN=M((255,206,128),.25,1); WIN2=M((120,178,220),.12,.15,spec=.8); SHOPW=M((255,222,160),.15,1); LAMPM=M((255,196,104),.4,1); BULBS=M((255,210,120),.4,1)
n=170; R_=760; mesh([(x:=(i/n*2-1)*R_,y:=(j/n*2-1)*R_,gh(x,y)-.05) for i in range(n+1) for j in range(n+1)],[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)],None,GR1,True)
cone((LAKE[0],LAKE[1],-1.2),LAKE[2]*1.5,.1,WATER,LAKE[2]*1.5,64)
ROADS=[70*k for k in range(-2,3)]
def rects(L,m): mesh([q for x,y,w,h,z in L for q in ((x-w/2,y-h/2,z),(x+w/2,y-h/2,z),(x+w/2,y+h/2,z),(x-w/2,y+h/2,z))],[(4*i,4*i+1,4*i+2,4*i+3) for i in range(len(L))],None,m)
rects([(k,0,12,292,.08) for k in ROADS]+[(0,k,292,12,.085) for k in ROADS],ROADM); L=[]
for k in ROADS:
    for j in range(-135,136,10):
        if min(abs(j-q) for q in ROADS)>9: L+=[(k,j,.45,3.6,.11),(j,k,3.6,.45,.11)]
    for q in ROADS: L+=[(k-4.4+i*1.75,q+s_*8.3,.95,2.6,.11) for i in range(6) for s_ in (-1,1)]+[(k+s_*8.3,q-4.4+i*1.75,2.6,.95,.11) for i in range(6) for s_ in (-1,1)]
rects(L,LINE)
CEN=[-105,-35,35,105]
for x in CEN:
    for y in CEN: bx((x,y,.0),(57,57,.5),PAVEM,bev=.1); bx((x,y,.02),(49.5,49.5,.52),GR1,bev=.05)
def trail(pts,w,m=None,up=.22):      # a flat path that follows the land
    P=[]
    for a,b in zip(pts,pts[1:]): L=max(2,int(hyp(b[0]-a[0],b[1]-a[1])/3)); P+=[(mix(a[0],b[0],i/L),mix(a[1],b[1],i/L)) for i in range(L)]
    P.append(pts[-1]); W=[]
    for i,p in enumerate(P):
        a=P[max(0,i-1)]; b=P[min(len(P)-1,i+1)]; dx,dy=b[0]-a[0],b[1]-a[1]; l=hyp(dx,dy); nx,ny=-dy/l*w/2,dx/l*w/2
        for g in (-1,0,1): W.append((p[0]+nx*g,p[1]+ny*g,gh(p[0]+nx*g,p[1]+ny*g)+up))
    return mesh(W,[(3*i+j,3*i+3+j,3*i+4+j,3*i+1+j) for i in range(len(P)-1) for j in (0,1)],None,m or PATH,True)
trail([(0,-212),(0,-236),(9,-256),(4,-276),(0,-292)],7); trail([(0,214),(0,240),(-6,262),(0,290)],9); 
# the neighbourhoods: curvy roads over the hills, houses on both sides
def curve(P,loop=False,st=3):      # smooth line through points, evenly spaced
    P=[V((*p,0)) for p in P]; n=len(P); Q=[]; g=(lambda i:P[i%n]) if loop else (lambda i:P[max(0,min(n-1,i))])
    for i in range(n if loop else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); k=max(2,int((c-b).length/st))
        for j in range(k): t=j/k; q=.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3); Q.append((q.x,q.y))
    Q.append(Q[0] if loop else tuple(P[-1][:2])); return Q
pol=lambda a,r:(r*math.cos(rad(a)),r*math.sin(rad(a))); wob=lambda a,s,k:k*math.sin(rad(a*3+s*50))+k*.6*math.sin(rad(a*7+s*90))
CUR=[curve([pol(a,202+wob(a,1,9)) for a in range(0,360,12)],True)]
CUR+=[curve([pol(a,296+wob(a,2,12)) for a in range(q0,q1,8)]) for q0,q1 in ((36,74),(108,252),(290,330))]; CUR+=[curve([pol(a,400+wob(a,3,16)) for a in range(q0,q1,7)]) for q0,q1 in ((32,84),(98,256),(286,332))]
CUR+=[curve([pol(a,200),pol(a+6,245),pol(a-4,300),pol(a+5,350),pol(a-3,400),pol(a+6,455)]) for a in (45,66,116,140,163,187,210,234,304,322)]
for k in ROADS: 
    for g in (-1,1): r=202; CUR+=[curve([(k,g*140),(k,g*158),(k*1.03,g*(math.sqrt(max(1,202**2-k*k))+2))])]; CUR+=[curve([(g*140,k),(g*158,k),(g*(math.sqrt(max(1,202**2-k*k))+2),k*1.03)])]
RP=[]
for i,c in enumerate(CUR):
    trail(c,15,PAVEM,.10+i*.0015); trail(c,10.5,ROADM,.2+i*.003); RP+=c
    for j in range(2,len(c)-3,4): trail(c[j:j+2],.45,LINE,.32)
trail([(240,16),(246,0),(252,-18)],8)
# ------------------------------------------------ buildings (front looks toward -Y)
def win(x,y,z,w=2.4,h=2.4,m=None,sill=True):
    bx((x,y,z),(w+.6,.3,h+.6),TRIM,bev=.04); bx((x,y-.12,z),(w,.2,h),m or WIN,bev=.01); bx((x,y-.25,z),(.14,.1,h),TRIM,bev=.01); bx((x,y-.25,z),(w,.1,.14),TRIM,bev=.01)
    if sill: bx((x,y-.35,z-h/2-.35),(w+1,.7,.25),TRIM,bev=.04)
def doorb(x,y,c): bx((x,y,2.6),(3,.3,5.3),TRIM); bx((x,y-.15,2.5),(2.4,.25,4.8),M(c,.4,coat=.5)); bx((x,y-.3,3.7),(1.5,.06,1.2),WIN,bev=.02); ball((x+.85,y-.35,2.4),.16,GOLD); bx((x,y-1,.3),(3.8,2,.5),PAVEM,bev=.06)
def planter(x,y,c): bx((x,y,.75),(2.6,1,.9),WOOD); [ball((x-.9+i*.6,y,1.35),.38,M(c,.8) if i%2 else PINE2) for i in range(4)]
def gable(c,r,d,k):
    def f():
        w=M(c,.8); ro=M(r,.75); bx((0,0,5),(13,11,10),w,bev=.15); bx((0,0,.5),(13.5,11.5,1),M((150,142,150))); a=rad(40)
        for s in (-1,1): bx((s*3.5,0,12.75),(9.4,12.8,.55),ro,(0,s*a,0),.06); [bx((s*(1.2+i*1.9),0,14.85-i*1.6),(.16,12.9,.5),ro,(0,s*a,0),.02) for i in range(4)]
        mesh([(-6.2,-5.45,10),(6.2,-5.45,10),(0,-5.45,15.2),(-6.2,5.45,10),(6.2,5.45,10),(0,5.45,15.2)],[(0,1,2),(4,3,5)],None,w); ball((0,-5.5,12.1),.9,WIN,(1,.15,1)); [win(x,-5.5,z) for x,z in ((-3.6,7.6),(3.4,7.6),(-3.6,3.3))]; doorb(3.4,-5.5,d); bx((-3.4,2,15.4),(1.6,1.6,4.6),M((168,92,76))); planter(-3.6,-6.5,((240,90,110),(250,200,70),(170,110,230))[k%3])
        [win(x,5.5,z,sill=False) for x,z in ((-3.6,7.6),(3.4,7.6),(0,3.3))]
        if k%2: bx((3.4,-7.2,5.9),(5,3,.3),ro); [bx((3.4+x,-8.3,3),(.3,.3,5.8),TRIM) for x in (-2.1,2.1)]
    return group("gable",f)
def town2(c,c2,d,k):      # tall narrow house with a flat decorated top
    def f():
        w=M(c,.8); t=M(c2,.7); bx((0,0,8),(13,11,16),w,bev=.12); bx((0,0,.6),(13.4,11.4,1.2),t); bx((0,0,16.1),(14,12,.9),t,bev=.12); bx((0,0,11.1),(13.3,11.3,.35),t); bx((0,-5.3,17.1),(6,.8,1.9),t,bev=.2); [win(x,-5.5,z) for x in (-4,0,4) for z in (8.4,13.2)]; win(-3.2,-5.5,3.4,4.2,2.8); doorb(3.4,-5.5,d); [win(x,5.5,z,sill=False) for x in (-3.5,3.5) for z in (4,8.4,13.2)]; bx((3.4,-6.6,6),(4.6,2.4,.35),t,bev=.1)
    return group("town2",f)
def modern(c,c2,k):       # new house: two boxes and big glass
    def f():
        w=M(c,.6); t=M(c2,.6); bx((0,0,3),(13.4,11,6),w,bev=.06); bx((-1.2,-.8,8.6),(10.6,11.6,5.4),t,bev=.06); bx((-1.2,-.8,11.5),(11.4,12.4,.5),TRIM,bev=.05); bx((2,0,6.1),(10.4,11.6,.35),TRIM,bev=.05); bx((-1.2,-6.65,8.6),(8,.2,3.8),WIN,bev=.01); [bx((-1.2+x,-6.8,8.6),(.18,.12,3.9),INK,bev=.01) for x in (-4,-1.3,1.4,4)]; bx((-3.2,-5.55,2.9),(5.2,.2,3.6),WIN,bev=.01); [bx((-3.2+x,-5.7,2.9),(.16,.12,3.7),INK,bev=.01) for x in (-2.6,0,2.6)]; bx((3.6,-5.6,2.6),(2.6,.25,5),WOOD); ball((4.5,-5.85,2.5),.16,GOLD); planter(0.6,-6.5,(120,200,90))
        [win(x,5.5,3.2,3,2.6,sill=False) for x in (-3.6,3.6)]
    return group("modern",f)
def flats(c,c2,fl):       # apartment block
    def f():
        h=4.4*fl+5; w=M(c,.8); t=M(c2,.7); bx((0,0,h/2),(15,13,h),w,bev=.15); bx((0,0,2.5),(15.4,13.4,5),t,bev=.1); bx((0,0,h+.3),(16,14,.8),t,bev=.1); bx((4,2,h+2),(4,4,3.4),w); doorb(0,-6.75,c2); [win(x,-6.75,3,3.4,2.6,SHOPW) for x in (-4.9,4.9)]
        for i in range(fl):
            z=7.4+4.4*i; [win(x,s*6.5,z,2.4,2.5,(WIN,WIN2)[(i*3+int(x))%5==0],False) for x in (-4.8,0,4.8) for s in (-1,1)]; [bx((s*7.55,y,z),(.25,2.4,2.5),WIN,bev=.02) for s in (-1,1) for y in (-3,3)]
            if i%2==0: bx((-4.8,-7.5,z-1.7),(4,2,.3),t); bx((-4.8,-8.4,z-1),(4,.15,1.2),INK,bev=.03)
    return group("flats",f)
def shop(name,c,aw,icon,k):
    def f():
        w=M(c,.8); a,b=M(aw,.7),M((252,246,236),.7); bx((0,0,6),(16,12,12),w,bev=.15); bx((0,0,12.2),(16.8,12.8,.8),M(aw,.7),bev=.12); bx((0,-6.05,8.2),(13.4,.4,2.3),M(aw,.5),bev=.1); text(name,(0,-6.3,8.15),1.62 if len(name)<9 else 1.3,M((255,250,236),.5,.5)); bx((-2.6,-6.05,2.9),(8.6,.25,4),SHOPW,bev=.02); [bx((-2.6+x,-6.22,2.9),(.2,.15,4.2),TRIM,bev=.01) for x in (-4.3,0,4.3)]; doorb(5.2,-6,aw)
        for i in range(10): bx((-6.75+i*1.5,-7.5,6.1),(1.5,3.2,.22),(a,b)[i%2],(rad(24),0,0),.03); bx((-6.75+i*1.5,-8.95,5.25),(1.5,.1,.7),(a,b)[i%2],bev=.04)
        [win(x,-6,10.5,1.9,1.3,sill=False) for x in (-5,5)]; icon()
    return group("shop",f)
def i_cup(): cone((0,-5,15),1.8,3.6,TRIM,2.3,32,smooth=True); cone((0,-5,16.75),2.1,.15,CHOC,2.1,32); [limb((2+.9*math.sin(a),-5,15+1.1*math.cos(a)),(2+.9*math.sin(a+.4),-5,15+1.1*math.cos(a+.4)),.4,TRIM) for a in [i*.4 for i in range(8)]]
def i_ice(): cone((0,-5,15),.25,4.6,M((226,166,92),.8),1.6,24,smooth=True); ball((0,-5,18),1.75,M((255,160,190),.6)); ball((-.3,-5,20.2),1.4,M((180,230,200),.6)); ball((.1,-5,21.8),.45,CHER)
def i_bread(): [ball((x,-5,14+.5*math.cos(x*.6)),1.3,M((226,158,84),.7),(1,.9,.85)) for x in (-2.4,-1.2,0,1.2,2.4)]
def i_mail(): bx((0,-5,14.6),(5,.6,3.4),TRIM); limb((-2.4,-5.4,16.1),(0,-5.4,14.4),.24,RED); limb((2.4,-5.4,16.1),(0,-5.4,14.4),.24,RED)
def i_bulb(): ball((0,-5,15.4),1.9,BULBS); cone((0,-5,13.4),.9,1.3,INK,.9,16)
def i_book(): bx((-1.5,-5,14.8),(2.9,.5,3.6),TRIM,(0,0,rad(12))); bx((1.5,-5,14.8),(2.9,.5,3.6),TRIM,(0,0,rad(-12)))
HC=[((255,176,120),(150,66,70),(62,104,92)),((134,196,230),(64,76,130),(190,70,60)),((252,222,130),(70,120,116),(60,90,160)),((246,156,168),(120,60,90),(70,120,90)),((160,214,170),(170,90,60),(90,60,110)),((198,170,236),(84,64,130),(210,150,50)),((250,238,218),(196,70,66),(50,110,150)),((255,204,110),(90,80,76),(170,60,70)),((126,206,206),(206,110,70),(120,70,50))]
B1=[gable(a,b,c,i) for i,(a,b,c) in enumerate(HC)]; B2=[town2(a,tuple(int(v*.72) for v in HC[(i+3)%9][0]),c,i) for i,(a,b,c) in enumerate(HC[:7])]; B3=[modern(*c,i) for i,c in enumerate((((240,240,236),(90,110,130)),((226,206,184),(70,80,84)),((244,236,226),(200,112,84)),((214,226,232),(70,130,140))))]
B4=[flats(c,d,f) for c,d,f in (((236,150,120),(140,66,70),4),((140,186,214),(60,86,130),6),((246,214,150),(150,96,70),5),((170,204,170),(70,110,96),7),((220,180,220),(110,76,130),5))]
SH=[shop(*a,i) for i,a in enumerate((("COFFEE",(250,226,190),(150,86,54),i_cup),("BAKERY",(255,214,196),(214,92,92),i_bread),("ICE CREAM",(214,240,246),(240,120,160),i_ice),("POST",(250,240,220),(60,110,190),i_mail),("ALARM CLOCKS",(226,214,250),(120,86,190),i_bulb),("BOOKS",(220,236,200),(70,130,90),i_book),("MORE COFFEE",(244,230,214),(90,70,64),i_cup),("EVEN MORE COFFEE",(255,236,200),(196,80,50),i_cup)))]
def hall():
    w=M((250,238,214),.75); r=M((74,136,140),.5); t=M((226,190,110),.5); bx((0,0,8),(38,18,16),w,bev=.15); bx((0,0,16.4),(40,20,1),t,bev=.15); bx((0,0,.9),(42,24,1.8),PAVEM); bx((0,-11.6,.5),(18,5,1),PAVEM); [cone((x,-10.2,7.6),1,11.6,TRIM,.85,20,smooth=True) for x in (-9,-4.5,4.5,9)]; bx((0,-10,13.8),(22,4,1.4),t); mesh([(-11.5,-12,14.5),(11.5,-12,14.5),(0,-12,19.5),(-11.5,-7,14.5),(11.5,-7,14.5),(0,-7,19.5)],[(0,1,2),(4,3,5),(1,4,5,2),(3,0,2,5)],None,w); bx((0,-9.2,4.6),(4.4,.4,7.4),M((120,70,44))); [win(x,-9,z,2.8,3) for x in (-15,-12) for z in (5,11.5)]; [win(x,-9,z,2.8,3) for x in (12,15.5) for z in (5,11.5)]; text("TOWN HALL",(0,-12.3,13.75),1.35,M((70,60,90)))
    bx((0,0,27),(10,10,24),w,bev=.15); bx((0,0,39.3),(11.4,11.4,1),t,bev=.1); cone((0,0,45),8.2,11,r,0,4,(0,0,math.pi/4)); ball((0,0,51),.8,GOLD)
    for k in range(4):
        a=k*math.pi/2; c_,s_=math.cos(a),math.sin(a); q=lambda x,y,z:(x*c_-y*s_,x*s_+y*c_,z); cone(q(0,-5.1,33),3.9,.5,GOLD,3.9,40,(math.pi/2,0,a)); cone(q(0,-5.3,33),3.4,.5,SHOPW,3.4,40,(math.pi/2,0,a)); limb(q(0,-5.7,33),q(1.1,-5.7,34.6),.34,INK); limb(q(0,-5.7,33),q(-1.6,-5.7,35),.24,INK); win_=q(0,-5.05,24); bx(win_,(3,.3,4) if k%2==0 else (.3,3,4),WIN)
HALL=group("hall",hall)
def mug():       # the town's water tower is a giant coffee cup
    [bx((x,y,12),(1.6,1.6,26),M((196,80,60),.5),(rad(-5*(1 if y>0 else -1)),rad(5*(1 if x>0 else -1)),0)) for x in (-9,9) for y in (-9,9)]; [bx((0,0,z),(19,19,.6),M((196,80,60),.5)) for z in (8,17)]; cone((0,0,26),15,2.4,M((214,92,70),.5),15,48,smooth=True); cone((0,0,39),11.5,24,M((252,248,240),.35,coat=.5),15,64,smooth=True); cone((0,0,50.6),14.2,1,CHOC,14.2,48); W=[]
    [limb((14+8*math.sin(a),0,39+8*math.cos(a)),(14+8*math.sin(a+.28),0,39+8*math.cos(a+.28)),2.6,TRIM) for a in [i*.28 for i in range(11)]]; 
    for w,z,rr_ in (("STAY",43.6,14.1),("AWAKE!",36.4,13.1)):
        for i,ch in enumerate(w): a=(i-(len(w)-1)/2)*.33; text(ch,(rr_*math.sin(a),-rr_*math.cos(a),z),7.4,RED,(rad(97),0,a))
MUGO=group("mug",mug)
def ferris():
    wm=M((240,90,110),.4,coat=.5); [limb((0,y,0),(s*-0+0,y,30),1,TRIM) for y in (-3,3) for s in (1,)]; [limb((s*13,y,0),(0,y,30),1.1,TRIM) for y in (-3,3) for s in (-1,1)]; cone((0,0,30),2,7.4,GOLD,2,24,(math.pi/2,0,0))
    for i in range(16):
        a,b=i*math.tau/16,(i+1)*math.tau/16; f=lambda a,y,r=25:(r*math.cos(a),y,30+r*math.sin(a)); [limb(f(a,y),f(b,y),.6,wm) for y in (-2,2)]; [limb((0,y,30),f(a,y),.3,TRIM) for y in (-2,2)]; p=f(a,0); bx((p[0],0,p[2]-2.4),(3.4,3.6,2.4),M(DC[i%6][0],.4,coat=.5),bev=.4); cone((p[0],0,p[2]-.1),2.5,1.3,TRIM,.3,12); [ball(f(a,y,25.7),.42,BULBS,seg=8) for y in (-2.2,2.2)]
FER=group("ferris",ferris)
SNOW=M((170,80,70),.8); SCH=group("bschool",school); SNOW=PINE2; VPN=[pine(h) for h in (8,12)]; SNOW=_S
def lamp2(): bx((0,0,3.6),(.28,.28,7.2),INK); bx((0,0,.35),(.9,.9,.7),INK); bx((.9,0,7.1),(2,.2,.2),INK); ball((1.8,0,6.6),.6,LAMPM,(1,1,.9),seg=16); cone((1.8,0,7.05),.95,.5,INK,.2,16)
LP=group("lamp2",lamp2); TR=[tree(k) for k in range(3)]
def bench(): bx((0,0,1.3),(5,1.4,.25),WOOD); bx((0,.7,2.3),(5,.2,1.3),WOOD); [bx((x,0,.65),(.3,1.2,1.3),INK) for x in (-2,2)]
BEN=group("bench",bench)
def car(c):
    def f(): p=M(c,.25,coat=.9); bx((0,0,1.5),(4,8.4,1.7),p,bev=.35); bx((0,.5,2.9),(3.5,4.4,1.6),WIN2,bev=.35); bx((0,.5,3.7),(3.3,3.8,.25),p,bev=.1); [cone((x,y,.85),.85,.5,INK,.85,18,(0,math.pi/2,0)) for x in (-1.85,1.85) for y in (-2.6,2.7)]; [ball((x,-4.15,1.7),.32,LAMPM,(1,.4,1),seg=12) for x in (-1.35,1.35)]; bx((0,-4.2,1.05),(3.4,.3,.4),TRIM)
    return group("car",f)
CARS=[car(c) for c in ((240,90,80),(80,160,230),(250,200,70),(110,200,140),(240,240,240),(170,120,220))]
def fount(): cone((0,0,.7),7,1.4,PAVEM,7,40,smooth=True); cone((0,0,1.35),6.2,.3,WATER,6.2,40); cone((0,0,2.6),1,4,PAVEM,.7,20,smooth=True); cone((0,0,4.6),.8,.9,PAVEM,3,28,smooth=True); cone((0,0,5.05),2.7,.1,WATER,2.7,28); ball((0,0,5.8),.7,WATER)
FOU=group("fount",fount)
def stall(c):
    def f(): bx((0,0,1.5),(6,3,3),WOOD); [bx((x,y,4),(.25,.25,5),TRIM) for x in (-2.8,2.8) for y in (-1.4,1.4)]; [bx((-2.7+i*1.08,0,6.9),(1.08,4.2,.3),M(c,.7) if i%2 else TRIM) for i in range(6)]; [ball((-2.2+i*.9,-.6,3.3),.42,M(DC[i%6][0],.5),seg=12) for i in range(6)]
    return group("stall",f)
STL=[stall(c) for c in ((230,80,80),(60,150,200),(240,170,50))]
SRC=B1+B2+B3+B4+SH+[HALL,MUGO,FER,SCH,LP,BEN,FOU]+VPN+TR+CARS+STL
for o in SRC: o.location=(0,0,-500)
def pl(o,x,y,yaw=0,s=1,z=None): return dup(o,(x,y,gh(x,y) if z is None else z),yaw,s)
def front(i,j,d): x,y=CEN[i],CEN[j]; return {"S":(x,y-17.2,0),"N":(x,y+17.2,180),"E":(x+17.2,y,90),"W":(x-17.2,y,-90)}[d]
MAINB=[]; SPEC={(1,2),(2,2),(2,0)}; shops=iter([0,2,1,3,4,6,5,7]); kk=0
# shops line the main street on both sides, close to the middle; flats at the north end; houses everywhere else
SHOPAT={(1,1,"E",-17):0,(1,1,"E",0):1,(1,1,"E",17):4,(2,1,"W",-17):2,(2,1,"W",0):3,(2,1,"W",17):6,(1,3,"E",0):5,(2,3,"W",0):7,(0,1,"E",0):6,(3,1,"W",0):2,(1,0,"E",0):0}
for i in range(4):
    for j in range(4):
        if (i,j) in SPEC: continue
        for d in "EWSN":
            for off in ((-17.2,0,17.2) if d in "EW" else (0,)):
                x,y,yaw=front(i,j,d); y+=off; kk+=1; s=SHOPAT.get((i,j,d,int(off)))
                if s is not None: MAINB.append((pl(SH[s],x,y,yaw,1),SH[s],x,y,yaw)); continue
                if j==3 and d in "EW" or i in (0,3) and j==2: o=B4[(i*3+j*5+int(off)//17+kk)%5]
                else: q=RC.random(); o=RC.choice(B1) if q<.52 else RC.choice(B2) if q<.82 else RC.choice(B3)
                q_=pl(o,x,y,yaw,1); abs(x)<20 and MAINB.append((q_,o,x,y,yaw))
        for dx,dy in ((-3,4),(4,-4),(0,0)): pl(TR[RC.randrange(3)],CEN[i]+dx,CEN[j]+dy,RC.uniform(0,360),RC.uniform(.7,1),.2)
pl(HALL,-37,48,0,.9,.2); pl(FOU,-35,20,0,1,.25); [pl(BEN,-35+12*math.cos(a),20+10*math.sin(a),math.degrees(a)-90,1,.25) for a in (.0,math.pi)]; [pl(STL[k],-55,14+k*9,90,1,.25) for k in range(3)]
pl(SCH,35,49,0,.95,.2); [pl(TR[k%3],12+k*9,18,k*70,.75,.2) for k in range(6)]; [pl(BEN,20+k*15,23,0,1,.25) for k in range(3)]
# a small park
[pl(TR[k%3],35+20*math.cos(k*.7),-105+20*math.sin(k*.7),k*50,.95,.2) for k in range(9)]; pl(FOU,35,-105,0,.9,.25); [pl(BEN,35+11*math.cos(a),-105+11*math.sin(a),math.degrees(a)-90,1,.25) for a in (.6,2.2,3.9,5.4)]
LPOS=[]
for k in ROADS:
    for y in range(-131,136,23):
        if min(abs(y-q) for q in ROADS)<9: continue
        for g in (-1,1): LPOS.append((k+g*7.2,y+(g>0)*6)); pl(LP,k+g*7.2,y+(g>0)*6,0 if g<0 else 180,1,.2)
for k in range(46):
    r=RC.choice(ROADS); y=RC.uniform(-135,135)
    if min(abs(y-q) for q in ROADS)<12 or r==0 and abs(y)<66: continue
    g=RC.choice((-1,1)); pl(RC.choice(CARS),r+g*4.1,y,0 if g<0 else 180,1,.1)
for k in ROADS:
    for y in range(-130,136,14):
        if min(abs(y-q) for q in ROADS)<11: continue
        for g in (-1,1):
            if RC.random()<.5: o=TR[RC.randrange(3)]; q_=pl(o,k+g*8.6,y+3,RC.uniform(0,360),RC.uniform(.5,.68),.2); k==0 and MAINB.append((q_,o,g*8.6,y+3,None))
pl(MUGO,*MUG,0,1.25); pl(FER,262,-44,62,1.25,None)
# houses along the curvy roads, each with its own yard; then trees everywhere that is still free
import collections
GRID=collections.defaultdict(list); RG_=collections.defaultdict(list)
for x,y in RP: RG_[int(x//16),int(y//16)].append((x,y))
def near(G_,x,y,d): a,b=int(x//16),int(y//16); k=int(d//16)+1; return any(hyp(x-p,y-q)<d for i in range(a-k,a+k+1) for j in range(b-k,b+k+1) for p,q in G_.get((i,j),()))
special=lambda x,y,m=0:hyp(x-LAKE[0],y-LAKE[1])<LAKE[2]*1.16+m or hyp(x-HILL[0],y-HILL[1])<74+m or hyp(x-MUG[0],y-MUG[1])<46+m or hyp(x-262,y+44)<38+m or max(abs(x),abs(y))<150+m
def yard(k):
    def f():
        fm_=(TRIM,WOOD,M((120,170,150),.7))[k%3]
        for a,b in ((-7.6,1.6),(5.2,7.6)): bx(((a+b)/2,-10.4,1.25),(b-a,.14,.22),fm_,bev=.02); bx(((a+b)/2,-10.4,.6),(b-a,.14,.22),fm_,bev=.02); [bx((a+i*.8,-10.4,.85),(.34,.16,1.7),fm_,bev=.03) for i in range(int((b-a)/.8)+1)]
        bx((3.4,-8.6,.06),(2.6,5.4,.14),PAVEM); [ball((x,-6.9,.7),.85,LEAF[(k+i)%3]) for i,x in enumerate((-6.2,-4.6,-3))]; bx((1.9,-10.9,1.1),(.22,.22,2.2),WOOD,bev=.02); bx((1.9,-10.9,2.3),(.8,1.3,.8),(RED,YEL,M((70,130,220),.4))[k%3],bev=.15)
        if k%3==0: bx((-5,-8.6,.35),(2.4,1.8,.5),M((240,200,110))); ball((-3.5,-9,.45),.45,RED)
        if k%3==1: bx((-5.5,-8.8,1.4),(.2,.2,2.8),INK); ball((-5.5,-8.8,2.9),.5,LAMPM)
    return group("yard",f)
YD=[yard(k) for k in range(6)]; [setattr(o,"location",(0,0,-500)) for o in YD]; HP=[]
for c in CUR:
    acc=9
    for i in range(1,len(c)-1):
        acc+=hyp(c[i][0]-c[i-1][0],c[i][1]-c[i-1][1])
        if acc<16.6: continue
        dx,dy=c[i+1][0]-c[i-1][0],c[i+1][1]-c[i-1][1]; l=hyp(dx,dy); nx,ny=-dy/l,dx/l; ok=0
        for g in (-1,1):
            x,y=c[i][0]+nx*g*19.5,c[i][1]+ny*g*19.5
            if special(x,y) or near(GRID,x,y,15.4) or near(RG_,x,y,16.2): continue
            yaw=math.degrees(math.atan2(-ny*g,-nx*g))+90; z=min(gh(x+a,y+b) for a in (-6,0,6) for b in (-6,0,6))-.1; GRID[int(x//16),int(y//16)].append((x,y)); HP.append((x,y,yaw)); ok=1; q=RC.random(); pl(RC.choice(B1) if q<.5 else RC.choice(B2) if q<.72 else RC.choice(B3),x,y,yaw,1,z); pl(RC.choice(YD),x,y,yaw,1,z+.12)
            if RC.random()<.5: X=x+math.cos(rad(yaw+45))*11.6; Y=y+math.sin(rad(yaw+45))*11.6; near(RG_,X,Y,9) or pl(RC.choice(TR),X,Y,RC.uniform(0,360),RC.uniform(.6,.9))
            if RC.random()<.22: pl(RC.choice(CARS),c[i][0]+nx*g*3.6,c[i][1]+ny*g*3.6,yaw+90,1,gh(c[i][0]+nx*g*3.6,c[i][1]+ny*g*3.6)+.2)
            if RC.random()<.5: X,Y=c[i][0]+nx*g*6.6+dx/l*8,c[i][1]+ny*g*6.6+dy/l*8; pl(LP,X,Y,yaw-90,1); LPOS.append((X,Y))
        acc=0 if ok else 12
print("houses on the hills:",len(HP)); c=0
while c<1100:
    a=RC.uniform(0,math.tau); r=RC.uniform(165,720); x,y=r*math.cos(a),r*math.sin(a)
    if max(abs(x),abs(y))<152 or hyp(x-LAKE[0],y-LAKE[1])<LAKE[2]*1.14 or hyp(x-HILL[0],y-HILL[1])<60 and y>HILL[1]-14 or hyp(x-HILL[0],y-HILL[1])<12 or hyp(x-MUG[0],y-MUG[1])<30 or hyp(x-262,y+44)<30 or near(RG_,x,y,9.5) or near(GRID,x,y,11): continue
    if abs(x)<16 and 200<abs(y)<300: continue
    c+=1; pl((VPN+TR)[RC.randrange(5)],x,y,RC.uniform(0,360),RC.uniform(.8,1.6),gh(x,y)-.3)
# flowers on the swing hill
FLW=[]
def flw(m):
    def f(): bx((0,0,.35),(.07,.07,.7),PINE2,bev=.01); [ball((.17*math.cos(a),.17*math.sin(a),.75),.13,m,seg=8) for a in (0,1.26,2.5,3.8,5)]; ball((0,0,.79),.11,YEL,seg=8)
    return group("flw",f)
FLW=[flw(M(c,.7)) for c in ((255,120,150),(255,255,255),(150,120,240))]; [setattr(o,"location",(0,0,-500)) for o in FLW]
for k in range(170):
    a,r=RC.uniform(0,math.tau),RC.uniform(7,44); x,y=HILL[0]+r*math.cos(a),HILL[1]+r*math.sin(a); pl(FLW[k%3],x,y,k*40,RC.uniform(.9,1.5))
# glow on the ground under lamps, only at night
NG=coll("NightGlow"); cur[0]=NG; PL2=None
for x,y in LPOS:
    q=link(PL.copy()); q.location=(x-(1.8 if x%70<35 else -1.8)*-1,y,.34); q.scale=(6.5,6.5,1); q.visible_shadow=False
cur[0]=sc.collection
tick("town"); BTL=bpy.context.view_layer.layer_collection.children["BigTown"]; BTL.exclude=True
# ------------------------------------------------ the swings
SWZ=gh(*HILL); SWX=(-2.5,2.5)
def frame():
    w=M((214,70,70),.4,coat=.6); [limb((s*7,y,0),(s*6.3,0,10.6),.5,w) for s in (-1,1) for y in (-3.4,3.4)]; bx((0,0,10.6),(13.6,.55,.55),w)
FRAME=G_("frame",frame)
def seat(): [limb((x,0,0),(x,0,-7.6),.13,TRIM) for x in (-1.55,1.55)]; bx((0,0,-7.7),(3.4,1.3,.28),WOOD)
SEAT=[G_("seat",seat)]; SEAT.append(prop(link(SEAT[0].copy())))
def swingset(): put(FRAME,(HILL[0],HILL[1],SWZ))
def swing(i,th): put(SEAT[i],(HILL[0]+SWX[i],HILL[1],SWZ+10.5),(th,0,0))     # + = forward, toward the town
LEANS=1
def sit(a,i,th,**k):      # a person on swing i
    swing(i,th); t=rad(th); L=7.45; p=V((HILL[0]+SWX[i],HILL[1]+L*math.sin(t)-.1,SWZ+10.5-L*math.cos(t))); ln=k.pop("lean",0)-th; l=rad(ln); k.setdefault("arms",((158,9),(158,9))); k.setdefault("legs",(78,78)); k.setdefault("yaw",180)
    kk=k.get("k") or a.k; a.pose((p.x,p.y+2*kk*math.sin(l)*1,p.z-2*kk*math.cos(l)),lean=LEANS*ln,**k)
# ------------------------------------------------ Grandpa: bald on top, white hair at the sides, big white moustache, round glasses, wine-red cardigan
R1["Grandpa"]=dict(skin="PALE",shirt=NS+"grandshirt.png",pants=NS+"grandpants.png",acc=[])
def dress_grandpa(a):
    W_=M((246,246,250),.9,bump=(6,.5)); N_=a.neck; r=random.Random(3); o=[]
    for g in (-1,1): o+=[ball((g*(.60+.06*r.random()),.02+.15*i-.12,.72+.16*(i%3)),.23,W_,(.8,1,1),N_,16) for i in range(5)]
    o+=[ball((.62*math.sin(t),.60*math.cos(t),.62+.14*(i%2)),.24,W_,(1,1,1),N_,16) for i,t in enumerate((-1.2,-.8,-.4,0,.4,.8,1.2))]
    for g in (-1,1): o+=[ball((g*.13,-.66,.46),.15,W_,(1.05,.6,.72),N_,16),ball((g*.32,-.61,.43),.12,W_,(1.25,.6,.62),N_,16),ball((g*.46,-.53,.45),.08,W_,(1.2,.7,.6),N_,12)]
    for g in (-1,1):
        q=18; f=lambda b:(g*.235+.185*math.cos(b),-.66+.03*abs(g*.235+.185*math.cos(b))*4,.765+.185*math.sin(b)); o+=[limb(f(k/q*math.tau),f((k+1)/q*math.tau),.045,GOLD,N_) for k in range(q)]; o.append(limb((g*.42,-.60,.78),(g*.62,-.1,.8),.045,GOLD,N_))
    o.append(limb((-.05,-.67,.79),(.05,-.67,.79),.045,GOLD,N_)); a.all+=o; a.show(False)
Actor("Grandpa"); dress_grandpa(ACT["Grandpa"])
def cane(): limb((0,0,0),(0,0,2.9),.17,WOOD); [limb((0,-.35+.35*math.cos(t),2.9+.35*math.sin(t)),(0,-.35+.35*math.cos(t+.4),2.9+.35*math.sin(t+.4)),.17,WOOD) for t in [i*.4 for i in range(8)]]
CANE=G_("cane",cane)
def mailcap(): cone((0,-.45,3.6),.95,.55,M((44,84,170),.6),.85,24,smooth=True); cone((0,-.45,3.95),.9,.25,M((44,84,170),.6),.6,24,smooth=True); bx((0,-1.35,3.42),(1.3,.8,.12),INK,(rad(10),0,0)); bx((0,-1.34,3.68),(.5,.1,.3),GOLD)
def mailbag(): bx((1.05,.5,1.3),(.5,1.5,1.3),M((44,84,170),.7),bev=.15); bx((1.0,.5,2.05),(.4,1.3,.5),TRIM,(0,rad(12),0)); limb((1.1,.5,1.9),(-.8,.2,2.15),.16,INK)
def doglegs(): [bx((x,y,.45),(.55,.55,1.1),FUR,bev=.14) for x in (-.5,.5) for y in (-.35,1.1)]; ball((0,1.5,1.9),.3,FUR2,(.8,1.6,.8))
DLEG=G_("doglegs",doglegs)
MCAP,MBAG=G_("mcap",mailcap),G_("mbag",mailbag)
# ------------------------------------------------ sky: colours from low to high, sun glow, stars
def nsky():
    m=bpy.data.materials.new("ns"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; Lk=nt.links.new; o=N("ShaderNodeOutputMaterial"); g=N("ShaderNodeNewGeometry"); nr=N("ShaderNodeVectorMath"); nr.operation="NORMALIZE"; Lk(g.outputs["Position"],nr.inputs[0]); s=N("ShaderNodeSeparateXYZ"); Lk(nr.outputs[0],s.inputs[0]); r=N("ShaderNodeValToRGB"); e=r.color_ramp.elements; e[0].position=.02; e[1].position=.75; e.new(.28); r.color_ramp.interpolation="EASE"; Lk(s.outputs[2],r.inputs[0])
    d=N("ShaderNodeVectorMath"); d.operation="DOT_PRODUCT"; Lk(nr.outputs[0],d.inputs[0]); pw=N("ShaderNodeMath"); pw.operation="POWER"; pw.inputs[1].default_value=14; mx=N("ShaderNodeMath"); mx.operation="MAXIMUM"; mx.inputs[1].default_value=0; Lk(d.outputs["Value"],mx.inputs[0]); Lk(mx.outputs[0],pw.inputs[0]); gl=N("ShaderNodeMix"); gl.data_type="RGBA"; gl.blend_type="ADD"; Lk(pw.outputs[0],gl.inputs[0]); Lk(r.outputs[0],gl.inputs[6])
    v=N("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value=46; Lk(nr.outputs[0],v.inputs["Vector"]); a=N("ShaderNodeMapRange"); a.inputs[1].default_value=.02; a.inputs[2].default_value=.085; a.inputs[3].default_value=1; a.inputs[4].default_value=0; Lk(v.outputs["Distance"],a.inputs[0]); cu=N("ShaderNodeMath"); cu.operation="MULTIPLY"; Lk(a.outputs[0],cu.inputs[0]); rn=N("ShaderNodeMath"); rn.operation="POWER"; rn.inputs[1].default_value=2.5; sp=N("ShaderNodeSeparateColor"); Lk(v.outputs["Color"],sp.inputs[0]); Lk(sp.outputs[0],rn.inputs[0]); Lk(rn.outputs[0],cu.inputs[1]); st=N("ShaderNodeMath"); st.operation="MULTIPLY"; Lk(cu.outputs[0],st.inputs[0]); ad=N("ShaderNodeMix"); ad.data_type="RGBA"; ad.blend_type="ADD"; ad.inputs[7].default_value=(.85,.92,1,1); ad.clamp_factor=False; Lk(st.outputs[0],ad.inputs[0]); Lk(gl.outputs[2],ad.inputs[6])
    em=N("ShaderNodeEmission"); Lk(ad.outputs[2],em.inputs[0]); Lk(em.outputs[0],o.inputs[0]); m.cycles.emission_sampling="NONE"; return m,r,d,gl,st
bpy.ops.mesh.primitive_uv_sphere_add(radius=1400,segments=64,ring_count=32); NSKY=take(); NSKY.visible_shadow=NSKY.visible_diffuse=False; _m,nr_,nd_,ng_,ns_=nsky(); NSKY.data.materials.append(_m); NSKY.data.polygons.foreach_set("use_smooth",[True]*len(NSKY.data.polygons)); prop(NSKY)
MOON=prop(ball((0,0,0),1,flat((255,246,220),2.2),seg=32)); MOON.visible_shadow=False
def skyc3(a,b,c,sun_=(0,1,.1),sc_=(0,0,0),stars=0):
    for e,q in zip(nr_.color_ramp.elements,(a,b,c)): e.color=(*q,1)
    nd_.inputs[1].default_value=V(sun_).normalized(); ng_.inputs[7].default_value=(*sc_,1); ns_.inputs[1].default_value=stars
def glow(m,k): m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=k
LIT=[WIN,SHOPW,LAMPM,BULBS]
def bigtown(mood="day",T=0,clouds=1):
    BT.hide_render=False; NG.hide_render=mood not in ("night",); NSKY.hide_render=False
    if mood=="day": sun(3.9,(1,.88,.70),(50,6,36),.03); world((.38,.58,.98),.62); skyc3((.70,.88,1),(.30,.60,1),(.07,.28,.82),(-.5,.6,.5),(.25,.2,.1)); g=(.35,.55,.4,.6)
    if mood=="dusk": sun(3.1,(1,.56,.30),(74,0,-34),.03); world((.50,.34,.62),.60); skyc3((1,.50,.22),(.93,.30,.36),(.17,.13,.46),(-.55,1,.10),(1,.55,.18)); g=(1.6,1.8,4,4)
    if mood=="night": sun(.62,(.46,.60,1),(42,-10,28),.02); world((.055,.085,.27),.85); skyc3((.10,.12,.36),(.035,.055,.22),(.008,.014,.085),stars=3.2); g=(2.6,3.0,11,9); put(MOON,(-360,900,520),(0,0,0),46)
    if mood=="late": sun(1.3,(.80,.50,.72),(64,0,-34),.03); world((.20,.17,.44),.75); skyc3((.80,.34,.42),(.26,.16,.48),(.035,.035,.18),(-.4,1,.02),(.5,.2,.1),1.2); g=(2.4,2.8,9,8)
    if mood=="grey": sun(1.5,(.80,.88,1),(40,0,30),.2); world((.46,.55,.74),.75); skyc3((.74,.80,.90),(.56,.66,.84),(.34,.46,.70)); g=(.5,.7,.8,1)
    if mood=="weird": sun(1.7,(.90,.66,1),(48,8,38),.05); world((.34,.26,.74),.78); skyc3((1,.46,.62),(.42,.18,.66),(.05,.03,.24),(0,1,.3),(.3,.1,.4),1.6); g=(2,2.4,6,6)
    if mood=="dawn": sun(2.6,(1,.74,.58),(68,0,40),.04); world((.50,.52,.86),.62); skyc3((1,.72,.52),(.62,.62,.90),(.20,.34,.78),(.6,.8,.1),(.7,.4,.2)); g=(1,1.2,2,2)
    for m,k in zip(LIT,g): glow(m,k)
    if clouds:
        for i,o in enumerate(VC): a=i*2.4; put(o,(-620+i*96+T*2.4,430+230*math.sin(a),190+50*math.sin(a*1.7)),(0,0,i*30),2.7+.8*math.sin(a))
def townoff():
    BT.hide_render=NG.hide_render=True
    for o in FAR: o.hide_render=True
BTL.exclude=False; tick("rest"); print("big town:",len(BT.objects),"things")

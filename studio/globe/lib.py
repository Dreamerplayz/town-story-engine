# The Snow Globe: characters, places, light and camera for Blender (path traced). film.py holds the shots.
import bpy,json,math,os,random,time
import numpy as np
from mathutils import Vector as V, Matrix as Mx, noise as Nz
SC="/tmp/claude-0/s/579139748297/scratchpad/"; FACES=SC+"ct/faces/"; HERE=os.path.dirname(os.path.abspath(__file__)); FONT=os.path.join(HERE,"../../assets/fonts/Montserrat-900.ttf")
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; random.seed(7); rad=math.radians
lin=lambda c:tuple(((x/255+.055)/1.055)**2.4 for x in c); mix=lambda a,b,u:a+(b-a)*u; cl=lambda u:max(0,min(1,u)); ease=lambda u:(lambda x:x*x*(3-2*x))(cl(u)); out=lambda u:1-(1-cl(u))**3
def back(u): u=cl(u); return 1+2.7*(u-1)**3+1.7*(u-1)**2
def coll(n): c=bpy.data.collections.new(n); sc.collection.children.link(c); return c
TOWN,ROOM,GLOBE=coll("Town"),coll("Room"),coll("Globe"); cur=[sc.collection]
def link(o): cur[0].objects.link(o); return o
def take(): 
    o=bpy.context.object
    for c in list(o.users_collection): c.objects.unlink(o)
    return link(o)
def M(c,rough=.7,glow=0,metal=0,coat=0,bump=None,spec=.3):
    m=bpy.data.materials.new("q"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*lin(c),1); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal; b.inputs["Coat Weight"].default_value=coat; b.inputs["Specular IOR Level"].default_value=spec
    if glow: b.inputs["Emission Color"].default_value=(*lin(c),1); b.inputs["Emission Strength"].default_value=glow; m.cycles.emission_sampling="NONE"
    if bump:
        n=nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=bump[0]; n.inputs["Detail"].default_value=5; t=nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(t.outputs["Object"],n.inputs["Vector"]); k=nt.nodes.new("ShaderNodeBump"); k.inputs["Strength"].default_value=bump[1]; nt.links.new(n.outputs[0],k.inputs["Height"]); nt.links.new(k.outputs[0],b.inputs["Normal"])
    return m
def flat(c,k=1):
    m=bpy.data.materials.new("f"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new("ShaderNodeOutputMaterial"); e=nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value=(*lin(c),1); e.inputs[1].default_value=k; nt.links.new(e.outputs[0],o.inputs[0]); m.cycles.emission_sampling="NONE"; return m
def tmat(img,col,over=None):
    m=bpy.data.materials.new("t"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=.75; b.inputs["Specular IOR Level"].default_value=.15; last=None
    for im in [i for i in (img,over) if i]:
        t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(im,check_existing=True); x=nt.nodes.new("ShaderNodeMix"); x.data_type="RGBA"; x.inputs[6].default_value=(*col,1)
        if last: nt.links.new(last,x.inputs[6])
        nt.links.new(t.outputs["Alpha"],x.inputs[0]); nt.links.new(t.outputs["Color"],x.inputs[7]); last=x.outputs[2]
    if last: nt.links.new(last,b.inputs["Base Color"])
    else: b.inputs["Base Color"].default_value=(*col,1)
    return m
def mesh(v,f,u,m,smooth=False,parent=None):
    me=bpy.data.meshes.new("x"); me.from_pydata([tuple(map(float,x)) for x in v],[],[tuple(map(int,x)) for x in f])
    if u is not None:
        l=me.uv_layers.new()
        for p in me.polygons:
            for k in p.loop_indices: l.data[k].uv=tuple(u[me.loops[k].vertex_index])
    if smooth: me.polygons.foreach_set("use_smooth",[True]*len(me.polygons))
    me.materials.append(m); o=link(bpy.data.objects.new("x",me)); o.parent=parent; return o
def E(p=(0,0,0),parent=None): o=link(bpy.data.objects.new("e",None)); o.location=p; o.parent=parent; return o
def bx(p,s,m,rot=(0,0,0),bev=.08,par=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p,rotation=rot); o=take(); o.data.transform(Mx.Diagonal((*s,1))); b=o.modifiers.new("b","BEVEL"); b.width=min(bev,min(s)*.45); b.segments=2; o.data.materials.append(m); o.parent=par; return o
def ball(p,r,m,s=(1,1,1),par=None,seg=24): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p,segments=seg,ring_count=seg//2); o=take(); o.scale=s; o.data.materials.append(m); o.data.polygons.foreach_set("use_smooth",[True]*len(o.data.polygons)); o.parent=par; return o
def cone(p,r,h,m,r2=0,n=9,rot=(0,0,0),par=None,smooth=False):
    bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=h,location=p,vertices=n,rotation=rot); o=take(); o.data.materials.append(m); o.parent=par
    if smooth: o.data.polygons.foreach_set("use_smooth",[True]*len(o.data.polygons)); e=o.modifiers.new("s","EDGE_SPLIT"); e.split_angle=rad(40)
    return o
def limb(a,b,w,m,par=None): a,b=V(a),V(b); v=b-a; o=bx((a+b)/2,(w,w,v.length),m,(0,0,0),w*.2,par); o.rotation_euler=v.to_track_quat("Z","Y").to_euler(); return o
def text(s,p,size,m,rot=(math.pi/2,0,0),par=None): c=bpy.data.curves.new("t","FONT"); c.body=s; c.size=size; c.font=bpy.data.fonts.load(FONT,check_existing=True); c.align_x="CENTER"; c.align_y="CENTER"; c.extrude=.01; c.materials.append(m); o=link(bpy.data.objects.new("t",c)); o.location=p; o.rotation_euler=rot; o.parent=par; return o
def join(objs,name):      # many parts -> one object (fast to draw), its own zero point kept
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); vs=[];fs=[];mi=[];sm=[];mats=[];n=0
    for o in objs:
        me=o.evaluated_get(dg).to_mesh(); W=o.matrix_world; vs+= [tuple(W@v.co) for v in me.vertices]; ids=[]
        for s in (o.data.materials or []): ids.append(mats.index(s) if s in mats else (mats.append(s) or len(mats)-1))
        for p in me.polygons: fs.append(tuple(i+n for i in p.vertices)); mi.append(ids[min(p.material_index,len(ids)-1)]); sm.append(p.use_smooth)
        n+=len(me.vertices); o.evaluated_get(dg).to_mesh_clear()
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); [me.materials.append(m) for m in mats]; me.polygons.foreach_set("material_index",mi); me.polygons.foreach_set("use_smooth",sm); me.update(); r=link(bpy.data.objects.new(name,me))
    for o in objs: bpy.data.objects.remove(o)
    return r
def group(name,fn):       # build something at zero, get it as one object
    old=set(bpy.data.objects); fn(); return join([o for o in bpy.data.objects if o not in old and o.type!="EMPTY"],name)
# ---------------------------------------------------------------- characters
SK=dict(PALE=(232,184,146),TAN=(204,152,102),BROWN=(112,68,42)); R1=json.load(open(SC+"cast/ready.json")); R1.update({"Kid":json.load(open(SC+"castt/ready.json"))["Kid"],"Mom":json.load(open(SC+"castc/ready.json"))["Mom"]})
FR=dict(T=dict(F=(231,74,128,128),R=(165,74,64,128),L=(361,74,64,128)),A=dict(F=(217,355,64,128),L=(19,355,64,128),R=(151,355,64,128)),B=dict(F=(308,355,64,128),L=(374,355,64,128),R=(506,355,64,128)))
def cloth(cz,w,r,m,par):
    x0,x1,z0,z1,d=-w/2,w/2,cz-1,cz+1,.5; W=[];F=[];U=[]
    def q(P,r): 
        i=len(W); W.extend(P); F.append((i,i+1,i+2,i+3)); x,y,a,b=r; U.extend([(x/585,1-(y+b)/559),((x+a)/585,1-(y+b)/559),((x+a)/585,1-y/559),(x/585,1-y/559)])
    q([(x0,-d,z0),(x1,-d,z0),(x1,-d,z1),(x0,-d,z1)],r["F"]); q([(x1,-d,z0),(x1,d,z0),(x1,d,z1),(x1,-d,z1)],r["L"]); q([(x0,d,z0),(x0,-d,z0),(x0,-d,z1),(x0,d,z1)],r["R"]); q([(x1,d,z0),(x0,d,z0),(x0,d,z1),(x1,d,z1)],(r["F"][0]+2,r["F"][1]+2,6,r["F"][3]-4)); q([(x0,-d,z1),(x1,-d,z1),(x1,d,z1),(x0,d,z1)],r["F"][:2]+(1,1)); q([(x0,d,z0),(x1,d,z0),(x1,-d,z0),(x0,-d,z0)],(r["F"][0],r["F"][1]+r["F"][3]-2,1,1))
    return mesh(W,F,U,m,False,par)
fm={}
def facemat(name,skin):
    k=(name,skin)
    if k not in fm: fm[k]=tmat(FACES+name+".png",lin(SK[skin]))
    return fm[k]
ACT={}; NOW=[0]
class Actor:
    def __init__(s,key,look=None,scale=1):
        r=R1[look or key]; s.skin=r["skin"]; c=lin(SK[s.skin]); ACT[key]=s; s.k=scale; s.ph=len(ACT)*1.7; s.root=E(); s.root.rotation_mode="XYZ"; s.body=E((0,0,3),s.root); s.neck=E((0,0,1),s.body)
        sm,pm=tmat(r["shirt"],c),tmat(r["pants"],c); cloth(0,2,FR["T"],tmat(r["pants"],c,r["shirt"]),s.body)
        s.arm=[E((x,0,.5),s.body) for x in (-1.52,1.52)]; s.leg=[E((x,0,-1),s.body) for x in (-.5,.5)]
        for i,j in enumerate(("A","B")): cloth(-.5,1,FR[j],sm,s.arm[i]); cloth(-1,1,FR[j],pm,s.leg[i])
        bpy.ops.mesh.primitive_cylinder_add(radius=.6,depth=1.2,vertices=36,location=(0,0,.6)); h=take(); b=h.modifiers.new("b","BEVEL"); b.width=.18; b.segments=4; h.data.materials.append(tmat(None,c)); h.data.polygons.foreach_set("use_smooth",[True]*len(h.data.polygons)); h.parent=s.neck
        n=20; W=[];U=[]
        for a in range(n+1):
            t=rad(-58+116*a/n)
            for z in (0,1): W.append((.607*math.sin(t),-.607*math.cos(t),1.2*z)); U.append((a/n,z))
        s.face=mesh(W,[(2*a,2*a+2,2*a+3,2*a+1) for a in range(n)],U,facemat("smile",s.skin),True,s.neck)
        s.acc=[]
        for p in r["acc"] or ([SC+"castc/a91293920750935.npz"] if key=="Mom" and os.path.exists(SC+"castc/a91293920750935.npz") else []):
            a=np.load(p); q=a["v"]; at={"HatAttachment":1.2,"HairAttachment":1.2,"FaceCenterAttachment":.6,"FaceFrontAttachment":.6}.get(str(a["at"]),1.2); uv=a["u"].copy(); uv[:,1]=1-uv[:,1]; s.acc.append(mesh(np.stack([-q[:,0],q[:,2],q[:,1]+at],1),a["f"],uv,tmat(str(a["t"]) or None,(.6,.6,.6)),True,s.neck))
        s.all=[o for o in s.root.children_recursive if o.type=="MESH"]; s.held=[]; s.show(False)
    def show(s,on):
        for o in s.all: o.hide_render=not on
        if not on:
            for o in s.held: o.hide_render=True
    def pose(s,p,yaw=0,face="smile",arms=((0,4),(0,4)),legs=(0,0),head=(0,0,0),lean=0,roll=0,up=0,sq=1,k=None,T=0):     # arms: (forward, outward) degrees ; head: (up, turn, tilt)
        s.show(True); k=k or s.k; s.root.location=p; s.root.rotation_euler=(rad(-lean),rad(roll),rad(yaw)); s.root.scale=(k/sq**.5,k/sq**.5,k*sq); s.body.location=(0,0,3+up)
        for a,q,g in zip(s.arm,arms,(1,-1)): a.rotation_euler=(rad(q[0])*-1,rad(q[1])*g,rad(q[2])*g if len(q)>2 else 0)     # a third number turns the arm inward
        for l,f in zip(s.leg,legs): l.rotation_euler=(rad(-f),0,0)
        s.neck.rotation_euler=(rad(-head[0]),rad(head[2]),rad(head[1]))
        w=NOW[0]*2.2+s.ph; s.neck.rotation_euler[1]+=rad(1.6*math.sin(w)); s.body.location.z+=.02*math.sin(w*1.3)
        if face.endswith("~"): j=abs(math.sin(T*9.5)); s.body.location.z+=.07*j; s.neck.rotation_euler[0]-=rad(4*j); face=face[:-1]+("_flat","_talk","_o","_talk")[int(T*9.5)%4]
        s.face.data.materials[0]=facemat(face,s.skin)
    def walk(s,p,yaw,T,speed=9,amp=38,**k):
        w=math.sin(T*speed); k.setdefault("arms",((w*amp,5),(-w*amp,5))); s.pose(p,yaw,legs=(-w*amp,w*amp),up=abs(math.cos(T*speed))*.16-.05,T=T,**k)
# ---------------------------------------------------------------- the town
SNOW=M((232,240,255),.6,bump=(1.3,.22)); SNOWP=M((206,218,242),.6,bump=(2.2,.35)); WOOD=M((140,84,48),.45,coat=.2); INK=M((26,28,40),.35,metal=.5); WARM=M((255,186,92),.4,3.2); TRIM=M((245,245,250),.5); PINE=M((30,92,76),.8); PINE2=M((40,112,84),.8)
RG=95; CZ=22; RR=math.sqrt(RG*RG-CZ*CZ)
def gz(x,y):
    d=math.hypot(x,y)/RR; z=.7*Nz.noise(V((x*.055,y*.055,3)))+.22*Nz.noise(V((x*.2,y*.2,9))); z*=cl((abs(x)-4)/6) if y>-52 else .5; return z+max(0,d-.93)**2*330*.6
def ground():
    n=150; W=[];F=[]
    for i in range(n+1):
        for j in range(n+1):
            x,y=(i/n*2-1),(j/n*2-1); m=max(abs(x),abs(y)); q=math.hypot(x,y) or 1; x,y=x*m/q*RR,y*m/q*RR; W.append((x,y,gz(x,y)))
    mesh(W,[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)],None,SNOW,True)
def house(c,kind=0,lit=True,roof=(74,56,72)):
    def f():
        w=M(c,.75); r=M(roof); win=WARM if lit else M((54,72,110),.15); bx((0,0,5),(13,11,10),w,bev=.15); bx((0,0,.3),(14,12,1),M((120,116,130)))
        a=rad(40); L=8.9
        for s in (-1,1): bx((s*3.45,0,12.6),(L,12.6,.5),r,(0,s*a,0),.05); bx((s*3.55,0,13.05),(L+.3,13,.75),SNOW,(0,s*a,0),.35)
        W=[(-6.2,y,10) for y in (-5.4,5.4)]+[(6.2,y,10) for y in (-5.4,5.4)]+[(0,y,15.2) for y in (-5.4,5.4)]; mesh(W,[(0,2,4),(1,5,3)],None,w)
        for x,z in ((-3.6,7.6),(3.6,7.6),(-3.6,3.4)): bx((x,-5.5,z),(3,.3,2.9),TRIM); bx((x,-5.62,z),(2.4,.2,2.3),win,bev=.02); bx((x,-5.75,z),(.16,.1,2.3),TRIM,bev=.01); bx((x,-5.75,z),(2.4,.1,.16),TRIM,bev=.01); bx((x,-5.95,z-1.45),(3.3,1,.35),SNOW,bev=.15)
        bx((3.4,-5.5,2.7),(3,.3,5.3),TRIM); bx((3.4,-5.65,2.6),(2.4,.25,4.8),M(((178,52,52),(62,104,92),(190,130,50))[kind%3])); ball((4.3,-5.85,2.5),.16,M((230,190,90),.2,metal=1)); bx((3.4,-6.6,.45),(4,2.4,.7),SNOW,bev=.25); bx((-3.4,2,15),(1.6,1.6,4.6),M((150,82,70))); bx((-3.4,2,17.4),(2,2,.6),SNOW,bev=.25)
    return group("house",f)
def pine(h):
    def f():
        bx((0,0,h*.1),(.9,.9,h*.24),M((86,56,44)))
        for i in range(3): r=h*(.3-.07*i); z=h*(.3+.25*i); cone((0,0,z),r,h*.36,PINE if i%2 else PINE2); cone((0,0,z+h*.1),r*.72,h*.21,SNOW)
    return group("pine",f)
def lamppost():
    def f(): bx((0,0,3.4),(.3,.3,6.8),INK); bx((0,0,.3),(.9,.9,.6),INK); bx((0,0,6.8),(1.2,1.2,.16),INK); bx((0,0,7.45),(.86,.86,1.1),M((255,190,96),.4,7),bev=.05); cone((0,0,8.3),1.05,.7,SNOW,n=4,rot=(0,0,math.pi/4))
    return group("lamp",f)
def dup(o,p,yaw=0,s=1): q=link(o.copy()); q.location=p; q.rotation_euler=(0,0,rad(yaw)); q.scale=(s,s,s); return q
cur[0]=TOWN; ground(); HOUSES=[]; cols=[((214,120,96),1),((236,196,120),1),((120,168,140),1),((196,132,170),1),((226,160,96),0),((150,140,196),1)]
for i,(x,y) in enumerate(((-23,30),(23,30),(-23,8),(-23,-14),(23,-14),(-20,-38))):
    h=house(cols[i][0],i,cols[i][1],((74,56,72),(60,70,96),(92,58,52))[i%3]); h.location=(x,y,gz(x,y)-.3); h.rotation_euler=(0,0,rad(90 if x<0 else -90)); h["y"]=h.rotation_euler[2]; HOUSES.append(h)
MH=(23,8); MAYH=house((56,120,226),0,True,(52,60,92)); MAYH.location=(*MH,0); MAYH.rotation_euler=(0,0,rad(-90)); HOUSES.append(MAYH)
def msnow():
    for x,z,w,h in ((0,5.2,13.4,.1),): pass
    bx((-3.4,-5.9,5.4),(6.9,1.1,9.6),SNOW,bev=.5); bx((1.2,-5.9,7.6),(3,1.1,5.4),SNOW,bev=.5); bx((5.9,-5.9,5),(1.5,1.1,9.8),SNOW,bev=.4); bx((3.4,-5.9,8.3),(4.6,1,3.4),SNOW,bev=.5); bx((-6.7,0,5),(1,11.6,9.8),SNOW,bev=.4); bx((6.7,0,5),(1,11.6,9.8),SNOW,bev=.4)
MSNOW=group("msnow",msnow); MSNOW.location=(*MH,0); MSNOW.rotation_euler=(0,0,rad(-90))
def school():
    b=M((196,92,78),.8); bx((0,0,7),(40,12,14),b); bx((0,-1,9),(12,13,18),M((226,206,180))); bx((0,-1,18.4),(13,14,1),SNOW,bev=.4); bx((0,0,14.5),(41,13,1.1),SNOW,bev=.45); bx((0,-7.7,2.8),(5,.3,5.6),M((70,90,130))); bx((0,-7.7,12.6),(10.5,.3,2.6),M((250,240,220))); text("SCHOOL",(0,-7.9,12.6),2,M((40,50,90)))
    for x in (-15.5,-9.5,9.5,15.5):
        for z in (4,10): bx((x,-6.05,z),(3.8,.3,3.4),TRIM); bx((x,-6.2,z),(3.2,.2,2.8),WARM if z>5 else M((60,80,120),.15),bev=.02)
SCHOOL=group("school",school); SCHOOL.location=(0,58,0)
P=[pine(h) for h in (9,12,15)]
for o in P: o.location=(0,0,-60)
for k in range(64):
    a,r=random.uniform(0,2*math.pi),random.uniform(40,85); x,y=r*math.cos(a),r*math.sin(a)
    if abs(x)<27 and y>-50 or (abs(x)<37 and y<=-44) or abs(x)<24 and y>45: continue
    dup(P[k%3],(x,y,gz(x,y)-.2),random.uniform(0,360),random.uniform(.8,1.3))
for x,y,s in ((-14,19,.8),(14,19,.75),(-14,-3,.7),(13.5,-25,.8),(-13,-26,.7),(26,-36,1.1)): dup(P[k%3],(x,y,gz(x,y)-.1),x*9,s)
L0=lamppost(); LAMPS=[(-7.5,-32),(7.5,-20),(-7.5,-8),(7.5,4),(-7.5,16),(7.5,28),(-7.5,40)]; L0.location=(*LAMPS[0],0)
for p in LAMPS[1:]: dup(L0,(*p,0))
def sign(): bx((-2.6,0,2.2),(.4,.4,4.6),WOOD); bx((2.6,0,2.2),(.4,.4,4.6),WOOD); bx((0,-.1,4),(6.8,.35,3.4),M((236,214,170))); text("LAST HOUSE",(0,-.32,4.75),.92,M((60,40,40))); text("DO NOT PASS!",(0,-.32,3.5),.84,M((205,40,40))); bx((0,-.1,5.85),(7.1,.8,.4),SNOW,bev=.18)
SIGN=group("sign",sign); SIGN.location=(-6.4,-48,0); SIGN.rotation_euler=(0,0,rad(180)); 
def snowman(): ball((0,0,1.2),1.5,SNOW); ball((0,0,3.2),1.1,SNOW); ball((0,0,4.7),.8,SNOW); cone((0,-1.1,4.7),.18,1.1,M((240,130,40)),rot=(math.pi/2,0,0)); [ball((x,-.72,4.95),.11,INK) for x in (-.28,.28)]; [ball((0,-1.02,z),.12,INK) for z in (3,3.5)]; limb((-.9,0,3.5),(-2.4,-.3,4.4),.14,WOOD); limb((.9,0,3.5),(2.4,-.3,4.4),.14,WOOD); cone((0,0,5.8),.7,1.1,INK,.7,20); cone((0,0,5.3),1.1,.12,INK,1.1,20)
SNOWMAN=group("snowman",snowman); SNOWMAN.location=(-10.5,-19,0); SNOWMAN.rotation_euler=(0,0,rad(20))
# STOP in lamps: readable from -Y looking +Y, or from above
LET={"S":["01111","10000","10000","01110","00001","00001","11110"],"T":["11111","00100","00100","00100","00100","00100","00100"],"O":["01110","10001","10001","10001","10001","10001","01110"],"P":["11110","10001","10001","11110","10000","10000","10000"]}
SP=[(-25.5+i*14.2+c*2.3,-57-r*2.3) for i,l in enumerate("STOP") for r,row in enumerate(LET[l]) for c,b in enumerate(row) if b=="1"]
STOP=coll("Stop"); cur[0]=STOP
def pool():
    m=bpy.data.materials.new("p"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new("ShaderNodeOutputMaterial"); e=nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value=(1,.42,.1,1); e.inputs[1].default_value=.9; t=nt.nodes.new("ShaderNodeBsdfTransparent"); a=nt.nodes.new("ShaderNodeAddShader"); g=nt.nodes.new("ShaderNodeTexGradient"); g.gradient_type="QUADRATIC_SPHERE"; c=nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(c.outputs["Object"],g.inputs[0]); k=nt.nodes.new("ShaderNodeMath"); k.operation="MULTIPLY"; k.inputs[1].default_value=.9; nt.links.new(g.outputs[1],k.inputs[0]); nt.links.new(k.outputs[0],e.inputs[1]); nt.links.new(e.outputs[0],a.inputs[0]); nt.links.new(t.outputs[0],a.inputs[1]); nt.links.new(a.outputs[0],o.inputs[0]); m.cycles.emission_sampling="NONE"; return m
POOL=pool(); LAN=M((255,180,80),.4,9)
def lantern(): bx((0,0,.55),(.62,.62,.8),LAN,bev=.06); bx((0,0,.1),(.8,.8,.14),INK); bx((0,0,1),(.8,.8,.12),M((214,140,60),.4,1.6)); cone((0,0,1.22),.5,.36,M((214,140,60),.4,1.6),.1,4,rot=(0,0,math.pi/4))
LANT=group("lantern",lantern); LANT.location=(0,0,-60); SL=[]
bpy.ops.mesh.primitive_plane_add(size=2); PL=take(); PL.data.materials.append(POOL); PL.location=(0,0,-60)
for x,y in SP: a=dup(LANT,(x,y,gz(x,y)),0,1.35); b=dup(PL,(x,y,gz(x,y)+.35),0,2.7); SL.append((a,b))
# ---------------------------------------------------------------- the bedroom (kid sized). The globe stands at zero, its glass has radius 1.6
cur[0]=ROOM; gs=1.6/RG; DT=-CZ*gs-.62        # desk top height below the middle of the town
FL=DT-3.1; W1=M((86,116,176),.85); W2=M((112,142,200),.85)
bx((0,-9,FL-.25),(26,26,.5),M((176,118,72),.35,coat=.4)); 
for i in range(9): bx((-12+i*3,-9,FL+.005),(.05,26,.02),M((120,76,44)),bev=0)
bx((0,2.9,FL+7),(26,.5,14.5),W1); bx((-12.6,-9,FL+7),(.5,26,14.5),W2); bx((12.6,-9,FL+7),(.5,26,14.5),W2); bx((0,-21.6,FL+7),(26,.5,14.5),W1); bx((0,-9,FL+14),(26,26,.5),M((230,232,240)))
bx((0,.4,DT-.2),(11,4.2,.4),WOOD); [bx((x,y,DT-1.75),(.45,.45,3),WOOD) for x in (-5,5) for y in (-1.2,2)]; bx((0,1.9,DT+3.9),(11,1.6,.25),WOOD)
for i,(x,w,h,c) in enumerate(((-4.8,.5,1.7,(210,70,70)),(-4.25,.45,1.9,(70,120,200)),(-3.75,.5,1.6,(240,190,70)),(-3.2,.55,1.8,(90,170,110)),(3.4,.5,1.8,(150,100,200)),(3.95,.5,1.6,(230,120,60)))): bx((x,1.8,DT+4.03+h/2),(w-.05,1.2,h),M(c))
bx((-3.6,1.2,DT+.35),(1.5,1.1,.7),M((90,170,110))); cone((-3.6,1.2,DT+1.1),.5,1,M((210,110,80)),.65,16,smooth=True); [ball((-3.6+dx,1.2,DT+z),r,PINE2) for dx,z,r in ((0,2.1,.6),(-.45,1.8,.4),(.45,1.8,.42))]
bx((7.4,-19.2+0,FL+1.1),(7.2,1,.1),W1,bev=0)
bx((-7.6,-15,FL+1),(6.6,10,1.1),M((214,96,64))); bx((-7.6,-15,FL+1.9),(6,9.4,1),M((245,245,250)),bev=.3); bx((-7.6,-14,FL+2.3),(6.4,7.4,.7),M((60,176,130),.9,bump=(3,.3)),bev=.3); bx((-7.6,-19,FL+2.7),(4.2,1.8,.8),M((250,250,252)),bev=.35); bx((-7.6,-20,FL+2.4),(6.8,.5,4.6),M((214,96,64)))
bx((0,-10,FL+.05),(9,9,.1),M((240,208,110),.95,bump=(6,.4)),bev=.04); bx((0,-10,FL+.08),(7.6,7.6,.1),M((90,160,140),.95,bump=(6,.4)),bev=.04)
bx((2.8,-21.25,FL+4),(4.6,.3,8),M((250,250,252))); bx((2.8,-21.05,FL+3.8),(3.9,.3,7.4),M((230,150,70))); ball((4.3,-20.8,FL+3.7),.2,M((230,200,110),.2,metal=1))
for x,z,c,d in ((-3.2,8.8,(230,96,80),(250,226,190)),(8.4,8.4,(250,190,70),(190,226,250))): bx((x,-21.25,FL+z),(3.6,.2,4.6),M(c)); bx((x,-21.1,FL+z),(3,.2,4),M(d))
def frogpic(x,z): ball((x,-20.95,z),.95,PINE2,(1,.1,.8)); [ball((x+s*.6,-20.9,z+.75),.34,PINE2,(1,.3,1)) or ball((x+s*.6,-20.78,z+.78),.2,TRIM,(1,.3,1)) or ball((x+s*.6,-20.7,z+.78),.1,INK,(1,.3,1)) for s in (-1,1)]
frogpic(-3.2,FL+8.7)
bx((9.6,-13,FL+.2),(1.8,1.8,.4),INK); bx((9.6,-13,FL+3.4),(.22,.22,6.4),INK); cone((9.6,-13,FL+7.3),1.7,1.9,M((255,206,130),.8,1.5),1,28,smooth=True)
def hw(x): bx((x,2.6,DT+6.6),(4.6,.2,4.4),TRIM); WN.append(bx((x,2.48,DT+6.6),(4,.1,3.8),flat((190,220,255),1.6),bev=0)); bx((x,2.4,DT+6.6),(.16,.1,3.8),TRIM); bx((x,2.4,DT+6.6),(4,.1,.16),TRIM)
WN=[]; [hw(x) for x in (-7.6,7.6)]
# the globe's stand (moves with the globe)
cur[0]=GLOBE; GR=E(); cone((0,0,DT+.31),1.55,.62,M((120,66,40),.3,coat=.6),1.28,40,par=GR,smooth=True); bx((0,-1.44,DT+.3),(1.2,.12,.34),M((236,196,100),.25,metal=1),par=GR)
def glass(r,par,ior=1.3):
    m=bpy.data.materials.new("glass"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new("ShaderNodeOutputMaterial"); t=nt.nodes.new("ShaderNodeBsdfTransparent"); t.inputs[0].default_value=(.95,.98,1,1); g=nt.nodes.new("ShaderNodeBsdfGlossy"); g.inputs["Roughness"].default_value=.03; f=nt.nodes.new("ShaderNodeFresnel"); f.inputs[0].default_value=ior; x=nt.nodes.new("ShaderNodeMixShader"); k=nt.nodes.new("ShaderNodeMapRange"); k.inputs[2].default_value=1; k.inputs[4].default_value=.42; nt.links.new(f.outputs[0],k.inputs[0]); nt.links.new(k.outputs[0],x.inputs[0]); nt.links.new(t.outputs[0],x.inputs[1]); nt.links.new(g.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],o.inputs[0]); q=ball((0,0,CZ*(r/RG)),r,m,par=par,seg=80); q.visible_shadow=False; q.visible_diffuse=False; return q
GG=glass(1.6,GR)
# instances: the town for real, the town in the globe, the bedroom for real, the bedroom as a giant's world
cur[0]=sc.collection
def inst(c,par=None): o=link(bpy.data.objects.new("i",None)); o.instance_type="COLLECTION"; o.instance_collection=c; o.parent=par; return o
iT,iS=inst(TOWN),inst(STOP); mT,mS=inst(TOWN,GR2:=E()),inst(STOP,GR2); GR2.scale=(gs,)*3; iR=inst(ROOM); iG=inst(GLOBE)
bigglass=glass(RG,None)
for c in (TOWN,ROOM,STOP,GLOBE): bpy.context.view_layer.layer_collection.children[c.name].exclude=True
# the frosty sky inside the glass, with a hole that can be wiped clean
def dome():
    m=bpy.data.materials.new("sky"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; Lk=nt.links.new; o=N("ShaderNodeOutputMaterial"); g=N("ShaderNodeNewGeometry"); s=N("ShaderNodeSeparateXYZ"); Lk(g.outputs["Position"],s.inputs[0]); r=N("ShaderNodeMapRange"); r.inputs[1].default_value=0; r.inputs[2].default_value=90; r.interpolation_type="SMOOTHSTEP"; Lk(s.outputs[2],r.inputs[0]); c=N("ShaderNodeMix"); c.data_type="RGBA"; Lk(r.outputs[0],c.inputs[0]); e=N("ShaderNodeEmission"); Lk(c.outputs[2],e.inputs[0])
    d=N("ShaderNodeVectorMath"); d.operation="DISTANCE"; Lk(g.outputs["Position"],d.inputs[0]); n=N("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=.8; n.inputs["Detail"].default_value=6; Lk(g.outputs["Position"],n.inputs["Vector"]); a=N("ShaderNodeMath"); a.operation="MULTIPLY_ADD"; a.inputs[1].default_value=2.4; Lk(n.outputs[0],a.inputs[0]); Lk(d.outputs["Value"],a.inputs[2]); q=N("ShaderNodeMath"); q.operation="GREATER_THAN"; Lk(a.outputs[0],q.inputs[0]); t=N("ShaderNodeBsdfTransparent"); x=N("ShaderNodeMixShader"); Lk(q.outputs[0],x.inputs[0]); Lk(t.outputs[0],x.inputs[1]); Lk(e.outputs[0],x.inputs[2]); Lk(x.outputs[0],o.inputs[0]); m.cycles.emission_sampling="NONE"
    b=ball((0,0,CZ),RG-1,m,seg=64); b.visible_shadow=False; b.visible_diffuse=False; b.visible_glossy=False; return b,c,d,q
SKY,skyc,skyd,skyq=dome()
# ---------------------------------------------------------------- snow, stars, light, camera
def flakes(n,box,r0,r1,m):
    W=[];F=[]
    for i in range(n):
        p=V((random.uniform(-.5,.5)*box[0],random.uniform(-.5,.5)*box[1],random.uniform(0,1)*box[2])); r=random.uniform(r0,r1); b=len(W); t=(1+5**.5)/2; k=r/math.sqrt(1+t*t)
        W+=[p+V(q)*k for q in ((-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1))]; F+=[tuple(b+j for j in f) for f in ((0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1))]
    return mesh(W,F,None,m,True)
FM=M((250,252,255),.5,.35); FK=[]; HB=26
for L in range(3):
    a=flakes(150,(46,46,HB),.045,.1,FM); b=link(a.copy()); FK.append((a,b,(4.2,5.4,3.4)[L]))
gf=flakes(150,(2.2,2.2,1.9),.011,.02,FM); gf2=link(gf.copy())
SUN=link(bpy.data.objects.new("s",bpy.data.lights.new("s","SUN"))); AR=[link(bpy.data.objects.new("a",bpy.data.lights.new("a","AREA"))) for _ in range(3)]; PT=[link(bpy.data.objects.new("p",bpy.data.lights.new("p","POINT"))) for _ in range(5)]
wd=bpy.data.worlds.new("w"); sc.world=wd; wd.use_nodes=True; BG=wd.node_tree.nodes["Background"]
cd=bpy.data.cameras.new("c"); cd.sensor_fit="HORIZONTAL"; cd.sensor_width=20; cd.clip_start=.01; cd.clip_end=3000; co=link(bpy.data.objects.new("c",cd)); sc.camera=co; cd.dof.use_dof=True
def cam(p,look,lens=20,ap=.06,focus=None,shake=0,T=0,roll=0):
    p,look=V(p),V(look)
    if shake: p=p+V((math.sin(T*41)+math.sin(T*67),math.sin(T*53+1),math.sin(T*47+2)+math.sin(T*71)))*shake*.5; roll+=math.sin(T*38)*shake*3
    co.location=p; q=(look-p).to_track_quat("-Z","Y"); co.rotation_euler=(q.to_matrix()@Mx.Rotation(rad(roll),3,"Z")).to_euler(); cd.lens=lens; f=focus if isinstance(focus,(int,float)) else (V(focus)-p).length if focus is not None else (look-p).length; cd.dof.focus_distance=f; cd.dof.aperture_fstop=lens/1000/(2*ap)
def sun(e,c,rot,ang=.03): SUN.data.energy=e; SUN.data.color=c; SUN.data.angle=ang; SUN.rotation_euler=[rad(a) for a in rot]; SUN.hide_render=e<=0
def area(i,p,look,e,c,size,sp=180): l=AR[i]; l.data.energy=e; l.data.color=c; l.data.size=size; l.data.spread=rad(sp); l.location=p; l.rotation_euler=(V(look)-V(p)).to_track_quat("-Z","Y").to_euler(); l.hide_render=False
def point(i,p,e,c=(1,.6,.26),size=.4): l=PT[i]; l.data.energy=e; l.data.color=c; l.data.shadow_soft_size=size; l.location=p; l.hide_render=False
def world(c,k): BG.inputs[0].default_value=(*c,1); BG.inputs[1].default_value=k
def sky(a,b): skyc.inputs[6].default_value=(*a,1); skyc.inputs[7].default_value=(*b,1)
def reset():
    for a in ACT.values(): a.show(False)
    for l in AR+PT: l.hide_render=True
    for o in (iT,iS,mT,mS,iR,iG,gf,gf2,bigglass,SKY)+tuple(PROPS): o.hide_render=True
    for a,b,_ in FK: a.hide_render=b.hide_render=True
    for h in HOUSES: h.rotation_euler[0]=h.rotation_euler[1]=0; h.location.z=-.2
    MSNOW.location.z=0; MSNOW.hide_render=False; skyq.inputs[1].default_value=-99; sc.view_settings.exposure=.45
PROPS=[]
def prop(o): PROPS.append(o); o.hide_render=True; return o
def put(o,p,rot=(0,0,0),s=1): o.hide_render=False; o.location=p; o.rotation_euler=[rad(a) for a in rot]; o.scale=(s,s,s) if isinstance(s,(int,float)) else s
def snowfall(c,T,k=1,swirl=0):
    for i,(a,b,v) in enumerate(FK):
        z=(-T*v*k)%HB; w=math.sin(T*.7+i*2)*1.2
        for o,d in ((a,0),(b,-HB)): o.hide_render=False; o.location=(c[0]+w,c[1],c[2]-9+z+d); o.rotation_euler=(swirl*math.sin(T*5+i)*.5,swirl*math.cos(T*4+i)*.5,swirl*T*(3+i)+i)
def town(mood,T=0,glassy=False,stop=0):
    iT.hide_render=False; bigglass.hide_render=not glassy; SKY.hide_render=False
    if mood=="day": sun(3.3,(1,.88,.74),(50,14,34),.05); world((.34,.52,.95),.62); sky((.66,.80,1.0),(.20,.42,.88))
    elif mood=="night": sun(.42,(.42,.6,1),(38,-28,0)); world((.045,.085,.24),.8); sky((.05,.10,.27),(.012,.03,.11))
    elif mood=="sun": sun(5,(1,.78,.52),(58,0,-38),.02); world((.30,.52,1),.62); sky((1.0,.78,.52),(.10,.36,.95))
    if stop:
        iS.hide_render=False
        for i,(a,b) in enumerate(SL): on=i<stop*len(SL); a.hide_render=b.hide_render=not on
def solid(on):      # as a giant's world the bedroom must not block the light
    for o in ROOM.objects:
        if o.type!="EMPTY" and o.visible_shadow!=on: o.visible_shadow=on
def giant(): solid(False); iR.hide_render=False; iR.scale=(1/gs,)*3; iR.location=(0,0,0)
def room(mood,globe=(0,0,0),rot=(0,0,0),stop=False,flake=1,T=0,town_on=True):
    solid(True); iR.hide_render=False; iR.scale=(1,1,1); sun(0,(1,1,1),(0,0,0)); e=V(globe); r=[rad(a) for a in rot]
    iG.hide_render=False; iG.scale=(1,1,1); iG.location=e; iG.rotation_euler=r; GR2.location=e; GR2.rotation_euler=r; mT.hide_render=not town_on; mS.hide_render=not stop
    if stop:
        for a,b in SL: a.hide_render=b.hide_render=False
    if flake:
        for o,d in ((gf,0),(gf2,1.9)): o.hide_render=False; o.location=e+V((0,0,.1)); o.rotation_euler=(flake*math.sin(T*6+d)*.4 if flake>1 else 0,0,T*(flake-1)*5+d)
        gf.location.z-= (T*.35*flake)%.5
    if mood=="night": world((.06,.10,.25),.9); area(0,(9.2,-12.4,FL+7),(0,-6,DT),1700,(1,.66,.36),1.6); area(1,(-6,2,DT+6),(-1,-6,DT),420,(.45,.62,1),3); point(0,(0,.0,.5),7,(1,.62,.3),.5)
    else: world((.5,.62,.9),.55); area(0,(-7.6,2,DT+7),(1,-9,FL+2),1500,(1,.9,.74),3.5); area(1,(7.6,2,DT+7),(0,-9,FL+2),900,(.9,.95,1),3.5)
def setup(w,spp):
    sc.render.engine="CYCLES"; c=sc.cycles; c.samples=spp; c.use_adaptive_sampling=False; c.use_denoising=True; c.denoiser="OPENIMAGEDENOISE"; c.denoising_quality="FAST"; c.max_bounces=3; c.diffuse_bounces=1; c.glossy_bounces=2; c.transparent_max_bounces=16; c.sample_clamp_indirect=3; c.sample_clamp_direct=8; c.caustics_reflective=c.caustics_refractive=False; c.use_light_tree=False; c.seed=3
    sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"; sc.render.resolution_x=w; sc.render.resolution_y=w*16//9; sc.render.use_persistent_data=True; sc.render.image_settings.file_format="JPEG"; sc.render.image_settings.quality=95

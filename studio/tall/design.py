import sys; exec(open(sys.argv[sys.argv.index("--")+1]).read())
from mathutils import Vector as Ve, Matrix as Mx
view=sys.argv[-2]; out=sys.argv[-1]
kid=list(sc.collection.objects)
FOG=(.017,.034,.085); FAR=dict(street=150,face=120)[view]
def m2(c,glow=0,fog=1,rough=.85):
    m=bpy.data.materials.new("q"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*lin(c),1); b.inputs["Roughness"].default_value=rough
    if glow: b.inputs["Emission Color"].default_value=(*lin(c),1); b.inputs["Emission Strength"].default_value=glow
    if fog: fogit(m,fog)
    return m
def fogit(m,k=1):
    nt=m.node_tree; o=nt.nodes["Material Output"]; s=o.inputs[0].links[0].from_socket; cam=nt.nodes.new("ShaderNodeCameraData"); r=nt.nodes.new("ShaderNodeMapRange"); r.inputs[1].default_value=12; r.inputs[2].default_value=FAR; r.inputs[4].default_value=.93*k; r.interpolation_type="SMOOTHSTEP"
    e=nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value=(*FOG,1); x=nt.nodes.new("ShaderNodeMixShader"); nt.links.new(cam.outputs["View Distance"],r.inputs[0]); nt.links.new(r.outputs[0],x.inputs[0]); nt.links.new(s,x.inputs[1]); nt.links.new(e.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],o.inputs[0])
def bx(p,s,m,rot=None,bev=.08):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if rot is not None: o.rotation_mode="QUATERNION"; o.rotation_quaternion=rot
    b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=2; o.data.materials.append(m); return o
def limb(a,b,w,m,d=None): a,b=Ve(a),Ve(b); v=b-a; return bx((a+b)/2,(w,d or w,v.length+w*.5),m,v.to_track_quat("Z","Y"),w*.18)
def ball(p,r,m,s=(1,1,1)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p,segments=40,ring_count=20); o=bpy.context.object; o.scale=s; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
SK=m2((44,52,96)); COAT=m2((22,26,52)); EYE=m2((255,222,120),1.15,.1); INK=m2((8,8,12)); GOLD=m2((190,160,90),.12); TIE=m2((150,30,40)); SHIRT=m2((120,124,140))
G=-3
def head(c,k,down):          # a big Roblox head, small round glasses, two glowing eyes ; looks toward -Y and tips down
    old=set(sc.collection.objects)
    bpy.ops.mesh.primitive_cylinder_add(radius=1.25,depth=2.6,vertices=48,location=(0,0,0)); h=bpy.context.object; b=h.modifiers.new("b","BEVEL"); b.width=.4; b.segments=6; h.data.materials.append(SK); bpy.ops.object.shade_smooth()
    for s in (-1,1):
        ball((s*.5,-1.1,.18),.27,EYE,(1,.35,1.25)); bpy.ops.mesh.primitive_torus_add(location=(s*.5,-1.3,.12),rotation=(math.pi/2,0,0),major_radius=.4,minor_radius=.045); bpy.context.object.data.materials.append(GOLD); limb((s*.9,-1.25,.15),(s*1.27,-.2,.25),.07,GOLD)
        limb((s*.82,-1.1,.85),(s*.3,-1.24,.98),.11,INK)
    limb((-.12,-1.33,.15),(.12,-1.33,.15),.06,GOLD)
    for a in range(-4,4): limb((a*.11,-1.27+.012*a*a,-.55+.014*a*a),((a+1)*.11,-1.27+.012*(a+1)**2,-.55+.014*(a+1)**2),.09,INK)
    for i,(x,y) in enumerate(((-.7,.1),(-.35,-.5),(0,-.2),(.35,-.6),(.7,0),(.1,.5))): limb((x,y,1.2),(x*1.5,y*1.3-.2,1.75+.2*(i%3)),.3,INK)
    M=Mx.Translation(c)@Mx.Rotation(math.radians(down),4,"X")@Mx.Scale(k,4)
    for o in set(sc.collection.objects)-old: bpy.context.view_layer.update(); o.matrix_world=M@o.matrix_world
def hand(p,v,k):
    p=Ve(p); v=Ve(v).normalized(); side=Ve((1,0,0)); bx(p,(1.5*k,.8*k,1.5*k),SK,v.to_track_quat("Z","Y"),.2)
    for i in range(4):
        a=p+side*(i-1.5)*.45*k+v*.7*k; b=a+v*1.8*k+side*(i-1.5)*.18*k; c=b+(v+Ve((0,-.35,0))).normalized()*1.7*k; limb(a,b,.32*k,SK); limb(b,c,.25*k,SK)
def house(x,y,c,lit,rot=0):
    w=m2(c); r=m2((52,40,58)); t=m2((150,150,165)); bx((x,y,G+6),(14,12,12),w,None,.05)
    for s in (-1,1): bx((x+s*4,y,G+14.6),(10.2,13.6,.7),r,Mx.Rotation(s*math.radians(38),4,"Y").to_quaternion(),.05)
    for dx,dz in ((-3.8,8.6),(3.8,8.6),(-3.8,3.6)): bx((x+dx,y-6.05,G+dz),(3,.3,3),t); bx((x+dx,y-6.2,G+dz),(2.5,.2,2.5),m2((255,196,96),2.6,.4) if lit else m2((20,26,44)))
    bx((x+3.4,y-6.1,G+3),(2.6,.3,5.8),m2((130,46,44)))
def tree(x,y,h): limb((x,y,G),(x,y,G+h*.4),1.1,m2((44,32,30))); [ball((x+dx,y,G+h*z),h*r,m2((20,44,40)),(1,1,.9)) for dx,z,r in ((0,.55,.26),(.8,.78,.2),(-.6,.92,.14))]
def lampost(x,y): limb((x,y,G),(x,y,G+11),.45,INK); limb((x,y,G+11),(x+1.8,y,G+11.4),.3,INK); ball((x+2,y,G+10.9),.6,m2((255,200,110),1.6,.2)); l=bpy.data.lights.new("p","POINT"); l.energy=1500; l.color=(1,.72,.38); l.shadow_soft_size=.6; o=bpy.data.objects.new("p",l); o.location=(x+2,y,G+10.2); sc.collection.objects.link(o)
bx((0,60,G-.5),(300,300,1),m2((30,44,46)),None,.01); bx((0,60,G+.02),(15,300,.1),m2((38,40,54),rough=.45),None,.01)
for k in range(12): bx((0,-18+k*12,G+.09),(.5,5,.05),m2((150,150,150)),None,.01)
for s in (-1,1): bx((s*9,60,G+.1),(3,300,.35),m2((92,92,108)),None,.05)
for i,(x,y,c,l) in enumerate(((-20,18,(96,110,150),1),(20,26,(140,96,96),0),(-20,42,(120,120,96),0),(20,50,(96,130,120),1),(-20,68,(130,100,130),1),(20,76,(110,110,130),0))): house(x,y,c,l)
for x,y,h in ((-11.5,29,11),(12,38,13),(-11.5,54,12),(30,60,26),(-34,60,28),(-12,86,26),(14,92,28),(36,90,30)): tree(x,y,h)
lampost(-9.5,6); lampost(9,33); lampost(-9.5,60)
if view=="street":
    y=34; hip=36
    for s in (-1,1): limb((s*3.4,y-s*3,G),(s*3,y-s*1.5-1.5,G+hip*.52),1.35,SK); limb((s*3,y-s*1.5-1.5,G+hip*.52),(s*1.4,y,G+hip),1.6,SK); bx((s*3.4,y-s*3-1.2,G+.5),(2.2,4.4,1.1),INK)
    limb((0,y,G+hip),(0,y-1.5,G+hip+15),4.2,COAT,2.6)
    for s in (-1,1): limb((s*1.6,y+.2,G+hip+1),(s*3.6,y+.4,G+hip-13),2.5,COAT,.6); limb((s*2.4,y-1.4,G+hip+14.4),(s*6.6,y-2.6,G+hip-1),1.3,SK); limb((s*6.6,y-2.6,G+hip-1),(s*5.8,y-5,G+hip-17),1.05,SK); hand((s*5.8,y-5.2,G+hip-18),(0,-.05,-1),1.15)
    bx((0,y-3,G+hip+12.4),(1.9,.3,3),SHIRT); limb((0,y-3.2,G+hip+13.4),(0,y-3.2,G+hip+7.5),.75,TIE,.2); limb((0,y-1.7,G+hip+15),(0,y-2.6,G+hip+17.6),1.1,SK); head((0,y-3.2,G+hip+20),2.1,24)
    for o in kid: o.location=o.location+Ve((1.6,2,0))
    cam=Ve((3.6,-13,G+1.7)); look=Ve((-.2,34,G+23)); lens=17
else:
    y=16
    for s in (-1,1): limb((s*3.4,y+6,G),(s*3,y+3,G+16),1.35,SK); limb((s*3,y+3,G+16),(s*1.4,y+8,G+30),1.6,SK)
    limb((0,y+8,G+30),(0,y+1,G+18),4.2,COAT,2.6); limb((0,y+1,G+18),(0,y-3.4,G+12.6),1.2,SK); limb((-.2,y-1.6,G+16.6),(-.3,y-2,G+9),.8,TIE,.2)
    limb((2.6,y+2,G+18),(8,y-1,G+11),1.3,SK); limb((8,y-1,G+11),(5.4,y-7,G+2.4),1.05,SK); hand((5.1,y-8,G+1.6),(-.4,-1,-.12),.95)
    limb((-2.6,y+2,G+18),(-8.4,y+1,G+11),1.3,SK); limb((-8.4,y+1,G+11),(-7,y-4,G+2),1.05,SK); hand((-6.8,y-4.6,G+1.4),(.1,-.8,-.3),.95)
    head((0,y-6.2,G+10.2),2.35,14)
    bpy.context.view_layer.update(); T=Mx.Translation((-2.6,3.4,0))@Mx.Rotation(math.radians(150),4,"Z")
    for o in kid: o.matrix_world=T@o.matrix_world
    cam=Ve((-5.6,-7.6,G+3.4)); look=Ve((.2,9,G+7.6)); lens=22
    l=bpy.data.lights.new("e","AREA"); l.energy=230; l.size=3; l.color=(.75,.85,1); o=bpy.data.objects.new("e",l); o.location=(0,7,G+9.6); o.rotation_euler=(math.radians(-60),0,0); sc.collection.objects.link(o)
if view=="face":
    for p,z,c in (((0,.52,0),(4,.06,2),(226,176,24)),((0,.52,-2),(2,.06,2),(38,54,92)),((0,.53,-2.9),(2,.07,.25),(225,225,230))):
        o=bx((0,0,0),z,m2(c),None,.01); bpy.context.view_layer.update(); o.matrix_world=T@Mx.Translation(p)@o.matrix_world
for o in kid:
    for s in o.material_slots:
        if s.material and "fg" not in s.material: fogit(s.material); s.material["fg"]=1
moon=bpy.data.objects.new("m",bpy.data.lights.new("m","SUN")); moon.data.energy=1.5; moon.data.angle=.02; moon.data.color=(.55,.7,1); moon.rotation_euler=(math.radians(-42),math.radians(24),0); sc.collection.objects.link(moon)
rim=bpy.data.objects.new("r",bpy.data.lights.new("r","SUN")); rim.data.energy=.5; rim.data.color=(.6,.72,1); rim.rotation_euler=(math.radians(55),0,math.radians(-30)); sc.collection.objects.link(rim)
ball((-34,190,120 if view=="street" else 70),11,m2((225,235,255),.9,0))
wd=bpy.data.worlds.new("w"); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes["Background"].inputs[0].default_value=(*[v*1.05 for v in FOG],1); wd.node_tree.nodes["Background"].inputs[1].default_value=1
cd=bpy.data.cameras.new("c"); cd.lens=lens; cd.sensor_fit="HORIZONTAL"; cd.sensor_width=20; co=bpy.data.objects.new("c",cd); sc.collection.objects.link(co); co.location=cam; co.rotation_euler=(look-cam).to_track_quat("-Z","Y").to_euler(); sc.camera=co
sc.render.engine="CYCLES"; sc.cycles.samples=110; sc.cycles.sample_clamp_indirect=1; sc.cycles.sample_clamp_direct=3; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.03; sc.cycles.use_denoising=False; sc.cycles.max_bounces=2; sc.view_settings.view_transform="Standard"; sc.view_settings.exposure=.5; sc.render.threads_mode="FIXED"; sc.render.threads=2; sc.render.resolution_x,sc.render.resolution_y=540,960; sc.render.filepath=out; bpy.ops.render.render(write_still=True)

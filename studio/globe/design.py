# blender -b -P studio/globe/design.py -- studio/tall/design_kid.py <samples> <width> <out.png> : the big moment of The Snow Globe (concept picture, path traced light)
import sys; exec(open(sys.argv[sys.argv.index("--")+1]).read())
import sys,random,math,time
from mathutils import Vector as Ve, Matrix as Mx
W,out=int(sys.argv[-2]),sys.argv[-1]; SPP=int(sys.argv[-3]); random.seed(4); kid=list(sc.collection.objects); G=-3
def M(c,rough=.7,glow=0,sss=0,metal=0,coat=0):
    m=bpy.data.materials.new("q"); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*lin(c),1); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal; b.inputs["Coat Weight"].default_value=coat
    if sss: b.inputs["Subsurface Weight"].default_value=sss; b.inputs["Subsurface Radius"].default_value=(.35,.45,.6)
    if glow: b.inputs["Emission Color"].default_value=(*lin(c),1); b.inputs["Emission Strength"].default_value=glow
    return m
def bump(m,scale,amt):
    nt=m.node_tree; n=nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=scale; n.inputs["Detail"].default_value=6; t=nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(t.outputs["Object"],n.inputs["Vector"]); b=nt.nodes.new("ShaderNodeBump"); b.inputs["Strength"].default_value=amt; nt.links.new(n.outputs[0],b.inputs["Height"]); nt.links.new(b.outputs[0],nt.nodes["Principled BSDF"].inputs["Normal"]); return m
def bx(p,s,m,rot=(0,0,0),bev=.08):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p,rotation=rot); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=3; o.data.materials.append(m); return o
def ball(p,r,m,s=(1,1,1)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p,segments=48,ring_count=24); o=bpy.context.object; o.scale=s; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def cone(p,r,h,m): bpy.ops.mesh.primitive_cone_add(radius1=r,depth=h,location=p,vertices=9); o=bpy.context.object; o.data.materials.append(m); return o
def lamp(p,e,c,size,kind="POINT",rot=(0,0,0)):
    l=bpy.data.lights.new("l",kind); l.energy=e; l.color=c
    if kind=="AREA": l.size=size
    else: l.shadow_soft_size=size
    o=bpy.data.objects.new("l",l); o.location=p; o.rotation_euler=rot; sc.collection.objects.link(o)
SNOW=bump(M((236,242,255),.55,0,.25),1.1,.35); BLUE=M((86,116,168)); WOOD=bump(M((150,88,48),.35,0,0,0,.3),.12,.2)
# the giant outside: the same kid, 15 times bigger
K=15
def put(T,copy):
    for o in kid:
        q=o.copy() if copy else o; 
        if copy: sc.collection.objects.link(q)
        q.matrix_world=T@o.matrix_world
bpy.context.view_layer.update()
put(Mx.Translation((6,62,1))@Mx.Rotation(math.radians(-5),4,"Z")@Mx.Rotation(math.radians(9),4,"X")@Mx.Scale(K,4),True)
put(Mx.Translation((-1.5,-2.2,.1))@Mx.Rotation(math.radians(24),4,"Z"),False)
# snow ground, a round edge that meets the glass
R=40; C=Ve((0,-20,G+4)); n=120; v=[];f=[]
rr=math.sqrt(R*R-16)
for i in range(n+1):
    for j in range(n+1):
        x,y=(i/n*2-1)*rr,(j/n*2-1)*rr; q=max(1,math.hypot(x,y)/(rr-.05)); x/=q; y/=q; d=math.hypot(x,y)/rr; wx,wy=x+C.x,y+C.y
        z=.34*math.sin(wx*.33+1)*math.cos(wy*.27)+.16*math.sin(wx*.9+wy*.7)+max(0,d-.86)*9; z*=min(1,math.hypot(wx+1.7,wy-1.5)/6+.05); v.append((wx,wy,G+z))
f=[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)]; mesh(v,f,[(0,0)]*len(v),SNOW,True)
# the glass
gl=bpy.data.materials.new("glass"); gl.use_nodes=True; nt=gl.node_tree; nt.nodes.clear(); o_=nt.nodes.new("ShaderNodeOutputMaterial"); t=nt.nodes.new("ShaderNodeBsdfTransparent"); t.inputs[0].default_value=(.93,.97,1,1); g=nt.nodes.new("ShaderNodeBsdfGlossy"); g.inputs["Roughness"].default_value=.015; fr=nt.nodes.new("ShaderNodeFresnel"); fr.inputs[0].default_value=1.32; x=nt.nodes.new("ShaderNodeMixShader"); nt.links.new(fr.outputs[0],x.inputs[0]); nt.links.new(t.outputs[0],x.inputs[1]); nt.links.new(g.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],o_.inputs[0])
# frost on the glass, with a hole wiped clean in the middle
ge=nt.nodes.new("ShaderNodeNewGeometry"); vd=nt.nodes.new("ShaderNodeVectorMath"); vd.operation="DISTANCE"; vd.inputs[1].default_value=(2.4,19.6,6.4); nt.links.new(ge.outputs["Position"],vd.inputs[0]); no=nt.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=.55; no.inputs["Detail"].default_value=9; no.inputs["Roughness"].default_value=.68; nt.links.new(ge.outputs["Position"],no.inputs["Vector"])
ad=nt.nodes.new("ShaderNodeMath"); ad.operation="MULTIPLY_ADD"; ad.inputs[1].default_value=9; nt.links.new(no.outputs[0],ad.inputs[0]); nt.links.new(vd.outputs["Value"],ad.inputs[2]); mr=nt.nodes.new("ShaderNodeMapRange"); mr.inputs[1].default_value=17.5; mr.inputs[2].default_value=26; mr.inputs[4].default_value=.42; nt.links.new(ad.outputs[0],mr.inputs[0])
df=nt.nodes.new("ShaderNodeBsdfDiffuse"); df.inputs[0].default_value=(.55,.72,1,1); x2=nt.nodes.new("ShaderNodeMixShader"); nt.links.new(mr.outputs[0],x2.inputs[0]); nt.links.new(x.outputs[0],x2.inputs[1]); nt.links.new(df.outputs[0],x2.inputs[2]); nt.links.new(x2.outputs[0],o_.inputs[0])
ball(C,R,gl)
# bedroom outside
bx((0,150,30),(700,2,700),M((58,72,122))); bx((0,70,G-6),(300,160,4),WOOD,(0,0,0),.6)
for i,(px,pz,c) in enumerate(((-52,38,(230,96,80)),(48,66,(250,190,70)))): bx((px,148,pz),(34,1,44),M(c)); bx((px,147.4,pz),(24,1,30),M((250,240,220)))
bx((-34,112,2),(7,7,24),M((190,140,70),.3,0,0,.7)); 
bpy.ops.mesh.primitive_cone_add(radius1=19,radius2=11,depth=20,location=(-34,112,26),vertices=48); bpy.context.object.data.materials.append(M((255,196,110),.8,2.6)); bpy.ops.object.shade_smooth()
lamp((-32,92,36),70000,(1,.66,.34),8); lamp((10,16,34),26000,(1,.84,.66),14,"AREA",(math.radians(68),0,math.radians(0)))
# things inside: trees, a street lamp, a sign, footprints
PINE=M((34,92,78)); 
for px,py,h in ((-9.5,9,10),(-12,3,8),(8.8,11,9),(11,5,12)):
    bx((px,py,G+h*.1),(.7,.7,h*.25),M((86,56,44)))
    for i in range(3): r=h*(.3-.07*i); z=G+h*(.3+.25*i); cone((px,py,z),r,h*.36,PINE); cone((px,py,z+h*.1),r*.68,h*.2,SNOW)
INK=M((26,28,40),.35,0,0,.6); bx((5.1,4.4,G+2.6),(.26,.26,5.6),INK); bx((5.1,4.4,G+5.6),(1.1,1.1,.16),INK); bx((5.1,4.4,G+6.15),(.8,.8,1),M((255,190,96),.4,9)); bpy.ops.mesh.primitive_cone_add(radius1=.95,depth=.6,vertices=4,location=(5.1,4.4,G+6.95),rotation=(0,0,math.pi/4)); bpy.context.object.data.materials.append(SNOW); lamp((5.1,3.2,G+5.4),260,(1,.58,.24),.4)
for i in range(6): bx((-1.1+.5*(i%2)+i*.5,-3.6-i*1.3,G+.03),(.55,.95,.1),M((150,170,215)),(0,0,-.25),.1)
fl=M((255,255,255),.4,.5)
for i in range(230):
    p=(random.uniform(-9,9),random.uniform(-7,17),random.uniform(-3,12)); ball(p,random.uniform(.03,.085),fl) if (Ve(p)-Ve((.9,-11.5,-.6))).length>2.5 else None
# light inside: cold moon, soft blue air
lamp((0,0,0),.5,(.36,.55,1),.02,"SUN",(math.radians(38),math.radians(-28),0)); lamp((3.2,-11,4),330,(1,.84,.68),2.5,"AREA",(math.radians(52),0,math.radians(32)))
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.05,.09,.24,1); w.node_tree.nodes["Background"].inputs[1].default_value=.6
cd=bpy.data.cameras.new("c"); cd.lens=20; cd.sensor_fit="HORIZONTAL"; cd.sensor_width=20; co=bpy.data.objects.new("c",cd); sc.collection.objects.link(co); co.location=(.9,-11.5,-1.1); co.rotation_euler=(Ve((.9,20,7.4))-co.location).to_track_quat("-Z","Y").to_euler(); sc.camera=co
cd.dof.use_dof=True; cd.dof.focus_distance=9.4; cd.dof.aperture_fstop=.07
sc.render.engine="CYCLES"; c=sc.cycles; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser="OPENIMAGEDENOISE"; c.max_bounces=5; c.diffuse_bounces=2; c.glossy_bounces=2; c.transparent_max_bounces=6; c.sample_clamp_indirect=4; c.caustics_reflective=c.caustics_refractive=False
sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"; sc.view_settings.exposure=.1; sc.render.resolution_x=W; sc.render.resolution_y=W*16//9; sc.render.filepath=out; t0=time.time(); bpy.ops.render.render(write_still=True); print("TIME",round(time.time()-t0,1))

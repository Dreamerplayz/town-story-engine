import bpy,json,math,os,sys
import numpy as np
D="/tmp/claude-0/s/579139748297/scratchpad/cast/"; F="/tmp/claude-0/s/579139748297/scratchpad/lf/faces/"
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
R=json.load(open(D+"ready.json")); SK=dict(PALE=(226,176,138),TAN=(200,148,98),BROWN=(104,62,38)); lin=lambda c:tuple(((x/255+.055)/1.055)**2.4 for x in c)
def mat(img=None,col=(1,1,1)):
    m=bpy.data.materials.new("m"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=.8; b.inputs["Specular IOR Level"].default_value=.1
    if img:
        t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(img,check_existing=True); x=nt.nodes.new("ShaderNodeMix"); x.data_type="RGBA"; x.inputs[6].default_value=(*col,1)
        nt.links.new(t.outputs["Alpha"],x.inputs[0]); nt.links.new(t.outputs["Color"],x.inputs[7]); nt.links.new(x.outputs[2],b.inputs["Base Color"])
    else: b.inputs["Base Color"].default_value=(*col,1)
    return m
def mesh(v,f,u,m,smooth=False):
    me=bpy.data.meshes.new("x"); me.from_pydata([tuple(x) for x in v],[],[tuple(map(int,x)) for x in f]); l=me.uv_layers.new()
    for p in me.polygons:
        p.use_smooth=smooth
        for k in p.loop_indices: l.data[k].uv=tuple(u[me.loops[k].vertex_index]) if len(u)==len(v) else u[k]
    me.materials.append(m); o=bpy.data.objects.new("x",me); sc.collection.objects.link(o); return o
def box(cx,cy,w,h,rect,m,X):       # rect: name->(x,y,w,h) on the 585x559 picture ; front is -Z(roblox) = toward camera
    x0,x1,y0,y1=cx-w/2,cx+w/2,cy-h/2,cy+h/2; d=.5
    V=[];Fc=[];U=[]
    def q(a,b,c,e,r):
        i=len(V); V.extend([a,b,c,e]); Fc.append((i,i+1,i+2,i+3)); x,y,ww,hh=r; U.extend([(x/585,1-(y+hh)/559),((x+ww)/585,1-(y+hh)/559),((x+ww)/585,1-y/559),(x/585,1-y/559)])
    q((x0+X,-d,y0),(x1+X,-d,y0),(x1+X,-d,y1),(x0+X,-d,y1),rect["F"]); q((x1+X,-d,y0),(x1+X,d,y0),(x1+X,d,y1),(x1+X,-d,y1),rect["L"]); q((x0+X,d,y0),(x0+X,-d,y0),(x0+X,-d,y1),(x0+X,d,y1),rect["R"]); q((x0+X,-d,y1),(x1+X,-d,y1),(x1+X,d,y1),(x0+X,d,y1),rect["F"][:2]+(1,1))
    o=mesh(V,Fc,U,m); return o
T=dict(F=(231,74,128,128),R=(165,74,64,128),L=(361,74,64,128)); RA=dict(F=(217,355,64,128),L=(19,355,64,128),R=(151,355,64,128)); LA=dict(F=(308,355,64,128),L=(374,355,64,128),R=(506,355,64,128))

from mathutils import Matrix,Vector
face,wave,out=sys.argv[-3],float(sys.argv[-2]),sys.argv[-1]
r=R["Kid"]; s=lin(SK["PALE"])
def cloth(m): return m
sm,pm=mat(r["shirt"],s),mat(r["pants"],s)
box(0,0,2,2,T,sm,0); box(-.5,-2,1,2,RA,pm,0); box(.5,-2,1,2,LA,pm,0)
# arms: turned at the shoulder; bottom cap = hand
def arm(side,rect,out_deg,fwd):
    o=box(side*1.5,0,1,2,rect,sm,0)
    bpy.ops.mesh.primitive_plane_add(size=1,location=(side*1.5,0,-1)); h=bpy.context.object; h.data.materials.append(mat(None,s))
    p=Vector((side*1.0,0,.5)); M=Matrix.Translation(p)@Matrix.Rotation(math.radians(-side*out_deg),4,"Y")@Matrix.Rotation(math.radians(-fwd),4,"X")@Matrix.Translation(-p)
    if out_deg>90: M=Matrix.Translation((side*.42,.0,.0))@M
    M=M@Matrix.Diagonal((1,.97,1,1))
    for q in (o,h): q.matrix_world=M@q.matrix_world
arm(-1,RA,0,0); arm(1,LA,wave,0)
bpy.ops.mesh.primitive_cylinder_add(radius=.6,depth=1.2,vertices=96,location=(0,0,1.6)); h=bpy.context.object; bv=h.modifiers.new("b","BEVEL"); bv.width=.18; bv.segments=8; h.data.materials.append(mat(None,s))
for p in h.data.polygons: p.use_smooth=True
k=40;v=[];u=[]
for a in range(k+1):
    t=math.radians(-58+116*a/k)
    for zz in (0,1): v.append((.604*math.sin(t),-.604*math.cos(t),1.01+1.0*zz)); u.append((a/k,(.14+1.0*zz)/1.14))
mesh(v,[(2*a,2*a+2,2*a+3,2*a+1) for a in range(k)],u,mat(F+face+".png",s),True)
for p in r["acc"]:
    a=np.load(p); q=a["v"]; drop=float(os.environ.get("DROP","0")); w=np.stack([-q[:,0]*1.06,q[:,2]*1.06,q[:,1]*1.04+2.2-drop],1); uv=a["u"].copy(); uv[:,1]=1-uv[:,1]; mesh(w,a["f"],uv,mat(str(a["t"]) or None,(.6,.6,.6)),True)
def light(loc,e,size,col=(1,1,1)):
    l=bpy.data.lights.new("l","AREA"); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new("l",l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector((0,0,1.4))-Vector(loc)).to_track_quat("-Z","Y").to_euler()
light((-4,-6,6),520,3,(1,.96,.9)); light((5,-5,2),160,5,(.85,.92,1)); light((3,5,5),500,3); light((-4,5,3),300,3)
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.9,.95,1,1); w.node_tree.nodes["Background"].inputs[1].default_value=.45
cd=bpy.data.cameras.new("c"); cd.lens=94; cam=bpy.data.objects.new("c",cd); sc.collection.objects.link(cam); cam.location=(-1.9,-9.3,2.0); cam.rotation_euler=(Vector((-.02,0,1.56))-cam.location).to_track_quat("-Z","Y").to_euler(); sc.camera=cam
sc.render.engine="CYCLES"; sc.cycles.samples=int(os.environ.get("SPP","40")); sc.cycles.max_bounces=3; sc.cycles.transparent_max_bounces=8; sc.cycles.use_denoising=False; sc.view_settings.view_transform="Standard"; sc.render.film_transparent=True
n=int(os.environ.get("RES","1080")); sc.render.resolution_x=sc.render.resolution_y=n; sc.render.image_settings.color_mode="RGBA"; sc.render.filepath=out; bpy.ops.render.render(write_still=True)

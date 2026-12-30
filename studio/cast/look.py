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
    mesh(V,Fc,U,m)
T=dict(F=(231,74,128,128),R=(165,74,64,128),L=(361,74,64,128)); RA=dict(F=(217,355,64,128),L=(19,355,64,128),R=(151,355,64,128)); LA=dict(F=(308,355,64,128),L=(374,355,64,128),R=(506,355,64,128))
names=list(R); cols=8; faces=["7317691","144080495","20418518","8560915"]
for i,n in enumerate(names):
    r=R[n]; X=(i%cols)*4.6; Z=-(i//cols)*7.2; s=lin(SK[r["skin"]]); start=set(sc.collection.objects)
    sm,pm=mat(r["shirt"] or None,s),mat(r["pants"] or None,s)
    tm=mat(r["pants"] or None,s)
    if r["shirt"] and r["pants"]:     # shirt over trousers on the body
        nt=tm.node_tree; b=nt.nodes["Principled BSDF"]; old=b.inputs["Base Color"].links[0].from_socket; t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(r["shirt"],check_existing=True); x=nt.nodes.new("ShaderNodeMix"); x.data_type="RGBA"; nt.links.new(old,x.inputs[6]); nt.links.new(t.outputs["Alpha"],x.inputs[0]); nt.links.new(t.outputs["Color"],x.inputs[7]); nt.links.new(x.outputs[2],b.inputs["Base Color"])
    box(0,0,2,2,T,tm,X); box(-1.5,0,1,2,RA,sm,X); box(1.5,0,1,2,LA,sm,X); box(-.5,-2,1,2,RA,pm,X); box(.5,-2,1,2,LA,pm,X)
    bpy.ops.mesh.primitive_cylinder_add(radius=.6,depth=1.2,vertices=40,location=(X,0,1.6)); h=bpy.context.object; bv=h.modifiers.new("b","BEVEL"); bv.width=.18; bv.segments=5; h.data.materials.append(mat(None,s))
    for p in h.data.polygons: p.use_smooth=True
    k=24; v=[];u=[];f=[]
    for a in range(k+1):
        t=math.radians(-58+116*a/k)
        for zz in (0,1): v.append((X+.606*math.sin(t),-.606*math.cos(t),1.0+1.2*zz)); u.append((a/k,zz))
    f=[(2*a,2*a+2,2*a+3,2*a+1) for a in range(k)]; mesh(v,f,u,mat(F+faces[1]+".png",s))
    for p in r["acc"]:
        a=np.load(p); q=a["v"]; at={"HatAttachment":2.2,"HairAttachment":2.2,"FaceCenterAttachment":1.6,"FaceFrontAttachment":1.6}.get(str(a["at"]),2.2)
        w=np.stack([-q[:,0]+X,q[:,2],q[:,1]+at-0.0],1); uv=a["u"].copy(); uv[:,1]=1-uv[:,1]; o=mesh(w,a["f"],uv,mat(str(a["t"]) or None,(.6,.6,.6)),True)
    for o in set(sc.collection.objects)-start: o.location.z+=Z
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.75,.85,1,1); w.node_tree.nodes["Background"].inputs[1].default_value=.8
sun=bpy.data.objects.new("s",bpy.data.lights.new("s","SUN")); sun.data.energy=2.5; sun.rotation_euler=(math.radians(50),0,math.radians(-25)); sc.collection.objects.link(sun)
rows=(len(names)+cols-1)//cols; W=min(len(names),cols)*4.6; H=rows*7.2
cd=bpy.data.cameras.new("c"); cd.type="ORTHO"; cd.ortho_scale=max(W,H); cam=bpy.data.objects.new("c",cd); sc.collection.objects.link(cam); cam.location=(W/2-2.3,-40,-H/2+3.6+.0); cam.rotation_euler=(math.pi/2,0,0); sc.camera=cam
sc.render.engine="CYCLES"; sc.cycles.samples=12; sc.cycles.use_denoising=False; sc.cycles.max_bounces=2; sc.view_settings.view_transform="Standard"; sc.render.resolution_x=2000; sc.render.resolution_y=int(2000*H/W)
sc.render.filepath=D+"line.png"; bpy.ops.render.render(write_still=True)

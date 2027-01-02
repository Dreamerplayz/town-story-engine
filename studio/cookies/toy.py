# The smooth "toy" look for wide videos: rounded plastic blocks, drawn-on faces, soft bright light. Everything here is modelled by us.
import bpy,bmesh,math,os,random
from mathutils import Vector as V, Matrix as Mx
HD=os.path.dirname(os.path.abspath(__file__)); FONT=os.path.join(HD,"../../assets/fonts/Montserrat-900.ttf")
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; rad=math.radians; sin,cos,pi=math.sin,math.cos,math.pi
lin=lambda c:tuple(x/255/12.92 if x/255<.04045 else ((x/255+.055)/1.055)**2.4 for x in c); H=lambda h:tuple(int(h[i:i+2],16) for i in (0,2,4))
cl=lambda u:max(0,min(1,u)); ease=lambda u:(lambda x:x*x*(3-2*x))(cl(u)); mix=lambda a,b,u:a+(b-a)*u
_m={}
def M(h,rough=.42,coat=.12,glow=0,metal=0,spec=.45):
    k=(h,rough,coat,glow,metal,spec)
    if k not in _m:
        m=bpy.data.materials.new(h); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]; c=(*lin(H(h)),1); I=b.inputs
        I["Base Color"].default_value=c; I["Roughness"].default_value=rough; I["Coat Weight"].default_value=coat; I["Coat Roughness"].default_value=.25; I["Metallic"].default_value=metal; I["Specular IOR Level"].default_value=spec
        if glow: I["Emission Color"].default_value=c; I["Emission Strength"].default_value=glow
        _m[k]=m
    return _m[k]
mt=lambda m:M(m) if isinstance(m,str) else m
def obj(me,m,par=None,p=(0,0,0),r=(0,0,0),s=1,smooth=True):
    o=bpy.data.objects.new("o",me); sc.collection.objects.link(o)
    if m is not None and not me.materials: me.materials.append(mt(m))
    if smooth: me.polygons.foreach_set("use_smooth",[True]*len(me.polygons))
    o.parent=par; o.location=p; o.rotation_euler=[rad(a) for a in r]; o.scale=(s,s,s) if not hasattr(s,"__len__") else s; return o
def E(p=(0,0,0),par=None,r=(0,0,0),s=1): o=bpy.data.objects.new("e",None); sc.collection.objects.link(o); o.location=p; o.parent=par; o.rotation_euler=[rad(a) for a in r]; o.scale=(s,s,s); return o
_c={}
def rb(p,s,m,bev=.07,r=(0,0,0),par=None,seg=4):      # rounded box
    k=(tuple(round(x,3) for x in s),bev,seg,m if isinstance(m,str) else m.name)
    if k not in _c:
        me=bpy.data.meshes.new("rb"); b=bmesh.new(); bmesh.ops.create_cube(b,size=1); bmesh.ops.scale(b,vec=s,verts=b.verts)
        q=min(bev,min(s)*.49); 
        if q>.001: bmesh.ops.bevel(b,geom=b.edges[:],offset=q,segments=seg,profile=.5,affect="EDGES")
        b.to_mesh(me); b.free(); big=max(s)
        for pl in me.polygons: pl.use_smooth=True
        # flat sides stay flat, only the round edges bend the light (worked out once per shape)
        V3=[V((0,0,0)) for _ in me.vertices]
        for pl in me.polygons:
            for v in pl.vertices: V3[v]+=pl.normal*pl.area**2
        me.normals_split_custom_set_from_vertices([v.normalized() for v in V3]); _c[k]=me
    return obj(_c[k],m,par,p,r)
def cyl(p,r,h,m,r2=None,bev=.06,n=40,rot=(0,0,0),par=None):
    me=bpy.data.meshes.new("c"); b=bmesh.new(); r2=r if r2 is None else r2; pts=[]; q=min(bev,h*.45,max(.001,min(r,r2)*.9))
    for a in range(9): t=a/8*pi/2; pts.append((r-q+q*sin(t),-h/2+q-q*cos(t)))
    for a in range(9): t=a/8*pi/2; pts.append((r2-q+q*cos(t),h/2-q+q*sin(t)))
    R=[[b.verts.new((x*cos(2*pi*i/n),x*sin(2*pi*i/n),z)) for i in range(n)] for x,z in pts]
    for A,B in zip(R,R[1:]):
        for i in range(n): b.faces.new((A[i],A[(i+1)%n],B[(i+1)%n],B[i]))
    f=[b.faces.new(R[0][::-1]),b.faces.new(R[-1])]; bmesh.ops.recalc_face_normals(b,faces=b.faces); k=len(b.faces); b.to_mesh(me); b.free(); o=obj(me,m,par,p,rot); [setattr(me.polygons[i],"use_smooth",False) for i in (k-1,k-2)]; return o
def ball(p,r,m,s=(1,1,1),par=None,n=32,rot=(0,0,0)):
    me=bpy.data.meshes.new("b"); b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=n,v_segments=n//2,radius=r); b.to_mesh(me); b.free(); return obj(me,m,par,p,rot,s)
def rock(p,r,m,s=(1,1,1),par=None,n=2): me=bpy.data.meshes.new("i"); b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=n,radius=r); b.to_mesh(me); b.free(); return obj(me,m,par,p,(0,0,hash(p)%90),s)
def text(t,p,size,m,r=(90,0,0),par=None,ex=.04,bev=.012,align="CENTER"):
    c=bpy.data.curves.new("t","FONT"); c.body=t; c.size=size; c.font=bpy.data.fonts.load(FONT,check_existing=True); c.align_x=align; c.align_y="CENTER"; c.extrude=ex; c.bevel_depth=bev; c.bevel_resolution=2; c.materials.append(mt(m))
    o=bpy.data.objects.new("t",c); sc.collection.objects.link(o); o.location=p; o.rotation_euler=[rad(a) for a in r]; o.parent=par; return o
def tube(pts,w,m,par=None):
    c=bpy.data.curves.new("u","CURVE"); c.dimensions="3D"; c.bevel_depth=w; c.bevel_resolution=4; c.use_fill_caps=True; s=c.splines.new("NURBS"); s.points.add(len(pts)-1); s.use_endpoint_u=True; s.order_u=3
    for q,p in zip(s.points,pts): q.co=(*p,1)
    c.materials.append(mt(m)); o=bpy.data.objects.new("u",c); sc.collection.objects.link(o); o.parent=par; return o
_mc={}
def melt(parts,m,par=None,vox=.035,smooth=6,cut=()):      # same lumps again = same shape, no need to work it out twice
    k=None if cut else (repr(parts),m.name,vox,smooth)
    if k and k in _mc: return obj(_mc[k],None,par)
    o=melt_(parts,m,par,vox,smooth,cut)
    if k: _mc[k]=o.data
    return o
def melt_(parts,m,par=None,vox=.035,smooth=6,cut=()):      # many soft lumps -> one smooth piece (hair, hats, clay). parts: (place, size, squash, turn)
    if "sp" not in _c: q=bmesh.new(); bmesh.ops.create_uvsphere(q,u_segments=20,v_segments=12,radius=1); _c["sp"]=([v.co.copy() for v in q.verts],[[v.index for v in f.verts] for f in q.faces]); q.free()
    S,F=_c["sp"]; vs=[]; fs=[]; Eu=__import__("mathutils").Euler
    for q in parts:
        p,r,s,t=(list(q)+[(1,1,1),(0,0,0)][len(q)-2:])[:4]; X=Mx.LocRotScale(V(p),Eu([rad(a) for a in t]),V(s)*r); n=len(vs); vs+=[X@v for v in S]; fs+=[[i+n for i in f] for f in F]
    me=bpy.data.meshes.new("h"); me.from_pydata(vs,[],fs); return bake(obj(me,m,None),vox,smooth,cut,par)
def bake(o,vox,smooth,cut,par):
    r=o.modifiers.new("r","REMESH"); r.mode="VOXEL"; r.voxel_size=vox; r.use_smooth_shade=True
    for c in cut: q=o.modifiers.new("x","BOOLEAN"); q.operation="DIFFERENCE"; q.object=c; q.solver="EXACT"
    if cut: r=o.modifiers.new("r","REMESH"); r.mode="VOXEL"; r.voxel_size=vox; r.use_smooth_shade=True
    s=o.modifiers.new("s","SMOOTH"); s.factor=.5; s.iterations=smooth; bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); mat=o.data.materials[0]; old=o; n=obj(me,None,par); me.materials.clear(); me.materials.append(mat)
    for c in cut: bpy.data.objects.remove(c)
    bpy.data.objects.remove(old); return n
# ------------------------------------------------ faces: flat shapes laid on the round head
INK="1d1a22"; RH=.62
def decal(pts,m,par,k=0,R=RH):
    me=bpy.data.meshes.new("d"); b=bmesh.new()
    for P in (pts if isinstance(pts,tuple) else (pts,)):
        f=b.faces.new([b.verts.new((x,0,z)) for x,z in P]); g=bmesh.ops.triangulate(b,faces=[f])["faces"] if len(P)>4 else [f]
        if len(P)>4: bmesh.ops.subdivide_edges(b,edges=list({e for q in g for e in q.edges}),cuts=3,use_grid_fill=True)
    for v in b.verts: a=v.co.x/R; d=R+.004+.003*k; v.co=V((d*sin(a),-d*cos(a),v.co.z))
    bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free(); return obj(me,M(m,.35,0,0,0,.3) if isinstance(m,str) else m,par)
oval=lambda x,z,a,b,n=28,t=0:[(x+a*cos(i/n*2*pi)*cos(t)-b*sin(i/n*2*pi)*sin(t),z+a*cos(i/n*2*pi)*sin(t)+b*sin(i/n*2*pi)*cos(t)) for i in range(n)]
def stroke(f,w,n=14):      # a line of even width with round ends; f(0..1) -> x,z
    P=[f(i/n) for i in range(n+1)]; A=[];B=[]
    for i,(x,z) in enumerate(P): q=P[min(n,i+1)]; o=P[max(0,i-1)]; dx,dz=q[0]-o[0],q[1]-o[1]; l=math.hypot(dx,dz) or 1; A.append((x-dz/l*w,z+dx/l*w)); B.append((x+dz/l*w,z-dx/l*w))
    return tuple([[A[i],A[i+1],B[i+1],B[i]] for i in range(n)]+[oval(*c,w,w,20) for c in (P[0],P[-1],P[n//2])])
def soft(P,r,n=6):      # shape with round corners
    o=[]
    for i,c in enumerate(P):
        p,q=P[i-1],P[(i+1)%len(P)]; rr=r[i] if hasattr(r,"__len__") else r; A=[(c[0]+(t[0]-c[0])*min(.49,rr/math.dist(t,c)),c[1]+(t[1]-c[1])*min(.49,rr/math.dist(t,c))) for t in (p,q)]
        o+=[((1-u)**2*A[0][0]+2*u*(1-u)*c[0]+u*u*A[1][0],(1-u)**2*A[0][1]+2*u*(1-u)*c[1]+u*u*A[1][1]) for u in [k/n for k in range(n+1)]]
    return o
def paint(c,glow=0):      # flat colour with no shine, so faces stay solid and bright from every side
    k="p"+c
    if k not in _m:
        m=bpy.data.materials.new(k); m.use_nodes=True; I=m.node_tree.nodes["Principled BSDF"].inputs; q=(*lin(H(c)),1); I["Base Color"].default_value=q; I["Roughness"].default_value=1; I["Specular IOR Level"].default_value=0
        if glow: I["Emission Color"].default_value=q; I["Emission Strength"].default_value=glow
        _m[k]=m
    return _m[k]
# sizes measured from the look the user wants: eyes round-ish and low, pure black, thick even lines, chunky mouths
def face(kind,par,ez=.545,ex=.21,mz=.235,blush=None,frk="b9704c",blink=False,mouth=None,only=None):
    BK=paint("000000"); RED=paint("f2283a",.35); WHT=paint("ffffff",.35); T=.025; o=[]
    d=lambda p,m=BK,k=0:o.append(decal(p,m,par,k)); U=lambda x,z,w,h,t=T:stroke(lambda u:(x-w/2*cos(u*pi),z+h*sin(u*pi)),t,18)
    eye={"joy":"^","yum":"^","ouch":"^","proud":"u","sleepy":"u","gloomy":"u","wink":"w","smug":"m","mad":"h","evil":"h","huh":"m","talkmad":"h","tired":"t"}.get(kind,"o")
    if blink and eye in "owmh": eye="u"
    for g in (() if only=="mouth" else (-1,1)):
        x=g*ex; k=eye if eye not in "wm" else {"w":("o","^"),"m":("b","h")}[eye][g>0]
        if k=="^": d(stroke(lambda u:(x+(u-.5)*.19,ez-.05+.105*(1-abs(2*u-1))),.03,12))
        elif k=="u": d(U(x,ez+.02,.19,-.065,.028))
        elif k=="h": tl=.03*g if kind in("mad","evil","talkmad") else 0; d([(x-.082,ez+.045-tl)]+[(x-.082*cos(q*pi/12),ez+.03-.125*sin(q*pi/12)) for q in range(0,13)]+[(x+.082,ez+.045+tl)]); d(stroke(lambda u:(x+(u-.5)*.3,ez+.055+tl*1.9*(2*u-1)),.024),BK,1)
        elif k=="t": d([(x-.082,ez+.005),(x+.082,ez+.005),(x+.075,ez-.05),(x-.075,ez-.05)]); d(stroke(lambda u:(x+(u-.5)*.3,ez+.03),.024),BK,1); d(stroke(lambda u:(x+(u-.5)*.16,ez-.055),.018),BK,1)
        else: d(oval(x,ez,.084,.113,40)); k=="b" and d(U(x,ez+.15,.24,.06,.024))
        if kind in("sad","cry","scared"): d(stroke(lambda u:(x+(u-.5)*.2,ez+.185+g*(.5-u)*.1),.022))
        if kind=="cry": B=paint("58c4ff",.5); d(stroke(lambda u:(x+g*.06,ez-.1-.3*u),.04),B,2); d(oval(x+g*.06,ez-.42,.056,.056),B,2)
        if kind=="scared" and g>0: d([(.47+.05*cos(t),.8+.055*sin(t)) for t in [pi+i*pi/8 for i in range(9)]]+[(.47,.95)],paint("58c4ff",.5),2)
        if frk: [d(oval(g*.41+p,ez-.15+q,.013,.013,12),frk,1) for p,q in ((-.05,.02),(.03,.035),(-.005,-.03))]
    def box(up,lo,h,fill,r=.07,z=mz): w=.036; d(soft([(-lo-w,z-h/2-w),(lo+w,z-h/2-w),(up+w,z+h/2+w),(-up-w,z+h/2+w)],r+w)); d(soft([(-lo,z-h/2),(lo,z-h/2),(up,z+h/2),(-up,z+h/2)],r),fill,1)
    if only=="eyes": return o
    if mouth:      # talking mouths, drawn like the reference: they change with the words, the eyes do their own thing
        def arch(w,h,fill,dx=0,tilt=0,top=.62):      # flat bottom, round top, a bit crooked
            def A(g): return [(dx+x*cos(tilt)-z*sin(tilt),mz+x*sin(tilt)+z*cos(tilt)) for x,z in soft([(-w-g,-h/2-g),(w+g,-h/2-g),(w*top+g,h/2+g),(-w*top-g,h/2+g)],[.035+g,.035+g,h*.6+g,h*.6+g])]
            d(A(.034)); d(A(0),fill,1)
        if mouth=="A": arch(.118,.15,RED,.01,rad(5))
        elif mouth=="B": arch(.118,.075,RED,.02,rad(8),.7)
        elif mouth=="E": arch(.115,.066,WHT,.02,rad(7),.8)
        elif mouth=="O": d(oval(.01,mz,.083,.1)); d(oval(.01,mz,.049,.066),RED,1)
        elif mouth=="M": d(stroke(lambda u:((u-.5)*.25+.01,mz+(u-.5)*.03),T))
        elif mouth=="S": d(U(0,mz+.06,.21,-.14))
        elif mouth=="D": d(U(0,mz-.06,.2,.14))
        return o
    if kind in("happy","joy","wink"): box(.14,.085,.12,RED,.075)
    elif kind in("shock","scared","cry"): box(.075,.125,.12,RED)
    elif kind in("ouch","talkmad"): box(.075,.115,.085,WHT,.05)
    elif kind in("talk","huh"): d(oval(0,mz,.1,.11)); d(oval(0,mz,.064,.074),RED,1)
    elif kind in("sad","gloomy"): d(U(0,mz-.06,.2,.14))
    elif kind=="mad": d(U(0,mz-.03,.24,.06,.027))
    elif kind in("flat","sleepy"): d(stroke(lambda u:((u-.5)*.25,mz),T))
    elif kind in("smug","evil"): d(stroke(lambda u:((u-.5)*.27,mz-.04+.1*u*u),T))
    elif kind=="yum": d(oval(.075,mz-.085,.05,.06),BK); d(oval(.075,mz-.08,.028,.04),RED,1); d(U(0,mz+.05,.26,-.12),BK,2)
    else: d(U(0,mz+.06,.21,-.14))
    return o
def skinm(h):
    k="skin"+h
    if k not in _m:
        m=M(h,.5,0,0,0,.35).copy(); I=m.node_tree.nodes["Principled BSDF"].inputs; I["Subsurface Weight"].default_value=.35; I["Subsurface Radius"].default_value=(1,.32,.18); I["Subsurface Scale"].default_value=.28; _m[k]=m
    return _m[k]
# ------------------------------------------------ people
SKIN=dict(pale="fbcba9",tan="d69a6a",brown="a8693f",deep="7d4f35",peach="eeb48c")
class Toy:
    def __init__(s,skin="pale",top="ffffff",legs="2d3550",shoe="f5f2ea",sleeve=.55,mood="smile",hair=None,extra=None,blush=None,frk=None,cuff=None):
        k=skinm(SKIN[skin]); s.skin=k; s.fk=dict(blush=blush,frk=frk); s.root=E(); s.body=E((0,0,2),s.root); s.neck=E((0,0,2.0),s.body); s.legs=[];s.arms=[]; rb((0,0,1.0),(2,1,2),top,.06,par=s.body)
        cyl((0,0,.585),RH,1.2,k,bev=.24,n=64,par=s.neck)
        for g in (-1,1):
            l=E((g*.505,0,0),s.body); s.legs.append(l); rb((0,0,-.84),(.97,.97,1.72),legs,.09,par=l); rb((0,-.03,-1.84),(1.0,1.06,.34),shoe,.11,par=l)
            a=E((g*1.52,0,1.72),s.body); s.arms.append(a); L=2.0*sleeve; rb((0,0,.28-1),(.94,.94,1.98),k,.07,par=a); rb((0,0,.3-L/2),(.985,.985,L),top,.06,par=a)
            if cuff: rb((0,0,.3-L+.06),(1.03,1.03,.13),cuff,.06,par=a)
        s.fo=face(mood,s.neck,**s.fk); hair and hair(s.neck); extra and extra(s)
    def mood(s,k): [bpy.data.objects.remove(o) for o in s.fo]; s.fo=face(k,s.neck,**s.fk); return s
    def say(s,eyes,mouth,blink=False):      # eyes and mouth changed separately
        s.look("smile"); s.fc2=getattr(s,"fc2",{})
        for q in (("e",eyes,blink),("m",mouth,False)):
            if q not in s.fc2: s.fc2[q]=face(eyes if q[0]=="e" else "smile",s.neck,blink=blink,mouth=None if q[0]=="e" else mouth,only="eyes" if q[0]=="e" else "mouth",**s.fk)
        for l in s.fc.values(): [setattr(o,"hide_render",True) for o in l]
        for a,l in s.fc2.items():
            for o in l: o.hide_render=a not in(("e",eyes,blink),("m",mouth,False)) or s.off
    def look(s,k,blink=False):      # swap the face without building it again
        if not hasattr(s,"fc"): s.fc={}; [bpy.data.objects.remove(o) for o in s.fo]; s.fo=[]
        q=(k,blink)
        if q not in s.fc: s.fc[q]=face(k,s.neck,blink=blink,**s.fk)
        for a,l in s.fc.items():
            for o in l: o.hide_render=a!=q or s.off
        for l in getattr(s,"fc2",{}).values(): [setattr(o,"hide_render",True) for o in l]
    off=False
    def show(s,on):
        s.off=not on
        for o in s.root.children_recursive: o.hide_render=not on
    def pose(s,p=(0,0,0),yaw=0,arms=((0,4),(0,4)),legs=(0,0),head=(0,0,0),lean=0,up=0,k=1):      # arms: (forward, out[, in-turn]); head: (up, turn, tilt); lean + = forward
        s.root.location=p; s.root.rotation_euler=(rad(lean),0,rad(yaw)); s.root.scale=(k,)*3; s.body.location=(0,0,2+up)
        for a,q,g in zip(s.arms,arms,(-1,1)): a.rotation_mode="XYZ"; a.rotation_euler=(rad(-q[0]),rad(-g*q[1]),rad(g*q[2]) if len(q)>2 else 0)
        for l,f in zip(s.legs,legs): l.rotation_euler=(rad(-f),0,0)
        s.neck.rotation_euler=(rad(-head[0]),rad(head[2]),rad(head[1])); return s
# his real frog hat (Roblox catalog model), squeezed to the size of his head so there is no space between
import numpy as np
SC="/tmp/claude-0/s/579139748297/scratchpad/"
POMS=True
def froghat(par):
    a=np.load(SC+"castc/a124401168038606.npz"); q=a["v"]; v=np.stack([-q[:,0]*.885,q[:,2]*.80,q[:,1]+1.17],1); uv=a["u"]; fc=a["f"] if POMS else np.array([t for t in a["f"] if v[t][:,2].min()>-.08]); me=bpy.data.meshes.new("hat"); me.from_pydata(v.tolist(),[],fc.tolist()); l=me.uv_layers.new()
    for c in me.loops: l.data[c.index].uv=(uv[c.vertex_index][0],1-uv[c.vertex_index][1])
    m=bpy.data.materials.new("hat"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=.7; b.inputs["Specular IOR Level"].default_value=.2; t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(str(a["t"])); h=nt.nodes.new("ShaderNodeHueSaturation"); h.inputs["Saturation"].default_value=1.0; h.inputs["Value"].default_value=.98; nt.links.new(t.outputs[0],h.inputs["Color"]); nt.links.new(h.outputs[0],b.inputs["Base Color"]); b_=bmesh.new(); b_.from_mesh(me); bmesh.ops.remove_doubles(b_,verts=b_.verts,dist=.0015); b_.to_mesh(me); b_.free(); o=obj(me,m,par); q=o.modifiers.new("s","SUBSURF"); q.levels=q.render_levels=1
YE="ffd02e"; YD="f0b41c"
def raincoat(s): 
    b=s.body; rb((0,-.505,1.0),(.07,.05,1.98),YD,.02,par=b); [cyl((.17,-.52,z),.055,.05,"fff6dc",bev=.02,n=24,rot=(90,0,0),par=b) for z in (1.55,1.0,.45)]; rb((0,0,.05),(2.05,1.05,.14),YD,.05,par=b)
def Frog(mood="happy"): return Toy("pale",YE,"2f4a80","ffffff",.6,mood,froghat,raincoat,cuff=YD,frk="b9704c")
# real Roblox catalog hair (detailed strands). tint = new colour, up = lift so the eyes stay clear, k = (width, depth, height)
def real(i,tint=None,up=0,k=(1,1,1),fwd=0,bright=1,gain=1.5,turn=0):
    def f(par):
        a=np.load(SC+"hair/a%d.npz"%i); q=a["v"]; o=dict(HatAttachment=1.2,HairAttachment=1.2).get(str(a["at"]),1.2); v=np.stack([-q[:,0]*k[0],q[:,2]*k[1]-fwd,q[:,1]*k[2]+o+up],1); uv=a["u"]
        fc=a["f"]; _,w_=np.unique(np.round(v,2),axis=0,return_inverse=True); _,k1=np.unique(np.sort(w_.ravel()[fc],1),axis=0,return_index=True); fc=fc[np.sort(k1)]      # no doubled-up faces: they turn black
        me=bpy.data.meshes.new("hair"); me.from_pydata(v.tolist(),[],fc.tolist()); l=me.uv_layers.new(); idx=[c.vertex_index for c in me.loops]; l.data.foreach_set("uv",np.stack([uv[idx,0],1-uv[idx,1]],1).ravel())
        m=bpy.data.materials.new("hair"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=.55; b.inputs["Specular IOR Level"].default_value=.3; t=nt.nodes.new("ShaderNodeTexImage"); im=t.image=bpy.data.images.load(str(a["t"]),check_existing=True); out=t.outputs[0]
        if tint:      # keep the light and dark of the strands, change the colour
            px=np.array(im.pixels[:]).reshape(-1,4); g=px[:,:3]@np.array([.3,.59,.11]); g=g[px[:,3]>.5]; lo,hi=np.percentile(g,[4,96]); lo,hi=(c/12.92 if c<.04 else ((c+.055)/1.055)**2.4 for c in (lo,hi)); w=nt.nodes.new("ShaderNodeRGBToBW"); r=nt.nodes.new("ShaderNodeMapRange"); r.inputs["From Min"].default_value=lo; r.inputs["From Max"].default_value=max(hi,lo+.01); r.inputs["To Min"].default_value=.38; r.inputs["To Max"].default_value=gain
            x=nt.nodes.new("ShaderNodeVectorMath"); x.operation="SCALE"; x.inputs[0].default_value=lin(H(tint)); nt.links.new(out,w.inputs[0]); nt.links.new(w.outputs[0],r.inputs["Value"]); nt.links.new(r.outputs[0],x.inputs["Scale"]); out=x.outputs[0]
        else: h=nt.nodes.new("ShaderNodeHueSaturation"); h.inputs["Value"].default_value=bright; nt.links.new(out,h.inputs["Color"]); out=h.outputs[0]
        nt.links.new(out,b.inputs["Base Color"]); ac=nt.nodes.new("ShaderNodeMath"); ac.operation="GREATER_THAN"; ac.inputs[1].default_value=.6; nt.links.new(t.outputs["Alpha"],ac.inputs[0]); nt.links.new(ac.outputs[0],b.inputs["Alpha"]); sc.cycles.transparent_max_bounces=32; return obj(me,m,par,r=(0,0,turn))
    return f
# hairstyles (all different)
def hr(c,parts,vox=.03,sm=5): return lambda par:melt(parts,M(c,.38,.25),par,vox,sm)
cap_=lambda z=1.08,r=.7,f=-.02:[((0,.06,z-.1),r,(1,1,.62)),((0,.16,.78),.66,(1.02,.9,.9))]
def H_curl(c): r=random.Random(c); return hr(c,cap_()+[((.5*cos(a)*q,.5*sin(a)*q+.05,1.12+.2*(1-q)),.2) for q in (1.1,.55) for a in [i*pi/5 for i in range(10)]])
def H_bun(c): return hr(c,cap_()+[((0,.15,1.62),.3),((-.4,-.34,1.12),.3,(1.1,.7,.6),(0,25,20)),((.35,-.36,1.14),.34,(1.2,.7,.55),(0,-22,-20)),((-.62,-.1,.72),.14,(.8,.9,2)),((.62,-.1,.72),.14,(.8,.9,2))])
def H_side(c): return hr(c,cap_()+[((-.14,-.4,1.16),.42,(1.35,.72,.5),(0,-14,8)),((.44,-.28,1.06),.28,(.9,.9,.8)),((-.6,0,.86),.17,(.7,1.2,1.4)),((.6,0,.86),.17,(.7,1.2,1.4))])
def H_long(c): return hr(c,cap_()+[((0,.34,.35),.62,(1.1,.55,1.25)),((-.58,.12,.45),.24,(.8,1,2.5)),((.58,.12,.45),.24,(.8,1,2.5)),((-.25,-.42,1.14),.34,(1.2,.6,.5),(0,20,0)),((.3,-.42,1.14),.34,(1.2,.6,.5),(0,-20,0))])
def H_tails(c): return hr(c,cap_()+[((g*.86,.1,1.02),.27,(1,1,1.5)) for g in (-1,1)]+[((g*.28,-.42,1.13),.33,(1.1,.6,.5),(0,g*-18,0)) for g in (-1,1)])
def H_spike(c): return hr(c,cap_()+[((.42*cos(a),.42*sin(a),1.28),.2,(.7,.7,1.7),(30*sin(a)*-1,30*cos(a),0)) for a in [i*pi/4 for i in range(8)]]+[((0,0,1.42),.2,(.8,.8,1.7))])
def H_cap(c,c2):
    def f(par): cyl((0,.02,1.12),.68,.5,c,.6,.16,par=par); rb((0,-.78,.96),(.95,.6,.09),c,.045,par=par); decal(oval(0,1.14,.17,.17),c2,par,0,.69); ball((0,.02,1.38),.06,c2,par=par); melt([((0,.2,.72),.6,(1.1,.9,.55))],M("4a2f25"),par)
    return f
def H_beanie(c,c2): 
    def f(par): ball((0,.02,1.02),.7,c,(1,1,.82),par); cyl((0,.02,.99),.71,.26,c2,bev=.1,par=par); rock((0,.02,1.66),.17,c2,par=par)
    return f
# ------------------------------------------------ light, camera
def world(c,k): w=sc.world or bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes["Background"]; b.inputs[0].default_value=(*lin(H(c)),1); b.inputs[1].default_value=k
def sky(top,low,k=1,light=None):      # soft sky picture in the back, light from it all around
    w=sc.world or bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new; t=N("ShaderNodeTexCoord"); s=N("ShaderNodeSeparateXYZ"); r=N("ShaderNodeValToRGB"); b=N("ShaderNodeBackground"); o=N("ShaderNodeOutputWorld"); L(t.outputs["Generated"],s.inputs[0]); L(s.outputs[2],r.inputs[0]); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(*lin(H(low)),1); e[1].position=.5; e[1].color=(*lin(H(top)),1); L(r.outputs[0],b.inputs[0]); b.inputs[1].default_value=k; L(b.outputs[0],o.inputs[0])
def light(kind,p,at,e,c=(1,1,1),size=1,cone_=60):
    l=bpy.data.lights.new("l",kind); l.energy=e; l.color=c
    if kind=="AREA": l.size=size
    elif kind=="SUN": l.angle=rad(size)
    else: l.shadow_soft_size=size
    o=bpy.data.objects.new("l",l); sc.collection.objects.link(o); o.location=p; o.rotation_euler=(V(at)-V(p)).to_track_quat("-Z","Y").to_euler(); return o
CAM=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); sc.collection.objects.link(CAM); sc.camera=CAM
def cam(p,at,lens=35,f=0,focus=None,roll=0): CAM.location=p; CAM.rotation_euler=(V(at)-V(p)).to_track_quat("-Z","Y").to_euler(); CAM.rotation_euler.rotate_axis("Z",rad(roll)); c=CAM.data; c.lens=lens; c.clip_end=3000; c.dof.use_dof=f>0; c.dof.aperture_fstop=f or 1; c.dof.focus_distance=(V(focus or at)-V(p)).length
def setup(w,spp):
    sc.render.engine="CYCLES"; c=sc.cycles; c.samples=spp; c.use_adaptive_sampling=False; c.use_denoising=True; c.denoiser="OPENIMAGEDENOISE"; c.denoising_quality="BALANCED"; c.denoising_prefilter="FAST"; c.max_bounces=3; c.diffuse_bounces=2; c.glossy_bounces=1; c.sample_clamp_indirect=4; c.caustics_reflective=c.caustics_refractive=False; c.seed=3; c.use_light_tree=False; c.debug_bvh_type="DYNAMIC_BVH"
    sc.view_settings.view_transform="Khronos PBR Neutral"; sc.render.resolution_x=w; sc.render.resolution_y=w*9//16; sc.render.use_persistent_data=True; sc.render.image_settings.file_format="JPEG"; sc.render.image_settings.quality=95
def pack(fn):      # build something once, get one mesh back that can be placed many times
    a=set(sc.objects); fn(); o=weld(only=[x for x in sc.objects if x not in a]); me=o.data; bpy.data.objects.remove(o); return me
def weld(keep=(),only=None):      # everything that never moves becomes one thing (much faster to draw). keep = things that move
    kp=set()
    for k in keep: kp.add(k); kp.update(k.children_recursive)
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); V_=[];F_=[];MI=[];SMO=[];mats=[];mi={};n=0; gone=[]; ca={}
    for o in (only or list(sc.objects)):
        if only and o.type=="EMPTY": gone.append(o); continue
        if o.type=="MESH" and o.data.name.startswith("town"): continue
        if o.hide_render and o not in kp: gone.append(o); continue
        if o in kp or o.type not in("MESH","CURVE","FONT"): continue
        if o.matrix_world.translation.z<-400: continue
        key=o.data.name_full if o.type=="MESH" and not o.modifiers else None
        if key and key in ca: c0,lt,lv,pm,sm,cn0=ca[key]
        else:
            ev=o if key else o.evaluated_get(dg); me=o.data if key else ev.to_mesh(); c0=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get("co",c0); c0=c0.reshape(-1,3); lt=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get("loop_total",lt); lv=np.empty(len(me.loops),np.int32); me.loops.foreach_get("vertex_index",lv); pm=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get("material_index",pm); sm=np.empty(len(me.polygons),bool); me.polygons.foreach_get("use_smooth",sm); cn0=np.empty(len(me.loops)*3,np.float32); me.corner_normals.foreach_get("vector",cn0); cn0=cn0.reshape(-1,3)
            if key: ca[key]=(c0,lt,lv,pm,sm,cn0)
            else: ev.to_mesh_clear()
        mw=np.array(o.matrix_world); c=c0@mw[:3,:3].T+mw[:3,3]; cn=cn0@np.linalg.inv(mw[:3,:3]); cn/=np.linalg.norm(cn,axis=1,keepdims=True)+1e-9; ix=[]
        for m in ([q.material for q in o.material_slots] or [None]):
            k=m.name if m else ""
            if k not in mi: mi[k]=len(mats); mats.append(m)
            ix.append(mi[k])
        V_.append(c); F_.append((lt,lv+n,cn)); MI.append(np.array(ix)[np.minimum(pm,len(ix)-1)]); SMO.append(sm); n+=len(c); gone.append(o)
    me=bpy.data.meshes.new("town"); lt=np.concatenate([f[0] for f in F_]); lv=np.concatenate([f[1] for f in F_]); me.vertices.add(n); me.vertices.foreach_set("co",np.concatenate(V_).astype(np.float32).ravel()); me.loops.add(len(lv)); me.loops.foreach_set("vertex_index",lv); me.polygons.add(len(lt)); me.polygons.foreach_set("loop_start",np.concatenate([[0],np.cumsum(lt)[:-1]]).astype(np.int32)); [me.materials.append(m) for m in mats]; me.polygons.foreach_set("material_index",np.concatenate(MI).astype(np.int32)); me.polygons.foreach_set("use_smooth",np.concatenate(SMO)); me.update(calc_edges=True); me.normals_split_custom_set(np.concatenate([f[2] for f in F_]))
    bpy.data.batch_remove(gone); o=bpy.data.objects.new("town",me); sc.collection.objects.link(o); only or print("WELD",len(gone),"things",len(lt),"faces"); return o
def haze(c="d3ecf7",near=12,far=150,top=.6):      # far things melt into the bright air
    for m in bpy.data.materials:
        m.cycles.emission_sampling="NONE"      # or every thing in town counts as a lamp: 10x slower
        if not m.use_nodes or "hz" in m: continue
        nt=m.node_tree; o=next((n for n in nt.nodes if n.type=="OUTPUT_MATERIAL"),None)
        if not o or not o.inputs[0].links: continue
        m["hz"]=1; a=o.inputs[0].links[0].from_socket; d=nt.nodes.new("ShaderNodeCameraData"); r=nt.nodes.new("ShaderNodeMapRange"); r.inputs["From Min"].default_value=near; r.inputs["From Max"].default_value=far; r.inputs["To Max"].default_value=top
        lp=nt.nodes.new("ShaderNodeLightPath"); k=nt.nodes.new("ShaderNodeMath"); k.operation="MULTIPLY"; e=nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value=(*lin(H(c)),1); x=nt.nodes.new("ShaderNodeMixShader"); L=nt.links.new
        L(d.outputs["View Distance"],r.inputs["Value"]); L(r.outputs[0],k.inputs[0]); L(lp.outputs["Is Camera Ray"],k.inputs[1]); L(k.outputs[0],x.inputs[0]); L(a,x.inputs[1]); L(e.outputs[0],x.inputs[2]); L(x.outputs[0],o.inputs[0])
def shoot(fn): sc.render.filepath=fn; bpy.ops.render.render(write_still=True)
# ------------------------------------------------ cookies
def cookie(par=None,p=(0,0,0),r=(0,0,0),s=1,seed=1,dough="d99a52",chip="4a2a1c",bite=False):      # lies flat, looking up
    e=E(p,par,r,s); q=random.Random(seed); parts=[((.46*cos(a)*(1+.05*q.random()),.46*sin(a),0),.5,(1,1,.26)) for a in [i*2*pi/9+q.random()*.2 for i in range(9)]]+[((0,0,.01),.72,(1,1,.22))]; cut=[ball((.95+.1*i,-.62+.42*i,0),.3,dough) for i in range(3)] if bite else ()
    melt(parts,M(dough,.6,0),e,.035,4,cut); k=0
    while k<11:
        x,y=q.uniform(-.75,.75),q.uniform(-.75,.75)
        if math.hypot(x,y)>.74 or (bite and x>.5): continue
        rock((x,y,.15),q.uniform(.075,.13),M(chip,.3,.3),(1,1,.75),e,1); k+=1
    return e

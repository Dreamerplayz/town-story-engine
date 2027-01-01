# the same shapes as in lib.py, made directly (Blender's own buttons get very slow in a big scene)
import bmesh
def _ob(me,p,rot,m,par,sm_): 
    me.materials.append(m)
    if sm_: me.polygons.foreach_set("use_smooth",[True]*len(me.polygons))
    o=link(bpy.data.objects.new("x",me)); o.location=p; o.rotation_euler=rot; o.parent=par; return o
def bx(p,s,m,rot=(0,0,0),bev=.08,par=None):
    a,b,c=[q/2 for q in s]; me=bpy.data.meshes.new("b"); me.from_pydata([(x,y,z) for x in (-a,a) for y in (-b,b) for z in (-c,c)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); o=_ob(me,p,rot,m,par,False)
    if bev>.012: q=o.modifiers.new("b","BEVEL"); q.width=min(bev,min(s)*.45); q.segments=2
    return o
def ball(p,r,m,s=(1,1,1),par=None,seg=24): b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=seg,v_segments=seg//2,radius=r); me=bpy.data.meshes.new("s"); b.to_mesh(me); b.free(); o=_ob(me,p,(0,0,0),m,par,True); o.scale=s; return o
def cone(p,r,h,m,r2=0,n=9,rot=(0,0,0),par=None,smooth=False):
    b=bmesh.new(); bmesh.ops.create_cone(b,cap_ends=True,segments=n,radius1=r,radius2=max(r2,1e-5),depth=h); me=bpy.data.meshes.new("c"); b.to_mesh(me); b.free(); o=_ob(me,p,rot,m,par,smooth)
    if smooth: e=o.modifiers.new("s","EDGE_SPLIT"); e.split_angle=rad(40)
    return o

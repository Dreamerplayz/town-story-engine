"""blender -b -P preview.py -- p.json outdir : rough pictures of the Studio scene (not Roblox's own look, just shapes and framing)"""
import bpy, json, math, os, sys
from mathutils import Matrix, Vector
src, out, *many = sys.argv[sys.argv.index("--")+1:]
R = Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))
M = lambda c: R @ Matrix(((c[3],c[4],c[5],c[0]),(c[6],c[7],c[8],c[1]),(c[9],c[10],c[11],c[2]),(0,0,0,1)))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.engine = "BLENDER_WORKBENCH"; sh = sc.display.shading; sh.light = "STUDIO"; sh.color_type = "OBJECT"; sh.show_cavity = True; sh.show_shadows = True; sc.display.light_direction = (.35, .45, .82); sh.shadow_intensity = .35; sc.view_settings.gamma = 1.0; sc.view_settings.exposure = 1.0
sc.render.resolution_x, sc.render.resolution_y = 360, 640; sc.view_settings.view_transform = "Standard"
def mesh(f, **k): f(**k); o = bpy.context.object; m = o.data; bpy.data.objects.remove(o); return m
P = bpy.ops.mesh; cube = mesh(P.primitive_cube_add, size=1); ball = mesh(P.primitive_uv_sphere_add, radius=.5, segments=24, ring_count=12); cyl = mesh(P.primitive_cylinder_add, radius=.5, depth=1); disc = mesh(P.primitive_cylinder_add, radius=.5, depth=.01)
lin = lambda c: tuple(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c)
for i, f in ([(os.path.basename(p)[:4], json.load(open(p))[0]) for p in many] if many else enumerate(json.load(open(src)))):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    def put(m, mw, c, a=1): o = bpy.data.objects.new("o", m); sc.collection.objects.link(o); o.matrix_world = mw; o.color = (*lin(c), a); return o
    for p in f["parts"]:
        m, s = M(p["cf"]), p["s"]
        if p["a"] < 1:
            if p["k"] == "Cylinder": g, z = cyl, Matrix.Rotation(math.pi/2, 4, "Y") @ Matrix.Diagonal((s[1], s[2], s[0], 1))
            elif p["k"] == "Head": g, z = cyl, Matrix.Rotation(math.pi/2, 4, "X") @ Matrix.Diagonal((1.25, 1.25, 1.25, 1))
            else: g, z = (ball if p["k"] in ("Ball", "Sphere") else cube), Matrix.Diagonal((*s, 1))
            put(g, m @ z, p["c"], 1-p["a"])
        for k, (x, y, w, h, r, *c) in enumerate(p["gui"]):       # front face seen from -Z: picture right is -X
            put(disc, m @ Matrix.Translation(((.5-x)*s[0], (.5-y)*s[1], -.02-.012*k)) @ Matrix.Rotation(math.radians(r), 4, "Z") @ Matrix.Diagonal((w*s[0], h*s[1], 1, 1)), c)
        if p.get("text"):
            t = bpy.data.curves.new("t", "FONT"); t.body = p["text"]; t.align_x = t.align_y = "CENTER"; t.size = min(s[1]*.8, s[0]*1.5/len(p["text"]))
            put(t, m @ Matrix.Translation((0, 0, -s[2]/2-.02)) @ Matrix.Rotation(math.pi, 4, "Y"), p["ink"])
    cd = bpy.data.cameras.new("c"); cd.sensor_fit = "VERTICAL"; cd.angle = math.radians(34); cam = bpy.data.objects.new("c", cd); sc.collection.objects.link(cam); cam.matrix_world = M(f["cam"]); sc.camera = cam
    sc.render.filepath = "%s/s%s.png" % (out, i); bpy.ops.render.render(write_still=True)

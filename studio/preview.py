"""blender -b -P preview.py -- p.json outdir : rough pictures of the Studio scene (not Roblox's own look, just shapes and framing)"""
import bpy, json, math, os, sys
from mathutils import Matrix, Vector
src, out, *many = sys.argv[sys.argv.index("--")+1:]
R = Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))
M = lambda c: R @ Matrix(((c[3],c[4],c[5],c[0]),(c[6],c[7],c[8],c[1]),(c[9],c[10],c[11],c[2]),(0,0,0,1)))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.engine = "BLENDER_WORKBENCH"; sh = sc.display.shading; sh.light = "STUDIO"; sh.color_type = "TEXTURE"; sh.show_cavity = True; sh.show_specular_highlight = False; sh.show_shadows = True; sc.display.light_direction = (.35, .45, .82); sh.shadow_intensity = .35; sc.view_settings.gamma = 1.0; sc.view_settings.exposure = 1.0
sc.render.resolution_x, sc.render.resolution_y = 360, 640; sc.view_settings.view_transform = "Standard"
def mesh(f, **k): f(**k); o = bpy.context.object; m = o.data; bpy.data.objects.remove(o); return m
P = bpy.ops.mesh; cube = mesh(P.primitive_cube_add, size=1); ball = mesh(P.primitive_uv_sphere_add, radius=.5, segments=24, ring_count=12); cyl = mesh(P.primitive_cylinder_add, radius=.5, depth=1); disc = mesh(P.primitive_cylinder_add, radius=.5, depth=.01)
for m in (cube, ball, cyl, disc): m.materials.append(None)
MATS = {}
plane = mesh(P.primitive_plane_add, size=1)
lin = lambda c: tuple(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c)
for i, f in ([(os.path.basename(p)[:4], json.load(open(p))[0]) for p in many] if many else [(i, f) for i, f in enumerate(json.load(open(src))) if i % 4 == int(os.environ.get("LANE", i % 4)) and (not os.environ.get("ONLY") or str(i) in os.environ["ONLY"].split(","))]):
    bpy.data.batch_remove(list(bpy.data.objects))
    def put(m, mw, c, a=1):
        o = bpy.data.objects.new("o", m); sc.collection.objects.link(o); o.matrix_world = mw; o.color = (*lin(c), a)
        if m in (cube, ball, cyl, disc):
            key = (*[round(v, 2) for v in c], round(a, 1))
            if key not in MATS: MATS[key] = bpy.data.materials.new("c"); MATS[key].diffuse_color = (*lin(c), a)
            o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = MATS[key]
        return o
    eye = Vector(f["cam"][:3]); fog = f.get("fog")
    for p in f["parts"]:
        m, s = M(p["cf"]), p["s"]
        if fog and max(s) < 120:       # rough fog and night: things fade with distance, unlit things get darker
            far = min(1, max(0, ((Vector(p["cf"][:3])-eye).length-fog[3])/(fog[4]-fog[3]))); dark = sum(fog[:3]) < 1.5
            c = p["c"] if max(p["c"]) > .97 and p["n"] in ("Glass", "LampGlow", "Moon", "Star", "TallHead", "Hall", "PorchLight") else [v*k for v, k in zip(p["c"], (.62, .68, .9) if dark else (1, 1, 1))]
            if p["n"] not in ("Moon", "Star"): p["c"] = [a*(1-far)+b*far for a, b in zip(c, fog)]
        if p["a"] < 1:
            if p["k"] == "Cylinder": g, z = cyl, Matrix.Rotation(math.pi/2, 4, "Y") @ Matrix.Diagonal((s[1], s[2], s[0], 1))
            elif p["k"] == "Head": g, z = cyl, Matrix.Rotation(math.pi/2, 4, "X") @ Matrix.Diagonal((1.25*s[1], 1.25*s[1], 1.25*s[1], 1))
            else: g, z = (ball if p["k"] in ("Ball", "Sphere") else cube), Matrix.Diagonal((*s, 1))
            put(g, m @ z, p["c"], 1-p["a"])
        for k, (x, y, w, h, r, *c) in enumerate(p["gui"]):       # front face seen from -Z: picture right is -X
            if p["n"].startswith("FacePlate"):       # flat bars, round ends if asked, each just in front of the last
                W, H, e = w*s[0]/2, h*s[1]/2, min(w*s[0], h*s[1])/2 if c.pop() else 0
                pts = [(sx*(W-e)+e*math.cos(t), sy*(H-e)+e*math.sin(t)) for q, (sx, sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))) for t in [math.pi/2*(q+j/6) for j in range(7)]]
                me = bpy.data.meshes.new("bar"); me.from_pydata([(a, b, 0) for a, b in pts], [], [tuple(range(len(pts)))]); key = ("face", *[round(v, 2) for v in c])
                if key not in MATS: MATS[key] = bpy.data.materials.new("c"); MATS[key].diffuse_color = (*lin(c), 1)
                me.materials.append(MATS[key]); put(me, m @ Matrix.Translation(((.5-x)*s[0], (.5-y)*s[1], -.011-.0004*k)) @ Matrix.Rotation(math.radians(r), 4, "Z"), c); continue
            put(disc, m @ Matrix.Translation(((.5-x)*s[0], (.5-y)*s[1], -.02-.012*k)) @ Matrix.Rotation(math.radians(r), 4, "Z") @ Matrix.Diagonal((w*s[0], h*s[1], 1, 1)), c)
        if p.get("face"):            # the real catalogue face
            im = bpy.data.images.load("%s/%s.png" % (os.environ["FACES"], p["face"]), check_existing=True); mt = bpy.data.materials.get(p["face"]) or bpy.data.materials.new(p["face"]); mt.use_nodes = True
            if not mt.node_tree.nodes.get("pic"): n = mt.node_tree.nodes.new("ShaderNodeTexImage"); n.name = "pic"; n.image = im; mt.node_tree.nodes.active = n
            k = s[1]*1.25; pl = bpy.data.meshes.get("f"+p["face"]) or plane.copy(); pl.name = "f"+p["face"]; pl.materials.clear(); pl.materials.append(mt)
            put(pl, m @ Matrix.Translation((0, 0, -.515*k)) @ Matrix.Rotation(math.pi, 4, "Y") @ Matrix.Diagonal((k*.98, k*.98, 1, 1)), (1, 1, 1))
        if p.get("text"):
            t = bpy.data.curves.new("t", "FONT"); t.body = p["text"]; t.align_x = t.align_y = "CENTER"; t.size = min(s[1]*.8, s[0]*1.5/max(map(len, p["text"].split("\n"))))
            put(t, m @ Matrix.Translation((0, 0, -s[2]/2-.02)) @ Matrix.Rotation(math.pi, 4, "Y"), p["ink"])
    cd = bpy.data.cameras.new("c"); cd.sensor_fit = "VERTICAL"; cd.angle = math.radians(f.get("fov", 45)); cd.clip_start = .1; cd.clip_end = 5000; cam = bpy.data.objects.new("c", cd); sc.collection.objects.link(cam); cam.matrix_world = M(f["cam"]); sc.camera = cam
    sc.render.filepath = "%s/s%s.png" % (out, i); bpy.ops.render.render(write_still=True)

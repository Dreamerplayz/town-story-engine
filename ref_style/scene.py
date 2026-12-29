"""Reference-style renderer: rigid classic walk, marching crowds, hazy beige road.
    blender -b --python ref_style/scene.py -- <shot|lineup> [--res 1080x1920] [--samples 16] [--step 1] [--only a-b]
"""
import json, math, os, random, sys
import bpy
from mathutils import Vector, Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); B = os.path.join(HERE, "build")
sys.path[:0] = [HERE]
import cast as WD
import numpy as np
WD.rgb = lambda h: np.array([int(h.lstrip('#')[i:i+2], 16)/255 for i in (0, 2, 4)])
import importlib, stage
A = sys.argv[sys.argv.index("--")+1:]; opt = lambda n, d: A[A.index(n)+1] if n in A else d
STORY = opt("--story", ""); SH = importlib.import_module(STORY+".shots" if STORY else "shots")
SHOT = A[0]; RES = [int(v) for v in opt("--res", "1080x1920").split("x")]; SAMPLES = int(opt("--samples", 16)); STEP = int(opt("--step", 1))
OUT = opt("--out", os.path.join(B, STORY, "frames", SHOT)); os.makedirs(OUT, exist_ok=True)
lin = lambda h: tuple(((v+.055)/1.055)**2.4 if v > .04045 else v/12.92 for v in WD.rgb(h))+(1,)
SET = SH.SHOTS[SHOT].get("set", "road"); spec0 = SH.SHOTS[SHOT]; ENV = dict(stage.SETS[SET][1], **SH.SHOTS[SHOT].get("env", {})); FOG, SKY = ENV.get("haze", ("#B9AD9F", "#A0968F"))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; col = sc.collection
sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x, sc.render.resolution_y = RES; sc.render.fps = SH.FPS
ee = sc.eevee; ee.taa_render_samples = SAMPLES
for k, v in dict(use_shadows=True, use_raytracing=False, use_fast_gi=False, shadow_ray_count=int(opt("--rays", 1)), shadow_step_count=int(opt("--ssteps", 4)), shadow_resolution_scale=float(opt("--sres", 1))).items():
    try: setattr(ee, k, v)
    except Exception: pass
sc.view_settings.view_transform = "Standard"; sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.compression = 15

# haze: every surface fades to the fog colour with distance from the lens
def fogged(nt, bsdf):
    o = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"); cd = nt.nodes.new("ShaderNodeCameraData"); mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value, mr.inputs[4].default_value = ENV["fog"][0], ENV["fog"][1], 0, 1; mr.interpolation_type = "SMOOTHERSTEP" if False else "LINEAR"
    pw = nt.nodes.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = .62
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = lin(FOG); mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(cd.outputs["View Distance"], mr.inputs[0]); nt.links.new(mr.outputs[0], pw.inputs[0]); nt.links.new(pw.outputs[0], mx.inputs[0]); nt.links.new(bsdf.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0])
def mat(name, color=None, tex=None, decal=None, rough=.75, interp="Linear"):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = .18
    if color: b.inputs["Base Color"].default_value = lin(color)
    if tex or decal:
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(tex or decal, check_existing=True); t.interpolation = interp; t.name = "TEX"
        if tex: nt.links.new(t.outputs[0], b.inputs["Base Color"])
        else:
            t.extension = "CLIP"; mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[6].default_value = lin(color)
            nt.links.new(t.outputs[1], mx.inputs[0]); nt.links.new(t.outputs[0], mx.inputs[7]); nt.links.new(mx.outputs[2], b.inputs["Base Color"])
    fogged(nt, b); return m
conv = lambda p: Vector((p[0], -p[2], p[1]))
def mesh(name, g, off=Vector((0, 0, 0))):
    if name in bpy.data.meshes: return bpy.data.meshes[name]
    me = bpy.data.meshes.new(name); me.from_pydata([conv(v)+off for v in g["verts"]], [], g["faces"]); uv = me.uv_layers.new(name="UVMap")
    for l in me.loops: u, v = g["uvs"][l.vertex_index]; uv.data[l.index].uv = (u, 1-v)
    for p in me.polygons: p.use_smooth = True
    try: me.normals_split_custom_set_from_vertices([conv(n).normalized() for n in g["normals"]])
    except Exception as e: print("normals", name, e)
    me.materials.append(None); return me
def obj(name, me, m, parent=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, me); col.objects.link(o); o.parent = parent; o.location = loc
    if m: o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = m
    return o
BODY = json.load(open(os.path.join(WD.AV, "tess", "avatar.json")))["parts"]; HAIR = {}
class Doll:
    def __init__(s, outfit, face="flat", size=1.0, lead=False):
        s.outfit = outfit; c = WD.CAST[outfit]; s.root = bpy.data.objects.new("root", None); col.objects.link(s.root); s.size = size; s.root.scale = (size,)*3; s.p = {}
        wear = mat("wear_"+outfit, tex=os.path.join(B, "wear", outfit+".png"))
        s.p["Torso"] = obj("torso", mesh("Torso", BODY["Torso"]), wear, s.root, (0, 0, 3))
        for n in ("Left Arm", "Right Arm", "Left Leg", "Right Leg"):
            g = BODY[n]; s.p[n] = obj(n, mesh(n, g, conv(g["center"])-conv(g["pivot"])), wear, s.p["Torso"], conv(g["pivot"]))
        g = BODY["Head"]; s.p["Head"] = obj("Head", mesh("Head", g, conv(g["center"])-conv(g["pivot"])), None, s.p["Torso"], conv(g["pivot"]))
        s.skin = c.get("skin", WD.SKIN); s.lead = lead; s.face(face)
        av, hid, _ = c["hair"]
        if (av, hid) not in HAIR: HAIR[av, hid] = next(a for a in json.load(open(os.path.join(WD.AV, av, "avatar.json")))["accessories"] if int(a["id"]) == hid)
        obj("hair", mesh("hair%d" % hid, HAIR[av, hid], conv(g["center"])-conv(g["pivot"])), mat("hair_"+outfit, tex=os.path.join(B, "hair", outfit+".png")), s.p["Head"], c.get("lift", (0, 0, 0)))
    def face(s, f):
        s.p["Head"].material_slots[0].link = "OBJECT"; s.p["Head"].material_slots[0].material = mat("face_%s_%s" % (s.skin, f), color=s.skin, decal=os.path.join(B, "faces", f+".png"), interp="Cubic")
    def pose(s, x, y, yaw=0, z=0, phase=0, amt=1.0, legs=42, arms=30, **k):
        """Stiff classic walk: straight limbs, wide even leg scissor, arms opposite, almost no body motion, no spring."""
        R = math.radians; sw = math.sin(phase); sw = math.copysign(abs(sw)**.86, sw); lg, ar = legs*amt*sw, arms*amt*sw
        drop = 2*(1-math.cos(R(lg)))*.82
        s.root.location = (x, y, z); s.root.rotation_euler = (R(k.get("pitch", 0)), R(k.get("roll", 0)), R(yaw)); s.root.scale = (s.size*k.get("sc", 1),)*3
        t = s.p["Torso"]; t.location = (0, 0, 3-drop); t.rotation_euler = (R(k.get("lean", 0)-1.5*amt), 0, R(k.get("twist", 0)+3*amt*sw))
        ll, rl = k.get("ll", 0), k.get("rl", 0)
        s.p["Left Leg"].rotation_euler = (R(lg+ll), 0, 0); s.p["Right Leg"].rotation_euler = (R(-lg+rl), 0, 0)
        la, ra = k.get("larm", (0, 0)), k.get("rarm", (0, 0)); ka = k.get("armk", 1)
        s.p["Left Arm"].rotation_euler = (R(-ar*ka*k.get("lk", 1)+la[0]), R(3+la[1]), 0); s.p["Right Arm"].rotation_euler = (R(ar*ka*k.get("rk", 1)+ra[0]), R(-3-ra[1]), 0)
        s.p["Head"].rotation_euler = (R(k.get("nod", 0)), R(k.get("tilt", 0)), R(k.get("turn", 0)-3*amt*sw))
    def show(s, v):
        for o in [s.root]+list(s.root.children_recursive): o.hide_render = not v

# ------------------------------------------------------------ world: dead-straight road, dirt shoulders, bare trees
def quad(name, x0, x1, y0, y1, z, m):
    me = bpy.data.meshes.new(name); me.from_pydata([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [], [(0, 1, 2, 3)]); me.materials.append(m); o = bpy.data.objects.new(name, me); col.objects.link(o)
def dusty(name, c, s=.05):
    m = mat(name, color=c, rough=1); nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); tc = nt.nodes.new("ShaderNodeNewGeometry"); n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = s; n.inputs["Detail"].default_value = 6
    r = nt.nodes.new("ShaderNodeValToRGB"); a = WD.rgb(c); hx = lambda v: "#%02x%02x%02x" % tuple(int(min(1, q)*255) for q in v); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].position = .7; r.color_ramp.elements[0].color = lin(hx(a*.93)); r.color_ramp.elements[1].color = lin(hx(a*1.05))
    nt.links.new(tc.outputs["Position"], n.inputs["Vector"]); nt.links.new(n.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs["Base Color"]); return m
if ENV["fog"][0] < 30 and SET != "porch":
    Y0, Y1 = -900, 900
    quad("dirt", -900, 900, Y0, Y1, 0, dusty("dirt", "#A08F74")); quad("road", -17, 17, Y0, Y1, .02, dusty("road", "#8F836F", .12))
    quad("line", 3.9, 4.5, Y0, Y1, .03, mat("line", "#4A3829", rough=1))
    for s in (-1, 1): quad("kerb%d" % s, s*17-.3, s*17+.3, Y0, Y1, .04, mat("kerb", "#C3B595", rough=1))
elif SET == "porch": quad("dirt", -900, 900, -900, 900, 0, dusty("grass", "#8A8A5C"))
def tree(x, y, h, seed):
    r = random.Random(seed); V, F = [], []
    def limb(p, d, l, w, k):
        q = p+d*l; a = d.orthogonal().normalized(); b = d.cross(a); i = len(V)
        for c, ww in ((p, w), (q, w*.62)):
            for j in range(6): t = j*math.pi/3; V.append(c+(a*math.cos(t)+b*math.sin(t))*ww)
        F.extend([(i+j, i+(j+1) % 6, i+6+(j+1) % 6, i+6+j) for j in range(6)])
        if k: 
            for _ in range(3 if k > 2 else 2): limb(q-d*l*r.uniform(0, .25), (d+Vector((r.uniform(-.8, .8), r.uniform(-.8, .8), r.uniform(-.1, .5)))).normalized(), l*r.uniform(.55, .8), w*.6, k-1)
    limb(Vector((x, y, -.3)), Vector((r.uniform(-.1, .1), 0, 1)).normalized(), h*.34, h*.05, 4)
    me = bpy.data.meshes.new("tree"); me.from_pydata(V, [], F); me.materials.append(mat("bark", "#574638", rough=1)); col.objects.link(bpy.data.objects.new("tree", me))
rt = random.Random(4)
if ENV["fog"][0] < 60:
  for i in range(26): sd = rt.choice((-1, 1)); tree(sd*rt.uniform(24, 70), -190+i*16, rt.uniform(13, 24), i)
if ENV["fog"][0] < 60:
 hill = mat("hill", "#8E7E66", rough=1)
 for i in range(16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1, location=(rt.choice((-1, 1))*rt.uniform(90, 200), rt.uniform(-250, 250), -6)); o = bpy.context.object; o.scale = (rt.uniform(40, 80), rt.uniform(40, 80), rt.uniform(12, 24)); o.data.materials.append(hill)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes["Background"]
g = nt.nodes.new("ShaderNodeTexCoord"); sx = nt.nodes.new("ShaderNodeSeparateXYZ"); r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color = lin(FOG); r.color_ramp.elements[0].position = .02; r.color_ramp.elements[1].color = lin(SKY); r.color_ramp.elements[1].position = .45
nt.links.new(g.outputs["Generated"], sx.inputs[0]); nt.links.new(sx.outputs[2], r.inputs[0]); lp = nt.nodes.new("ShaderNodeLightPath"); bg2 = nt.nodes.new("ShaderNodeBackground"); bg2.inputs[0].default_value = lin(ENV["amb"]); bg2.inputs[1].default_value = ENV["ambp"]
mx = nt.nodes.new("ShaderNodeMixShader"); nt.links.new(r.outputs[0], bg.inputs[0]); nt.links.new(lp.outputs[0], mx.inputs[0]); nt.links.new(bg2.outputs[0], mx.inputs[1]); nt.links.new(bg.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], nt.nodes["World Output"].inputs[0])
L = bpy.data.lights.new("sun", "SUN"); L.energy = ENV["power"]; L.angle = math.radians(2.2); L.color = ENV["suncol"]; so = bpy.data.objects.new("sun", L); col.objects.link(so)
so.rotation_euler = Vector(SH.SHOTS[SHOT].get("sun", ENV["sun"])).to_track_quat("-Z", "Y").to_euler()
for p, colr, e in ENV["lamps"]:
    l = bpy.data.lights.new("lamp", "POINT"); l.energy = e; l.color = lin(colr)[:3]; l.shadow_soft_size = .6; lo = bpy.data.objects.new("lamp", l); lo.location = p; col.objects.link(lo)
# ------------------------------------------------------------ places and props from stage.py, merged into one mesh per prop
def glow(h):
    n = "glow"+h
    if n in bpy.data.materials: return bpy.data.materials[n]
    m = bpy.data.materials.new(n); m.use_nodes = True; e = next(q for q in m.node_tree.nodes if q.type == "BSDF_PRINCIPLED"); e.inputs["Base Color"].default_value = (0, 0, 0, 1); e.inputs["Emission Color"].default_value = lin(h); e.inputs["Emission Strength"].default_value = 1.15; return m
def pic(t):
    n = "pic_"+t
    if n in bpy.data.materials: return bpy.data.materials[n]
    m = mat(n, tex=os.path.join(B, "tex", t), rough=.95); nt = m.node_tree; tx = nt.nodes["TEX"]; e = next(q for q in nt.nodes if q.type == "BSDF_PRINCIPLED"); nt.links.new(tx.outputs[1], e.inputs["Alpha"]) if tx.image.depth == 32 else None
    if tx.image.depth == 32: m.surface_render_method = "DITHERED"
    return m
from mathutils import Euler
def build(name, prims, parent=None, walls=False):
    import bmesh
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap"); mats, idx = [], {}
    for p in prims:
        k = p[0]; colr = p[2] if k == "tq" else p[4] if k == "c" else p[3]
        m = pic(colr) if k == "t" else glow(colr[1:]) if colr[0] == "*" else mat("c"+colr, color=colr if len(colr) == 7 else "#"+"".join(q*2 for q in colr[1:]), rough=.8)
        if m.name not in idx: idx[m.name] = len(mats); mats.append(m)
        f0 = len(bm.faces); tmp = bmesh.new()
        if k == "b": bmesh.ops.create_cube(tmp, size=1); bmesh.ops.scale(tmp, vec=p[2], verts=tmp.verts); w = min(.07, min(p[2])*.25); (bmesh.ops.bevel(tmp, geom=tmp.edges[:], offset=w, segments=1, affect="EDGES") if w > .02 and max(p[2]) < 30 else None); M = Matrix.Translation(p[1]) @ Euler([math.radians(a) for a in p[4]]).to_matrix().to_4x4()
        elif k == "c": bmesh.ops.create_cone(tmp, cap_ends=True, segments=28, radius1=p[2], radius2=p[2] if p[6] is None else p[6], depth=p[3]); M = Matrix.Translation(p[1]) @ {"z": Matrix(), "x": Matrix.Rotation(math.pi/2, 4, "Y"), "y": Matrix.Rotation(-math.pi/2, 4, "X")}[p[5]]
        elif k == "s": bmesh.ops.create_uvsphere(tmp, u_segments=16, v_segments=10, radius=p[2]); bmesh.ops.scale(tmp, vec=p[4], verts=tmp.verts); M = Matrix.Translation(p[1])
        else:
            w, h = p[2]; vs = [tmp.verts.new(q) for q in ((w/2, 0, -h/2), (-w/2, 0, -h/2), (-w/2, 0, h/2), (w/2, 0, h/2))]; tmp.faces.new(vs); M = Matrix.Translation(p[1]) @ Euler([math.radians(a) for a in p[4]]).to_matrix().to_4x4()
        vm = {v: bm.verts.new(M @ v.co) for v in tmp.verts}
        for f in tmp.faces:
            g = bm.faces.new([vm[v] for v in f.verts]); g.material_index = idx[m.name]; g.smooth = k in "s" or (k == "c" and len(f.verts) == 4)
            if k == "t":
                for l, q in zip(g.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = q
        tmp.free()
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    o = bpy.data.objects.new(name, me); col.objects.link(o); o.parent = parent; o.rotation_mode = "XYZ"; return o
def side(p): return p[0] == "b" and p[2][2] > 5 and p[2][0] <= .5 and p[2][1] > 8                 # side walls let the light through
_pr = stage.SETS[SET][0]()
if spec0.get("lift") is not None: _pr = [p[:1]+((p[1][0], p[1][1]-6, p[1][2]-spec0["lift"]),)+p[2:] for p in _pr]     # hang a close-up in front of the room
if _pr:
    build("set", [p for p in _pr if not side(p)]); w = [p for p in _pr if side(p)]
    if w: build("sides", w).visible_shadow = False
cd = bpy.data.cameras.new("c"); cam = bpy.data.objects.new("c", cd); col.objects.link(cam); sc.camera = cam; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 24; cd.clip_end = 3000; cd.clip_start = .1
def look(p, t, fov, roll=0):
    p, t = Vector(p), Vector(t); cam.location = p; cam.rotation_euler = ((t-p).to_track_quat("-Z", "Y").to_matrix() @ Matrix.Rotation(math.radians(roll), 3, "Z")).to_euler(); cd.angle = math.radians(fov)

spec = SH.SHOTS[SHOT]; n = spec["frames"]; dolls = {}
for k, d in spec["dolls"].items(): dolls[k] = Doll(**d)
props = {}
for k, q in spec.get("props", {}).items():
    kind, on = (q if isinstance(q, tuple) else (q, None)); o = props[k] = build(k, stage.PROPS[kind](), None)
    if on: o.parent = dolls[on[0]].root if on[1] == "root" else dolls[on[0]].p[on[1]]
    if kind in ("flash", "spray", "splash", "water", "music", "star"): o.visible_shadow = False
a, b = (int(v) for v in opt("--only", "0-%d" % (n-1)).split("-"))
from bpy_extras.object_utils import world_to_camera_view as w2c
def apply(sc_, dg=None):
    f = sc_.frame_current; st = spec["at"](f/SH.FPS); look(*st["cam"]); cp = cam.location.copy(); fw = (Vector(st["cam"][1])-cp).normalized()
    ha = math.radians(st["cam"][2])/2*1.15
    for k, d in dolls.items():
        q = dict(st["dolls"][k]); fc = q.pop("face", None); v = Vector((q["x"], q["y"], 3))-cp; z = v.dot(fw)
        lat = abs(v.x*fw.y-v.y*fw.x)                       # keep it if in view or close enough to throw a shadow into view
        d.show(not q.pop("hide", False) and z > -1.5 and lat < z*math.tan(ha)*RES[0]/RES[1]+9 and v.length > 2.2)
        if fc: d.face(fc)
        if not q.get("amt", 1): u = f/SH.FPS+hash(k) % 7 if False else f/SH.FPS+sum(map(ord, k)) % 7; q["nod"] = q.get("nod", 0)+1.2*math.sin(u*2.6); q["twist"] = q.get("twist", 0)+.8*math.sin(u*1.7)
        d.pose(**q)
    for k, o in props.items():
        q = st.get("props", {}).get(k, {}); o.hide_render = q.get("hide", False); o.location = q.get("at", (0, 0, 0)); o.rotation_euler = [math.radians(v) for v in q.get("rot", (0, 0, 0))]; z = q.get("sc", 1); o.scale = z if isinstance(z, tuple) else (z,)*3
sc.render.use_persistent_data = True; sc.frame_start, sc.frame_end, sc.frame_step = a, b, STEP; sc.render.use_overwrite = "--force" in A
sc.frame_set(a); apply(sc); bpy.app.handlers.frame_change_pre.append(apply)
sc.render.filepath = os.path.join(OUT, "####"); bpy.ops.render.render(animation=True)

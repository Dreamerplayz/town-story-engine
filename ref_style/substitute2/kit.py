"""Shorthand for acting out shots, timed to the recorded voice."""
import json, math, os
FPS = 24; H = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(H, "..", "build", os.path.basename(H), "timings.json"))); L = T["lines"]; SHOTS = {}; ORDER = []
st = lambda i: L[i]["start"] if i < len(L) else T["duration"]
S = lambda t, a, b: (lambda u: u*u*(3-2*u))(max(0, min(1, (t-a)/(b-a))))
TB, BW = dict(at=(0, 1.2, -.65)), 2.25                # the dinner table, and how high its top is
sin = lambda t, hz=1, a=1, o=0: a*math.sin(2*math.pi*(t*hz+o))
def C(x, y, z, d, az=0, el=6, fov=34, roll=0):       # camera d away from a target; az 0 = in front of someone facing the lens, + = from picture-left
    d *= 1.2; a, e = math.radians(az), math.radians(el); return ((x+d*math.sin(a)*math.cos(e), y+d*math.cos(a)*math.cos(e), z+d*math.sin(e)), (x, y, z), fov, roll)
def A(x=0, y=0, **k): return dict(dict(x=x, y=y, phase=0, amt=0), **k)
def W(x, y, t, v=6.3, cyc=.82, o=0, **k): return dict(dict(x=x, y=y, phase=2*math.pi*(t/cyc+o), amt=1), **k)
SIT = dict(ll=88, rl=88)
def seat(x, y, **k): return A(x, y, z=-.22, **dict(SIT, **k))                       # a kid in a school chair
def lie(x, y, z, up=66, **k): return A(x, y, z=z, yaw=90, pitch=up, **k)              # in bed, head toward picture-left
def shot(i, dolls, at, set="class", n=1, props=None, frm=None, to=None, **k):
    """lines i .. i+n-1; at(t, D) gets seconds since the shot began and its length"""
    props = dict(props or {}); hall = dict(homehall=dict(at=(1.9, -7.7, 0)), landing=dict(at=(1.9, -4.75, 0)), landnight=dict(at=(1.9, -4.75, 0))).get(set)
    if hall and "dr" not in props:                     # every hallway has its door
        props["dr"] = "door"; at0 = at; at = lambda t, D: (lambda r: dict(r, props=dict(r.get("props", {}), dr=hall)))(at0(t, D))
    a = st(i) if frm is None else frm; b = st(i+n) if to is None else to; f0, f1 = round(a*FPS), round(b*FPS); D = (f1-f0)/FPS; name = "%03d" % i if frm is None else "%03db" % i
    SHOTS[name] = dict(frames=f1-f0, start=f0, set=set, dolls={d: dict(outfit=o, face=f, size=z) for d, (o, f, z) in dolls.items()}, at=lambda t: at(t, D), props=props or {}, **k); ORDER.append(name)
def upbed(t, **k): return A(1.9, -4.7, z=.75, **dict(dict(yaw=48, turn=-34, **SIT), **k))      # sitting up in bed
def word(i, k): return L[i]["words"][k][1]-st(i)      # when word k of line i is said, from the start of the line
def talk(q, i, t, a=0, b=99, idle="smile", s=""):      # mouth moves on the spoken words a..b of line i
    for w, p, e in L[i]["words"][a:b]:
        if p-st(i) <= t < e-st(i): return q+"_"+s+("small", "half", "small", "half")[int((t*FPS)/2.6) % 4]
    return q+"_"+idle
SAM, MOM, REAL, HEAD = ("kid", "s_flat", .76), ("mom", "m_smile", 1.0), ("real", "r_smile", 1.0), ("head", "p_grin", 1.22); JAX = ("convict", "flat", .76); JAX2 = ("convict", "sub_grin", .76)
KIDS = [("green", "smile", .76), ("checker", "smile", .74), ("denim", "smile", .78), ("beanie", "flat", .74), ("pinkc", "smile", .75), ("olive", "smile", .77), ("plaid", "flat", .75), ("isle", "smile", .74)]
SPOTS = [(-4.6, 0), (4.6, 0), (0, -4.6), (4.6, -4.6), (-4.6, -4.6), (0, -9.2), (4.6, -9.2), (-4.6, -9.2)]
def klass(skip=()): return {"k%d" % i: k for i, k in enumerate(KIDS) if i not in skip}
def sitting(skip=(), **k): return {"k%d" % i: seat(*p, **k) for i, p in enumerate(SPOTS) if i not in skip}

"""Paints the reference-style wardrobe: layered, creased classic-Roblox clothes, recoloured hair, classic faces.
    python ref_style/wardrobe.py      -> ref_style/build/wear/<outfit>.png, hair/<name>.png, faces/<name>.png, preview
"""
import json, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter, map_coordinates

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); ROOT = os.path.dirname(HERE)
AV = os.path.join(ROOT, "assets", "avatars_classic"); OUT = os.path.join(HERE, "build")
W, H = 4096, 2048
def rgb(h): h = h.lstrip("#"); return np.array([int(h[i:i+2], 16)/255 for i in (0, 2, 4)])
from cast import CAST, SKIN

# ---------------------------------------------------------------- cloth creases
def crease(seed, n=512):
    """Cloth: soft broad shading + short sharp wrinkles fanning diagonally (no swirls)."""
    r = np.random.RandomState(seed); yy, xx = np.mgrid[0:n, 0:n].astype(float)
    def nz(sy, sx): x = gaussian_filter(r.randn(n, n), (sy, sx), mode="wrap"); return x/x.std()
    broad = nz(34, 26); w = nz(45, 45)*9; mask = np.clip(nz(26, 26)*.6+.5, 0, 1); h = 0
    for sl, a in ((.55, 1.), (-.5, .8), (.08, .7)):
        b = nz(5.5, 24); b = map_coordinates(b, [yy+sl*xx+w, xx], order=1, mode="wrap"); h = h+a*np.maximum(0, 1-np.abs(b)*1.5)*np.roll(mask, int(a*170), 1)
    gy = np.gradient(gaussian_filter(h, 1.2), axis=0); gy = gaussian_filter(gy, .8); gy /= gy.std()
    fine = nz(1.2, 1.2)*.12
    return np.clip(.75*broad+.62*gy+fine, -2.4, 2.4)
SM = gaussian_filter(np.random.RandomState(2).randn(512, 512), 22, mode="wrap"); SM /= SM.std()
def smooth(u, y, sc=60): return map_coordinates(SM, [(y+3)*sc, (u+3)*sc], order=1, mode="wrap")
CR = {}
def folds(seed, u, y, sc=150):
    if seed not in CR: CR[seed] = crease(seed)
    return map_coordinates(CR[seed], [(y+3)*sc, (u+3)*sc], order=1, mode="wrap")
def grain(p, amt): return np.random.RandomState(3).normal(0, amt, len(p))[:, None]

class P:   # texels of one body part: x (own right +), y up, u across the current side, front/back/side masks
    def __init__(s, part, pos, nrm):
        s.part, s.x, s.y, s.z = part, pos[:, 0], pos[:, 1], pos[:, 2]; s.nx, s.ny, s.nz = nrm
        s.front, s.back, s.side = s.nz < -.5, s.nz > .5, abs(s.nx) > .5
        s.up, s.down = s.ny > .5, s.ny < -.5
        s.u = s.z if s.side else s.x
        s.uo = s.u + (0 if s.front else 2.3 if s.back else 4.1 if s.nx > 0 else 5.7)
        s.top = s.y*0+1 if s.up else (s.y*0-1 if s.down else s.y)
        s.n = len(s.x); s.fy = s.z*1.0+.37 if (s.up or s.down) else s.y      # along-cloth coordinate (tops of shoulders run front to back)
def fill(p, c): return np.tile(rgb(c) if isinstance(c, str) else c, (p.n, 1))
def put(o, m, c, a=1.0): o[m] = o[m]*(1-a)+(rgb(c) if isinstance(c, str) else c)*a
def line(o, d, w, c, a=.8):          # soft line where distance d ~ 0
    k = np.clip(1.4-np.abs(d)/w, 0, 1)[:, None]*a; o[:] = o*(1-k)+rgb(c)*k
def shade(o, p, seed, amt, lo=.72, sc=150):
    f = folds(seed, p.uo, p.fy+(0 if p.part == "torso" else 1.7), sc)
    k = 1+amt*f/2; edge = 1-.16*np.clip((np.abs(p.u)-.35)*2.2, 0, 1) if p.part == "torso" and not p.side else 1-.22*np.clip((np.abs(p.u)-.28)*3.2, 0, 1)
    o *= (k*edge*(lo+(1-lo)*np.clip((p.y+1.1)/1.5, 0, 1)))[:, None]

def hands(o, p, S, cut=-.74, cuff=None):
    if p.part not in ("la", "ra"): return
    if cuff is not None: put(o, (p.y < cut+.13) & ~p.up, cuff)
    line(o, p.y-cut, .018, "#201812", .7)
    m = (p.y < cut) | p.down; put(o, m, S.get("skin", SKIN))
def shoes(o, p, shoe, sole, lace=True, cut=-.7):
    m = p.y < cut; put(o, m, shoe); line(o, p.y-cut, .02, "#15110e", .7)
    if lace and p.front:
        for yy in (-.62, -.70, -.78): pass
        t = m & (np.abs(p.x) < .24) & (p.y > -.86); put(o, t, rgb(shoe)*.82)
        put(o, t & (np.floor((p.y+np.abs(p.x)*.25)*26) % 2 == 0), "#F4F1EA")
    put(o, (p.y < -.9) | p.down, sole)

# ---------------------------------------------------------------- tops
def neck(o, p, S, r=.36, dep=.24, rim=None):
    if not p.front and not p.up: return
    d = (p.x/r)**2+((p.top-1.0)/dep)**2 if p.front else (p.x/r)**2+(p.z/.42)**2
    if rim is not None: put(o, d < 1.45, rim)
    put(o, d < 1, S.get("skin", SKIN)); put(o, (d < 1) & (d > .78), rgb(S.get("skin", SKIN))*.78)
def lapels(o, p, col, w=.5, bottom=-.05, inner="#ECE8E0", tie=None, vest=None, dark="#0d0d10"):
    if not p.front: return
    k = np.clip((p.y-bottom)/(1-bottom), 0, 1); v = np.abs(p.x) < k*w*.72
    put(o, (np.abs(p.x) < k*w*1.35) & (p.y > bottom), col); line(o, np.abs(p.x)-k*w*1.35, .02, dark, .8)
    put(o, v & (p.y > bottom), vest or inner)
    if vest:
        kk = np.clip((p.y-.28)/.72, 0, 1); put(o, (np.abs(p.x) < kk*.34), inner)
        for b in (.18, .02): put(o, p.x**2+(p.y-b)**2 < .0012, "#15151a")
    line(o, np.where(p.y > bottom, np.abs(p.x)-k*w*.72, 9), .018, dark, .9)
    if tie: put(o, (np.abs(p.x) < .07+.035*(1-p.y)) & (p.y > max(bottom, .1)) & (p.y < .8), tie); put(o, (np.abs(p.x) < .1-.4*(.88-p.y)) & (p.y > .74) & (p.y < .9), rgb(tie)*1.25)

def top(p, S):
    if S.get("shirt"):
        o = fill(p, S.get("skin", SKIN))
        if S.get("under") and p.part == "torso": o = fill(p, S["under"]); shade(o, p, 31, .1, .88); neck(o, p, S, .34, .26, rgb(S["under"])*.8)
        if S.get("pants") and p.part == "torso": wear(o, p, S["pants"])
        wear(o, p, S["shirt"]); return np.clip(o, 0, 1)
    t = S["top"]; k = t["k"]; c = t.get("c", "#888888"); torso = p.part == "torso"; seed = t.get("seed", 1)
    o = fill(p, c); y, u = p.y, p.uo
    wav = .022*smooth(p.uo, y)
    if k == "stripes":
        n = t["n"]; put(o, np.floor((y+wav*.7+1)*n) % 2 == 0 if not p.up else np.floor((p.z+wav+.5)*n*.9) % 2 == 0, t["c2"]); shade(o, p, seed, t.get("f", .16)); neck(o, p, S, rim=t["c2"]) if torso else None
        o += grain(o, .018); 
        if torso and not p.up: line(o, y+.94, .03, "#0b0a08", .6)
        hands(o, p, S, t.get("cut", -.8))
    elif k == "hoodie":
        if t.get("satin"):       # metallic, high-contrast folds like the silver zip hoodie
            f = folds(seed, p.uo, p.fy+(0 if torso else 1.7), 95); f2 = folds(seed+1, p.uo, p.fy, 190)
            v = .62+.17*f+.06*f2; v *= .5+.5*np.clip((y+1.05)/.95, 0, 1); v = np.clip(v, .07, .95)
            o = np.stack([v*.97, v*1.0, v*.985], 1)
        else: shade(o, p, seed, .3)
        if torso and p.front:
            line(o, p.x+wav*.3, .018, "#20211f", .85); line(o, p.x+.035, .008, "#ffffff", .4)
            for s in (-1, 1): line(o, np.where((y < -.18) & (y > -.68), (s*p.x-.24)-(y+.68)*-.55-.02, 9), .016, "#1c1d1c", .7)
            line(o, np.where(np.abs(p.x) < .62, y+.70, 9), .014, "#1c1d1c", .5)
            d = np.abs(p.x)-(y-.42)*.62; put(o, (d < .22) & (y > .42), rgb(c)*1.05); line(o, np.where(y > .42, d-.22, 9), .02, "#2a2b2a", .7)
            put(o, (d < 0) & (y > .42), S.get("skin", SKIN)); line(o, np.where(y > .42, d, 9), .022, "#2a2b2a", .8)
        if torso and not p.up and not p.down: put(o, y+wav < -.84, "#17181a"); line(o, np.where(y < -.84, np.sin(p.u*70)*.05, 9), .02, "#3b3d3f", .5)
        hands(o, p, S, -.86, "#1b1c1e")
    elif k == "plaid":
        a, b = rgb(t["c2"]), rgb(t["c3"]); g = t.get("n", 3.2)
        fx, fy = (u*g+wav) % 1, (p.fy*g+wav) % 1
        o = o*(1-.55*((fx < .42)[:, None]))+a*.55*(fx < .42)[:, None]; o = o*(1-.55*((fy < .42)[:, None]))+a*.55*(fy < .42)[:, None]
        for f in (fx, fy): put(o, np.abs(f-.71) < .035, b, .75)
        shade(o, p, seed, .2)
        if torso and p.front:
            line(o, p.x, .016, "#0c0a09", .8)
            for b0 in (.45, .1, -.25, -.6): put(o, (p.x-.06)**2+(y-b0)**2 < .0011, "#E8E0D0")
            for s in (-1, 1): put(o, (np.abs(s*p.x-.27-(1-y)*.1) < .17) & (y > .72), rgb(c)*1.25+.03)
        if torso: neck(o, p, S, .28, .3)
        if t.get("fringe") and not p.up:
            ed = -.62+.05*np.sin(p.uo*61)+.04*np.sin(p.uo*143)
            put(o, (y < ed) & (p.part != "torso"), S.get("skin", SKIN)); put(o, (y < ed-.2) & torso, "#16120f")
        hands(o, p, S, -.66 if t.get("fringe") else -.8, None)
    elif k == "jacket":          # open jacket over a shirt
        pat = folds(seed+4, u, p.fy, 230)
        if t.get("print"): put(o, pat > .8, rgb(c)*.62); put(o, pat < -1.0, rgb(c)*1.3)
        shade(o, p, seed, .34)
        if torso and p.front:
            w = t.get("open", .3)+.05*np.sin(y*3); m = np.abs(p.x+.04) < w
            sh = fill(p, t.get("inner", "#EDE9E2")); shade(sh, p, seed+2, .13, .85); neck(sh, p, S, .3, .22, "#CFC9BF"); o[m] = sh[m]
            line(o, np.abs(p.x+.04)-w, .03, "#17100b", .85)
            col = (np.abs(p.x+.04) < w+.2) & (np.abs(p.x+.04) >= w) & (y > .5+.8*(np.abs(p.x)-w)); put(o, col, rgb(c)*.6)
            for s in (-1, 1):
                q = (np.abs(s*p.x-.72) < .19) & (np.abs(y-.18) < .2); line(o, np.where(q, np.minimum(np.abs(y-.36), np.abs(y-.24)), 9), .014, "#120c08", .7)
        if torso and not p.up: put(o, (y < -.86) & ~(p.front & (np.abs(p.x) < .28)), rgb(c)*.45)
        hands(o, p, S, -.8, rgb(t.get("cuff", c))*(.55 if "cuff" not in t else 1))
    elif k == "suit":
        shade(o, p, seed, .3, .8)
        if torso: lapels(o, p, rgb(c)*1.5+.02, .5, -.12, "#EFEDE8", t.get("tie", "#1b2430"), t.get("vest"))
        if torso and p.front:
            line(o, np.where(y < -.12, p.x, 9), .014, "#000000", .9)
            for b in (-.3, -.55): put(o, (p.x-.08)**2+(y-b)**2 < .0014, "#05050a")
            line(o, np.where((np.abs(np.abs(p.x)-.62) < .2) & (y < 0), y+.42, 9), .014, "#000000", .7)
        hands(o, p, S, -.84, "#F1EFEA")
    elif k == "trench":
        shade(o, p, seed, .14, .86)
        ink = "#3a2609"
        if torso and p.front:
            kk = np.clip((y-.12)/.88, 0, 1); put(o, np.abs(p.x) < kk*.36, "#F1EEE6"); line(o, np.where(y > .12, np.abs(p.x)-kk*.36, 9), .018, ink)
            put(o, (np.abs(p.x) < .075) & (y > .3) & (y < .86), "#232b33")
            for s in (-1, 1):
                line(o, np.where((y > .1), s*p.x-kk*.36-.24*np.clip((.95-y)/.35, 0, 1)*np.clip((y-.12)/.2, 0, 1), 9), .02, ink)
                for b in (.0, -.22): d = (s*p.x-.24)**2+(y-b)**2; put(o, d < .0042, ink); put(o, d < .0022, "#C98A1E")
            line(o, np.where(y < .12, p.x-.05, 9), .012, ink)
        if torso and not p.up:
            put(o, np.abs(y+.46) < .1, rgb(c)*.78); line(o, np.abs(y+.46)-.1, .016, ink)
            if p.front: b = np.maximum(np.abs(p.x)/.13, np.abs(y+.46)/.14); put(o, (b < 1) & (b > .62), "#4a3210"); put(o, (np.abs(y+.46) < .012) & (np.abs(p.x-.3) < .14) & (np.sin(p.x*110) > 0), ink)
        if not torso: line(o, y+.5, .016, ink); line(o, y+.44, .01, ink)
        hands(o, p, S, -.82, "#F1EEE6")
    elif k == "knit":            # fair-isle / cable knit
        c2, c3 = rgb(t["c2"]), rgb(t["c3"]); yy = (p.fy*2.2) % 1
        z = np.abs(((u*3.3) % 1)-.5)*.5
        put(o, np.abs(yy-.3-z) < .05, c2); put(o, np.abs(yy-.75) < .035, c3); put(o, ((np.floor(u*13)+np.floor(y*13)) % 2 == 0) & (np.abs(yy-.05) < .07), c2)
        o *= (1+.05*np.sin(u*150)*np.sin(y*110))[:, None]; shade(o, p, seed, .12, .85)
        if torso: neck(o, p, S, rim=t["c2"])
        hands(o, p, S, -.8, t["c2"])
    else:                        # sweater / cardigan
        o *= (1+.06*np.sin(u*120))[:, None]; shade(o, p, seed, .26)
        if k == "cardigan" and torso and p.front:
            m = np.abs(p.x) < .16+.12*np.clip(y, 0, 1); put(o, m, t.get("inner", "#E9E3D8")); line(o, np.abs(p.x)-(.16+.12*np.clip(y, 0, 1)), .024, "#17120d", .8)
        if torso: neck(o, p, S, rim=rgb(c)*.7)
        if torso and not p.up: put(o, y < -.86, rgb(c)*.62)
        hands(o, p, S, -.8, rgb(c)*.62)
    return np.clip(o, 0, 1)

# ---------------------------------------------------------------- bottoms
def bottom(p, S):
    if S.get("pants"): o = fill(p, S.get("skin", SKIN)); wear(o, p, S["pants"]); return np.clip(o, 0, 1)
    b = S["bot"]; k = b["k"]; c = b["c"]; o = fill(p, c); y = p.y; sd = b.get("seed", 21)
    if k == "distress":          # washed grey jeans, bleached streaks
        f = folds(sd, p.uo, y, 80); g = folds(sd+1, p.uo, y, 240); v = np.clip(.42+.16*f+.07*g, .08, .92); o = v[:, None]*rgb(c)*1.7
    elif k == "slacks": shade(o, p, sd, .24, .8)
    elif k == "cord": o *= (1+.28*np.sin(p.uo*62))[:, None]; shade(o, p, sd, .1, .85)
    else: shade(o, p, sd, .42, .7); o += grain(o, .02)
    if k in ("cargo", "jeans", "distress"):
        if p.front: line(o, np.where(y > .62, np.abs(p.x)-.44+(.95-y)*.5, 9), .014, "#1a130c", .6); line(o, np.where(np.abs(p.x) < .5, y-.86, 9), .014, "#1a130c", .6)
        if p.back: q = np.maximum(np.abs(p.x)/.26, np.abs(y-.55)/.24); line(o, (q-1)*.25, .014, "#1a130c", .6)
        line(o, np.abs(p.u)-.485, .012, "#1a130c", .5)
    if k == "cargo":
        if p.side or p.front:
            cx = 0 if p.side else (.36 if p.part == "rl" else -.36); q = np.maximum(np.abs(p.u-cx)/.3, np.abs(y-.02)/.27); put(o, q < 1, o[q < 1]*.88); line(o, (q-1)*.28, .018, "#1d150d", .8)
            line(o, np.where(q < 1, y-.16, 9), .016, "#1d150d", .7); put(o, (p.u-cx)**2+(y-.1)**2 < .001, "#2b2118")
        for h in (-.42, -.5): line(o, y-h+.03*np.sin(p.uo*9), .012, "#1d150d", .35)
    if p.up: put(o, p.x < 9, rgb(c)*.6)
    shoes(o, p, b.get("shoe", "#23201d"), b.get("sole", "#EFECE5"))
    return np.clip(o, 0, 1)

# ---------------------------------------------------------------- real Roblox clothing (585x559 classic templates)
TPL = {}
def template(aid):
    """Catalogue id -> template image, premultiplied RGBA floats (cached in assets/cache by rbx.fetch)."""
    if aid not in TPL:
        import io; sys.path.insert(0, ROOT)
        from rbx import fetch, rbxm
        t = next(x.props.get("ShirtTemplate") or x.props.get("PantsTemplate") for r in rbxm.load(fetch.fetch(aid)) for x in [r]+list(r.descendants()) if x.props.get("ShirtTemplate") or x.props.get("PantsTemplate"))
        a = np.asarray(Image.open(io.BytesIO(fetch.fetch(t))).convert("RGBA").resize((585, 559), Image.LANCZOS), float)/255; a = a.copy(); a[..., :3] *= a[..., 3:]; TPL[aid] = a
    return TPL[aid]
def wear(o, p, aid):
    """Lay a classic shirt / pants template over the texels of this body part, folded the way Roblox folds it."""
    t = template(aid); w = 1. if p.part == "torso" else .5; fx, dz = p.x/(2*w), p.z
    if p.part == "torso": F, Rt, Lf, Bk, Tp, Bt, y0 = 231, 165, 361, 427, (231, 8), (231, 204), 74
    elif p.part in ("ra", "rl"): F, Rt, Lf, Bk, Tp, Bt, y0 = 217, 151, 19, 85, (217, 289), (217, 485), 355
    else: F, Rt, Lf, Bk, Tp, Bt, y0 = 308, 506, 374, 440, (308, 289), (308, 485), 355
    W0 = 128*w; v = y0+(1-p.y)/2*128
    if p.up: X, Y = Tp[0]+(.5-fx)*W0, Tp[1]+(.5-dz)*64
    elif p.down: X, Y = Bt[0]+(.5-fx)*W0, Bt[1]+(.5+dz)*64
    elif p.front: X, Y = F+(.5-fx)*W0, v
    elif p.back: X, Y = Bk+(.5+fx)*W0, v
    elif p.nx > 0: X, Y = Rt+(.5-dz)*64, v
    else: X, Y = Lf+(.5+dz)*64, v
    lo = lambda q, a, n: np.clip(q, a+.6, a+n-.6)           # stay inside the panel: never bleed in the background art
    if p.up: X, Y = lo(X, Tp[0], W0), lo(Y, Tp[1], 64)
    elif p.down: X, Y = lo(X, Bt[0], W0), lo(Y, Bt[1], 64)
    else: b = F if p.front else Bk if p.back else Rt if p.nx > 0 else Lf; X, Y = lo(X, b, W0 if (p.front or p.back) else 64), lo(Y, y0, 128)
    c = np.stack([map_coordinates(t[..., i], [Y-.5, X-.5], order=1) for i in range(4)], 1); o[:] = o*(1-c[:, 3:])+c[:, :3]

# ---------------------------------------------------------------- the cast: outfit + hair + skin
def paint(name):
    S = CAST[name]; A = json.load(open(os.path.join(AV, "tess", "avatar.json")))["parts"]
    img = np.zeros((H, W, 3), np.float32); filled = np.zeros((H, W), bool)
    np.seterr(all="ignore")
    for full, part in (("Torso", "torso"), ("Left Arm", "la"), ("Right Arm", "ra"), ("Left Leg", "ll"), ("Right Leg", "rl")):
        m = A[full]; V, N, T = (np.array(m[k]) for k in ("verts", "normals", "uvs")); Q = T*[W, H]
        for f in m["faces"]:
            (x0, y0), (x1, y1), (x2, y2) = Q[f[0]], Q[f[1]], Q[f[2]]; ar = (x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
            if abs(ar) < 1e-9: continue
            xa, xb = max(int(min(x0, x1, x2))-2, 0), min(int(max(x0, x1, x2))+3, W); ya, yb = max(int(min(y0, y1, y2))-2, 0), min(int(max(y0, y1, y2))+3, H)
            gx, gy = np.meshgrid(np.arange(xa, xb)+.5, np.arange(ya, yb)+.5)
            w1 = ((gx-x0)*(y2-y0)-(x2-x0)*(gy-y0))/ar; w2 = ((x1-x0)*(gy-y0)-(gx-x0)*(y1-y0))/ar; w0 = 1-w1-w2
            k = (w0 >= -.02) & (w1 >= -.02) & (w2 >= -.02)
            if not k.any(): continue
            pos = w0[k][:, None]*V[f[0]]+w1[k][:, None]*V[f[1]]+w2[k][:, None]*V[f[2]]
            fn = np.cross(V[f[1]]-V[f[0]], V[f[2]]-V[f[0]]); fn = fn/np.linalg.norm(fn); fn = fn if fn @ N[f[0]] > 0 else -fn
            ax = np.zeros(3); i = np.argmax(np.abs(fn)); ax[i] = np.sign(fn[i])
            p = P(part, pos, ax); col = top(p, S) if part in ("torso", "la", "ra") else bottom(p, S)
            yy, xx = np.nonzero(k); img[yy+ya, xx+xa] = col; filled[yy+ya, xx+xa] = True
    for _ in range(10):
        acc = np.zeros_like(img); cnt = np.zeros(filled.shape, np.float32)
        for a in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            sh = np.roll(filled, a, (0, 1)); acc += np.roll(img, a, (0, 1))*sh[..., None]; cnt += sh
        new = ~filled & (cnt > 0); img[new] = acc[new]/cnt[new][:, None]; filled |= new
    im = Image.fromarray((np.clip(img, 0, 1)*255).astype(np.uint8))
    if name not in ("kid", "brother"): im = im.resize((2048, 1024), Image.LANCZOS)
    im.save(os.path.join(OUT, "wear", name+".png"))
    av, hid, col = S["hair"]; a = Image.open(os.path.join(AV, av, "acc_%d.png" % hid)).convert("RGB"); a.thumbnail((512, 512))
    L = np.asarray(a.convert("L"), float); L = L/np.median(L[L > 4] if (L > 4).any() else L+1); L = np.clip(.35+.65*L, .35, 1.7)
    Image.fromarray((np.clip(L[..., None]*rgb(col), 0, 1)*255).astype(np.uint8)).save(os.path.join(OUT, "hair", name+".png"))
    return name

# ---------------------------------------------------------------- faces, measured off the reference heads
# (fractions of the head front: eyes .25 apart, oval .10 x .23 centred at y .29; smile = deep U .27 wide, .50 -> .74)
INK, RED, WHT, FUR = (40, 35, 34, 255), (233, 78, 62, 255), (250, 249, 246, 255), (58, 38, 32, 255)
def face(name, eyes="oval", mouth="smile", brow=None, hair=None, look=0, nose=0, tears=0, lash=0):
    s = 2048; im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); T = int(.040*s); ey = .29
    def stroke(pts, w=T, c=INK):                                   # round-capped line
        q = [(x*s, y*s) for x, y in pts]; d.line(q, fill=c, width=int(w), joint="curve")
        for x, y in q: d.ellipse([x-w/2, y-w/2, x+w/2, y+w/2], fill=c)
    arc = lambda cx, cy, rx, ry, a, b, n=48: [(cx+rx*np.cos(np.radians(a+(b-a)*k/n)), cy+ry*np.sin(np.radians(a+(b-a)*k/n))) for k in range(n+1)]
    poly = lambda pts, c: d.polygon([(x*s, y*s) for x, y in pts], fill=c)
    if hair == "stubble":                                         # dense short strokes over the whole jaw, fanning outward
        r = np.random.RandomState(5)
        for _ in range(1500):
            x, y = r.uniform(.02, .98), r.uniform(.58, .99)
            if y < .60+.20*np.exp(-((x-.5)/.17)**2)-.02 or r.rand() > .35+(y-.58)*2.2: continue
            a = (x-.5)*1.5+r.uniform(-.25, .25); l = r.uniform(.016, .032); d.line([(x*s, y*s), ((x+np.sin(a)*l)*s, (y+np.cos(a)*l)*s)], fill=(122, 74, 40, 225), width=9)
    for g in (-1, 1):
        x = .5+g*.125+look
        if eyes == "oval": d.ellipse([(x-.050)*s, (ey-.115)*s, (x+.050)*s, (ey+.115)*s], fill=INK)
        if eyes == "white":                                       # blank shocked capsules + little lid and under-eye ticks
            d.ellipse([(x-.066)*s, (ey-.118)*s, (x+.066)*s, (ey+.118)*s], fill=WHT, outline=INK, width=int(.016*s)); stroke(arc(x, ey-.10, .085, .085, 205, 335), .016*s); stroke(arc(x, ey+.09, .085, .07, 30 if g > 0 else 110, 70 if g > 0 else 150), .012*s)
        if eyes == "happy": stroke([(x-.068, ey+.045), (x-.004*g, ey-.055), (x+.068, ey+.045)], .034*s)
        if eyes == "shut": stroke(arc(x, ey-.02, .066, .06, 20, 160), .03*s)
        if eyes == "squint": stroke([(x-g*-.055, ey-.05), (x-g*.05, ey+.0), (x-g*-.055, ey+.05)], .03*s)
        if brow == "sad": poly([(x-g*.075, ey-.185), (x-g*.06, ey-.125), (x+g*.10, ey-.045), (x+g*.095, ey-.085)], INK)
        if brow == "mad": poly([(x+g*.105, ey-.18), (x+g*.10, ey-.125), (x-g*.075, ey-.035), (x-g*.07, ey-.095)], INK)
    cx, m, k = .5+look*.8, .57, 1.0
    if hair == "goatee": m, k = .66, .72
    def bowl(w, h, top, fill, w0=.034):                           # flat top, round bottom, thick outline
        p = [(cx-w, top), (cx+w, top)]+arc(cx, top+h*.22, w, h*.78, 0, 180); poly(p, fill); stroke(p+[p[0]], w0*s)
    if lash:
        for g in (-1, 1):
            x = .5+g*.125+look
            for a, l in ((22, .062), (52, .056)): r0 = np.radians(a); stroke([(x+g*.045*np.cos(r0), ey-.095*np.sin(r0)), (x+g*(.045+l)*np.cos(r0), ey-(.095+l*.6)*np.sin(r0))], .017*s)
    if nose: d.ellipse([(cx-.045)*s, .40*s, (cx+.045)*s, .475*s], fill=(226, 92, 78, 255))
    if tears:
        for g in (-1, 1): x = .5+g*.150+look; d.rounded_rectangle([(x-.026)*s, (ey+.10)*s, (x+.026)*s, .93*s], int(.026*s), fill=(122, 190, 232, 235)); d.ellipse([(x-.038)*s, .86*s, (x+.038)*s, .95*s], fill=(150, 208, 242, 245))
    if mouth == "grin":                                           # far too many teeth
        p = [(cx-.25, .50), (cx+.25, .50)]+arc(cx, .50, .25, .30, 0, 180); poly(p, WHT); stroke(p+[p[0]], .03*s)
        for i in range(-3, 4): h = .30*np.sqrt(max(0, 1-(i*.07/.25)**2)); stroke([(cx+i*.07, .50), (cx+i*.07, .50+h)], .010*s)
        stroke(arc(cx, .46, .25, .16, 8, 172), .010*s)
    if mouth == "scream": poly(arc(cx, .69, .15, .225, 0, 360), RED); stroke(arc(cx, .69, .15, .225, 0, 360), .034*s); poly(arc(cx, .84, .085, .055, 0, 360), (250, 140, 126, 255))
    if mouth == "sad": stroke(arc(cx, .70, .12, .13, 195, 345), .040*s)
    if mouth == "wavy": stroke([(cx-.14+.28*i/24, .60+.022*np.sin(i*.9)) for i in range(25)], .036*s)
    if mouth == "smile": stroke(arc(cx, .515, .135, .205, 2, 178), .042*s)
    if mouth == "flat": stroke([(cx-.115*k, m), (cx+.115*k, m)], .042*s*(.8 if k < 1 else 1))
    if mouth == "uneasy": stroke([(cx-.115, m+.022), (cx-.09, m), (cx+.09, m), (cx+.115, m+.022)], .036*s)
    if mouth == "grit":
        d.rounded_rectangle([(cx-.135)*s, (m-.045)*s, (cx+.135)*s, (m+.05)*s], int(.03*s), fill=(214, 206, 198, 255), outline=INK, width=int(.026*s)); stroke([(cx-.115, m), (cx+.115, m)], .012*s)
    if mouth == "half": bowl(.125*k, .10*k, m-.045*k, RED)
    if mouth == "open": bowl(.118*k, .31*k if k == 1 else .19, .475 if k == 1 else .60, RED)
    if mouth == "small": bowl(.072*k if k == 1 else .062, .13*k, m-.05*k, RED, .03)
    if mouth == "fear":                                           # open and turned down: domed top, flat bottom
        q = arc(cx, m+.075, .10, .135, 180, 360)+[(cx+.085, m+.095), (cx-.085, m+.095)]; poly(q, RED); stroke(q+[q[0]], .034*s)
    if mouth == "laugh": bowl(.112, .30, .475, WHT)
    if hair == "goatee":                                          # arched moustache, separate chin patch
        stroke(arc(cx, .60, .125, .095, 188, 352), .046*s, FUR); d.rounded_rectangle([(cx-.075)*s, .80*s, (cx+.075)*s, .885*s], int(.035*s), fill=FUR)
    im.resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, "faces", name+".png"))
FACES = {"smile": {}, "frown": dict(mouth="uneasy", brow="sad"), "flat": dict(mouth="flat"), "half": dict(eyes="white", mouth="flat"), "stub": dict(eyes="white", mouth="flat", hair="stubble"), "happy": dict(eyes="happy"),
 "k_flat": dict(mouth="uneasy", brow="sad"), "k_worry": dict(mouth="grit", brow="sad"), "k_shock": dict(eyes="white", mouth="fear"), "k_ring": dict(eyes="white", mouth="flat"),
 "k_look": dict(mouth="uneasy", brow="sad", look=.06), "k_wide": {}, "k_laugh": dict(mouth="laugh"), "k_blink": dict(eyes="shut", mouth="uneasy"),
 "b_flat": dict(mouth="flat", brow="mad", hair="goatee"), "b_small": dict(mouth="small", brow="mad", hair="goatee"), "b_talk": dict(mouth="half", brow="mad", hair="goatee"), "b_open": dict(mouth="open", brow="mad", hair="goatee"), "b_blink": dict(eyes="shut", mouth="flat", hair="goatee")}
for q, kw in (("s", {}), ("n", dict(nose=1)), ("m", dict(lash=1)), ("r", dict(lash=1, tears=0))):       # s = Sam, n = Sam with a cold, m / r = the two moms
    FACES.update({q+"_"+k: dict(kw, **v) for k, v in dict(flat=dict(mouth="flat"), smile={}, sad=dict(mouth="sad", brow="sad"), worry=dict(mouth="grit", brow="sad"), shock=dict(eyes="white", mouth="fear"), scream=dict(eyes="white", mouth="scream"),
        small=dict(mouth="small"), half=dict(mouth="half"), open=dict(mouth="open"), ssmall=dict(mouth="small", brow="sad"), shalf=dict(mouth="half", brow="sad"), happy=dict(eyes="happy"), laugh=dict(eyes="happy", mouth="laugh"), mad=dict(mouth="uneasy", brow="mad"), blink=dict(eyes="shut", mouth="flat"), sleep=dict(eyes="shut", mouth="small"),
        sneeze=dict(eyes="squint", mouth="scream"), sick=dict(eyes="oval", mouth="wavy", brow="sad"), cry=dict(mouth="shalf" and "fear", brow="sad", tears=1), tears=dict(mouth="smile", tears=1), look=dict(mouth="uneasy", look=.06), evil=dict(mouth="smile", brow="mad")).items()})
FACES.update(sub_grin=dict(mouth="grin"), sub_smile={}, p_grin=dict(mouth="grin", brow="mad"), p_flat=dict(mouth="flat", brow="mad"), c_grin=dict(mouth="grin"),
             p_yell=dict(mouth="scream", brow="mad"), p_none=dict(eyes="white", mouth=""), p_shock=dict(eyes="white", mouth="fear"), p_sneeze=dict(eyes="squint", mouth="grin"), p_happy=dict(eyes="happy"))
if __name__ == "__main__":
    for f in ("wear", "hair", "faces"): os.makedirs(os.path.join(OUT, f), exist_ok=True)
    for n, k in FACES.items(): face(n, **k)
    names = sys.argv[1:] or list(CAST)
    with ProcessPoolExecutor(3) as ex:
        for n in ex.map(paint, names): print(n, end=" ", flush=True)

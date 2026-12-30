"""python3 faces/draw.py <out folder>: draws the face set (thick lines, tall oval eyes) as png and writes Faces.luau.
Every face is a list of simple shapes (round-ended bars and thin strips), which Studio shows as Frames in front of the head: no uploading.
(Decals filled from an EditableImage stayed invisible in the user's Studio, so don't go back to that.)"""
import os, sys
from PIL import Image, ImageDraw
import numpy as np
K, N = 4, 256
INK, WHITE, RED, DARK, BLUE, BLUSH = (12, 10, 14), (250, 248, 244), (226, 44, 48), (96, 12, 22), (140, 206, 240), (236, 120, 110)
LX, RX, EY, MX, MY = 97, 159, 96, 128, 172           # eyes, mouth
class C:                    # shapes: middle x, y, width, height, turn (degrees), colour, see-through 0-1, round ends?
    def __init__(s): s.q = []
    def bar(s, x, y, w, h, turn, c, a=0, r=1): s.q.append((x, y, w, h, turn, c, a, r))
    def dot(s, x, y, rx, ry, c): s.bar(x, y, 2*rx, 2*ry, 0, c)
    def poly(s, pts, c):
        P = pts+[pts[0]]; y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts); n = max(4, int((y1-y0)/2.4)); h = (y1-y0)/n
        for i in range(n):
            y = y0+h*(i+.5); X = sorted(a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1]) for a, b in zip(P, P[1:]) if (a[1] <= y) != (b[1] <= y))
            for l, r in zip(X[::2], X[1::2]): s.bar((l+r)/2, y, r-l, h+.8, 0, c, 0, 0)
    def line(s, pts, w, c=INK):
        for a, b in zip(pts, pts[1:]):
            d = np.hypot(b[0]-a[0], b[1]-a[1])
            if d > .3: s.bar((a[0]+b[0])/2, (a[1]+b[1])/2, d+w, w, np.degrees(np.arctan2(b[1]-a[1], b[0]-a[0])), c)
    def curve(s, a, b, c, w, col=INK): s.line(bez(a, b, c), w, col)
def bez(a, b, c, n=9): return [tuple((1-t)**2*p+2*t*(1-t)*q+t*t*r for p, q, r in zip(a, b, c)) for t in np.linspace(0, 1, n)]
def eyes(c, k):
    for sx, x in ((-1, LX), (1, RX)):
        if k == "black": c.dot(x, EY, 12, 20, INK)
        elif k == "wide": c.dot(x, EY, 17, 25, INK); c.dot(x, EY, 11, 19, WHITE); c.dot(x, EY, 3, 4, INK)
        elif k == "white":
            c.dot(x, EY, 17, 24, INK); c.dot(x, EY, 11, 18, WHITE)
            c.curve((x-15, EY+27), (x, EY+36), (x+15, EY+27), 4)
        elif k == "joy": c.line([(x-14, EY+9), (x, EY-10), (x+14, EY+9)], 8)
        elif k == "shut": c.curve((x-15, EY), (x, EY+13), (x+15, EY), 7)
        elif k == "half": c.dot(x, EY+3, 12, 16, INK); c.line([(x-17, EY-9), (x+17, EY-9)], 8)
        elif k == "wet":            # shiny, about to cry
            c.dot(x, EY, 15, 21, INK); c.dot(x-1, EY+2, 9, 14, WHITE); c.dot(x-1, EY+4, 6, 8, INK); c.curve((x-14, EY+25), (x, EY+33), (x+14, EY+25), 4)
        elif k == "squeeze": c.line([(x-sx*-14, EY-10), (x-sx*12, EY), (x-sx*-14, EY+10)] if sx > 0 else [(x-14, EY-10), (x+12, EY), (x-14, EY+10)], 7)
def brows(c, k):
    for s, x in ((-1, LX), (1, RX)):
        y = EY-32
        if k == "mad": c.line([(x-s*17, y+17), (x+s*17, y-1)], 10)
        elif k == "sad": c.curve((x-s*15, y-3), (x+s*2, y-1), (x+s*19, y+12), 9)
        elif k == "up": c.curve((x-15, y-3), (x, y-13), (x+15, y-3), 8)
        elif k == "flat": c.line([(x-16, y+5), (x+16, y+5)], 8)
        elif k == "smug": c.line([(x-16, y+(8 if s < 0 else -2)), (x+16, y+(8 if s < 0 else -6))], 9)
def fillmouth(c, pts, inside, w=9, tongue=None):
    c.poly(pts, inside)
    if tongue: c.dot(*tongue, RED)
    c.line(pts+[pts[0]], w)
def mouth(c, k):
    x, y = MX, MY
    if k == "frown": c.curve((x-22, y+13), (x, y-30), (x+22, y+13), 9)
    elif k == "smile": c.curve((x-24, y-10), (x, y+30), (x+24, y-10), 9)
    elif k == "flat": c.line([(x-22, y), (x+22, y)], 9)
    elif k == "smirk": c.curve((x-24, y+8), (x+16, y+12), (x+26, y-10), 9)
    elif k == "small": c.dot(x, y, 7, 9, INK)
    elif k == "o": c.dot(x, y, 17, 21, INK); c.dot(x, y+1, 8, 12, RED)
    elif k == "m": c.curve((x-24, y+14), (x-19, y-22), (x-1, y+4), 8); c.curve((x-1, y+4), (x+19, y-22), (x+24, y+14), 8)
    elif k == "open": fillmouth(c, bez((x-24, y-12), (x, y-12), (x+24, y-12))+bez((x+24, y-12), (x+22, y+34), (x, y+22))+bez((x, y+22), (x-22, y+34), (x-24, y-12)), RED)     # happy
    elif k == "laugh": fillmouth(c, bez((x-30, y-14), (x, y-6), (x+30, y-16))+bez((x+30, y-16), (x+20, y+34), (x-4, y+22))+bez((x-4, y+22), (x-26, y+16), (x-30, y-14)), RED)
    elif k == "gasp": fillmouth(c, bez((x-27, y+15), (x-24, y-24), (x, y-19))+bez((x, y-19), (x+24, y-24), (x+27, y+15))+[(x, y+18)], RED)          # scared, upside-down D
    elif k == "yell": fillmouth(c, [(x-22, y+30), (x-20, y-2)]+bez((x-20, y-2), (x, y-46), (x+20, y-2))+[(x+22, y+30)], RED, 11)
    elif k == "rage": fillmouth(c, [(x-26, y+38), (x-22, y-6)]+bez((x-22, y-6), (x, y-50), (x+22, y-6))+[(x+26, y+38)], WHITE, 13)
    elif k == "teeth": fillmouth(c, bez((x-25, y+11), (x-22, y-20), (x+4, y-13))+bez((x+4, y-13), (x+24, y-12), (x+25, y+8)), WHITE, 8)
    elif k == "talk": fillmouth(c, bez((x-20, y-8), (x, y-16), (x+20, y-8))+bez((x+20, y-8), (x+16, y+20), (x, y+15))+bez((x, y+15), (x-16, y+20), (x-20, y-8)), RED, 8)
    elif k == "wobble": c.line([(x-26+i*52/24, y+5*np.sin(i/24*6*np.pi)) for i in range(25)], 8)
def tears(c):
    for x in (LX-9, RX+9): c.line([(x, EY+22), (x, EY+74)], 13, INK); c.line([(x, EY+22), (x, EY+74)], 8, BLUE); c.dot(x, EY+77, 8.5, 9.5, INK); c.dot(x, EY+77, 6, 7, BLUE)
F = {}          # name: eyes, brows, mouth, extras
for mood, e, b, x in (("ok", "black", None, ""), ("mad", "black", "mad", ""), ("sad", "black", "sad", ""), ("cry", "wet", "sad", "tears"), ("scared", "wide", "sad", ""), ("shock", "wide", "up", ""), ("happy", "black", "up", "")):
    for m in ("talk", "o", "flat"): F[mood+"_"+m] = (e, b, m, x)
F.update(smile=("black", None, "smile", ""), warm=("black", "up", "smile", ""), grin=("black", "up", "open", ""), laugh=("joy", "up", "laugh", ""), joy=("joy", None, "smile", ""), smirk=("black", "smug", "smirk", ""), smug=("half", None, "smirk", ""),
    frown=("black", "sad", "frown", ""), madfrown=("black", "mad", "frown", ""), unsure=("black", "sad", "flat", ""), wobble=("black", "sad", "wobble", ""), sorry=("black", "sad", "m", ""), meh=("half", None, "flat", ""), stare=("wide", None, "small", ""),
    gasp=("wide", "sad", "gasp", ""), shocked=("white", "up", "o", ""), dread=("white", "sad", "frown", ""), scream=("white", "up", "yell", ""), yell=("black", "mad", "yell", ""), rage=("white", "mad", "rage", ""), fear=("black", "sad", "teeth", ""),
    teary=("wet", "sad", "frown", ""), crying=("wet", "sad", "frown", "tears"), sob=("squeeze", "sad", "gasp", "tears"), blink=("shut", None, "smile", ""), sleep=("shut", None, "flat", ""), softcry=("shut", "sad", "smile", "tears"), blush=("black", "sad", "frown", "blush"))
def face(n):
    e, b, m, x = F[n]; c = C()
    if "blush" in x:
        for p in (LX-14, RX+14): c.bar(p, EY+35, 30, 18, 0, BLUSH, .4)
    eyes(c, e); brows(c, b); 
    if "tears" in x: tears(c)
    mouth(c, m); z = 1.25
    return [((x-128)*z+128, (y-92)*z+92, w*z, h*z, t, q, a, r) for x, y, w, h, t, q, a, r in c.q]      # everything bigger; the eyes stay where they are
def picture(shapes):
    im = Image.new("RGBA", (N*K, N*K))
    for x, y, w, h, t, c, a, r in shapes:
        u = Image.new("L", (N*K, N*K)); d = ImageDraw.Draw(u); X, Y, W, H = x*K, y*K, w*K, h*K
        d.rounded_rectangle([X-W/2, Y-H/2, X+W/2, Y+H/2], radius=min(W, H)/2 if r else 0, fill=int(255*(1-a)))
        if t: u = u.rotate(-t, center=(X, Y))
        im.paste((*c, 255), (0, 0), u) if a == 0 else im.alpha_composite(Image.merge("RGBA", [Image.new("L", u.size, v) for v in c]+[u]))
    return np.array(im.resize((N, N), Image.BOX))
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); shapes = {n: face(n) for n in F}
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex: ims = dict(zip(F, ex.map(picture, shapes.values())))
    for n, a in ims.items(): Image.fromarray(a).save(out+"/%s.png" % n)
    here = os.path.dirname(os.path.abspath(__file__)); f = lambda v: ("%.1f" % v).rstrip("0").rstrip(".").replace("-0", "0" if abs(v) < .05 else "-0") or "0"
    lines = ["\t%s = { %s }," % (n, ", ".join("{ %s, %d, %d, %d, %s, %d }" % (", ".join(f(v) for v in q[:5]), *q[5], f(q[6]), q[7]) for q in v)) for n, v in shapes.items()]
    open(here+"/Faces.luau", "w").write("-- made by faces/draw.py. Every shape: middle x, y, width, height (of 256), turn, red, green, blue, see-through, round ends\nreturn {\n"+"\n".join(lines)+"\n}\n")
    W = Image.new("RGB", (10*200, ((len(F)+9)//10)*215), (236, 190, 152)); d = ImageDraw.Draw(W)
    for i, n in enumerate(ims):
        im = Image.fromarray(ims[n]).resize((200, 200)); W.paste(im, (i % 10*200, i//10*215), im); d.text((i % 10*200+4, i//10*215+200), n, fill=(0, 0, 0))
    W.save(out+"/_all.png"); print(len(F), "faces", os.path.getsize(here+"/Faces.luau")//1024, "KB; shapes per face", min(map(len, shapes.values())), "to", max(map(len, shapes.values())))

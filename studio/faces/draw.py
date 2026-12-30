"""python3 faces/draw.py <out folder>: draws the face set (thick lines, tall oval eyes) as png and writes Faces.luau, which Studio turns into pictures by itself (no uploading)"""
import os, sys
from PIL import Image, ImageDraw
import numpy as np
K, N = 4, 256
INK, WHITE, RED, DARK, BLUE, BLUSH = (12, 10, 14), (250, 248, 244), (226, 44, 48), (96, 12, 22), (140, 206, 240), (236, 120, 110)
LX, RX, EY, MX, MY = 97, 159, 96, 128, 172           # eyes, mouth
class C:
    def __init__(s): s.a = np.zeros((N*K, N*K, 4), np.uint8)
    def paint(s, color, f, alpha=255):
        m = Image.new("L", (N*K, N*K)); f(ImageDraw.Draw(m)); m = np.array(m) > 127; s.a[m] = (*color, alpha)
    def dot(s, x, y, rx, ry, c, turn=0):
        t = np.linspace(0, 2*np.pi, 60); a = np.radians(turn); px, py = rx*np.cos(t), ry*np.sin(t)
        s.poly(list(zip(x+px*np.cos(a)-py*np.sin(a), y+px*np.sin(a)+py*np.cos(a))), c)
    def poly(s, pts, c): s.paint(c, lambda d: d.polygon([(x*K, y*K) for x, y in pts], fill=255))
    def line(s, pts, w, c=INK):
        def f(d):
            q = [(x*K, y*K) for x, y in pts]; d.line(q, fill=255, width=int(w*K), joint="curve")
            for x, y in q: d.ellipse([x-w*K/2, y-w*K/2, x+w*K/2, y+w*K/2], fill=255)
        s.paint(c, f)
    def curve(s, a, b, c, w, col=INK): s.line(bez(a, b, c), w, col)
def bez(a, b, c, n=26): return [tuple((1-t)**2*p+2*t*(1-t)*q+t*t*r for p, q, r in zip(a, b, c)) for t in np.linspace(0, 1, n)]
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
    elif k == "wobble": c.line([(x-26+i*52/40, y+5*np.sin(i/40*6*np.pi)) for i in range(41)], 8)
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
        for p in (LX-14, RX+14): c.paint(BLUSH, lambda d: d.ellipse([(p-15)*K, (EY+26)*K, (p+15)*K, (EY+44)*K], fill=255), 150)
    eyes(c, e); brows(c, b); 
    if "tears" in x: tears(c)
    mouth(c, m)
    z = 1.25; w = N*K/z; c.a = np.array(Image.fromarray(c.a).crop((int(N*K/2-w/2), int(92*K*(1-1/z)), int(N*K/2+w/2), int(92*K*(1-1/z)+w))).resize((N*K, N*K), Image.NEAREST))     # everything bigger; the eyes stay where they are
    a = c.a.astype(float); al = a[..., 3:]/255
    s = lambda q: q.reshape(N, K, N, K, -1).mean((1, 3))
    A = s(al); rgb = s(a[..., :3]*al)/np.maximum(A, 1e-6); return np.concatenate([rgb, A*255], 2).round().astype(np.uint8)
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); ims = {n: face(n) for n in F}
    for n, a in ims.items(): Image.fromarray(a).save(out+"/%s.png" % n)
    # small enough to live in a script: every picture gets 64 colours at most, then runs of "colour, length" as letters
    AB = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
    lines = []
    for n, a in ims.items():
        q = a.copy(); q[..., 3] = (np.round(q[..., 3]/255*6)/6*255).round(); q[..., :3] = np.round(q[..., :3]/36)*36; q[q[..., 3] == 0] = 0; q[..., :3] = np.minimum(q[..., :3], 252)
        flat = q.reshape(-1, 4); u, idx, cnt = np.unique(flat, axis=0, return_inverse=True, return_counts=True); idx = idx.ravel()
        if len(u) > 64:
            keep = np.argsort(-cnt)[:64]; m = np.argmin(((u[:, None].astype(int)-u[keep][None].astype(int))**2).sum(2), 1); idx = m[idx]; u = u[keep]
        s, i = [], 0
        cut = np.flatnonzero(np.diff(idx))+1; st = np.r_[0, cut]; ln = np.diff(np.r_[st, len(idx)])
        for p, l in zip(idx[st], ln):
            while l > 0: k = min(l, 4095); s.append(AB[p]+AB[k >> 6]+AB[k & 63]); l -= k
        lines.append('\t%s = { "%s", "%s" },' % (n, "".join("%02x%02x%02x%02x" % tuple(x) for x in u), "".join(s)))
    open(os.path.dirname(os.path.abspath(__file__))+"/Faces.luau", "w").write("-- made by faces/draw.py: the pictures of every face\nreturn {\n"+"\n".join(lines)+"\n}\n")
    W = Image.new("RGB", (10*200, ((len(F)+9)//10)*215), (236, 190, 152)); d = ImageDraw.Draw(W)
    for i, n in enumerate(ims):
        im = Image.fromarray(ims[n]).resize((200, 200)); W.paste(im, (i % 10*200, i//10*215), im); d.text((i % 10*200+4, i//10*215+200), n, fill=(0, 0, 0))
    W.save(out+"/_all.png"); print(len(F), "faces", os.path.getsize(os.path.dirname(os.path.abspath(__file__))+"/Faces.luau")//1024, "KB")

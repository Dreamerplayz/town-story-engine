"""The 15 s test: 'nobody is allowed to look behind them'. Time in seconds; each shot returns camera + every doll's pose."""
import math, random
FPS = 24; V = 6.3; CYC = .82                    # walk speed (studs/s) and one full left+right cycle, as in the reference
names = ["plaid", "convict", "suit", "suit2", "green", "red", "olive", "checker", "denim", "isle", "trench", "pinkc", "beanie", "hoodie"]
CF = ["flat", "frown", "frown", "flat", "stub", "half", "frown", "flat"]
S = lambda t, a, b: (lambda u: u*u*(3-2*u))(max(0, min(1, (t-a)/(b-a))))
mix = lambda a, b, u: tuple(x+(y-x)*u for x, y in zip(a, b))
ph = lambda t, o: 2*math.pi*(t/CYC+o)
def crowd(cols, rows, gx=3.5, gy=3.6, seed=1, x0=0, y0=0, skip=lambda x, y: False, no=()):
    r = random.Random(seed); out = {}; recent = []
    for j in range(rows):
        for i in range(cols):
            x = x0+(i-(cols-1)/2)*gx+(gx/2 if j % 2 else 0)*.7+r.uniform(-.35, .35); y = y0-j*gy+r.uniform(-.7, .7); o = r.choice([n for n in names if n not in recent and n not in no]); recent = (recent+[o])[-6:]; f, p, z = r.choice(CF), r.random(), r.uniform(.93, 1.05)
            if not skip(x, y): out["c%d_%d" % (j, i)] = dict(d=dict(outfit=o, face=f, size=z), x=x, y=y, p=p)
    return out
def shot(dur, dolls, at, **k): return dict(frames=int(round(dur*FPS)), dolls=dolls, at=at, **k)
D = lambda C: {k: c["d"] for k, c in C.items()}
def march(C, t, **k): return {n: dict(x=c["x"], y=c["y"]+V*t, phase=ph(t, c["p"]), **k) for n, c in C.items()}
SHOTS = {}
def talk(t, seq, idle):              # mouth flaps on speech: [(start, end)], swaps every 2-3 frames
    for a, b in seq:
        if a <= t < b: return ("small", "talk", "flat", "open", "small", "talk", "flat", "talk")[int((t-a)*FPS/2.4) % 8]
    return idle

# 1 the whole town marches at the lens
C1 = crowd(9, 11, seed=3, y0=-1, no=('plaid',), skip=lambda x, y: abs(x-.3) < 2.6 and y > -4.0)
def s1(t):
    d = march(C1, t); d["h"] = dict(x=.6, y=1.2+V*t, phase=ph(t, .1)); y = V*t
    return dict(cam=((.9, y+13.6+.5*t, 5.0), (.5, y-1, 2.9), 46), dolls=d)
SHOTS["s1"] = shot(1.5, {**D(C1), "h": dict(outfit="plaid", face="frown")}, s1)
# 2 legs: low, side on, trousers and shoes scissoring past
C2 = crowd(3, 7, gx=3.4, gy=4.0, seed=8, y0=9, x0=-2)
def s2(t):
    y = V*t*.8; return dict(cam=((11.5, y+3.4, 1.0), (0, y-1.6, 1.32), 23), dolls=march(C2, t))
SHOTS["s2"] = shot(1.15+.2, D(C2), s2)
# 3 high over the endless column
C3 = crowd(9, 17, seed=21, y0=16)
def s3(t):
    y = V*t; u = t/2.85; return dict(cam=((9-2*u, y+27, 21-3.5*u), (0, y+1.5, 0), 40, 0), dolls=march(C3, t))
SHOTS["s3"] = shot(2.85+.2, D(C3), s3)
# 4 the brothers, arm out over the kid's shoulder
C4 = crowd(8, 6, seed=33, y0=-9.5)
def s4(t):
    d = march(C4, t); y = V*t; T = t+5.40
    d["kid"] = dict(x=1.95, y=y+.15, phase=ph(t, .25), face="k_flat" if (t % 1.3) > .12 else "k_blink", turn=S(t, .5, .75)*20, nod=S(t, .5, .75)*8)
    d["bro"] = dict(x=-1.15, y=y, phase=ph(t, .72), rarm=(4, 74), rk=.12, face="b_flat" if t < 1.0 or t > 1.1 else "b_blink", turn=-S(t, .7, .95)*20, nod=-S(t, .7, .95)*7)
    return dict(cam=((.7, y+14.4-.4*t, 4.2), (.1, y, 2.75), 39), dolls=d)
SHOTS["s4"] = shot(1.70+.2, {**D(C4), "kid": dict(outfit="kid", face="k_flat", size=.76), "bro": dict(outfit="brother", face="b_flat", size=1.02)}, s4)
# 5 brother says the rule, three-quarter tracking shot
C5 = crowd(7, 9, seed=41, y0=11, skip=lambda x, y: (x > -2.9 and y > -4.2))
def s5(t):
    d = march(C5, t); y = V*t
    d["bro"] = dict(x=0, y=y, phase=ph(t, .4), face="b_"+talk(t, [(0, 1.12), (1.2, 1.85)], "flat"), turn=-26+S(t, 1.1, 1.3)*14, nod=-3, larm=(S(t, .15, .35)*62*(1-S(t, 1.05, 1.25)), 4), lk=.35)
    return dict(cam=((4.9, y+9.0, 4.5), (0, y-.1, 3.45), 37), dolls=d)
SHOTS["s5"] = shot(2.05+.2, {**D(C5), "bro": dict(outfit="brother", face="b_flat", size=1.02)}, s5)
# 6 the kid hears it
C6 = crowd(8, 7, seed=52, y0=-4.6)
def s6(t):
    d = march(C6, t); y = V*t; q = S(t, 1.12, 1.28)
    d["kid"] = dict(x=0, y=y, phase=ph(t, .1), face="k_flat" if t < 1.12 else "k_ring" if t < 1.5 else "k_shock", nod=2-6*q, larm=(0, 8*q), rarm=(0, 8*q))
    return dict(cam=((-1.5, y+9.2-1.9*S(t, 1.1, 1.35), 3.3), (0, y, 2.75), 32), dolls=d)
SHOTS["s6"] = shot(1.90, {**D(C6), "kid": dict(outfit="kid", face="k_flat", size=.76)}, s6)
# 7 he stops; the town streams past; he turns round
C7 = crowd(9, 9, gx=3.7, seed=63, y0=9, skip=lambda x, y: -2.5 < x < 4.4)
def s7(t):
    d = march(C7, t); stop = min(t, .28); am = 1-S(t, .2, .4); h = S(t, .38, .56); b = S(t, .86, 1.2)
    d["kid"] = dict(x=0, y=V*stop, phase=ph(stop, .1), amt=am, yaw=178*b, turn=46*h*(1-b), face="k_look" if t > .35 else "k_shock")
    return dict(cam=((2.0, V*.28+10.8, 3.7), (0, V*.28, 2.6), 36), dolls=d)
SHOTS["s7"] = shot(1.45, {**D(C7), "kid": dict(outfit="kid", face="k_shock", size=.76)}, s7)
# 8 behind him: an empty road, and himself, walking the wrong way
def s8(t):
    d = dict(kid=dict(x=-.4, y=0, yaw=180, phase=0, amt=0, turn=0), two=dict(x=1.5, y=-23, yaw=0, phase=0, amt=0))
    return dict(cam=((1.3, 9.6-.6*t, 4.3), (.45, -8, 2.0), 37), dolls=d)
SHOTS["s8"] = shot(1.25, {"kid": dict(outfit="kid", face="k_shock", size=.76), "two": dict(outfit="kid", face="k_wide", size=.76)}, s8, sun=(-.62, .30, -.66))
def s9(t):
    return dict(cam=((.25, -13.9-3.4*S(t, 0, 1.25), 2.95), (0, -23, 2.72), 30), dolls=dict(two=dict(x=0, y=-23, phase=0, amt=0, tilt=17*S(t, .3, .42), nod=0)))
SHOTS["s9"] = shot(1.30, {"two": dict(outfit="kid", face="k_wide", size=.76)}, s9, sun=(-.62, -.42, -.66))
# wardrobe check
ALL = ["kid", "brother"]+names
LF = dict(kid="k_worry", brother="b_talk", hoodie="stub")
def lu(t): return dict(cam=((0, 40, 5.5), (0, 0, 5.2), 21), dolls={n: dict(x=(3.5-i % 8)*4.6*.55*2/1.0*.0+(3.5-i % 8)*4.4, y=0 if i < 8 else -.0, phase=0, amt=0) for i, n in enumerate(ALL)})
SHOTS["lineupA"] = shot(1/24, {n: dict(outfit=n, face=LF.get(n, "smile")) for n in ALL[:8]}, lambda t: dict(cam=((0, 40, 4), (0, 0, 2.9), 10.5), dolls={n: dict(x=(3.5-i)*4.4, y=0, amt=0) for i, n in enumerate(ALL[:8])}))
SHOTS["lineupB"] = shot(1/24, {n: dict(outfit=n, face=LF.get(n, "smile")) for n in ALL[8:]}, lambda t: dict(cam=((0, 40, 4), (0, 0, 2.9), 10.5), dolls={n: dict(x=(3.5-i)*4.4, y=0, amt=0) for i, n in enumerate(ALL[8:])}))


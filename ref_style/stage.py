"""Places and props for the reference style, as plain lists of coloured pieces (no Blender import: scene.py builds them).
b(centre, size, colour, rot) box | c(centre, r, h, colour, axis, r2) cylinder | s(centre, r, colour, scale) ball | t(centre, (w, h), picture, rot) flat picture
Rooms: camera looks toward -y; +x is the LEFT of the picture. colour "*#hex" glows."""
import random
b = lambda c, z, col, rot=(0, 0, 0): ("b", c, z, col, rot)
c = lambda p, r, h, col, axis="z", r2=None: ("c", p, r, h, col, axis, r2)
s = lambda p, r, col, sc=(1, 1, 1): ("s", p, r, col, sc)
t = lambda p, wh, tex, rot=(0, 0, 0): ("t", p, wh, tex, rot)
WOOD, DARK, CREAM, STEEL = "#8A5E3B", "#4A3223", "#EDE3CE", "#9AA0A2"
def room(w, d, h, wall, floor, low=None, y1=14, plank=None):
    """back wall at y = -d, side walls at x = +-w, open toward the camera"""
    o = [b((0, (y1-d)/2, -.25), (2*w, d+y1, .5), floor), b((0, -d-.25, h/2), (2*w, .5, h), wall)]+[b((g*(w+.25), (y1-d)/2, h/2), (.5, d+y1, h), wall) for g in (-1, 1)]
    if plank: o += [b((-w+2*i+1, (y1-d)/2, .006), (.07, d+y1, .012), plank) for i in range(int(w))]
    if low: o += [b((0, -d+.06, 1.7), (2*w, .12, 3.4), low), b((0, -d+.12, 3.45), (2*w, .24, .22), DARK)]+[b((g*(w-.06), (y1-d)/2, 1.7), (.12, d+y1, 3.4), low) for g in (-1, 1)]+[b((g*(w-.12), (y1-d)/2, 3.45), (.24, d+y1, .22), DARK) for g in (-1, 1)]
    return o+[b((0, -d+.12, .2), (2*w, .24, .4), DARK)]
def window(x, y, z, w, h, glow, curtain=None):
    o = [b((x, y, z), (w, .1, h), "*"+glow), b((x, y+.08, z), (w, .12, .16), CREAM), b((x, y+.08, z), (.16, .12, h), CREAM)]
    o += [b((x, y+.1, z+g*h/2), (w+.5, .3, .3), CREAM) for g in (-1, 1)]+[b((x+g*w/2, y+.1, z), (.3, .3, h), CREAM) for g in (-1, 1)]
    if curtain: o += [b((x+g*(w/2+.1), y+.3, z-.1), (1.0, .25, h+1), curtain) for g in (-1, 1)]+[c((x, y+.35, z+h/2+.5), .09, w+3, DARK, "x")]
    return o
def desk(x=0, y=0, col="#B98B5A"):                     # school desk for a seated kid at (x, y) facing +y
    return [b((x, y+1.75, 2.02), (2.9, 1.7, .16), col), b((x, y+1.75, 1.86), (2.7, 1.5, .16), STEEL)]+[b((x+g*1.25, y+1.75+k*.65, .95), (.14, .14, 1.9), STEEL) for g in (-1, 1) for k in (-1, 1)]+[b((x, y-.1, 1.05), (1.7, 1.5, .16), "#4F7CA0"), b((x, y-.85, 2.0), (1.7, .16, 1.3), "#4F7CA0")]+[b((x+g*.7, y-.1+k*.55, .5), (.12, .12, 1.0), STEEL) for g in (-1, 1) for k in (-1, 1)]
def bus():                                            # front toward +y, 9 wide, 28 long
    Y, K, G = "#E9A91C", "#1d1b1a", "#33465a"
    o = [b((0, -4, 6), (8.6, 24, 8.4), Y), b((0, -4, 10.4), (8.2, 23.6, .5), CREAM), b((0, 10.3, 3.9), (8, 5, 4.6), Y), b((0, 13, 2.2), (8.8, .6, 1.2), K), b((0, 8.06, 7.9), (7.4, .14, 3.4), G), t((0, 8.1, 10.0), (6, .9), "bus_sign.png"), b((0, 12.85, 4.0), (4.4, .1, 1.8), K)]
    for g in (-1, 1):
        o += [b((g*4.33, -14+i*3.1, 7.9), (.08, 2.5, 2.5), G) for i in range(7)]+[b((g*4.34, -4, z), (.1, 24, .3), K) for z in (3.2, 5.2)]+[s((g*2.9, 12.8, 4.3), .55, "*#FFF1C2", (1, .4, 1)), b((g*3.6, 7.9, 10.6), (.8, .5, .5), "#C8392B")]+[c((g*3.9, y, 1.7), 1.7, 1.2, K, "x") for y in (9.5, -11)]+[c((g*3.9, y, 1.7), .8, 1.3, STEEL, "x") for y in (9.5, -11)]
    return o
def school(y=-34):
    B, T = "#A65B45", "#D9C7A2"
    o = [b((0, y-8, 8), (56, 16, 16), B), b((0, y-8, 16.4), (58, 18, .9), T), b((0, y+.6, 10), (16, 2.4, 20), "#B4664E"), b((0, y+.6, 20.3), (17.4, 3.6, .8), T), t((0, y+1.85, 14.2), (13, 3.2), "school_sign.png"), c((0, y+1.85, 17.6), 1.2, .2, CREAM, "y"), b((0, y+4, .3), (18, 6, .6), "#B9AE98"), b((0, y+1.9, 5), (8.4, .3, 9.4), T)]
    o += [b((g*1.95, y+2.1, 4.8), (3.6, .25, 8.4), "#8E2F27") for g in (-1, 1)]+[b((g*1.95, y+2.26, 6.6), (2.2, .1, 3), "#2E3E4C") for g in (-1, 1)]+[b((g*.45, y+2.35, 4.4), (.18, .25, 1.6), "#D9B55A") for g in (-1, 1)]
    for g in (-1, 1): o += [q for i in range(3) for z in (4.6, 11.6) for q in window(g*(12.5+i*6), y+.05, z, 3.6, 4, "#5F7686")]
    return o
def bed(x, y, z0=0, col="#4F6FA8", w=9.6, d=4.6, blanket=True):       # lies along x, pillow at +x (picture left)
    o = [b((x, y, .75), (w, d, .9), WOOD), b((x, y, 1.5), (w-.3, d-.3, .8), "#F0EBE0"), b((x+w/2, y, 1.9), (.4, d+.2, 3.6), DARK), b((x-w/2, y, 1.2), (.4, d+.2, 2.2), DARK), b((x+w/2-1.5, y, 2.1), (1.9, d-1.2, .6), "#FFFFFF", (0, -14, 0))]
    return o+([b((x-1.3, y, 1.82), (w-3.2, d, .5), col), b((x-1.3, y+d/2, 1.3), (w-3.2, .15, 1.3), col)] if blanket else [])
def nightstand(x, y): return [b((x, y, 1.15), (2.2, 1.8, 2.3), WOOD), b((x, y+.93, 1.5), (1.7, .08, .8), "#9C7049"), s((x, y+1.0, 1.5), .12, "#D9B55A")]
def lamp(x, y, z, on=True): return [c((x, y, z+.1), .45, .2, DARK), c((x, y, z+.7), .1, 1.2, DARK), c((x, y, z+1.6), .8, 1.1, "*#FFD690" if on else "#D8C7A0", "z", .5)]
def table(): return [b((0, 0, 2.75), (8.4, 4.4, .28), "#A97648")]+[b((g*3.8, k*1.8, 1.3), (.35, .35, 2.7), WOOD) for g in (-1, 1) for k in (-1, 1)]
def door(tex="#7B4A2E", w=3.8, h=7.4, dog=False):      # hinge at the origin, slab toward -x
    o = [b((-w/2, 0, h/2), (w, .25, h), tex)]+[b((-w/2+g*.85, k*.14, z), (1.2, .06, 2.4), "#6A3E26") for g in (-1, 1) for z in (5.6, 2.5 if not dog else 99) for k in (-1, 1)]+[s((-w+.45, k*.3, 3.6), .2, "#D9B55A") for k in (-1, 1)]
    return [p for p in o if p[1][2] < 50]
def doorframe(x, y, w=3.8, h=7.4, col=CREAM): return [b((x+g*(w/2+.2), y, h/2), (.4, .7, h), col) for g in (-1, 1)]+[b((x, y, h+.2), (w+.8, .7, .4), col)]
def books(r, x, y, z, n, w=.28): return [b((x+i*w, y, z+.5), (w*.9, .8, r.uniform(.8, 1.1)), r.choice(["#8E2F27", "#33566E", "#5B7A45", "#C99A3A", "#6B4A72"])) for i in range(n)]
DAY = dict(sun=(-.45, -.62, -.72), power=2.7, suncol=(1, .92, .80), amb="#C9BEB4", ambp=.72, fog=(60, 400), lamps=[])
NIGHT = dict(sun=(-.5, -.45, -.75), power=.55, suncol=(.55, .68, 1), amb="#5B6F9C", ambp=.40, fog=(60, 400), lamps=[])
OUT = dict(sun=(-.62, -.42, -.66), power=3.3, suncol=(1, .91, .78), amb="#B8B2B4", ambp=.62, fog=(22, 210), lamps=[])
env = lambda base, **k: dict(base, **k)
def classroom():
    r = random.Random(2); o = room(12, 14, 12, "#D2C5A6", "#A98B63", "#7E6A4E", plank="#8F744F")
    for x in (-7, 7): o += window(x, -13.95, 7.4, 4.4, 4.8, "#CFE0E4")
    o += [b((0, -13.9, 7.4), (6.4, .2, 4.6), "#B98B5A"), b((0, -13.8, 7.4), (5.9, .2, 4.1), "#C9A778")]+[b((-2+i*1.35, -13.65, 7.4+(.9 if i % 2 else -.7)), (1.05, .06, 1.35), k, (0, 0, 0)) for i, k in enumerate(["#E9E4D8", "#E8C95A", "#9FC2C9", "#E4A08E"])]
    o += [b((8.6, -13, 1.7), (5.5, 1.6, 3.4), WOOD)]+books(r, 6.4, -13, 3.4, 15)
    for x in (-4.6, 0, 4.6):
        for y in (0, -4.6, -9.2): o += desk(x, y)
    return o
def boardwall():
    return room(12, 3, 12, "#D2C5A6", "#A98B63", "#7E6A4E", plank="#8F744F")+[b((0, -2.9, 6.6), (13.6, .3, 6.6), WOOD), b((0, -2.74, 6.6), (13, .02, 6.0), "#33463C"), b((0, -2.6, 3.3), (11, .5, .18), WOOD), b((3, -2.5, 3.5), (.7, .12, .12), "#FFFFFF")]
def hall():
    o = room(7, 26, 11, "#CDBF9F", "#B9AD96", y1=16); r = random.Random(4)
    for i in range(7):
        for j in range(21):
            if (i+j) % 2: o.append(b((-6+2*i, -25+2*j, .008), (2, 2, .016), "#9A8E78"))
    for g in (-1, 1):
        for i in range(19): y = -24+i*2; o += [b((g*6.5, y, 3.6), (1.1, 1.86, 7), "#5E7C86" if g > 0 else "#66848D"), b((g*5.92, y+.6, 3.6), (.08, .12, .6), "#2A2D2E")]+[b((g*5.93, y, 6.2-k*.3), (.05, 1.0, .1), "#3F565E") for k in range(3)]
    o += [b((0, -20+i*9, 10.9), (3, 5, .12), "*#FFF3D6") for i in range(4)]+doorframe(0, -25.8, 5, 8.6, "#6A5B45")+[b((0, -26.2, 4.3), (5, .5, 8.6), "#0A0808"), t((0, -25.6, 9.7), (4.6, 1.0), "noentry.png")]
    return o
def front(): return school()+[b((0, -8, .035), (8, 46, .05), "#B9AE98")]+[q for g in (-1, 1) for q in (b((g*9, -24, 1.2), (6, 3, 2.4), "#5E6B3E"), b((g*17, -24, 1.4), (7, 3, 2.8), "#66733F"))]
def lake(): return [p for p in school(-120)]+[b((0, -115, .1), (900, 60, 1.2), "#8D9B62"), b((0, 0, -.6), (900, 170, 1.2), "#6FA0AC")]+[b((random.Random(i).uniform(-40, 40), random.Random(i+99).uniform(-75, 14), .03), (random.Random(i+7).uniform(2, 7), .16, .05), "#C5DDDD") for i in range(90)]
def samroom():
    r = random.Random(6); o = room(10, 8, 11, "#7F98A6", "#A67B50", plank="#8A6440")
    o += [b((0, 1.8, .02), (9, 6, .04), "#C9694A"), b((0, 1.8, .035), (7.6, 4.8, .04), "#E2C48C")]+nightstand(6.6, -5.6)+bed(.6, -5.2)+[b((-7.6, -7.3, 2.6), (3.6, 1.2, 5.2), WOOD)]+[b((-7.6, -6.75, z), (3.2, .2, .14), DARK) for z in (1.6, 3.2)]+books(r, -8.9, -6.9, 3.3, 10)+books(r, -8.9, -6.9, 1.7, 6)
    return o+[t((-3.6, -7.9, 7.4), (2.6, 3.4), "poster1.png"), t((5.8, -7.9, 7.2), (2.4, 3.0), "poster2.png"), s((-6.6, -6.9, 5.7), .5, "#C8392B")]
def kitchen():
    r = random.Random(3); G = "#7C9A84"; o = room(11, 8, 11.5, "#E3D3AC", "#B89B72", y1=16)
    for i in range(11):
        for j in range(12):
            if (i+j) % 2: o.append(b((-10+2*i, -7+2*j, .008), (2, 2, .016), "#A3865F"))
    o += [b((1.5, -6.9, 1.7), (14, 2.2, 3.2), G), b((1.5, -6.8, 3.4), (14.2, 2.5, .25), CREAM), b((0, -6.9, 3.42), (3.6, 2.45, .3), "#2A2A2C"), b((0, -5.76, 1.8), (3.4, .1, 2.2), "#33363a"), b((0, -5.68, 2.7), (2.6, .15, .15), STEEL)]
    o += [b((x, -5.75, 1.7), (2.1, .1, 2.4), "#8DAA94") for x in (3.2, 5.6, 7.6, -3.4)]+[c((g*.8, -6.9, 3.6), .6, .08, "#111111") for g in (-1, 1)]
    o += [b((x, -7.4, 8.6), (3.6, 1.3, 2.8), G) for x in (7.4, -4)]+[b((x+g*.85, -6.72, 8.6), (1.5, .08, 2.3), "#8DAA94") for x in (7.4, -4) for g in (-1, 1)]+[b((0, -7.2, 8.4), (3.4, 1.6, .5), STEEL), b((0, -7.5, 10), (1.6, 1, 3), STEEL)]+window(3.7, -7.95, 7.2, 3.2, 3.4, "#DDE8E2", "#C8584A")
    o += [b((-8.3, -6.6, 4.2), (3.6, 2.8, 8.4), "#E8E4DA"), b((-8.3, -5.15, 5.6), (3.4, .1, .1), "#77736a"), b((-7.0, -5.05, 6.8), (.18, .2, 1.8), STEEL), b((-7.0, -5.05, 3.8), (.18, .2, 2.4), STEEL), t((-8.8, -5.12, 7.0), (1.2, 1.3), "note_jax.png")]
    return o
def momroom(blanket=True):
    r = random.Random(9); o = room(11, 8, 11, "#A9838A", "#93683F", plank="#7A5533"); o += [b((0, 2, .02), (11, 7, .04), "#6E4A56"), b((0, 2, .035), (9.4, 5.6, .04), "#A98B8E")]+bed(1.2, -4.8, col="#7B5A7E", w=11, d=5.4, blanket=blanket)+nightstand(8.6, -5.6)+lamp(8.6, -5.8, 2.3)
    o += [b((-8.6, -6.7, 4.2), (4.2, 2.4, 8.4), WOOD)]+[b((-8.6+g*1.02, -5.46, 4.4), (1.9, .1, 7.6), "#9C7049") for g in (-1, 1)]+[s((-8.6+g*.25, -5.35, 4.4), .15, "#D9B55A") for g in (-1, 1)]
    return o+[t((-1, -7.9, 7.6), (3.4, 2.6), "photo.png"), b((-1, -7.95, 7.6), (3.9, .1, 3.1), DARK)]
def homehall(): # front door in the back wall, seen from inside
    o = room(7, 8, 10.5, "#C9B48C", "#9C7349", plank="#7F5C38")+doorframe(0, -7.8)+[b((4.8, -7.2, 2.6), (2.6, 1.2, .2), WOOD), b((4.8, -7.2, 1.3), (2.2, .9, 2.6), DARK), t((4.7, -7.9, 6.6), (2, 2.6), "photo.png"), b((0, -3.6, .02), (5, 4, .04), "#7C3A32")]
    return o+[b((-4.6, -7.6, 6.2), (2.8, .25, .3), WOOD)]+[b((-5.4+i*.8, -7.3, 5.2), (.7, .4, 1.9), k) for i, k in enumerate(["#33566E", "#C99A3A", "#5B7A45"])]
def stairs():                                         # come down toward the camera
    o = room(5, 22, 20, "#C9B48C", "#9C7349", plank="#7F5C38", y1=14)
    for i in range(16): o += [b((0, -3-i*1.1, .45*(i+1)), (6, 1.1, .9*(i+1)), "#A97648"), b((0, -2.4-i*1.1, .9*(i+1)-.02), (6.1, 1.3, .12), WOOD), b((0, -2.46-i*1.1, .9*(i+1)-.5), (5.9, .06, .78), CREAM)]
    o += [b((g*4, -12, 7), (2, 19.4, 14), "#BBA47C") for g in (-1, 1) if g > 0]
    return o+[b((-3.2, -2.6-i*2.2, 1.5+1.8*(i)+1.0), (.2, .2, 3.2), CREAM) for i in range(8)]+[b((-3.2, -10.3, 9.9), (.35, 20.3, .35), WOOD, (-39.3, 0, 0))]
def landing():                                        # upstairs hallway, Sam's bedroom door in the back wall
    return room(8, 5, 10.5, "#B79F78", "#8B653F", plank="#6F4F30")+doorframe(0, -4.8)+[t((5, -4.92, 6.4), (2.2, 2.8), "photo.png"), b((0, 1, .02), (13, 4, .04), "#7C3A32")]
def porch():
    W = "#C9BFA6"; o = [b((0, -1, 8), (40, 1, 16), W)]+[b((0, -.47, .6+i*.9), (40, .08, .08), "#A79C82") for i in range(18)]+[b((0, 3, .3), (12, 7, .6), "#8D7355"), b((0, 7.2, .15), (8, 1.4, .3), "#8D7355")]+doorframe(0, -.4)+[c((g*5.4, 5.8, 5.2), .3, 10, CREAM) for g in (-1, 1)]+[b((0, 3.2, 10.6), (13.6, 8.4, .7), "#7A4437")]
    return o+[q for g in (-1, 1) for q in window(g*9.5, -.45, 5.8, 4.4, 4.4, "#FFD58A", "#C8584A")]+[b((g*9.5, .6, .9), (6.4, 1.6, 1.8), "#5E6B3E") for g in (-1, 1)]+[b((3.1, -.3, 7), (.6, .5, .9), "*#FFDFA0")]
def photoset(): return room(12, 6, 13, "#CDBF9F", "#A98B63")+[b((0, -5.4, 6), (13, .2, 12), "#5A7FA8"), b((0, -2.4, .03), (13, 6, .06), "#5A7FA8"), c((0, -1.2, .6), .9, 1.2, WOOD), c((7.6, -1, 4), .1, 8, "#222"), b((7.2, -.4, 8), (2, .6, 2), "*#FFF6DC")]
def under():
    r = random.Random(8); o = room(16, 30, 11, "#4B4742", "#3B3733", y1=16)
    for x in (-9, -4.5, 0, 4.5, 9):
        for y in (0, -6, -12, -18): o += desk(x, y, "#6F5A42")
    return o+[b((0, -9+0*i, 10.8), (.8, 3, .1), "*#CFE0B8") for i in range(1)]
# ---- part 2: under the school
def person(x, y, r):                                  # far-away kid or grown-up at a desk, a few boxes
    top = r.choice(["#8E2420", "#33566E", "#5B7A45", "#C99A3A", "#6B4A72", "#D8D2C4", "#3A3A3E"]); hair = r.choice(["#2B211D", "#5A3222", "#C9A24A", "#8A4A2A", "#1B1615", "#B9B4AC"]); S = "#F3C68F"
    return [b((x, y, 2.05), (1.5, .75, 1.5), top), b((x, y, 3.3), (.95, .92, .95), S), b((x, y-.06, 3.72), (1.1, 1.04, .42), hair), b((x, y-.42, 3.4), (1.08, .3, .9), hair)]+[b((x+g*1.1, y+.62, 2.3), (.62, 1.5, .6), top) for g in (-1, 1)]+[b((x+g*.18, y+.47, 3.38), (.13, .04, .27), "#1d1b1a") for g in (-1, 1)]+[b((x, y+.47, 3.02), (.3, .04, .07), "#1d1b1a")]
CX, CY = (-22.5, -18, -13.5, -9), (10, 5, 0, -5, -10)
def cellar(people=True):                              # wide room, one empty aisle, stairs up to the little red door at the back
    r = random.Random(8); W = "#6E675E"; o = room(27, 26, 24, W, "#5B554E", "#57514A", y1=34)+[b((0, 34.2, 12), (54, .5, 24), W), b((0, 33.9, 1.7), (54, .12, 3.4), "#57514A")]
    for x in CX+tuple(-v for v in CX):
        for y in CY: o += desk(x, y, "#8A6E4E")+(person(x, y, r) if people else [])
    o += [q for x in (-4.6, 4.6) for y in CY for q in desk(x, y, "#8A6E4E")]
    o += [b((0, -17.6-i*1.2, .3*(i+1)), (9, 1.2, .6*(i+1)), "#8D8578") for i in range(6)]+[b((0, -25.2, 1.8), (9, 2.6, 3.6), "#8D8578")]
    o += [b((0, -25.95, 6.3), (3.2, .1, 5.4), "#0A0808")]+[b((g*1.8, -25.8, 6.4), (.4, .5, 5.8), "#4A3F33") for g in (-1, 1)]+[b((0, -25.8, 9.3), (4, .5, .4), "#4A3F33")]
    return o+[b((x, y, 23.7), (5, 1.2, .2), "*#FFF3D6") for x in (-14, 0, 14) for y in (-14, 2)]
def downstairs():                                     # seen from the top, going down and down
    o = [b((0, 6, -.25), (9, 13, .5), "#8D8578")]+[b((0, -1.1-i*1.2, -.45-i*.8), (9, 1.25, .9), "#8D8578" if i % 2 else "#7F776B") for i in range(46)]
    return o+[b((g*4.75, -22, -14), (.5, 72, 60), "#57514A") for g in (-1, 1)]+[b((0, -57, -30), (10, .5, 30), "#0A0808")]+[b((g*4.4, -6-i*9, 3.5-i*6), (.3, .6, .9), "*#FFC27A") for g in (-1, 1) for i in range(4)]
def car():
    o = [b((0, 0, 1.7), (5.2, 11, 1.7), "#B5443A"), b((0, -.6, 3.3), (4.6, 5.6, 1.7), "#33465a"), b((0, -.6, 4.25), (4.8, 5.8, .3), "#B5443A"), b((0, 5.55, 1.1), (5.4, .3, .5), STEEL), b((0, 5.55, 1.75), (2.4, .1, .6), "#1d1b1a")]
    return o+[s((g*1.9, 5.5, 1.85), .42, "*#FFF1C2", (1, .4, 1)) for g in (-1, 1)]+[c((g*2.5, y, .95), .95, .6, "#1d1b1a", "x") for g in (-1, 1) for y in (3.4, -3.4)]
CELL = dict(NIGHT, fog=(60, 400)); LIT = dict(DAY, power=1.5, sun=(-.35, -.55, -.76), suncol=(1, .95, .86), amb="#C2B8AC", ambp=.72)
NOUT = dict(sun=(-.5, -.55, -.66), power=1.7, suncol=(.62, .74, 1), amb="#7C92C6", ambp=.85, fog=(22, 230), haze=("#3C4A6B", "#1D2745"), lamps=[])
SETS = {
 "cellardark": (cellar, dict(CELL, power=.9, amb="#7F8CAE", ambp=.74, lamps=[((0, 8, 10), "#E2E6BE", 4600), ((0, -13, 11), "#E2E6BE", 4200)])), "cellar": (cellar, LIT), "cellarempty": (lambda: cellar(False), LIT),
 "down": (downstairs, dict(CELL, power=.5, ambp=.42, haze=("#0B0C12", "#0B0C12"), lamps=[((0, 3, 6), "#FFD9A0", 900), ((0, -12, 1), "#FFC27A", 3000), ((0, -26, -9), "#FFC27A", 3000), ((0, -40, -18), "#D86A3A", 2500)])),
 "frontnight": (front, NOUT), "sunrise": (front, dict(OUT, suncol=(1, .78, .5), amb="#D8B49A", ambp=.75, haze=("#E8B98C", "#C98F86"))),
 "road": (lambda: [], OUT), "class": (classroom, DAY), "classnight": (classroom, env(NIGHT, ambp=.6, lamps=[((3, 3, 7), "#FFD08A", 1400)])), "board": (boardwall, DAY), "hall": (hall, env(DAY, power=1.7)), "halldark": (hall, env(NIGHT, power=1.5, suncol=(.95, .88, .80), amb="#A3968C", ambp=.6, lamps=[((0, -21, 8), "#FFD9A0", 700)])),
 "front": (front, OUT), "lake": (lake, env(OUT, fog=(40, 330))), "samroom": (lambda: samroom()+window(1.2, -7.95, 7.4, 4.2, 3.8, "#D8E6E8", "#C8584A")+lamp(6.6, -5.6, 2.3, False), DAY),
 "samnight": (lambda: samroom()+window(1.2, -7.95, 7.4, 4.2, 3.8, "#22335C", "#C8584A")+lamp(6.6, -5.6, 2.3), env(NIGHT, ambp=.6, lamps=[((6.2, -3.0, 5), "#FFC27A", 1000)])),
 "samdark": (lambda: samroom()+window(1.2, -7.95, 7.4, 4.2, 3.8, "#22335C", "#C8584A")+lamp(6.6, -5.6, 2.3, False), env(NIGHT, power=1.3, ambp=.62)),
 "kitchen": (kitchen, DAY), "kitcheneve": (kitchen, env(DAY, power=1.5, suncol=(1, .70, .45), amb="#B08C7C", ambp=.6)), "momroom": (momroom, env(DAY, power=1.0, suncol=(1, .75, .52), amb="#A58A88", ambp=.55, lamps=[((8, -3.4, 5.4), "#FFC27A", 380)])),
 "momnight": (momroom, env(NIGHT, power=.7, amb="#8E8BA8", ambp=.62, lamps=[((7.6, -3.0, 5.4), "#FFC27A", 1100)])), "momempty": (lambda: momroom(False)+[b((-1.6, -3.6, 1.95), (5, 3.4, .3), "#7B5A7E", (0, 4, 18)), b((-2.8, -1.9, 1.1), (3, .5, 1.9), "#7B5A7E", (20, 0, 5))], env(NIGHT, power=.7, amb="#8E8BA8", ambp=.62, lamps=[((7.6, -3.0, 5.4), "#FFC27A", 1100)])),
 "underbed": (lambda: [b((0, 0, -.2), (40, 40, .4), "#7A5533"), b((0, -4, 3.0), (13, 9, .5), WOOD), b((0, -9, 1.2), (13, .3, 4), "#5a4038")]+[b((g*5.6, -.2, 1.4), (.5, .5, 3.0), DARK) for g in (-1, 1)]+[b((0, .3, 3.3), (13, .2, 1.4), "#7B5A7E"), b((0, -14, 5), (40, .4, 14), "#A9838A")], env(NIGHT, power=1.2, amb="#9A90A8", ambp=1.0, lamps=[((3, 4, 2.4), "#FFC27A", 520)])),
 "momdoor": (lambda: room(8, 8, 11, "#A9838A", "#93683F", plank="#7A5533")+doorframe(2.4, -7.7)+[b((2.4, -7.72, 3.7), (3.8, .06, 7.4), "*#F2C98A"), t((-3.6, -7.9, 7.0), (3.0, 2.3), "photo.png"), b((-3.6, -7.95, 7.0), (3.5, .1, 2.8), DARK)], env(NIGHT, power=.7, amb="#8E8BA8", ambp=.62, lamps=[((2.4, -5.8, 6.4), "#FFC27A", 700), ((-5, 3, 6), "#FFC27A", 500)])),
 "homehall": (homehall, env(DAY, power=1.6)), "stairs": (stairs, DAY), "landing": (landing, env(DAY, power=1.6)), "landnight": (landing, env(NIGHT, ambp=.6, lamps=[((4, 3, 7), "#FFC27A", 1100)])), "porch": (porch, env(OUT, power=2.2, suncol=(1, .78, .55))), "photo": (photoset, DAY), "under": (under, env(NIGHT, power=.7, lamps=[((0, 3, 9), "#CFE0B8", 700)])),
}
# ---------------------------------------------------------------- props
def paper(tex, w=1.5, h=1.9): return [t((0, .02, 0), (w, h), tex), b((0, 0, 0), (w, .02, h), "#EFE4C8")]
def clock(): return [c((0, 0, .9), .75, .5, "#C8392B", "y"), t((0, .28, .9), (1.2, 1.2), "clock7.png"), s((.45, 0, 1.75), .28, "#D9B55A"), s((-.45, 0, 1.75), .28, "#D9B55A"), b((.4, 0, .12), (.15, .2, .35), "#333"), b((-.4, 0, .12), (.15, .2, .35), "#333")]
PROPS = {
 "car": car, "hat": lambda: [c((0, 0, 0), .92, .1, "#17171B"), c((0, 0, .5), .6, 1.0, "#17171B"), c((0, 0, .16), .62, .2, "#A3201B")], "notefold": lambda: [b((0, 0, 0), (1.0, .07, .62), "#E3C766"), b((0, .03, .16), (.98, .05, .3), "#D2B24E"), b((0, .06, .3), (.34, .04, .16), "#EFE7D2")],
 "notefoldbig": lambda: [b((0, 0, 0), (6.4, .3, 4.0), "#E3C766"), b((0, .14, 1.0), (6.36, .12, 2.0), "#D2B24E", (4, 0, 0)), b((0, .3, 2.0), (1.7, .06, .9), "#F1E9D6")],
 "noteprin": lambda: paper("note_prin.png"), "noteprinbig": lambda: [t((0, .06, 0), (6.4, 8.2), "note_prin.png"), b((0, 0, 0), (6.4, .05, 8.2), "#E0CB92")], "notesam": lambda: paper("note_sam2.png"), "notesam1big": lambda: [t((0, .06, 0), (6.4, 8.2), "note_sam1.png"), b((0, 0, 0), (6.4, .05, 8.2), "#E0CB92")], "notesam2big": lambda: [t((0, .06, 0), (6.4, 8.2), "note_sam2.png"), b((0, 0, 0), (6.4, .05, 8.2), "#E0CB92")],
 "crayon": lambda: [c((0, 0, 0), .16, 1.0, "#D8362A"), c((0, 0, .6), .16, .24, "#D8362A", "z", .04), c((0, 0, 0), .165, .5, "#F0EADC")], "crayonbig": lambda: [c((0, 0, 0), .5, 4.4, "#D8362A"), c((0, 0, 2.6), .5, .9, "#D8362A", "z", .12), c((0, 0, -.2), .52, 2.4, "#F0EADC")],
 "aislefolk": lambda: [q for y in (9, 4, -1, -6, -11) for q in desk(0, y, "#8A6E4E")+person(0, y, random.Random(y+40))], "doorglow": lambda: [b((0, 0, 0), (3.2, .1, 5.4), "*#FFE9B8")], "grin": lambda: [t((0, 0, 0), (1, .64), "grin.png")], "chefhat": lambda: [c((0, 0, .2), .58, .5, "#F6F3EA"), s((0, 0, .62), .72, "#FFFFFF", (1, 1, .55))], "shades": lambda: [b((g*.27, 0, 0), (.44, .08, .3), "#141416") for g in (-1, 1)]+[b((0, 0, .1), (.9, .07, .07), "#141416")],
 "chair": lambda: [b((0, .9, 1.3), (2.6, 3.4, .2), "#D8483A"), b((0, -1.7, 2.7), (2.6, .2, 3.4), "#EDE3CE", (28, 0, 0))]+[b((g*1.2, k, .6), (.16, .16, 1.3), WOOD) for g in (-1, 1) for k in (-.6, 2.4)], "umbrella": lambda: [c((0, 0, 4), .12, 8, CREAM), c((0, 0, 8.3), 4.2, 1.5, "#D8483A", "z", .1), c((0, 0, 8.32), 2.6, .95, CREAM, "z", .1)], "sand": lambda: [b((0, 0, .2), (60, 22, 1.0), "#D9BF8C")],
 "coat": lambda: [b((0, 0, 0), (1.7, .95, 1.75), "#33566E"), b((0, .5, 0), (.12, .06, 1.7), "#E9E4DA")]+[b((g*1.12, .1, .1), (.62, .8, 1.5), "#33566E") for g in (-1, 1)], "icekeys": lambda: [b((0, 0, 0), (1.5, 1.0, 1.2), "#A9D3E2"), b((-.35, .52, .25), (.5, .03, .3), "#DDF1F7"), c((0, 0, .85), .3, .1, "#D9B55A", "y"), b((.3, .53, -.2), (.18, .05, .7), "#D9B55A", (0, 24, 0)), s((0, 0, 1.25), .24, "#C8392B")],
 "frontdesk": lambda: [b((0, 0, 1.7), (9, 2.2, 3.4), WOOD), b((0, 0, 3.5), (9.6, 2.8, .25), "#B98B5A"), b((0, 1.15, 1.8), (8, .1, 2.2), "#9C7049"), b((2.6, 0, 4.2), (1.6, .3, 1.2), "#2A2D2E"), c((-2.8, 0, 3.85), .35, .5, "#D9B55A", "z", .1)], "cafe": lambda: [t((0, -25.5, 0), (1, 1), "noentry.png")] if 0 else [b((0, 0, 4.2), (6.4, .3, 8.4), "#7E9B8E"), b((0, .1, 4.2), (.12, .3, 8.2), DARK), t((0, .2, 9.2), (6.2, 1.35), "cafeteria.png")]+[b((g*1.6, .18, 5.6), (1.6, .06, 2.4), "#33465a") for g in (-1, 1)],
 "tinydesk": lambda: desk(0, 0, "#8A6E4E"), "tally": lambda: [t((0, .06, 0), (8, 5), "tally.png")], "padlock": lambda: [b((0, 0, 0), (1.5, .5, 1.3), "#D9B55A"), c((0, 0, .7), .55, .2, STEEL, "y"), s((0, .28, 0), .16, "#2A2D2E")], "kingdoor": lambda: [q[:1]+(tuple(v*.63 for v in q[1]),)+((q[2]*.63,) if q[0] == "s" else (tuple(v*.63 for v in q[2]),))+q[3:] for q in door("#A3201B", 5, 8.6)],
 "monday": lambda: [b((0, 0, 0), (6, .12, 6.4), CREAM), t((0, .09, 0), (5.7, 6.1), "monday.png")], "podium": lambda: [b((0, 0, 1.9), (2.8, 1.6, 3.8), WOOD), b((0, .2, 3.95), (3.2, 2.0, .2), "#B98B5A", (12, 0, 0)), t((0, .84, 2.2), (2.7, .62), "principal.png")],
 "drops": lambda: [s((random.Random(i).uniform(-7, 7), random.Random(i+40).uniform(-6, 4), random.Random(i+80).uniform(0, 5)), random.Random(i+3).uniform(.05, .16), "#B7AC9A") for i in range(70)], "blast": lambda: [s((random.Random(i).uniform(-1, 1)*(.4+u*.22), -u, random.Random(i+80).uniform(-1, 1)*(.4+u*.22)), random.Random(i+3).uniform(.05, .17), "#D9EEF2") for i in range(150) for u in (random.Random(i+40).uniform(0, 9),)], "sheets": lambda: [b((random.Random(i).uniform(-9, 9), random.Random(i+40).uniform(-7, 7), random.Random(i+80).uniform(0, 7)), (1.0, .04, 1.3), "#F6F1E4", (i*37, i*61, i*23)) for i in range(26)],
 "bus": bus, "desk": desk, "table": table, "door": door, "dogdoor": lambda: [p for p in door(dog=True)]+[b((-1.9, 0, 1.55), (2.5, .34, 3.0), "#2A1A12")], "flap": lambda: [b((0, 0, -1.35), (2.2, .1, 2.7), "#3B3B3D"), b((0, 0, -.05), (2.5, .4, .15), CREAM)], "reddoor": lambda: door("#A3201B", 5, 8.6),
 "paperpile": lambda: [b((random.Random(i).uniform(-.12, .12), random.Random(i+50).uniform(-.1, .1), .05+i*.11), (1.5, 1.1, .1), ["#F3EEDF", "#E6DFCB"][i % 2], (0, 0, random.Random(i+9).uniform(-14, 14))) for i in range(16)], "sheet": lambda: [b((0, 0, 0), (1.0, .03, 1.3), "#F6F1E4")],
 "controller": lambda: [b((0, 0, 0), (1.3, .6, .28), "#2B2B31"), c((.4, 0, .18), .14, .12, "#C8392B"), c((-.4, 0, .18), .14, .12, "#E8E4DA")], "pencil": lambda: [c((0, 0, 0), .07, 1.2, "#E9A91C", "z")],
 "cart": lambda: [b((0, 0, 1.6), (2.6, 3.6, .12), STEEL)]+[b((g*1.3, 0, 1.75+k*.42), (.1, 3.6, .1), STEEL) for g in (-1, 1) for k in range(5)]+[b((0, g*1.8, 1.75+k*.42), (2.6, .1, .1), STEEL) for g in (-1, 1) for k in range(5)]+[b((g*1.3, k*.6, 2.6), (.07, .07, 1.8), STEEL) for g in (-1, 1) for k in (-3, -2, -1, 0, 1, 2, 3)]+[b((k*.65, g*1.8, 2.6), (.07, .07, 1.8), STEEL) for g in (-1, 1) for k in (-1, 0, 1)]+[c((0, -2.2, 3.7), .12, 2.8, "#C8392B", "x")]+[c((g*1.1, k*1.4, .35), .35, .2, "#222", "x") for g in (-1, 1) for k in (-1, 1)]+[b((g*1.1, 0, .85), (.12, 3.2, .12), STEEL) for g in (-1, 1)],
 "burrito": lambda: [c((0, 0, 0), 1.15, 3.0, "#E8D4A6", "x"), c((1.2, 0, 0), 1.2, .5, "#C99A62", "x"), c((-.2, 0, 0), 1.18, .3, "#C99A62", "x"), c((-1.45, 0, 0), 1.2, .3, "#C99A62", "x")]+[s((random.Random(i).uniform(-1, 1), 1.12*__import__("math").cos(i), 1.12*__import__("math").sin(i)), .14, "#A9783F") for i in range(22)],
 "burrito_y": lambda: [c((0, 0, 0), 1.2, 3.0, "#E8D4A6", "y"), c((0, 1.1, 0), 1.24, .5, "#C99A62", "y"), c((0, -1.3, 0), 1.24, .4, "#C99A62", "y"), c((0, 0, 0), 1.22, .3, "#C99A62", "y")]+[b((0, .1, 1.18), (.9, 2.6, .16), "#C99A62")],
 "lid": lambda: [b((0, 0, 0), (24, 24, .3), "#EFE6D0")], "shirtfly": lambda: [b((0, 0, 0), (1.3, .15, 1.2), "#C8584A"), b((.8, 0, .3), (.6, .14, .5), "#C8584A", (0, 30, 0)), b((-.8, 0, .3), (.6, .14, .5), "#C8584A", (0, -30, 0))], "dust": lambda: [s((random.Random(i).uniform(-1.4, 1.4), random.Random(i+40).uniform(-.7, .7), random.Random(i+80).uniform(-.3, .9)), random.Random(i+3).uniform(.03, .09), "#CFC6B4") for i in range(46)],
 "burritohead": lambda: [], "thermo": lambda: [c((0, .5, 0), .08, 1.1, "#F4F2EC", "y"), s((0, 1.05, 0), .16, "#D8362A")], "tissue": lambda: [b((0, 0, 0), (1.1, .9, .7), "#6FA3B8"), s((0, 0, .5), .35, "#FFFFFF", (1, 1, 1.2))], "blob": lambda: [s((0, 0, .06), .9, "#8FA83A", (1.1, .8, .15)), s((.5, .3, .1), .4, "#A5BC4A", (1, 1, .4)), s((-.6, -.2, .08), .35, "#7E9630", (1, 1, .4))],
 "spray": lambda: [s((random.Random(i).uniform(-.9, .9), random.Random(i+40).uniform(0, 3), random.Random(i+80).uniform(-.9, .7)), random.Random(i+3).uniform(.03, .075), "#D9EEF2") for i in range(34)], "flash": lambda: [s((0, 0, 0), 1, "*#FFFFFF")],
 "bowl": lambda: [c((0, 0, .3), .55, .6, CREAM, "z", 1.05), c((0, 0, .56), .92, .05, "#C8642E")], "splash": lambda: [s((random.Random(i).uniform(-1.6, 1.6), random.Random(i+40).uniform(-1, 1.4), random.Random(i+80).uniform(0, 2)), random.Random(i+3).uniform(.08, .24), "#D07038") for i in range(40)],
 "alarm": clock, "mug": lambda: [c((0, 0, .8), .75, 1.6, "#33566E"), c((0, 0, 1.58), .62, .06, "#3A2214"), b((.95, 0, .8), (.5, .2, .9), "#33566E")], "bigclock": lambda: [c((0, 0, 0), 2.5, .4, DARK, "y"), t((0, .24, 0), (4.5, 4.5), "clockface.png")], "hand1": lambda: [b((0, 0, .75), (.2, .08, 1.7), "#1B1715")], "hand2": lambda: [b((0, 0, .5), (.26, .08, 1.15), "#1B1715")],
 "pan": lambda: [c((0, 0, 0), .95, .22, "#26262A"), b((0, 1.5, .05), (.24, 1.4, .16), "#1a1a1c")], "cake1": lambda: [c((0, 0, 0), .75, .18, "#D9A04E"), c((0, 0, .1), .62, .04, "#B8752C")], "plate": lambda: [c((0, 0, .06), 1.5, .12, "#F4F1E8"), c((0, 0, .13), 1.15, .03, "#E2DDCF")], "bites": lambda: [b((-.65+.32*(i % 5), -.65+.32*(i//5), .24), (.24, .24, .18), "#D9A04E", (0, 0, i*23 % 40-20)) for i in range(25)], "fork": lambda: [b((0, 0, 0), (.1, 1.4, .06), STEEL), b((0, .8, 0), (.36, .4, .06), STEEL)],
 "shoes": lambda: [q for g in (-1, 1) for q in (b((g*.34, .1, .18), (.46, .95, .3), "#D8483A"), b((g*.34, -.18, .42), (.44, .4, .34), "#D8483A"), b((g*.34, .1, .04), (.5, 1.0, .1), "#FFFFFF"))], "keys": lambda: [c((0, 0, 0), .3, .08, "#D9B55A", "y"), b((.12, 0, -.6), (.16, .08, .8), "#D9B55A", (0, 10, 0)), b((-.14, 0, -.6), (.16, .08, .8), STEEL, (0, -12, 0)), s((0, 0, .45), .26, "#C8392B")], "ice": lambda: [b((-8.3, -5.1, 6.9), (3.2, .3, 2.4), "#BFD6DE")]+[b((-9.4+.7*i, -4.9, 5.95), (.6, .5, .4), "#7FB2C6") for i in range(4)]+[b((-9.3, -4.95, 7.0), (.9, .4, 1.4), "#C8584A"), b((-8.2, -4.95, 6.7), (.8, .4, 1.0), "#5B7A45")],
 "fridgedoor": lambda: [b((1.7, 0, 0), (3.4, .25, 2.7), "#F0ECE2"), b((3.1, .2, -.2), (.18, .2, 1.6), STEEL)], "note": lambda: paper("note_mom.png"), "notejax": lambda: paper("note_jax.png"), "box": lambda: [b((0, 0, .45), (2, 1.4, .9), "#7E5B3C"), b((0, 0, .95), (2.1, 1.5, .18), "#8E6845"), b((0, 0, 1.06), (1.9, 1.35, .05), "#B7AFA0"), b((0, .74, .72), (.4, .08, .4), "#D9B55A")], "boxopen": lambda: [b((0, 0, .06), (2, 1.4, .12), "#5F432B")]+[b((g*.97, 0, .45), (.08, 1.4, .9), "#7E5B3C") for g in (-1, 1)]+[b((0, g*.67, .45), (2, .08, .9), "#7E5B3C") for g in (-1, 1)]+[b((0, -.85, 1.2), (2.1, .16, 1.5), "#8E6845", (-14, 0, 0))],
 "music": lambda: [s((0, 0, 0), .24, "*#FFE39A", (1.2, .5, .9)), b((-.24, 0, .5), (.08, .08, 1.0), "*#FFE39A"), b((-.42, 0, .92), (.4, .08, .16), "*#FFE39A")], "notebig": lambda: [t((0, .06, 0), (6.4, 8.2), "note_mom.png"), b((0, 0, 0), (6.4, .05, 8.2), "#E9DDBD")], "datebig": lambda: [t((0, .06, 0), (6.4, 8.2), "note_mom.png"), b((0, 0, 0), (6.4, .05, 8.2), "#E9DDBD")], "notejaxbig": lambda: [t((0, .06, 0), (6.4, 8.2), "note_jax.png"), b((0, 0, 0), (6.4, .05, 8.2), "#EFE7D2")],
 "thumbs": lambda: [b((g*3.5, .1, -1.5), (1.5, .9, 1.5), "#F3C68F") for g in (-1, 1)]+[b((g*4.2, .0, -3.6), (1.7, 1.0, 3.2), "#E3B51E") for g in (-1, 1)]+[b((g*4.2, .02, -3.2+k), (1.74, 1.04, .45), "#17130E") for g in (-1, 1) for k in (0, -1.2)], "thumbs3": lambda: [b((g*3.5, .1, -1.5), (1.5, .9, 1.5), "#F3C68F") for g in (-1, 1)]+[b((g*4.2, .0, -3.6), (1.7, 1.0, 3.2), "#33566E") for g in (-1, 1)], "thumbs2": lambda: [b((g*3.5, .1, -1.5), (1.5, .9, 1.5), "#F3C68F") for g in (-1, 1)]+[b((g*4.2, .0, -3.6), (1.7, 1.0, 3.2), "#E3DCCB") for g in (-1, 1)],
 "drawer": lambda: [b((0, 0, 0), (2.8, 1.4, .8), "#9C7049"), b((0, .75, 0), (3.0, .12, 1.0), WOOD), s((0, .85, 0), .15, "#D9B55A"), b((.4, .1, .45), (1.0, .7, .3), "#C8584A"), b((-.6, .1, .45), (.9, .7, .3), "#EDE3CE")], "closetdoor": lambda: [b((1, 0, 0), (2, .12, 7.6), "#9C7049")], "clothes": lambda: [b((-9.9+.55*i, -5.35, 4.4), (.4, .3, 4.6), k) for i, k in enumerate(["#8E2420", "#E6E1D8", "#33566E", "#C99A3A", "#5B7A45", "#7C2E3C"])],
 "rules": lambda: [t((0, -2.72, 6.6), (6.2, 5.9), "rules.png")], "rule1": lambda: [t((0, -2.72, 6.6), (6.2, 5.9), "rule1.png")], "rule2": lambda: [t((0, -2.72, 6.6), (6.2, 5.9), "rule2.png")], "chart": lambda: [b((0, -2.75, 6.6), (6, .12, 7.4), CREAM), t((0, -2.66, 6.6), (5.7, 7.1), "chart.png")], "wheel": lambda: [c((0, 0, 0), .9, .14, "#1d1b1a", "y"), c((0, .05, 0), .65, .16, "#8b8378", "y")], "tie": lambda: [], "gift": lambda: [], "drip": lambda: [s((0, 0, 0), .12, "#9FD2EA", (1, 1, 1.4))], "star": lambda: [s((0, 0, 0), .16, "*#FFF1B0")], "water": lambda: [s((random.Random(i).uniform(-5, 5), random.Random(i+40).uniform(-1.5, 1.5), random.Random(i+80).uniform(0, 3)), random.Random(i+3).uniform(.12, .38), "#D5E8E8") for i in range(46)], "quilt": lambda: [b((0, 0, 0), (4.4, 3.4, .5), "#4F6FA8")],
}

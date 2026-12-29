"""Hand-lettered pictures used in the story (notes, boards, clocks)"""
import math, os, random
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(H, "..", "build", "tex"); os.makedirs(O, exist_ok=True); FT = os.path.join(H, "..", "..", "assets", "fonts", "Fredoka-var.ttf")
F = lambda z: ImageFont.truetype(FT, z)
def pic(n, w, h, bg, lines, col, sizes, lh=1.25, top=None):
    im = Image.new("RGB", (w, h), bg); d = ImageDraw.Draw(im); ys = sum(z*lh for z in sizes); y = (h-ys)/2 if top is None else top
    for l, z in zip(lines, sizes): d.text((w/2, y+z*lh/2), l, font=F(z), fill=col, anchor="mm"); y += z*lh
    return im, d
def save(im, n): im.save(os.path.join(O, n))
def lined(im, d, w, h):
    for y in range(170, h-40, 86): d.line([(40, y), (w-40, y)], fill="#D8C79F", width=4)
save(pic("", 900, 130, "#1d1b1a", ["SCHOOL BUS"], "#E9A91C", [104])[0], "bus_sign.png"); save(pic("", 1300, 320, "#D9C7A2", ["SCHOOL"], "#4A2A20", [240])[0], "school_sign.png"); save(pic("", 920, 200, "#E8DDC2", ["NO KIDS"], "#A3201B", [150])[0], "noentry.png")
W, HH = 800, 1025
im = Image.new("RGB", (W, HH), "#F1E7CC"); d = ImageDraw.Draw(im); lined(im, d, W, HH); d.text((W/2, 380), "Do my", font=F(170), fill="#2B3E7A", anchor="mm"); d.text((W/2, 570), "homework.", font=F(140), fill="#2B3E7A", anchor="mm"); d.text((W-90, 840), "- Jax", font=F(100), fill="#2B3E7A", anchor="rm"); save(im, "note_jax.png")
im = Image.new("RGB", (W, HH), "#E2D0A2"); d = ImageDraw.Draw(im); lined(im, d, W, HH); r = random.Random(1)
for _ in range(60): x, y, q = r.uniform(0, W), r.uniform(0, HH), r.uniform(4, 26); d.ellipse([x-q, y-q, x+q, y+q], fill="#D9C592")
d.text((W-50, 75), "Sept 3, 2020", font=F(66), fill="#A3201B", anchor="rm")
for l, y, z in (("Take care", 235, 118), ("of Sam.", 350, 118), ("Love him", 520, 118), ("like I would.", 635, 118), ("Never tell him.", 830, 104)): d.text((W/2, y), l, font=F(z), fill="#3A2A22", anchor="mm")
save(im, "note_mom.png")
BG = "#33463C"
def board(n, lines, sizes):
    im = Image.new("RGB", (930, 885), BG); d = ImageDraw.Draw(im); y = (885-sum(v*1.22 for v in sizes))/2
    for a, v in zip(lines, sizes): d.text((465, y+v*.61), a, font=F(v), fill="#F0EEE2", anchor="mm"); y += v*1.22
    save(im, n)
board("rules.png", ["THE RULES", "1. Obey the note", "2. ? ? ?"], [165, 112, 112]); board("rule1.png", ["RULE 1", "Obey", "the note"], [220, 170, 170]); board("rule2.png", ["RULE 2", "Sub misses a day?", "Real one returns!"], [190, 104, 104])
im = Image.new("RGB", (800, 1000), "#F4EEDD"); d = ImageDraw.Draw(im); d.text((400, 80), "ATTENDANCE", font=F(100), fill="#2B2A28", anchor="mm"); r = random.Random(4)
for j, n in enumerate(["Sam", "Mia", "Leo", "Jax", "Zoe", "Ben"]):
    y = 215+j*130; d.line([(30, y+64), (770, y+64)], fill="#CFC6AE", width=4); d.text((50, y), n, font=F(80), fill="#2B2A28", anchor="lm")
    for i in range(6):
        x = 285+i*90; ok = n == "Sam" or r.random() > .3
        if n == "Jax": ok = i < 3
        d.line([(x-26, y), (x-6, y+24), (x+30, y-28)], fill="#3F8A4A", width=13) if ok else (d.line([(x-22, y-22), (x+22, y+22)], fill="#C8392B", width=13), d.line([(x-22, y+22), (x+22, y-22)], fill="#C8392B", width=13))
d.rounded_rectangle([18, 152, 782, 277], 20, outline="#E9A91C", width=12); save(im, "chart.png")
def clock(n, z, hands=None, nums=True):
    im = Image.new("RGB", (z, z), "#F4EEDD"); d = ImageDraw.Draw(im); k = z/2
    for i in range(12):
        a = math.radians(i*30-90)
        if nums: d.text((k+math.cos(a)*k*.76, k+math.sin(a)*k*.76), str(i or 12), font=F(int(z*.13)), fill="#1B1715", anchor="mm")
        else: d.line([(k+math.cos(a)*k*.7, k+math.sin(a)*k*.7), (k+math.cos(a)*k*.85, k+math.sin(a)*k*.85)], fill="#1B1715", width=z//40)
    for a, l, w in hands or []: a = math.radians(a-90); d.line([(k, k), (k+math.cos(a)*k*l, k+math.sin(a)*k*l)], fill="#1B1715", width=w)
    m = Image.new("L", (z, z), 0); ImageDraw.Draw(m).ellipse([0, 0, z-1, z-1], fill=255); im.putalpha(m); save(im, n)
clock("clockface.png", 900); clock("clock7.png", 300, [(210, .5, 18), (0, .75, 12)], False)
im = Image.new("RGB", (520, 680), "#2F4A6E"); d = ImageDraw.Draw(im); d.ellipse([110, 150, 410, 450], fill="#E9A91C"); d.polygon([(60, 560), (260, 250), (460, 560)], fill="#C8392B"); d.text((260, 620), "BLAST!", font=F(90), fill="#FFF", anchor="mm"); save(im, "poster1.png")
im = Image.new("RGB", (480, 600), "#E9D9B0"); d = ImageDraw.Draw(im); d.rectangle([90, 120, 390, 420], fill="#5B7A45"); d.ellipse([150, 200, 210, 280], fill="#222"); d.ellipse([270, 200, 330, 280], fill="#222"); d.arc([160, 240, 320, 380], 10, 170, fill="#222", width=16); d.text((240, 510), "ROAR", font=F(100), fill="#33422A", anchor="mm"); save(im, "poster2.png")
im = Image.new("RGB", (680, 520), "#B9C9CC"); d = ImageDraw.Draw(im); d.rectangle([0, 380, 680, 520], fill="#8D9B62")
def head(x, y, z, hair): d.rounded_rectangle([x-z, y-z, x+z, y+z], z//4, fill="#F3C68F"); d.rounded_rectangle([x-z*1.1, y-z*1.35, x+z*1.1, y-z*.35], z//2, fill=hair); d.ellipse([x-z*.4, y-z*.2, x-z*.18, y+z*.25], fill="#222"); d.ellipse([x+z*.18, y-z*.2, x+z*.4, y+z*.25], fill="#222"); d.arc([x-z*.4, y, x+z*.4, y+z*.7], 10, 170, fill="#222", width=8)
d.rectangle([150, 280, 330, 520], fill="#8E2420"); d.rectangle([390, 380, 520, 520], fill="#E9C51E"); head(240, 210, 80, "#5A3222"); head(455, 325, 58, "#F7E11C"); save(im, "photo.png")

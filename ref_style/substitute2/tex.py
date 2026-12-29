"""Hand-lettered pictures for part 2 (part 1's are made too)"""
import os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from substitute1.tex import F, pic, save, lined, Image, ImageDraw
W, H = 800, 1025
def old():
    im = Image.new("RGB", (W, H), "#DDBF72"); d = ImageDraw.Draw(im); r = random.Random(3)
    for _ in range(80): x, y, q = r.uniform(0, W), r.uniform(0, H), r.uniform(4, 34); d.ellipse([x-q, y-q, x+q, y+q], fill="#D3B262")
    d.line([(0, H/2), (W, H/2)], fill="#B8964A", width=8); return im, d
im, d = old()
for l, y in (("Watch the", 230), ("school until", 370), ("I get back.", 660)): d.text((W/2, y), l, font=F(132), fill="#3A2A22", anchor="mm")
save(im, "note_prin.png")
def crayon(im, x, y, l, z):                            # wobbly red crayon letters
    r = random.Random(l); d = ImageDraw.Draw(im); w = sum(F(z).getlength(c) for c in l); x -= w/2
    for c in l:
        for k in range(3): d.text((x+r.uniform(-5, 5), y+r.uniform(-9, 9)), c, font=F(z+r.randint(-8, 8)), fill=("#C92A1E", "#DB3B2C", "#B8241A")[k], anchor="lm")
        x += F(z).getlength(c)
for n in (1, 2):
    im, d = old(); [d.text((W/2, y), l, font=F(84), fill="#B8964A", anchor="mm") for l, y in (("Watch the school", 90), ("until I get back.", 180))]; d.line([(60, 90), (740, 96)], fill="#C92A1E", width=14); d.line([(60, 184), (740, 176)], fill="#C92A1E", width=14)
    crayon(im, W/2, 330, "Let EVERYONE", 98); crayon(im, W/2, 455, "go.", 130)
    if n == 2: crayon(im, W/2, 660, "Then take", 140); crayon(im, W/2, 800, "tomorrow off.", 118)
    save(im, "note_sam%d.png" % n)
g = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build", "faces", "p_grin.png")); save(g.crop((112, 244, 400, 428)), "grin.png")
save(pic("", 1240, 270, "#E8DDC2", ["CAFETERIA"], "#33566E", [190])[0], "cafeteria.png"); save(pic("", 1080, 248, "#2A1A12", ["PRINCIPAL"], "#E9C98A", [180])[0], "principal.png")
im = Image.new("RGBA", (1280, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = random.Random(5)
for j in range(4):
    for i in range(6):
        x, y = 60+i*205, 40+j*195
        for k in range(4): d.line([(x+k*36+r.uniform(-4, 4), y+r.uniform(-6, 6)), (x+k*36+r.uniform(-6, 6), y+145+r.uniform(-8, 8))], fill="#D8D2C4", width=11)
        d.line([(x-22, y+120), (x+138, y+24)], fill="#D8D2C4", width=11)
save(im, "tally.png")
im = Image.new("RGB", (950, 1016), "#F4EEDD"); d = ImageDraw.Draw(im); d.rectangle([0, 0, 950, 170], fill="#C8392B"); d.text((475, 88), "MOM CHART", font=F(125), fill="#FFFFFF", anchor="mm")
for j, (a, c) in enumerate((("MON", "Mom #2"), ("TUE", "both!"), ("WED", "both!"), ("THU", "both!"), ("FRI", "both!"))):
    y = 260+j*165; d.line([(30, y+82), (920, y+82)], fill="#CFC6AE", width=5)
    if j == 0: d.rounded_rectangle([20, y-74, 930, y+74], 24, fill="#F2CF5A")
    d.text((60, y), a, font=F(110), fill="#2B2A28", anchor="lm"); d.text((890, y), c, font=F(110), fill="#A3201B" if j == 0 else "#33566E", anchor="rm")
save(im, "monday.png")

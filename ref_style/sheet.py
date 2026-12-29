"""python3 sheet.py <story> <out.png> [first] [last]: contact sheet of the latest still of every shot"""
import glob, os, sys
from PIL import Image, ImageDraw
O = "build/%s/stills/" % sys.argv[1]; a, b = (sys.argv[3:5]+["000", "999"][len(sys.argv)-3:])[:2] if len(sys.argv) > 3 else ("000", "999"); D = {}
for f in sorted(glob.glob(O+"*.png"), key=os.path.getmtime):
    n = os.path.basename(f).split("_")[0]
    if a <= n <= b: D.setdefault(n, {})[os.path.basename(f)] = f
F = [(n, D[n][k]) for n in sorted(D) for k in sorted(D[n])]; W = 11; w, h = 180, 320; im = Image.new("RGB", (W*w, (len(F)+W-1)//W*(h+14)), "white"); d = ImageDraw.Draw(im)
for i, (n, f) in enumerate(F): im.paste(Image.open(f).convert("RGB").resize((w-3, h)), (i % W*w, i//W*(h+14)+13)); d.text((i % W*w+3, i//W*(h+14)+1), os.path.basename(f)[:-4], fill="black")
im.save(sys.argv[2])

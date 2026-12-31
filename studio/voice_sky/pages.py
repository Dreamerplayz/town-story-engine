# python3 pages.py : the pictures on the Narrator's book face (run once, before Blender)
import random
from PIL import Image,ImageDraw
TMP="/tmp/claude-0/s/579139748297/scratchpad/vs/"
def page(name,eye,side,mouth=None):
    p=TMP+"pg_%s_%d.png"%(name,side)
    im=Image.new("RGB",(700,1000),(255,240,206)); d=ImageDraw.Draw(im); rnd=random.Random(5+side)
    for y in range(90,930,44):
        x=70
        while x<610:
            w=rnd.randint(26,96); w=min(w,630-x)
            if w>12: d.rounded_rectangle((x,y,x+w,y+10),5,fill=(196,170,132))
            x+=w+18
    I=(34,18,52); cx=350+(-40 if side else 40); cy=430
    if eye=="open": d.ellipse((cx-120,cy-190,cx+120,cy+190),fill=I); d.ellipse((cx-10,cy-130,cx+70,cy-30),fill=(255,248,230)); d.ellipse((cx-70,cy+40,cx-30,cy+90),fill=(170,120,255))
    if eye=="angry": d.ellipse((cx-125,cy-150,cx+125,cy+170),fill=I); s=-1 if side else 1; d.polygon([(cx-190,cy-90-s*110-90),(cx+190,cy-90+s*110-90),(cx+190,cy-70+s*110),(cx-190,cy-70-s*110)][::1],fill=(255,240,206)); d.line((cx-150,cy-70+s*-90,cx+150,cy-70+s*90),fill=I,width=44); d.ellipse((cx-10,cy-10,cx+50,cy+60),fill=(255,248,230))
    if eye=="wide": d.ellipse((cx-150,cy-210,cx+150,cy+210),fill=I); d.ellipse((cx-112,cy-172,cx+112,cy+172),fill=(255,250,236)); d.ellipse((cx-38,cy-48,cx+38,cy+48),fill=I)
    if eye=="shut": d.arc((cx-130,cy-90,cx+130,cy+110),10,170,fill=I,width=36)
    im.save(p); return p
for e in ("open","angry","wide","shut"): page(e,e,0); page(e,e,1)

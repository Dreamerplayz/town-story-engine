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
# the list of towns the kid grabs, and the red stamp
from PIL import ImageFont
F="/home/user/cocajolaoffical/town-story-engine/assets/fonts/Montserrat-900.ttf"
TOWNS=["THE TALL ONE","THE COPY TOWN","THE SNOW GLOBE","VENDING MACHINE","PAPER TOWN","CLAY TOWN","PIXEL TOWN","COMIC TOWN"]
im=Image.new("RGB",(1000,1700),(255,240,206)); d=ImageDraw.Draw(im); I=(44,26,64); d.text((500,110),"TOWNS TO BEAT",font=ImageFont.truetype(F,92),fill=I,anchor="mm"); d.line((90,185,910,185),fill=I,width=8)
for i,t in enumerate(TOWNS): y=275+i*140; d.text((90,y),str(i+1)+".",font=ImageFont.truetype(F,50),fill=(150,110,80),anchor="lm"); d.text((170,y),t,font=ImageFont.truetype(F,50),fill=I,anchor="lm"); d.line((90,y+62,910,y+62),fill=(222,200,160),width=4)
d.text((90,1560),"9.",font=ImageFont.truetype(F,64),fill=(150,110,80),anchor="lm"); im0=im.copy(); e=ImageDraw.Draw(im0); r=random.Random(3); [e.ellipse((x-q,y-q*.8,x+q,y+q*.8),fill=I) for x,y,q in [(200+i*42+r.randint(-8,8),1560+r.randint(-14,14),r.randint(30,52)) for i in range(13)]]; im0.save(TMP+"list0.png"); d.text((90,1560),"9.",font=ImageFont.truetype(F,64),fill=(150,110,80),anchor="lm"); d.text((180,1560),"FROG KID",font=ImageFont.truetype(F,104),fill=(176,24,40),anchor="lm"); d.line((180,1630,740,1630),fill=(176,24,40),width=10); im.save(TMP+"list.png")

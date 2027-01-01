# the two sides of Grandpa's note (normal python, run first)
import random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S="/tmp/claude-0/s/579139748297/scratchpad/ns/"; F="/home/user/cocajolaoffical/town-story-engine/assets/fonts/Fredoka-var.ttf"; r=random.Random(4); W,H=1200,1600
import numpy as np
def paper(c=(250,238,206)):
    n=np.random.default_rng(3).normal(0,5,(H//4,W//4,1)); n=np.asarray(Image.fromarray(np.clip(n[...,0]+128,0,255).astype("uint8")).resize((W,H),3)).astype(float)-128; return Image.fromarray(np.clip(np.array(c)+n[...,None],0,255).astype("uint8"))
a=paper(); d=ImageDraw.Draw(a); [d.line((60,y,W-60,y),fill=(206,196,190),width=4) for y in range(300,1500,150)]
y=250
for w in ("Best day","of my life.","Thanks for","the legs."):      # wobbly: every letter is turned and moved a little
    x=120
    for ch in w:
        f=ImageFont.truetype(F,r.randint(168,186)); t=Image.new("RGBA",(260,300)); ImageDraw.Draw(t).text((50,20),ch,font=f,fill=(30,50,150),stroke_width=7,stroke_fill=(30,50,150)); t=t.rotate(r.uniform(-9,9),3); a.paste(t,(int(x)-50,int(y+r.uniform(-9,9))),t); x+=f.getlength(ch)*1.02+r.uniform(4,10)
    y+=250 if w!="of my life." else 300
d.ellipse((880,1330,900,1380),fill=(40,60,150)); d.ellipse((980,1330,1000,1380),fill=(40,60,150)); d.arc((860,1340,1020,1470),20,160,fill=(40,60,150),width=14); a.save(S+"note_a.png")
b=paper((246,230,194)); d=ImageDraw.Draw(b); f=ImageFont.truetype("/home/user/cocajolaoffical/town-story-engine/assets/fonts/Montserrat-800.ttf",62); g=ImageFont.truetype("/home/user/cocajolaoffical/town-story-engine/assets/fonts/Montserrat-900.ttf",50)
d.text((W/2,120),"THE TOWN WHERE NOBODY SLEEPS",font=g,fill=(120,60,70),anchor="mm"); d.line((150,175,W-150,175),fill=(120,60,70),width=6); y=240
for l in ("In this town, if you","fall asleep, you wake up","as someone else.","","The mailman takes a nap.","The dog delivers the mail.","The kid eats three","ice creams at once.","They sit on the swings.","The sun goes down."): d.text((130,y),l,font=f,fill=(50,36,60)); y+=104 if l else 50
b.save(S+"note_c.png")      # the same page without its last line, so the ending is not given away early
d.text((130,1390),"Grandpa does not wake up.",font=f,fill=(190,24,40)); b.save(S+"note_b.png")

for s in (0,1):      # pages of the book in the clouds: soft grey writing
    c=Image.new("RGB",(600,800),(244,240,255)); d=ImageDraw.Draw(c); r=random.Random(s)
    for y in range(90,740,54):
        x=60
        while x<500: w=r.randint(40,130); d.rounded_rectangle((x,y,min(540,x+w),y+20),10,fill=(120,112,170)); x+=w+24
    c.save(S+"page_%d.png"%s)

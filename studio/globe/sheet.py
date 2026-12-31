import sys,glob,os
from PIL import Image,ImageDraw
d,o,c=sys.argv[1],sys.argv[2],int(sys.argv[3]); f=sorted(glob.glob(d+"/[0-9]*.jpg")); w=2400//c; h=w*16//9; R=(len(f)+c-1)//c; s=Image.new("RGB",(w*c,h*R))
for i,x in enumerate(f): im=Image.open(x).resize((w,h)); ImageDraw.Draw(im).text((5,3),os.path.basename(x)[2:5],fill=(255,0,0),font_size=26); s.paste(im,(i%c*w,i//c*h))
s.save(o); print(len(f),s.size)

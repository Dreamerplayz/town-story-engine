# Grandpa's clothes: a wine-red knitted cardigan and tan trousers, recoloured so nobody else wears them. Run with normal python first.
import os,colorsys
import numpy as np
from PIL import Image
S="/tmp/claude-0/s/579139748297/scratchpad/"; os.makedirs(S+"ns",exist_ok=True)
def re(a,b,f):
    im=np.asarray(Image.open(S+"cast/"+a).convert("RGBA")).astype(float)/255; r,g,b_=[im[...,i] for i in range(3)]; o=f(im.copy(),r,g,b_); Image.fromarray((np.clip(o,0,1)*255).astype("uint8")).save(S+"ns/"+b)
def red(o,r,g,b):
    l=(r+g+b)/3; k=np.clip((g-r)*9,0,1)[...,None]; c=np.stack([l*1.25+.03,l*.30,l*.46],-1); o[...,:3]=o[...,:3]*(1-k)*np.array([.80,.72,.60])+c*k; return o
def tan(o,r,g,b): l=(r+g+b)/3; o[...,:3]=np.stack([l*1.9+.10,l*1.62+.08,l*1.25+.05],-1); return o
re("t112162679152016.png","grandshirt.png",red); re("t101030132438507.png","grandpants.png",tan)

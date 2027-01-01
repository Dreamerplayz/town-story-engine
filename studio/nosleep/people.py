# More townspeople: 13 new ones with their own hair and clothes (close shots) and 26 for the crowd far away. Run with normal python, after clothes.py.
import json,colorsys,random
import numpy as np
from PIL import Image
S="/tmp/claude-0/s/579139748297/scratchpad/"; C=S+"cast/"; I=json.load(open(S+"ns/cl.json")); r=random.Random(5)
def hsv(a):
    mx,mn=a.max(-1),a.min(-1); d=mx-mn; h=np.zeros_like(mx); m=d>1e-6; R,G,B=a[...,0],a[...,1],a[...,2]; i=m&(mx==R); h[i]=((G-B)[i]/d[i])%6; i=m&(mx==G)&(mx!=R); h[i]=(B-R)[i]/d[i]+2; i=m&(mx==B)&(mx!=R)&(mx!=G); h[i]=(R-G)[i]/d[i]+4; return h/6,np.where(mx>0,d/np.maximum(mx,1e-6),0),mx
def rgb(h,s,v): h=(h%1)*6; i=h.astype(int)%6; f=h-np.floor(h); p,q,t=v*(1-s),v*(1-s*f),v*(1-s*(1-f)); return np.stack([np.choose(i,(v,q,p,p,t,v)),np.choose(i,(t,v,v,q,p,p)),np.choose(i,(p,p,t,v,v,q))],-1)
def dye(src,out,hue=None,tint=None,k=1.0):       # hue: turn the colours; tint: colour the grey and white parts
    im=np.asarray(Image.open(src).convert("RGBA")).astype(float)/255; h,s,v=hsv(im[...,:3])
    if hue is not None: im[...,:3]=rgb(h+hue,s,v)
    if tint is not None: l=im[...,:3].mean(-1)[...,None]; im[...,:3]=np.clip((.12+l*.95*k),0,1)*np.array(tint)/255*1.1
    Image.fromarray((np.clip(im,0,1)*255).astype("uint8")).save(S+"ns/"+out); return S+"ns/"+out
SH=[(3,.60,None,1),(20,.55,None,1),(35,.33,None,1),(15,.42,None,1),(25,.35,None,1),(9,None,(90,190,180),1.3),(13,.52,None,1),(4,None,(250,140,70),2.2),(6,.28,None,1),(11,None,(150,160,110),1.5),(1,None,(150,110,230),3.2),(2,None,(255,214,120),1),(20,.25,None,1),
    (3,.25,None,1),(35,.55,None,1),(35,.75,None,1),(15,.62,None,1),(15,.80,None,1),(25,.60,None,1),(9,None,(240,120,90),1.3),(13,.25,None,1),(13,.75,None,1),(4,None,(110,200,240),2.2),(4,None,(240,130,190),2.2),(6,.5,None,1),(6,.8,None,1),(11,None,(240,190,130),1.7),(11,None,(200,90,90),1.6),(1,None,(70,170,120),3.2),(1,None,(230,80,80),3.2),(2,None,(140,220,200),1),(2,None,(240,160,200),1),(20,.8,None,1),(3,.45,None,1),(3,.8,None,1),(25,.85,None,1),(35,.15,None,1),(11,None,(120,120,190),1.6),(9,None,(160,130,220),1.3)]
PA=[12,18,26,27,14,10,21,29,31,32,33,34,5,30,0,28]; HA=["a12868076121","a12900492463","a153955895","a15561820724","a16054542539","a16055472380","a1772336109","a26658141","a319642066","a6187500468","a74692916709346","a85503193369415"]
OLD=["a163538941","a12868069637","a119537025570923","a16168990105","a16630147","a221175236","a233615431","a236398736","a262391075","a32278814","a95865053056811","a15913837"]
R={}; names=["Bob","Blondie","Sunhat","Sporty","Curly","Ginger","Coral","Sandy","Violet","Bangs","Scarlet","Spots","Phones"]
for i,(a,h,t,k) in enumerate(SH):
    n=names[i] if i<13 else "Far%d"%(i-13); sh=dye(C+I[a],"s%d.png"%i,h,t,k); p=C+I[PA[i%len(PA)]]
    if i>=8: p=dye(p,"p%d.png"%i,(i*.17)%1)
    if i<12: acc=[C+HA[i]+".npz"]
    elif i==12: acc=[C+"a32278814.npz",C+"a16558759480.npz"]
    else:      # far away people: the same kinds of hair in new colours
        src=C+(HA+OLD)[(i*5)%24]+".npz"; q=dict(np.load(src)); q["t"]=np.array(dye(str(q["t"]),"h%d.png"%i,(i*.29+.1)%1)); np.savez(S+"ns/h%d.npz"%i,**q); acc=[S+"ns/h%d.npz"%i]
    R[n]=dict(skin=("PALE","TAN","BROWN")[(i*2+i//3)%3],shirt=sh,pants=p,acc=acc)
dye(C+I[22],"mail.png",None,(96,140,220),1.1); json.dump(R,open(S+"ns/people.json","w")); print(len(R),"people")

# python3 finish.py <pictures folder> <timings.json> <out.mp4> <first> <last> <fps> : 1080x1920, glow, richer colours, captions
import cv2,json,re,sys,subprocess,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
D,TJ,OUT=sys.argv[1:4]; a,b,F=map(int,sys.argv[4:7]); cv2.setNumThreads(2); W,H=1080,1920; CY=1428; FT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../assets/fonts/Montserrat-900.ttf"); C=[]
for l in json.load(open(TJ))["lines"]:
    c=[]
    def fl():
        if c: C.append((c[0][1],c[-1][2]+.12," ".join(re.sub(r'[.,!?"]',"",w[0]).upper() for w in c))); c.clear()
    for w in l["words"]:
        if c and (len(c)>=3 or len(" ".join(x[0] for x in c)+" "+w[0])>18): fl()
        c.append(w)
        if re.search(r'[.,!?]"?$',w[0]): fl()
    fl()
cache={}
def cap(s):
    if s not in cache:
        f=ImageFont.truetype(FT,80); w=f.getlength(s)
        if w>980: f=ImageFont.truetype(FT,int(80*980/w)); w=f.getlength(s)
        o=Image.new("L",(W,200)); ImageDraw.Draw(o).text((W/2,100),s,font=f,fill=255,anchor="mm",stroke_width=11,stroke_fill=255); o2=Image.new("L",(W,200)); o2.paste(o,(4,6)); o=np.maximum(np.array(o),np.array(o2)); l=Image.new("L",(W,200)); ImageDraw.Draw(l).text((W/2,100),s,font=f,fill=255,anchor="mm"); cache[s]=(o[...,None]/255.,np.array(l)[...,None]/255.,w)
    return cache[s]
INK=np.array([34,14,8.]); BL=np.array([250,186,116.]); WH=np.array([255,250,246.]); X=np.arange(W); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); R=np.sqrt(((xx-W/2)/(W*.75))**2+((yy-H*.48)/(H*.68))**2); VIG=np.clip(1.03-.32*np.clip(R-.35,0,2)**1.6,.6,1.03)[...,None]; rng=np.random.default_rng(1); NZ=[rng.normal(0,.9,(H,W,1)).astype(np.float32) for _ in range(5)]
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r",str(F),"-i","-","-vf","format=yuv420p","-c:v","libx264","-threads","2","-preset","veryfast","-crf","18",OUT],stdin=subprocess.PIPE); miss=0; last=None
for k in range(a,b):
    f=cv2.imread(D+"/%05d.jpg"%k)
    if f is None: miss+=1; f=last
    last=f; big=f.shape[1]==W; f=f.astype(np.float32); h=np.clip(f-168,0,87)*(.5 if big else 1.5); h=cv2.resize(h,(144,256),interpolation=cv2.INTER_AREA); g=cv2.GaussianBlur(h,(0,0),2.5)*.10+cv2.GaussianBlur(h,(0,0),10)*.10
    f=f if big else cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4); f=f if big else cv2.addWeighted(f,1.75,cv2.GaussianBlur(f,(0,0),1.9),-.75,0); Y=(f@np.array([.11,.59,.3],np.float32))[...,None]; f=Y+(f-Y)*1.16; x=np.clip(f/255,0,1); f=255*(x*.62+(x*x*(3-2*x))*.38)*1.045; f=(f+cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR))*VIG+NZ[k%5]; T=k/F; s=""
    for i,(p,q,c) in enumerate(C):
        if p<=T<min(q,C[i+1][0] if i+1<len(C) else 1e9): s=c; break
    if s:
        o,l,w=cap(s); hf=w/2; m=W/2+np.sin(T*4.2)*hf*.8; g=np.clip(1-np.abs(X-m)/(hf*.7+40),0,1)[None,:,None]; z=np.clip(f[CY-100:CY+100],0,255); z=z*(1-o)+INK*o; f[CY-100:CY+100]=z*(1-l)+(BL+(WH-BL)*g)*l
    enc.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print(b-a,"pictures, missing",miss)

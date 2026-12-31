# python3 r.py <part> <parts> <timing.luau>: 60 pictures a second from the 3x slow recording (each picture mixes the neighbours = soft movement blur, never across a cut)
from look import *
import re,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
P,Q=int(sys.argv[1]),int(sys.argv[2]); cv2.setNumThreads(1)
t=open(sys.argv[3]).read(); C=[(float(a),float(b),c) for a,b,c in re.findall(r'from *= *([\d.]+), *to *= *([\d.]+), *text *= *"([^"]*)"',t)]
N=5580; LAST=ST+int(92.9*90); a,b=N*P//Q,N*(P+1)//Q; W,H=1080,1920; CY=1428; cache={}
def cap(s):
    if s not in cache:
        f=ImageFont.truetype("M.ttf",80); w=f.getlength(s)
        if w>980: f=ImageFont.truetype("M.ttf",int(80*980/w)); w=f.getlength(s)
        o=Image.new("L",(W,200)); ImageDraw.Draw(o).text((W/2,100),s,font=f,fill=255,anchor="mm",stroke_width=11,stroke_fill=255)
        o2=Image.new("L",(W,200)); o2.paste(o,(4,6)); o=np.maximum(np.array(o),np.array(o2))
        l=Image.new("L",(W,200)); ImageDraw.Draw(l).text((W/2,100),s,font=f,fill=255,anchor="mm")
        cache[s]=(o[...,None]/255.,np.array(l)[...,None]/255.,w)
    return cache[s]
D=np.array([34,14,8.]); BL=np.array([250,186,116.]); WH=np.array([255,250,246.]); X=np.arange(W)
F0=max(ST,int(ST+1.5*a)-2); src=subprocess.Popen(["ffmpeg","-v","error","-i","rec.mp4","-vf",f"trim=start_frame={F0}:end_frame={int(ST+1.5*b)+4},setpts=PTS-STARTPTS,format=bgr24,crop={CW}:{CH}:{X0}:{Y0}","-fps_mode","passthrough","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","60","-i","-","-vf","format=yuv420p","-c:v","libx264","-threads","1","-preset","veryfast","-crf","20",f"part{P}.mp4"],stdin=subprocess.PIPE)
buf={}; nx=F0; rng=np.random.default_rng(1); NZ=[rng.normal(0,.8,(H,W,1)).astype(np.float32) for _ in range(4)]; n=0
def get(m):
    global nx
    while nx<=m:
        raw=src.stdout.read(CW*CH*3); f=np.frombuffer(raw,np.uint8).reshape(CH,CW,3); i=shot(nx); buf[nx]=bloom(grade(clean(f,i),i),i); buf.pop(nx-6,None); nx+=1
    return buf[m]
for k in range(a,b):
    m2=min(ST*2+3*k,LAST*2); m=m2//2; ws=[(m,.5),(m+1,.5)] if m2%2 else [(m-1,.25),(m,.5),(m+1,.25)]; base=shot(m)
    ws=[(q,w) for q,w in ws if q>=F0 and shot(q)==base and q<=LAST]; tot=sum(w for _,w in ws); f=sum(get(q)*(w/tot) for q,w in ws)
    f=cv2.resize(f.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); f=cv2.addWeighted(f,1.8,cv2.GaussianBlur(f,(0,0),2.2),-.8,0)+NZ[k%4]; T=k/60; s=""
    for i,(x,y,c) in enumerate(C):
        if x<=T<min(y,C[i+1][0] if i+1<len(C) else 1e9): s=c; break
    if s:
        o,l,w=cap(s); half=w/2; mx=W/2+np.sin(T*4.2)*half*.8; g=np.clip(1-np.abs(X-mx)/(half*.7+40),0,1)[None,:,None]
        z=np.clip(f[CY-100:CY+100],0,255); z=z*(1-o)+D*o; z=z*(1-l)+(BL+(WH-BL)*g)*l; f[CY-100:CY+100]=z
    enc.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes()); n+=1
enc.stdin.close(); enc.wait(); print(P,b-a,n)

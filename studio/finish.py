# Turns the slow motion screen recording into the final picture: 3 times faster, cropped, sharpened, captions drawn on. Run in a folder with rec.mp4 (the recording) and
# M.ttf (assets/fonts/Montserrat-900.ttf). ST (first frame after the countdown), N (length x 30) and the crop box belong to the vending machine recording: measure them again.
# Run all parts at once (parts 0, 1, 2 of 3, about a minute), then join part*.mp4 and add final_audio.wav with ffmpeg.
# python3 r.py <part> <parts> <timing.luau>
import cv2,re,sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
P,Q=int(sys.argv[1]),int(sys.argv[2]); cv2.setNumThreads(1)
t=open(sys.argv[3]).read(); C=[(float(a),float(b),c) for a,b,c in re.findall(r'from *= *([\d.]+), *to *= *([\d.]+), *text *= *"([^"]*)"',t)]
N=2559; a,b=N*P//Q,N*(P+1)//Q; ST=309; W,H=1080,1920
ft=ImageFont.truetype("M.ttf",80); CY=1428
cache={}
def cap(s):
    if s not in cache:
        f=ft; w=f.getlength(s); 
        if w>980: f=ImageFont.truetype("M.ttf",int(80*980/w)); w=f.getlength(s)
        o=Image.new("L",(W,200)); ImageDraw.Draw(o).text((W/2,100),s,font=f,fill=255,anchor="mm",stroke_width=11,stroke_fill=255)
        o2=Image.new("L",(W,200)); o2.paste(o,(4,6)); o=np.maximum(np.array(o),np.array(o2))
        l=Image.new("L",(W,200)); ImageDraw.Draw(l).text((W/2,100),s,font=f,fill=255,anchor="mm")
        cache[s]=(o[...,None]/255.,np.array(l)[...,None]/255.,w)
    return cache[s]
D=np.array([34,14,8.]); BL=np.array([250,186,116.]); WH=np.array([255,250,246.]); X=np.arange(W)
src=subprocess.Popen(["ffmpeg","-v","error","-i","rec.mp4","-vf",f"trim=start_frame={ST+3*a}:end_frame={ST+3*b},setpts=PTS-STARTPTS,select='not(mod(n\\,3))',crop=412:732:40:16","-fps_mode","passthrough","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-vf","format=yuv420p","-c:v","libx264","-threads","1","-preset","veryfast","-crf","19",f"part{P}.mp4"],stdin=subprocess.PIPE)
n=0
for k in range(a,b):
    raw=src.stdout.read(412*732*3)
    if len(raw)<412*732*3: break
    f=cv2.resize(np.frombuffer(raw,np.uint8).reshape(732,412,3),(W,H),interpolation=cv2.INTER_CUBIC)
    f=cv2.addWeighted(f,1.8,cv2.GaussianBlur(f,(0,0),2.2),-.8,0); T=k/30; s=""
    for i,(x,y,c) in enumerate(C):
        if x<=T<min(y,C[i+1][0] if i+1<len(C) else 1e9): s=c; break
    if s:
        o,l,w=cap(s); half=w/2; m=W/2+np.sin(T*4.2)*half*.8; g=np.clip(1-np.abs(X-m)/(half*.7+40),0,1)[None,:,None]
        z=f[CY-100:CY+100].astype(float); z=z*(1-o)+D*o; z=z*(1-l)+(BL+(WH-BL)*g)*l; f[CY-100:CY+100]=z
    enc.stdin.write(f.tobytes()); n+=1
enc.stdin.close(); enc.wait(); print(P,b-a,n)

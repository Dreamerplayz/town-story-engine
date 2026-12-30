import cv2,json,numpy as np
ST=137; X0,Y0,CW,CH=78,21,412,732
d=np.load("m.npz"); D=d["D"]; st=json.load(open("shots.json"))
cap=cv2.VideoCapture("rec.mp4")
def fr(n): cap.set(1,int(n)); return cap.read()[1][Y0:Y0+CH,X0:X0+CW]
cut=[ST]
for t,k,o in st[1:]:
    p=int(ST+t*90); w=D[p-4:p+7]; cut.append(p-4+int(w.argmax()))
cut.append(10**6); print("cut offsets",[c-int(ST+t*90) for c,(t,k,o) in zip(cut,st)])
I=np.arange(256.)
def lut(a,b):           # which colour turned into which, per channel, by matching the sorted colours
    out=[]
    for c in range(3):
        q=np.linspace(0,1,400); x=np.quantile(a[...,c],q); y=np.quantile(b[...,c],q); ux,ix=np.unique(np.round(x),return_inverse=True); uy=np.bincount(ix,y)/np.bincount(ix)
        l=np.interp(I,np.r_[0,ux+.001,256] if ux[0]>0 else np.r_[ux,256],np.r_[uy[0]*0,uy,max(uy[-1],255 if uy[-1]>200 else uy[-1]*1.05)] if ux[0]>0 else np.r_[uy,max(uy[-1],255 if uy[-1]>200 else uy[-1]*1.05)])
        l=np.maximum.accumulate(cv2.GaussianBlur(np.pad(l,12,"edge")[None].astype(np.float32),(1,1),0)[0]); k=np.hanning(13); k/=k.sum(); l=np.convolve(l,k,"same")[12:-12]; out.append(np.maximum.accumulate(l))
    return np.stack(out,1)
def soft(a,b):          # small changes: only a gentle curve, so no odd colours
    q=np.linspace(.02,.98,300); out=[]
    for c in range(3):
        x=np.quantile(a[...,c],q)/255; y=np.quantile(b[...,c],q)/255; ok=(y<.98)&(x<.98); A=np.stack([x,x*x],1)[ok]; k=np.linalg.lstsq(A,y[ok],rcond=None)[0]; t=I/255; out.append(np.maximum.accumulate(np.clip(k[0]*t+k[1]*t*t,0,1))*255)
    return np.stack(out,1)
SOFT=set(range(51))
mixl=lambda l,w: I[:,None]*(1-w)+l*w
J=json.load(open("jumps.json")); find=lambda i,off: next((x,y) for s,x,y,a,b in J if s==i and x-a==off)
# shot: (jump, how bright it ends up: 0 = like the darker/earlier side, 1 = like after the jump)
W={(10,69):.25,(13,2):1,(15,114):.35,(17,128):0,(19,86):1,(21,113):0,(23,36):1,(26,53):1,(34,44):.35,(35,118):1,(36,121):0,(38,16):1,(40,231):0,(42,106):.3,(45,151):0,(48,3):1}
SHARP={48:7211}
SEG=[]; 
for (i,o),w in W.items():
    x,y=find(i,o)
    if i in SHARP: x=y=SHARP[i]
    A,B=fr(x-1),fr(y); f=soft if i in SOFT else lut; SEG.append((cut[i],x,mixl(f(A,B),w))); SEG.append((x,y,mixl(soft(fr((x+y)//2) if y>x else B,B),0) if y>x else None)); SEG.append((y,cut[i+1],mixl(f(B,A),1-w)))
x,y=find(34,44); NIGHT=mixl(soft(fr(y),fr(x-1)),.55)
extra={13:NIGHT,14:NIGHT,39:NIGHT,43:NIGHT,44:mixl(NIGHT,.6)}
TAB={}
def table(n):
    i=int(np.searchsorted(cut,n,"right"))-1
    l=None
    for a,b,q in SEG:
        if a<=n<b and q is not None: l=q
    if i in extra: l=extra[i] if l is None else np.stack([np.interp(l[:,c],I,extra[i][:,c]) for c in range(3)],1)
    return None if l is None else np.clip(l,0,255).astype(np.uint8)
def source(n):          # the wardrobe is in the way for a moment
    return cut[14]+11 if cut[14]<=n<cut[14]+11 else n
def fix(f,n):
    l=table(n); return f if l is None else cv2.LUT(f,l[None])

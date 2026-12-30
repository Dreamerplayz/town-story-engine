import cv2,numpy as np,re,subprocess
W,H=532,772
p=subprocess.Popen("ffmpeg -v error -i rec.mp4 -f rawvideo -pix_fmt bgr24 -".split(),stdout=subprocess.PIPE)
Y=[];D=[];B=[];acc=None;prev=None;n=0;mx=np.zeros((H,W))
while True:
    r=p.stdout.read(W*H*3)
    if len(r)<W*H*3: break
    f=np.frombuffer(r,np.uint8).reshape(H,W,3); g=f[:,:,1].astype(np.float32); s=f[::4,::4].astype(np.float32)
    if n%20==0: mx=np.maximum(mx,g)
    Y.append(g[40:730,100:460].mean()); B.append(f[60:720:6,100:460:6].reshape(-1,3).mean(0)); D.append(0 if prev is None else np.abs(s-prev).mean()); prev=s; n+=1
np.savez("m.npz",Y=Y,D=D,B=B); print(n); print("cols",[int(v) for v in np.where(mx.mean(0)>60)[0][[0,-1]]],"rows",[int(v) for v in np.where(mx[:,200:300].mean(1)>90)[0][[0,-1]]]); print(mx[380,60:90].astype(int),mx[380,470:500].astype(int)); print(mx[0:30,250].astype(int),mx[745:772,250].astype(int))

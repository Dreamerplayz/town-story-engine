import cv2,numpy as np,subprocess
W,H=656,774
p=subprocess.Popen("ffmpeg -v error -i rec.mp4 -f rawvideo -pix_fmt bgr24 -".split(),stdout=subprocess.PIPE)
D=[];B=[];prev=None;n=0;mx=np.zeros((H,W));C=[]
while True:
    r=p.stdout.read(W*H*3)
    if len(r)<W*H*3: break
    f=np.frombuffer(r,np.uint8).reshape(H,W,3); s=f[24:750:4,130:540:4].astype(np.float32)
    if n%30==0: mx=np.maximum(mx,f[:,:,1])
    B.append(s.reshape(-1,3).mean(0)); D.append(0 if prev is None else np.abs(s-prev).mean()); prev=s
    C.append(f[100:160,300:360].copy() if n%10==0 else None); n+=1
np.savez("m.npz",D=D,B=B); np.save("cur.npy",np.array([c for c in C if c is not None])); print(n)
print("cols",mx[380,120:180].astype(int).tolist(),mx[380,540:580].astype(int).tolist()); print("rows",mx[0:34,300].astype(int).tolist(),mx[740:774,300].astype(int).tolist())
D=np.array(D); z=D<.03; print([ (int(a)) for a in np.where((~z[1:])&z[:-1])[0] if 1150<a<1500][:30]); print("still share",z[1500:9500].mean())

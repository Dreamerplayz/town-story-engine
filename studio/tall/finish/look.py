import cv2,json,numpy as np
q=json.load(open("cut.json")); ST=q["ST"]; cut=q["cut"]; st=json.load(open("shots.json")); X0,Y0,CW,CH=157,21,412,732
C=np.load("cur.npy").astype(int); K=C[126:760]           # the corner with the mouse arrow, all through the story
lo=np.percentile(K,12,axis=0).min(2); white=(lo>200).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(white)
k=1+int(np.argmax(s[1:,4])); arrow=np.zeros((774,656),np.uint8); arrow[100:160,300:360]=(l==k)*255; core=arrow[Y0:Y0+CH,X0:X0+CW]>0; hole=cv2.dilate(np.maximum(arrow,np.roll(arrow,(4,3),(0,1))),np.ones((15,15),np.uint8))[Y0:Y0+CH,X0:X0+CW]; ys,xs=np.where(hole); box=(slice(ys.min()-14,ys.max()+15),slice(xs.min()-14,xs.max()+15))
SKY={2,11,12,13,14,18,24,25,26,27,28,29,30,31,32,33,34,35,48,49}; NB=np.array([112,30,12],np.float32)
yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32); R=np.sqrt(((xx-CW/2)/(CW*.72))**2+((yy-CH*.47)/(CH*.66))**2); VIG=np.clip(1.08-.55*np.clip(R-.25,0,2)**1.5,.4,1.08)[...,None]
try: MT=np.load("matte.npz"); K1=np.clip(MT["k"],0,1.02); K1[K1>.985]=1; C1=np.where(K1==1,0,MT["c"]); PH=cv2.dilate((K1<.45).astype(np.uint8),np.ones((2,2),np.uint8))
except FileNotFoundError: MT=None
def erase(p):
    g=np.clip((p-C1[...,None])/np.maximum(K1,.4)[...,None],0,255).astype(np.uint8); n=cv2.inpaint(g,PH,2,cv2.INPAINT_TELEA).astype(np.float32); o=cv2.inpaint(np.clip(p,0,255).astype(np.uint8),hole[box],4,cv2.INPAINT_TELEA).astype(np.float32)
    d=cv2.dilate(cv2.GaussianBlur(np.abs(n-o).max(2),(0,0),1.),np.ones((3,3),np.uint8)); a=np.clip((d-24)/24,0,1)[...,None]; return n*a+o*(1-a)      # shapes: the exact way; plain sky and walls: smooth fill
def shot(n): return max(0,int(np.searchsorted(cut,n,"right"))-1)
def clean(f,i):
    if f[core].min(1).mean()>205: g=f[box].astype(np.float32); f=f.copy(); f[box]=erase(g)
    f=f.astype(np.float32); b,g,r=f[...,0],f[...,1],f[...,2]
    if i in SKY:
        m=((b-r>30)&(g-r>10)&(b>168)&(b-g>6)).astype(np.uint8); m[int(CH*(.95 if i in (28,30) else .72)):]=0; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
        n,l,s,_=cv2.connectedComponentsWithStats(m); m=np.isin(l,[k for k in range(1,n) if s[k,4]>140]).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(cv2.dilate(m,np.ones((2,2),np.uint8)).astype(np.float32),(0,0),.7)[...,None]; f=f*(1-a)+NB*a
    return f
def grade(f,i):
    k,o=st[i][1],st[i][2]; Y=(f@np.array([.11,.59,.3],np.float32))[...,None]
    if k=="dawn": f=(Y+(f-Y)*.94); f=255*(np.clip(f/255,0,1)**1.12)*np.array([.97,.98,1.],np.float32); v=.35+.65*VIG
    else:
        s=np.clip((f[...,0:1]-f[...,2:3]-40)/60,0,1)*.38+.12; f=Y+(f-Y)*(1-s); x=np.clip(f/255,0,1)
        room=o=="ROOM"; warm=k=="past" and room
        x=x**(1.32 if room else 1.22)*(.8 if room else .92); x=x/(1+.16*x)
        t=np.array([.80,.92,1.06] if warm else [1.12,.93,.86] if k=="night" else [1.12,.95,.95],np.float32); f=255*x*t+np.array([9,4,2],np.float32); v=VIG
        hot=np.clip((Y-226)/29,0,1); f=f*(1+.16*hot)
    return f*v
def bloom(f,i,s=1.):
    h=np.clip(f-150,0,105)*1.4; h=cv2.resize(h,(CW//4,CH//4),interpolation=cv2.INTER_AREA); h=cv2.GaussianBlur(h,(0,0),2.2)*.16+cv2.GaussianBlur(h,(0,0),8)*.14; return f+cv2.resize(h,(f.shape[1],f.shape[0]),interpolation=cv2.INTER_LINEAR)*s

# learns the mouse arrow exactly (how much picture shines through each dot, k, and what it adds, c) from moments where the picture behind it is plain
from look import *
c=cv2.VideoCapture("rec.mp4"); H=hole[box].astype(bool); F=[];G=[]
q=cut+[10700]; A,B=int(sys.argv[1]) if (sys:=__import__("sys")).argv[1:] else 0,65
for i in range(65):
    c.set(1,q[i]+4)
    for n in range(q[i]+4,min(q[i+1]-3,q[i]+160)):
        if not c.grab(): break
        if (n-q[i])%8: continue
        f=c.retrieve()[1][Y0:Y0+CH,X0:X0+CW][box]
        if f[core[box]].min(1).mean()<205: continue
        r=f[~H].astype(float); w=np.c_[np.ones((~H).sum()),*[a[~H] for a in np.mgrid[0:H.shape[0],0:H.shape[1]]]]; s=np.linalg.lstsq(w,r,rcond=None)[0]
        if np.abs(w@s-r).max()>14: continue
        yx=np.dstack([np.ones(H.shape),*np.mgrid[0:H.shape[0],0:H.shape[1]]]); F.append(f.astype(float)); G.append(yx@s)
F=np.array(F); G=np.array(G); print("plain moments",len(F), "from dark",G.mean((1,2,3)).min().round(),"to light",G.mean((1,2,3)).max().round())
g=G.transpose(0,3,1,2).reshape(-1,*H.shape); f=F.transpose(0,3,1,2).reshape(-1,*H.shape); gm,fm=g.mean(0),f.mean(0); k=((g-gm)*(f-fm)).sum(0)/((g-gm)**2).sum(0); cc=fm-k*gm
np.savez("matte.npz",k=k,c=cc); print("dots",(k<.97).sum(),"must be painted",(k<.4).sum())

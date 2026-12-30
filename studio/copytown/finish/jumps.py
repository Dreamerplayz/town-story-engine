import numpy as np,json,subprocess,cv2
d=np.load("m.npz"); B=d["B"]; Y=d["Y"]; st=json.load(open("shots.json")); ST=137; out=[]
for i,(t,k,o) in enumerate(st):
    e=st[i+1][0] if i+1<len(st) else 82.45
    a,b=int(ST+t*90)+1,int(ST+e*90)-1; j=np.abs(np.diff(B[a:b],axis=0)).max(1)
    big=[a+int(x)+1 for x in np.where(j>2.2)[0]]
    g=[]
    for x in big:
        if g and x-g[-1][1]<=9: g[-1][1]=x
        else: g.append([x,x])
    for x,y in g: out.append((i,x,y,a,b)); print(i,k,o,"frames",x-a,"to",y-a,"of",b-a,[int(v) for v in B[x-1]],[int(v) for v in B[y]])
json.dump(out,open("jumps.json","w")); ims=[]
cap=cv2.VideoCapture("rec.mp4")
def fr(n): cap.set(1,n); return cap.read()[1][21:753,78:490]
for i,x,y,a,b in out: 
    im=np.hstack([cv2.resize(fr(x-1),(118,210)),cv2.resize(fr(y),(118,210))]); cv2.putText(im,str(i),(3,20),0,.7,(0,0,255),2); ims.append(im)
while len(ims)%8: ims.append(ims[0]*0)
cv2.imwrite("j.png",np.vstack([np.hstack(ims[r:r+8]) for r in range(0,len(ims),8)]))

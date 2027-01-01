# python3 cut.py <pictures folder> <timings.json> <out folder>: lines the drawn scenes up with the real voice (30 a second). Says which scenes need more pictures.
import json,sys,os
F,TJ,O=sys.argv[1:4]; D=json.load(open(TJ)); S=json.load(open(F+"/shots.json")); L=D["lines"]; assert len(L)==len(S["lines"]),"the voice has %d lines, the script %d"%(len(L),len(S["lines"]))
st=[0]+[l["start"] for l in L[1:]]+[D["duration"]]; B=[st[i]+a*(st[i+1]-st[i]) for i,a in S["shots"]]+[D["duration"]]; N=int(D["duration"]*30); os.makedirs(O,exist_ok=True); short={}; j=0
for n in range(N):
    while j+1<len(S["shots"]) and B[j+1]<=n/30+1e-6: j+=1; 
    k=n-int(-(-B[j]*30//1)); k=max(0,k); p=f"{F}/{j:03d}/{k:04d}.jpg"; q=f"{O}/{n:05d}.jpg"
    if not os.path.exists(p): short[j]=max(short.get(j,0),k+1); continue
    if os.path.lexists(q): os.remove(q)
    os.symlink(os.path.abspath(p),q)
print(N,"pictures; scenes that need more:",short or "none"); print("scene lengths:",[round(B[i+1]-B[i],2) for i in range(len(B)-1)])

import json,re,numpy as np,soundfile as sf,subprocess,difflib
subprocess.run("ffmpeg -v error -y -i adam.mp3 -ac 1 -ar 44100 a.wav",shell=True,check=True)
x,sr=sf.read("a.wav"); W=json.load(open("words.json"))
lines=[l.strip() for l in open("/home/user/cocajolaoffical/town-story-engine/studio/vending/lines.txt") if l.strip()]
n=lambda w:re.sub(r"[^a-z']","",w.lower())
sc=[(i,w) for i,l in enumerate(lines) for w in l.split()]
A=[n(w) for _,w in sc]; B=[n(w[0]) for w in W]; T=[None]*len(A)
for op,a,b,c,d in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
    if op=="equal":
        for k in range(b-a): T[a+k]=W[c+k][1]
    elif op=="replace":
        for k in range(b-a): T[a+k]=W[min(c+k*(d-c)//(b-a),d-1)][1]
print("unmatched",[sc[i] for i,t in enumerate(T) if t is None])
h=int(.01*sr); r=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); q=r<10**(-38/20)
sil=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if (j-i)>=11: sil.append((i*.01,j*.01))
        i=j
    else: i+=1
first={}; 
for k,(i,_) in enumerate(sc): first.setdefault(i,k)
bnd={}         # line -> silence before it: the one nearest to its first word
for i,k in first.items():
    if i==0: continue
    lo,hi=T[k-1],T[k]+.25; c=[s for s in sil if s[0]>lo-.05 and s[1]<hi+.15]
    if c: bnd[max(c,key=lambda s:s[1]-s[0])]=i
    else: print("no pause before line",i+1)
LONG={26:.42,34:.32,13:.3,17:.3,42:.45,29:.3}
G=float(__import__("sys").argv[1]); I=float(__import__("sys").argv[2]); SP=float(__import__("sys").argv[3])
keep=[]; pos=0; mp=[]          # mp: (old time, new time) breakpoints
out=[]; tlen=0
def add(a,b):
    global tlen
    s=x[int(a*sr):int(b*sr)].copy(); f=int(.006*sr)
    if len(s)>2*f: s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    mp.append((a,b,tlen)); out.append(s); tlen+=len(s)/sr
cur=max(0,sil[0][1]-.05) if sil and sil[0][0]<.02 else 0
for s in sil:
    if s[0]<=cur+.05: continue
    if s[1]>len(x)/sr-.05: add(cur,s[0]+.12); cur=None; break
    want=LONG.get(bnd[s]+1,G) if s in bnd else I
    d=s[1]-s[0]
    if d<=want: continue
    add(cur,s[0]+want*.45); cur=s[1]-want*.55
if cur is not None: add(cur,len(x)/sr)
y=np.concatenate(out); sf.write("tight.wav",y,sr)
def m(t):
    for a,b,o in mp:
        if t<a: return o/SP
        if t<=b: return (o+t-a)/SP
    return tlen/SP
sm=[(m(a),m(b)) for a,b in sil]
L=[]
for i,l in enumerate(lines):
    ks=[k for k,(j,_) in enumerate(sc) if j==i]; st=[m(T[k]) for k in ks]
    pb=[s for s,j in bnd.items() if j==i]; pn=[s for s,j in bnd.items() if j==i+1]
    start=m(pb[0][1])  if pb else 0; end=m(pn[0][0]) if pn else m(sil[-1][0])
    st[0]=start
    for k in range(1,len(st)): st[k]=max(st[k],st[k-1]+.05)
    ws=[]
    for k,t in enumerate(st):
        e=st[k+1] if k+1<len(st) else end
        for a,b in sm:
            if t+.05<a<e and b<=e+.08: e=a
        ws.append([sc[ks[k]][1],round(t,3),round(max(e,t+.08),3)])
    L.append(dict(start=round(start,3),end=round(end,3),text=l,words=ws))
json.dump(dict(duration=round(tlen/SP,3),lines=L),open("timings.json","w"),indent=0)
print("tight %.1f -> %.1f s"%(tlen,tlen/SP)); bad=[l["text"] for l in L if l["end"]-l["start"]<.4]; print("odd:",bad)

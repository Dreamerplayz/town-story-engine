# when each scene starts in the real voice. A scene that starts inside a line starts on the spoken word that belongs there (best: right after a full stop or comma).
import re
def starts(D,S):
    L=D["lines"]; assert len(L)==len(S["lines"]),"the voice has %d lines, the script %d"%(len(L),len(S["lines"]))
    st=[0]+[l["start"] for l in L[1:]]+[D["duration"]]; B=[]
    for i,a in S["shots"]:
        w=S["lines"][i].split(); W=L[i]["words"]; g=.155; G=[]
        for x in w: G.append(g); g+=.0416*(len(x)+1)+.396*len(re.findall(r"[.,!?]+",x))
        if a and len(W)==len(w): k=min(range(1,len(w)),key=lambda k:abs(G[k]/g-a)-.12*(w[k-1][-1] in '.,!?"')); B.append(max(st[i]+.1,W[k][1]-.05 if isinstance(W[k],(list,tuple)) else W[k]["start"]-.05))
        else:
            if a: print("line",i+1,"has",len(W),"spoken words for",len(w),"- using the guess")
            B.append(st[i]+a*(st[i+1]-st[i]))
    return st,B+[D["duration"]]

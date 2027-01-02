# words with their times -> which mouth at which time (same mouths and rhythm as the reference)
import re
SND=[("oo|ou|ow|oa|o|u|w","O"),("ee|ea|ie|ei|ey|e|i|y","E"),("ai|ay|au|a","A"),("m|b|p","M"),("th|sh|ch|f|v|s|z|c|t|d|n|l|r|k|g|j|q|x|h","B")]; PAT=re.compile("|".join("(%s)"%p for p,_ in SND))
def shapes(w):
    o=[SND[m.lastindex-1][1] for m in PAT.finditer(w.lower())]
    k=[c for i,c in enumerate(o) if c not in "B" or len(o)<2 or i==0]; k=k or o      # the vowels are what you see; lips close on m b p
    return [c for i,c in enumerate(k) if i==0 or k[i-1]!=c] or ["B"]
def mouths(words,end="S",hold=.09,rest="M"):      # words: (word, start, end) in seconds -> [(time, mouth)]
    o=[]
    for i,(w,a,b) in enumerate(words):
        L=shapes(w); n=max(1,min(len(L),int((b-a)/hold))); L=[L[round(j*(len(L)-1)/max(1,n-1))] for j in range(n)] if n>1 else [next((c for c in L if c in "AOE"),L[0])]
        o+=[(a+(b-a)*j/n,c) for j,c in enumerate(L)]; nx=words[i+1][1] if i+1<len(words) else None
        if nx is None: o.append((b,end))
        elif nx-b>.14: o.append((b+.03,rest))      # a breath = mouth closed
    p=[]
    for a,c in o:
        if p and p[-1][1]==c: c={"A":"B","E":"B","O":"A","B":"E"}.get(c,c)      # never frozen on one mouth while talking
        p.append((a,c))
    return p

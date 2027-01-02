# talking test: mouths follow the words, eyes change on their own. blender -b -P talk.py -- <folder> <width> <samples> <first> <step> [pictures|check] ; words in <folder>/../talk/words.json
import json; HDT=__file__.rsplit("/",1)[0]; src=open(HDT+"/move.py").read(); i_=src.index("SH=[(s1"); j_=src.index("N=sum(n for"); __file__=HDT+"/move.py"; exec(src[:i_])
import sys; sys.path.insert(0,HDT); sys.dont_write_bytecode=True; from mouths import mouths
WD_=json.load(open(OUT.rsplit("/",1)[0]+"/talk/words.json")); LEAD=.25; W1=[(w,a+LEAD,b+LEAD) for w,a,b in WD_["leo"]]; W2=[(w,a+.55,b+.55) for w,a,b in WD_["ben"]]; M1=mouths(W1,"D"); M2=mouths(W2,"S")
CH_=paint("5a3018",.5); [decal(oval(x,z,a,b),CH_,BEN.neck,3) for x,z,a,b in ((.12,.1,.07,.045),(.2,.13,.04,.03),(-.1,.085,.04,.03),(.33,.26,.035,.03))]
def last(L,t,d): r=d; [r:=m for a,m in L if a<=t+1e-6]; return r
def speak(s,keys,t,eyes,m,words,rest,blinks,seed):      # body like act(), a small nod on every word, mouth by the words
    act(s,keys,t,[(0,"smile")],(),seed); n=sum(2.2*math.exp(-((t-a-.07)/.07)**2) for w,a,b in words); s.neck.rotation_euler[0]+=rad(n*.9); s.say(last(eyes,t,"smile"),last(m,t,rest),any(b<=t<b+.1 for b in blinks))
def at(W,k): return W[k][1]
def t1(t,L):
    speak(LEO,[(0,dict(p=LP,yaw=12,a=(20,10),b=(20,10),h=(0,6,0))),(at(W1,0),dict(b=(96,8,10),h=(-3,8,3)),.3),(at(W1,4),dict(b=(40,18,0),h=(4,16,-7)),.35),(at(W1,9),dict(a=(70,22,0),b=(70,22,0),h=(-3,4,4)),.35)],t,[(0,"smile"),(at(W1,4),"smug"),(at(W1,7),"smile"),(at(W1,9),"tired")],M1,W1,"M",(at(W1,2),at(W1,7)+.05),1)
    act(BEN,[(0,dict(p=BP,a=(8,8),b=(8,8)))],t,[(0,"flat")],(),2); bg(t,[("x4",5.0,10.15,-1.9,"happy")]); cams(t,(-.9,2.7,4.25),(-.75,3.3,4.3),L,(-1.35,8.1,4.1),(-1.45,8.1,4.15),38,f=2.4,focus=(-1.8,7.7,4.2)); BN.hide_render=False
def t2(t,L):
    speak(BEN,[(0,dict(p=BP,yaw=-4,a=(10,9),b=(10,9),h=(2,26,0))),(.25,dict(h=(0,-4,0)),.3),(at(W2,0),dict(a=(80,10,-8),h=(-3,-10,5)),.3),(W2[-1][2],dict(a=(10,9),h=(3,8,-6)),.35)],t,[(0,"smile"),(at(W2,0),"smug"),(at(W2,2),"smile"),(W2[-1][2]+.1,"joy")],M2,W2,"M",(.3,),2)
    act(LEO,[(0,dict(p=LP,yaw=20,a=(8,8),b=(8,8),h=(0,26,0)))],t,[(0,"flat")],(.9,),1); bg(t,[("x1",-5.4,10.15,1.9,"happy")]); cams(t,(.5,2.9,4.2),(.45,3.4,4.3),L,(1.45,8.2,4.05),(1.5,8.2,4.1),38,f=2.4,focus=(1.7,7.8,4.2)); BN.hide_render=False
BN=E()
SH=[(t1,round((W1[-1][2]+.35)*24)),(t2,round((W2[-1][2]+.75)*24))]; exec(src[j_:])

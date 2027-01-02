# pictures of a place with the boys. blender -b -P rtest.py -- <out folder> <width> <samples> <place> <code for views/people>
import sys; HD0=__file__.rsplit("/",1)[0]; exec(open(HD0+"/guys.py").read().split("SET=A[3]")[0].replace("__file__",'(HD0+"/guys.py")')); s_=open(HD0+"/street.py").read(); exec(s_[:s_.index("# ---- ground")])
for f_ in ("kitchen","rooms","big"): os.path.exists(HD0+"/%s.py"%f_) and exec(open(HD0+"/%s.py"%f_).read())
os.makedirs(A[0],exist_ok=True); N_=A[3]
def boys(a=(-1.6,2.0,0),b=(1.8,2.2,0),ya=4,yb=-8,ea="smile",ma="A",eb="joy",mb="S",aa=((40,14,0),(95,8,-12)),ab=((20,12,0),(150,-12,0))):
    L_=[Toy(g[0],g[1],g[2],sleeve=g[3],mood=g[4],hair=g[5],extra=g[6],frk=g[7]) for g in (G2[0],G2[5])]; L_[0].pose(a,ya,arms=aa,head=(0,8,-4),k=.86); L_[1].pose(b,yb,arms=ab,head=(-2,-14,5),k=.86); L_[0].say(ea,ma); L_[1].say(eb,mb); return L_
def go(views):
    for i,v in enumerate(views): cam(v[0],v[1],v[2],v[3] if len(v)>3 else 6,(0,2,4)); shoot("%s/%s%d.jpg"%(A[0],N_,i)); print("PIC",N_,i,flush=True)
exec(A[4])

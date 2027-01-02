# one picture of the kitchen with the boys. blender -b -P ktest.py -- <out folder> <width> <samples> <views>
import sys; HD0=__file__.rsplit("/",1)[0]; exec(open(HD0+"/guys.py").read().split("SET=A[3]")[0].replace("__file__",'(HD0+"/guys.py")')); s_=open(HD0+"/street.py").read(); exec(s_[:s_.index("# ---- ground")]); exec(open(HD0+"/kitchen.py").read()); os.makedirs(A[0],exist_ok=True)
kitchen(); island(); bowl(); weld(); klight(); L_=[Toy(g[0],g[1],g[2],sleeve=g[3],mood=g[4],hair=g[5],extra=g[6],frk=g[7]) for g in (G2[0],G2[5])]
L_[0].pose((-1.5,2.0,0),4,arms=((40,14,0),(95,8,-12)),head=(4,10,-4),k=.86); L_[1].pose((1.9,2.2,0),-8,arms=((20,12,0),(150,-12,0)),head=(-2,-18,5),k=.86); L_[0].say("smile","A"); L_[1].say("joy","S")
VW=[((-.4,-9.6,5.0),(0,2.2,3.9),30),((-5.6,-5.2,4.6),(.9,3.4,4.0),27),((1.2,-3.6,4.3),(1.3,3,4.1),34)]
for i in A[3]: v=VW[int(i)]; cam(v[0],v[1],v[2],6 if i!="2" else 3,(0,2,4)); shoot("%s/k%s.jpg"%(A[0],i)); print("PIC",i,flush=True)

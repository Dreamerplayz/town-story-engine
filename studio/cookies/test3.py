import sys; HD0=__file__.rsplit("/",1)[0]; exec(open(HD0+"/toy.py").read()); exec(open(HD0+"/places.py").read()); A=sys.argv[sys.argv.index("--")+1:]; setup(int(A[1]),int(A[2])); P=protos(); R=random.Random(8)
rb((0,120,-.5),(700,500,1),M("8ed46c",.8,0),.01); rb((0,-4,.02),(260,11,.1),M("6a7482",.7,0),.03); [rb((x*5,-4,.09),(2.4,.24,.03),"fff3c4",.01) for x in range(-20,21)]; rb((0,5.3,.16),(260,7.6,.36),"ecdcc4",.1); rb((0,1.6,.2),(260,.4,.46),"d3bfa2",.08)
rb((0,-13,.16),(260,7,.36),"ecdcc4",.1); [rb((-1.9+i*1.3-10,-4,.1),(.75,9.5,.04),"fffaf0",.01) for i in range(5)]
house((0,9,0),15,11.5,"ffe9c2","b9713a",win=3,floors=1,shop="COOKIE SHOP",aw=PK); house((-17,9,0),13,13,"f2a19a","fff1dc",win=3,floors=2,shop="TOYS",aw=TE); house((16.5,9,0),14,15,"9fd3e6","fff1dc",win=3,floors=2,shop="BOOKS",aw="f4bf4f"); house((32,9,0),13,12,"b9dd8e","6ba04f",win=3,floors=2,shop="FLOWERS",aw="c58be0"); house((-32.5,9,0),14,16,"f4bf4f","fff1dc",win=3,floors=2,shop="PIZZA",aw="e2574c")
cookie(None,(0,8.2,14.6),(90,0,0),2.2,seed=3); cyl((0,8.8,12),.3,1.4,"b9713a")
C=("f6c5a5","a9d6e8","f7dd94","c9e3a0","e8b4cf","f4ead6","f0a58c","b8c4ee"); F=("c65b4a","4d7fa8","7a5a9a","3f8f7a","b06a3a")
for row,(y,h0) in enumerate(((34,8),(52,9),(72,10),(95,12),(122,14))):
    for i in range(-9-row,10+row):
        x=i*13.5+(row%2)*6+R.uniform(-1.5,1.5); w=R.uniform(8,10.5)
        if R.random()<.84: house((x,y+R.uniform(-2,2),0),w,h0+R.uniform(-2,4)+(R.random()<.3)*9*(row>1),R.choice(C),"fff6e6",R.uniform(-4,4),8,R.choice(F) if R.random()<.7 else None,2,2 if row<2 else 3)
        if R.random()<.75: tree((x+6.8,y-4,0),R.uniform(.9,1.5),R.choice((0,0,1,1,2)))
for i in range(60): a=R.uniform(-200,200); ball((a,230+R.uniform(0,90),-30),R.uniform(40,75),M(("86cf74","74c46a","9adb84")[i%3],.9,0),(1.3,1,1),n=40)
for x,c in ((-24.8,0),(-8.9,2),(8.5,1),(24.2,0),(39.5,2)): tree((x,4.3,.3),1.45,c)
for x in (-13,13,-29,29): lamp((x,2.6,.3))
car((11,-2,0),"4fb3a5",180); car((-17,-6.2,0),"f4bf4f",0); car((26,-6,0),"ef7d72",0); car((-31,-2,0),"8f7bd0",180)
for i,(x,y,z,s) in enumerate(((-60,210,74,7),(-22,240,92,8),(30,220,80,9),(75,240,96,8),(-105,240,92,9),(118,220,76,7))): melt([((a*1.1,0,.35*sin(a*2)*0+b),r) for a,b,r in ((-1.5,0,.6),(-.7,.35,.85),(.3,.45,1),(1.2,.1,.75),(0,-.1,.9))],M("ffffff",.9,0,.35),E((x,y,z),None,s=s),.09,5)
Frog("happy").pose((0,-1.6,.1),6,arms=((150,-8),(150,-8)),up=.35,legs=(18,-14),k=.86); e=cookie(None,(0,-1.7,6.0),(82,4,0),1.0,seed=5)
W=[("brown","ef7d72","3d4f73","joy",H_curl("3a2722"),(-4.6,1.0),-24,0),("tan","8fb7e8","5a4a3f","happy",H_bun("7a4428"),(4.5,.6),28,1),("pale","b48be0","44405e","happy",H_long("e39a4c"),(-7.8,3.9),-20,0),("deep","f4bf4f","6b4a3a","shock",H_tails("2a2024"),(7.6,3.6),30,0),("peach","fffaf0","4fb3a5","smile",H_cap("4d7fc8","fffaf0"),(-11.5,5.5),-40,1),("brown","4fb3a5","ece0cc","joy",H_spike("201a20"),(11.6,5.2),40,0),("pale","f2a19a","7a5a9a","yum",H_side("5a3424"),(-15.8,4.6),-60,1),("tan","6f8f4e","3d3a44","proud",H_beanie("e2574c","fffaf0"),(16.8,4.4),70,1)]
for i,(k,t,l,f,h,p,y,w) in enumerate(W): Toy(k,t,l,mood=f,hair=h,sleeve=(.5,.95,.7)[i%3]).pose((*p,.3),-y,k=.82,arms=((-26*w,5),(26*w,5)) if w else ((R.choice((8,120,150)),8),(12,8)),legs=(24*w,-24*w))
sky("4fb2f2","d8f2ff",1.0); light("SUN",(-34,-44,52),(0,0,0),2.6,(1,.96,.86),6); sc.view_settings.exposure=0
if A[3]=="wide": cam((-3,-15.5,4.6),(0,10,6.3),20,0)
else: cam((6,-60,44),(0,30,2),26,0)
shoot(A[0])

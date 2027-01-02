# inside the shop, looking at the front windows: the town outside is soft and bright
import sys; HD0=__file__.rsplit("/",1)[0]; exec(open(HD0+"/toy.py").read()); exec(open(HD0+"/places.py").read()); A=sys.argv[sys.argv.index("--")+1:]; setup(int(A[1]),int(A[2])); P=protos(); R=random.Random(4)
rb((0,2,-.25),(50,26,.5),"efe3d2",.02); [rb((x*3,y*3-6,0),(2.94,2.94,.06),("fdf8ef","efe3d2")[(x+y)%2],.03) for x in range(-7,8) for y in range(0,8)]
FR_=TE; rb((0,14,1.0),(44,.7,2.0),FR_,.1); rb((0,14,10.6),(44,.8,1.9),FR_,.1); rb((0,13.5,9.7),(44,.3,.25),"ffd98a",.06); rb((0,14,15),(44,.6,7),CR,.05); rb((0,13.8,2.1),(44,1.3,.25),"fffaf0",.08)
for x in (-16,-9.6,-3.2,3.2,9.6,16): rb((x,14,5.8),(.5,.7,9),FR_,.1)
for x in (-12.8,12.8,-6.4,6.4): rb((x,14,7.9),(6.2,.35,.22),FR_,.06)
text("COOKIES",(0,13.45,10.7),1.15,"fff8ea",ex=.07)
# the town
rb((0,80,-.6),(300,130,.6),"8fd873",.01); rb((0,27,-.2),(200,11,.1),"8a94a3",.02); rb((0,37,-.1),(200,8,.3),"f0e4d2",.1)
for i,(c,c2,h,s) in enumerate((("f6a79e","fffaf0",15,"TOYS"),("a7dcef","fffaf0",19,"BOOKS"),("ffe09a","c9855a",14,"PIZZA"),("bfe3a0","fffaf0",18,"PETS"),("d9bdf0","fffaf0",16,"GAMES"))): house(((i-2)*14.5,42,0),12.5,h,c,c2,win=3,floors=2,shop=s,aw=(TE,PK,"f4bf4f","6fa8ea",PK)[i])
for x,c in ((-21,0),(-8,1),(7.5,0),(20,2)): tree((x,35,0),1.7,c)
car((-9,25,0),"ff8a7a",0); car((12,29,0),"ffd35a",180)
# inside: table of cookies, people at the window
def table(x,y): cyl((x,y,2.55),1.7,.2,"fffaf0",bev=.07); cyl((x,y,1.3),.2,2.5,TE); cyl((x,y,.15),.9,.2,TE,bev=.06)
shelf(P,(-13.8,8.5,0),58,6,4,8,"FRESH",PK,cs="cjcb",seed=1); shelf(P,(14,8.6,0),-58,6,4,8,"SWEET","f4bf4f",cs="jcbc",seed=5); plant((-9.0,12.3,0),1.2); plant((9.0,12.3,0),1.2)
Toy("peach","b48be0","44405e",mood="shock",hair=H_long("f0a45c"),sleeve=.5).pose((-5.4,7.6,0),165,arms=((70,10),(20,6)),legs=(14,-14)); Toy("brown","6fa8ea","5a4a3f",mood="joy",hair=H_curl("3a2722"),sleeve=.5).pose((5.6,8.6,0),-28,arms=((120,8),(14,8)),legs=(-10,10))
f=A[3]; K=Frog(f).pose((0,1.6,0),3,arms={"cry":((26,15),(26,15)),"happy":((18,14),(158,-20))}.get(f,((26,15),(26,15))),head=(0,-3,3))
if f=="happy": cookie(K.arms[1],(.1,-.2,-1.95),(-82,0,0),.95,seed=5)
sky("8fd2f8","e9f8ff",.85); light("AREA",(-8,-7,11),(0,2,4.4),1500,(1,.97,.92),5); light("AREA",(9,-6,6),(0,2,4),190,(.9,.95,1),7); light("AREA",(0,7,13),(0,9,2),900,size=12); light("SUN",(-30,-10,50),(0,40,0),1.6,(1,.96,.88),5); sc.view_settings.exposure=-.1
cam((.45,-4.0,4.75),(0,2,4.75),25,1.0,(0,1.2,4.8)); shoot(A[0])

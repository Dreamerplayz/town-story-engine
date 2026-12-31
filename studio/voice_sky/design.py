import sys,os; exec(open(os.path.dirname(os.path.abspath(__file__))+"/vlib.py").read())
Actor("Kid"); K=ACT["Kid"]; [Actor(n) for n in ("Baker","Teacher","Pink","Green")]
def d1():      # he comes down over the town
    vtown("rip"); rip((0,330,270),300); NR.pose((0,215,-50),35,0,"open",((38,54,60),(38,54,60)),(16,16),head=(-22,0,0),lean=0)
    for i,(x,y,z,s) in enumerate(((-74,168,84,3.4),(66,172,78,3.2),(-128,235,150,3.4),(136,240,140,3.2),(-16,160,62,3),(36,165,56,3),(-130,200,70,3.6),(128,205,66,3.6))): put(VC[i],(x,y,z),(0,0,i*30),s)
    for o in VC[8:]: o.hide_render=True
    K.pose((0,-34,.1),180,"shocked",arms=((10,22),(10,22)),head=(24,0,0)); ACT["Baker"].pose((-6.6,-24,.3),150,"shocked",arms=((20,30),(20,30)),head=(26,0,0)); ACT["Pink"].pose((6.4,-20,.3),200,"shocked",arms=((160,20),(160,20)),head=(26,0,0)); ACT["Green"].pose((-3,-8,.1),180,"shocked",head=(26,0,0))
    area(0,(0,150,120),(0,-30,0),500000,(1,.78,.46),60); area(1,(-190,60,250),(0,215,150),1500000,(.62,.5,1),60); cam((.8,-47,2.6),(0,40,32),15,.02,(0,-34,4))
def d2():      # close, over the kid
    vtown("rip"); rip((0,330,215),240); NR.pose((0,215,-40),27,0,"angry",((58,20,30),(30,60,60)),(20,8),head=(-8,0,4)); [setattr(o,"hide_render",True) for o in VC]; area(1,(-190,60,250),(0,215,150),1500000,(.62,.5,1),60); cam((0,-20,120),(0,215,150),34,.02,(0,190,165))
def d3():      # the kid alone, falling, for the drawn worlds
    sc.render.film_transparent=True; world((.8,.85,1),.75); sun(3.2,(1,.95,.88),(48,10,30),.1); K.pose((0,0,0),24,"gasp",arms=((120,42),(96,62)),legs=(44,-20),head=(8,-10,0),lean=18,roll=-16); cam((0,-13,4.0),(0,0,3.4),20,.0001)
def d4(): q=clayworld(.6); CK.pose((0,0,1.0),16,((110,50),(80,70)),(50,-25),(8,-10,8),14,-14); cam((.3,-9.5,3.9),(0,0,4.0),17,.05,(0,-1,4))
SHOT=dict(d1=d1,d2=d2,d3=d3,d4=d4)
o,w,spp,names=sys.argv[sys.argv.index("--")+1:][:4]; setup(int(w),int(spp)); os.makedirs(o,exist_ok=True)
for n in names.split(","):
    reset(); clayoff(False); NR.show(False); SKY.hide_render=True; sc.render.film_transparent=False; sc.render.image_settings.file_format="PNG"; sc.render.image_settings.color_mode="RGBA"; SHOT[n](); sc.render.filepath=os.path.join(o,n+".png"); bpy.ops.render.render(write_still=True)

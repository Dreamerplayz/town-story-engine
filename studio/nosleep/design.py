# first pictures of the big town and Grandpa: -- <folder> <width> <samples> <names>
import sys,os; exec(open(os.path.dirname(os.path.abspath(__file__))+"/nlib.py").read())
Actor("Kid"); K,G=ACT["Kid"],ACT["Grandpa"]
def air(): bigtown("day"); far(1); cam((-60,-420,170),(20,0,-10),16,.01)
def folk():
    bigtown("day"); far(1)
    for i,n in enumerate(FOLK+["Grandpa","Kid"]): ACT[n].pose(((i%7-3)*3.9+(i//7%2)*1.6-.8,-50+i//7*6,.1+(i//7)*1.5),0,("smile","grin","warm","happy_talk","smirk")[i%5])
    cam((0,-82,12),(0,-45,5),22,.02)
def hills(): bigtown("day"); far(1); cam((-250,-195,gh(-250,-195)+26),(-190,-60,2),15,.02)
def street(): bigtown("day"); far(1); K.pose((-2,-52,.1),20,"grin",arms=((20,16),(150,20))); G.pose((2.6,-50,.1),-14,"warm"); cam((0,-66,4.2),(0,-20,7),15,.02,(0,-50,4))
def people():
    bigtown("day"); far(3)
    for i,n in enumerate(["Dad","Teacher","Sunhat","Orange","Curly","Violet","Mayor","Pink","Coral","Scarlet","Denim","Rainbow","Baker","Girl","Grey","Ginger","Knit","Spots","Bangs","Flannel","Sporty"]): ACT[n].walk(((i*3.7)%11-5.5+(.9 if i%2 else -.9),-52+i*3.4,.1),(0,180,20,-15)[i%4],i*.9,face=("smile","grin","ok_flat","happy_talk")[i%4])
    K.pose((.4,-58,.1),8,"grin",arms=((150,20),(10,14))); cam((0,-71,7.4),(0,-34,5.5),16,.03,(0,-56,4))
def face(): bigtown("day"); G.pose((0,-50,.1),0,"ok_talk"); cam((.6,-59,5),(0,-50,4.6),26,.05)
def dusk(): bigtown("dusk"); swingset(); sit(K,0,12,face="smile"); sit(G,1,-8,face="warm"); cam((0,HILL[1]-20,SWZ+11),(0,HILL[1]+30,SWZ-3),15,.02,(0,HILL[1],SWZ+4))
def dusk2(): bigtown("dusk"); swingset(); sit(K,0,6,face="smile"); sit(G,1,-4,face="warm"); cam((-2,HILL[1]+15,SWZ+4.6),(0,HILL[1],SWZ+5),16,.03); area(0,(-10,HILL[1]+30,SWZ+16),(0,HILL[1],SWZ+4),9000,(1,.7,.45),9)
def night(): bigtown("night"); far(1); K.pose((0,-52,.1),180,"smile"); cam((0,-63,4),(0,-20,8),15,.02,(0,-52,4)); point(0,(5,-52,6.5),900,(1,.66,.3),.6)
def dogm(): bigtown("day"); put(DOG,(0,-50,.1)); put(DLEG,(0,-50,.1)); far(1); put(MCAP,(0,-50,.1)); put(MBAG,(0,-50,.1)); cam((1.5,-59,3.6),(0,-50,2.4),22,.04)
o,w,spp,names=sys.argv[sys.argv.index("--")+1:][:4]; setup(int(w),int(spp)); os.makedirs(o,exist_ok=True)
for n in names.split(","):
    reset(); clayoff(False); NR.show(False); townoff(); t=time.time(); globals()[n](); sc.render.filepath=os.path.join(o,n+".jpg"); bpy.ops.render.render(write_still=True); print(n,round(time.time()-t,1),"s")

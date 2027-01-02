import sys; exec(open(__file__.replace("faces.py","toy.py")).read()); A=sys.argv[sys.argv.index("--")+1:]; setup(int(A[1]),int(A[2]))
F=("smile","happy","joy","wink","yum","proud","smug","flat","huh","sad","cry","shock","scared","mad","ouch"); B=("ffd58f","a9e8cf","ffb5ac","a8d8fb","dcc0fa")
rb((0,6,0),(60,.4,40),"ffffff",.1)
POMS=False
for i,f in enumerate(F):
    x,z=(i%5-2)*3.75,(1-i//5)*3.6; rb((x,1.6,z),(3.5,.3,3.35),B[(i+i//5)%5],.14); k=Frog(f); k.pose((x,0,z-5.9),(6,-6,0)[i%3],head=(0,0,(4,-4,0)[i%3]),k=1.22)
    for o in k.root.children_recursive:
        if o.parent in k.legs+k.arms or o.parent is k.body: o.hide_render=True
    rb((x,-1.6,z-1.36),(3.5,.4,.62),"5b3524",.12); text("%d  %s"%(i+1,f.upper()),(x,-1.84,z-1.36),.36,"ffffff",ex=.01,bev=0)
world("ffffff",.8); light("AREA",(-16,-14,12),(0,0,0),3900,(1,.97,.93),7); sc.view_settings.exposure=.12; cam((0,-40,0),(0,0,0),50); CAM.data.type="ORTHO"; CAM.data.ortho_scale=19.6; shoot(A[0])

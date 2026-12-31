# The Voice in the Sky: the green town, the Narrator and the clay world. Loads studio/globe/lib.py (characters, light, camera) first.
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../globe/lib.py")).read().replace("__file__",repr(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../globe/lib.py"))))
TMP=SC+"vs/"
# ------------------------------------------------ the star cloth: stars stay still while the cloth moves over them
def starmat(k=.8,rim=(.55,.36,1),base=.12):
    m=bpy.data.materials.new("stars"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; Lk=nt.links.new; o=N("ShaderNodeOutputMaterial"); tc=N("ShaderNodeTexCoord"); mp=N("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1,16/9,1); Lk(tc.outputs["Window"],mp.inputs[0]); tot=None
    ns=N("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value=3.2; ns.inputs["Detail"].default_value=5; ns.inputs["Distortion"].default_value=.7; Lk(mp.outputs[0],ns.inputs["Vector"]); r=N("ShaderNodeValToRGB"); e=r.color_ramp.elements; e[0].position=.36; e[0].color=(.006,.007,.045,1); e[1].position=.74; e[1].color=(.12,.42,.85,1); q=e.new(.5); q.color=(.045,.02,.19,1); q=e.new(.62); q.color=(.30,.06,.48,1); Lk(ns.outputs[0],r.inputs[0]); tot=r.outputs[0]
    for sc_,th,br in ((26,.075,2.6),(60,.10,1.5),(9,.045,5)):
        v=N("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value=sc_; Lk(mp.outputs[0],v.inputs["Vector"]); a=N("ShaderNodeMapRange"); a.inputs[1].default_value=0; a.inputs[2].default_value=th; a.inputs[3].default_value=br; a.inputs[4].default_value=0; Lk(v.outputs["Distance"],a.inputs[0]); x=N("ShaderNodeMix"); x.data_type="RGBA"; x.blend_type="ADD"; x.inputs[0].default_value=1; Lk(tot,x.inputs[6]); Lk(a.outputs[0],x.inputs[7]); tot=x.outputs[2]
    lw=N("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.5; pw=N("ShaderNodeMath"); pw.operation="POWER"; pw.inputs[1].default_value=3.2; rc=N("ShaderNodeMix"); rc.data_type="RGBA"; rc.inputs[6].default_value=(0,0,0,1); rc.inputs[7].default_value=(*rim,1); Lk(lw.outputs["Facing"],pw.inputs[0]); Lk(pw.outputs[0],rc.inputs[0]); x=N("ShaderNodeMix"); x.data_type="RGBA"; x.blend_type="ADD"; x.inputs[0].default_value=.9 if rim!=(0,0,0) else 0; Lk(tot,x.inputs[6]); Lk(rc.outputs[2],x.inputs[7])
    em=N("ShaderNodeEmission"); em.inputs[1].default_value=k; Lk(x.outputs[2],em.inputs[0]); d=N("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value=(.10*base,.06*base,.34*base,1); ad=N("ShaderNodeAddShader"); Lk(em.outputs[0],ad.inputs[0]); Lk(d.outputs[0],ad.inputs[1]); Lk(ad.outputs[0],o.inputs[0]); m.cycles.emission_sampling="NONE"; return m
STARS=starmat(); SPACE=starmat(.9,(0,0,0),0); GOLD=M((240,186,84),.28,metal=.9,coat=.3); GLOWG=M((255,204,104),.4,2.4); LEATH=M((92,30,44),.5,bump=(9,.3)); GLOVE=M((244,240,255),.55,.12)
# ------------------------------------------------ pages of the book face, drawn as pictures: lines of writing, and two ink eyes
def pmat(name,eye,side):
    m=bpy.data.materials.new("pg"); m.use_nodes=True; nt=m.node_tree; b=nt.nodes["Principled BSDF"]; t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(TMP+"pg_%s_%d.png"%(name,side)); nt.links.new(t.outputs[0],b.inputs["Base Color"]); nt.links.new(t.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=.75; b.inputs["Roughness"].default_value=.9; m.cycles.emission_sampling="NONE"; return m
PG={e:[pmat(e,e,s) for s in (0,1)] for e in ("open","angry","wide","shut")}
class Narr:      # about 10 high, feet at zero, looks toward -Y
    def __init__(s):
        cur[0]=NAR; s.root=E(); s.head=E((0,0,7.0),s.root); n=160; pr=[(0,3.9),(.5,3.5),(1.6,2.95),(3,2.45),(4.4,2.05),(5.4,1.85),(6,1.7),(6.45,1.3),(6.75,.8),(6.95,.6)]; W=[];F=[]
        for i,(z,r) in enumerate(pr):
            k=max(0,1-z/6.3)
            for j in range(n): a=2*math.pi*j/n; f=1+.13*k*math.sin(13*a+1.5*math.sin(3*a))+.05*k*math.sin(29*a); W.append((r*f*math.cos(a),r*f*.8*math.sin(a),z+.35*k*math.sin(7*a)*(i==0)))
        F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(pr)-1) for j in range(n)]; s.cloak=mesh(W,F,None,STARS,True,s.root); sm=s.cloak.modifiers.new("s","SUBSURF"); sm.levels=sm.render_levels=1
        # collar and chain
        for a in range(-60,61,12): t=rad(a); ball((1.62*math.sin(t),-1.36*math.cos(t),6.0-.35*math.cos(t)),.12,GOLD,par=s.root,seg=16)
        ball((0,-1.5,5.45),.3,GLOWG,(1,.4,1),s.root); cone((0,-1.42,5.45),.44,.1,GOLD,.44,24,(math.pi/2,0,0),s.root)
        # hood: a ball with the front cut away, a tip at the back
        W=[];F=[]; nu,nv=48,26
        for i in range(nv+1):
            for j in range(nu+1):
                th=math.pi*(.27+.73*i/nv); ph=2*math.pi*j/nu; x,z,y=math.sin(th)*math.cos(ph),math.sin(th)*math.sin(ph),-math.cos(th); q=max(0,y)*max(0,z+.35); W.append((1.75*x,1.55*y+.9*q,1.2+1.95*z+1.0*q-.0))
        F=[(i*(nu+1)+j,i*(nu+1)+j+1,(i+1)*(nu+1)+j+1,(i+1)*(nu+1)+j) for i in range(nv) for j in range(nu)]; s.hood=mesh(W,F,None,STARS,True,s.head); so=s.hood.modifiers.new("t","SOLIDIFY"); so.thickness=.12
        pts=[V(W[j]) for j in range(nu)]
        for j in range(nu): limb(pts[j],pts[(j+1)%nu],.13,GOLD,s.head)
        ball((0,.1,1.2),1.35,flat((8,5,20),1),(1,.8,1.15),s.head)
        # the book
        s.book=E((0,-1.28,1.2),s.head); s.half=[]; s.pg=[]
        for side in (0,1):
            g=1 if side else -1; h=E((0,0,0),s.book); s.half.append(h); bx((g*.70,.10,0),(1.42,.10,2.12),LEATH,par=h,bev=.04); W=[];U=[];nn=14
            for i in range(nn+1):
                u=i/nn; x=g*u*1.3; y=-.02-.20*math.sin(min(1,u*1.25)*math.pi*.62)
                for z in (0,1): W.append((x,y,(z-.5)*1.95)); U.append((u if side else 1-u,z))
            s.pg.append(mesh(W,[(2*i,2*i+2,2*i+3,2*i+1)[::1 if side else -1] for i in range(nn)],U,PG["open"][side],True,h)); bx((g*.66,.0,0),(1.28,.16,1.93),M((236,214,170),.9),par=h,bev=.02)
            for z in (-.97,.97): bx((g*1.33,.03,z),(.24,.2,.24),GOLD,par=h,bev=.03)
        bx((0,.12,0),(.16,.12,2.14),GOLD,par=s.book,bev=.03)
        # arms: sleeve + hand of blocks
        s.arm=[]
        for g in (-1,1):
            sh=E((g*1.45,-.25,5.7),s.root); W=[];n2=40
            for i,(z,r) in enumerate(((0,.62),(-.8,.72),(-1.8,.95),(-2.8,1.25),(-2.72,1.05))):
                for j in range(n2): a=2*math.pi*j/n2; W.append((r*math.cos(a)*(1+.06*math.sin(6*a)*(i>1)),r*math.sin(a)*(1+.06*math.sin(6*a)*(i>1)),z))
            mesh(W,[(i*n2+j,(i+1)*n2+j,(i+1)*n2+(j+1)%n2,i*n2+(j+1)%n2) for i in range(4) for j in range(n2)],None,STARS,True,sh)
            for j in range(n2): a,b=[2*math.pi*(j+e)/n2 for e in (0,1)]; f=lambda a:(1.25*math.cos(a)*(1+.06*math.sin(6*a)),1.25*math.sin(a)*(1+.06*math.sin(6*a)),-2.8); limb(f(a),f(b),.10,GOLD,sh)
            hd=E((0,0,-3.35),sh); bx((0,0,-.1),(.5,1.05,1.0),GLOVE,par=hd,bev=.12); fs=[]
            for k in range(4): fe=E((0,-.39+k*.26,-.55),hd); bx((0,0,-.36),(.3,.22,.72),GLOVE,par=fe,bev=.07); fs.append(fe)
            th=E((0,-.5,-.05),hd); bx((0,-.1,-.3),(.32,.25,.7),GLOVE,par=th,bev=.07); th.rotation_euler=(rad(-42),0,0); s.arm.append((sh,hd,fs,th))
        s.all=[o for o in s.root.children_recursive if o.type=="MESH"]; cur[0]=sc.collection; s.show(False)
    def show(s,on):
        for o in s.all: o.hide_render=not on
    def pose(s,p,k=1,yaw=0,eye="open",arms=((20,20,0),(20,20,0)),curl=(12,12),head=(0,0,0),book=12,lean=0,T=0):   # arms: (forward, outward, turn of the hand)
        s.show(True); s.root.location=p; s.root.scale=(k,)*3; s.root.rotation_euler=(rad(-lean),0,rad(yaw)); s.head.rotation_euler=(rad(-head[0]),rad(head[2]+1.5*math.sin(T*1.3)),rad(head[1])); s.head.location.z=7.0+.05*math.sin(T*1.7)
        for h,g in zip(s.half,(-1,1)): h.rotation_euler=(0,0,rad(-book*g))
        for (sh,hd,fs,th),(f,o,tw),c,g in zip(s.arm,arms,curl,(-1,1)):
            sh.rotation_euler=(rad(-f),rad(-o*g),0); hd.rotation_euler=(0,0,rad(tw*g))
            for i,q in enumerate(fs): q.rotation_euler=(0,rad((c+3*math.sin(T*2+i))*g),rad(0))
        for o,m in zip(s.pg,PG[eye]): o.data.materials[0]=m
NAR=coll("Narr")
# ------------------------------------------------ the green town
GRASS=M((104,176,84),.9,bump=(2.2,.3)); ROAD=M((92,94,112),.85,bump=(5,.15)); PAVE=M((206,200,192),.85); VT=coll("Vtown"); cur[0]=VT; _S=SNOW
def vground():
    n=90; W=[(x/n*2-1,y/n*2-1) for x in range(n+1) for y in range(n+1)]; H=lambda x,y:max(0,math.hypot(x,y-10)-78)*.16*(1+Nz.noise(V((x*.03,y*.03,1)))); mesh([(x*260,y*260,H(x*260,y*260)-.02) for x,y in W],[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)],None,GRASS,True)
    bx((0,-20,.0),(11,150,.16),ROAD,bev=.02); [bx((g*7,-20,.08),(3,150,.36),PAVE,bev=.06) for g in (-1,1)]; [bx((0,y,.1),(.5,3.4,.03),TRIM,bev=.01) for y in range(-90,54,8)]
vground(); VH=[]
for i,(x,y,c,r) in enumerate(((-21,34,(255,170,110),(150,66,70)),(21,34,(120,190,230),(64,76,130)),(-21,14,(250,214,120),(70,120,116)),(21,14,(240,140,150),(120,60,90)),(-21,-6,(150,206,160),(170,90,60)),(21,-6,(190,160,230),(84,64,130)),(-21,-26,(250,236,214),(196,70,66)),(21,-26,(255,190,90),(90,80,76)))):
    SNOW=M(tuple(min(255,int(v*1.12)) for v in r),.8); h=house(c,i,True,r); h.location=(x,y,0); h.rotation_euler=(0,0,rad(90 if x<0 else -90)); h.scale=(1,)*3; VH.append(h)
SNOW=M((120,70,70),.8); s_=school(); so_=group("school2",school); so_.location=(0,62,0); 
SNOW=PINE2; VP=[pine(h) for h in (8,11)]; SNOW=INK; VL=lamppost(); SNOW=_S
for o in VP+[VL]: o.location=(0,0,-60)
LEAF=[M(c,.9,bump=(1.6,.6)) for c in ((92,170,76),(120,190,80),(240,150,170))]
def tree(k):
    def f(): cone((0,0,1.8),.55,3.8,WOOD,.36,12,smooth=True); [ball((a,b,z),r,LEAF[k]) for a,b,z,r in ((0,0,5.6,2.3),(1.4,.4,4.7,1.6),(-1.4,.2,4.8,1.7),(.1,-1.1,4.6,1.6),(.2,.4,7.1,1.5))]
    return group("tree",f)
VR=[tree(k) for k in range(3)]
for o in VR: o.location=(0,0,-60)
for i,y in enumerate(range(-46,56,14)):
    for g in (-1,1): dup(VR[(i*2+(g>0))%3],(g*11.5,y+(3 if g>0 else 0),0),i*50,.78); dup(VL,(g*8.2,y+7,.2))
rr=random.Random(4)
for k in range(90):
    a,r=rr.uniform(0,6.28),rr.uniform(46,130); x,y=r*math.cos(a),10+r*math.sin(a)
    if abs(x)<34 and y<76: continue
    q=(VP+VR[:2])[k%4]; dup(q,(x,y,max(0,math.hypot(x,y-10)-78)*.1),k*40,rr.uniform(.9,1.6))
CLM=M((255,255,255),1,.25)
def cloud(seed):
    r=random.Random(seed)
    def f(): [ball((r.uniform(-9,9),r.uniform(-3,3),r.uniform(-.6,2.4)),r.uniform(2.6,4.8),CLM) for _ in range(9)]
    return group("cloud",f)
cur[0]=sc.collection; iV=inst(VT); VC=[prop(cloud(k)) for k in range(5)]; VC+=[prop(link(VC[k%5].copy())) for k in range(9)]; bpy.context.view_layer.layer_collection.children["Vtown"].exclude=True; iV.hide_render=True; PROPS.append(iV)
bpy.ops.mesh.primitive_uv_sphere_add(radius=900,segments=48,ring_count=24); VSKY=take(); VSKY.data.polygons.foreach_set("use_smooth",[True]*len(VSKY.data.polygons)); prop(VSKY)
def vskymat():
    m=bpy.data.materials.new("vs"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; Lk=nt.links.new; o=N("ShaderNodeOutputMaterial"); g=N("ShaderNodeNewGeometry"); s=N("ShaderNodeSeparateXYZ"); Lk(g.outputs["Position"],s.inputs[0]); r=N("ShaderNodeMapRange"); r.inputs[2].default_value=700; r.interpolation_type="SMOOTHSTEP"; Lk(s.outputs[2],r.inputs[0]); c=N("ShaderNodeMix"); c.data_type="RGBA"; Lk(r.outputs[0],c.inputs[0]); e=N("ShaderNodeEmission"); Lk(c.outputs[2],e.inputs[0]); Lk(e.outputs[0],o.inputs[0]); m.cycles.emission_sampling="NONE"; VSKY.data.materials.append(m); VSKY.visible_shadow=VSKY.visible_diffuse=VSKY.visible_glossy=False; return c
vsk=vskymat()
RIPN=46
def ripshape(k,seed,m):
    r=random.Random(seed); W=[(0,0,0)]
    for i in range(RIPN): a=2*math.pi*i/RIPN; q=(1 if i%2 else .72)*r.uniform(.86,1.12)+k; W.append((q*math.cos(a)*.62,0,q*math.sin(a)))
    o=mesh(W,[(0,i+1,(i+1)%RIPN+1) for i in range(RIPN)],None,m); o.visible_shadow=o.visible_diffuse=False; return prop(o)
RIP=[ripshape(.0,3,SPACE),ripshape(.035,3,flat((255,236,255),3)),ripshape(.10,3,flat((180,90,255),1.4))]
def rip(p,s):
    for i,o in enumerate(RIP): put(o,(p[0],p[1]+i*2,p[2]),(0,0,0),s)
def vtown(mood="day",T=0,clouds=1):
    iV.hide_render=False; VSKY.hide_render=False
    if mood=="day": sun(3.7,(1,.87,.70),(52,8,38),.04); world((.36,.56,.95),.62); vsk.inputs[6].default_value=(.62,.82,1,1); vsk.inputs[7].default_value=(.10,.34,.86,1)
    if mood=="rip": sun(1.25,(.86,.62,1),(48,8,38),.06); world((.30,.22,.72),.62); vsk.inputs[6].default_value=(1,.40,.50,1); vsk.inputs[7].default_value=(.035,.02,.20,1)
    if clouds:
        for i,o in enumerate(VC): a=i*2.4; put(o,(-230+i*36+T*1.2,190+60*math.sin(a),96+30*math.sin(a*1.7)),(0,0,i*30),1.5+.5*math.sin(a))
NR=Narr()

# ------------------------------------------------ the clay world: everything rounded, with finger marks, moving in small steps
def clay(c,s=1): return M(c,.62,bump=(3.2*s,.55),coat=.12)
CLC=[clay(c) for c in ((255,120,100),(255,190,80),(120,200,150),(90,150,230),(180,120,220),(255,150,190))]
CLW=coll("Clay"); cur[0]=CLW
def lump(o,k=.1,size=1.1):
    b=[m for m in o.modifiers if m.type=="BEVEL"]
    for m in b: m.segments=4
    q=o.modifiers.new("s","SUBSURF"); q.levels=q.render_levels=2; q.subdivision_type="SIMPLE"; t=bpy.data.textures.new("c","CLOUDS"); t.noise_scale=size; d=o.modifiers.new("d","DISPLACE"); d.texture=t; d.strength=k; d.mid_level=.5; d.texture_coords="LOCAL"; o.data.polygons.foreach_set("use_smooth",[True]*len(o.data.polygons)); CLD.append(d); return o
CLD=[]
class Clay:
    def __init__(s):
        Y,B,G,SKN,BK,WH,RD=[clay(c) for c in ((250,196,50),(44,72,120),(112,184,84),(236,186,146),(30,28,34),(250,250,245),(206,50,60))]; s.root=E(); s.body=E((0,0,3),s.root); s.neck=E((0,0,1),s.body); cb=lambda p,z,m,par,b=.3: lump(bx(p,z,m,par=par,bev=b))
        cb((0,0,0),(2.1,1.15,2.1),Y,s.body,.4); [ball((0,-.6,z),.12,BK,(1,.5,1),s.body) for z in (-.6,-.05,.5)]; [ball((x,-.58,.62),.24,G,(1,.7,1),s.body) for x in (-.6,.6)]
        s.arm=[E((x,0,.6),s.body) for x in (-1.5,1.5)]; s.leg=[E((x,0,-1),s.body) for x in (-.52,.52)]
        for a in s.arm: cb((0,0,-.45),(.95,1,1.6),Y,a,.35); lump(ball((0,0,-1.45),.48,SKN,par=a),.08)
        for l in s.leg: cb((0,0,-.8),(.98,1,1.7),B,l,.35); cb((0,-.12,-1.8),(1.02,1.25,.5),WH,l,.22)
        lump(ball((0,0,.62),.72,SKN,(1,.95,.98),s.neck,32),.05); lump(ball((0,.12,.86),.86,G,(1,.95,.92),s.neck,32),.06); lump(ball((0,-.52,.60),.56,SKN,(1.02,.42,1.0),s.neck,32),.04)
        for x in (-.52,.52): lump(ball((x,-.1,1.62),.33,G,par=s.neck),.04); ball((x,-.33,1.68),.2,BK,(1,.6,1),s.neck); ball((x+.07,-.45,1.76),.065,WH,par=s.neck)
        for x in (-.2,.2): ball((x,-.76,.74),.15,WH,(1,.35,1.45),s.neck); ball((x,-.815,.72),.075,BK,(1,.4,1.3),s.neck); limb((x-.12,-.77,1.0+(.03 if x<0 else -.03)*-1),(x+.12,-.77,1.0+(.03 if x<0 else -.03)),.06,BK,s.neck)
        ball((0,-.755,.33),.17,BK,(1,.3,1.15),s.neck); ball((0,-.79,.26),.1,RD,(1,.3,.6),s.neck)
    def pose(s,p,yaw=0,arms=((0,4),(0,4)),legs=(0,0),head=(0,0,0),lean=0,roll=0,k=1):
        s.root.location=p; s.root.scale=(k,)*3; s.root.rotation_euler=(rad(-lean),rad(roll),rad(yaw))
        for a,(f,o),g in zip(s.arm,arms,(1,-1)): a.rotation_euler=(rad(-f),rad(o)*g,0)
        for l,f in zip(s.leg,legs): l.rotation_euler=(rad(-f),0,0)
        s.neck.rotation_euler=(rad(-head[0]),rad(head[2]),rad(head[1]))
CK=Clay(); CRING=[]; CTH=[]
for i in range(14):
    bpy.ops.mesh.primitive_torus_add(major_radius=6.6,minor_radius=1.75,major_segments=40,minor_segments=12,rotation=(math.pi/2,0,0)); o=take(); o.data.materials.append(CLC[i%6]); lump(o,.5,1.6); CRING.append(o)
def chouse(c,r): 
    h=E(); lump(bx((0,0,0),(1.7,1.5,1.5),c,par=h,bev=.35)); lump(cone((0,0,1.25),1.5,1.3,r,.15,4,(0,0,math.pi/4),h)); lump(bx((0,-.76,-.3),(.5,.2,.85),CLC[3],par=h,bev=.08)); [ball((x,-.76,.3),.2,CLC[1],(1,.4,1),h) for x in (-.5,.5)]; return h
CTH=[chouse(CLC[5],CLC[0]),chouse(CLC[2],CLC[4]),chouse(CLC[1],CLC[3])]
for k in range(4): e=E(); [lump(ball((x,0,z),r,clay((250,250,250)),par=e),.12) for x,z,r in ((-.8,0,.6),(0,.25,.85),(.85,0,.65))]; CTH.append(e)
cur[0]=sc.collection; CEND=ball((0,33,3),9,flat((255,214,120),1.1),(1,.05,1)); CLW.objects.link(CEND); CLALL=[o for o in CLW.objects]; 
def clayoff(on):
    for o in CLALL:
        if o.type=="MESH": o.hide_render=not on
clayoff(False)
def clayworld(T,hz=12):
    clayoff(True); q=int(T*hz)/hz; n=int(T*hz)
    for d in CLD: d.id_data  # finger marks change a little every step
    for i,o in enumerate(CRING): y=(i*2.9-q*16)%40.6-8; o.location=(.5*math.sin(i*1.3),y+3,3+.4*math.cos(i*2.1)); o.rotation_euler=(math.pi/2+.04*math.sin(n*7+i),i+q,.05*math.sin(n*5+i))
    for i,o in enumerate(CTH): z=(i*2.7+q*9)%16-6; a=i*2.4; o.location=(3.9*math.cos(a),3.5+2.2*math.sin(i*1.9),z); o.rotation_euler=(q*2+i,q*1.5,i); o.scale=(.85,)*3
    world((.6,.66,1),.36); area(0,(-5,-12,12),(0,0,3),900,(1,.93,.82),5); area(1,(7,-8,-2),(0,0,3),420,(.7,.8,1),4); point(0,(0,26,3),4200,(1,.72,.45),2); return q

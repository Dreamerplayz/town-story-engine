# blender -b -P film.py -- <out> <width> <samples> shots <0-1> <all|list> [part parts] | <out> <width> <samples> <fps> <part> <parts> : The Voice in the Sky, every picture.
# Shots in a drawn style (paper, pixel, comic) save the kid alone as a see-through picture in <out>/st/; styl.py turns them into the finished picture.
import sys,os; HD=os.path.dirname(os.path.abspath(__file__)); exec(open(HD+"/vlib.py").read()); exec(open(HD+"/props.py").read())
FO=["Teacher","Pink","Green","Grey","Flannel","Orange","Rainbow","Denim","Stripe","Baker","Knit","Dad"]
for n in ["Kid","Mayor","Girl"]+FO: Actor(n)
for n in ("C1","C2","C3","C4","C5"): Actor(n,"Kid")
K,MA=ACT["Kid"],ACT["Mayor"]; A=ACT; CK2=CK
L=lambda a,b,u:tuple(mix(x,y,u) for x,y in zip(a,b)); G=lambda x,y:(x,y,gz(x,y)); sin,cos=math.sin,math.cos; hyp=lambda t,k=9,w=26:math.exp(-k*max(0,t))*cos(w*t)*(t>=0)
SHOTS=[]
def S(t0,style=None):
    def d(f): SHOTS.append((t0,f,style)); return f
    return d
def flash(t,k=3,s=9): sc.view_settings.exposure+=k*math.exp(-s*t)*(t>=0)
def folk(P,**k):      # (name,x,y,yaw,face,arms)
    for n,x,y,yw,f,a in P: A[n].pose((x,y,.3 if abs(x)>5.6 else .1),yw,f,arms=a,T=NOW[0],**k)
UP=((165,16),(165,16)); DN=((4,6),(4,6)); FOLD=((82,0,60),(64,0,56)); PNT=lambda f,o=0:((f,o),(6,10))
def body(eye="open",arms=((38,54,60),(38,54,60)),head=(-22,0,0),T=0,p=(0,215,-50),k=35,**q): NR.pose(p,k,0,eye,arms,q.pop("curl",(16,16)),head=head,T=T,**q); area(0,(0,150,120),(0,-30,0),500000,(1,.78,.46),60); area(1,(-190,60,250),(0,215,150),1500000,(.62,.5,1),60)
CLP=((-74,168,84,3.4),(66,172,78,3.2),(-128,235,150,3.4),(136,240,140,3.2),(-16,160,62,3),(36,165,56,3),(-130,200,70,3.6),(128,205,66,3.6))
def waist(T):
    for i,(x,y,z,s) in enumerate(CLP): put(VC[i],(x+3*sin(T*.5+i),y,z),(0,0,i*30),s)
    for o in VC[8:]: o.hide_render=True
# ================================================================= part 1: the voice
@S(0)
def _(t,T,u):
    vtown("day",T); e=out(t/1.2); folk((("Pink",-3.4,-28,10,"smile",DN),("Denim",3.6,-26,-10,"happy~",PNT(40)),("Knit",-6.4,-20,30,"smile",DN),("Rainbow",6.4,-18,-30,"joy",UP)))
    z=max(0,34-90*max(0,t-.25)**2*1.0)*(t<.87); put(RSIGN,(0,-34,z),(0,0,0),1); [put(VC[i],(x,y,zz),(0,0,i*40),1.4) for i,(x,y,zz) in enumerate(((-22,-60,62),(24,-52,54),(-16,-46,44),(20,-70,70)))]; cam(L((4,-96,84),(1.2,-52,4.6),e),L((0,30,0),(0,-34,5.6),e),17,.05,(0,-34,5),.4*math.exp(-7*(t-.87)) if t>.87 else 0,T)
@S(1.45)
def _(t,T,u): vtown("day",T); put(RSIGN,(0,-34,0),(0,0,0),1+.05*hyp(t-.2,8,30)); cam((-1.6+1*u,-46.5+1.6*u,4.6),(0,-34,5.0),20,.08,(0,-34,5))
@S(2.36)
def _(t,T,u): vtown("day",T); e=ease((t-.4)*2.4); [A[n].pose((x,y,.1),yw*(1-e),f,arms=DN,head=(mix(0,30,ease((t-.35-i*.14)*4)),0,0),T=T) for i,(n,x,y,yw,f) in enumerate((("Grey",-3,-32,60,"ok_o"),("Pink",.2,-30,-20,"ok_o"),("Green",3.3,-32,-70,"ok_o"),("Flannel",-6.6,-26,40,"unsure"),("Orange",6.6,-26,-40,"unsure")))]; cam((.6,-41.5+.6*u,1.9),(0,-28,7.4),18,.06,(0,-32,4))
@S(3.45)
def _(t,T,u): vtown("day",T); area(0,(0,60,190),(0,-20,0),700000,(1,.86,.5),20); [put(VC[i],(28*cos(i*1.57+T*.1),70+20*sin(i*1.57),84+22*sin(i*1.57)),(0,0,i*50),2.3) for i in range(4)]; sparks((0,60,70),T,20,40); [setattr(o,"scale",(9,9,9)) for o in SPK]; cam((0,-20,4),(0,60,mix(66,78,u)),17,.02,(0,60,80))
@S(4.1)
def _(t,T,u): vtown("day",T); w=sin(T*13); MA.pose((0,-32,.1),0,"mad~",arms=((8,12),(150,8+16*w)),head=(0,16*sin(t*12),0),lean=6,T=T); folk((("Teacher",-3.4,-28.6,14,"dread",((120,-22),(120,-22))),("Stripe",3.4,-28.6,-14,"dread",((165,-20),(165,-20))))); cam((.6,-40+.8*u,4.7),(0,-31,4.7),20,.08,(0,-32.5,4.6))
@S(5.55)
def _(t,T,u): vtown("day",T); w=T*.6; [A[n].walk((x,y+8*((T*.5+i*.3)%1)-4,.3 if abs(x)>5.6 else .1),yw,T+i,8,30,face="ok_flat") for i,(n,x,y,yw) in enumerate((("Dad",-6.6,-20,180),("Knit",3,-30,180),("Pink",-2.6,-10,0),("Denim",6.6,-34,180),("Grey",0,4,0)))]; [put(VC[i],(x+9*u,y,z),(0,0,i*40),1.25) for i,(x,y,z) in enumerate(((-30,-32,48),(26,-6,52),(-34,20,40)))]; cam((3-3*u,-38,66),(0,-10,0),19,.06,(0,-14,0))
@S(7.0)
def _(t,T,u):      # a cloud that talks
    vtown("day",T,0); j=abs(sin(t*10.5)); [put(VC[0],(0,120,82+9*j),(0,0,0),3.1),put(VC[1],(0,120,66-7*j),(0,0,90*0),2.7),put(VC[2],(-52,150,104),(0,0,50),2),put(VC[3],(54,160,60),(0,0,80),2.1)]; put(SKE[0],(0,126,72),(0,0,0),(17,1,3+9*j)); cam((0,-10,6),(0,120,72),26,.01,(0,120,72)); A["Rainbow"].pose((3.6,4,3),180,"ok_o",head=(20,0,0))
@S(8.5)
def _(t,T,u): vtown("day",T); e=back((t-.62)/.3) if t>.62 else 0; A["Grey"].pose((0,-31,.1+5.5*max(0,e)+(.25*abs(sin(T*20)) if t>.62 else 0)),0,"ok_flat" if t<.62 else "shocked",arms=DN if t<.62 else ((100,70),(100,70)),legs=(0,0) if t<.62 else (70,70),T=T); q=VP[0]; dupT.hide_render=e<=0; dupT.location=(0,-31.2,-.2); dupT.scale=(max(.01,e)*.72,)*3; cam((1.6,-45,3.6),(0,-31,mix(4.6,6.6,ease((t-.6)*4))),19,.07,(0,-31,5),.2*math.exp(-8*(t-.62)) if t>.62 else 0,T)
@S(10.2)
def _(t,T,u): vtown("day",T); y=mix(-24,-31.5,u); b=A["Baker"]; b.walk((0,y,.1),0,T,9,26,face="happy~",arms=((62,0,8),(62,0,8))); put(CAKE,(0,y-2.1,2.75+.1*abs(cos(T*9))),(0,0,0),.85); folk((("Orange",-6.6,-22,20,"smile",DN),)); cam((1.2,y-10.6,4.6),(0,y,4.4),20,.08,(0,y-1.4,4.4))
@S(11.95)
def _(t,T,u): vtown("day",T); b=A["Baker"]; f=max(0,t-.72); z=max(.25,2.75-30*f*f); b.pose((0,-31.5,.1),0,"ok_flat" if t<.6 else "shock_o",arms=((62,0,8 if t<.72 else -26),(62,0,8 if t<.72 else -26)),head=(4 if t<.75 else -22,0,0),T=T); put(CAKE,(0,-33.6,z),(-60*f,0,0),.85) if z>.3 else (put(SPLAT,(0,-34,.1),(0,0,0),1.25)); cam((-1.2,-42.4,3.6),(0,-32,3.6),19,.07,(0,-32.5,4),.25*math.exp(-9*(t-1.02)) if t>1.02 else 0,T)
@S(13.2)
def _(t,T,u): vtown("day",T); A["Baker"].pose((0,-30.6,.1),0,"cry_flat",arms=((70,20),(70,20)),head=(-24,0,8*sin(t*9))); put(SPLAT,(0,-34.6,.1),(0,0,0),1.3); cam((.8,-40.4,1.2),(0,-32,2.9),20,.09,(0,-33.5,1.5))
@S(13.9)
def _(t,T,u): vtown("day",T); y=mix(10,-6,u); put(BUS,(0,y,.1),(0,0,2*sin(T*7))); put(DOG,(0,y-6.0,3.0+.06*sin(T*30)),(0,0,8*sin(T*4)),1.12); cam((.7,y-15.6,5.4),(0,y-6,5),23,.07,(0,y-7,5),.05,T)
@S(15.45)
def _(t,T,u):
    vtown("day",T); y=mix(18,-31,u); x=3.0*sin(t*5); yw=20*cos(t*5); put(BUS,(x,y,.1+.5*abs(sin(T*9))),(0,5*sin(t*5+1),yw)); put(DOG,(x+6*sin(rad(yw)),y-6.0*cos(rad(yw)),3.0+.5*abs(sin(T*9))),(0,0,yw),1.12)
    for i,(n,sx,yy) in enumerate((("Pink",-1,-22),("Denim",1,-16),("Dad",-1,-8))): q=ease((t-.35-.18*(2-i))*5); A[n].pose((sx*mix(3,9,q),yy,.2+3*sin(q*3.14)),sx*-60*q,"scream",arms=((150,60),(150,60)),legs=(40*q,-40*q),roll=sx*24*q)
    cam((-1.5,-44,3),(0,-10,5.2),18,.05,(0,-22,4),.12,T,3*sin(t*5))
@S(17.35)
def _(t,T,u): vtown("day",T); z=ease((t-.65)/1.1)*5.5; A["Teacher"].pose((0,48,.1+z),6*sin(t*3),"happy~" if t<.6 else "shock~",arms=((150*(t<.6)+30,16),(20,14)) if t<.75 else ((90+30*sin(T*9),70),(90-30*sin(T*9),70)),legs=(0,0) if t<.75 else (25*sin(T*8),-25*sin(T*8)),roll=8*sin(T*2)*(t>.7),T=T); cam((1.6,38.4,3.4),(0,48.5,mix(4.6,9.4,ease((t-.6)/1.1))),20,.06,(0,48,5+z))
@S(19.0)
def _(t,T,u): vtown("day",T); z=mix(11,25,u); A["Teacher"].pose((.8,-22,z),T*60,"scream",arms=((90+40*sin(T*9),80),(90-40*sin(T*9),80)),legs=(30*sin(T*8),-30*sin(T*8)),roll=20*sin(T*2)); A["Pink"].pose((-2.4,-30,.1),160,"smile",arms=((6,8),(165,20+20*sin(T*13))),head=(30,0,0)); A["Stripe"].pose((2.2,-29,.1),190,"smile",arms=((165,20+20*sin(T*12)),(6,8)),head=(30,0,0)); cam((0,-41,2),(0,-22,11.5),17,.05,(0,-30,4))
@S(20.15)
def _(t,T,u): vtown("day",T); put(BUS,(1.6,-10,6.7),(0,180,24)); put(DOG,(2.5,-16,.2),(0,0,30)); [A[n].walk((x+t*d*3,y,.1),90*d,T+i,8,30,face=f) for i,(n,x,y,d,f) in enumerate((("Green",-7,-26,1,"meh"),("Knit",6.5,-22,-1,"ok_flat"),("Dad",-1,-30,1,"meh")))]; cam((0,-43+1*u,4.4),(0,-20,4.6),20,.05,(0,-27,4))
@S(22.0)
def _(t,T,u):
    vtown("day",T); [A[n].walk((x,-20+i%2*2-t*2.2-(i//3)*3,.1),0,T+i*.3,7,26,face="ok_flat") for i,(n,x) in enumerate((("Grey",-4.6),("Flannel",4.6),("Orange",-2),("Denim",2.2)))]
    y=mix(-14,-30,ease(u)); K.walk((0,y,.1),0,T,9,34,face="ok_flat"); cam((-.8,y-9.5,4),(0,y,4.4),mix(17,22,ease(u)),.08,(0,y,4.6))
@S(23.68)
def _(t,T,u): vtown("day",T); K.pose((0,-30,.1),mix(-24,10,ease(t*1.6)),"smirk" if t>.5 else "smile",arms=((120*ease(t*4),20),(120*ease(t*4),20)),T=T); sparks((0,-30,5),T,1.8,2.6,10); cam((.3,-35.6,5.6),(0,-30,5.5),23,.08,(0,-30.6,5.4))
@S(24.95)
def _(t,T,u): vtown("day",T); y=-22-6*min(t,.9); s=t>.9; K.walk((0,y,.1),0,T,9,34,face="ok_flat") if not s else K.pose((0,y,.1),0,"unsure",arms=((6,14),(6,14)),lean=-7*hyp(t-.9,7,18)); [A[n].walk((x,-14-t*3,.1),0,T+i,8,30,face="ok_flat") for i,(n,x) in enumerate((("Grey",-3.6),("Orange",3.8)))]; cam((3.6,-37.5,2.2),(0,y,3.6),20,.07,(0,y,4))
@S(26.5)
def _(t,T,u): vtown("day",T); e=ease((t-.2)*2.2); K.pose((0,-30,.1),0,"mad_flat" if t>.7 else "unsure",arms=((6,12),(6,12)),head=(44*e,0,6*(1-e))); cam((mix(1.4,.3,e),-36.6+.5*u,mix(4.4,2.6,e)),(0,-30,mix(4.8,6,e)),20,.08,(0,-30.4,5))
@S(27.75)
def _(t,T,u): vtown("day",T); k=1+.1*hyp(t-.7,7,30)*(t>.7); K.pose((0,-30,.1),0,"yell" if t>.68 else "mad~",arms=((60+100*ease((t-.6)*8),30),(60+100*ease((t-.6)*8),30)),head=(48,0,0),sq=k,T=T); folk((("Dad",-4.4,-24,0,"shocked",DN),("Pink",4.6,-23,0,"shocked",DN)),head=(-10,0,0)); cam((.4,-36.2,mix(15,12.6,ease(t*1.2))),(0,-30.2,3.4),20,.08,(0,-30.2,5.4),.12*(t>.7)*math.exp(-3*(t-.7)),T)
@S(28.95)
def _(t,T,u): vtown("day",T,0); b=1 if .62<t<.7 else 0; [put(VC[i],(x+(26*ease((t-.05)*5)*(1 if x>0 else -1)),y,z-6*ease((t-.05)*5)),(0,0,i*40),s) for i,(x,y,z,s) in enumerate(((-24,150,80,2.6),(26,152,78,2.6),(-60,160,120,2.4),(62,165,56,2.4)))]; skyeyes((0,140,92),8,(.5*sin(t*9) if t>.45 else 0,-.6),b,1); cam((0,-10,6),(0,150,88),24,.01,(0,150,88),.0,T)
@S(29.95)
def _(t,T,u): vtown("day",T); K.pose((0,-30,.1),0,"mad~" if t<.8 else "smug",arms=((150,-6),(10,30)),head=(46,0,0),lean=-6,T=T); [put(VC[i],(x,y,z),(0,0,i*40),.5) for i,(x,y,z) in enumerate(((-6.5,-34,17),(7.5,-27,16)))]; cam((1.0,-37.5,20-1.4*u),(0,-30.2,2.6),21,.07,(0,-30.2,5.4))
# ================================================================= part 2: the kid does not listen
@S(31.3)
def _(t,T,u): vtown("day",T); x=mix(0,-4.4,ease(t/1.7)); K.pose((x,-28,.1),50,"mad_flat",arms=((60,60+20*sin(T*18)),(60,60-20*sin(T*18))),legs=(26,-22),lean=-22,roll=-18+4*sin(T*30),T=T); sparks((x-1,-28,.5),T,1.7,5,18); cam((1.2,-39,4),(-1.4,-28,3.8),20,.07,(x,-28,4),.04,T)
@S(33.3)
def _(t,T,u): vtown("day",T); e=back(t/.25); K.pose((0,-30,.1),0,"smug",arms=((30,24,-10),(30,24,-10)),head=(6,12*sin(t*9)*(t<.7),0),sq=1-.12*hyp(t,9,26)); cam((-.8,-38+.4*u,4.2),(0,-30,4.5),20,.08,(0,-30.5,4.6),.2*math.exp(-9*t),T)
@S(34.7)
def _(t,T,u): vtown("day",T); K.pose((0,-30,.1),14*sin(T*6),"wobble" if t>.3 else "ok_o",arms=((14,30),(14,30)),head=(6,0,18*sin(T*7)),roll=6*sin(T*5)); sparks((0,-30,4.2),T*1.6,1.7,2.6); area(1,(0,-34,12),(0,-30,4),2600,(1,.8,.3),2); cam((.5,-36.6+.5*u,4.8),(0,-30,5),21,.09,(0,-30.4,5),0,T,5*sin(T*3))
@S(36.95)
def _(t,T,u): vtown("day",T); e=back((t-.1)/.3); K.pose((0,-30,.1),0,"mad_flat",arms=((82*cl(e),0,60*e),(64*cl(e),0,56*e)),head=(-4,0,0),legs=(0,14*abs(sin(T*9))*0)); cam((0,-37.8+.6*u,4),(0,-30,4.5),20,.08,(0,-30.8,4.4))
@S(38.2)
def _(t,T,u): vtown("day",T); K.pose((0,-30,.1),180,"ok_o",arms=DN,head=(20*ease(t*2),0,0)); e=ease(t/1.0); put(PIE,(0,30,mix(60,30,e)),(66,0,T*50),mix(.6,2.3,e)); [put(VC[i],(x,y,z),(0,0,i*40),1.6) for i,(x,y,z) in enumerate(((-30,70,60),(32,74,52)))]; cam((1.8,-40,2.6),(0,-10,mix(10,12,u)),17,.05,(0,-30,4))
@S(39.45)
def _(t,T,u): vtown("day",T); e=(t/1.65)**1.5; p=L((0,34,28),(0,-20,6.4),e); put(PIE,p,(70,0,T*160),1.25); K.pose((0,-32,.1),180,"shocked",head=(12,0,0),arms=((20,24),(20,24))); cam((2.6,-42,4.2),(0,-20,mix(9,6,u)),19,.05,p,.05+.12*u,T)
@S(41.1)
def _(t,T,u):
    vtown("day",T); e=t/.55; K.pose((0,-32,.1-1.6*ease(t*6)),0,"scared_flat" if t<.6 else "smirk",arms=((150,-12),(150,-12)) if t<.62 else DN,legs=(80*ease(t*6),80*ease(t*6)),head=(-14,0,0),up=-.2); MA.pose((1.0,-23+.8*ease((t-.2)*5),.1),0,"ok_o" if t<.22 else "shock_o",arms=DN if t<.22 else ((100,60),(100,60)),lean=-16*ease((t-.22)*8),T=T)
    if t<.22: put(PIE,L((0,-40,6),(1,-25,5),t/.22),(-70,0,T*160),.9)
    else: put(MESS,(1,-23.5,3.8),(0,0,0),1.15)
    cam((-1.2,-43,4),(.4,-28,4),20,.06,(0,-30,4),.35*math.exp(-7*(t-.22)) if t>.22 else 0,T)
@S(42.0)
def _(t,T,u): vtown("day",T); MA.pose((0,-30,.1),0,"blink" if .3<t<.42 else "meh",arms=((10,20),(10,20)),head=(0,0,3)); put(MESS,(0,-30.15,4.0),(0,0,0),1.12); put(PILE2,(0,-30,7.0-.35*t),(0,8*t,0),1); cam((.4,-36.6,4.8),(0,-30,5),21,.09,(0,-30.8,4.8))
@S(42.75)
def _(t,T,u): vtown("day",T,0); [put(VC[i],(x,y,z),(0,0,i*40),s) for i,(x,y,z,s) in enumerate(((-54,150,74,2.6),(56,152,70,2.6),(-62,160,124,2.4),(16,160,48,2.8)))]; skyeyes((0,140,92),8,((-1 if t<.35 else 1 if t<.75 else 0)*.7,-.5),1 if .72<t<.8 else 0,1); cam((0,-10,6),(0,150,88),26,.01,(0,150,88))
@S(44.1)
def _(t,T,u): vtown("day",T); e=back(t/.3); K.pose((0,-30,.1),0,"mad~",arms=((112*e,-8),(10,24)),head=(24,0,-4),lean=5,T=T); cam((-1.6,-38.4+.7*u,2.6),(0,-30,5),20,.08,(0,-31,5))
@S(45.85)
def _(t,T,u): vtown("day",T); K.pose((0,-30,.1),-8,"mad~",head=(16,0,0),arms=((60,10),(60,10)),T=T); cam((.8,-35.2+.8*u,4.6),(0,-30,5.2),22,.1,(0,-30.7,5.1))
@S(46.88)
def _(t,T,u):      # flashes of the other towns
    f=int(t/.28); t2=t-f*.28
    if f==0: town("day"); snowfall((0,-22,0),T,1.4); K.pose((0,-30,0),0,"joy",arms=UP); cam((1,-38,4),(0,-29,4.8),19,.07,(0,-30,4.5))
    elif f==1: town("night"); snowfall((0,-22,0),T); lampsN(130); TALL.pose((0,2,-1),0,8,(-20,0,0),T=T); K.pose((0,-31,0),180,"shocked",head=(26,0,0)); cam((.6,-41,2),(0,-10,18),15,.05,(0,-31,4))
    else: vtown("day",T); put(VEND,(-3.4,-26,.1)); K.pose((1.6,-29,.1),20,"joy",arms=UP); cam((0,-40,4),(-.6,-27,4.8),20,.07,(0,-28,4.5))
    flash(t2,1.2,14)
@S(47.72)
def _(t,T,u): vtown("rip",T); [put(o,(o.location.x*.7,o.location.y-40,o.location.z-14),(0,0,T*8+i*30),2.2) for i,o in enumerate(VC)]; e=ease(t/1.2); sun(mix(3.4,1.1,e),(1,.8,.8),(52,8,38),.05); skyc_(mix(0,1,e)); folk((("Flannel",-6.8,-24,170,"ok_o",DN),("Green",6.8,-20,190,"ok_o",DN)),head=(30,0,0)); K.pose((0,-31,.1),180,"shocked",head=(26,0,0),arms=((10,18),(10,18))); cam((0,-43+1*u,2.4),(0,-10,13),16,.04,(0,-31,4),.03*e,T)
@S(49.1)
def _(t,T,u): vtown("rip",T,0); K.pose((0,-30,.1),0,"dread" if t>.4 else "ok_o",head=(34,0,0),arms=((12,16),(12,16))); folk((("Dad",-3.7,-26,0,"shocked",DN),("Orange",3.7,-26,0,"shocked",DN)),head=(34,0,0)); point(0,(0,-40,20),9000*ease(t),(.7,.45,1),2); cam((0,-37.4+.6*u,2.6),(0,-29,6),19,.07,(0,-30.4,5))
# ================================================================= part 3: he comes down
@S(50.35)
def _(t,T,u):      # a giant hand comes down behind the school
    vtown("rip",T); e=ease(t/.55)**2; waist(T); NR.pose((-26,140,mix(150,-26,e)),35,0,"open",((38,40,60),(38,40,60)),(14,14),head=(-22,0,0),book=88,T=T); [setattr(o,"hide_render",True) for o in NR.all if o is NR.cloak]; area(1,(-120,20,150),(0,150,60),900000,(.62,.5,1),40); folk((("Pink",-3.4,-24,165,"shocked",((60,40),(60,40))),("Grey",3.6,-26,195,"shocked",((60,40),(60,40)))),head=(26,0,0)); K.pose((0,-31,.1+.8*abs(hyp(t-.55,6,16))*(t>.55)),180,"shocked",head=(26,0,0),arms=((20,30),(20,30))); cam((1,-44,2.6),(0,20,24),15,.03,(0,-31,4),.9*math.exp(-5*(t-.52)) if t>.52 else 0,T)
@S(51.45)
def _(t,T,u): vtown("rip",T,0); e=out((t-.7)/.9); rip((0,330,250),max(.5,300*e)); area(0,(0,300,200),(0,0,0),1200000*e,(.8,.6,1),40); [put(VC[i],(x*(1+.5*e),y,z),(0,0,i*40+T*10),2.6) for i,(x,y,z) in enumerate(((-70,220,150),(76,215,160),(-60,220,250),(66,210,90)))]; flash(t-.72,1.6,5); cam((0,-34,4),(0,330,mix(170,215,u)),16,.01,(0,300,200),.35*(t>.7)*math.exp(-3*(t-.7)),T)
@S(52.98)
def _(t,T,u):      # everything stands still
    vtown("rip",T,0); area(0,(0,120,90),(0,-20,0),500000,(.75,.55,1),40); f=t>.0; put(BUS,(-2.2,-8,1.6),(0,-16,28)); put(DOG,(1.2,-14.6,4.8),(20,0,28)); put(CAKE,(4.4,-30.6,5.4),(40,30,0)); A["Baker"].pose((4.4,-28,.1),20,"shocked",arms=((120,10),(120,10)),head=(10,0,0)); A["Denim"].pose((-4.2,-26,2.6),-30,"scream",arms=((150,60),(150,60)),legs=(40,-40),roll=-24); A["Stripe"].pose((-1.2,-21,.1),0,"shocked",arms=((40,5),(-40,5)),legs=(-34,34)); A["Teacher"].pose((5.6,-16,12),30,"scream",arms=((90,80),(90,80)),roll=20); K.pose((.4,-32.5,.1),0,"unsure",head=(4,mix(-34,34,ease(u)),0)); cam((mix(-5,4,u),-43,4.6),(0,-26,5),18,.05,(0,-30,4))
@S(54.85)
def _(t,T,u): vtown("rip",T); waist(T); rip((0,330,270),300); body("open",T=T,head=(-22,0,0),book=88); K.pose((0,-34,.1),180,"shocked",arms=((10,22),(10,22)),head=(24,0,0)); folk((("Baker",-6.6,-24,150,"shocked",((20,30),(20,30))),("Pink",6.4,-20,200,"shocked",UP)),head=(26,0,0)); e=ease(u); cam((.8,-47,2.6),(0,40,mix(8,33,e)),15,.02,(0,-34,4))
@S(56.65)
def _(t,T,u): vtown("rip",T,0); rip((0,330,215),300); body("open",p=(0,215,-40),k=27,T=T,head=(-10,0,0),book=88,arms=((30,mix(20,60,ease(u)),30),(30,mix(20,60,ease(u)),30))); cam((mix(-50,40,ease(u)),30,96),(mix(-14,12,ease(u)),215,100),26,.02,(0,185,100))
@S(58.35)
def _(t,T,u): vtown("rip",T,0); rip((0,330,215),300); e=back((t-1.42)/.5) if t>1.42 else 0; body("open" if t<1.95 else "angry" if False else "open",p=(0,215,-40),k=27,T=T,head=(mix(-34,-8,ease((t-.4)/1.2)),0,0),book=mix(86,12,cl(e) if e<1 else e)); point(0,(0,170,165),260000*cl(e),(1,.85,.6),8); cam((0,mix(-10,-20,u),mix(110,122,ease(u))),(0,215,mix(120,152,ease(t/1.4))),mix(26,32,ease(u)),.02,(0,190,165))
@S(60.8)
def _(t,T,u): vtown("rip",T); waist(T); rip((0,330,270),300); e=back(t/.6); body("open",T=T,arms=((38,20+58*e,60),(38,20+58*e,60)),head=(-20,0,6*sin(t*2))); K.pose((0,-34,.1),180,"shocked",arms=((10,22),(10,22)),head=(24,0,0)); flash(t,1,6); cam((-2,-47+2*u,2.8),(0,40,33),15,.02,(0,-34,4),.25*math.exp(-6*t),T)
@S(62.95)
def _(t,T,u): vtown("rip",T,0); rip((0,330,230),300); e=ease(t/1); body("open",p=(0,mix(215,150,e),mix(-40,-70,e)),k=27,T=T,head=(mix(-10,-34,e),10*sin(t*1.5),8*e),arms=((60,40,30),(66,34,40)),lean=mix(0,24,e)); cam((0,-20,70),(0,mix(215,120,e),mix(150,112,e)),24,.02,(0,120,110))
@S(64.1)
def _(t,T,u): vtown("rip",T,0); K.pose((0,-30,.1),0,"unsure" if t<.7 else "shock_flat",head=(20,-10*sin(t*2),8),arms=((130*ease((t-.2)*4),-20),(6,10))); point(0,(-3,-37,8),700,(.7,.5,1),1); cam((-.6,-36.6+.5*u,4),(0,-30,5.1),21,.09,(0,-30.6,5))
# ================================================================= part 4: worlds and styles
@S(65.55)
def _(t,T,u):      # blocks: houses fall into place
    vtown("day",T); iV.hide_render=False
    for i in range(12): z=max(0,30-120*max(0,t-.12-i*.07)**2); x=(i%4-1.5)*2.05; put(BLK[i],(x,-27,1.0+(i//4)*2.02+z),(0,0,0),1)
    K.pose((0,-33,.1),0,"joy" if t>1 else "smile",arms=UP if t>1 else DN,sq=1-.1*hyp(t-1,8,26)*(t>1)); cam((1.4,-42.5,3.6),(0,-29,4.3),19,.06,(0,-32,4),.06,T)
def fall(t,T,k=1.0,x=0,z=0,face="gasp",yaw=24,amp=1): sc.render.film_transparent=True; world((.8,.85,1),.75); sun(3.2,(1,.95,.88),(48,10,30),.1); w=sin(T*13)*amp; K.pose((x,0,z+.25*sin(T*5)),yaw+16*sin(T*2.1),face,arms=((118+26*w,46),(94-26*w,62)),legs=(40*sin(T*9),-36*sin(T*9)),head=(8,-10,4*w),lean=18+6*sin(T*2),roll=-16+14*sin(T*1.7)); cam((0,-7.6/k,3.5),(0,0,3.0),20,.0001)
@S(67.28,"paper")
def _(t,T,u): sc.render.film_transparent=True; world((.8,.85,1),.75); sun(3.2,(1,.95,.88),(48,10,30),.1); K.pose((0,0,0),14*sin(T*4),"joy",arms=((160+14*sin(T*12),20),(160-14*sin(T*12),20)),up=.2*abs(sin(T*9))); cam((0,-9.6,3.4),(0,0,3.2),20,.0001)
@S(68.53)
def _(t,T,u): q=clayworld(T); n=q*12; CK.pose((0,0,1.0+.3*abs(sin(q*8))),12*sin(q*4),((150+20*sin(q*12),24),(150-20*sin(q*12),24)),(16*sin(q*9),-16*sin(q*9)),(4,0,6*sin(q*7))); cam((.3,-8.4,3.9),(0,0,4.0),17,.05,(0,-1,4))
@S(69.98)
def _(t,T,u): void(False); e=back(t/.6); NR.pose((0,26,-22),4.4,0,"open",((64,34,-10),(64,34,-10)),(34,34),head=(-6,0,5*sin(t*1.3)),T=T); area(1,(-20,-10,26),(0,20,8),9000,(1,.86,.7),8); q=max(.001,e); isle("green",(-7.0,8.5,2.2+.4*sin(T*2)),.040*q,(14,0,T*26)); isle("snow",(7.0,8.5,2.2+.4*sin(T*2+2)),.040*q,(14,0,-T*26)); cam((0,-16,8),(0,20,8.2),17,.03,(0,10,6))
@S(72.0)
def _(t,T,u): void(False); g=t<.68; isle("green" if g else "snow",(0,0,0),.1,(0,0,T*14)); K.pose((0,-3.4,.02),0,"smile",k=.0001); cam((mix(-3,3,u),-19,8.4-1.2*u),(0,0,.6),20,.12,(0,-3,.8)); point(0,(6,-10,10),1400,(1,.85,.65),2)
@S(73.4)
def _(t,T,u): void(False); d=mix(26,18,ease(u)); isle("green",(-d*.62,0,-d*.62),.13,(24,18,T*8)); isle("snow",(d*.62,0,d*.62),.13,(204,18,T*8)); point(0,(0,-6,1),2600*u,(1,.7,.4),2); cam((0,-33,2),(0,0,.6),18,.05,(0,-2,0),.02*u,T)
@S(75.15)
def _(t,T,u): void(False); e=cl(t/1.08)**2.4; d=mix(18,3.6,e); isle("green",(-d*.62,0,-d*.62),.13,(24,18,T*8)); isle("snow",(d*.62,0,d*.62),.13,(204,18,T*8)); h=t-1.08; point(0,(0,-6,1),2600+30000*e,(1,.7,.4),2); (put(HALO,(0,0,0),(0,0,0),7*(1-h/.14)+.1) if 0<h<.14 else None); burst_(h); flash(h,3.4,5) if h>0 else None; cam((0,-33+3*u,2),(0,0,.6),18,.05,(0,-2,0),.1*e+(.9*math.exp(-4*h) if h>0 else 0),T)
def burst_(h):
    if h>0:
        for i,o in enumerate(SPK): a=i*2.4; r=(6+(i*5)%9)*out(h/.8)*1.5; put(o,(r*cos(a),-3-(i%4),r*sin(a)*1.2),(T_:=h*400+i*30,h*300,0),max(.05,(3.2-2.6*h)))
def lampsN(E=240,ids=range(4)):
    for j,i in enumerate(ids): point(j,(*LAMPS[i],6.2),E)
@S(76.95)
def _(t,T,u): town("night"); snowfall((0,-22,0),T*1.3,1.7); lampsN(170); flash(t,2.2,6); w=sin(T*22)*3; TALL.pose((0,-6,-3),w*.4,14,(-26+w*.5,0,0),(((14,-9,34),)*2),T=T); [put(SCAP[i],p,(0,0,i*50),s) for i,(p,s) in enumerate((((0,0,5.5),3.1),((-2.9,.2,17),1.5),((2.9,.2,17),1.5)))]; K.pose((0,-31,.0),180,"shocked",head=(30,0,0),arms=((14,18),(14,18))); area(1,(-30,-50,34),(0,-10,30),26000,(.62,.72,1),12); cam((1,-43.5,1.8),(0,-10,mix(15,20,ease(u))),15,.04,(0,-31,4))
@S(78.6)
def _(t,T,u):
    vtown("day",T); put(VEND,(-1.4,-26,.1),(0,0,3*sin(T*40)*(math.sin(t*9)>.3)),1.05)
    for i in range(4):
        h=t-.25-i*.36
        if h>0: e=cl(h/.42); q=(-5.4,-1.8,1.8,5.4)[i]; A["C%d"%(i+1)].pose((mix(-2,q,e),mix(-28.5,-31.5-abs(q)*.1,e),.1+4*sin(e*3.14)*(e<1)+.4),mix(300,-q*3,e),"joy",arms=UP if e<1 else ((60+90*(i%2),20),(150,20)),sq=1-.16*hyp(h-.42,9,28)*(h>.42),k=.94)
    cam((1.2-.8*u,-43,4.6),(0,-28,5),18,.06,(0,-30,4.5))
@S(80.5)
def _(t,T,u):
    vtown("day",T); put(VEND,(2.5,-24,.1),(0,0,0),1)
    for i,(x,y) in enumerate(((-4.6,-30),(-1.6,-31.4),(1.6,-31.4),(4.6,-30))):
        ch=abs(sin(T*9+i*1.3)); A["C%d"%(i+1)].pose((x,y,.1),-x*2,"happy_talk" if ch>.5 else "happy_flat",arms=((8,8),(92+14*ch,-16)),head=(4-4*ch,0,5*sin(T*3+i)),T=T); a=rad(-x*2); put(SNK[i%3],(x+.62,y-2.15,4.15+.3*ch-.75),(0,8,-x*2),.9)
    cam((.8*sin(t),-40.4+.6*u,4.5),(0,-30,4.4),18,.07,(0,-31.6,4.5))
@S(82.55)
def _(t,T,u): void(False); e=cl(t/1.35)**2.2; h=t-1.35; d=mix(20,3.4,e); put(HALO,(0,0,0),(0,0,0),7*(1-h/.14)+.1) if 0<h<.14 else None; burst_(h); isle("green",(0,0,-d*.5-.6),.13,(0,0,T*40)); isle("snow",(0,0,d*.5+.6),.13,(180,0,T*40)); flash(h,2.4,5) if h>0 else None; point(0,(0,-12,0),2600+16000*e,(1,.75,.45),2); cam((0,-33,5),(0,0,.4),18,.05,(0,-4,0),.06*e+(.8*math.exp(-5*h) if h>0 else 0),T)
@S(84.45)
def _(t,T,u): void(False); put(IG_,(0,0,.2),(0,0,T*40),.14); put(IS_,(0,0,-.1),(180,0,T*40),.14); point(0,(0,-14,8),4600,(1,.8,.5),3); sparks((0,0,-6),T*.8,9,14); cam((3*sin(t),-31+2*u,mix(12,-4,ease(u))),(0,0,0),19,.05,(0,-6,0))
@S(85.7)
def _(t,T,u): void(False); NR.pose((0,26,-22),4.4,0,"angry",((74,10,40),(74,10,40)),(50,50),head=(-10,0,-4),T=T); area(1,(14,-10,0),(0,20,14),7000,(1,.6,.4),6); cam((0,mix(-6,0,ease(u)),11),(0,24,13.4),24,.04,(0,19,13.6))
@S(86.5)
def _(t,T,u):      # a door in a door in a door
    void(False); z=(t*1.5)%1; n0=int(t*1.5)
    for i in range(12): s=1.55**(3.4-i+z); put(FRM[(i-n0)%6*2+(i//6)],(0,40-s*2.2,-3.6*s),(0,0,0),s)
    K.pose((0,30,-1.1),t*200,"gasp",arms=((120,60),(120,60)),lean=10,k=.42); area(1,(-6,10,8),(0,30,0),1500,(1,.86,.7),5); cam((0,0,0),(0,40,0),20,.0005,30,0,T,16*t)
@S(87.7,"pixel")
def _(t,T,u): fall(t,T,.86,face="joy")
@S(88.92,"paper")
def _(t,T,u): fall(t,T,.86,face="happy_talk",yaw=-20)
@S(89.8,"comic")
def _(t,T,u): fall(t,T,.86,face="yell",yaw=10)
@S(91.1)
def _(t,T,u): vtown("sun_",T); e=back((t-.55)/.3) if t>.55 else 0; put(BLK[0],(0,-30,1),(0,0,0),1.6); put(BLK[1],(-2.6,-29,.5),(0,0,20),1.2); put(BLK[2],(2.7,-29,.6),(0,0,-16),1.3); K.pose((0,-30,2.65),0,"joy" if t>.55 else "yell",arms=((mix(170,64,cl(e)),8),(8,40)),lean=4,T=T); put(FLAG,(1.6,-32.2,mix(9,2.0,cl(e))),(0,6*sin(T*5),6*sin(T*4)),1); folk((("Pink",-5.8,-25,-20,"joy",UP),("Dad",5.9,-24,20,"joy",UP),("Knit",-3.4,-21,0,"joy",UP),("Rainbow",3.6,-20,0,"joy",UP))); cam((-1.2,-41+.8*u,3.4),(0,-30,6.0),19,.06,(0,-31,6),.2*math.exp(-7*(t-.7)) if t>.7 else 0,T)
# ================================================================= part 5: the hundred doors
def nar(eye="open",p=(0,40,-20),k=5.6,**q): NR.pose(p,k,0,eye,q.pop("arms",((50,50,30),(50,50,30))),q.pop("curl",(18,18)),T=NOW[0],**q); area(1,(-18,4,34),(0,40,14),15000,(1,.84,.66),10)
@S(92.95)
def _(t,T,u): void(); e=back((t-.35)/.5); nar("open",arms=((40,30+50*e,40),(40,30+50*e,40)),head=(-6,0,0)); doors(T,t-.45,.009); K.pose((0,-3,0),180,"ok_o",head=(14,0,0),arms=((10,16),(10,16))); flash(t-.45,.8,6); cam((0,mix(-18,-27,ease(u)),mix(4,9,ease(u))),(0,20,mix(8,12,u)),15,.03,(0,-3,4))
@S(94.2)
def _(t,T,u): void(); doors(T); K.pose((0,0,0),0,"shocked",head=(20,30*sin(t*3),0),arms=((14,24),(14,24))); a=mix(-.7,.5,u); cam((13*sin(a),-13*cos(a),2.4),(0,0,6.4),16,.05,(0,0,4))
def shutdoor(o,rot=0,s=1,p=(0,0,0)): put(o,p,(0,rot,0),s)
@S(95.4)
def _(t,T,u): void(); doors(T); w=sin(T*34)*(sin(T*7)>-.3); shutdoor(AJAR,2.6*w,1+.02*w,(0,0,0)); DOOREYE(T); cam((2.8,-11+1.6*u,4.2),(.3,0,4.2),20,.06,(0,-.6,4),.03,T)
@S(97.25)
def _(t,T,u): void(); doors(T); kn=[1.15,1.45,1.75]; b=sum(math.exp(-16*(t-k))*(t>=k) for k in kn); put(SHUT[1],(0,-.7*b,0),(5*b,0,0),1+.03*b); K.pose((-3.4,-3.4,0),-120,"scared_flat",arms=((30,-20),(30,-20)),lean=-6-6*b,head=(4,0,0)); cam((1.8,-12.6,4),(-.6,-1,4.0),20,.06,(0,-.8,4),.2*b,T)
@S(99.5)
def _(t,T,u): void(); doors(T); put(KDOOR,(0,2,0),(0,0,0),1.12); area(2,(0,-10,14),(0,2,5),1500,(1,.8,.5),3); sparks((0,1,0),T*.5,4,10,20); cam((mix(1.6,0,ease(u)),mix(-16,-9.2,ease(u)),mix(3.2,5.6,ease(u))),(0,2,mix(4.8,6.0,ease(u))),20,.06,(0,1.4,5.6))
@S(101.8)
def _(t,T,u): void(); doors(T); put(KDOOR,(3.6,3,0),(0,0,0),1); K.pose((-1.4,-2,0),4,"unsure" if False else "ok~",arms=((100,46),(6,10)),head=(16,-6,0),T=T); cam((-.4,-10.6+.6*u,3.6),(.4,0,4.8),19,.06,(-1.4,-2.6,4.7))
@S(103.6)
def _(t,T,u): void(); doors(T); nar("shut" if .0<t<.35 or t>1.3 else "angry",p=(0,30,-16),k=4.6,head=(-14,10*sin(t*5)*(t<1),0),arms=((46,30,40),(46,30,40)),curl=(20,30)); cam((0,-1,14),(0,28,17),23,.04,(0,24,17))
@S(105.55)
def _(t,T,u): void(); doors(T); K.pose((0,0,0),mix(-40,40,ease(t/1.3)),"ok_o",head=(10,mix(-20,20,ease(t/1.3)),0),arms=((8,12),(8,12))); point(0,(5*sin(t*3),-6,6),700,(.5+.5*sin(t*4),.6,1),1); cam((1,-8.6+.4*u,3.4),(0,0,4.8),19,.07,(0,-.6,4.7))
@S(107.0)
def _(t,T,u): void(); doors(T); K.pose((0,0,0),mix(120,0,ease(t*2.6)),"unsure",head=(40*ease((t-.3)*3),0,0),arms=DN); point(0,(0,-6,11),700,(1,.85,.8),1); cam((.6,-6.4,11.6-.6*u),(0,0,3.8),21,.07,(0,-.3,5.2))
@S(108.25)
def _(t,T,u): void(); doors(T); K.pose((0,0,0),-6,"sad~" if t<1.4 else "mad~",head=(20,0,4),arms=((40,14),(40,14)),T=T); cam((-.8,-7.2+.6*u,3.7),(0,0,4.9),20,.08,(0,-.6,5))
@S(109.75)
def _(t,T,u): void(); doors(T); nar("wide",p=(0,30,-16),k=4.6,head=(-12,0,0),arms=((30,16,20),(30,16,20))); cam((0,-1+1*u,14),(0,28,18),24,.04,(0,24,17))
@S(110.6)
def _(t,T,u): void(); doors(T); e=ease((t-.35)/.32); nar("wide" if t<.4 else "shut",p=(0,30,-16),k=4.6,head=(-12,0,0),book=mix(12,88,e),arms=((30,16,20),(30,16,20))); cam((0,0,14),(0,28,18),24,.04,(0,24,17),.25*math.exp(-9*(t-.67)) if t>.67 else 0,T)
@S(111.85)
def _(t,T,u): void(); e=ease(t/.8); nar("angry",p=(0,32,-17),k=5,head=(-18,0,0),book=mix(88,14,back(t/.4)),arms=((60,70*e,30),(mix(30,150,e),10,60)),lean=8*e); K.pose((0,-3,0),180,"dread",head=(22,0,0),arms=((20,30),(20,30)),lean=-10*e); area(2,(0,20,-4),(0,30,18),7000,(1,.4,.3),4); cam((1,-13,2.6),(0,20,mix(9,13,e)),16,.04,(0,-3,4),.05*e,T)
@S(113.55)
def _(t,T,u):      # one big push, into the door
    void(); doors(T); h=t-.45; put(DOORT[3],(7.5,7,0),(0,0,-20),1.6); e=ease((h+.16)/.2); NR.pose((-3,23,-18),4.4,0,"angry",((20,30,0),(mix(118,64,e),mix(10,-26,e),90)),(20,6),head=(-20,0,0),lean=6*e,T=T); area(1,(-14,-2,26),(0,18,10),8000,(1,.84,.66),8)
    q=ease(h/.45); p=L((0,-1.5,0),(7.4,6.8,4),q) if h>0 else (0,-1.5,0); K.pose((p[0],p[1],p[2]+(3*sin(q*3.14) if h>0 else 0)),0,"scream" if h>0 else "scared_flat",arms=((90+60*sin(T*20),70),(90-60*sin(T*20),70)) if h>0 else ((60,20),(60,20)),head=(0,0,0),roll=h*800 if h>0 else 0,k=1-.6*ease((h-.3)/.2) if h>0 else 1); flash(h-.47,3.5,7); cam((-1.5,-15,5),(2.2,2,5.2),16,.04,(0,0,4),.3*math.exp(-6*h) if h>0 else 0,T)
@S(114.85,"paper")
def _(t,T,u): fall(t,T,.95)
@S(117.0)
def _(t,T,u): q=clayworld(T); CK.pose((.5*sin(q*3),0,1.0+.4*sin(q*5)),16+24*sin(q*2.3),((110+28*sin(q*13),50),(80-28*sin(q*13),70)),(44*sin(q*9),-40*sin(q*9)),(8,-10,8),14,-14+16*sin(q*2)); cam((.3,-8.2,3.9),(0,0,4.0),17,.05,(0,-1,4),.0,T,8*sin(t*2))
@S(119.05,"pixel")
def _(t,T,u): fall(t,T,.95,face="scream")
@S(122.0,"comic")
def _(t,T,u): fall(t,T,.95,face="yell",yaw=0)
for i,(tt,st) in enumerate(((123.6,"paper"),(123.95,None),(124.25,"pixel"),(124.55,"comic"))):
    if st: S(tt,st)(lambda t,T,u: fall(t,T,1.25,face="shocked"))
    else:
        @S(tt)
        def _(t,T,u): q=clayworld(T); CK.pose((0,0,1),20,((110+28*sin(q*13),50),(80-28*sin(q*13),70)),(44*sin(q*9),-40*sin(q*9)),(8,-10,8),14,-14); cam((.2,-6.6,4),(0,0,4.3),18,.05,(0,-1,4))
def deep(T): VOID.hide_render=False; world((.2,.17,.5),.8); sun(1.8,(1,.88,.74),(46,8,34),.08); doors(T*2.2)
@S(124.83)
def _(t,T,u): deep(T); flash(t,1.6,8); w=sin(T*13); K.pose((0,0,2),T*140%360 if t<.45 else 10,"wobble",arms=((118+26*w,46),(94-26*w,62)),legs=(40*sin(T*9),-36*sin(T*9)),lean=14,roll=12*sin(T*3)); area(1,(-8,-10,14),(0,0,5),900,(1,.86,.7),4); cam((0,-8.6,5.2),(0,0,5.2),19,.07,(0,-.4,5.2))
# ================================================================= part 6: the page
@S(126.1)
def _(t,T,u): void(); doors(T); w=sin(t*5); nar("open" if t<.75 else "wide",p=(0,30,-16),k=4.6,head=(-26*ease(t*3),16*w,0),arms=((78,10,80),(78,10,80)),curl=(4,4)); cam((0,-3,13),(0,26,14.5),19,.04,(0,22,15))
@S(127.7)
def _(t,T,u):      # the kid tears a page out
    void(False); NR.pose((0,26,-22),4.4,0,"wide",((30,30,0),(30,30,0)),(10,10),head=(-4,0,4*sin(T*20)),T=T); h=t-.95; area(1,(-10,-4,22),(0,20,13),5000,(1,.86,.7),6)
    p=(3.2,14.0,10.4) if h<0 else L((3.2,14.0,10.4),(6.5,5,2.5),ease(h/.7)); K.pose((p[0]+.2*sin(T*30)*(h<0),p[1],p[2]),150 if h<0 else 40,"mad_flat" if h<0 else "smirk",arms=((112,-6),(112,-6)) if h<0 else ((150,-4),(150,-4)),legs=(30+14*sin(T*16),-10) if h<0 else (30,-30),lean=0 if h<0 else 20,k=.62); put(PAPB,(3.3,15.6,14.6) if h<0 else (p[0],p[1]-.2,p[2]+4.6),(-14 if h<0 else 10,6*sin(T*24),-8 if h<0 else 20),.24 if h<0 else .2); flash(h,.6,9); cam((mix(5,3,u),2,12.6),(2.6,19,12.6),19,.03,(3,15,12.6),.2*math.exp(-7*h) if h>0 else .015,T)
@S(129.55)
def _(t,T,u): deep(T); K.pose((0,0,2+.2*sin(T*3)),8,"ok_flat" if t<.7 else "unsure",arms=((88,-22),(88,-22)),legs=(20*sin(T*3),-20*sin(T*3)),head=(-12,8*sin(t*5),0),lean=12,T=T); put(LISTB,(0,-2.3,5.0),(-24,0,188),.19); area(1,(-8,-10,14),(0,0,5),900,(1,.86,.7),4); cam((.5,-9+.5*u,6.6),(0,0,5.4),20,.07,(0,-.6,5.9))
def page_(T,z,y=-20,x=0,rot=0,name=False): VOID.hide_render=False; world((.6,.55,.8),.8); area(0,(-8,-22,14),(0,0,2),1500,(1,.9,.76),6); put(LIST if name else LIST0,(0,0,0),(0,0,0),1); cam((x,y,z),(x*.6,0,z-.2),21,.12,(0,-.4,z),0,T,rot)
YS=lambda i:8.5-17*(275+i*140)/1700
def stamps(ts,skip=()):
    for i,s in enumerate(STAMP[:8]):
        h=ts-i
        if h>0: k=1+1.6*(1-out(h/.35)) if h<.35 else 1; z=YS(i); put(s,(2.75+.25*sin(i*2.3),-.85*sin((z/17+.5)*math.pi*1.2)-.14,z),(0,7*sin(i*3.1),0),.92*k)
@S(131.0)
def _(t,T,u): page_(T,mix(6.4,1.2,ease(u)),mix(-15,-14,u),.4*sin(t),rot=-3)
@S(133.3)
def _(t,T,u): page_(T,mix(4.6,3.2,ease(u)),mix(-13.5,-9.4,ease(u)),mix(.8,1.5,u),rot=3)
@S(135.95)
def _(t,T,u): page_(T,2.0,-17,0,rot=0); stamps(t*17+.8 if t>.0 else 0); h=t%1; cam((0,-15.6+.8*u,2.2),(0,0,1.8),21,.10,(0,-.5,1.5),.3*math.exp(-4*t)+.08*(t<.5),T)
@S(137.0)
def _(t,T,u): page_(T,0); stamps(99); e=ease(u); z=mix(5,-6.0,e); cam((mix(.8,-.2,e),mix(-13.5,-11.5,e),z),(mix(.4,.3,e),0,z-.2),21,.10,(0,-.5,z))
@S(140.2)
def _(t,T,u): page_(T,0,name=True); stamps(99); k=mix(-10.5,-7.4,out(t*2.2)); cam((-.4,k,-6.6),(-.4,0,-7.0),21,.05,(0,-.35,-7.1),.12*math.exp(-6*t),T); area(1,(0,-9,-4),(0,0,-7),500,(1,.3,.25),3)
@S(141.05)
def _(t,T,u): void(); doors(T); nar("wide",p=(0,30,-16),k=4.6,head=(-10,6*sin(T*24)*.4,0),arms=((130,-24,90),(130,-24,90)),curl=(30,30)); cam((0,mix(-2,2,ease(u)),14),(0,28,17.4),23,.04,(0,24,17),.04,T)
@S(142.0)
def _(t,T,u): deep(T); e=ease((t-.15)*4); K.pose((0,0,2),0,"mad_flat",arms=((50,-20),(50,-20)),head=(mix(-26,2,e),0,0),lean=8); put(LISTB,(0,-2.0,3.7),(-30,0,184),.17); area(1,(-6,-10,3),(0,0,6),700,(1,.6,.5),3); cam((0,-6.8+.7*u,6.2),(0,0,6.6),21,.08,(0,-.6,6.8))
# ================================================================= part 7: the first Recursion
@S(143.0)
def _(t,T,u): town("night"); snowfall((0,-22,0),T,1.4); lampsN(150); z=max(0,18-75*t*t)*(t<.49); K.pose((0,-30,z-(1.2 if t>.49 else 0)),0,"scream" if t<.49 else "wobble",arms=((150,60),(150,60)) if t<.49 else ((90,70),(90,70)),legs=(80,84) if t>.49 else (20,-20),sq=1-.2*hyp(t-.49,8,24)*(t>.49)); [put(o,(1.6*math.cos(i*.9)*(1+3*h),-30+1.6*math.sin(i*.9)*(1+3*h),.2+5*h-9*h*h),(0,0,0),.5) for i,o in enumerate(PUFF) if (h:=t-.49)>0 and h<.7]; point(4,(-3,-36,6),420,(.8,.85,1),1); cam((-1.2,-40,3),(0,-30,3.6),19,.06,(0,-30,3),.4*math.exp(-6*(t-.49)) if t>.49 else 0,T)
@S(144.3)
def _(t,T,u): town("night"); snowfall((0,-22,0),T,1.4); lampsN(150); K.pose((0,-30,-.6),mix(-30,30,ease(u)),"scared_flat",arms=((40,-26),(40,-26)),head=(4,0,3*sin(T*30))); point(4,(3,-37,6),420,(.8,.85,1),1); cam((1,-44+2*u,6),(0,-22,6),18,.05,(0,-30,3))
@S(145.2)
def _(t,T,u): town("night"); snowfall((0,-26,0),T,1.4); lampsN(150); area(1,(-26,-56,30),(0,-14,24),20000,(.62,.72,1),10); b=ease((t-.95)/1.05); s=ease(t/.7); TALL.pose((0,mix(-10,-14,s),-3),0,mix(6,62,b),(mix(-10,34,b),0,8*b),((8-44*b,10,10),(12-44*b,10,10)),((mix(24,0,s),mix(20,0,s)),(0,0)),T=T); K.pose((0,-32,-.6),0,"scared_flat" if t<1 else "dread",arms=((40,-26),(40,-26)),head=(mix(0,16,ease((t-.9)*3)),0,3*sin(T*30))); cam((.6,-45,1.7),(0,-22,mix(9,15,ease(t/1.0))-3*b),14,.04,(0,-32,4),.25*math.exp(-6*max(0,t-.5))*(t>.5),T)
@S(147.55)
def _(t,T,u): town("night"); snowfall((0,-30,0),T,1.4); e=ease(u); area(1,(-10,-44,10),(0,-24,9),1500,(.7,.78,1),4); point(4,(0,-31,7),500,(1,.85,.5),1); TALL.pose((0,-9,-13),0,mix(98,108,e),(mix(74,84,e),0,10*sin(t*1.1)),((30,26,20),(30,26,20)),T=T); K.pose((0,-37.4,-1.2),180,"dread",head=(14,0,0),arms=((40,-26),(40,-26))); cam((mix(1.6,.4,e),mix(-47.5,-46,e),4.6),(0,-30,7.0),18,.07,(0,-31,7),.02,T)
END=150.1
# extra things used above
BLK=[prop(bx((0,0,0),(2,2,2),M(c,.4,coat=.3),bev=.12)) for c in ((232,72,72),(60,140,230),(90,186,96),(250,176,50),(160,96,220),(240,120,176))*2]
FRM=[prop(o) for i in range(6) for o in [door(*DC[i],None)]*1 for o in (o,link(o.copy()))]
dupT=prop(link(VP[0].copy())); PILE2=prop(ball((0,0,0),.8,CREAM,(1,1,.4))); PUFF=[prop(ball((0,0,0),1,SNOW)) for _ in range(7)]; SCAP=[prop(ball((0,0,0),1,SNOW,(1,1,.4),par=q)) for q in (TALL.neck,TALL.hip,TALL.hip)]
DE=[prop(ball((0,0,0),.24,flat((255,240,150),4),(1,.3,1.4))) for _ in (0,1)]
def DOOREYE(T): b=.1 if (T*1.3)%1<.07 else 1; h=.12*abs(sin(T*18)); [put(o,(.35+i*.75,.1,4.5+h),(0,0,0),(1.1,.3,1.5*b)) for i,o in enumerate(DE)]
def skyc_(e): a,b=(.62,.82,1),(1,.40,.50); c,d=(.10,.34,.86),(.035,.02,.20); vsk.inputs[6].default_value=(*L(a,b,e),1); vsk.inputs[7].default_value=(*L(c,d,e),1)
_vt=vtown
def vtown(mood="day",T=0,clouds=1):
    if mood=="sun_": _vt("day",T,clouds); sun(4.4,(1,.78,.52),(58,0,-38),.03); vsk.inputs[6].default_value=(1,.80,.56,1); return
    _vt(mood,T,clouds)
_st=False
def frame(T):
    global _st
    i=max(j for j,s in enumerate(SHOTS) if s[0]<=T+1e-6); a,f,st=SHOTS[i]; b=SHOTS[i+1][0] if i+1<len(SHOTS) else END; NOW[0]=T; reset(); NR.show(False); TALL.show(False); clayoff(False); SKY.hide_render=True; sc.render.film_transparent=False; f(T-a,T,(T-a)/(b-a)); s=sc.render.image_settings; s.file_format="PNG" if st else "JPEG"; s.color_mode="RGBA" if st else "RGB"; return i,st
if __name__=="__main__":
    Z=sys.argv[sys.argv.index("--")+1:]; O=Z[0]; os.makedirs(O+"/st",exist_ok=True); setup(int(Z[1]),int(Z[2])); t0=time.time(); n=0
    if Z[3]=="shots": TT=[(j,SHOTS[j][0]+((SHOTS[j+1][0] if j+1<len(SHOTS) else END)-SHOTS[j][0])*float(Z[4])) for j in (range(len(SHOTS)) if Z[5]=="all" else map(int,Z[5].split(",")))]; TT=TT[int(Z[6])::int(Z[7])] if len(Z)>6 else TT
    elif Z[3]=="list": TT=[(int(k),int(k)/30) for k in Z[4].split(",")]
    else:
        fps=int(Z[3]); p,q=int(Z[4]),int(Z[5]); N=int(END*fps); TT=[(k,k/fps) for k in range(p,N,q)] if q>0 else [(k,k/fps) for k in range(p,-q)]
    for k,T in TT:
        if Z[3]!="shots" and (os.path.exists(O+"/%05d.jpg"%k) or os.path.exists(O+"/st/%05d.png"%k)): continue
        try: i,st=frame(T)
        except Exception as e: import traceback; print("BAD",k,T); traceback.print_exc(); continue
        fn=O+("/st/%05d.png" if st else "/%05d.jpg")%k; tmp=O+"/tmp%d.%s"%(os.getpid(),fn[-3:]); sc.render.filepath=tmp; bpy.ops.render.render(write_still=True); os.replace(tmp,fn); n+=1
        if st: open(fn[:-3]+"txt","w").write("%s %.4f"%(st,T))
    print("DONE",len(SHOTS),"shots",n,"pictures",round((time.time()-t0)/max(1,n),2),"s each",flush=True)

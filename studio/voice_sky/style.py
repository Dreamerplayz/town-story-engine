# The drawn worlds: paper, pixels, comic. draw(name, kid picture (RGBA, 1080x1920), T) -> 1080x1920 BGR
import cv2,math,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; FT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../assets/fonts/Montserrat-900.ttf"); rng=np.random.default_rng(3)
def noise(s,seed,o=4):
    r=np.random.default_rng(seed); n=np.zeros((H,W),np.float32)
    for k in range(o): c=max(1,int(s/2**k)); n+=cv2.resize(r.normal(0,1,(H//c+3,W//c+3)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)/2**k
    return n
GR=np.clip(1+.022*noise(3,1,2)+.028*noise(46,2,3),.85,1.12)[...,None]      # paper grain
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); EDGE=noise(26,5,3)
bgr=lambda c:np.array(c[::-1],np.float32)
def over(a,c,m): m=m[...,None] if m.ndim==2 else m; return a*(1-m)+c*m
def shadow(a,m,dx,dy,b,k):
    s=cv2.resize(m,(W//4,H//4),interpolation=cv2.INTER_AREA); s=cv2.GaussianBlur(s,(0,0),b/4); s=cv2.warpAffine(s,np.float32([[1,0,dx/4],[0,1,dy/4]]),(W//4,H//4)); return a*(1-k*cv2.resize(s,(W,H))[...,None])
def poly(p,c,out=(250,248,240),b=16):      # paper cut-out: list of (points, colour)
    m=Image.new("L",(W,H)); d=ImageDraw.Draw(m); im=Image.new("RGB",(W,H),out); e=ImageDraw.Draw(im)
    for q,col in zip(p,c): d.polygon(q,fill=255); e.polygon(q,fill=col)
    m=np.array(m,np.float32)/255; big=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3)),iterations=b),(0,0),4); return np.array(im,np.float32)[...,::-1],np.clip((big+EDGE*.10-.5)*9,0,1)
PAL=[(255,226,150),(255,178,110),(248,126,110),(214,92,136),(140,84,164),(84,86,172),(56,112,176),(70,164,170),(130,200,150)]
def house(cx,cy,s,a,c,r):
    R=lambda q:[(cx+s*(x*math.cos(a)-y*math.sin(a)),cy+s*(x*math.sin(a)+y*math.cos(a))) for x,y in q]
    return [R(((-1,0),(1,0),(1,1.7),(-1,1.7))),R(((-1.25,.1),(0,-1.1),(1.25,.1))),R(((-.25,.85),(.3,.85),(.3,1.7),(-.25,1.7))),R(((-.75,.35),(-.3,.35),(-.3,.8),(-.75,.8))),R(((.35,.3),(.8,.3),(.8,.75),(.35,.75)))],[c,r,(90,60,60),(255,240,170),(255,240,170)]
def star(cx,cy,s,a): return [[(cx+s*(1 if i%2==0 else .45)*math.cos(a+i*math.pi/5),cy+s*(1 if i%2==0 else .45)*math.sin(a+i*math.pi/5)) for i in range(10)]],[(255,214,90)]
def kidmask(k): return k[...,3].astype(np.float32)/255
def paper(k,T):
    T=int(T*12)/12; n=int(T*12); a=np.arctan2(yy-860,xx-540); R=np.hypot((xx-540),(yy-860)*.72); img=np.ones((H,W,3),np.float32)*bgr((255,244,206)); ph=T*2.2; i0=math.floor(ph); fr=ph-i0
    for j in range(8):          # far to near
        q=(j+fr)/8; r=70*2.35**(q*3.4)+40; idx=(j-i0)%9; f=1+.10*np.sin(a*7+idx*2.1)+.06*np.sin(a*13+idx*4); m=np.clip((R-r*f+EDGE*7)/2.5,0,1); w=np.clip((R-r*f+EDGE*7+13)/2.5,0,1); img=shadow(img,w,0,16,26,.42); img=over(img,bgr((252,248,238))*GR,w); img=over(img,bgr(PAL[idx])*GR,m)
        if j in (3,5,6):
            t=idx*1.9+T*.5; p,c=house(540+r*1.02*math.cos(t),860+r*1.25*math.sin(t),r*.17,t+math.pi/2+math.pi,PAL[(idx+4)%9],PAL[(idx+2)%9]); p2,c2=star(540+r*1.0*math.cos(t+2.6),860+r*1.2*math.sin(t+2.6),r*.17,T*2+idx); im,m=poly(p+p2,c+c2); img=shadow(img,m,0,14,16,.45); img=over(img,im*GR,m)
    m=kidmask(k); h=np.array([math.sin(n*5.1)*4,math.cos(n*3.7)*4]); M=np.float32([[1,0,h[0]],[0,1,h[1]]]); m=cv2.warpAffine(m,M,(W,H)); c=cv2.warpAffine(k[...,:3],M,(W,H)); c=cv2.bilateralFilter(c,9,60,9); hv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV).astype(np.float32); hv[...,2]=np.clip(np.round(hv[...,2]/42)*42+12,0,255); hv[...,1]=np.clip(hv[...,1]*1.12,0,255); c=cv2.cvtColor(hv.astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)
    b=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3)),iterations=17),(0,0),5); b=np.clip((b+EDGE*.12-.5)*8,0,1); img=shadow(img,b,14,34,30,.55); img=over(img,bgr((253,250,242))*GR,b); return np.clip(over(img,c*GR,m),0,255)
PX=[(20,18,40),(44,36,92),(84,60,160),(52,110,210),(80,200,230),(60,170,90),(150,220,90),(255,226,90),(255,160,60),(232,70,70),(255,130,170),(180,60,140),(255,255,255),(170,170,190),(96,92,120),(120,72,44),(208,140,92),(246,200,150),(30,52,100),(18,80,60),(250,200,56),(214,158,40),(168,116,34),(112,180,84)]
PXL=cv2.cvtColor(np.array(PX,np.uint8)[None],cv2.COLOR_RGB2LAB)[0].astype(np.float32)
def quant(im): l=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32); d=((l[:,:,None]-PXL)**2).sum(-1); return np.array(PX,np.uint8)[d.argmin(-1)][...,::-1]
HEART=["01100110","11111111","12111111","11111111","01111110","00111100","00011000"]
FONT={"L":"100100100100111","V":"101101101101010","9":"111101111001111","E":"111100110100111","1":"010110010010111"}
def pixel(k,T):
    T=int(T*15)/15; w,h=90,160; Y,X=np.mgrid[0:h,0:w]; im=np.zeros((h,w,3),np.uint8); D=np.maximum(np.abs(X-45)*1.0,np.abs(Y-72)*.62); z=60/(D+3)+T*5; b=(np.floor(z)%4).astype(int); chk=(X+Y)%2; near=D>26
    C=np.array([(44,36,92),(84,60,160),(20,18,40),(52,110,210)],np.uint8)[...,::-1]; im[:]=C[b]; fr=(z%1); im[(fr<.28)&(chk==0)]=C[(b+3)%4][(fr<.28)&(chk==0)]; im[D<9]=PX[7][::-1]; im[D<6]=PX[12][::-1]
    r=np.random.default_rng(5)
    for i in range(46): u=(r.uniform()+T*.9)%1; a=r.uniform(0,6.28); q=6+90*u*u; x,y=int(45+q*math.cos(a)),int(72+q*1.5*math.sin(a)); s=1+int(u>.55); im[max(0,y):max(0,y+s),max(0,x):max(0,x+s)]=PX[(12,7,4)[i%3]][::-1]
    for i in range(7):       # little houses fly past
        u=(i/7+T*.55)%1; a=i*2.4+.4; q=8+78*u*u; s=2+int(u*u*11); x,y=int(45+q*math.cos(a)),int(72+q*1.45*math.sin(a)); c=PX[(9,6,10,4,8,13,7)[i]][::-1]
        for d in range(s): 
            yy0=y-s+d
            if 0<=yy0<h: im[yy0,max(0,x-d-1):max(0,x+d+2)]=PX[(11,5,2)[i%3]][::-1]
        im[max(0,y):max(0,y+s),max(0,x-s+1):max(0,x+s)]=c
        if s>4: im[max(0,y+s//2):max(0,y+s),max(0,x-1):max(0,x+1)]=PX[15][::-1]
    m=kidmask(k); sm=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)>.5; c=k[...,:3].astype(np.float32)*m[...,None]; c=cv2.resize(c,(w,h),interpolation=cv2.INTER_AREA)/np.maximum(cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA),.05)[...,None]; c=quant(np.clip(c*1.1,0,255)); o=cv2.dilate(sm.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3)))>0; im[o]=PX[0][::-1]; im[sm]=c[sm]
    for j in range(3):
        for y,row in enumerate(HEART):
            for x,v in enumerate(row):
                if v!="0": im[12+y,6+j*10+x]=PX[9 if v=="1" else 12][::-1] if j<2 or int(T*4)%2 else PX[14][::-1]
    x=62
    for ch in "LVL9":
        for i,v in enumerate(FONT[ch]):
            if v=="1": im[13+i//3,x+i%3]=PX[12][::-1]
        x+=5
    big=cv2.resize(im,(W,H),interpolation=cv2.INTER_NEAREST).astype(np.float32); g=np.ones((H,W,1),np.float32); g[11::12]=.86; g[:,11::12]=.86; return big*g
def dots(d,s=20,a=.4): u=(xx*math.cos(a)+yy*math.sin(a))/s; v=(-xx*math.sin(a)+yy*math.cos(a))/s; q=np.hypot(u%1-.5,v%1-.5); return np.clip((np.sqrt(np.clip(d,0,1))*.72-q)*s*.5,0,1)
def burst(im,cx,cy,r,txt,c,tc,seed,rot,size):
    o=Image.new("RGBA",(W,H)); d=ImageDraw.Draw(o); rr=np.random.default_rng(seed); n=26; P=lambda k:[(cx+k*(1.25 if i%2 else .82)*r*q[i]*math.cos(i*2*math.pi/n),cy+k*(1.05 if i%2 else .66)*r*q[i]*.8*math.sin(i*2*math.pi/n)) for i in range(n)]; q=rr.uniform(.88,1.12,n); d.polygon([(x+14,y+16) for x,y in P(1.05)],fill=(20,16,30,255)); d.polygon(P(1.05),fill=(20,16,30,255)); d.polygon(P(.97),fill=c+(255,)); t=Image.new("RGBA",(W,500)); ImageDraw.Draw(t).text((W/2,250),txt,font=ImageFont.truetype(FT,size),fill=tc+(255,),anchor="mm",stroke_width=14,stroke_fill=(20,16,30,255)); t=t.rotate(rot,resample=Image.BICUBIC); o.alpha_composite(t.crop((max(0,int(W/2-cx)),0,min(W,int(W/2-cx)+W),500)),(max(0,int(cx-W/2)),max(0,int(cy-250)))); a=np.array(o,np.float32); return over(im,a[...,2::-1],a[...,3]/255)
def comic(k,T):
    T=int(T*12)/12; n=int(T*12); a=np.arctan2(yy-880,xx-540); R=np.hypot(xx-540,yy-880); ray=np.sin(a*15+T*.6)>0; im=np.where(ray[...,None],bgr((255,214,60)),bgr((255,150,40))).astype(np.float32); im=over(im,bgr((236,60,70)),dots(np.clip((R-420)/900,0,.9))); im=over(im,bgr((255,250,220)),dots(np.clip(1-R/430,0,1),24,.2))
    rr=np.random.default_rng(n); L=np.zeros((H,W),np.uint8)
    for _ in range(46): t=rr.uniform(0,6.28); r0=rr.uniform(620,900); w=rr.uniform(.006,.022); P=lambda r,t:(int(540+r*math.cos(t)),int(880+r*math.sin(t))); cv2.fillPoly(L,[np.array([P(r0,t),P(1700,t-w),P(1700,t+w)])],255,cv2.LINE_AA)
    im=over(im,bgr((20,16,30)),L.astype(np.float32)/255)
    m=kidmask(k); c=k[...,:3].copy(); c[m<.5]=0; s=cv2.bilateralFilter(c,11,70,11); hsv=cv2.cvtColor(s,cv2.COLOR_BGR2HSV).astype(np.float32); v=hsv[...,2]; base=hsv.copy(); base[...,1]=np.clip(base[...,1]*1.35,0,255); base[...,2]=np.where(v>150,255,np.where(v>88,205,120)); base[...,2]=np.where(v<40,30,base[...,2]); f=cv2.cvtColor(np.clip(base,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32); f=f*(1-.45*(dots(np.where((v<=150)&(v>60),.42,0).astype(np.float32),15,.8))[...,None])
    e=cv2.Canny(cv2.GaussianBlur(s,(0,0),1.6),36,90); e=cv2.GaussianBlur(cv2.dilate(e,np.ones((3,3)),iterations=2),(0,0),1.2)/255.; f=over(f,bgr((20,16,30)),np.clip(e*1.6,0,1).astype(np.float32)); o=np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3)),iterations=9),(0,0),1.5),0,1); w=np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3)),iterations=20),(0,0),1.5),0,1); im=over(im,bgr((255,255,255)),w); im=over(im,bgr((20,16,30)),o); im=over(im,f,m); j=8*math.sin(n*2.2); im=burst(im,690,330+j,270,"AAAH!",(255,255,255),(236,60,70),4,8,130)
    B=np.minimum(np.minimum(xx-4*np.sin(yy/300),W-xx),np.minimum(yy,H-yy)); im=over(im,bgr((20,16,30)),np.clip((46-B)/2,0,1)); im=over(im,bgr((252,250,242)),np.clip((34-B)/2,0,1)); return np.clip(im,0,255)
draw=lambda n,k,T:dict(paper=paper,pixel=pixel,comic=comic)[n](k,T)
if __name__=="__main__":
    import sys,time; k=cv2.imread(sys.argv[1],-1); k=cv2.resize(k,(W,H),interpolation=cv2.INTER_CUBIC)
    # kid bigger
    M=np.float32([[1.75,0,640-1.75*540],[0,1.75,880-1.75*1010]]); k=cv2.warpAffine(k,M,(W,H),flags=cv2.INTER_CUBIC)
    for n in ("paper","pixel","comic"): t=time.time(); cv2.imwrite(sys.argv[2]+"/s_%s.png"%n,draw(n,k,.6)); print(n,round(time.time()-t,2))

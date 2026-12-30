import sys,math
from PIL import Image,ImageDraw,ImageFilter
D="/tmp/claude-0/s/579139748297/scratchpad/cast/"
def bg(n,a,b,rays):
    N=n*2; im=Image.new("RGB",(N,N),a); d=ImageDraw.Draw(im)
    if rays:
        for k in range(0,24,2):
            t0,t1=[math.radians(x*15+5) for x in (k,k+1)]; c=N/2; d.polygon([(c,c),(c+2*N*math.cos(t0),c+2*N*math.sin(t0)),(c+2*N*math.cos(t1),c+2*N*math.sin(t1))],fill=b)
    else:
        for x,y,q in ((.17,.27,1),(.86,.2,.9),(.9,.6,.75),(.08,.66,.8)):
            for dx,dy,w,h in ((-.09,.01,.14,.07),(0,-.015,.18,.11),(.09,.01,.14,.07)): d.ellipse([N*(x+(dx-w/2)*q),N*(y+(dy-h/2)*q),N*(x+(dx+w/2)*q),N*(y+(dy+h/2)*q)],fill=b)
    return im.resize((n,n),Image.LANCZOS)
def make(src,out,a,b,rays):
    f=Image.open(D+src).convert("RGBA"); n=f.size[0]; im=bg(n,a,b,rays).convert("RGBA")
    al=f.split()[3]; g=al
    for _ in range(3): g=g.filter(ImageFilter.MaxFilter(max(3,n//360*2+1)))
    o=Image.new("RGBA",f.size,(255,255,255,255)); o.putalpha(g.filter(ImageFilter.GaussianBlur(1)))
    im.alpha_composite(o); im.alpha_composite(f); im.convert("RGB").save(D+out)
make("k1.png","pfp1.png",(74,176,240),(240,248,255),False); make("k2.png","pfp2.png",(255,120,92),(255,146,112),True)
im=[Image.open(D+"pfp%d.png"%i).resize((700,700)) for i in (1,2)]; w=Image.new("RGB",(1540,700),"white"); w.paste(im[0],(0,0)); w.paste(im[1],(700,0))
m=Image.new("L",(120,120),0); ImageDraw.Draw(m).ellipse([0,0,119,119],fill=255)
for i in (0,1): w.paste(im[i].resize((120,120)),(1410,60+i*200),m)
w.save(D+"pfpcheck.png")

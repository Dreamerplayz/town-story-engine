# python3 styl.py <pictures folder> [part parts]: turns the see-through kid pictures in <folder>/st into finished drawn pictures (1080x1920)
import sys,glob,os,cv2; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from style import draw,W,H
D=sys.argv[1]; p,q=map(int,sys.argv[2:4]) if len(sys.argv)>3 else (0,1); cv2.setNumThreads(2)
for f in sorted(glob.glob(D+"/st/*.png"))[p::q]:
    o=D+"/"+os.path.basename(f)[:-3]+"jpg"
    if os.path.exists(o): continue
    st,T=open(f[:-3]+"txt").read().split(); k=cv2.resize(cv2.imread(f,-1),(W,H),interpolation=cv2.INTER_CUBIC); cv2.imwrite(o,draw(st,k,float(T)).clip(0,255).astype("uint8"),[1,94])

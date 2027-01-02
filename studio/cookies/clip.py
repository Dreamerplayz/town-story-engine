# pictures + captions (white, thick, dark edge, low in the picture like the reference) -> video. python3 clip.py <folder> <out.mp4> <fps>
import sys,os,subprocess; from PIL import Image,ImageDraw,ImageFont,ImageEnhance
D,O,F=sys.argv[1],sys.argv[2],int(sys.argv[3]); HD=os.path.dirname(os.path.abspath(__file__)); L=sorted(f for f in os.listdir(D) if f.endswith(".jpg")); L=L[:202]+L[298:]+L[202:298] if len(L)>298 else L      # the clock shot goes before the crowd
CAP=[(0,"I put a table"),(20,"on the sidewalk,"),(41,"and I made a sign."),(70,"Nobody stopped."),(115,"Three, two,"),(134,"one..."),(162,"The bus stopped."),(202,"In ten minutes,"),(232,"half the town"),(262,"was standing in line!")]
LUT=[min(255,int(6+v*.875)) for v in range(256)]*3      # whites stop at soft grey-white like the reference (measured), colours a bit stronger
W,H=Image.open(D+"/"+L[0]).size; f=ImageFont.truetype(HD+"/../../assets/fonts/Montserrat-900.ttf",H//17)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","%dx%d"%(W,H),"-r",str(F),"-i","-","-vf","scale=1920:1080:flags=lanczos,unsharp=5:5:0.4","-c:v","libx264","-crf","16","-preset","slow","-pix_fmt","yuv420p","-movflags","+faststart",O],stdin=subprocess.PIPE)
for i,n in enumerate(L):
    im=Image.open(D+"/"+n).convert("RGB"); im=ImageEnhance.Color(im.point(LUT)).enhance(1.16); t=[c for a,c in CAP if a<=i][-1]; ImageDraw.Draw(im).text((W/2,H*.9),t,(255,255,255),f,"mm",stroke_width=H//170,stroke_fill=(28,26,34)); p.stdin.write(im.tobytes())
p.stdin.close(); print(p.wait(),len(L))

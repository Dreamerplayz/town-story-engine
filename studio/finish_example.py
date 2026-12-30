# The steps used to finish the vending machine short from a screen recording. f.npy = all frames of the recording (cv2). ST = first frame after the countdown;
# the crop box and the mouse arrow shape are for that one recording: measure them again for a new one. python3 finish_example.py <final_audio.wav>
import cv2,numpy as np,subprocess,sys
F=np.load("f.npy",mmap_mode="r"); ST=59; N=int(85.3*30)
Y0,Y1,X0,X1=9,721,66,466     # 400x712: trims the recorder's bar at the bottom
# mask = pixels of the arrow + its shadow, from its shape at the fixed spot
m=np.zeros((752,540),np.uint8); pts=np.array([[199,191],[204,191],[221,208],[221,214],[215,216],[218,222],[216,227],[209,227],[205,220],[199,220]])
cv2.fillPoly(m,[pts],255); m=cv2.dilate(m,np.ones((3,3),np.uint8),iterations=3)
b=(slice(165,255),slice(170,250)); bm=m[b]
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","400x712","-r","30","-i","-","-i",S_AUD:=sys.argv[1],"-vf","scale=1080:1922:flags=lanczos,crop=1080:1920,unsharp=7:7:0.9:5:5:0,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","19","-r","30","-c:a","aac","-b:a","256k","-t","85.3","-movflags","+faststart","out.mp4"],stdin=subprocess.PIPE)
for i in range(N):
    f=F[min(ST+i,ST+int(85.75*30))].copy(); f[b]=cv2.inpaint(f[b].copy(),bm,4,cv2.INPAINT_TELEA)
    p.stdin.write(f[Y0:Y1,X0:X1].tobytes())
p.stdin.close(); print("ffmpeg",p.wait())

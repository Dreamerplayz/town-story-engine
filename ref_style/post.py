"""Edit: shots -> cross-fades -> captions -> sound -> ref_style/build/in_this_town_test.mp4"""
import glob, json, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, "build"); FPS = 24; N = 15*FPS; W, H = 1080, 1920
CUTS = [("s1", 0, 0), ("s2", 1.5, 0), ("s3", 2.55, 4), ("s4", 5.40, 4), ("s5", 7.10, 4), ("s6", 9.15, 4), ("s7", 11.05, 0), ("s8", 12.5, 0), ("s9", 13.75, 0)]   # start s, cross-fade frames in
T = json.load(open(os.path.join(B, "timings.json"))); words, times = T["words"], [list(t) for t in T["times"]]
times[-4:] = [[11.09, 11.26], [11.28, 11.42], [11.45, 11.70], [11.72, 12.15]]
QUOTE = range(27, 34)                                  # the brother's rule: tinted like dialogue in the reference
font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 66)
def cap(i):
    w = words[i].strip(".,!?"); im = Image.new("RGBA", (W, 160), (0, 0, 0, 0)); 
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((W/2+3, 84), w, font=font, anchor="mm", fill=(0, 0, 0, 210), stroke_width=5, stroke_fill=(0, 0, 0, 210)); sh = sh.filter(ImageFilter.GaussianBlur(3.2)); im.alpha_composite(sh)
    ImageDraw.Draw(im).text((W/2, 80), w, font=font, anchor="mm", fill=(255, 138, 128, 255) if i in QUOTE else (248, 247, 243, 255), stroke_width=2, stroke_fill=(42, 38, 34, 255)); return im
def frame(s, k):
    fs = sorted(glob.glob(os.path.join(B, "frames", s, "*.png"))); return Image.open(fs[max(0, min(k, len(fs)-1))]).convert("RGB")
def sound():
    SR = 48000; n = 15*SR; t = np.arange(n)/SR; rs = np.random.RandomState(1); L = os.path.join(HERE, "..", "assets", "sfx")
    def load(p):
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout; return np.frombuffer(r, np.float32).copy()
    vo = np.zeros(n); v = load(os.path.join(B, "audio", "vo.wav")); vo[:len(v)] = v; vr = np.sqrt(np.mean(v[np.abs(v) > .01]**2)); fx = np.zeros(n)
    def put(x, at, g):
        i = int(at*SR); m = min(len(x), n-i)
        if m > 0: fx[i:i+m] += x[:m]*g
    steps = [load(p) for p in sorted(glob.glob(L+"/step_concrete_*.wav"))]; steps = [x/np.abs(x).max() for x in steps]
    tt = 0.0
    while tt < 12.5:                                   # a whole crowd on the same beat: a few loose hits per step
        g = .55*(1 if tt < 11.3 else max(0, 1-(tt-11.3)/1.2))
        for _ in range(4): put(steps[rs.randint(len(steps))], max(0, tt+rs.normal(0, .035)), g*vr*rs.uniform(.35, .8))
        tt += .41
    hit = load(L+"/hit_soft_0.wav"); put(hit/np.abs(hit).max(), 10.3, vr*1.0); put(hit/np.abs(hit).max(), 13.75, vr*2.2)
    boom = np.sin(2*np.pi*np.cumsum(38+50*np.exp(-t[:SR*2]*9))/SR)*np.exp(-t[:SR*2]*2.6); put(boom, 13.75, vr*2.6)
    mus = np.zeros(n)                                  # low A-minor pad + sparse music-box notes
    for f, a in ((55, 1), (110, .6), (130.8, .35), (164.8, .3)): mus += a*np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*.17*t+f))
    for i, f in enumerate([440, 523.3, 659.3, 523.3, 440, 392, 349.2, 329.6]*2):
        at = .2+i*.82
        if at < 12.3: k = int(at*SR); m = n-k; tk = t[:m]; mus[k:] += 1.5*np.exp(-tk*3)*(np.sin(2*np.pi*f*tk)+.3*np.sin(4*np.pi*f*tk))
    mus *= vr*.17/np.sqrt(np.mean(mus**2))*np.minimum(1, t/.3)
    x = vo+fx+mus; x[-int(.25*SR):] *= np.linspace(1, 0, int(.25*SR)); x = np.clip(x/max(1, np.abs(x).max()), -1, 1); p = os.path.join(B, "audio", "mix.wav")
    w = wave.open(p, "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32000).astype(np.int16).tobytes()); w.close(); return p
def main():
    out = os.path.join(B, "in_this_town_test.mp4"); au = sound(); st = [int(round(c[1]*FPS)) for c in CUTS]+[N]; caps = {}
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-i", au, "-af", "loudnorm=I=-14:TP=-1.5:LRA=7", "-ar", "48000", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    for f in range(N):
        j = max(i for i in range(len(CUTS)) if st[i] <= f); k = f-st[j]; im = frame(CUTS[j][0], k)
        if k < CUTS[j][2]: im = Image.blend(frame(CUTS[j-1][0], f-st[j-1]), im, (k+1)/(CUTS[j][2]+1))
        im = im.resize((W, H), Image.LANCZOS) if im.size != (W, H) else im
        i = next((i for i in range(len(words)) if times[i][0]-.02 <= f/FPS < (times[i+1][0]-.02 if i+1 < len(words) and times[i+1][0]-times[i][1] < .2 else times[i][1]+.12)), None)
        if i is not None:
            caps.setdefault(i, cap(i)); im = im.convert("RGBA"); im.alpha_composite(caps[i], (0, int(H*.722)-80)); im = im.convert("RGB")
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); print(out)
if __name__ == "__main__": main()

"""python3 film.py <story>: finished pictures + voice + captions + sounds -> build/<story>/<story>.mp4   (missing shots show black)"""
import glob, importlib, json, os, re, subprocess, sys, wave
import numpy as np
import tune
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); STORY = sys.argv[1]; B = "build/"+STORY; X = importlib.import_module(STORY+".shots"); FX = importlib.import_module(STORY+".sounds")
T = json.load(open(B+"/timings.json")); FPS, W, H = 24, 1080, 1920; N = round(T["duration"]*FPS)
font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 70)
if os.path.exists(B+"/voice_ends.json"):               # a newer voice take on the same timing: squeeze each line's captions to where it really ends
    for l, e in zip(T["lines"], json.load(open(B+"/voice_ends.json"))): q = (e-l["start"])/(l["end"]-l["start"]); l["words"] = [[w, l["start"]+(a-l["start"])*q, l["start"]+(b-l["start"])*q] for w, a, b in l["words"]]
SONG = next(iter(sorted(glob.glob("../assets/music/"+STORY+".*"))), None)     # the user's own song; without one the video has voice + sounds only (FX.MUSIC None)
words = [(w.strip(".,!?\"").replace("...", ""), a, b, any(c in l["text"] for c in '"') and i in FX.SPOKEN.get(k, ())) for k, l in enumerate(T["lines"]) for i, (w, a, b) in enumerate(l["words"])]
VOICE = "novoice" not in sys.argv; CAPS = "nocaps" not in sys.argv; sys.argv = [a for a in sys.argv if a not in ("novoice", "nocaps")]      # novoice: music + sounds at the same level, for a voice added later
def cap(w, said):
    im = Image.new("RGBA", (W, 160), (0, 0, 0, 0)); sh = im.copy(); ImageDraw.Draw(sh).text((W/2+3, 84), w, font=font, anchor="mm", fill=(0, 0, 0, 220), stroke_width=6, stroke_fill=(0, 0, 0, 220)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3.2)))
    ImageDraw.Draw(im).text((W/2, 80), w, font=font, anchor="mm", fill=(255, 150, 138, 255) if said else (248, 247, 243, 255), stroke_width=3, stroke_fill=(42, 38, 34, 255)); return im
def sound():
    SR = 48000; n = round(N/FPS*SR); L = "../assets/sfx/"; rs = np.random.RandomState(1)
    def load(p): x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); return x/max(1e-6, np.abs(x).max())
    v = load(B+"/vo.wav")[:n]; vo = np.zeros(n); vo[:len(v)] = v; vr = np.sqrt(np.mean(v[np.abs(v) > .01]**2)); fx = np.zeros(n)
    def put(x, at, g):
        i = max(0, int(at*SR)); m = min(len(x), n-i)
        if m > 0: fx[i:i+m] += x[:m]*g
    t2 = np.arange(SR*2)/SR; made = dict(boom=np.sin(2*np.pi*np.cumsum(38+50*np.exp(-t2*9))/SR)*np.exp(-t2*2.6), tick=np.sin(2*np.pi*1900*t2[:2400])*np.exp(-t2[:2400]*160), ding=sum(np.sin(2*np.pi*f*t2)*a for f, a in ((660, .6), (1320, .3), (1980, .15)))*np.exp(-t2*2.2), ring=np.sign(np.sin(2*np.pi*18*t2))*np.sin(2*np.pi*2350*t2)*.35*(t2 < 1.1), rise=np.cumsum(rs.normal(0, 1, len(t2)))*0)
    lull = [659.3, 587.3, 523.3, 587.3, 659.3, 784, 659.3, 523.3]
    for line, dt, name, g in FX.CUES:
        at = X.st(line)+dt
        if name == "lullaby":
            for k, f in enumerate(lull[:int(g)]): tk = np.arange(int(SR*.9))/SR; put(np.exp(-tk*3.6)*(np.sin(2*np.pi*f*tk)+.25*np.sin(4*np.pi*f*tk)), at+k*.30, vr*.42)
            continue
        x = made[name] if name in made else load(sorted(glob.glob(L+name+"*.wav"))[rs.randint(len(glob.glob(L+name+"*.wav")))]); put(x[:int(SR*2.5)], at, vr*g*2.2)
    mus = np.zeros(n); t = np.arange(n)/SR
    if SONG:
        s = load(SONG); s = s/np.sqrt(np.mean(s**2)); f = SR//2; s = s[:max(len(s), 1)]
        if len(s) < n: s[-f:] *= np.linspace(1, 0, f); s = np.tile(s, n//len(s)+1)
        k = SR//10; e = np.sqrt(np.convolve(np.add.reduceat(vo**2, np.arange(0, n, k))/k, np.ones(5)/5, "same")); duck = 1-.45*np.clip(np.interp(np.arange(n), np.arange(len(e))*k, e)/vr, 0, 1); mus = s[:n]*vr*.22*(duck if VOICE else 1)
    for a, b, mood in (FX.MUSIC or []) if not SONG else []:                       # soft bed: plucked notes over a low pad, changes with the story
        i0, i1 = int(X.st(a)*SR), int((X.st(b) if b < len(T["lines"]) else N/FPS)*SR); m = np.zeros(i1-i0); tt = t[i0:i1]
        root, scale, gap = dict(playful=(130.8, [1, 1.26, 1.5, 2, 1.5, 1.26, 1.68, 1.5], .27), warm=(116.5, [1, 1.26, 1.5, 1.89, 2, 1.5], .41), sad=(110, [1, 1.19, 1.5, 1.78, 1.5, 1.19], .60), creepy=(98, [2, 2.38, 3, 2.83, 2.38], .80))[mood]
        for f, a_ in ((root/2, 1), (root, .5), (root*(1.19 if mood in ("sad", "creepy") else 1.26), .26), (root*1.5, .3)): m += a_*np.sin(2*np.pi*f*tt+.6*np.sin(2*np.pi*.17*tt+f))*(.5 if mood == "playful" else 1)
        for k in range(int((i1-i0)/SR/gap)): j = int(k*gap*SR); tk = np.arange(min(int(.8*SR), len(m)-j))/SR; f = root*2*scale[k % len(scale)]; m[j:j+len(tk)] += 1.7*np.exp(-tk*(7 if mood == "playful" else 3.4))*(np.sin(2*np.pi*f*tk)+.3*np.sin(4*np.pi*f*tk))
        if mood == "sad": m = tune.calm((i1-i0)/SR+.01, SR)[:i1-i0]          # our own calm piano
        fd = min(len(m)//3, int(.35*SR)); m[:fd] *= np.linspace(0, 1, fd); m[-fd:] *= np.linspace(1, 0, fd); mus[i0:i1] += m/np.sqrt(np.mean(m**2))*vr*dict(playful=.13, warm=.13, sad=.15, creepy=.18)[mood]
    for a, b in FX.SILENCE: i0, i1 = int((X.st(a[0])+a[1])*SR), int((X.st(b[0])+b[1])*SR); mus[i0:i1] = 0
    top = np.abs(np.tanh((vo+fx+mus)*.9)/.9).max(); x = vo*VOICE+fx+mus; x[-int(.2*SR):] *= np.linspace(1, 0, int(.2*SR)); x = np.tanh(x*.9)/.9; x *= .97/max(top, np.abs(x).max()); p = B+"/mix.wav"; w = wave.open(p, "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32000).astype(np.int16).tobytes()); w.close(); return p
def main():
    au = sound(); src = sys.argv[2] if len(sys.argv) > 2 else "frames"; out = "%s/%s%s%s%s.mp4" % (B, STORY, "" if src == "frames" else "_"+src, "" if VOICE else "_novoice", "" if CAPS else "_nocaps"); caps = {}; miss = 0
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-i", au, "-af", "loudnorm=I=-14:TP=-1.5:LRA=9" if VOICE else "anull", "-ar", "48000", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    yy, xx = np.mgrid[0:H, 0:W]; vig = (1-.42*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2*1.1)*2.1, 0, 1)**1.3)[..., None]
    for n in X.ORDER:
        q = X.SHOTS[n]; last = None
        for f in range(q["frames"]):
            g = "%s/%s/%s/%04d.png" % (B, src, n, f)
            if os.path.exists(g): last = Image.open(g).convert("RGB"); last = last if last.size == (W, H) else last.resize((W, H), Image.LANCZOS)
            else: miss += 1
            im = last or Image.new("RGB", (W, H)); t = f/FPS
            if q.get("tint"): a = np.asarray(im, np.float32); l = a.mean(2, keepdims=True); im = Image.fromarray(np.clip((a*.55+l*np.array([1.12, .98, .74])*.45)*vig+6, 0, 255).astype(np.uint8))      # memories look old
            if q.get("dark"): d = np.interp(t, *zip(*q["dark"])); im = Image.fromarray((np.asarray(im)*(1-.94*d)).astype(np.uint8)) if d > 0 else im
            now = (q["start"]+f)/FPS+.02; k = next((i for i, w in enumerate(words) if w[1] <= now < (words[i+1][1] if i+1 < len(words) and words[i+1][1]-w[2] < .22 else w[2]+.12)), None)
            if k is not None and CAPS:
                key = (words[k][0], words[k][3]); caps.setdefault(key, cap(*key)); im = im.convert("RGBA"); im.alpha_composite(caps[key], (0, int(H*.722)-80)); im = im.convert("RGB")
            p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); print(out, "missing pictures:", miss)
if __name__ == "__main__": main()

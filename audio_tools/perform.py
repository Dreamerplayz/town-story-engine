"""Perform a script line by line: each line has its own speed, energy, pitch and pause (instead of one flat read).

A performance is a text file, one spoken line per row:   speed | pitch | loudness dB | pause after (s) | text
"""
import asyncio, os, subprocess, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import make_voice as MV
SR = 48000
_K = None

def read(path):
    out = []
    for l in open(path, encoding="utf8"):
        if l.strip() and not l.startswith("#"):
            s, p, g, w, t = [x.strip() for x in l.split("|", 4)]; out.append((float(s), float(p), float(g), float(w), t))
    return out

def load(path, pitch):                                 # raises pitch AND speed; speak() talks slower to make up for it (stretching the sound back made it stutter)
    import soundfile as sf
    r = sf.info(path).samplerate
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-af", "aresample=%d,asetrate=%d,aresample=%d" % (SR, round(SR*pitch), SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).copy()

def trim(x):                                           # cut the silence the voice adds at both ends; pauses are ours
    n = SR//100; e = np.array([np.sqrt(np.mean(x[i:i+n]**2)) for i in range(0, len(x)-n, n)]); k = np.where(e > max(.004, e.max()*.02))[0]
    x = x[max(0, k[0]*n-n):min(len(x), k[-1]*n+6*n)].copy(); f = SR//200; x[:f] *= np.linspace(0, 1, f); x[-4*f:] *= np.linspace(1, 0, 4*f); return x

def speak(provider, voice, text, speed, path):
    global _K
    if provider == "kokoro":
        import soundfile as sf
        from kokoro_onnx import Kokoro
        if _K is None: MV.kokoro_download(); _K = Kokoro(os.path.join(MV.KOKORO_DIR, "kokoro-v1.0.onnx"), os.path.join(MV.KOKORO_DIR, "voices-v1.0.bin"))
        a, r = _K.create(text, voice=voice, speed=speed, lang="en-us"); sf.write(path, np.asarray(a, np.float32), r)
    else:
        import edge_tts; asyncio.run(edge_tts.Communicate(text, voice, rate="%+d%%" % round((speed-1)*100)).save(path))

def perform(lines, out, provider, voice, pitch=1.1, fit=None):
    """Returns [(start, end, text)] and writes a wav. fit = marks of an earlier take: keep its exact timing, so pictures already drawn still match."""
    import soundfile as sf
    from concurrent.futures import ThreadPoolExecutor
    ext = ".wav" if provider == "kokoro" else ".mp3"
    with tempfile.TemporaryDirectory() as d:
        ps = [os.path.join(d, "%03d%s" % (i, ext)) for i in range(len(lines))]
        with ThreadPoolExecutor(1 if provider == "kokoro" else 4) as ex: list(ex.map(lambda q: speak(provider, voice, q[1][4], q[1][0]/(pitch*q[1][1]), q[0]), zip(ps, lines)))
        parts, marks, at = [], [], 0
        for i, (p, (s, pm, g, w, t)) in enumerate(zip(ps, lines)):
            x = trim(load(p, pitch*pm))
            if fit:
                want = fit[i][1]-fit[i][0]; room = (fit[i+1][0] if i+1 < len(fit) else fit[i][1]+w)-fit[i][0]; sp = s/(pitch*pm); best = x
                for _ in range(3):
                    if abs(len(best)/SR-want) < .03: break
                    sp *= len(x)/SR/want; speak(provider, voice, t, sp, p); x = trim(load(p, pitch*pm))
                    if abs(len(x)/SR-want) < abs(len(best)/SR-want): best = x
                x = best; print("line %d off by %+.2f s" % (i, len(x)/SR-want), "OVERLAP" if len(x)/SR > room else "", flush=True); w = max(0, round(fit[i][0]*SR)+room*SR-at-len(x))/SR
            x *= .11/np.sqrt(np.mean(x**2))*10**(g/20); parts += [x, np.zeros(int(w*SR), np.float32)]; marks.append((at/SR, (at+len(x))/SR, t)); at += len(x)+int(w*SR)
    y = np.concatenate(parts); y = np.tanh(y*1.15)/1.15; sf.write(out, y*min(1, .94/np.abs(y).max()), SR); return marks

if __name__ == "__main__":
    f, out, provider, voice = sys.argv[1:5]; m = perform(read(f), out, provider, voice, float(sys.argv[5]) if len(sys.argv) > 5 else 1.1); print("%s %.1f s, %d lines" % (voice, m[-1][1], len(m)))

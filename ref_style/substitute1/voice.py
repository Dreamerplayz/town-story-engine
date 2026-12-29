"""Record the performance and time every caption word -> build/<story>/vo.wav + timings.json"""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); sys.path.insert(0, R+"/audio_tools")
import numpy as np, perform as P, soundfile as sf
B = R+"/ref_style/build/"+os.path.basename(H); os.makedirs(B, exist_ok=True)
L = P.read(H+"/perform.txt"); KEEP = "--keep-timing" in sys.argv     # new voice take, same timing: the drawn pictures and timings.json stay as they are
if KEEP:
    ends = P.perform(L, B+"/vo_new.wav", "kokoro", "am_adam", 1.3, [(l["start"], l["end"], l["text"]) for l in json.load(open(B+"/timings.json"))["lines"]]); json.dump([m[1] for m in ends], open(B+"/voice_ends.json", "w")); sys.exit()
M = P.perform(L, B+"/vo.wav", "kokoro", "am_adam", 1.3); x, sr = sf.read(B+"/vo.wav")
from scipy.signal import resample_poly
from pocketsphinx import Decoder
x16 = (np.clip(resample_poly(x, 1, 3), -1, 1)*32000).astype(np.int16)
syl = lambda w: max(1, len(re.findall(r"[aeiouy]+", re.sub(r"e$", "", w))))+.1*len(w)
out, bad = [], 0
for a, b, t in M:
    ws = t.split(); nm = [re.sub(r"[^a-z']", "", w.lower()) for w in ws]; T = None
    try:
        d = Decoder(samprate=16000, loglevel="FATAL", beam=1e-300, wbeam=1e-200, pbeam=1e-300)
        if d.lookup_word("jax") is None: d.add_word("jax", "JH AE K S", True); d.add_word("jax's", "JH AE K S IH Z", True)
        d.set_align_text(" ".join(nm)); d.start_utt(); d.process_raw(np.r_[np.zeros(1600, np.int16), x16[int(a*16000):int(b*16000)], np.zeros(1600, np.int16)].tobytes(), full_utt=True); d.end_utt()
        sg = [(s.start_frame/100-.1, s.end_frame/100-.1) for s in d.seg() if not s.word.startswith("<") and s.word != "(NULL)"]
        if len(sg) == len(ws): T = [[a+max(0, p), a+q] for p, q in sg]
    except Exception: pass
    if T is None:
        bad += 1; w = np.array([syl(n) for n in nm]); c = np.r_[0, np.cumsum(w)]/w.sum()*(b-a); T = [[a+c[i], a+c[i+1]] for i in range(len(ws))]
    out.append(dict(start=round(a, 3), end=round(b, 3), text=t, words=[[w, round(p, 3), round(q, 3)] for w, (p, q) in zip(ws, T)]))
json.dump(dict(duration=round(len(x)/sr, 3), lines=out), open(B+"/timings.json", "w"), indent=0); print("%.1f s, %d lines, %d spread by syllables" % (len(x)/sr, len(out), bad))

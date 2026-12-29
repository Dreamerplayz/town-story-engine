"""Our own music, written from scratch (free to post anywhere). calm(seconds, sr): slow, soft piano that is a little sad, over warm strings."""
import numpy as np
from scipy.signal import fftconvolve
hz = lambda m: 440*2**((m-69)/12)
def key(m, d, v, sr):                                  # one soft piano note
    t = np.arange(int(sr*d))/sr; f = hz(m); x = sum(a*np.exp(-t*(1.1+.75*k)*(f/260)**.45)*np.sin(2*np.pi*f*k*(1+.0004*k*k)*t) for k, a in ((1, 1), (2, .42), (3, .14), (4, .06)))
    a = int(.012*sr); x[:a] *= np.linspace(0, 1, a)**2; r = min(len(x), int(.25*sr)); x[-r:] *= np.linspace(1, 0, r); return x*v
BEAT = 60/70
CHORDS = [(45, 52, 57, 60, 64), (41, 48, 53, 57, 64), (48, 55, 60, 64, 67), (43, 50, 55, 59, 64), (45, 52, 57, 60, 67), (38, 50, 53, 57, 64), (41, 48, 53, 57, 60), (40, 47, 52, 56, 62)]   # Am9ish F C G Am Dm F E
TUNE = [[(0, 76, 2), (2, 74, 1), (3, 72, 1)], [(0, 69, 3)], [(0, 67, 1.5), (1.5, 72, .5), (2, 76, 2)], [(0, 74, 3)], [(0, 79, 1.5), (1.5, 76, .5), (2, 72, 2)], [(0, 77, 1), (1, 76, 1), (2, 74, 2)], [(0, 72, 1.5), (1.5, 69, 2)], [(0, 71, 3.5)]]
def calm(seconds, sr=48000):
    n = int(seconds*sr); x = np.zeros(n+sr*8); rs = np.random.RandomState(4); bar = 0
    def put(s, at): i = int(max(0, at)*sr); m = min(len(s), len(x)-i); x[i:i+m] += s[:m] if m > 0 else 0
    while bar*4*BEAT < seconds:
        c = CHORDS[bar % 8]; at = bar*4*BEAT
        for i, k in enumerate((0, 1, 2, 3, 4, 3, 2, 1)): put(key(c[k], 2.6, (.34 if i else .5)*rs.uniform(.85, 1.1), sr), at+i*BEAT/2+rs.uniform(-.008, .012))
        for b, m, d in TUNE[bar % 8]: put(key(m, d*BEAT+1.4, .8*rs.uniform(.9, 1.05), sr), at+b*BEAT+rs.uniform(0, .015))
        L = int((4*BEAT+1.2)*sr); t = np.arange(L)/sr; e = np.minimum(1, t/1.1)*np.minimum(1, (L/sr-t)/1.2)
        put(sum(np.sin(2*np.pi*hz(m)*(1+d)*t+m)*.05+.012*np.sin(4*np.pi*hz(m)*(1+d)*t) for m in c[1:4] for d in (-.0012, .0012))*e, at)
        bar += 1
    ir = rs.normal(0, 1, int(sr*1.8))*np.exp(-np.arange(int(sr*1.8))/sr*3.6); ir = np.convolve(ir, np.ones(9)/9, "same"); ir /= np.sqrt(np.sum(ir**2)); return (x+.30*fftconvolve(x, ir)[:len(x)])[:n]
if __name__ == "__main__":
    import sys, soundfile as sf
    y = calm(8*4*BEAT); f = 96000; y[-f:] *= np.linspace(1, 0, f); sf.write(sys.argv[1], y/abs(y).max()*.8, 48000)

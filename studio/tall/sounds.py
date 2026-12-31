"""python3 sounds.py <voice.wav> <out folder>: The Tall One's sound effects on the words + the user's song (assets/music/tall.*) -> audio/final_audio.wav"""
import glob, json, os, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); vo, out = map(os.path.abspath, sys.argv[1:3])
L = json.load(open(R+"/ref_style/build/tall/timings.json"))["lines"]
def at(n, word=None, k=0):
    l = L[n-1]
    return l["start"] if word is None else [w[1] for w in l["words"] if word in w[0]][k]
def part(n, u): return L[n-1]["start"]+(L[n-1]["end"]-L[n-1]["start"])*u
E = []
def s(t, name, gain=.5, length=None): E.append([round(max(0, t), 3), name, gain]+([length] if length else []))
def steps(a, b, gap, g, kind="step_concrete"):
    while a < b: s(a, kind, g); a += gap
def stomp(t, g=1.0): s(t, "thud", 1.2*g); s(t+.02, "metal_heavy", .22*g)
def taps(t):
    for i in range(3): s(t+.06+i*.3, "wood_knock", .75); s(t+.06+i*.3, "hit_soft_light", .3)
for n in (2, 3, 5, 10, 12, 14, 18, 21, 25, 28, 30, 32, 35): s(at(n)-.18, "whoosh", .24)
for n in (4, 9, 11, 13, 26, 27, 33, 34, 36): s(at(n)-.1, "ui_toggle", .14)
stomp(.25, .6); stomp(1.45, .8); s(part(1, .5), "rise", .3); s(part(1, .76), "whoosh", .5); s(part(1, .86), "thud", .9)
steps(at(2), L[1]["end"], .45, .3); s(at(3, "hats"), "ui_pop", .35); steps(at(3, "We", 1), L[2]["end"], .42, .35)
for i in range(4): s(at(4)-.1+.52*(i+.5), "metal", .5); s(at(4)-.1+.52*(i+.5), "punch", .3)
s(at(5, "poles", 1), "rise", .25); stomp(at(6, "LEGS")-.03, 1.2)
for i in range(3): stomp(at(7)+.1+i*.55, .5+.15*i)
taps(at(8, "Three")); s(at(9), "punch", .3); s(at(9, "shuts"), "cloth", .7); s(at(9, "curtains"), "cloth", .5)
s(at(10, "looked"), "rise", .35); s(at(11, "never"), "sad", .3)
steps(at(12), L[11]["end"], .28, .4); s(at(13, "DOWN")-.03, "thud", .9); steps(at(14), L[13]["end"], .16, .35)
s(at(15, "tied"), "ui_scratch", .5, .5); s(at(15, "pulled"), "cloth", .6); s(at(15, "pulled", 1), "cloth", .7); s(at(15, "pulled", 1), "metal", .3)
s(at(16)-.05, "rise", .45); s(part(16, .58), "whoosh", .5); s(at(17), "rise", .4); s(at(17, "MY")-.04, "thud", 1.0)
s(at(19), "whoosh", .3); s(part(19, .55), "whoosh", .25); taps(at(20, "Three")); s(at(21, "remembered"), "sparkle", .3)
t = at(22)+.35
for i in range(3): s(t+.06+i*.3, "wood_knock", .4)
s(at(22, "Good"), "sparkle", .35); s(at(23)-.05, "door_open", .6); steps(at(23), at(23, "outside")+.5, .18, .45); s(at(23, "UP")-.05, "rise", .4)
s(at(24), "whoosh", .3); s(at(24, "down", 1), "whoosh", .4); stomp(at(24, "DOWN"), 1.1); s(at(25, "glasses")-.05, "ding", .45); s(at(25, "glasses"), "sparkle", .3)
s(at(26, "GREW")-.1, "rise", .5); s(at(27)+.2, "rise", .3); s(at(28, "asleep"), "sparkle", .25)
s(at(29)-.03, "punch", .5); s(at(29, "yelled"), "thud", .6); s(at(29, "yelled")+.1, "cloth", .5)
for i in range(7): s(at(30)+.12+i*.15, "ui_pop", .22)
for i in range(4): stomp(at(31)+i*.45, .7)
s(at(32, "everyone"), "sparkle", .35); s(at(33, "grandma"), "ding", .3); s(at(33, "taller"), "whoosh", .3)
s(at(34), "bird", .35); stomp(at(34, "step")-.05, 1.0); s(at(35), "bird", .3); s(at(36, "short"), "ui_error", .18); s(at(37)+.2, "rise", .35)
s(part(37, .5)+.06, "thud", 1.3); s(part(37, .5)+.06, "wood_knock", .9); s(part(37, .5)+.2, "sparkle", .3)
A = [[0, at(8), "amb_night", 17], [at(8), at(10), "amb_house", 20], [at(10), at(17), "amb_night", 18], [at(18), at(21), "amb_house", 18], [at(23), at(34), "amb_night", 20], [at(34), at(36), "amb_park", 20]]
os.makedirs(out+"/audio", exist_ok=True); shutil.copy(vo, out+"/audio/vo.wav")
song = next(iter(glob.glob(R+"/assets/music/tall.*")), None); total = L[-1]["end"]+1.1
if song:        # the song goes quiet for the taps and for the moment he bends down
    q = [(at(8, "taps")-.05, at(9)-.1, .12), (at(17, "MY")-.05, at(18)+.1, .2), (at(18), at(21)-.05, .1), (at(24), at(25, "glasses")-.05, .15), (part(37, .5), total, .35)]
    vol = "volume='%s':eval=frame" % "*".join("(1-%.2f*min(1,max(0,min((t-%.2f)/.15+1,(%.2f-t)/.35+1))))" % (1-g, a, b) for a, b, g in q)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", song, "-af", vol, "-t", str(total+2), out+"/audio/music.wav"], check=True)
json.dump(sorted(E), open(out+"/sfx.json", "w")); json.dump(A, open(out+"/amb.json", "w"))
subprocess.run([sys.executable, R+"/audio_tools/mix.py", "%.2f" % total], cwd=out, env=dict(os.environ, MUSIC_DB=os.environ.get("MUSIC_DB", "17")), check=True)

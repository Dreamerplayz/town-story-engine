"""python3 sounds.py <voice.wav> <out folder>: The Copy Town's sound effects on the words + the user's song (assets/music/copytown.*) -> audio/final_audio.wav"""
import glob, json, os, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); vo, out = map(os.path.abspath, sys.argv[1:3])
L = json.load(open(R+"/ref_style/build/copytown/timings.json"))["lines"]
def at(n, word=None, k=0):
    l = L[n-1]
    return l["start"] if word is None else [w[1] for w in l["words"] if word in w[0]][k]
def part(n, u): return L[n-1]["start"]+(L[n-1]["end"]-L[n-1]["start"])*u
E = []
def s(t, name, gain=.5, length=None): E.append([round(max(0, t), 3), name, gain]+([length] if length else []))
for n in (3, 5, 9, 10, 13, 18, 22, 25, 27, 29, 34, 39, 40): s(at(n)-.18, "whoosh", .26)
for n in (2, 6, 8, 11, 15, 16, 21, 23, 30, 32, 33, 35, 37, 38): s(at(n)-.1, "ui_toggle", .14)
def steps(a, b, gap, g, kind="step_wood"):
    while a < b: s(a, kind, g); a += gap
def bell(t, g=.5):
    for k in range(3): s(t+k*.4, "metal_heavy", g*.6); s(t+k*.4, "ding", g)
def knock(t, n=3, g=.6):
    for k in range(n): s(t+k*.19, "wood_knock", g)
s(part(1, .55), "sparkle", .35); steps(part(1, .55), L[0]["end"], .3, .3)
for k in range(5): s(at(2)+.1+k*.25, "ui_toggle", .22)
steps(at(3), at(3)+.9, .28, .3, "step_concrete"); s(at(3, "snacks"), "ui_pop", .35); s(at(3, "swings")-.1, "whoosh", .3)
bell(at(4, "bell")-.1, .5); s(at(4, "back"), "sparkle", .3)
s(at(5, "big"), "ui_pop", .3); knock(at(6), 3, .5); s(at(6, "NEVER"), "thud", .8); s(at(6, "NEVER")+.1, "rise", .25)
bell(at(7, "bell")-.3, .55); s(at(8, "EMPTY")-.03, "thud", .9)
s(at(9), "cloth", .5); s(at(9, "Nothing"), "ui_error", .16); s(at(10), "door_open", .5); s(at(10, "Nothing"), "ui_error", .16)
steps(at(11), at(11)+1.2, .33, .35); s(at(12, "saw"), "rise", .35); s(at(12, "ME")-.04, "thud", 1.0)
s(at(13, "chair"), "ui_pop", .25); s(at(13, "spaghetti")-.1, "plate", .5); s(at(14), "punch", .5); s(at(14, "COPY"), "punch", .6)
s(at(16, "cry")-.05, "sad", .35); s(at(17, "him")-.04, "thud", .8)
s(at(18)-.05, "door_open", .5); steps(at(18), at(18)+1.3, .32, .45); s(at(19, "backwards"), "whoosh", .3); s(at(20, "FROG")-.03, "ding", .25)
for k in range(4): s(at(21)+.1+k*.2, "ui_scratch", .32, .18)
for k in range(2): s(at(22)+.05+k*.2, "ui_scratch", .32, .18)
s(at(24, "BACKWARDS")-.04, "thud", 1.2); s(at(24, "BACKWARDS"), "metal_heavy", .3); s(at(25), "cloth", .4)
s(at(27, "book")-.05, "cloth", .5); knock(at(28, "knocked"), 3, .75); knock(at(28, "mirror"), 2, .5); s(at(29, "pipes"), "metal", .4)
s(at(31), "sparkle", .3); s(at(31, "Just"), "whoosh", .3); steps(at(32), at(32)+.9, .3, .25); s(at(33, "FORGOT")-.9, "rise", .3); s(at(33, "FORGOT")-.04, "thud", 1.1)
steps(at(34), at(34)+1.1, .36, .4); s(at(35, "hand"), "hit_soft_light", .5); s(at(36, "grabbed")-.03, "hit_soft", .6); s(at(37), "sad", .18)
s(at(38, "plate")-.05, "plate", .7); s(at(39, "brother"), "sparkle", .4); s(at(40), "bird", .3); steps(at(40), at(40)+.9, .3, .3); s(at(41, "love"), "ding", .25)
s(at(42)-.05, "rise", .3); s(at(42, "BACKWARDS")-.04, "thud", 1.3); s(L[41]["end"]+.12, "whoosh", .3); s(L[41]["end"]+.2, "ui_glitch", .3, .5)
A = [[at(3), at(5), "amb_park", 20], [at(6), at(7), "amb_night", 18], [at(7), at(18), "amb_house", 22], [at(18), at(39), "amb_house", 24], [at(39), at(40), "amb_park", 20]]
os.makedirs(out+"/audio", exist_ok=True); shutil.copy(vo, out+"/audio/vo.wav")
song = next(iter(glob.glob(R+"/assets/music/copytown.*")), None); total = L[41]["end"]+1.3
if song:        # the song goes quiet for the silent moments: the hush before BACKWARDS, and the note
    q = [(at(8)-.05, at(9)-.1, .25), (at(23)-.05, at(24, "BACKWARDS")-.05, .08), (at(33, "FORGOT")-.1, at(34), .3), (at(42)-.05, total, .3)]
    vol = "volume='%s':eval=frame" % "*".join("(1-%.2f*min(1,max(0,min((t-%.2f)/.12+1,(%.2f-t)/.3+1))))" % (1-g, a, b) for a, b, g in q)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", song, "-af", vol, "-t", str(total+2), out+"/audio/music.wav"], check=True)
json.dump(sorted(E), open(out+"/sfx.json", "w")); json.dump(A, open(out+"/amb.json", "w"))
subprocess.run([sys.executable, R+"/audio_tools/mix.py", "%.2f" % total], cwd=out, env=dict(os.environ, MUSIC_DB=os.environ.get("MUSIC_DB", "17")), check=True)

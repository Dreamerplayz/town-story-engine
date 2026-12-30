"""python3 sounds.py <voice.wav> <out folder>: places the sound effects on the words, adds the user's song (assets/music/vending.*) and mixes -> audio/final_audio.wav"""
import glob, json, os, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); vo, out = map(os.path.abspath, sys.argv[1:3])
L = json.load(open(R+"/ref_style/build/vending/timings.json"))["lines"]
def at(n, word=None, k=0):
    l = L[n-1]
    return l["start"] if word is None else [w[1] for w in l["words"] if word in w[0]][k]
E = []
def s(t, name, gain=.5, length=None): E.append([round(max(0, t), 3), name, gain]+([length] if length else []))
for n in (3, 6, 8, 9, 14, 18, 19, 22, 26, 28, 32, 34, 37, 40, 41): s(at(n)-.18, "whoosh", .28)          # the quick swing between scenes
for n in (2, 4, 7, 10, 11, 12, 20, 24, 25, 31, 39): s(at(n)-.1, "ui_toggle", .16)
def steps(a, b, gap, g, kind="step_concrete"):
    while a < b: s(a, kind, g); a += gap
steps(at(2), at(2)+1.7, .27, .3); s(at(2), "cloth", .5); s(at(2)+.7, "cloth", .4)
s(at(4, "chips"), "ui_pop", .3); s(at(4, "gum"), "ui_pop", .3)
s(at(5, "buzzes"), "ui_glitch", .45, .5); s(at(5, "buzzes")+.28, "ui_glitch", .35, .4)
s(at(7, "nothing"), "cloth", .35); s(at(8, "painting"), "boing", .16)
s(at(9, "BLINKS")-.02, "sparkle", .4)
s(at(10, "detention"), "wood_knock", .55); s(at(11, "closed"), "whoosh", .55); s(at(11, "curtains"), "hit_soft", .4)
for k in range(5): s(at(12)+.25+k*.32, "ui_scratch", .22, .25)
s(at(13, "HELLO")-.05, "ding", .3); s(at(14), "cloth", .35)
for k in range(5): s(at(15)+.05+k*.3, "ui_toggle", .3)                      # the days going by
s(at(16, "giant"), "rise", .3); s(at(16, "finger"), "thud", .75)
s(at(17), "ui_scratch", .4, .5); s(at(17, "HI")-.03, "sparkle", .45)
steps(at(18), at(18)+1.4, .17, .4)
s(at(19, "gone"), "sad", .3); s(at(20, "FURIOUS"), "punch", .6); s(at(21, "NOBODY"), "thud", .5); s(at(21)+.1, "sparkle", .16)
steps(at(22), at(22)+1.3, .3, .5)
s(at(23, "popcorn")-.05, "ui_pop", .4); s(at(23, "popcorn")+.2, "ui_pop", .35); s(at(23, "popcorn")+.4, "ui_pop", .3)
s(at(25, "Look"), "rise", .3); s(at(26, "EYE")-.05, "thud", 1.1); s(at(26), "metal_heavy", .35)
s(at(27, "even"), "hit_soft_light", .35); s(at(28, "wrote"), "ui_scratch", .35, .5); s(at(28, "more"), "ui_scratch", .3, .4); s(at(29), "ui_confirm", .3)
s(at(30, "cry")-.05, "sad", .4); s(at(33, "wrote"), "sad", .22)
s(at(34, "coin")+.1, "metal", .7); s(at(34, "coin")+.35, "ding", .3)
for k in range(8): s(at(35)+.12+k*.18, "metal" if k % 2 else "ding", .28)
for k in range(4): s(at(36)+.1+k*.4, "metal_heavy", .3)
s(at(37, "ALL")-.03, "sparkle", .5)
s(at(38, "house"), "whoosh", .4); s(at(38, "shop"), "whoosh", .4); s(at(38, "mayor"), "fall", .4); s(L[37]["end"]+.12, "bodyfall", .6)
s(at(39, "piggy"), "plate", .5); s(at(39, "bank"), "metal", .4)
s(at(40, "REAL"), "sparkle", .35); s(at(40)+.6, "bird", .3)
s(at(42)-.02, "rise", .25); s(at(42, "blinked"), "thud", 1.2)
A = [[at(1), at(5), "amb_street", 24], [at(18), at(26), "amb_street", 24], [at(40), at(41), "amb_park", 22], [at(41), at(42)+.9, "amb_night", 20]]
os.makedirs(out+"/audio", exist_ok=True); shutil.copy(vo, out+"/audio/vo.wav")
song = next(iter(glob.glob(R+"/assets/music/vending.*")), None)
if song: shutil.copy(song, out+"/audio/music"+os.path.splitext(song)[1])
json.dump(sorted(E), open(out+"/sfx.json", "w")); json.dump(A, open(out+"/amb.json", "w"))
subprocess.run([sys.executable, R+"/audio_tools/mix.py", "85.3"], cwd=out, env=dict(os.environ, MUSIC_DB=os.environ.get("MUSIC_DB", "17")), check=True)

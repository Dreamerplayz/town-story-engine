"""python3 sounds.py <pictures folder> <timings.json> <voice.wav> <out folder>: Nobody Sleeps' sound effects + the user's song -> <out>/audio/final_audio.wav
Every sound belongs to a scene ("script line.scene of that line", both from 0/1) and a second inside it, so it follows the real voice by itself."""
import glob, json, os, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); F, TJ, vo, out = map(os.path.abspath, sys.argv[1:5])
from when import starts; D = json.load(open(TJ)); S = json.load(open(F+"/shots.json")); st, B = starts(D, S); S = S["shots"]; L = D["lines"]; total = D["duration"]
AT = {}; c = {}
for j, (i, a) in enumerate(S): c[i] = c.get(i, 0)+1; AT["%d.%d" % (i, c[i])] = (B[j], B[j+1])
E = []; used = set()
def s(k, *ev):
    used.add(k); a, b = AT[k]
    for t, name, g in ev:
        if a+t < b+.05: E.append([round(a+t, 3), name, g])
def rep(t0, n, gap, name, g): return [(t0+i*gap, name, g) for i in range(n)]
def steps(gap, g, kind="step_concrete", t0=.1, n=40): return rep(t0, n, gap, kind, g)
W = (0, "whoosh", .28); C = (0, "ui_toggle", .12); HB = [x for i in range(4) for x in ((i*1.25, "thud", 1.3), (i*1.25+.2, "thud", .8))]
s("0.1", W, (.3, "bird", .35), (1.5, "bird", .25)); s("0.2", C, (.55, "ui_pop", .6), (.57, "sparkle", .4), *rep(.7, 5, .28, "cloth", .3))
s("1.1", W, (.4, "ui_question", .2)); s("2.1", C, (.15, "whoosh", .4), *rep(.45, 3, .25, "ui_pop", .3)); s("2.2", C, *rep(.1, 6, .294, "punch", .55)); s("2.3", C, (.15, "fall", .4), (.62, "punch", .7), (.64, "rise", .5), *rep(.8, 5, .1, "cloth", .4))
s("3.1", W, (1.05, "sad", .2), (1.5, "cloth", .5)); s("4.1", (0, "ui_pop", .6), (.02, "sparkle", .4), (.3, "boing", .3), (.55, "step_concrete", .5)); s("4.2", W, *steps(.14, .4)); s("5.1", W, *steps(.12, .35), *rep(.15, 8, .23, "cloth", .35), (.9, "sparkle", .35))
s("6.1", W, (.5, "fall", .2)); s("6.2", C, (.55, "sad", .25)); s("7.1", (0, "rise", .3), (.25, "cloth", 1), (.3, "wood_knock", .9)); s("7.2", C, (.1, "wood_knock", .8), (.35, "wood_knock", .5)); s("8.1", C, *rep(.1, 8, .14, "wood_knock", .5)); s("8.2", C, *rep(.1, 6, .2, "ui_pop", .3))
s("9.1", W, *steps(.26, .5, "step_wood", .1, 3)); s("9.2", (.1, "punch", .8), (.12, "metal_heavy", .5), (.15, "rise", .4)); s("10.1", C, (.1, "sad", .25)); s("11.1", C, (.4, "ui_question", .35), (1.4, "ding", .4))
s("12.1", W, *steps(.35, .45), (.05, "door_open", .6)); s("12.2", C, *steps(.95, .5), *rep(.4, 4, .95, "wood_knock", .6), (1.1, "boing", .2)); s("13.1", W, (.2, "sparkle", .4), *steps(.39, .4, t0=.35)); s("13.2", C, (.1, "ui_pop", .35)); s("13.3", C, (.1, "ding", .3))
s("14.1", W, *steps(.185, .5)); s("14.2", (.02, "boing", .5), (.3, "whoosh", .5), (.88, "thud", .9)); s("14.3", C, *rep(.1, 7, .24, "ui_pop", .35), (.1, "sparkle", .3))
s("15.1", W, *rep(.1, 8, .26, "step_concrete", .5)); s("16.1", C, (.4, "ui_question", .3), (.55, "whoosh", .6), (.9, "cloth", .8), (.95, "thud", .6), *steps(.18, .4, t0=.6)); s("17.1", W, *steps(.185, .4), *steps(.45, .5, t0=.15)); s("17.2", (0, "whoosh", .4), *steps(.185, .4), *steps(.45, .5, t0=.15))
s("18.1", C, (.18, "cloth", .9), (.2, "wood_knock", .8)); s("18.2", C, (.15, "thud", 1), (.17, "cloth", .8), (.8, "boing", .15)); SW = rep(.3, 4, 1.5, "metal", .1)
s("19.1", W, *SW, *steps(.78, .35, "step_grass")); s("19.2", C, *SW); s("20.1", C); s("21.1", (.9, "metal", .15)); s("22.1", C); s("23.1", W, (.1, "sparkle", .3), *steps(.22, .35, "step_grass")); s("23.2", C)
s("25.1", *HB); s("25.2", *HB); s("28.1", (.2, "cloth", .25)); s("31.1", (.3, "cloth", .2)); s("32.1", W, (.6, "cloth", .5), (.65, "wood_knock", .35), (.7, "metal", .12)); s("33.1", W, (.4, "sparkle", .18)); s("34.1", (.6, "cloth", .35))
s("35.1", (.1, "bird", .35), (.45, "rise", .25), (.9, "ui_pop", .35), (1.3, "sparkle", .4)); s("36.1", C, (.3, "bird", .25)); s("38.1", W, (.3, "cloth", .3)); s("38.2", C); s("38.3", C, (.3, "cloth", .3)); s("39.1", W, *steps(.35, .35)); s("40.1", (.75, "thud", 1), (.78, "metal_heavy", .2))
s("41.1", W, (.5, "cloth", .7), (.6, "ui_pop", .25)); s("42.1", (.05, "cloth", .6)); s("43.1", W, *steps(.5, .3, "step_grass")); s("44.1", C); s("44.2", *rep(.4, 3, 1.65, "metal", .12)); s("45.1", W); s("46.1", (.3, "sparkle", .4), (1.0, "ding", .2))
s("47.1", C, (.8, "cloth", .8), (1.2, "rise", .2)); s("48.1", (.02, "thud", 1.1), (.04, "cloth", .8)); s("48.2", C, *rep(.2, 3, .2, "cloth", .5)); s("49.1", W); s("49.2", C, (.1, "ui_scratch", .35)); s("49.3", C, (.1, "ui_scratch", .35)); s("49.4", C, (.1, "ui_scratch", .35))
s("50.1", (.7, "rise", .25)); s("51.1", (.1, "thud", 1.5), (.12, "metal_heavy", .35)); s("52.1", (.55, "punch", .7), (.57, "thud", 1)); s("53.1", W, (.3, "rise", .2)); s("55.1", (.05, "thud", 1.2), *rep(.5, 6, .2, "cloth", 1), (.6, "whoosh", .8), (1.95, "thud", 1.6), (1.97, "wood_knock", .5))
s("56.1", *rep(.1, 12, .17, "thud", .6), *rep(.16, 12, .17, "wood_knock", .2), (.6, "ui_glitch", .4)); s("57.1", W, *rep(.1, 10, .11, "cloth", .8)); s("58.1", W, *rep(.1, 10, .14, "hit_soft", .6)); s("59.1", C, (.25, "punch", .5), *rep(.55, 16, .05, "ui_pop", .4), (1.3, "ui_glitch", .3)); s("60.1", *rep(.1, 6, .35, "ui_glitch", .22), (.2, "whoosh", .5))
s("61.1", C, (.3, "whoosh", .4)); s("61.2", (0, "thud", 1), (.05, "sparkle", .25)); s("62.1", W, (.3, "ui_question", .25)); s("62.2", C); s("63.1", C, *rep(.3, 3, .2, "wood_knock", .9)); s("64.1", C, (.3, "cloth", .7)); s("64.2", (0, "door_open", 1), *steps(.3, .4, "step_grass", .25, 4), (1.3, "sparkle", .4), (1.32, "whoosh", .7), (1.6, "door_close", 1))
s("65.1", (.3, "step_tile", .4), (.9, "step_tile", .3)); s("66.1", (.45, "thud", 1.7), (.47, "metal_heavy", .4), (1.5, "cloth", .4))
q0 = lambda i: st[i]; A = [[q0(0), q0(6), "amb_park", 21], [q0(6), q0(12), "amb_night", 23], [q0(12), q0(19), "amb_park", 22], [q0(19), q0(35), "amb_night", 23], [q0(35), q0(38), "amb_park", 24], [q0(43), q0(56), "amb_night", 20], [q0(61), q0(65), "amb_night", 20]]
os.makedirs(out+"/audio", exist_ok=True); shutil.copy(vo, out+"/audio/vo.wav")
song = next(iter(glob.glob(R+"/assets/music/nosleep.*")+glob.glob(R+"/assets/music/voice_sky.*")), None); assert song, "no song in assets/music"
# the song gets quiet for the sad parts and the dark: (from line, to line, how loud)
q = [(6.6, 8, .3), (21, 25, .6), (25, 27, .25), (27, 33, .55), (37, 41, .4), (43, 46, .75), (47, 52, .4), (52, 56, .2), (62, 64, .5), (65, 67, .15)]
tm = lambda x: st[int(x)]+(x-int(x))*(st[min(len(st)-1, int(x)+1)]-st[int(x)]) if x < len(L) else total+5
vol = "volume='%s':eval=frame" % "*".join("(1-%.2f*min(1,max(0,min((t-%.2f)/.2+1,(%.2f-t)/.3+1))))" % (1-g, tm(a), tm(b)) for a, b, g in q)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", song, "-af", vol, "-t", str(total+2), out+"/audio/music.wav"], check=True)
json.dump(sorted(E), open(out+"/sfx.json", "w")); json.dump(A, open(out+"/amb.json", "w")); print(len(E), "sounds; quiet scenes:", [k for k in AT if k not in used])
subprocess.run([sys.executable, R+"/audio_tools/mix.py", "%.2f" % total], cwd=out, env=dict(os.environ, MUSIC_DB=os.environ.get("MUSIC_DB", "17")), check=True)

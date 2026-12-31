"""python3 sounds.py <voice.wav> <out folder>: The Snow Globe's sound effects on the words + the user's song (assets/music/globe.*) -> audio/final_audio.wav"""
import glob, json, os, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); vo, out = map(os.path.abspath, sys.argv[1:3])
L = json.load(open(R+"/ref_style/build/globe/timings.json"))["lines"]; at = lambda n: L[n-1]["start"]; E = []
def s(t, name, gain=.5, length=None): E.append([round(max(0, t), 3), name, gain]+([length] if length else []))
def steps(a, b, gap, g, kind="step_grass"):
    while a < b: s(a, kind, g); a += gap
def rumble(a, b, g=.5):
    while a < b: s(a, "thud", g); s(a+.05, "metal", g*.25); s(a+.09, "wood_knock", g*.35); a += .17
for t in (0, 2.65, 13.65, 17.25, 21.0, 32.1, 39.1, 47.3, 54.3, 63.6, 67.75, 70.4, 82.7, 90.7, 95): s(t, "whoosh", .28)
for t in (15.85, 24.6, 28.0, 31, 40.2, 43.7, 45, 48.6, 52.6, 62.2, 69.1, 77.4, 85.3, 88.5, 92.6): s(t, "ui_toggle", .13)
s(.35, "sparkle", .3); s(1.97, "cloth", .8); s(1.99, "ui_pop", .35)
rumble(4.3, 5.2, .22); s(4.6, "rise", .4); rumble(5.2, 8.6, .6); s(5.36, "punch", .5); rumble(8.6, 10.85, .35); s(8.65, "metal_heavy", .5); s(8.7, "whoosh", .5); s(9.75, "whoosh", .5); s(10.3, "ui_question", .3)
s(12.95, "cloth", .8); s(13.0, "thud", .7); s(15.0, "thud", 1.0); s(15.02, "metal", .3); s(16.05, "ding", .3); s(17.45, "punch", .35); steps(21.1, 22.7, .39, .4); steps(22.8, 25.6, .35, .45)
s(25.74, "thud", 1.3); s(25.75, "plate", .8); s(25.9, "ding", .35); s(26.2, "sparkle", .25); [s(28.18+i*.349, "plate", .4) for i in range(4)]; [s(29.55+i*.28, "cloth", .55) for i in range(5)]
s(32.3, "rise", .5); s(33.4, "thud", .6); s(34.32, "thud", 1.1); s(34.34, "punch", .5); steps(36.4, 37.9, .157, .5); s(39.2, "sparkle", .35); s(42.1, "sad", .25); s(45.7, "rise", .3); s(47.75, "ding", .45)
[s(48.85+i*.22, "ui_pop", .35) for i in range(5)]; s(50.3, "sparkle", .35); steps(51.4, 52.6, .22, .35); [s(52.7+i*.085, "ui_toggle", .2) for i in range(18)]; s(54.35, "thud", 1.1); s(54.36, "ding", .4)
s(55.4, "rise", .4); [s(t, "thud", g) for t, g in ((55.6, .7), (56.4, .9), (57.0, 1.2), (57.66, 1.4))]; s(58.7, "cloth", .4); s(60.0, "ui_question", .3); s(61.14, "thud", 1.4); s(61.16, "punch", .6); s(61.7, "ding", .3)
s(64.4, "sparkle", .35); [s(65.9+i*.15, "cloth", .5) for i in range(12)]; steps(67.85, 69.1, .157, .5, "step_wood"); s(71.1, "sparkle", .3); s(72.7, "sparkle", .25); s(74.55, "thud", .8); s(75.4, "sad", .3); s(79.75, "wood_knock", .5); s(80.35, "rise", .25); s(82.15, "ding", .3)
s(83.0, "bird", .4); s(84.4, "bird", .35); s(84.8, "sparkle", .4); s(86.1, "sad", .25); s(87.25, "cloth", .9); s(87.65, "thud", 1.2); s(87.9, "sparkle", .4); s(88.7, "sparkle", .25); s(91.2, "bird", .3); s(93.98, "ui_pop", .5)
s(95.1, "door_open", .6); steps(95.3, 97.7, .24, .4, "step_wood"); s(98.75, "ui_question", .3); s(99.7, "rise", .5); s(100.36, "punch", .6); rumble(100.36, 101.2, .8)
A = [[0, 17.3, "amb_park", 24], [17.3, 36, "amb_night", 22], [48.7, 63, "amb_night", 20], [63.6, 80, "amb_house", 20], [82.8, 95, "amb_park", 19], [95, 99.6, "amb_house", 21]]
os.makedirs(out+"/audio", exist_ok=True); shutil.copy(vo, out+"/audio/vo.wav"); song = next(iter(glob.glob(R+"/assets/music/globe.*")), None); total = 101.3
q = [(24.7, 25.75, .15), (32.2, 34.3, .12), (40.4, 45.0, .4), (55.3, 61.12, .3), (75.3, 82.8, .35), (98.7, 100.3, .15)]
vol = "volume='%s':eval=frame" % "*".join("(1-%.2f*min(1,max(0,min((t-%.2f)/.2+1,(%.2f-t)/.3+1))))" % (1-g, a, b) for a, b, g in q)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", song, "-af", vol, "-t", str(total+2), out+"/audio/music.wav"], check=True)
json.dump(sorted(E), open(out+"/sfx.json", "w")); json.dump(A, open(out+"/amb.json", "w"))
subprocess.run([sys.executable, R+"/audio_tools/mix.py", "%.2f" % total], cwd=out, env=dict(os.environ, MUSIC_DB=os.environ.get("MUSIC_DB", "17")), check=True)

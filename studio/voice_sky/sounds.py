"""python3 sounds.py <voice.wav> <out folder>: The Voice in the Sky's sound effects on the words + the user's song (assets/music/voice_sky.*) -> audio/final_audio.wav"""
import glob, json, os, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); vo, out = map(os.path.abspath, sys.argv[1:3]); E = []
def s(t, name, gain=.5, length=None): E.append([round(max(0, t), 3), name, gain]+([length] if length else []))
def steps(a, b, gap, g, kind="step_concrete"):
    while a < b: s(a, kind, g); a += gap
def rumble(a, b, g=.5):
    while a < b: s(a, "thud", g); s(a+.06, "wood_knock", g*.3); a += .17
for t in (0, 5.5, 13.85, 17.3, 22, 31.25, 44.05, 46.85, 47.7, 56.6, 62.9, 65.5, 69.95, 73.35, 82.5, 92.9, 101.75, 111.8, 126.05, 141.0): s(t, "whoosh", .28)
for t in (2.36, 8.5, 20.15, 26.5, 34.7, 42.0, 49.1, 64.1, 72.0, 80.5, 85.7, 95.4, 97.25, 103.6, 105.55, 108.25, 109.75, 129.55, 133.3): s(t, "ui_toggle", .12)
s(.86, "thud", 1.2); s(.88, "wood_knock", .6); s(1.67, "ding", .3); s(3.5, "sparkle", .35); [s(7.05+i*.3, "cloth", .3) for i in range(5)]
s(9.12, "rise", .3); s(9.14, "ui_pop", .6); s(9.2, "cloth", .5); steps(10.2, 11.9, .35, .35); s(12.68, "rise", .2); s(12.97, "cloth", 1.0); s(12.98, "thud", .9); s(13.0, "plate", .7); s(13.4, "sad", .3)
s(14.0, "bus_pass", .5); s(15.5, "bus_pass", .6); [s(t, "whoosh", .4) for t in (15.8, 16.0, 16.2)]; s(16.7, "metal", .4); s(18.0, "rise", .5); s(19.2, "bird", .4); steps(20.2, 22, .4, .3); steps(22, 23.6, .35, .35); s(23.75, "ui_pop", .4); s(24, "sparkle", .3)
steps(25, 25.85, .35, .4); s(25.88, "step_concrete", .7); s(28.45, "punch", .5); s(28.47, "rise", .35); s(28.98, "whoosh", .6); s(29.05, "cloth", .5); s(29.6, "ui_question", .35); s(30, "ui_pop", .3)
s(31.4, "sparkle", .35); s(31.8, "cloth", .5); s(32.3, "cloth", .5); s(33.32, "thud", .8); s(34.8, "sparkle", .45); s(35.6, "sparkle", .35); s(37.1, "cloth", .6); s(37.7, "ding", .25)
s(38.4, "rise", .45); s(39.45, "rise", .5); s(40.6, "whoosh", .6); s(41.1, "whoosh", .8); s(41.33, "cloth", 1.2); s(41.34, "thud", 1.2); s(41.36, "plate", .4); s(42.5, "cloth", .3); s(42.8, "ui_question", .3)
s(44.2, "ui_pop", .3); [s(46.9+i*.28, "punch", .4) for i in range(3)]; s(48.0, "rise", .5); rumble(48.4, 50.3, .18); s(50.35, "whoosh", .8); s(50.9, "thud", 1.6); s(50.92, "metal_heavy", .7); rumble(51.0, 51.4, .5)
s(52.0, "rise", .5); s(52.17, "punch", .9); s(52.18, "metal_heavy", .6); s(52.25, "cloth", 1); s(53, "sparkle", .3); s(55.0, "rise", .3); s(57.8, "sparkle", .45); s(59.75, "cloth", .9); s(59.9, "thud", .7); s(60.0, "sparkle", .4); s(60.85, "thud", 1.2); s(60.87, "ding", .35); s(63, "cloth", .5)
[s(65.95+i*.07, "wood_knock", .4) for i in range(12)]; [s(67.3+i*.2, "cloth", .5) for i in range(5)]; [s(68.55+i*.22, "hit_soft", .4) for i in range(6)]; s(70.1, "sparkle", .4); s(75.4, "rise", .5); s(76.23, "punch", 1.0); s(76.24, "thud", 1.6); s(76.25, "metal_heavy", .7)
s(77.0, "whoosh", .4); [s(77.3+i*.12, "wood_knock", .15) for i in range(9)]; [s(78.85+i*.36, "ui_pop", .6) for i in range(4)]; [s(79.25+i*.36, "hit_soft", .5) for i in range(4)]; [s(80.6+i*.175, "wood_knock", .22) for i in range(10)]
s(83.2, "rise", .5); s(83.9, "punch", .9); s(83.91, "thud", 1.5); s(84.6, "sparkle", .4); s(86.52, "rise", .5); s(86.6, "thud", .9); [s(87.72+i*.15, "ui_pop", .35) for i in range(5)]; s(88.95, "cloth", .6); s(89.82, "punch", .6); s(91.65, "whoosh", .5); s(91.8, "thud", 1.1); s(91.82, "ding", .45); s(92.1, "sparkle", .35)
[s(93.42+i*.045, "ui_pop", .28) for i in range(18)]; s(94.25, "sparkle", .4); s(95.5, "door_open", .6); [s(96.2+i*.13, "ui_question", .16) for i in range(5)]; [s(t, "wood_knock", 1.2) for t in (98.4, 98.7, 99.0)]; s(99.6, "rise", .35); s(100.8, "ding", .4); s(100.9, "sparkle", .35)
s(105.0, "thud", .5); s(107.05, "cloth", .3); s(110.0, "sad", .2); s(111.27, "door_close", .9); s(111.28, "thud", 1.1); s(111.9, "rise", .4); s(112.05, "cloth", .8); s(113.85, "whoosh", .9); s(114.0, "punch", .9); s(114.3, "rise", .4); s(114.47, "door_close", .7)
s(114.86, "cloth", .8); [s(115.1+i*.3, "cloth", .45) for i in range(6)]; [s(117.05+i*.25, "hit_soft", .45) for i in range(8)]; [s(119.1+i*.18, "ui_pop", .35) for i in range(16)]; s(120.2, "ding", .25); s(122.02, "punch", .8); s(122.9, "whoosh", .5); s(123.1, "punch", .5); [s(t, "punch", .45) for t in (123.6, 123.95, 124.25, 124.55)]; s(124.85, "sparkle", .5)
s(126.8, "ui_question", .35); s(128.65, "cloth", 1.2); s(128.67, "punch", .5); s(128.8, "whoosh", .5); s(129.8, "cloth", .4); s(131.05, "cloth", .3); s(133.9, "rise", .3); [s(135.98+i*.06, "thud", .9) for i in range(8)]; s(136.0, "punch", .8); s(138.5, "rise", .25); s(140.35, "thud", 1.6); s(140.36, "metal_heavy", .6); s(141.25, "cloth", .5); s(142.3, "ding", .3)
s(143.05, "whoosh", .6); s(143.49, "thud", 1.4); s(143.5, "cloth", 1); s(145.7, "thud", 1.3); s(145.72, "metal", .25); s(146.2, "rise", .4); s(146.7, "cloth", .5); s(149.66, "thud", .9)
A = [[0, 47.6, "amb_park", 21], [47.7, 65.5, "amb_night", 22], [77, 82.5, "amb_night", 22], [143, 150, "amb_night", 19]]
os.makedirs(out+"/audio", exist_ok=True); shutil.copy(vo, out+"/audio/vo.wav"); song = next(iter(glob.glob(R+"/assets/music/voice_sky.*")), None); total = 150.1
q = [(28.95, 31.0, .15), (41.95, 43.8, .4), (47.9, 50.4, .3), (52.95, 54.6, .12), (58.4, 60.0, .2), (109.7, 111.9, .12), (133.3, 136.0, .2), (138.9, 140.4, .1), (143.0, 150.1, .35)]
vol = "volume='%s':eval=frame" % "*".join("(1-%.2f*min(1,max(0,min((t-%.2f)/.2+1,(%.2f-t)/.3+1))))" % (1-g, a, b) for a, b, g in q)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", song, "-af", vol, "-t", str(total+2), out+"/audio/music.wav"], check=True)
json.dump(sorted(E), open(out+"/sfx.json", "w")); json.dump(A, open(out+"/amb.json", "w"))
subprocess.run([sys.executable, R+"/audio_tools/mix.py", "%.2f" % total], cwd=out, env=dict(os.environ, MUSIC_DB=os.environ.get("MUSIC_DB", "17")), check=True)

"""python3 check_story.py <story>: every shot has its people, props and faces on every frame"""
import importlib, os, sys, stage
S = importlib.import_module(sys.argv[1]+".shots"); bad = 0
for n in S.ORDER:
    q = S.SHOTS[n]; e = []
    if q["set"] not in stage.SETS: e.append("no set "+q["set"])
    e += ["no prop %s" % v for v in q["props"].values() if (v[0] if isinstance(v, tuple) else v) not in stage.PROPS]
    for f in range(q["frames"]):
        r = q["at"](f/24)
        if set(r["dolls"]) != set(q["dolls"]): e.append("people %s" % (set(r["dolls"]) ^ set(q["dolls"])))
        if not set(r.get("props", {})) <= set(q["props"]): e.append("props %s" % (set(r["props"])-set(q["props"])))
        e += ["no face "+d["face"] for d in r["dolls"].values() if "face" in d and not os.path.exists("build/faces/"+d["face"]+".png")]
    if e: bad += 1; print(n, sorted(set(e)))
print("%d shots, %.1f s, %d with problems" % (len(S.ORDER), sum(S.SHOTS[n]["frames"] for n in S.ORDER)/24, bad))

"""python3 timing.py <timings.json> <scene folder>: turns a voice's timing into Timing.luau (line times and captions)"""
import json, re, sys
L = json.load(open(sys.argv[1])); out = ["-- made by timing.py from the voice", "S.LENGTH = %.2f" % (L["duration"]+.25), "local T = {"]
for l in L["lines"]: out.append("\t{ %.2f, %.2f }, -- %s" % (l["start"], l["end"], l["text"]))
out += ["}", "S.CHUNKS = {"]
for l in L["lines"]:
    cur = []
    def flush():
        if cur: out.append('\t{ from = %.2f, to = %.2f, text = "%s" },' % (cur[0][1], cur[-1][2]+.12, " ".join(re.sub(r'[.,!?"]', "", w[0]).upper() for w in cur))); cur.clear()
    for w in l["words"]:
        if cur and (len(cur) >= 3 or len(" ".join(x[0] for x in cur)+" "+w[0]) > 18): flush()
        cur.append(w)
        if re.search(r'[.,!?]"?$', w[0]): flush()
    flush()
out += ["}", 'function S.caption(t) for i, c in S.CHUNKS do local n = S.CHUNKS[i + 1]; if t >= c.from and t < math.min(c.to, n and n.from or 1e9) then return c.text end end return "" end']
open(sys.argv[2]+"/Timing.luau", "w").write("\n".join(out)+"\n"); print(len(L["lines"]), "lines")

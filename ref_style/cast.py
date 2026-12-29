"""Who is in the video: outfit, hair (mesh owner, id, colour), skin. No imports beyond os, so Blender can read it."""
import os
AV = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "avatars_classic")
SKIN = "#F3C68F"
GREY = dict(k="distress", c="#8B867C", shoe="#4a4741")
CAST = {
 # leads
 "kid":     dict(hair=("kai", 78195816190825, "#F7E11C"), top=dict(k="stripes", c="#EFCB1D", c2="#17130E", n=5.5, cut=-.86), bot=dict(k="slacks", c="#1A1817", shoe="#141312", sole="#26231f")),
 "brother": dict(hair=("doctor", 11111488248, "#3A211C"), top=dict(k="jacket", c="#6B4128", print=1, open=.27, cuff="#EDE6DA", seed=4), bot=dict(k="cargo", c="#C49A66", shoe="#EFEAE0", sole="#FFFFFF")),
 "hoodie":  dict(hair=("mia", 6794704014, "#1E1717"), top=dict(k="hoodie", c="#DDE2DF", satin=1, seed=6), bot=dict(k="cargo", c="#8E775E", shoe="#E9E6DE")),
 # crowd
 "plaid":   dict(hair=("tess", 74692916709346, "#43211A"), top=dict(k="plaid", c="#2A211C", c2="#0D0B0B", c3="#7A5A3C", fringe=1), bot=dict(k="cargo", c="#9C8152")),
 "convict": dict(hair=("jax", 14603381296, "#E9E6E0"), top=dict(k="stripes", c="#E6DECB", c2="#17150F", n=2.6, seed=8, f=.26), bot=GREY),
 "suit":    dict(hair=("nora", 10154313766, "#38201B"), top=dict(k="suit", c="#17171B", vest="#5C6768"), bot=dict(k="slacks", c="#2B2D30", shoe="#0e0e10", sole="#1a1a1c")),
 "suit2":   dict(hair=("principal", 15280099803, "#B9B4AC"), top=dict(k="suit", c="#141416", tie="#3a1518"), bot=dict(k="slacks", c="#161618", shoe="#0e0e10", sole="#1a1a1c")),
 "green":   dict(hair=("kai", 78195816190825, "#1B1615"), top=dict(k="jacket", c="#35462F", open=.22, inner="#2a1c1e", seed=11), bot=GREY),
 "red":     dict(hair=("mom", 14770789212, "#48231B"), top=dict(k="sweater", c="#8E2420", seed=12), bot=dict(k="jeans", c="#33425C", shoe="#8f2b24")),
 "olive":   dict(hair=("ben", 119537025570923, "#5A3220"), top=dict(k="cardigan", c="#8D8135", seed=13), bot=dict(k="jeans", c="#C2A078", shoe="#E6E0D4")),
 "checker": dict(hair=("lily", 76933646020995, "#A8794E"), top=dict(k="plaid", c="#CFC9BD", c2="#2B2826", c3="#6d6760", n=3.8), bot=dict(k="slacks", c="#1C1B1C", shoe="#EDEAE3")),
 "denim":   dict(hair=("remy", 139952763739095, "#3A211A"), top=dict(k="jacket", c="#3E5F7F", open=.16, inner="#B9AE9C", seed=15), bot=dict(k="cargo", c="#B8925F", shoe="#EFEAE0")),
 "isle":    dict(hair=("theo", 106533599599015, "#33201A"), top=dict(k="knit", c="#EBD9AE", c2="#B4532E", c3="#8C7A3C"), bot=GREY),
 "trench":  dict(hair=("principal", 15280099803, "#A39C94"), top=dict(k="trench", c="#CF8F22"), bot=dict(k="slacks", c="#1B1918", shoe="#0f0e0e", sole="#1d1b1a")),
 "pinkc":   dict(hair=("skye", 5645317235, "#D9C7A8"), top=dict(k="cardigan", c="#7C2E3C", seed=16), bot=dict(k="cord", c="#A5805E", shoe="#F0ECE4")),
 "beanie":  dict(hair=("zoe", 82563746282309, "#EDE9E4"), top=dict(k="stripes", c="#3A3A3E", c2="#B9B2A4", n=3.4, seed=17), bot=dict(k="jeans", c="#2C3448", shoe="#E8E4DC")),
}

# "The Substitute"
CAST.update({
 "mom":     dict(CAST["red"], hair=("mom", 14770789212, "#5A3222")),
 "real":    dict(CAST["isle"], hair=("nora", 10154313766, "#EBCF3A")),          # Sam's yellow hair: the clue
 "kidcoat": dict(CAST["kid"], top=dict(k="jacket", c="#33566E", open=.2, inner="#EFCB1D", cuff="#E9E4DA", seed=41)),     # Sam in his coat (part 2)
 "head":    dict(CAST["suit2"], hair=("principal", 15280099803, "#6E6A66")),
 "driver":  dict(hair=("ben", 119537025570923, "#2B211D"), top=dict(k="jacket", c="#34506E", open=.1, inner="#E9E4DA", seed=31), bot=dict(k="slacks", c="#23262C", shoe="#15120f")),
})
# Real Roblox catalogue clothing (ids). Anything not listed keeps its painted garment.
_REAL = {
 "brother": dict(pants=732302358), "hoodie": dict(shirt=7375563093, pants=124921791), "plaid": dict(shirt=9069617976, pants=124921791),
 "convict": dict(pants=11887310541), "suit": dict(shirt=10268730314, pants=5330985959), "suit2": dict(shirt=132833751, pants=5330985959),
 "green": dict(pants=11887310541), "red": dict(under="#E6E1D8", shirt=515102972, pants=9328549614), "olive": dict(shirt=2072082108, pants=732302358),
 "checker": dict(pants=7127503344), "denim": dict(pants=5910814765), "isle": dict(shirt=11379755463, pants=11887310541),
 "mom": dict(under="#E6E1D8", shirt=515102972, pants=9328549614), "real": dict(shirt=11379755463, pants=9328549614), "head": dict(shirt=132833751, pants=5330985959),
 "trench": dict(pants=5330985959), "beanie": dict(shirt=13336456544, pants=7127503344),
}
for _n, _r in _REAL.items(): CAST[_n].update(_r)

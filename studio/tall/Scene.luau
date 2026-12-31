-- "The Tall One". Every shot hangs on a spoken line (T), so a new voice moves the pictures by itself.
-- One single place: the bedroom is really upstairs in his house, and the time of day never changes (night is made with colours). In The Copy Town far-away sets and a changing clock made the light jump.
S.FOV = 45
S.VERSION = "Tall One 1"
S.LENGTH += .7
S.NEWFACES = true
S.OLD = { ok = "flat", mad = "angry", sad = "worried", cry = "cry", scared = "scared", shock = "oh", happy = "happy" }
S.CAST = {
	Kid = { hat = "124401168038606", shirt = 14919932951, pants = 16776413771, skin = PALE, c = { RGB(232, 184, 30), RGB(40, 62, 110), RGB(110, 180, 70) } },
	Mom = { hair = 91293920750935, shirt = 104095521884995, pants = 11946484803, skin = PALE, c = { RGB(70, 120, 96), RGB(90, 120, 160), RGB(110, 62, 34) } },
	Dad = { hat = "13864289919", shirt = 14507160451, pants = 6429478307, skin = PALE, c = { RGB(38, 110, 46), RGB(130, 160, 200), RGB(16, 16, 18) } },
	Mayor = { hat = "163538941", shirt = 11442958768, pants = 71727134703037, skin = PALE, c = { RGB(26, 36, 84), RGB(24, 40, 90), RGB(16, 16, 18) } },
	Pink = { hat = "233615431", shirt = 18226760311, pants = 8504153686, skin = PALE, c = { RGB(240, 190, 210), RGB(236, 214, 220), RGB(200, 150, 60) } },
	Green = { hat = "95865053056811", shirt = 70652089669716, pants = 9874237101, skin = TAN, c = { RGB(180, 30, 30), RGB(30, 120, 70), RGB(150, 60, 36) } },
	Denim = { hat = "236398736", shirt = 12239728653, pants = 126564356923511, skin = PALE, c = { RGB(60, 90, 140), RGB(34, 54, 84), RGB(20, 150, 150) } },
	Stripe = { hat = "16168990105", shirt = 86664651953198, pants = 71790315773304, skin = TAN, c = { RGB(50, 110, 70), RGB(70, 54, 42), RGB(210, 210, 212) } },
	Orange = { hat = "262391075", shirt = 6204342937, pants = 119259572331729, skin = BROWN, c = { RGB(90, 150, 180), RGB(120, 130, 140), RGB(150, 50, 220) } },
	Teacher = { hair = 119537025570923, shirt = 6306009157, pants = 115150243110483, skin = TAN, c = { RGB(160, 190, 170), RGB(34, 36, 48), RGB(92, 70, 54) } },
	Baker = { hat = "134793570265949", shirt = 90063152845743, pants = 11156354025, skin = BROWN, c = { RGB(240, 130, 170), RGB(96, 72, 66), RGB(230, 200, 30) } },
	Knit = { hat = "221175236", shirt = 11799864811, pants = 8470271078, skin = TAN, c = { RGB(196, 180, 156), RGB(24, 24, 28), RGB(110, 24, 34) } },
	Flannel = { hair = 32278814, shirt = 114389149277074, pants = 17408639702, skin = TAN, c = { RGB(180, 36, 34), RGB(50, 50, 54), RGB(60, 40, 30) } },
}
local CROWD = { "Pink", "Green", "Denim", "Stripe", "Orange", "Teacher", "Baker", "Knit", "Flannel" }      -- 9 is the neighbour who meets the pole
-- the look: Player.client.luau puts these on
S.clock = 14.6
local NIGHT, DAWN = RGB(42, 60, 120), RGB(250, 196, 160)
S.LIGHT = { ClockTime = 14.6, GeographicLatitude = 24, EnvironmentDiffuseScale = 0, EnvironmentSpecularScale = 0, ShadowSoftness = .25 }
S.LOOKS = { bloom = { Intensity = .55, Size = 30, Threshold = 1.5 }, dof = { FarIntensity = .32, NearIntensity = .1 } }
local MOODS = {
	night = { Brightness = 1.15, Ambient = RGB(66, 74, 116), OutdoorAmbient = RGB(74, 88, 136), FogColor = NIGHT, FogStart = 22, FogEnd = 330 },
	dawn = { Brightness = 1.9, Ambient = RGB(136, 122, 126), OutdoorAmbient = RGB(150, 136, 140), FogColor = DAWN, FogStart = 60, FogEnd = 520 },
}
local WOOD, DARKWOOD, GOLD, WHITE, INK = RGB(196, 142, 92), RGB(110, 68, 44), RGB(236, 186, 74), RGB(232, 234, 242), RGB(18, 18, 26)
local WARM = RGB(255, 206, 120)
local M = Enum.Material
local NOWHERE = CF(0, -6000, 0)
local function put(root, models, name, cf, yaw)
	if not models[name] then return end
	local m = models[name]:Clone()
	cf = cf * ANG(0, rad(yaw or 0), 0)
	for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.CFrame = cf * d.CFrame end end
	m.Parent = root
	return m
end
local function lamp(p, color, range, bright, shadows) local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness, l.Shadows, l.Parent = color, range, bright, shadows or false, p; return l end
local function sign(root, text, size, cf, back, ink) local p = part(root, "Sign", size, cf * ANG(0, rad(180), 0), back); words(p, text, ink); return p end

-- ---------------------------------------------------------------- the town at night. The road runs along Z; his house is on the left
local function house(root, cf, w, d, h, color, lit)      -- its front looks to +Z
	part(root, "House", V(w, h, d), cf * CF(0, h / 2, 0), color)
	for i = 0, 4 do part(root, "Gable", V(w * (1 - i / 5) - .6, w * .085, d - .2), cf * CF(0, h + w * .042 + i * w * .085, 0), color) end
	for _, s in { -1, 1 } do part(root, "Roof", V(w * .62, .7, d + 1.8), cf * CF(s * w * .27, h + w * .21, 0) * ANG(0, 0, rad(s * -40)), RGB(66, 48, 74), M.Slate) end
	for _, q in { { -w * .27, h * .72 }, { w * .27, h * .72 }, { -w * .27, h * .28 } } do
		part(root, "Trim", V(3.4, 3.4, .3), cf * CF(q[1], q[2], d / 2 + .1), WHITE)
		local g = part(root, "Glass", V(2.8, 2.8, .3), cf * CF(q[1], q[2], d / 2 + .2), lit and WARM or RGB(28, 36, 66), lit and M.Neon or nil); g.CastShadow = false
		part(root, "Bar", V(.2, 2.8, .34), cf * CF(q[1], q[2], d / 2 + .24), WHITE); part(root, "Bar", V(2.8, .2, .34), cf * CF(q[1], q[2], d / 2 + .24), WHITE)
	end
	part(root, "Door", V(2.8, 5.8, .4), cf * CF(w * .25, 2.9, d / 2 + .15), RGB(150, 52, 50), M.Wood)
end
local LAMPS = { { -8.6, 22, 180 }, { 8.6, -4, 0 }, { -8.6, -30, 180 }, { 8.6, -56, 0 } }
local HX, HZ, UP = -23, 1, 11.6                  -- the middle of his room, and how high its floor is
local ROOM = V(HX, UP, HZ)
local WX = -12                                   -- his window looks onto the street here (x), middle at z = HZ, height 17.4
local SCHOOL = V(0, 0, 96)
local function myhouse(root, models)
	local wall, inside = RGB(104, 128, 170), RGB(98, 132, 168)
	local o = CF(HX, 0, HZ)
	part(root, "Ground floor", V(22, 11, 22), o * CF(0, 5.5, 0), wall, M.WoodPlanks)
	for _, z in { -1, 1 } do part(root, "Side", V(22, 12.6, .8), o * CF(0, UP + 5.7, z * 10.6), wall); part(root, "SideIn", V(21, 11.6, .3), o * CF(0, UP + 5.7, z * 10.1), inside) end
	part(root, "Back", V(.8, 12.6, 21.4), o * CF(-10.6, UP + 5.7, 0), wall); part(root, "BackIn", V(.3, 11.6, 20.6), o * CF(-10.1, UP + 5.7, 0), inside)
	for _, q in { { 6.6, 0, 7.4 }, { 6.6, 0, -7.4 } } do part(root, "Front", V(.8, 12.6, q[1]), o * CF(10.6, UP + 5.7, q[3]), wall); part(root, "FrontIn", V(.3, 11.6, q[1]), o * CF(10.1, UP + 5.7, q[3]), inside) end
	part(root, "Under", V(1, 2.8, 8.4), o * CF(10.5, UP + .9, 0), wall); part(root, "Over", V(1, 2.8, 8.4), o * CF(10.5, UP + 10.6, 0), wall)
	for _, q in { { .5, 8.8, 2.4, 0 }, { .5, 8.8, 9.2, 0 }, { 7, .5, 5.8, 4.2 }, { 7, .5, 5.8, -4.2 } } do part(root, "WindowFrame", V(1.5, q[1], q[2]), o * CF(10.6, UP + q[3], q[4]), WHITE) end
	part(root, "WindowBar", V(.3, 6.6, .25), o * CF(10.6, UP + 5.8, 0), WHITE); part(root, "WindowBar", V(.3, .25, 8), o * CF(10.6, UP + 5.8, 0), WHITE)
	local g = part(root, "Pane", V(.1, 6.6, 8), o * CF(10.7, UP + 5.8, 0), RGB(150, 190, 240)); g.Transparency, g.CastShadow = .88, false
	part(root, "Ceiling", V(21, .5, 21), o * CF(0, UP + 11.6, 0), RGB(214, 218, 232)); part(root, "Boards", V(21, .6, 21), o * CF(0, UP - .3, 0), RGB(176, 128, 86), M.WoodPlanks)
	for i = 0, 5 do part(root, "Gable", V(22, 1.7, 21 * (1 - i / 6)), o * CF(0, UP + 12.7 + i * 1.7, 0), wall) end
	for _, s in { -1, 1 } do part(root, "Roof", V(24, .8, 15.6), o * CF(0, UP + 17, s * 5.7) * ANG(rad(s * 43), 0, 0), RGB(66, 48, 74), M.Slate) end
	-- front door, step and porch light
	part(root, "Step", V(4, .6, 6), o * CF(12.6, .3, 6), RGB(150, 146, 160), M.Concrete)
	for _, q in { { 9.4, .6, 4.7, 2.8 }, { 9.4, .6, 4.7, -2.8 }, { .6, 6.2, 9.5, 0 } } do part(root, "Jamb", V(.8, q[1], q[2]), o * CF(11.1, q[3], 6 + q[4]), WHITE) end
	part(root, "Hall", V(.4, 9, 5), o * CF(11, 4.7, 6), RGB(255, 214, 140), M.Neon)
	S.door = { part(root, "Door", V(.5, 8.8, 5), CF(), RGB(180, 52, 54), M.Wood), CF(HX + 11.5, 4.7, HZ + 8.5) }
	local l = part(root, "PorchLight", V(.8, 1.3, .8), o * CF(11.6, 8, 1.6), WARM, M.Neon); lamp(l, WARM, 20, 1.6, true)
	local spot = part(root, "WindowLight", V(.4, .4, .4), CF(WX + 2.4, 19.6, HZ + 4.6), WARM); spot.Transparency = 1; lamp(spot, RGB(255, 214, 150), 17, 1.5)      -- lights up whatever comes to the window
	-- the room
	part(root, "Rug", V(8, .14, 9), CF(ROOM) * CF(1.6, .07, 1), RGB(70, 104, 178), M.Fabric); part(root, "RugIn", V(6.6, .16, 7.6), CF(ROOM) * CF(1.6, .08, 1), RGB(236, 200, 96), M.Fabric)
	put(root, models, "bed", CF(ROOM) * CF(4.4, 0, -5.6), 0); put(root, models, "bookshelf", CF(ROOM) * CF(-3, 0, 8.6), 180); put(root, models, "bedlamp", CF(ROOM) * CF(-1.4, 0, -8.4), 0)
	S.lamp = part(root, "LampLight", V(.4, .4, .4), CF(ROOM) * CF(-1.4, 5.4, -7), WARM); S.lamp.Transparency = 1; lamp(S.lamp, WARM, 26, 1.3)
	for i, q in { { -9.9, 7.6, 2, RGB(222, 80, 74) }, { -9.9, 7, 5, RGB(110, 180, 110) } } do part(root, "Poster", V(.1, 2.8, 2), CF(ROOM) * CF(q[1], q[2], q[3]), q[4]) end
	S.curtains = {}
	for _, s in { -1, 1 } do for k = 0, 4 do table.insert(S.curtains, { part(root, "Curtain", V(.5, 8.2, 1.1), CF(), k % 2 == 0 and RGB(206, 84, 74) or RGB(184, 66, 62), M.Fabric), s, k }) end end
	part(root, "Rod", V(.3, .3, 11.4), CF(ROOM) * CF(9.3, 9.9, 0), GOLD, M.Metal)
	S.blanket = part(root, "Blanket", V(4.4, .5, 4.6), CF(), RGB(66, 112, 200), M.Fabric)
end
local function tree(root, x, z, h, i)
	part(root, "Trunk", V(1.6, h * .5, 1.6), CF(x, h * .25, z), RGB(58, 42, 40), M.Wood)
	for k = 0, 3 do local w = h * (.42 - k * .09); part(root, "Leaves", V(w, h * .2, w), CF(x, h * (.36 + k * .17), z) * ANG(0, rad(i * 31 + k * 24), 0), k % 2 == 0 and RGB(28, 66, 56) or RGB(34, 78, 62)) end
end
local function town(root, models)
	part(root, "Grass", V(460, 1, 460), CF(0, -.62, -40), RGB(58, 104, 70), M.Grass)
	part(root, "Road", V(14, .4, 210), CF(0, -.14, -15), RGB(66, 70, 88), M.Asphalt)
	for i = 0, 22 do part(root, "Dash", V(.6, .44, 4), CF(0, -.12, 84 - i * 9), RGB(206, 208, 216)) end
	for _, s in { -1, 1 } do part(root, "Pavement", V(4.6, .6, 210), CF(s * 9.4, -.1, -15), RGB(140, 142, 160), M.Concrete) end
	myhouse(root, models)
	house(root, CF(-23, 0, -28) * ANG(0, rad(90), 0), 18, 16, 14, RGB(150, 120, 96), true); house(root, CF(-23, 0, -76) * ANG(0, rad(90), 0), 18, 16, 15, RGB(120, 96, 130), true)
	house(root, CF(24, 0, 14) * ANG(0, rad(-90), 0), 20, 17, 15, RGB(160, 100, 96), true); house(root, CF(23, 0, -12) * ANG(0, rad(-90), 0), 17, 16, 13, RGB(98, 136, 124), false); house(root, CF(23, 0, -78) * ANG(0, rad(-90), 0), 18, 16, 14, RGB(150, 140, 100), true)
	house(root, CF(-23, 0, 34) * ANG(0, rad(90), 0), 18, 16, 14, RGB(110, 140, 110), true); house(root, CF(24, 0, 44) * ANG(0, rad(-90), 0), 18, 17, 14, RGB(112, 120, 160), true)
	put(root, models, "tudor", CF(-23, 0, -52), 90)
	-- the bank
	local b = CF(25, 0, -44) * ANG(0, rad(-90), 0)
	part(root, "Bank", V(26, 27, 18), b * CF(0, 13.5, 0), RGB(176, 168, 150)); part(root, "BankTop", V(28, 2, 20), b * CF(0, 28, 0), RGB(200, 192, 172)); part(root, "BankStep", V(24, 1, 5), b * CF(0, .5, 10.6), RGB(190, 186, 176), M.Concrete)
	for i = -2, 2 do part(root, "Column", V(18, 2, 2), b * CF(i * 5, 10, 10.4) * UPRIGHT, RGB(214, 208, 192), nil, CYL) end
	part(root, "Beam", V(25, 3.4, 3.4), b * CF(0, 20.6, 10.2), RGB(200, 192, 172)); sign(root, "BANK", V(13, 4.6, .4), b * CF(0, 24.6, 9.4), RGB(30, 60, 50), GOLD)
	-- the school
	local s = CF(SCHOOL) * ANG(0, rad(180), 0)
	part(root, "School", V(46, 17, 16), s * CF(0, 8.5, 0), RGB(182, 92, 74), M.Brick); part(root, "SchoolTop", V(48, 1.4, 18), s * CF(0, 17.6, 0), WHITE); sign(root, "SCHOOL", V(17, 4.4, .4), s * CF(0, 14, 8.3), RGB(250, 214, 90), RGB(150, 40, 40))
	for _, x in { -18, -11, 11, 18 } do for _, y in { 4.6, 11 } do if math.abs(x) > 12 or y < 9 then part(root, "SchoolWindow", V(4.6, 4, .3), s * CF(x, y, 8.1), RGB(150, 200, 236)); part(root, "Bar", V(.25, 4, .4), s * CF(x, y, 8.2), WHITE) end end end
	part(root, "SchoolDoor", V(6.4, 7.6, .4), s * CF(0, 3.8, 8.2), RGB(60, 96, 160), M.Wood); part(root, "Bar", V(.2, 7.6, .5), s * CF(0, 3.8, 8.3), WHITE)
	-- lamps, benches, trees
	S.lampglow = {}
	for _, q in LAMPS do
		local c = CF(q[1], 0, q[2]) * ANG(0, rad(q[3]), 0)      -- the arm hangs over the road
		part(root, "Pole", V(.5, 12, .5), c * CF(0, 6, 0), INK, M.Metal); part(root, "PoleFoot", V(1.1, 1.2, 1.1), c * CF(0, .6, 0), INK, M.Metal); part(root, "PoleArm", V(2.6, .3, .3), c * CF(-1.1, 12, 0), INK, M.Metal); part(root, "PoleHat", V(1.7, .3, 1.7), c * CF(-2.2, 11.8, 0), INK, M.Metal)
		local g = part(root, "LampGlow", V(1.1, 1.1, 1.1), c * CF(-2.2, 11.2, 0), WARM, M.Neon, BALL); g.CastShadow = false; lamp(g, RGB(255, 190, 104), 34, 1.9, true)
	end
	put(root, models, "bench", CF(9.6, .1, 6), 180)
	for i = 0, 43 do tree(root, -84 + (i * 53) % 168, -112 - (i * 29) % 46, 24 + (i * 17) % 18, i) end
	for i, q in { { -11, 15 }, { 12, 27 }, { -12, -15 }, { 12, -25 }, { -12, -40 }, { 12, -66 }, { -12, 46 } } do tree(root, q[1] < 0 and q[1] - 1 or q[1] + 1, q[2], 11 + i % 3 * 2, i) end
	-- the sky: five big panels that shine in exactly one colour, the moon and stars
	S.sky = {}
	for _, q in { { V(1400, 900, 6), CF(0, 200, -480) }, { V(1400, 900, 6), CF(0, 200, 480) }, { V(6, 900, 1400), CF(-480, 200, 0) }, { V(6, 900, 1400), CF(480, 200, 0) }, { V(1400, 6, 1400), CF(0, 420, 0) } } do table.insert(S.sky, glow(part(root, "Sky", q[1], q[2], NIGHT), NIGHT)) end
	S.moon = {}
	for i, r in { 44, 36, 30 } do local p = part(root, "Moon", V(r, r, 1), CF(), i == 3 and RGB(236, 242, 255) or RGB(120, 144, 210), M.Neon); round(p); p.CastShadow, p.Transparency = false, i == 3 and 0 or .84; S.moon[i] = { p, CF(-70, 118, -300 - i) } end
	for i = 1, 46 do local p = part(root, "Star", V(.9, .9, .9), CF(), RGB(236, 240, 255), M.Neon, BALL); p.CastShadow = false; table.insert(S.moon, { p, CF(-230 + (i * 97) % 460, 90 + (i * 61) % 190, -290) }) end
end

-- ---------------------------------------------------------------- the Tall One: real knees and elbows, so he can walk, bend and reach
local THIGH, SHIN, ARM, FORE = 18.6, 18.6, 16.4, 16.8
local function newTall(root, o)
	local a = { list = {}, on = true }
	local function p(name, size, color, mat, shape, mesh) local q = part(root, name, size, NOWHERE, color, mat, shape); if mesh then round(q) end; local e = { q, size }; table.insert(a.list, e); return e end
	local SK, COAT = o.skin or RGB(104, 116, 172), o.coat or RGB(30, 34, 66)
	a.dress = o.dress
	a.thigh, a.shin, a.shoe, a.arm, a.fore, a.tail, a.hand = {}, {}, {}, {}, {}, {}, {}
	for i = 1, 2 do
		a.thigh[i], a.shin[i], a.shoe[i] = p("TallThigh", V(1.7, 1.7, THIGH + .8), SK), p("TallShin", V(1.4, 1.4, SHIN + .7), SK), p("TallShoe", V(2.4, 1.3, 5), INK)
		a.arm[i], a.fore[i], a.tail[i] = p("TallArm", V(1.5, 1.5, ARM + .7), COAT, M.Fabric), p("TallFore", V(1.15, 1.15, FORE + .5), SK), p("TallTail", V(2.5, .6, 14), COAT, M.Fabric)
		local h = { p("TallPalm", V(2, .8, 1.9), SK) }
		for f = 1, 4 do h[f * 2], h[f * 2 + 1] = p("TallFinger", V(.42, .42, 2.3), SK), p("TallFinger", V(.34, .34, 2.1), SK) end
		a.hand[i] = h
	end
	a.body, a.neck = p("TallBody", V(o.dress and 5 or 4.4, 2.8, 17), COAT, M.Fabric), p("TallNeck", V(1.2, 1.2, 4.6), SK)
	if o.dress then a.skirt = p("TallSkirt", V(8, 5.6, 22), COAT, M.Fabric) end
	a.front = {}      -- things on the chest
	local function chest(size, cf, color, mat, shape) table.insert(a.front, { p("TallChest", size, color, mat, shape), cf }) end
	if o.tie then chest(V(2.2, 4.4, .3), CF(0, 5.6, -1.42), RGB(196, 202, 220)); chest(V(.8, 6.4, .3), CF(0, 4.6, -1.62), RGB(196, 34, 46), M.Fabric); chest(V(1.1, .9, .4), CF(0, 7.6, -1.66), RGB(196, 34, 46), M.Fabric) end
	if o.pearls then for k = -4, 4 do chest(V(.8, .8, .8), CF(k * .5, 5.6 + k * k * .13, -1.6), WHITE, nil, BALL) end end
	a.head = {}
	local function head(size, cf, color, mat, shape, mesh, tag) local e = p("TallHead", size, color, mat, shape, mesh); table.insert(a.head, { e, cf, tag }); return e end
	local h = head(V(8.6, 4.3, 4.3), CF(), SK); local hm = Instance.new("SpecialMesh"); hm.MeshType, hm.Scale, hm.Parent = Enum.MeshType.Head, V(1.25, 1.25, 1.25), h[1]
	for _, s in { -1, 1 } do
		local e = head(V(1.15, 1.45, .5), CF(s * 1.02, .42, -2.5), RGB(255, 224, 130), M.Neon, nil, true, "eye"); e[1].CastShadow = false
		head(V(.42, .62, .3), CF(s * .98, .36, -2.74), INK, nil, nil, true, "pupil")
		head(V(1.5, .3, .4), CF(s * 1.1, 1.72, -2.42) * ANG(0, rad(s * -10), rad(s * -14)), INK, nil, nil, nil, "brow")
		for k = 0, 13 do local b = k / 14 * math.pi * 2; head(V(.2, .46, .2), CF(s * 1.06 + cos(b) * .98, .4 + sin(b) * .98, -2.86) * ANG(0, 0, b), GOLD, M.Metal, nil, nil, "glasses") end
		head(V(.16, .16, 2.3), CF(s * 2.3, .5, -1.75) * ANG(0, rad(s * 14), 0), GOLD, M.Metal, nil, nil, "glasses")
	end
	head(V(.5, .18, .18), CF(0, .5, -2.9), GOLD, M.Metal, nil, nil, "glasses")
	for k = -4, 3 do local x = (k + .5) * .3; head(V(.36, .2, .24), CF(x, -1.35 + x * x * .24, -2.62 + x * x * .06) * ANG(0, 0, math.atan(x * .48)), INK, nil, nil, nil, "mouth") end
	if o.bun then head(V(5.8, 2.6, 5.8), CF(0, 1.7, .5), o.bun, nil, nil, true); head(V(3, 3, 3), CF(0, 3.7, .8), o.bun, nil, BALL)
	elseif o.hat then head(V(9, .4, 9), CF(0, 2.5, 0), o.hat, M.Fabric); head(V(5, 2.8, 5), CF(0, 4, 0), o.hat, M.Fabric)
	else for k, q in { { -1.6, .3 }, { -.8, -1.1 }, { 0, -.4 }, { .8, -1.3 }, { 1.6, 0 }, { .2, 1.1 }, { -1, 1.2 } } do head(V(.7, 1.9 + (k % 3) * .4, .7), CF(q[1], 3, q[2]) * ANG(rad(q[2] * 9), 0, rad(q[1] * -13)), o.hair or INK) end end
	a.light = lamp(h[1], RGB(255, 220, 130), 16, .8)
	return a
end
local function bar(e, a, b, k, up)               -- lays a part from a to b
	local d = b - a; if d.Magnitude < .01 then d = V(0, -.01, 0) end
	local u = math.abs(d.Unit:Dot(up)) > .95 and V(0, 1, 0) or up
	e[1].CFrame = CFrame.lookAt((a + b) / 2, (a + b) / 2 + d, u)
end
local function bendy(a, b, l1, l2, hint)          -- from a to b with one joint in between
	local d = b - a; local L = math.clamp(d.Magnitude, 1, (l1 + l2) * .998); local dir = d.Unit
	local x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); local h = math.sqrt(math.max(0, l1 * l1 - x * x))
	local side = hint - dir * hint:Dot(dir); side = side.Magnitude > .01 and side.Unit or V(0, 0, 1)
	return a + dir * x + side * h, a + dir * L
end
-- p: at, yaw, hip (height), lean {forward, sideways}, bend (at the waist), look {up, turn, tilt}, walk (phase), stride, hands[1 left, 2 right] = where the wrist goes, dirs, curl, k (size), glasses, blink, smile
local function playTall(a, p)
	if not p then if a.on then a.on = false; for _, e in a.list do e[1].CFrame = NOWHERE end end return end
	a.on = true
	local k = p.k or 1
	if k ~= a.k then a.k = k; for _, e in a.list do e[1].Size = e[2] * k end; a.light.Range = 16 * k end
	local R = CF(p.at) * ANG(0, rad(p.yaw or 0), 0)
	local F, X = R.LookVector, R.RightVector
	local hipY, lean, st = (p.hip or 36.2) * k, p.lean or { 0, 0 }, p.stride or 9
	local feet, lift = {}, {}
	for i = 1, 2 do
		local s = i == 1 and -1 or 1; local z, y = 0, 0
		if p.walk then local w = p.walk + (i == 1 and 0 or math.pi); z, y = -sin(w) * st, math.max(0, cos(w)) * 5 end
		if p.feet and p.feet[i] then feet[i] = p.feet[i] else feet[i] = R * V(s * 2.5 * k, (1.3 + y) * k, z * k) end
		lift[i] = y
	end
	local B = R * ANG(rad(-lean[1]), 0, rad(-lean[2]))
	local hip = B * CF(0, hipY - (p.walk and math.abs(sin(p.walk)) * 1.3 or 0) * k, 0)
	local top = hip * ANG(rad(-(p.bend or 0)), 0, 0)
	for i = 1, 2 do
		local s = i == 1 and -1 or 1
		local h = hip * V(s * 1.3 * k, 0, 0); local knee, foot = bendy(h, feet[i], THIGH * k, SHIN * k, F)
		bar(a.thigh[i], h, knee, k, F); bar(a.shin[i], knee, foot, k, F)
		a.shoe[i][1].CFrame = CF(foot) * (R - R.Position) * ANG(rad(lift[i] * -4), 0, 0) * CF(0, -.55 * k, -1.2 * k)
		if a.dress then a.tail[i][1].CFrame = NOWHERE else a.tail[i][1].CFrame = CFrame.lookAt(hip * V(s * 1.5 * k, .6 * k, .9 * k), knee + (X * s * .8 - F * .8) * k, X) * CF(0, 0, -6.4 * k) * ANG(0, 0, rad(90)) end
		local sh = top * V(s * 2.7 * k, 14.6 * k, 0)
		local w = p.hands and p.hands[i] or sh + (X * s * (2.6 + (p.wide or 0)) + V(0, -30, 0) + F * (3 + (p.walk and sin(p.walk + (i == 1 and math.pi or 0)) * -9 or 0))) * k
		local elbow, wrist = bendy(sh, w, ARM * k, FORE * k, (X * s * 1 - F * .8 + V(0, -.2, 0)))
		bar(a.arm[i], sh, elbow, k, F); bar(a.fore[i], elbow, wrist, k, F)
		local dir = p.dirs and p.dirs[i] or wrist - elbow
		local H = CFrame.lookAt(wrist, wrist + dir, p.palm and p.palm[i] or (math.abs(dir.Unit:Dot(F)) > .9 and V(0, 1, 0) or F))
		if p.hands and p.hands[i] then a["wrist" .. i] = H else a["wrist" .. i] = H end
		local c = p.curl and p.curl[i] or .25
		a.hand[i][1][1].CFrame = H * CF(0, 0, -.7 * k)
		for f = 1, 4 do
			local cc = c == "point" and (f == 2 and .04 or 1.25) or type(c) == "number" and c or .25
			local j = H * CF((f - 2.5) * .55 * k, 0, -1.5 * k) * ANG(-cc * .8, (f - 2.5) * -.12, 0)
			a.hand[i][f * 2][1].CFrame = j * CF(0, 0, -1 * k); a.hand[i][f * 2 + 1][1].CFrame = j * CF(0, 0, -2 * k) * ANG(-cc, 0, 0) * CF(0, 0, -.95 * k)
		end
	end
	a.body[1].CFrame = top * CF(0, 7.6 * k, 0) * ANG(rad(90), 0, 0)
	if a.skirt then a.skirt[1].CFrame = hip * CF(0, -9 * k, 0) * ANG(rad(90), 0, 0) end
	for _, q in a.front do q[1][1].CFrame = top * CF(0, 7.6 * k, 0) * CF(q[2].Position * k) * (q[2] - q[2].Position) end
	local look = p.look or { 0, 0, 0 }
	local n0, n1 = top * V(0, 15.4 * k, -.2 * k), top * V(0, 19 * k, -1.4 * k)
	bar(a.neck, n0, n1, k, F)
	local H = CF(n1 + (top.UpVector * 1.6 + F * .4) * k) * (R - R.Position) * ANG(0, rad(look[2] or 0), 0) * ANG(rad(look[1] or 0), 0, rad(look[3] or 0))
	a.face = H
	for _, q in a.head do
		local e, cf, tag = q[1], q[2], q[3]
		local hide = (tag == "glasses" or tag == "mouth" or tag == "pupil" or tag == "brow") and not p.glasses
		if tag == "eye" then e[1].Size = V(e[2].X, math.max(.12, e[2].Y * (1 - (p.blink or 0))), e[2].Z) * k end
		if tag == "pupil" and (p.blink or 0) > .5 then hide = true end
		if tag == "mouth" and p.sad then cf = CF(cf.X, -2.55 - cf.Y, cf.Z) * ANG(0, 0, -math.atan(cf.X * .48)) end
		e[1].CFrame = hide and NOWHERE or H * CF(cf.Position * k) * (cf - cf.Position)
	end
end

function S.build(parent, actors, models)
	local root = Instance.new("Folder"); root.Name = "Stage"
	town(root, models)
	local function new(name) return actor(actors[name]:Clone(), root) end
	S.kid, S.mom, S.dad, S.mayor, S.crowd, S.hats = new("Kid"), new("Mom"), new("Dad"), new("Mayor"), {}, {}
	for i, n in CROWD do S.crowd[i] = new(n) end
	S.everyone = { S.kid, S.mom, S.dad, S.mayor }; for _, a in S.crowd do table.insert(S.everyone, a) end
	for i, c in { RGB(236, 200, 120), RGB(200, 70, 66), RGB(80, 130, 200), RGB(120, 170, 96), RGB(150, 100, 190), RGB(240, 150, 60), RGB(240, 150, 180), RGB(120, 90, 70), RGB(214, 214, 222) } do      -- big hats, so nobody can see up
		S.hats[i] = { { part(root, "Brim", V(.2, 3.6, 3.6), CF(), c, M.Fabric, CYL), CF(0, .84, 0) * UPRIGHT }, { part(root, "Crown", V(1.1, 1.95, 1.95), CF(), c, M.Fabric, CYL), CF(0, 1.5, 0) * UPRIGHT }, { part(root, "Band", V(.34, 2.05, 2.05), CF(), INK, M.Fabric, CYL), CF(0, 1.1, 0) * UPRIGHT } }
	end
	S.tall = newTall(root, { tie = true }); S.others = {
		newTall(root, { dress = true, bun = RGB(186, 190, 214), pearls = true, coat = RGB(92, 44, 100), skin = RGB(132, 116, 176) }),
		newTall(root, { hat = RGB(40, 70, 62), coat = RGB(30, 62, 56), skin = RGB(96, 132, 156) }), newTall(root, { coat = RGB(84, 36, 46), skin = RGB(120, 104, 164), hair = RGB(120, 60, 40) }), newTall(root, { coat = RGB(52, 52, 60), skin = RGB(108, 122, 176), hat = RGB(90, 60, 40) }) }
	-- dad when he was small: his glasses and his tie
	S.dadly = {}
	for _, s in { -1, 1 } do for k = 0, 9 do local b = k / 10 * math.pi * 2; table.insert(S.dadly, { part(root, "Specs", V(.05, .16, .05), CF(), GOLD, M.Metal), CF(s * .26 + cos(b) * .22, .18 + sin(b) * .22, -.72) * ANG(0, 0, b), true }) end end
	table.insert(S.dadly, { part(root, "Specs", V(.12, .05, .05), CF(), GOLD, M.Metal), CF(0, .2, -.72), true })
	table.insert(S.dadly, { part(root, "Tie", V(.34, 1.4, .1), CF(), RGB(196, 34, 46), M.Fabric), CF(0, .2, -.55) }); table.insert(S.dadly, { part(root, "Knot", V(.42, .3, .14), CF(), RGB(196, 34, 46), M.Fabric), CF(0, .88, -.56) })
	S.ropes, S.rings = {}, {}
	for i = 1, 8 do S.ropes[i] = part(root, "Rope", V(.34, .34, 1), CF(), RGB(206, 170, 112), M.Fabric) end
	for i = 1, 6 do S.rings[i] = part(root, "RopeRing", V(2.1, 2.1, .7), CF(), RGB(206, 170, 112), M.Fabric) end
	-- the MISSING poster on a lamp post
	S.poster = { { part(root, "Poster", V(3.4, 4.6, .12), CF(), RGB(240, 232, 208)), CF() } }
	local t = part(root, "PosterText", V(3, .9, .06), CF(), RGB(240, 232, 208)); words(t, "MISSING", RGB(190, 30, 36)); table.insert(S.poster, { t, CF(0, 1.65, .08) * ANG(0, rad(180), 0) })
	for _, q in { { 1.5, 1.5, 0, .1, RGB(226, 176, 138), .1 }, { 1.7, .5, 0, .95, INK, .14 }, { 2.4, .9, 0, -1.5, RGB(38, 60, 90), .1 }, { .26, .8, 0, -1.45, RGB(196, 34, 46), .14 }, { .16, .3, -.34, .24, INK, .16 }, { .16, .3, .34, .24, INK, .16 }, { .6, .08, 0, -.3, INK, .16 } } do table.insert(S.poster, { part(root, "Drawing", V(q[1], q[2], .06), CF(), q[5]), CF(q[3], q[4], q[6]) }) end
	for _, s in { -1, 1 } do for _, q in { { .5, .06, 0, .22 }, { .5, .06, 0, -.22 }, { .06, .5, .25, 0 }, { .06, .5, -.25, 0 } } do table.insert(S.poster, { part(root, "Drawing", V(q[1], q[2], .06), CF(), GOLD), CF(s * .34 + q[3], .24 + q[4], .18) }) end end
	S.stars = {}; for i = 1, 6 do S.stars[i] = part(root, "BumpStar", V(.42, .42, .12), CF(), RGB(255, 220, 90), M.Neon) end
	S.stilts = {}; for i = 1, 4 do S.stilts[i] = part(root, "Skin", V(.86, 1, .86), CF(), PALE) end      -- how much he has outgrown his pajamas
	S.dust = {}; for i = 1, 14 do local p = part(root, "Dust", V(1, 1, 1), CF(), RGB(160, 164, 186), nil, BALL); p.CastShadow, p.Transparency = false, .4; S.dust[i] = p end
	S.motes = {}
	for i = 1, 50 do local d = i % 8 == 0 and .12 or .06; S.motes[i] = part(root, "Mote", V(d, d, d), CF(), RGB(210, 224, 255), M.Neon, BALL); S.motes[i].CastShadow = false end
	root.Parent = parent
	return root
end

-- ---------------------------------------------------------------- acting helpers
AWAY = V(0, -6000, 0)
local A
local function who(x, z, yaw, face, more) local p = { at = V(x, 0, z), yaw = yaw, face = face }; for k, v in more or {} do p[k] = v end return p end
local function idle(i, t, x, z, yaw, face, more)
	local p = who(x, z, yaw + 3 * sin(t * 1.1 + i), face, { up = math.abs(sin(t * 2.2 + i)) * .03, head = { 2, 6 * sin(t * 1.4 + i * 2), 0 }, la = { 5 * sin(t * 2 + i), 0, 4 }, ra = { -5 * sin(t * 2 + i), 0, 4 } })
	for k, v in more or {} do p[k] = v end
	return p
end
local function walk(p, t, speed, size)
	local s = sin(t * speed)
	p.ll, p.rl, p.up = { s * size, 0, 0 }, { -s * size, 0, 0 }, (p.up or 0) + math.abs(cos(t * speed)) * .16
	p.la, p.ra = p.la or { -s * size * .9, 0, 4 }, p.ra or { s * size * .9, 0, 4 }
	return p
end
local MOVES = { "_talk", "_flat", "_o", "_talk", "_flat", "_o", "_flat" }
local function say(mood, t) return mood .. MOVES[math.floor(t * 8.5) % #MOVES + 1] end
local function hit(t, a) return pop(t, A.t0 + a, A.t0 + a + .24) end
local function word(line, w) for _, c in S.CHUNKS do if c.from >= T[line][1] - .05 and c.from < T[line][2] and c.text:find(w, 1, true) then return c.from end end return T[line][1] end
local TAPS = { [8] = word(8, "THREE"), [20] = word(20, "THREE"), [22] = T[22][1] + .35 }
S.TAPS = TAPS
local function tapping(t, line) local s = 0; for i = 0, 2 do s = math.max(s, 1 - math.abs(t - TAPS[line] - .06 - i * .3) / .13) end return math.clamp(s, 0, 1) end
local DOWN = { -30, 0, 0 }
local function tall(x, z, yaw, more) local p = { at = V(x, 0, z), yaw = yaw }; for k, v in more or {} do p[k] = v end return p end
-- him at the window: he stands in the street, one arm reaching over
local function reach(t, line, more)
	local push = line and tapping(t, line) or 0
	local tip, dir = V(WX + .2 + .8 * (1 - push), 17.2 + .5 * (1 - push), HZ + .9), V(-.5, -.8, .34).Unit
	local p = tall(9, 1, 90, { bend = 24, look = { -26, 0, 0 }, hands = { V(16, 22, 12), tip - dir * 6 }, dirs = { nil, dir }, palm = { nil, V(-1, .4, 0) }, curl = { .25, "point" } })
	for k, v in more or {} do p[k] = v end
	return p
end
local function pull(i, t, z, x, u, face)        -- one of the townspeople on a rope
	local s = sin(t * 7 + i * .4)
	return who(x, z + s * .25 + u, 0, face, { lean = { 24 + 6 * s, 0, 0 }, la = { 82 + 8 * s, 0, -12 }, ra = { 74 - 8 * s, 0, -12 }, ll = { 26, 0, 4 }, rl = { -12, 0, 4 }, head = DOWN, up = -.2 })
end
local ROPESPOT = { { -4.4, 15 }, { -5.2, 19 }, { -4, 23 }, { -6, 27 }, { 4.4, 15.6 }, { 5.4, 19.6 }, { 4.2, 23.6 }, { 6, 27.4 } }
local function pullers(t, u, faces, slack) A.rope, A.slack = true, slack; for i, q in ROPESPOT do A.crowd[i] = pull(i, t, q[2], q[1], u, faces[i % #faces + 1]) end end
local FALL = { 4, -2 }                             -- where he stands when they pull
local ASLEEP = CFrame.fromMatrix(V(4.4, 3.5, -5.6), V(0, 0, 1), V(-1, 0, 0), V(0, -1, 0))

-- ---------------------------------------------------------------- the shots: line, how far into the line it starts, picture
local SHOTS = {
	-- 1  the rule
	{ 1, 0, function(t, u)
		A.tall = tall(1.4, mix(-62, -47, u), 180, { walk = t * 2.6 })
		A.kid = who(1.3, 9, 180, "scared_flat", { head = { -24, 6 * sin(t * 5), 0 }, la = { 10, 0, 6 }, ra = { 10, 0, 6 } })
		A.cam(V(mix(3.6, 3, u), mix(1.5, 1.8, u), mix(22, 20.6, u)), V(.6, mix(12, 14, u), -8), 62); A.focus = 14
	end },
	{ 1, .5, function(t, u)
		A.tall = tall(0, -26, 180, { look = { mix(-10, -46, ease(u, .3, .8)), 0, 0 }, blink = u < .22 and 1 - ease(u, .08, .22) or 0 })
		A.cam(V(2, 3, 4), V(0, mix(8, 52, ease(u, 0, .45)), -26), 48); A.focus = 40
	end },
	{ 1, .76, function(t, u)
		local g = ease(u, 0, .8)
		A.tall = tall(0, -12, 180, { bend = 40, look = { -40, 0, 0 }, hands = { nil, V(-.4, mix(34, 9, g), mix(6, 9, g)) }, dirs = { nil, V(0, -.5, 1) }, curl = { .25, mix(.05, .5, u) } })
		A.kid = who(.2, 15.6, 0, "gasp", { head = { 40, 0, 0 }, la = { 60 * g, 0, 60 }, ra = { 60 * g, 0, 60 } })
		A.cam(V(1.6, 2.2, 24), V(-.2, 12, 6), 58); A.focus = 14
	end },
	-- 2  nobody looks up
	{ 2, 0, function(t, u)
		for i, q in { { -3.2, 4 }, { 0, 0 }, { 3.4, 5 }, { -5, -6 }, { 5.6, -7 }, { 1.8, -11 } } do A.crowd[i] = walk(who(q[1], q[2] + u * 6, 180, "ok_flat", { head = DOWN }), t + i, 7, 26); A.hat[i] = 1 end
		A.cam(V(mix(2, .6, u), mix(8, 7, u), 23), V(0, 3.4, 0), 44)
	end },
	-- 3  big hats, shoes
	{ 3, 0, function(t, u)
		local g = hit(t, .15)
		A.crowd[7] = idle(7, t, -1.9, 8, 172, "meh", { la = { 30, 0, 128 * g }, ra = { 30, 0, 128 * g }, head = { -12, 8, 0 } }); A.crowd[6] = idle(6, t, 2, 7.6, 188, "ok_flat", { la = { 30, 0, 128 * g }, ra = { 30, 0, 128 * g }, head = { -12, -8, 0 } }); A.hat[7], A.hat[6] = 1 + .4 * g, 1 + .4 * g
		A.cam(V(0, 4.6, mix(19, 17.8, u)), V(0, 4.6, 8), 44)
	end },
	{ 3, .5, function(t, u)
		for i, q in { { -2.4, 6 }, { .4, 3 }, { 3, 6.4 } } do A.crowd[i + 2] = walk(who(q[1], q[2] + u * 4, 180, "sad_flat", { head = { -42, 0, 0 }, lean = { -14, 0, 0 } }), t + i * .7, 7.5, 30); A.hat[i + 2] = 1 end
		A.cam(V(mix(1.4, .6, u), 1, mix(21, 20.4, u)), V(.2, 3, 6), 48)
	end },
	-- 4  the neighbour and the pole
	{ 4, 0, function(t, u)
		local w = (t - A.t0) / .52; local n = math.floor(w); local f = w - n
		local z = -4 + .95 + (f < .55 and mix(3.2, 0, f / .55) or mix(0, 3.2, (f - .55) / .45))
		local b = f > .5 and f < .8
		A.crowd[9] = walk(who(8.6, z, 0, b and "wobble" or "ok_flat", { head = { b and 20 or -30, 0, 0 }, lean = { b and 14 or -6, 0, 0 } }), t, 12, 26); A.hat[9] = 1
		if b then A.stars = V(8.6, 6.4, z); A.starT = (f - .5) / .3 end
		A.cam(V(mix(-3.4, -2, u), 5, mix(6, 4.6, u)), V(8.2, 4.4, -2), 46)
	end },
	{ 4, .72, function(t, u)
		A.crowd[9] = who(8.6, -.6, 176, "wobble", { head = { 8, 0, 10 * sin(t * 6) }, lean = { 0, 0, 6 * sin(t * 6) }, la = { 10, 0, 20 }, ra = { 40, 0, 130 } }); A.hat[9] = 1
		A.stars, A.starT = V(8.6, 6.9, -.6), nil
		A.cam(V(7.6, 5, mix(10, 9, u)), V(8.6, 5, -.6), 42)
	end },
	-- 5  two poles that aren't poles
	{ 5, 0, function(t, u)
		A.tall = tall(-1.5, -16, 180, { hands = {} })
		A.kid = who(2.6, 6, 180, say("ok", t), { ra = { 8, 0, 5 }, la = { 30, 0, 90 * hit(t, .9) }, head = { 2, mix(0, -14, u), 0 } })
		A.cam(V(mix(2.4, 1.6, u), 4.8, mix(15.4, 14, u)), V(.9, 5.6, 2), 50); A.focus = 11
	end },
	{ 5, .6, function(t, u)
		A.tall = tall(0, -14, 180)
		A.cam(V(mix(-1, .4, u), 2.4, mix(6, 1, u)), V(0, mix(7, 9, u), -14), 50); A.focus = 16
	end },
	-- 6  LEGS
	{ 6, 0, function(t, u)
		A.tall = tall(0, mix(-15, -13, u), 180, { walk = mix(1.5, 3.4, ease(u, .1, .8)), stride = 9 }); A.shake = u > .55 and .5 * (1 - u) or 0
		A.dustAt, A.dustT = V(2.5, .4, -7), (u - .5) * 2
		A.cam(V(-1.6, 1.4, 6), V(.6, 8, -14), 62); A.focus = 16
	end },
	-- 7  every night, to his house
	{ 7, 0, function(t, u)
		A.tall = tall(2, mix(-44, -14, u), 180, { walk = t * 3.6, stride = 10, look = { -30, 0, 0 } })
		A.cam(V(mix(8, 7, u), 4, mix(34, 32, u)), V(-5, 21, -4), 62); A.focus = 40
	end },
	-- 8  tap tap tap
	{ 8, 0, function(t, u)
		A.o = ROOM; A.tall = reach(t, 8, { hands = { nil, V(mix(4, WX + 4, ease(u, 0, .9)), mix(32, 22.6, ease(u, 0, .9)), HZ - 1) } })
		A.kid = who(3.6, 3.8, -90 + 24, "scared_flat", { la = { 40, 0, -20 }, ra = { 40, 0, -20 }, head = { 8, 0, 0 }, lean = { 6, 0, 0 } })
		A.cam(V(mix(-6.4, -5.4, u), 5.4, mix(1, .6, u)), V(9, 5.8, 1), 56); A.focus = 16
	end },
	{ 8, .55, function(t, u)
		A.o = ROOM; A.tall = reach(t, 8)
		A.kid = who(6, 3.3, -90 + 40, tapping(t, 8) > .4 and "gasp" or "scared_flat", { la = { 70, 0, -24 }, ra = { 70, 0, -24 }, head = { 10, 0, 0 } })
		A.cam(V(mix(-1.4, -.6, u), 5.8, mix(-.4, -.8, u)), V(11, 6, 1), 52); A.shake = tapping(t, 8) * .25; A.focus = 11
	end },
	-- 9  Mom shuts the curtains
	{ 9, 0, function(t, u)
		A.o = ROOM; A.tall = reach(t)
		A.mom = who(5.4, mix(5, 2.6, ease(u, 0, .4)), mix(60, 90, ease(u, 0, .5)), say("scared", t), { la = { 60, 0, 40 }, ra = { 86, 0, 0 }, head = { -4, 0, 0 } }); A.kid = who(1.4, -1.6, -110, "scared_flat", { head = { 6, 0, 0 } })
		A.cam(V(mix(-4.4, -3.6, u), 5.4, mix(4.2, 3.4, u)), V(5, 5, 1), 50)
	end },
	{ 9, .42, function(t, u)
		A.o = ROOM; A.tall = reach(t); A.shut = ease(u, .3, .62)
		local g = ease(u, .3, .62)
		A.mom = who(6.6, 0, -90, "scared_flat", { la = { 96, 0, mix(70, 4, g) }, ra = { 96, 0, mix(70, 4, g) }, lean = { -4, 0, 0 } }); A.kid = who(3, 4.4, -60, "sad_flat", { head = { 8, 0, 0 } })
		A.cam(V(mix(-3.4, -2.6, u), 5.8, mix(-1, -.4, u)), V(9, 5.4, 0), 54)
	end },
	-- 10  three years ago, dad looked up
	{ 10, 0, function(t, u)
		A.past = true
		A.dad = who(0, 6, 180, u < .55 and "smile" or "ok_o", { head = { mix(-6, 52, ease(u, .45, .9)), 0, 0 }, la = { 6, 0, 6 }, ra = { 6, 0, 6 } })
		A.cam(V(mix(2.4, 1.6, u), mix(4.6, 3.4, u), mix(15, 13, u)), V(0, mix(4.4, 6, u), 6), 46)
	end },
	{ 10, .62, function(t, u)
		A.past = true
		A.dad = who(0, 6, 180, "shocked", { head = { 62, 0, 0 }, la = { 20, 0, 30 }, ra = { 20, 0, 30 } })
		A.cam(V(.4, mix(19, 30, ease(u, 0, 1)), mix(11, 12, u)), V(0, 3, 5.6), 40); A.tilt = mix(0, 14, u)
	end },
	-- 11  never seen again
	{ 11, 0, function(t, u)
		A.poster = CF(-8.6, 5.4, 22.8)
		A.kid = who(-5.6, 24.8, 50, "sad_flat", { head = { 6, 0, 0 } })
		A.cam(V(mix(-7.6, -8, u), 5.4, mix(35, 32.4, u)), V(-7.4, 5, 22.6), 40)
	end },
	-- 12  the mayor has had enough
	{ 12, 0, function(t, u)
		A.mayor = who(0, 10, 180, say("mad", t), { la = { 20, 0, 50 }, ra = { 20, 0, 50 }, up = math.max(0, sin(t * 11)) * .16, head = { -4, 6 * sin(t * 4), 0 } })
		for i, q in { { -4.4, 6 }, { 4.2, 6.4 }, { -7, 9 }, { 7, 9.4 }, { 1.8, 3.4 }, { -2, 3 } } do A.crowd[i] = idle(i, t, q[1], q[2], 180 + q[1] * 6, "sad_flat", { head = { -16, 0, 0 } }); A.hat[i] = 1 end
		A.cam(V(mix(-2, -.8, u), 5.4, mix(20, 17.4, u)), V(0, 4.4, 9), 46)
	end },
	-- 13  "Tonight, we pull it DOWN!"
	{ 13, 0, function(t, u)
		local g = hit(t, .1)
		A.mayor = who(0, 10, 180, say("mad", t), { ra = { 168 * g, 0, 8 }, la = { 12, 0, 40 }, lean = { 5, 0, 0 }, head = { -8, 0, 0 } })
		A.cam(V(mix(1.8, 1, u), 3.6, mix(16.6, 14.6, u)), V(0, 5, 10), 46)
	end },
	{ 13, .58, function(t, u)
		A.mayor = who(0, 11, 180, "yell", { ra = { 60, 0, 10 }, la = { 60, 0, 10 }, lean = { -10, 0, 0 }, head = { 0, 0, 5 * sin(t * 30) } })
		for i, q in { { -4.4, 6 }, { 4.2, 6.4 }, { -7, 8 }, { 7, 8.4 } } do A.crowd[i] = who(q[1], q[2], 180, "mad_o", { la = { 160 + 16 * sin(t * 12 + i), 0, 8 }, ra = { 160 - 16 * sin(t * 12 + i), 0, 8 }, up = math.abs(sin(t * 9 + i)) * .5, head = DOWN }); A.hat[i] = 1 end
		A.cam(V(0, 5, mix(16.4, 15, u)), V(0, 5, 10), 46); A.shake = .2
	end },
	-- 14  the whole town came with ropes
	{ 14, 0, function(t, u)
		A.carry = true
		for i = 1, 8 do A.crowd[i] = walk(who(-6 + (i * 3.7) % 12.4, mix(-14, 6, u) - (i * 5) % 11, 180, i % 2 == 0 and "madfrown" or "mad_o", { la = { 70, 0, -10 }, ra = { 70, 0, -10 }, head = { -20, 0, 0 }, lean = { -8, 0, 0 } }), t + i * .3, 13, 40); A.hat[i] = 1 end
		A.cam(V(mix(3, 1.6, u), mix(3, 4, u), 16), V(0, 4.2, -4), 50)
	end },
	-- 15  tied, pulled, and pulled
	{ 15, 0, function(t, u)
		A.tall = tall(FALL[1], FALL[2], 180); A.rings = ease(u, .1, .85); A.rope = true
		for i, q in { { 1.6, 2.4 }, { 6.6, 2 } } do A.crowd[i] = walk(who(FALL[1] + (i == 1 and -2.5 or 2.5) + cos(t * 6 + i * 3) * 3, FALL[2] + sin(t * 6 + i * 3) * 3, -math.deg(t * 6 + i * 3), "madfrown", { la = { 80, 0, 0 }, ra = { 80, 0, 0 }, head = DOWN }), t, 14, 36); A.hat[i] = 1 end
		A.cam(V(mix(-1, 0, u), 3.4, mix(17, 15.6, u)), V(3.6, 5, -2), 50)
	end },
	{ 15, .4, function(t, u)
		A.tall = tall(FALL[1], FALL[2], 180, { lean = { 2 + 2 * sin(t * 7), 0 } }); A.rings = 1
		pullers(t, u * .6, { "madfrown", "mad_o", "yell" })
		A.cam(V(mix(-8, -7, u), 6, mix(42, 40.6, u)), V(1, 11, 8), 56); A.focus = 24
	end },
	{ 15, .72, function(t, u)
		A.tall = tall(FALL[1], FALL[2], 180, { lean = { 4 + 3 * sin(t * 8), 0 } }); A.rings = 1
		pullers(t, .6 + u, { "yell", "rage", "yell" }); A.hat[1], A.hat[5] = 1, 1
		A.cam(V(mix(-1, -.4, u), 2.2, mix(34, 33, u)), V(0, 4.6, 16), 48); A.shake = .25
	end },
	-- 16  he starts to fall
	{ 16, 0, function(t, u)
		local g = u * u
		A.tall = tall(FALL[1], FALL[2], 90, { lean = { mix(3, 16, g), 0 }, wide = 14 * g, look = { -10, 0, 0 } }); A.rings = 1; pullers(t, 1.6, { "shocked", "gasp" })
		A.cam(V(mix(5, 6, u), 4, mix(58, 60, u)), V(-4, 27, 0), 60); A.focus = 50
	end },
	{ 16, .58, function(t, u)
		A.tall = tall(FALL[1], FALL[2], 90, { lean = { mix(16, 24, u), 0 }, wide = 14, look = { -40, 0, 0 } }); A.rings = 1
		A.crowd[1] = walk(who(mix(2, 7, u), 12, 180, "scream", { la = { 160, 0, 10 }, ra = { 160, 0, 10 } }), t, 16, 40); A.crowd[2] = walk(who(mix(-3, -8, u), 15, 180, "gasp", { la = { 160, 0, 10 }, ra = { 160, 0, 10 } }), t + 1, 16, 40); A.crowd[3] = walk(who(1, mix(10, 16, u), 180, "scared_o", { la = { 150, 0, 10 }, ra = { 150, 0, 10 } }), t + 2, 16, 40)
		A.cam(V(0, 2, 26), V(-3, 17, 2), 66); A.shake = .3
	end },
	-- 17  right on top of MY house
	{ 17, 0, function(t, u)
		A.tall = tall(FALL[1], FALL[2], 90, { lean = { mix(24, 30, u), 0 }, wide = 12, look = { -34, 0, 0 } }); A.rings = 1
		A.cam(V(mix(30, 28, u), mix(44, 42, u), mix(26, 24, u)), V(-15, 19, 1), 50); A.focus = 44
	end },
	{ 17, .52, function(t, u)
		A.o = ROOM; A.tall = tall(FALL[1] + 2, FALL[2], 90, { lean = { 20, 0 }, look = { -60, 0, 0 }, hands = { V(-8, 34, 16), V(-8, 34, -18) } })
		A.kid = who(4.4, 1.4, 90, "scream", { la = { 150, 0, 20 + 10 * sin(t * 30) }, ra = { 150, 0, 20 - 10 * sin(t * 30) }, lean = { 6, 0, 0 } })
		A.cam(V(mix(-2.6, -1.4, u), 4.6, mix(2.6, 2, u)), V(6, 5.4, .4), 50); A.shake = .3
	end },
	-- 18  it didn't scream
	{ 18, 0, function(t, u)
		A.tall = tall(FALL[1], FALL[2], 90, { lean = { 30, 0 }, wide = 8, look = { -30, 0, mix(0, 10, u) }, blink = u > .4 and u < .62 and 1 or 0 })
		A.nose = { V(-12, mix(-6, -5, u), mix(-8, -7, u)), V(0, -.4, 0), 40 }; A.focus = 15
	end },
	-- 19  one long, long arm
	{ 19, 0, function(t, u)
		local g = ease(u, 0, 1)
		A.tall = tall(FALL[1], FALL[2], 90, { lean = { 26, 0 }, bend = 4, look = { -46, 0, 0 }, hands = { nil, V(mix(6, 0, g), mix(26, 20, g), mix(-14, 0, g)) }, dirs = { nil, V(-1, -.2, .2) }, curl = { .25, .35 } })
		A.cam(V(mix(11, 9, u), mix(9, 11, u), mix(40, 37, u)), V(-6, 25, 0), 56); A.focus = 34
	end },
	{ 19, .52, function(t, u)
		A.o = ROOM; local g = ease(u, 0, .95)
		A.tall = tall(FALL[1] + 5, 1, 90, { lean = { 18, 0 }, bend = 10, look = { -46, 0, 0 }, hands = { nil, V(mix(4, WX + 4, g), mix(33, 22.6, g), HZ - 1) }, dirs = { nil, V(-.5, -.8, .34) }, palm = { nil, V(-1, .4, 0) }, curl = { .25, "point" } })
		A.kid = who(4, 3.9, -90 + 26, "dread", { la = { 80, 0, -26 }, ra = { 80, 0, -26 }, head = { 6, 0, 0 }, lean = { 6, 0, 0 } })
		A.cam(V(-5.4, 5.6, mix(.6, .2, u)), V(9, 6.2, 1), 54); A.focus = 15
	end },
	-- 20  tap tap tap
	{ 20, 0, function(t, u)
		A.o = ROOM; A.tall = reach(t, 20, { lean = { 6, 0 } })
		A.kid = who(6.4, 3.2, -90 + 40, "scared_flat", { la = { 70, 0, -24 }, ra = { 70, 0, -24 }, head = { 8, 0, 0 } })
		A.cam(V(mix(.4, 2, u), 5.8, mix(-.6, -.8, u)), V(11, 6.4, .4), 50); A.focus = 11
	end },
	{ 20, .55, function(t, u)
		A.o = ROOM; A.tall = reach(t, 20, { lean = { 6, 0 } })
		local k = tapping(t, 20)
		A.kid = who(5.4, .2, 90, k > .4 and "blink" or t > TAPS[20] + .6 and "shock_flat" or "unsure", { la = { 60, 0, -20 }, ra = { 60, 0, -20 }, head = { -2, 0, 0 }, yaw = 90 })
		A.cam(V(mix(-1.6, -1, u), 5, mix(1.6, 1, u)), V(6, 5, 0), 44); A.shake = k * .2
	end },
	-- 21  that's when he remembered
	{ 21, 0, function(t, u)
		A.o = ROOM; A.tall = reach(t, nil, { lean = { 6, 0 } })
		A.kid = who(4, .4, 90, u < .5 and "shock_o" or "teary", { la = { mix(20, 60, ease(u, 0, .5)), 0, 4 }, ra = { 10, 0, 5 }, head = { 2, 0, 0 } })
		A.cam(V(mix(-2.6, -.4, ease(u, 0, 1)), 5, .4), V(4, 4.8, .3), 40)
	end },
	-- 22  dad did that every night
	{ 22, 0, function(t, u)
		A.o, A.past, A.cosy = ROOM, true, true
		local k = tapping(t, 22)
		A.dad = who(7.6, 1.4, -60, "warm", { ra = { 84 + 10 * k, 0, 4 }, la = { 6, 0, 6 }, head = { 2, 40, 0 } })
		A.kid = { free = ASLEEP, face = "grin", la = { 10, 0, 20 }, ra = { 10, 0, 20 }, head = { -34, 0, 0 }, at = AWAY }
		A.cam(V(mix(-9, -8.4, u), 7.4, mix(7, 6.2, u)), V(6, 4.2, -2.4), 50)
	end },
	{ 22, .52, function(t, u)
		A.o, A.past, A.cosy = ROOM, true, true
		A.dad = who(6, 0, 118, u < .8 and say("happy", t) or "warm", { ra = { 30, 0, 96 + 10 * sin(t * 9) }, la = { 6, 0, 6 }, head = { -6, 0, 0 }, lean = { -6, 0, 0 } })
		A.cam(V(mix(-.4, .4, u), 5, mix(3.4, 3, u)), V(6, 4.7, 0), 40)
	end },
	-- 23  he runs outside and looks UP
	{ 23, 0, function(t, u)
		A.open = ease(u, 0, .25); A.tall = tall(9, -8, 120, { bend = 16, look = { -40, 0, 0 } })
		A.kid = walk(who(mix(-12.4, -3, ease(u, .1, 1)), mix(7, 6, u), -90, "scared_o", { lean = { -12, 0, 0 } }), t, 15, 46)
		A.cam(V(mix(4, 5.6, u), 3.6, mix(16, 15, u)), V(-9, 4.6, 5), 52)
	end },
	{ 23, .62, function(t, u)
		A.tall = tall(9, -10, 180, { look = { -50, 0, 0 } })
		A.kid = who(0, 6, -20, "stare", { head = { mix(-20, 58, ease(u, .15, .6)), 0, 0 }, la = { 8, 0, 10 }, ra = { 8, 0, 10 } })
		A.cam(V(-1.4, mix(12, 14, u), mix(-1, -1.6, u)), V(0, 4.6, 6), 42)
	end },
	-- 24  down, and down, and DOWN
	{ 24, 0, function(t, u)
		A.tall = tall(0, -17, 180, { bend = mix(6, 40, ease(u, 0, 1)), look = { -40, 0, 0 } }); A.kid = who(.6, 8, 0, "stare", { head = { 50, 0, 0 } })
		A.cam(V(3.6, 2.4, 20), V(0, 20, -8), 64); A.focus = 30
	end },
	{ 24, .36, function(t, u)
		A.tall = tall(0, -17, 180, { hip = mix(35, 30, u), bend = mix(48, 84, ease(u, 0, 1)), look = { -30, 0, 0 }, hands = { V(7, 10, 3), V(-7, 10, 3) }, dirs = { V(0, -1, .3), V(0, -1, .3) } }); A.kid = who(.6, 8, 0, "stare", { head = { mix(44, 36, u), 0, 0 } })
		A.cam(V(2.8, 2.2, 19.4), V(0, 21, -4), 64); A.focus = 22
	end },
	{ 24, .68, function(t, u)
		local g = ease(u, 0, .9)
		A.tall = tall(0, -17, 180, { hip = mix(29, 24, g), bend = mix(92, 112, g), look = { mix(-24, -8, g), 0, 0 }, hands = { V(8, 3.2, 3), V(-8, 3.2, 3) }, dirs = { V(.2, -.5, 1), V(-.2, -.5, 1) } }); A.kid = who(.8, 8, 0, "shocked", { head = { mix(34, 20, g), 0, 0 } })
		A.cam(V(mix(3.4, 3, u), 4, mix(19.4, 18.4, u)), V(-.4, 12, 0), 60); A.focus = 14
	end },
	-- 25  dad's tiny glasses
	{ 25, 0, function(t, u)
		A.tall = tall(0, -17, 180, { hip = 24, bend = 112, glasses = true, sad = u < .6, look = { -8, 0, 4 * sin(t * 2) }, hands = { V(8, 3.2, 3), V(-8, 3.2, 3) }, dirs = { V(.2, -.5, 1), V(-.2, -.5, 1) }, blink = u > .4 and u < .47 and 1 or 0 }); A.kid = who(1.9, 7.6, 14, "shocked", { head = { 20, 0, 0 } })
		A.cam(V(mix(5, 4.4, u), 4.8, mix(19, 17.4, u)), V(-.6, 11, 0), 52); A.focus = 14
	end },
	{ 25, .55, function(t, u)
		A.tall = tall(0, -17, 180, { hip = 24, bend = 112, glasses = true, look = { -8, 0, 6 * sin(t * 2) }, hands = { V(8, 3.2, 3), V(-8, 3.2, 3) }, dirs = { V(.2, -.5, 1), V(-.2, -.5, 1) }, blink = u > .62 and u < .7 and 1 or 0 })
		A.nose = { V(mix(1.6, .6, u), -1.6, mix(-14, -10, ease(u, 0, 1))), V(0, 0, 0), 38 }; A.focus = 10
	end },
	-- 26  he GREW
	{ 26, 0, function(t, u)
		A.tall = tall(0, -17, 180, { hip = 24, bend = 112, glasses = true, look = { -8, 0, 0 }, hands = { V(8, 3.2, 3), V(-8, 3.2, 3) }, dirs = { V(.2, -.5, 1), V(-.2, -.5, 1) } })
		A.kid = who(.4, 4, 160, "softcry", { la = { 20, 0, 8 }, ra = { 20, 0, 8 }, head = { 6, 0, 0 } })
		A.cam(V(mix(-2.8, -2.2, u), 3.4, mix(18.4, 17, u)), V(.2, 8.6, 1), 56); A.focus = 14
	end },
	{ 26, .58, function(t, u)
		A.past = true
		A.tall = tall(0, -10, 180, { k = mix(.13, 1, u * u), glasses = true, sad = true, look = { mix(20, -10, u), 0, 0 }, wide = 10 * sin(u * 9) })
		A.cam(V(4, 3, 18), V(0, mix(5, 34, u * u), -10), 58); A.focus = 30; A.shake = .2 * u
	end },
	-- 27  that's what happens when you look up
	{ 27, 0, function(t, u)
		A.past = true
		for i, q in { { -7, -30, 1, 0 }, { 7, -40, 2, .15 }, { -1, -54, 4, .3 } } do local g = math.clamp((u - q[4]) / .6, 0, 1); A.others[q[3]] = tall(q[1], q[2], 180, { k = mix(.13, 1, g * g * (3 - 2 * g)), look = { mix(30, 0, g), 0, 0 } }) end
		A.cam(V(1, 3, mix(16, 18, u)), V(0, mix(7, 27, u), -34), 64); A.focus = 50
	end },
	-- 28  just checking that I was asleep
	{ 28, 0, function(t, u)
		A.tall = tall(12, 1, 90, { hip = 22, bend = 106, glasses = true, look = { 0, 0, 5 * sin(t * 1.4) }, hands = { V(-7.4, 12, 9.8), V(-7.4, 12, -7.8) }, dirs = { V(-1, .2, 0), V(-1, .2, 0) }, blink = u > .5 and u < .56 and 1 or 0 })
		A.cam(V(mix(5.4, 5, u), mix(6, 7, u), mix(42, 39.6, u)), V(-3, 17, 1), 56); A.focus = 40
	end },
	{ 28, .5, function(t, u)
		A.o, A.cosy = ROOM, true
		A.tall = tall(12, 1, 90, { hip = 22, bend = 107, glasses = true, look = { 2, 0, 6 * sin(t * 1.4) }, blink = u > .6 and u < .68 and 1 or 0 })
		A.kid = { free = ASLEEP, face = "sleep", la = { 10, 0, 14 }, ra = { 10, 0, 14 }, head = { -6, 0, 0 }, at = AWAY }
		A.cam(V(mix(-9, -8.4, u), 7.6, mix(7, 6.2, u)), V(6, 4.8, -2.2), 54); A.focus = 16
	end },
	-- 29  DROP THE ROPES
	{ 29, 0, function(t, u)
		A.tall = tall(0, -17, 180, { hip = 24, bend = 108, glasses = true, look = { -6, 0, 0 }, hands = { V(8, 3.2, 3), V(-8, 3.2, 3) }, dirs = { V(.2, -.5, 1), V(-.2, -.5, 1) } })
		A.kid = who(0, 7, 180, "yell", { la = { 40, 0, 96 }, ra = { 40, 0, 96 }, lean = { -8, 0, 0 }, up = .1 * math.abs(sin(t * 14)) })
		A.cam(V(mix(1, .4, u), 4, mix(16, 14, u)), V(0, 5.6, 5), 48); A.focus = 10; A.shake = .15
	end },
	{ 29, .6, function(t, u)
		A.carry, A.dropped = true, ease(u, .1, .45)
		for i, q in { { -4, 10 }, { 0, 9 }, { 4, 10 }, { -6.6, 6 }, { 6.4, 6 } } do A.crowd[i] = who(q[1], q[2], 180, "shock_o", { la = { mix(70, 16, A.dropped), 0, 10 }, ra = { mix(70, 16, A.dropped), 0, 10 }, head = { -14, 0, 0 } }); A.hat[i] = 1 end
		A.cam(V(1, 4.4, mix(22, 21, u)), V(0, 3.4, 8), 46)
	end },
	-- 30  one by one, everybody looked up
	{ 30, 0, function(t, u)
		for i, q in { { -5.4, 10 }, { -1.8, 9 }, { 1.8, 9 }, { 5.4, 10 }, { -3.6, 5 }, { 3.6, 5 }, { 0, 4 } } do
			local g = ease(u, .06 + (i - 1) * .11, .24 + (i - 1) * .11)
			A.crowd[i] = who(q[1], q[2], 180, g > .5 and (i % 2 == 0 and "shocked" or "gasp") or "sad_flat", { head = { mix(-26, 34, g), 0, 0 }, la = { 8, 0, 8 }, ra = { 8, 0, 8 } }); A.hat[i], A.toss[i] = 1, math.max(0, (u - .16 - (i - 1) * .11) * 2.2)
		end
		A.cam(V(mix(-3, 1.6, u), 3.6, mix(20, 19, u)), V(mix(-1.4, .6, u), 5, 8), 48)
	end },
	{ 30, .64, function(t, u)
		for i, q in { { -5.4, 10 }, { -1.8, 9 }, { 1.8, 9 }, { 5.4, 10 }, { -3.6, 5 }, { 3.6, 5 }, { 0, 4 }, { -7, 6 } } do A.crowd[i] = who(q[1], q[2], 180, i % 3 == 0 and "ok_o" or "shocked", { head = { 60, 0, 0 }, la = { 8, 0, 12 }, ra = { 8, 0, 12 } }) end
		A.mayor = who(1, 13, 180, "gasp", { head = { 60, 0, 0 } })
		A.cam(V(.5, mix(24, 34, u), mix(20, 23, u)), V(0, 3, 8.4), 42)
	end },
	-- 31  more legs, out of the woods
	{ 31, 0, function(t, u)
		for i, q in { { -9, -86, 1 }, { 8, -92, 2 }, { -1, -100, 3 }, { 17, -104, 4 } } do A.others[q[3]] = tall(q[1], q[2] + u * 13, 180, { walk = t * 2.8 + i, stride = 8 }) end
		A.cam(V(mix(3, 2, u), 2.2, mix(-50, -53, u)), V(0, mix(9, 15, u), -90), 60); A.focus = 40; A.shake = .15
	end },
	-- 32  everyone we ever lost
	{ 32, 0, function(t, u)
		for i, q in { { -12, -62, 1 }, { 9, -66, 2 }, { -2, -74, 3 }, { 20, -80, 4 } } do A.others[q[3]] = tall(q[1], q[2], 180, { look = { -20, 6 * sin(t + i), 0 }, glasses = true, blink = (t * .7 + i * .3) % 1 < .06 and 1 or 0, wide = 2 }) end
		A.crowd[1] = who(-3, -25, 0, "ok_o", { head = { 40, 0, 0 } }); A.crowd[4] = who(1, -24, 0, "ok_o", { head = { 40, 0, 0 }, la = { 150, 0, 14 + 12 * sin(t * 10) } }); A.crowd[7] = who(4.6, -25.6, 0, "ok_o", { head = { 40, 0, 0 } })
		A.cam(V(mix(1, .4, u), 3.4, -12), V(0, mix(20, 33, ease(u, 0, .8)), -64), 60); A.focus = 40
	end },
	-- 33  the mayor's grandma
	{ 33, 0, function(t, u)
		A.mayor = who(4, -20, 210, u < .5 and "shock_o" or "teary", { head = { 26, 0, 0 }, la = { mix(8, 60, ease(u, .4, .7)), 0, -8 }, ra = { mix(8, 60, ease(u, .4, .7)), 0, -8 } })
		A.cam(V(mix(7.4, 6.8, u), 3, mix(-11, -12, u)), V(4, 5, -20), 44)
	end },
	{ 33, .5, function(t, u)
		A.others[1] = tall(6, -46, 200, { glasses = true, look = { -26, 0, 0 }, hands = { nil, V(-6, 52, -40) + V(4 * sin(t * 5), 0, 0) }, dirs = { nil, V(.3 * sin(t * 5), 1, 0) }, curl = { .25, .05 } })
		A.mayor = who(1, -20, 0, "warm", { head = { 50, 0, 0 }, la = { 160, 0, 14 + 14 * sin(t * 9) } })
		A.cam(V(mix(-9, -8, u), 3, mix(-6, -8, u)), V(12, 26, -45), 64); A.focus = 45
	end },
	-- 34  dad walks me to school. One step
	{ 34, 0, function(t, u)
		A.dawn = true
		local y = mix(3, 20, ease(u, .1, .9))
		A.tall = tall(4, 0, 180, { hip = mix(30, 35, u), bend = mix(50, 20, u), glasses = true, look = { -30, -14, 0 }, hands = { nil, V(-4, y, 12) }, dirs = { nil, V(0, 0, 1) }, palm = { nil, V(0, 1, 0) }, curl = { .25, -.12 } })
		A.kid = { free = CF(-4, y + 2.7, 14.4) * ANG(0, rad(180), 0), face = "grin", la = { 20, 0, 120 + 16 * sin(t * 10) }, ra = { 8, 0, 14 }, ll = { 88, 0, 6 }, rl = { 88, 0, 6 }, at = AWAY }
		A.cam(V(mix(3, 4, u), mix(5, 9, u), mix(44, 46, u)), V(-1, mix(17, 29, u), 6), 62); A.focus = 24
	end },
	{ 34, .56, function(t, u)
		A.dawn = true
		local g = ease(u, 0, .55); local z = mix(28, 46, g)
		A.tall = tall(6, z, 180, { glasses = true, bend = mix(10, 50, ease(u, .5, 1)), hip = mix(36, 32, ease(u, .5, 1)), feet = { V(8.5, 1.3 + 12 * sin(g * math.pi), mix(10, 62, g)), V(3.5, 1.3, 22) }, look = { -26, 0, 0 }, hands = { nil, V(-3, mix(24, 5, ease(u, .5, 1)), z + 14) }, dirs = { nil, V(0, 0, 1) }, palm = { nil, V(0, 1, 0) }, curl = { .25, -.12 } })
		A.kid = { free = CF(-3, mix(24, 5, ease(u, .5, 1)) + 2.7, z + 16.4) * ANG(0, rad(180), 0), face = "laugh", la = { 150, 0, 20 }, ra = { 150, 0, 20 }, ll = { 88, 0, 6 }, rl = { 88, 0, 6 }, at = AWAY }
		if u > .5 then A.dustAt, A.dustT = V(8.5, .4, 60), (u - .52) * 2.4; A.shake = .35 * (1 - u) end
		A.cam(V(mix(-9, -8, u), 5, 30), V(3, 17, 66), 70); A.focus = 40
	end },
	-- 35  nobody is scared to look up
	{ 35, 0, function(t, u)
		A.dawn = true
		for i, q in { { -5.4, 10 }, { -1.8, 9 }, { 1.8, 9 }, { 5.4, 10 }, { -3.6, 5 }, { 3.6, 5 } } do A.crowd[i] = who(q[1], q[2], 180 + 16 * sin(i), i % 2 == 0 and "joy" or "laugh", { head = { 32, 0, 0 }, la = { 160, 0, 14 + 14 * sin(t * 9 + i) }, ra = { 8, 0, 8 }, up = math.abs(sin(t * 6 + i)) * .3 }) end
		A.others[1] = tall(-9, -30, 180, { glasses = true, look = { -24, 0, 0 }, hands = { V(-2, 50, -22) + V(4 * sin(t * 5), 0, 0) }, dirs = { V(.3 * sin(t * 5), 1, 0) }, curl = { .05, .25 } }); A.others[2] = tall(8, -38, 180, { glasses = true, look = { -24, 0, 6 * sin(t * 3) } }); A.others[4] = tall(-1, -56, 180, { glasses = true, look = { -20, 0, 0 } })
		A.cam(V(mix(-2.6, -1.4, u), 2.4, mix(22, 20.6, u)), V(0, 15, -6), 66); A.focus = 14
	end },
	-- 36  the pajamas are too short
	{ 36, 0, function(t, u)
		A.o, A.dawn = ROOM, true
		A.stretch = 1.5
		A.kid = who(3, .6, 90, u < .55 and "blink" or "stare", { up = 1.5, head = { u < .5 and 8 or -30, 0, 0 }, la = { 90, 0, 30 + 30 * ease(u, .2, .5) }, ra = { 90, 0, 30 + 30 * ease(u, .2, .5) } })
		A.cam(V(mix(-6.8, -6, u), mix(3, 4.4, u), mix(2.4, 1.6, u)), V(3, mix(2.6, 4.4, u), .4), 48)
	end },
	{ 36, .56, function(t, u)
		A.o, A.dawn = ROOM, true
		A.stretch = 1.5
		A.kid = who(3, .6, 90, "wobble", { up = 1.5, head = { -40, 0, 0 }, ll = { 0, 0, 3 }, rl = { 26 * ease(u, .2, .6), 0, 3 } })
		A.cam(V(-1.6, 1.4, mix(2.6, 2, u)), V(3, 1.5, .5), 46)
	end },
	-- 37  BONK
	{ 37, 0, function(t, u)
		A.o, A.dawn = ROOM, true
		local g = ease(u, .2, 1); A.stretch = mix(1.5, 5.5, g)
		A.kid = who(3, .6, 90, u < .3 and "unsure" or "shock_o", { up = A.stretch, la = { 10, 0, 20 + 30 * g }, ra = { 10, 0, 20 + 30 * g }, head = { mix(-20, 14, g), 0, 0 } })
		A.cam(V(mix(-6.6, -7.4, u), 4.6, 2.2), V(3, mix(4.4, 7, g), .4), 54)
	end },
	{ 37, .5, function(t, u)
		A.o, A.dawn = ROOM, true
		local s = t - A.t0 - .16; local b = s > 0 and math.exp(-s * 5) * .5 * math.abs(cos(s * 12)) or mix(.6, 0, s / -.16 + 1 > 1 and 1 or math.clamp(1 + s / .16, 0, 1))
		A.stretch = 6 - b
		A.kid = who(3, .6, 90, s < 0 and "shock_o" or u < .55 and "sob" or "dread", { up = A.stretch, la = { 30, 0, 130 * ease(s, .05, .3) }, ra = { 30, 0, 130 * ease(s, .05, .3) }, head = { -10, 0, 8 * sin(s * 18) * math.exp(-math.max(0, s) * 2) } })
		if s > 0 then A.stars, A.starT = V(3, 11, .6), nil end
		A.shake = s > 0 and .6 * math.exp(-s * 7) or 0
		A.cam(V(mix(-3.4, -2.6, u), 7.4, mix(2.6, 2, u)), V(3, 9.3, .4), 50)
	end },
}
S.STARTS, S.LOOK = {}, {}
for i, q in SHOTS do S.STARTS[i] = i == 1 and 0 or mix(T[q[1]][1], T[q[1]][2], q[2]) - .1 end
for i in SHOTS do local a, b = S.STARTS[i], S.STARTS[i + 1] or S.LENGTH; table.insert(S.LOOK, a + (b - a) * .62) end

function S.update(t)
	local shot = 1
	for i, c in S.STARTS do if t >= c then shot = i end end
	local t0, t1 = S.STARTS[shot], S.STARTS[shot + 1] or S.LENGTH
	local eye, look, fov = V(0, 5, 20), V(0, 5, 0), nil
	A = { t0 = t0, t1 = t1, crowd = {}, hat = {}, toss = {}, others = {}, cam = function(e, l, f) eye, look, fov = e, l, (f or S.FOV) * 1.12 end }
	SHOTS[shot][3](t, (t - t0) / (t1 - t0))
	local o = A.o or V(0, 0, 0)
	eye, look = eye + o, look + o
	local gone = { at = AWAY }
	local function play(a, p)
		if not p then pose(a, gone); return end
		if p.free then local f = p.free + o; pose(a, p); a.rootPart.CFrame = f; a.body = f
		else local q = p.at; p.at = q + o; pose(a, p); p.at = q end
	end
	play(S.kid, A.kid); play(S.mom, A.mom); play(S.dad, A.dad); play(S.mayor, A.mayor)
	for i, a in S.crowd do play(a, A.crowd[i]) end
	playTall(S.tall, A.tall); for i, a in S.others do playTall(a, A.others[i]) end
	if A.nose then local f = CF(S.tall.face.Position); eye, look, fov = f * (A.nose[1] * V(1, 1, -1)), f * A.nose[2], A.nose[3] * 1.12 end
	local function headOf(a, p) return a.body * CF(0, 1, 0) * rot(p.head or ZERO) * CF(0, .5, 0) end
	for i, h in S.hats do
		local p, k = A.crowd[i], A.hat[i]
		local at = p and k and headOf(S.crowd[i], p)
		if at then local g = A.toss[i] or 0; if g > 0 then at = CF(at.Position + V(sin(i) * 2 * g, 6 * g - 8 * g * g, -5 * g)) * ANG(g * -5, g * 3, 0) end; if at.Position.Y < 0 then at = CF(at.X, -.4, at.Z) end end
		if k and h.k ~= k then h.k = k; for n, q in h do if type(q) == "table" then q.size = q.size or q[1].Size; q[1].Size = n == 1 and V(q.size.X, q.size.Y * k, q.size.Z * k) or q.size end end end
		for n, q in h do if type(q) == "table" then q[1].CFrame = at and at * q[2] or NOWHERE end end
	end
	for _, q in S.dadly do q[1].CFrame = A.dad and (q[3] and headOf(S.dad, A.dad) or S.dad.body) * q[2] or NOWHERE end
	-- ropes: from his shins to their hands
	local function rope(p, a, b) if (b - a).Magnitude < .2 then p.CFrame = NOWHERE return end; p.Size = V(.34, .34, (b - a).Magnitude); p.CFrame = CFrame.lookAt((a + b) / 2, b, math.abs((b - a).Unit.Y) > .95 and V(1, 0, 0) or V(0, 1, 0)) end
	for i, p in S.ropes do
		local c = A.crowd[i]
		if A.rope and c and A.tall then
			local leg = S.tall.shin[(i <= 4) and 2 or 1][1].CFrame
			rope(p, leg * V(0, 0, 3 - (i % 4) * 1.2), S.crowd[i].body * V(0, .5, -1.9))
		elseif A.carry and c then local g = A.dropped or 0; local b = S.crowd[i].body; rope(p, b * V(-2.2, mix(.5, -2.9, g), -1.9 - g), b * V(2.2, mix(.4, -2.9, g), -1.9 - g * 1.6)) else p.CFrame = NOWHERE end
	end
	for i, p in S.rings do p.CFrame = A.rings and A.tall and i <= A.rings * 6 + .01 and S.tall.shin[(i - 1) % 2 + 1][1].CFrame * CF(0, 0, 3 - math.floor((i - 1) / 2) * 1.2) or NOWHERE end
	for _, q in S.poster do q[1].CFrame = A.poster and A.poster * q[2] or NOWHERE end
	for i, p in S.stars do local a = t * 6 + i * math.pi / 3; p.CFrame = A.stars and CF(A.stars + o + V(cos(a) * (A.starT and 1 + A.starT * 1.6 or 1.5), sin(a * 2) * .2, sin(a) * (A.starT and 1 + A.starT * 1.6 or 1.5))) * ANG(0, a, a) or NOWHERE end
	for i, p in S.dust do local g = A.dustT and A.dustT > 0 and A.dustT < 1 and A.dustT; if g then local a = i / 14 * math.pi * 2; local r = 2 + 5 * (1 - (1 - g) ^ 2); p.Size = V(1, 1, 1) * (1 + g * 1.6); p.Transparency = .35 + .65 * g; p.CFrame = CF(A.dustAt + V(cos(a) * r, .4 + g * 1.6 + (i % 3) * .3, sin(a) * r)) else p.CFrame = NOWHERE end end
	-- the bedroom
	for _, q in S.curtains do local wide = mix(.62, 1.02, A.shut or 0); q[1].CFrame = CF(ROOM) * CF(9.3, 5.7, q[2] * (mix(5.4, 4.6, A.shut or 0) - q[3] * wide)) end
	S.blanket.CFrame = CF(ROOM) * CF(6.2, 3.95, -5.6)
	S.door[1].CFrame = S.door[2] * ANG(0, rad(-100 * (A.open or 0)), 0) * CF(0, 0, -2.5)
	for i, p in S.stilts do                       -- bare ankles and wrists
		if A.stretch and A.kid then
			local b = S.kid.body
			if i <= 2 then local L = i == 1 and A.kid.ll or A.kid.rl; p.Size = V(.84, A.stretch, .84); p.CFrame = b * CF(i == 1 and -.5 or .5, -1, 0) * rot(L or ZERO) * CF(0, -2 - A.stretch / 2, 0)
			else local r = i == 4; local l = A.kid.la or ZERO; local v = r and A.kid.ra or { l[1], l[2], -l[3] }; local n = math.min(1.1, A.stretch * .5); p.Size = V(.84, n, .84); p.CFrame = b * CF(r and 1 or -1, .5, 0) * rot(v or ZERO) * CF(r and .5 or -.5, -1.5 - n / 2, 0) end
		else p.CFrame = NOWHERE end
	end
	-- night, or the morning after
	local mood = A.dawn and "dawn" or "night"
	if mood ~= S.wasMood then
		S.wasMood = mood; S.moodProps = MOODS[mood]
		local c = MOODS[mood].FogColor
		for _, w in S.sky do w.Color = c; for _, d in w:GetDescendants() do if d:IsA("Frame") then d.BackgroundColor3 = c end end end
		for _, q in S.moon do q[1].CFrame = mood == "night" and q[2] or NOWHERE end
	end
	-- a little swing at the start of every shot, and a slow sway after it, so cuts flow into each other
	local s = t - t0
	local kick = shot > 1 and math.exp(-s * 10) or 0
	local far = (eye - look).Magnitude
	local rx, ry = CFrame.lookAt(eye, look).RightVector, V(0, 1, 0)
	eye += (rx * sin(t * 1.3) * .007 + ry * sin(t * 1.7 + 1) * .005) * math.min(far, 30)
	if A.shake then local g = A.shake; look += (rx * sin(t * 41) + ry * sin(t * 53 + 2)) * g * .02 * far end
	for i, d in S.motes do
		local p, q, k = (i * .7549) % 1 - .5, (i * .5698) % 1, (i * .3511 + i * i * .013) % 1 - .5
		d.CFrame = far < 11 and i % 8 == 0 and NOWHERE or CF(eye:Lerp(eye + (look - eye).Unit * math.min(far, 26), q * 1.1 + .6) + V(p * 14 + sin(t * .7 + i), k * 11 + sin(t * .5 + i * 2) * .5, sin(i * 5) * 2))
	end
	local cf = CFrame.lookAt(eye, look) * ANG(rad(kick * 1.5), rad(kick * (shot % 2 == 0 and 5 or -5)), rad(A.tilt or 0))
	local tint = A.past and (A.cosy and { RGB(255, 226, 184), -.12, .03 } or { RGB(214, 206, 255), -.38, .03 }) or A.dawn and { RGB(255, 240, 224), .04, .02 } or { RGB(226, 232, 255), .02, .02 }
	return cf, (fov or S.FOV) * (1 + kick * .07), A.focus or far, A.tint or tint
end
return S

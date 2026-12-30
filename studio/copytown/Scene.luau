-- "The Copy Town". Every shot hangs on a spoken line (T), so a new voice moves the pictures by itself.
S.FOV = 45
S.VERSION = "Copy Town 2"
S.LENGTH += .95                                   -- room for the last look at Mom
S.NEWFACES = true
S.OLD = { ok = "flat", mad = "angry", sad = "worried", cry = "cry", scared = "scared", shock = "oh", happy = "happy", smile = "smile", warm = "smile", grin = "happy", laugh = "laugh", joy = "joy", smirk = "smile", smug = "smile", frown = "frown", madfrown = "grumpy", teary = "worried", crying = "cry", sob = "cry", softcry = "cry", blink = "blink", sleep = "sleep", yell = "yell", rage = "yell", scream = "yell", gasp = "scared", meh = "annoyed", stare = "stare" }
local KID = { hat = "124401168038606", shirt = 14919932951, pants = 16776413771, skin = PALE, c = { RGB(232, 184, 30), RGB(40, 62, 110), RGB(110, 180, 70) } }
S.CAST = {
	Kid = KID,
	Mom = { hair = 91293920750935, shirt = 104095521884995, pants = 11946484803, skin = PALE, c = { RGB(70, 120, 96), RGB(90, 120, 160), RGB(110, 62, 34) } },
	Mayor = { hat = "163538941", shirt = 11442958768, pants = 71727134703037, skin = PALE, c = { RGB(26, 36, 84), RGB(24, 40, 90), RGB(16, 16, 18) } },
	Pink = { hat = "233615431", shirt = 18226760311, pants = 8504153686, skin = PALE, c = { RGB(240, 190, 210), RGB(236, 214, 220), RGB(200, 150, 60) } },
	Green = { hat = "95865053056811", shirt = 70652089669716, pants = 9874237101, skin = TAN, c = { RGB(180, 30, 30), RGB(30, 120, 70), RGB(150, 60, 36) } },
	Denim = { hat = "236398736", shirt = 12239728653, pants = 126564356923511, skin = PALE, c = { RGB(60, 90, 140), RGB(34, 54, 84), RGB(20, 150, 150) } },
	Stripe = { hat = "16168990105", shirt = 86664651953198, pants = 71790315773304, skin = TAN, c = { RGB(50, 110, 70), RGB(70, 54, 42), RGB(210, 210, 212) } },
	Orange = { hat = "262391075", shirt = 6204342937, pants = 119259572331729, skin = BROWN, c = { RGB(90, 150, 180), RGB(120, 130, 140), RGB(150, 50, 220) } },
}
local PAIRS = { "Pink", "Green", "Denim", "Stripe", "Orange" }      -- crowd 1-5 are the people, 6-10 their reflections
S.LIGHT = { Brightness = 1.5, Ambient = RGB(130, 122, 128), OutdoorAmbient = RGB(140, 132, 138) }

-- ---------------------------------------------------------------- places (far apart, so none is ever seen from another)
local BED, KIT, PORCH = V(1000, 0, 0), V(2000, 0, 0), V(3000, 0, 0)
local WOOD, DARKWOOD, GOLD, WHITE, INK = RGB(196, 142, 92), RGB(120, 72, 44), RGB(236, 186, 74), RGB(238, 238, 242), RGB(22, 20, 28)
local GLASS = RGB(188, 222, 240)
local WOODS = Enum.Material.Wood
local function put(root, models, name, cf, yaw, tint)
	if not models[name] then return end
	local m = models[name]:Clone()
	cf = cf * ANG(0, rad(yaw or 0), 0)
	for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.CFrame = cf * d.CFrame; if tint and d.Color.R + d.Color.G + d.Color.B > 1.2 then d.Color = tint end end end
	m.Parent = root
	return m
end
local function lamp(p, color, range, bright) local l = Instance.new("PointLight"); l.Color, l.Range, l.Brightness, l.Shadows, l.Parent = color, range, bright, false, p end
local function window(root, cf, w, h)            -- a view that turns dark at night
	table.insert(S.windows, glow(part(root, "View", V(w, h, .4), cf, RGB(120, 190, 240)), RGB(120, 190, 240)))
	for _, q in { { w + 1, .5, 0, h / 2 }, { w + 1, .5, 0, -h / 2 }, { .5, h, w / 2, 0 }, { .5, h, -w / 2, 0 }, { .25, h, 0, 0 }, { w, .25, 0, 0 } } do part(root, "Frame", V(q[1], q[2], .8), cf * CF(q[3], q[4], 0), WHITE) end
end
local function planter(root, cf)
	part(root, "Planter", V(3, 1.5, 1.8), cf * CF(0, .75, 0), RGB(232, 232, 238))
	for i = -1, 1 do part(root, "Bush", V(1.6, 1.6, 1.6), cf * CF(i * .8, 2 + (i % 2) * .2, 0), i == 0 and RGB(74, 160, 78) or RGB(58, 138, 68), nil, BALL) end
end
local function frame(root, cf, w, h, color)      -- a mirror's frame, standing on the floor
	for _, q in { { w + 1.4, .7, 0, h + .35 }, { w + 1.4, .7, 0, .1 }, { .7, h, w / 2 + .35, h / 2 }, { .7, h, -w / 2 - .35, h / 2 } } do part(root, "MirrorFrame", V(q[1], q[2], .9), cf * CF(q[3], q[4], 0), color or GOLD, WOODS) end
	for _, x in { -1, 1 } do part(root, "Knob", V(1, 1, 1), cf * CF(x * (w / 2 + .35), h + .8, 0), color or GOLD, WOODS, BALL) end
end

local MW, MH, MZ = 6, 9, -10                     -- the mirror in the bedroom: an opening into a second, turned-round bedroom
local function bedroom(root, models)
	local o = CF(BED)
	local wall, floor = RGB(120, 176, 196), RGB(206, 160, 112)
	for side = 1, -1, -2 do                       -- 1 = his room, -1 = the room in the mirror
		local function z(v) return side == 1 and v or 2 * MZ - v end
		local function yaw(a) return side == 1 and a or 180 - a end
		part(root, "Floor", V(24, 1, 22), o * CF(0, -.5, z(1)), floor, Enum.Material.WoodPlanks)
		part(root, "Rug", V(8, .16, 6), o * CF(0, .06, z(-2)), RGB(70, 104, 178), Enum.Material.Fabric); part(root, "RugIn", V(6.6, .18, 4.6), o * CF(0, .07, z(-2)), RGB(244, 208, 96), Enum.Material.Fabric)
		for _, x in { -1, 1 } do part(root, "Wall", V(1, 15, 22), o * CF(x * 12, 7, z(1)), wall); part(root, "Skirt", V(.3, 1, 22), o * CF(x * 11.4, .5, z(1)), WHITE) end
		part(root, "Wall", V(24, 15, 1), o * CF(0, 7, z(12)), wall); part(root, "Ceiling", V(25, .6, 22.6), o * CF(0, 14.6, z(1)), RGB(236, 240, 244)).CastShadow = false
		put(root, models, "bed", o * CF(7, 0, z(2)), yaw(180)); put(root, models, "bedlamp", o * CF(9.6, 0, z(7.4)), yaw(-90))
		put(root, models, "bookshelf", o * CF(-3, 0, z(10.2)), yaw(0))
		local l = part(root, "LampLight", V(.4, .4, .4), o * CF(9, 5, z(7)), RGB(255, 220, 150)); l.Transparency = 1; lamp(l, RGB(255, 206, 130), 22, 1.1)
		window(root, o * CF(11.3, 8, z(-3)) * ANG(0, rad(90), 0), 6, 5)
		for i, q in { { -9, 9, RGB(226, 74, 74) }, { -6.6, 8.4, RGB(110, 190, 110) } } do part(root, "Poster", V(1.8, 2.4, .1), o * CF(q[1], q[2], z(-9.4)), q[3]); part(root, "PosterDot", V(1, 1, .12), o * CF(q[1], q[2], z(-9.34)), WHITE, nil, nil) end
		-- the closet, open, with coats
		local c = o * CF(-9.9, 0, z(1))
		for _, q in { { 3, .4, 6.4, 0, 9.4, 0 }, { 3, .4, 6.4, 0, .2, 0 }, { 3, 9.4, .4, 0, 4.8, -3.2 }, { 3, 9.4, .4, 0, 4.8, 3.2 }, { .3, 9.4, 6.4, -1.45, 4.8, 0 } } do part(root, "Closet", V(q[1], q[2], q[3]), c * CF(q[4], q[5], q[6]), WOOD, WOODS) end
		part(root, "Rail", V(.2, .2, 6), c * CF(0, 8.3, 0), RGB(180, 180, 190))
		for i, col in { RGB(222, 66, 70), RGB(66, 110, 200), RGB(250, 206, 70), RGB(90, 170, 110) } do local d = ({ -2.5, -1.7, 1.8, 2.5 })[i]; part(root, "Coat", V(1.8, 3.6, .5), c * CF(0, 6.3, d), col, Enum.Material.Fabric); part(root, "Hanger", V(.1, .5, .1), c * CF(0, 8.2, d), RGB(180, 180, 190)) end
		if side == 1 then
			S.doors = {}
			for _, k in { -1, 1 } do S.doors[#S.doors + 1] = { { part(root, "ClosetDoor", V(.3, 9.2, 3.2), CF(), RGB(210, 158, 106), WOODS), CF(0, 0, k * -1.6) }, { part(root, "Handle", V(.5, .5, .5), CF(), GOLD, nil, BALL), CF(.3, 0, k * -2.8) }, c * CF(1.6, 4.8, k * 3.2), k } end
		end
	end
	-- the wall with the mirror in it
	for _, x in { -1, 1 } do part(root, "Wall", V(12 - MW / 2, 15, .8), o * CF(x * (6 + MW / 4), 7, MZ), wall) end
	part(root, "Wall", V(MW, 14.5 - MH, .8), o * CF(0, MH + (14.5 - MH) / 2, MZ), wall)
	frame(root, o * CF(0, 0, MZ + .3), MW, MH)
	local g = part(root, "MirrorGlass", V(MW, MH, .1), o * CF(0, MH / 2, MZ), GLASS); g.Transparency, g.CastShadow = .82, false; S.glass = g
	S.ripples = {}
	for i = 1, 3 do local r = round(part(root, "Ripple", V(1, 1, .1), CF(), RGB(240, 250, 255), Enum.Material.Neon)); r.Transparency, r.CastShadow = .75, false; S.ripples[i] = r end
end

local function kitchen(root, models)
	local o = CF(KIT)
	local wall = RGB(246, 214, 160)
	part(root, "Floor", V(36, 1, 28), o * CF(0, -.5, 2), RGB(222, 206, 186), Enum.Material.Marble)
	for i = -4, 4 do for k = -3, 3 do if (i + k) % 2 == 0 then part(root, "Tile", V(4, .06, 4), o * CF(i * 4, .02, 2 + k * 4), RGB(196, 122, 96)) end end end
	part(root, "Wall", V(36, 15, 1), o * CF(0, 7, -10.5), wall); part(root, "Wall", V(1, 15, 28), o * CF(18, 7, 2), wall); part(root, "Wall", V(1, 15, 28), o * CF(-18, 7, 2), wall); part(root, "Wall", V(36, 15, 1), o * CF(0, 7, 18), wall)
	part(root, "Ceiling", V(37, .6, 28), o * CF(0, 14.7, 2.6), RGB(250, 240, 220)).CastShadow = false
	part(root, "Band", V(36, 4, .2), o * CF(0, 2, -9.9), RGB(226, 132, 96)); part(root, "Skirt", V(36, .4, .4), o * CF(0, 4.1, -9.8), WHITE)
	put(root, models, "stove", o * CF(4.6, 0, -7.4), 180); put(root, models, "fridge", o * CF(12.4, 0, -8.2), 0)
	for _, q in { { 9, 4 }, { -1.4, 7 } } do part(root, "Counter", V(q[2], 4, 3.6), o * CF(q[1], 2, -8), RGB(104, 152, 134)); part(root, "Top", V(q[2] + .2, .4, 4), o * CF(q[1], 4.2, -7.9), WHITE); for k = -1, 1, 2 do part(root, "Knob", V(.3, .3, .3), o * CF(q[1] + k * .5, 3, -6.1), GOLD, nil, BALL) end end
	part(root, "Cupboard", V(12, 3.4, 2), o * CF(6, 11, -9), RGB(104, 152, 134)); for i = 0, 3 do part(root, "Door", V(2.6, 2.8, .2), o * CF(1.6 + i * 3, 11, -7.9), RGB(124, 176, 156)) end
	window(root, o * CF(-1.6, 8.4, -9.9), 6, 4.6)
	S.table = put(root, models, "table", o * CF(0, 0, 2), 90)
	for _, q in { { -3.6, 2, 180 }, { 3.6, 2, 0 } } do put(root, models, "chair", o * CF(q[1], 0, q[2]), q[3]) end
	local bulb = part(root, "HangLamp", V(2.4, 1.2, 2.4), o * CF(0, 11, 2), RGB(230, 90, 70), nil, BALL); part(root, "Cord", V(.1, 5, .1), o * CF(0, 14, 2), INK); lamp(bulb, RGB(255, 220, 160), 34, 1)
	-- the stairs down from his bedroom
	for i = 0, 9 do part(root, "Step", V(5, 1 + i, 1.8), o * CF(-15, (1 + i) / 2, 8 - i * 1.8), i % 2 == 0 and WOOD or RGB(206, 154, 104), WOODS) end
	for i = 0, 9 do part(root, "Post", V(.25, 3, .25), o * CF(-12.6, 2.5 + i, 8 - i * 1.8), WHITE) end
	local a, b = V(-12.6, 4, 8), V(-12.6, 13, -8.2); part(root, "HandRail", V(.5, .4, (b - a).Magnitude + 1), CFrame.lookAt((a + b) / 2, b) + KIT, DARKWOOD, WOODS)
	for i, c in { RGB(110, 190, 220), RGB(240, 150, 170), RGB(250, 206, 80) } do part(root, "Picture", V(2, 2.6, .2), o * CF(-8.4 + (i - 1) * 2.7 - 2, 9.4 - (i % 2) * .6, -9.9), DARKWOOD); part(root, "PictureIn", V(1.5, 2.1, .24), o * CF(-8.4 + (i - 1) * 2.7 - 2, 9.4 - (i % 2) * .6, -9.86), c) end
end

local TZ = -66                                   -- where the bell tower stands
local function standing(root, cf) frame(root, cf, 4.4, 7.6, RGB(150, 92, 60)); local g = part(root, "TownMirror", V(4.4, 7.6, .3), cf * CF(0, 3.9, 0), GLASS); g.Reflectance = .25 end
local MIRRORS = { { -9.6, 2, 90 }, { 9.6, -4, -90 }, { -9.6, -14, 90 }, { 9.6, -20, -90 } }
local function town(root, models)
	part(root, "Grass", V(420, 1, 420), CF(0, -.62, -40), RGB(112, 176, 92), Enum.Material.Grass)
	part(root, "Road", V(14, .4, 90), CF(0, -.1, -10), RGB(86, 90, 106), Enum.Material.Concrete); for i = 0, 8 do part(root, "Dash", V(.7, .44, 4), CF(0, -.08, 30 - i * 9), WHITE) end
	for _, s in { -1, 1 } do part(root, "Pavement", V(6, .6, 90), CF(s * 10, -.05, -10), RGB(204, 200, 206), Enum.Material.Concrete) end
	part(root, "Square", V(60, .5, 30), CF(0, -.06, TZ), RGB(214, 202, 192), Enum.Material.Concrete)
	local tower = put(root, models, "belltower", CF(0, 0, TZ), 180)
	if tower then for _, d in tower:GetDescendants() do if d:IsA("BasePart") then local q = d.CFrame.Position; if q.Y > 27 and q.Y < 35.2 and math.abs(q.X) < 3.5 and math.abs(q.Z - TZ) < 4 and d.Size.Y < 9 then d.Parent = nil end end end end      -- its own bell can't swing
	put(root, models, "cafe", CF(-22, 0, 4), -90); put(root, models, "red", CF(22, 0, 8), 0); put(root, models, "glass", CF(-22, 0, -18), 0); put(root, models, "cafe", CF(22, 0, -14), 90, nil); put(root, models, "tower", CF(24, 0, -38), 0); put(root, models, "red", CF(-24, 0, -40), 180)
	for i = 0, 2 do for _, s in { -1, 1 } do put(root, models, "streetlamp", CF(s * 8.4, 0, 14 - i * 22), s > 0 and 0 or 180); planter(root, CF(s * 12, .2, 8 - i * 22)) end end
	for _, m in MIRRORS do standing(root, CF(m[1], .2, m[2]) * ANG(0, rad(m[3]), 0)) end
	-- the clock and the bell
	local c = CF(0, 20.4, TZ + 7.6); S.clockAt = c
	part(root, "ClockRim", V(1, 8.4, 8.4), c * ANG(0, rad(90), 0), GOLD, nil, CYL); part(root, "ClockFace", V(1.2, 7.4, 7.4), c * ANG(0, rad(90), 0), RGB(252, 248, 236), nil, CYL)
	for i = 1, 12 do part(root, "Tick", V(.3, i % 3 == 0 and 1 or .5, .2), c * ANG(0, 0, rad(i * 30)) * CF(0, 3, .7), INK) end
	S.hands = { part(root, "Hour", V(.5, 2, .2), CF(), INK), part(root, "Minute", V(.34, 3, .2), CF(), RGB(200, 40, 44)) }
	S.bell = { { part(root, "BellTop", V(3, 3, 3), CF(), GOLD, Enum.Material.Metal, BALL), CF(0, -2, 0) }, { part(root, "BellBody", V(3, 3.4, 3.4), CF(), GOLD, Enum.Material.Metal, CYL), CF(0, -3.2, 0) * UPRIGHT }, { part(root, "BellRim", V(.7, 4.4, 4.4), CF(), RGB(214, 160, 56), Enum.Material.Metal, CYL), CF(0, -4.9, 0) * UPRIGHT }, { part(root, "Clapper", V(1.1, 1.1, 1.1), CF(), DARKWOOD, nil, BALL), CF(0, -5.5, 0) } }
	S.waves = {}; for i = 1, 10 do local r = part(root, "Ring", V(.5, 2.4, .3), CF(), RGB(255, 226, 110), Enum.Material.Neon); r.CastShadow = false; S.waves[i] = r end
	-- the playground, round the back
	put(root, models, "swing", CF(70, 0, 20), 180); put(root, models, "bench", CF(-9.8, .2, 22), 0); put(root, models, "bench", CF(56, 0, 8), 270)
	for i = 0, 6 do planter(root, CF(50 + i * 7, 0, 4)) end
	-- his own swings, that really swing
	local z = 44
	for _, x in { 62, 78 } do for _, s in { -1, 1 } do part(root, "SwingLeg", V(.6, 11.4, .6), CF(x, 5.2, z + s * 2) * ANG(rad(s * -21), 0, 0), RGB(222, 66, 70)) end end
	part(root, "SwingBar", V(17, .7, .7), CF(70, 10.4, z), RGB(250, 206, 70)); S.swings = {}
	for i, x in { 66.4, 73.6 } do S.swings[i] = { at = V(x, 10.2, z), seat = part(root, "Seat", V(2.4, .3, 1.2), CF(), RGB(60, 110, 200)), part(root, "Chain", V(.14, 7.6, .14), CF(), RGB(160, 164, 176)), part(root, "Chain", V(.14, 7.6, .14), CF(), RGB(160, 164, 176)) } end
	for i = 0, 9 do local x = 40 + (i * 37) % 62; local q = CF(x, 0, -6 - (i * 23) % 26); part(root, "Trunk", V(1.6, 7, 1.6), q * CF(0, 3.4, 0), DARKWOOD, WOODS); for k = 0, 2 do part(root, "Leaves", V(7 - k, 7 - k, 7 - k), q * CF((k - 1) * 1.8, 8 + k * 2, (k % 2) * 1.4), k % 2 == 0 and RGB(86, 168, 84) or RGB(70, 148, 76), nil, BALL) end end
end

local function porch(root, models)               -- a front door at night
	local o = CF(PORCH)
	part(root, "Grass", V(80, 1, 60), o * CF(0, -.9, 14), RGB(70, 120, 74), Enum.Material.Grass); part(root, "Path", V(6, .3, 30), o * CF(0, -.4, 18), RGB(170, 164, 170), Enum.Material.Concrete); part(root, "Porch", V(14, .6, 7), o * CF(0, -.3, 1), RGB(150, 104, 70), Enum.Material.WoodPlanks)
	for i = 0, 9 do for _, x in { -1, 1 } do part(root, "Plank", V(16, 1.9, .8 + (i % 2) * .1), o * CF(x * 10.4, .9 + i * 2, -3), i % 2 == 0 and RGB(92, 132, 168) or RGB(98, 140, 176)) end end
	part(root, "Plank", V(5, 10, .9), o * CF(0, 14.6, -3), RGB(92, 132, 168))
	part(root, "Door", V(4.8, 9.4, .5), o * CF(0, 4.6, -3), RGB(190, 50, 54), WOODS); for _, x in { -2.6, 2.6 } do part(root, "Jamb", V(.6, 9.8, 1.2), o * CF(x, 4.8, -2.9), WHITE) end; part(root, "Jamb", V(5.8, .6, 1.2), o * CF(0, 9.8, -2.9), WHITE)
	local w = part(root, "DoorGlass", V(2.8, 2, .1), o * CF(0, 7.2, -2.7), RGB(255, 214, 130), Enum.Material.Neon); part(root, "DoorBar", V(.2, 2, .14), o * CF(0, 7.2, -2.66), WHITE); part(root, "DoorKnob", V(.6, .6, .6), o * CF(1.8, 4.4, -2.5), GOLD, nil, BALL)
	part(root, "Mat", V(4, .14, 2), o * CF(0, .07, -.6), RGB(120, 84, 60), Enum.Material.Fabric)
	for _, x in { -4, 4 } do local l = part(root, "PorchLight", V(.9, 1.4, .9), o * CF(x, 8, -2), RGB(255, 226, 150), Enum.Material.Neon); lamp(l, RGB(255, 210, 130), 18, 1.6); planter(root, o * CF(x * 1.25, 0, 0)) end
	for i = 0, 9 do for _, x in { -1, 1 } do part(root, "Fence", V(.9, 3, .3), o * CF(x * (5 + i * 1.6), 1, 12), WHITE) end end
	for _, x in { -1, 1 } do part(root, "FenceBar", V(16, .4, .2), o * CF(x * 12.2, 1.6, 11.8), WHITE) end
end

-- ---------------------------------------------------------------- handwriting made of little sticks, so it can be drawn stroke by stroke, and backwards
local ABC = { F = { { 0, 0, 0, 1 }, { 0, 1, .7, 1 }, { 0, .55, .55, .55 } }, R = { { 0, 0, 0, 1 }, { 0, 1, .5, 1 }, { .5, 1, .68, .78 }, { .68, .78, .5, .52 }, { .5, .52, 0, .52 }, { .3, .52, .7, 0 } }, O = { { .35, 1, .05, .75 }, { .05, .75, .05, .25 }, { .05, .25, .35, 0 }, { .35, 0, .65, .25 }, { .65, .25, .65, .75 }, { .65, .75, .35, 1 } }, G = { { .66, .82, .35, 1 }, { .35, 1, .05, .75 }, { .05, .75, .05, .25 }, { .05, .25, .35, 0 }, { .35, 0, .68, .2 }, { .68, .2, .68, .48 }, { .68, .48, .4, .48 } }, I = { { .3, 0, .3, 1 }, { .08, 1, .52, 1 }, { .08, 0, .52, 0 } }, L = { { 0, 1, 0, 0 }, { 0, 0, .62, 0 } }, V = { { 0, 1, .34, 0 }, { .34, 0, .68, 1 } }, E = { { 0, 0, 0, 1 }, { 0, 1, .62, 1 }, { 0, .52, .5, .52 }, { 0, 0, .62, 0 } }, Y = { { 0, 1, .34, .5 }, { .68, 1, .34, .5 }, { .34, .5, .34, 0 } }, U = { { 0, 1, 0, .25 }, { 0, .25, .34, 0 }, { .34, 0, .68, .25 }, { .68, .25, .68, 1 } }, B = { { 0, 0, 0, 1 }, { 0, 1, .5, .95 }, { .5, .95, .5, .58 }, { .5, .58, 0, .52 }, { .5, .5, .66, .3 }, { .66, .3, .5, .02 }, { .5, .02, 0, 0 } }, T = { { 0, 1, .7, 1 }, { .35, 1, .35, 0 } }, H = { { 0, 0, 0, 1 }, { .66, 0, .66, 1 }, { 0, .5, .66, .5 } } }
local function writing(root, rows, size, ink, backwards)     -- lies on a board's front (+Z)
	local list = {}
	for r, row in rows do
		local wide = #row * .95 - .25
		for i = 1, #row do for _, s in ABC[row:sub(i, i)] or {} do
			local a, b = V(s[1] + (i - 1) * .95 - wide / 2, s[2] - .5 + (#rows / 2 + .5 - r) * 1.35, 0) * size, V(s[3] + (i - 1) * .95 - wide / 2, s[4] - .5 + (#rows / 2 + .5 - r) * 1.35, 0) * size
			if backwards then a, b = V(-a.X, a.Y, 0), V(-b.X, b.Y, 0) end
			local d = b - a
			local p = part(root, "Stroke", V(size * .15, d.Magnitude + size * .12, .06), CF(), ink); p.CastShadow = false
			table.insert(list, { p, CF((a + b) / 2) * ANG(0, 0, math.atan2(-d.X, d.Y)) })
		end end
	end
	return list
end
local NOWHERE = CF(0, -6000, 0)
local function show(list, cf, u)                 -- u: how much of it is written, 0 to 1
	local n = cf and math.floor(#list * (u or 1) + .5) or 0
	for i, q in list do q[1].CFrame = i <= n and cf * q[2] or NOWHERE end
end

function S.build(parent, actors, models)
	local root = Instance.new("Folder"); root.Name = "Stage"
	S.windows = {}
	bedroom(root, models); kitchen(root, models); town(root, models); porch(root, models)
	local function new(name) return actor(actors[name]:Clone(), root) end
	S.kid, S.twin, S.mom, S.mayor, S.crowd = new("Kid"), new("Kid"), new("Mom"), new("Mayor"), {}
	for i, n in PAIRS do S.crowd[i], S.crowd[i + 5] = new(n), new(n) end
	S.everyone = { S.kid, S.twin, S.mom, S.mayor }; for _, a in S.crowd do table.insert(S.everyone, a) end
	S.pins = {}                                    -- a star pin: he wears it on the wrong side. Nobody notices.
	for i, a in { S.kid, S.twin } do S.pins[i] = { a, i == 1 and .55 or -.55, part(root, "Pin", V(.12, .52, .52), CF(), RGB(230, 50, 56), nil, CYL), part(root, "PinIn", V(.14, .26, .26), CF(), WHITE, nil, CYL) } end
	S.easels = {}
	for i = 1, 2 do
		local e = { { part(root, "Board", V(6, 4.6, .3), CF(), RGB(250, 248, 240)), CF(0, 5.6, 0) } }
		for _, q in { { 6.6, .4, 0, 8 }, { 6.6, .4, 0, 3.2 }, { .4, 5.2, 3.15, 5.6 }, { .4, 5.2, -3.15, 5.6 } } do table.insert(e, { part(root, "BoardFrame", V(q[1], q[2], .5), CF(), DARKWOOD, WOODS), CF(q[3], q[4], 0) }) end
		for _, x in { -2, 2 } do table.insert(e, { part(root, "Leg", V(.35, 4, .35), CF(), DARKWOOD, WOODS), CF(x, 1.6, -.4) * ANG(rad(8), 0, 0) }) end
		S.easels[i] = e
	end
	S.right, S.wrong = writing(root, { "FROG" }, 1.5, RGB(40, 90, 200), false), writing(root, { "FROG" }, 1.5, RGB(214, 40, 48), true)
	S.pens = { part(root, "Pen", V(.24, 1.3, .24), CF(), RGB(40, 90, 200)), part(root, "Pen", V(.24, 1.3, .24), CF(), RGB(214, 40, 48)) }
	S.note = part(root, "Note", V(2.5, 2.9, .06), CF(), RGB(255, 240, 150)); S.noteInk = writing(root, { "I LOVE", "YOU", "BOTH" }, .4, RGB(150, 30, 90), true)
	S.magnet = part(root, "Magnet", V(.4, .4, .3), CF(), RGB(220, 50, 60), nil, BALL)
	S.book = { { part(root, "Cover", V(5, 3.2, .3), CF(), RGB(60, 110, 190)), CF(0, 0, -.1) }, { part(root, "PageL", V(2.3, 3, .2), CF(), RGB(252, 248, 236)), CF(-1.18, 0, .06) }, { part(root, "PageR", V(2.3, 3, .2), CF(), RGB(252, 248, 236)), CF(1.18, 0, .06) } }
	S.bookInk = { writing(root, { "THE", "FROG" }, .5, INK, true), writing(root, { "I", "LOVE", "YOU" }, .42, INK, true) }
	S.plates = { mover(models.spaghetti, root), mover(models.spaghetti, root) }
	S.fork = { { part(root, "Fork", V(.1, 1.3, .1), CF(), RGB(200, 204, 214)), CF(0, 0, 0) }, { part(root, "ForkTop", V(.42, .5, .08), CF(), RGB(200, 204, 214)), CF(0, .8, 0) }, { part(root, "Noodles", V(.6, .6, .6), CF(), RGB(246, 200, 92), nil, BALL), CF(0, 1, 0) } }
	S.popcorn = { mover(models.popcorn, root), mover(models.popcorn, root) }
	S.motes = {}
	for i = 1, 60 do local d = i % 8 == 0 and .12 or .06; S.motes[i] = part(root, "Mote", V(d, d, d), CF(), RGB(240, 244, 255), Enum.Material.Neon, BALL); S.motes[i].CastShadow = false end
	root.Parent = parent
	return root
end

-- ---------------------------------------------------------------- acting helpers
AWAY = V(0, -6000, 0)
local A                                          -- what this moment looks like; the shots fill it in
local function who(x, z, yaw, face, more)
	local p = { at = V(x, 0, z), yaw = yaw, face = face }
	for k, v in more or {} do p[k] = v end
	return p
end
local function idle(i, t, x, z, yaw, face, more) -- standing, never quite still
	local p = who(x, z, yaw + 3 * sin(t * 1.1 + i), face, { up = math.abs(sin(t * 2.2 + i)) * .03, head = { 2, 6 * sin(t * 1.4 + i * 2), 0 }, la = { 5 * sin(t * 2 + i), 0, 4 }, ra = { -5 * sin(t * 2 + i), 0, 4 } })
	for k, v in more or {} do p[k] = v end
	return p
end
local function walk(p, t, speed, size)
	local s = sin(t * speed)
	p.ll, p.rl, p.up = { s * size, 0, 0 }, { -s * size, 0, 0 }, (p.up or 0) + math.abs(s) * .15
	p.la, p.ra = p.la or { -s * size * .9, 0, 4 }, p.ra or { s * size * .9, 0, 4 }
	return p
end
local function flip(p, z, face)                  -- the same pose seen in a mirror that stands at z
	local q = { at = V(p.at.X, p.at.Y, 2 * z - p.at.Z), yaw = 180 - (p.yaw or 0), up = p.up, face = face or p.face, la = p.ra, ra = p.la, ll = p.rl, rl = p.ll }
	local h, l = p.head or ZERO, p.lean or ZERO
	q.head, q.lean = { h[1], -h[2], -h[3] }, { l[1], -l[2], -l[3] }
	return q
end
local MOVES = { "_talk", "_flat", "_o", "_talk", "_flat", "_o", "_flat" }
local function say(mood, t) return mood .. MOVES[math.floor(t * 8.5) % #MOVES + 1] end
local SIT = { up = .9, ll = { 88, 0, 4 }, rl = { 88, 0, 4 } }
local function sit(x, z, yaw, face, more) local p = who(x, z, yaw, face, SIT); for k, v in more or {} do p[k] = v end return p end
local function hit(t, a) return pop(t, A.t0 + a, A.t0 + a + .24) end
local TABLE, SEATL, SEATR = 4.05, -3.9, 3.9
local SAD, OPEN = { la = { 8, 0, -3 }, ra = { 8, 0, -3 }, head = { -16, 0, 0 } }, nil
local function boards(two) A.easel = { CF(-5, 0, -2) * ANG(0, rad(14), 0), CF(5, 0, -2) * ANG(0, rad(-14), 0) } end
local function onlookers(t, faces, z)            -- neighbours who came to watch
	for i, q in { { -9, 6 }, { 9.4, 6.4 }, { -11, 2.6 }, { 11.4, 3 }, { 7, 9 } } do A.crowd[i] = idle(i, t, q[1], q[2] + (z or 0), q[1] < 0 and -40 or 40, faces[(i - 1) % #faces + 1]) end
end

-- ---------------------------------------------------------------- the shots: line, how far into the line it starts, picture
local SHOTS = {
	-- 1  the reflection waves back... and climbs out
	{ 1, 0, function(t, u)
		A.o = BED
		A.kid = who(0, -3.4, 0, "smile", { ra = { 10, 0, 130 + 24 * sin(t * 10) }, la = { 4, 0, 6 }, head = { 4, 0, 0 } })
		A.twin = flip(A.kid, MZ, "smile")
		A.cam(V(mix(4.4, 3, u), mix(6.6, 5.8, u), mix(8.2, 5.2, u)), V(mix(.4, 0, u), 4.4, MZ), 48)
	end },
	{ 1, .5, function(t, u)
		A.o = BED
		local z = mix(-14.6, -7.2, ease(u, 0, .75))
		A.kid = who(-3, -5.6, -60, "grin", { la = { 60, 0, 20 }, ra = { 10, 0, 8 }, head = { 4, -10, 0 } })
		A.twin = walk(who(.4, z, 180, "warm"), t, 9, z < -7.4 and 30 or 0); if z >= -7.4 then A.twin.la, A.twin.ra = { 10, 0, 6 }, { 10, 0, 120 + 20 * sin(t * 12) } end
		A.ripple = { V(.4, 4, MZ + .1), math.clamp((u - .15) * 1.5, 0, 1) }
		A.cam(V(mix(3.4, 2.6, u), 5, mix(3.4, 2.6, u)), V(-.4, 4.1, -8), 48)
	end },
	-- 2  one hour a day
	{ 2, 0, function(t, u)
		A.hour = mix(0, 1, ease(u, .1, .9))
		A.cam(V(mix(-5, -2, u), mix(12, 16, u), mix(-34, -42, ease(u, 0, .9))), V(0, mix(18, 20, u), TZ + 6), 44); A.focus = 24
	end },
	-- 3  walks, snacks, swings
	{ 3, 0, function(t, u)
		for i, q in { { -1.8, 4, 1 }, { 5, -6, 2 }, { -6, -12, 4 } } do
			local z = q[2] + u * 7
			A.crowd[q[3]] = walk(who(q[1], z, 180, "smile"), t + i, 8, 32); A.crowd[q[3] + 5] = walk(who(q[1] + 2.7, z, 180, "warm"), t + i, 8, 32)
		end
		A.crowd[3] = walk(who(-9.6 + 6 * u, 8, -90, "smile"), t, 8, 30); A.crowd[8] = walk(who(-9.6 + 6 * u - 3, 8, -90, "smile"), t, 8, 30)
		A.cam(V(mix(-2.6, -1.2, u), 6.2, mix(28, 27, u)), V(0, 4.6, 2))
	end },
	{ 3, .33, function(t, u)
		local s = math.abs(sin(t * 7))
		for k, x in { 23.7, 20.1 } do
			A.crowd[k == 1 and 2 or 7] = sit(-9.6, x, -90, s > .5 and "ok_o" or "joy", { up = .5, ra = { 62 + 50 * s, 0, -16 }, la = { 58, 0, -14 }, head = { -4 + 6 * s, k == 1 and -14 or 14, 0 } })
			A.popcorn[k] = V(-7.7, 2.75, x)
		end
		A.cam(V(mix(2.6, 1.8, u), 5, mix(24, 22.6, u)), V(-9.4, 3.6, 21.9), 42)
	end },
	{ 3, .62, function(t, u)
		A.swing = { sin(t * 3.4) * 38, sin(t * 3.4 + math.pi) * 38 }
		A.twinSwing, A.kidSwing = 1, 2
		A.cam(V(mix(64, 66.5, u), mix(4.4, 5, u), mix(65, 62.6, u)), V(70, 5, 44), 50)
	end },
	-- 4  the bell, and home they go
	{ 4, 0, function(t, u)
		A.ring = t
		A.cam(V(mix(8, 5, u), 27, mix(-38, -42, u)), V(0, 35, TZ), 46); A.focus = 24
	end },
	{ 4, .42, function(t, u)
		for i, m in MIRRORS do
			local side = m[1] < 0 and -1 or 1
			local x = m[1] - side * mix(3.6, -1.5, ease(u, .1, .85))
			A.crowd[i + 5] = walk(who(x, m[2], side < 0 and 90 or -90, "smile"), t + i, 9, 32)
			A.crowd[i] = who(m[1] - side * 5.8, m[2] + 2.4, side < 0 and 70 or -70, "warm", { ra = { 10, 0, 120 + 20 * sin(t * 9 + i) }, la = { 4, 0, 5 } })
		end
		A.cam(V(mix(3.4, 2.2, u), 6.4, mix(15, 13, u)), V(-6.4, 4, 1), 50)
	end },
	-- 5  one big rule
	{ 5, 0, function(t, u)
		A.o = BED
		local g = hit(t, .35)
		A.kid = who(0, -3, 180, say("ok", t), { la = { 40 * g, 0, 120 * g }, ra = { 6, 0, 6 }, head = { 4, 5 * sin(t * 3), 0 }, lean = { -4 * g, 0, 0 } })
		A.twin = nil; A.cam(V(mix(1, .4, u), 5.2, mix(6.6, 4.4, u)), V(0, 4.5, -3), 42)
	end },
	-- 6  never let it in
	{ 6, 0, function(t, u)
		A.o, A.night = PORCH, true
		A.crowd[4] = who(0, 1.6, 0, "smile", { ra = { 92 + 14 * math.max(0, sin(t * 16)), 0, 0 }, la = { 4, 0, 5 }, lean = { -3, 0, 0 } })
		A.cam(V(mix(8, 6.4, u), mix(4.6, 5, u), mix(17, 14, u)), V(0, 4.8, -1), 44)
	end },
	{ 6, .52, function(t, u)
		A.o, A.night = PORCH, true
		local turn = ease(u, .1, .5)
		A.crowd[4] = who(0, 1.6, 0, turn > .3 and "stare" or "smile", { head = { 0, mix(0, -88, turn), 0 }, la = { 4, 0, 3 }, ra = { 4, 0, 3 } }); A.crowd[4].yaw = mix(0, -70, turn)
		A.cam(V(mix(7, 4.9, ease(u, .3, 1)), 5, mix(7.6, 5.4, ease(u, .3, 1))), V(0, 4.7, 1.6), 40)
	end },
	-- 7  last night
	{ 7, 0, function(t, u)
		A.night, A.ring, A.hour = true, t, 0
		A.cam(V(mix(-4, -3, u), mix(7, 9, u), mix(-22, -30, u)), V(0, mix(22, 26, u), TZ), 56); A.focus = 40
	end },
	-- 8  empty
	{ 8, 0, function(t, u)
		A.o, A.night = BED, true
		A.kid = who(0, -4.6, 0, "shocked", { ra = { 12, 0, 40 * hit(t, .4) }, la = { 12, 0, 40 * hit(t, .4) }, head = { mix(0, 6, u), 0, 0 } })
		A.cam(V(mix(3.4, 1.8, ease(u, 0, .9)), mix(6.8, 6, u), mix(6, 1.6, ease(u, 0, .9))), V(0, 4.6, MZ), 48)
	end },
	-- 9  under the bed
	{ 9, 0, function(t, u)
		A.o, A.night = BED, true
		A.kid = who(1.2, 1.4, -90, u < .7 and "scared_flat" or "unsure", { up = -1.2, lean = { -56, 0, 0 }, ll = { -4, 0, 0 }, rl = { -4, 0, 0 }, la = { 46, 0, 10 }, ra = { 128, 0, 14 }, head = { 24, u < .7 and 18 * sin(t * 6) or 62 * ease(u, .7, .8), 0 } })
		A.cam(V(mix(-.6, .2, u), mix(3.6, 3.2, u), mix(-7.6, -7, u)), V(3.6, 1.9, 1.4), 50)
	end },
	-- 10  in the closet
	{ 10, 0, function(t, u)
		A.o, A.night = BED, true
		A.open = ease(u, 0, .16)
		local look = u < .6 and 34 * sin(t * 7) or 0
		A.kid = who(mix(-4.4, -5.2, ease(u, .1, .3)), 1, 90, u < .62 and "scared_flat" or "unsure", { la = { 60, 0, 70 }, ra = { 60, 0, 70 }, head = { 4, look, 0 }, lean = { -8, 0, 0 } })
		if u > .62 then local g = hit(t, (A.t1 - A.t0) * .62); A.kid.la, A.kid.ra = { 30, 0, 50 * g }, { 30, 0, 50 * g } end
		A.cam(V(-11, 5.3, 1), V(-4, 4.6, 1), 58)
	end },
	-- 11  laughing downstairs
	{ 11, 0, function(t, u)
		A.o, A.night = KIT, true
		local k = mix(5.2, 3.4, ease(u, .05, .7))
		local step = math.floor(k + .5)
		A.kid = who(-15, 8 - k * 1.8, 180 + mix(0, 34, ease(u, .5, .8)), u < .6 and "scared_flat" or "stare", { up = 1 + k + .1 * math.abs(sin(t * 8)), ra = { 20, 0, 24 }, la = { 14, 0, 10 }, lean = { -6, 0, 0 }, head = { -8, mix(0, 24, ease(u, .5, .8)), 0 } })
		if u < .7 then A.kid.ll, A.kid.rl = { 20 * sin(t * 8), 0, 0 }, { -20 * sin(t * 8), 0, 0 } end
		A.cam(V(mix(-8.6, -9.4, u), mix(6.4, 7, u), mix(13, 11.6, u)), V(-15, 8.2, 1.6), 44)
	end },
	-- 12  and I saw... me
	{ 12, 0, function(t, u)
		A.o, A.night = KIT, true
		A.twin = sit(SEATR, 2, 90, "smile", { head = { 6, mix(0, -96, ease(u, .5, .72)), 0 }, la = { 40, 0, 0 }, ra = { 50, 0, 0 } })
		if u > .6 then A.twin.yaw = mix(90, 170, ease(u, .5, .75)); A.twin.head = { 0, 0, 0 } end
		A.mom = sit(SEATL, 2, -90, "laugh", { la = { 40, 0, 10 }, ra = { 60 + 10 * sin(t * 14), 0, -20 }, head = { 10 + 5 * sin(t * 14), 0, 0 } })
		A.plates = { V(1.4, TABLE - .35, 2) }
		local e = ease(u, .42, .7)
		A.cam(V(mix(-7, 1.2, e), mix(6.8, 5.6, e), mix(13.6, 11.4, e)), V(mix(-.4, 3.7, e), mix(3.8, 4.6, e), 2), mix(56, 40, e))
	end },
	-- 13  my chair, my spaghetti
	{ 13, 0, function(t, u)
		A.o, A.night = KIT, true
		local s = math.abs(sin(t * 6))
		A.twin = sit(SEATR, 2, 90, s > .55 and "happy_o" or "joy", { ra = { mix(58, 118, s), 0, -26 }, la = { 58, 0, -8 }, head = { -6 + 6 * s, -8, 0 } })
		A.mom = sit(SEATL, 2, -90, "warm", { la = { 58, 0, 0 }, ra = { 58, 0, 0 }, head = { 2, 6 * sin(t * 3), 0 } })
		A.plates = { V(1.6, TABLE - .35, 2) }; A.forkIn = "twin"
		A.cam(V(mix(-2.6, -1.8, u), 6.2, mix(10.6, 9.6, u)), V(3.1, 4.5, 1.8), 42)
	end },
	-- 14  that's not me!
	{ 14, 0, function(t, u)
		A.o, A.night = KIT, true
		local g = hit(t, .06)
		A.kid = who(-8, 5, -112, u < .5 and "yell" or say("mad", t), { la = { 96 * g, 0, -8 }, ra = { 20, 0, 40 * g }, lean = { -8 * g, 0, 0 }, head = { 4 + 4 * sin(t * 18), 0, 0 } })
		A.cam(V(mix(-1.6, -2.6, u), 5, mix(10, 9, u)), V(-7.8, 4.7, 5), 40)
	end },
	{ 14, .52, function(t, u)
		A.o, A.night = KIT, true
		A.kid = who(-3.9, 8, -118, u > .3 and "rage" or "yell", { la = { 96 + 5 * sin(t * 20), 0, -6 }, ra = { 20, 0, 50 }, lean = { -10, 0, 0 } })
		A.twin = who(3.9, 6, 84, "sad_flat", { la = { 20, 0, 10 }, ra = { 20, 0, 10 } })
		A.mom = who(.4, 5, 180, "shock_o", { la = { 130, 0, -20 }, ra = { 130, 0, -20 }, head = { 0, 50 * sin(t * 7), 0 } })
		A.hideTable = true; A.cam(V(0, 5.8, mix(15.4, 14.8, u)), V(0, 4.1, 4), 58)
	end },
	-- 15  he didn't run
	{ 15, 0, function(t, u)
		A.o, A.night = KIT, true
		A.twin = who(3, 5, 78, "sad_flat", { la = { 4, 0, 3 }, ra = { 4, 0, 3 }, head = { -4, 0, 0 } })
		A.kid = who(-5.6, 6.8, -102, "mad_flat", { la = { 80, 0, -6 }, ra = { 8, 0, 14 } })
		A.cam(V(mix(-8.6, -8, u), 5.7, mix(10.4, 9.6, u)), V(2.6, 4.2, 5), 42); A.focus = 11
	end },
	-- 16  he cried
	{ 16, 0, function(t, u)
		A.o, A.night = KIT, true
		local s = sin(t * 9)
		A.twin = who(3, 5, 160, u < .35 and "teary" or "crying", { la = { mix(8, 128, ease(u, .3, .6)), 0, -22 }, ra = { 8, 0, 2 }, head = { -12 + 2 * s, 6, 0 }, up = .05 * s })
		A.cam(V(mix(1.6, 1.9, u), 4.8, mix(11, 9.4, u)), V(3, 4.4, 5), 38)
	end },
	-- 17  "Mom. That's him."
	{ 17, 0, function(t, u)
		A.o, A.night = KIT, true
		A.twin = who(3, 5, 130, say("cry", t), { ra = { 8, 0, 6 }, la = { 30, 0, 10 }, head = { 6, -34 + 60 * ease(u, .6, .8), 0 } })
		A.mom = who(5.8, 4.4, 118, "sad_flat", { ra = { 60, 0, -30 }, la = { 20, 0, 6 }, head = { -14, 24, 0 } })
		A.cam(V(mix(1.6, 1.2, u), 5.2, mix(13.6, 12.8, u)), V(4.4, 4.3, 5), 44)
	end },
	{ 17, .6, function(t, u)
		A.o, A.night = KIT, true
		local g = hit(t, .05)
		A.twin = who(3, 5, 82, "cry_talk", { ra = { 92 * g, 0, 0 }, la = { 8, 0, 6 } }); A.mom = who(6, 5.8, 78, "gasp", { ra = { 30, 0, -20 }, la = { 30, 0, -20 } })
		A.kid = who(-3.6, 4.4, -110, "shocked", { la = { 20, 0, 24 * g }, ra = { 20, 0, 24 * g }, head = { 4, 0, 0 } })
		A.hideTable = true; A.cam(V(mix(5.2, 4.6, u), 5.8, mix(14, 13.2, u)), V(-.4, 4.3, 4.6), 52)
	end },
	-- 18  the mayor
	{ 18, 0, function(t, u)
		A.o = KIT
		A.mayor = walk(who(0, mix(-3.4, 3.4, ease(u, 0, .85)), 180, "mad_flat"), t, 8.5, u < .85 and 30 or 0); A.mayor.head = { 2, 4 * sin(t * 4), 0 }
		boards(); A.kid = idle(1, t, 8.2, 2, 150, "unsure"); A.twin = idle(2, t, -8.2, 2, 210, "teary"); A.mom = idle(3, t, -11, 0, 210, "sad_flat")
		A.hideTable = true
		A.cam(V(mix(-1.4, 1, u), mix(2.6, 3.8, u), mix(15, 13.8, u)), V(0, 4.8, 0), 54)
	end },
	-- 19  everything backwards
	{ 19, 0, function(t, u)
		A.o, A.hideTable = KIT, true
		local s = sin(t * 5)
		boards(); A.mayor = who(0, 3, 180, say("ok", t), { ra = { 60 + 14 * s, 0, 30 }, la = { 60 - 14 * s, 0, 30 }, head = { 4, 6 * s, 0 }, lean = { -4, 0, 0 } })
		A.cam(V(mix(.8, 0, u), 5.2, mix(11.6, 10, u)), V(0, 5, 3), 44)
	end },
	-- 20  write the word frog
	{ 20, 0, function(t, u)
		A.o, A.hideTable = KIT, true
		local g = hit(t, .2)
		boards(); A.mayor = who(0, 1.4, 180, say("mad", t), { ra = { 30, 0, 86 * g }, la = { 30, 0, 86 * g }, head = { 4, 24 * sin(t * 4), 0 } })
		A.twin = who(-3.7, 3.4, 206, "sad_flat", { la = { 30, 0, 6 }, ra = { 60, 0, -10 } }); A.kid = who(3.7, 3.4, 154, "smirk", { la = { 60, 0, -10 }, ra = { 30, 0, 6 } })
				A.cam(V(mix(0, 0, u), mix(6.8, 6.2, u), mix(15.4, 14.6, u)), V(0, 5, -1), 58)
	end },
	-- 21  the copy writes FROG
	{ 21, 0, function(t, u)
		A.o, A.hideTable = KIT, true
		boards(); A.wrote1 = ease(u, 0, .8)
		local x = mix(-6.4, -4, A.wrote1)
		A.twin = who(-8.4, .2, -30, "teary", { ra = { 118 + 14 * sin(t * 22), 0, -14 + 24 * A.wrote1 }, la = { 6, 0, 5 }, head = { 6, -10, 0 } })
		A.pen = { "twin" }
		A.cam(V(mix(-1.6, -2.2, u), 5.8, mix(11, 10, u)), V(-5.5, 5.2, -2), 47)
	end },
	-- 22  easy
	{ 22, 0, function(t, u)
		A.o, A.hideTable = KIT, true
		boards()
		A.kid = who(6.8, 1, 24, "smirk", { la = { mix(120 + 14 * sin(t * 20), 26, ease(u, .25, .45)), 0, 6 }, ra = { 6, 0, 8 }, head = { 4, 0, 0 } })
		A.kid.yaw = mix(24, 172, ease(u, .22, .42)); A.kid.face = u > .5 and "laugh" or "smirk"
		A.pen = { nil, "kid" }
		A.cam(V(mix(8.6, 8.2, u), 5.4, mix(11, 10, u)), V(6.6, 4.7, .8), 42)
	end },
	-- 23  the whole room went quiet
	{ 23, 0, function(t, u)
		A.o, A.hideTable = KIT, true
		local x = mix(-6.4, 7, ease(u, .05, .95))
		for i, q in { { -8, "stare" }, { -5, "shocked" }, { 1.4, "gasp" }, { 4.6, "stare" }, { 8, "shocked" } } do A.crowd[i] = who(q[1], 2 + (i % 2) * .8, 180, q[2], { head = { 2, 0, 0 }, la = { 4, 0, 3 }, ra = { 4, 0, 3 } }) end
		A.mom = who(-1.8, 2.4, 180, "gasp", { la = { 132, 0, -24 }, ra = { 132, 0, -24 } })
		A.cam(V(x, 5, 12), V(x + .4, 4.6, 2), 42)
	end },
	-- 24  backwards
	{ 24, 0, function(t, u)
		A.o, A.hideTable = KIT, true
		boards(); A.wrote2, A.wrote1 = 1, 1
		A.kid = who(7.6, 2.4, 170, u < .45 and "grin" or "dread", { la = { 30, 0, 10 }, ra = { 8, 0, 8 }, head = { 4, u < .45 and 0 or -64, 0 } })
		A.cam(V(mix(3, 2.4, u), 5.7, mix(13, 11.4, ease(u, 0, .6))), V(5.5, 5.2, -2), 48)
	end },
	-- 25  no, I'm the real one
	{ 25, 0, function(t, u)
		A.o, A.hideTable = KIT, true
		boards(); A.wrote1, A.wrote2 = 1, 1
		local s = sin(t * 13)
		A.kid = who(1.4, mix(4, 5.2, u), 180, u < .4 and say("scared", t) or "yell", { la = { 50 + 10 * s, 0, 60 }, ra = { 50 - 10 * s, 0, 60 }, head = { 4, 26 * sin(t * 9) * (1 - u * .6), 0 }, lean = { -6, 0, 0 } })
		A.mayor = who(-3.4, -.4, 190, "madfrown", { la = { 70, 0, -40 }, ra = { 70, 0, -40 } }); A.crowd[2] = idle(2, t, -6.6, .6, 200, "gasp"); A.crowd[3] = idle(3, t, 8.8, .8, 160, "stare")
		A.cam(V(mix(-.4, .4, u), 5.2, mix(13.4, 11.4, u)), V(1, 4.6, 3), 46)
	end },
	-- 26  then I thought about it
	{ 26, 0, function(t, u)
		A.o, A.hideTable = KIT, true
		A.kid = who(0, 5, 180, "unsure", { head = { mix(4, -14, ease(u, .3, .8)), mix(0, 12, u), 0 }, la = { mix(6, 58, ease(u, .3, .7)), 0, -30 }, ra = { 6, 0, 4 } })
		A.cam(V(mix(.6, .3, u), 5, mix(12, 10.6, u)), V(0, 4.3, 5), 38); A.tint = { RGB(226, 232, 255), -.25, -.02 }
	end },
	-- 27  every book looked wrong
	{ 27, 0, function(t, u)
		A.o = BED
		A.kid = who(-.6, 3.1, 0, "unsure", { la = { 66, 0, 4 }, ra = { 66, 0, 4 }, head = { -14, 0, 0 } })
		A.bookAt = CF(0, 4.5, .4) * ANG(rad(-20), 0, 0)
		A.cam(V(mix(3.6, 3, u), mix(8, 7.6, u), mix(7.6, 6.6, u)), V(-.1, 4.6, .2), 44); A.tint = { RGB(255, 236, 206), -.25, .01 }
	end },
	-- 28  knocking inside the mirror
	{ 28, 0, function(t, u)
		A.o, A.night = BED, true
		local k = math.max(0, sin(t * 17)) * (sin(t * 3) > -.4 and 1 or 0)
		A.kid = who(6.6, 4.6, 0, "sleep", { up = .4, lean = { 82, 0, 0 }, la = { 4, 0, 6 }, ra = { 4, 0, 6 } }); if u > .5 then A.kid = sit(5, 2.6, 60, "stare", { up = .4, la = { 20, 0, 12 }, ra = { 20, 0, 12 } }) end
		A.twin = who(-.4, MZ - 1.5, 180, "teary", { ra = { 128 + 16 * k, 0, 6 }, la = { 118, 0, 10 }, head = { 6, 0, 0 } })
		A.ripple = { V(1, 5.6, MZ + .1), k * .5 }
		A.cam(V(mix(-3, -2, u), mix(6.8, 6, u), mix(5.6, 2.6, u)), V(mix(1.4, 0, u), 4.6, MZ), 50); A.tint = { RGB(180, 200, 255), -.2, -.02 }
	end },
	-- 29  the pipes
	{ 29, 0, function(t, u)
		A.o = KIT
		local g = hit(t, .5)
		A.kid = who(1.2, -2.4, 206, say("ok", t), { la = { 50 * g, 0, 60 * g }, ra = { 50 * g, 0, 60 * g }, head = { 4, -14, 8 * g } })
		A.mom = who(5, -3.4, 150 - 30, "warm", { ra = { 40 + 8 * sin(t * 7), 0, 0 }, la = { 10, 0, 6 }, head = { 4, 14, 0 } })
		A.hideTable = true; A.cam(V(mix(2.2, 2.6, u), 5.2, mix(7.6, 6.8, u)), V(3, 4.4, -3), 48); A.tint = { RGB(255, 236, 206), -.2, .01 }
	end },
	-- 30  it was me
	{ 30, 0, function(t, u)
		A.o, A.hideTable = KIT, true
		A.twin = who(0, 4, 180, u < .55 and say("cry", t) or "crying", { la = { 6, 0, 4 }, ra = { 100, 0, -40 }, head = { mix(-10, 2, u), 0, 0 } })
		A.cam(V(-.3, 4.9, mix(9.4, 8.2, u)), V(0, 4.5, 4), 38)
	end },
	-- 31  three years ago
	{ 31, 0, function(t, u)
		A.o, A.sepia = BED, true
		A.twin = who(-.8, -6.4, 0, "smile", { ra = { 10, 0, 60 }, la = { 6, 0, 6 } })
		A.kid = who(-.8, -13.4, 180, say("happy", t), { la = { 104, 0, -10 + 6 * sin(t * 6) }, ra = { 10, 0, 20 } })
		A.cam(V(mix(4.2, 3.2, u), 5.6, mix(1.6, .4, u)), V(-.6, 4.4, MZ), 48)
	end },
	{ 31, .5, function(t, u)
		A.o, A.sepia = BED, true
		local s = ease(u, .1, .8)
		A.twin = walk(who(-1.5, mix(-6.8, -13.4, s), 0, "warm"), t, 10, s < 1 and 32 or 0); A.kid = walk(who(1.5, mix(-13.4, -6, s), 180, "grin"), t, 10, s < 1 and 32 or 0)
		A.ripple = { V(0, 4.4, MZ + .1), s }
		A.cam(V(mix(-3, -2, u), 5.4, mix(2, 1.4, u)), V(0, 4.2, MZ), 50)
	end },
	-- 32  you never came back
	{ 32, 0, function(t, u)
		A.o, A.night = BED, true
		A.twin = who(0, MZ - 1.4, 180, "crying", { la = { 126, 0, 16 }, ra = { 126, 0, 16 }, head = { mix(4, -10, u), 0, 0 } })
		A.kid = walk(who(mix(1.6, 5, u), mix(-3.4, 5.4, u), 200, "smile"), t, 7, 28)
		A.cam(V(mix(-1.6, -1, u), 5, mix(-1.4, -3.4, u)), V(0, 4.4, MZ - 1), 48); A.tint = { RGB(190, 206, 255), -.3, -.02 }
	end },
	-- 33  I forgot I was the copy
	{ 33, 0, function(t, u)
		A.o, A.night, A.hideTable = KIT, true, true
		A.kid = who(0, 4, 180, u < .4 and "unsure" or u < .72 and "dread" or "teary", { la = { mix(4, 100, ease(u, .3, .6)), 0, -40 }, ra = { 4, 0, 4 }, head = { mix(2, -8, u), 3 * sin(t * 2), 0 } })
		A.cam(V(mix(1.4, 0, u), mix(5.4, 4.8, u), mix(13.6, 7.6, ease(u, 0, 1))), V(0, 4.5, 4), 38); A.tint = { RGB(206, 216, 255), -.35, -.04 }
	end },
	-- 34  back to the mirror
	{ 34, 0, function(t, u)
		A.o, A.night = BED, true
		A.kid = walk(who(0, mix(3.4, -4.6, u), 0, "frown", { head = { -14, 0, 0 } }), t, 6.4, 24)
		A.cam(V(mix(-3.6, -3, u), mix(7.4, 6.6, u), mix(8.3, 6, u)), V(0, 4, MZ), 50)
	end },
	-- 35  hand on the glass
	{ 35, 0, function(t, u)
		A.o, A.night = BED, true
		local g = ease(u, .1, .5)
		A.kid = who(0, MZ + 2.5, 0, "teary", { la = { 98 * g, 0, 4 }, ra = { 6, 0, 4 }, head = { -4, 0, 0 } })
		A.ripple = { V(-1.5, 4.4, MZ + .1), math.clamp(u * 1.6 - .7, 0, 1), .3 }
		A.cam(V(mix(-1.4, -1, u), 5, mix(-17, -16, u)), V(-.1, 4.5, MZ + 2.4), 46)
	end },
	-- 36  he grabbed my other hand
	{ 36, 0, function(t, u)
		A.o, A.night = BED, true
		local g = hit(t, .28)
		A.kid = who(0, MZ + 2.5, u > .5 and -30 or 0, u < .4 and "teary" or "shock_o", { la = { 98 - 60 * ease(u, .5, .8), 0, 4 }, ra = { -10, 0, 46 * g }, head = { 2, -60 * ease(u, .42, .62), 0 } })
		A.twin = who(4.1, MZ + 4.4, 62, "sad_flat", { la = { 78 * g, 0, 6 }, ra = { 6, 0, 5 }, lean = { -8 * g, 0, 0 } })
		A.cam(V(mix(.6, 1.2, u), 5.8, mix(5.6, 4.6, u)), V(2, 4, MZ + 3), 48)
	end },
	-- 37  one hour isn't enough
	{ 37, 0, function(t, u)
		A.o, A.night = BED, true
		A.twin = who(2.2, -4.4, 136, u < .72 and say("sad", t) or "softcry", { ra = { 70, 0, 6 }, la = { 14, 0, 12 }, head = { 2, 0, 0 } })
		A.kid = who(-1.9, -4.6, -136, u < .6 and "teary" or "softcry", { la = { 70, 0, 6 }, ra = { 8, 0, 6 }, head = { 0, 0, 0 } })
		A.cam(V(mix(-.4, .3, u), 5.2, mix(6.6, 5.6, u)), V(.1, 4.2, -4.6), 44)
	end },
	-- 38  a second plate
	{ 38, 0, function(t, u)
		A.o = KIT
		local d = ease(u, .1, .5)
		A.kid = sit(SEATL, 2, -90, u < .5 and "shock_flat" or "grin", { la = { 50, 0, 0 }, ra = { 50, 0, 0 }, head = { 2, mix(20, 0, u), 0 } })
		A.twin = sit(SEATR, 2, 90, "joy", { la = { 50, 0, 0 }, ra = { 50, 0, 0 }, head = { 2, -8, 0 } })
		A.mom = who(-1.2, mix(-1.6, -.6, d), 180, "warm", { la = { mix(90, 62, d), 0, -6 }, ra = { mix(90, 62, d), 0, -6 }, lean = { mix(0, -12, d), 0, 0 }, head = { 0, 0, 0 } })
		A.plates = { V(1.7, TABLE - .35, 2), V(-1.5, mix(5.6, TABLE - .35, d), mix(.6, 2, d)) }
		A.cam(V(mix(.8, 0, u), mix(8, 7.4, u), mix(15.4, 14.8, u)), V(0, 4.2, 1.4), 54)
	end },
	-- 39  a brother
	{ 39, 0, function(t, u)
		A.swing = { sin(t * 3.6) * 34, sin(t * 3.6 + .5) * 34 }
		A.twinSwing, A.kidSwing, A.laughing = 1, 2, true
		A.cam(V(mix(71.4, 69.6, u), 4.8, mix(63.4, 61.6, u)), V(70, 4.8, 44), 50)
	end },
	-- 40  a note
	{ 40, 0, function(t, u)
		A.o = KIT
		A.noteAt, A.noteBlank = CF(12.2, 5.6, -6.4), true
		local s = ease(u, 0, .7)
		A.kid = walk(who(mix(4, 9.6, s), mix(3, -1.6, s), -36, "ok_flat"), t, 8, s < 1 and 30 or 0); A.twin = walk(who(mix(8.6, 14, s), mix(5, -1.4, s), 20, "ok_flat"), t + .4, 8, s < 1 and 30 or 0)
		A.cam(V(mix(5.4, 7.4, u), mix(7.6, 7, u), mix(12.6, 8.6, u)), V(12, 4.9, -5), 46)
	end },
	-- 41  I love you both
	{ 41, 0, function(t, u)
		A.o = KIT
		A.noteAt = CF(12, 3.3, .3) * ANG(rad(14), 0, 0); A.noteBlank = true
		A.kid = who(10.2, -1.2, 192, u < .7 and say("happy", t) or "joy", { la = { 60, 0, 6 }, ra = { 74, 0, -20 }, head = { -8, -14, 0 } })
		A.twin = who(13.7, -1.2, 168, "warm", { la = { 74, 0, -20 }, ra = { 60, 0, 6 }, head = { -8, 14, 0 } })
		A.cam(V(mix(11.4, 11.8, u), 5.4, mix(11.4, 10.6, u)), V(12, 4.2, -1), 46)
	end },
	-- 42  backwards
	{ 42, 0, function(t, u)
		A.o = KIT
		A.noteAt = CF(12, 4.6, 1.4) * ANG(rad(-6), 0, rad(-3))
		A.kid = who(9.6, -.6, 190, "dread", { la = { 6, 0, 4 }, ra = { 90, 0, -8 }, head = { -6, -14, 0 } })
		A.twin = who(14.4, -.6, 170, "shocked", { la = { 90, 0, -8 }, ra = { 6, 0, 4 }, head = { -6, 14, 0 } })
		A.cam(V(12, 4.9, mix(11.4, 8, ease(u, 0, .45))), V(12, 4.7, 1.4), 40)
	end },
	-- and Mom has no reflection
	{ 42, 1.08, function(t, u)
		A.o, A.night = BED, true
		A.mom = who(.2, -4.8, 180, "warm", { la = { 10, 0, 128 + 14 * sin(t * 8) }, ra = { 4, 0, 4 }, head = { 2, 0, mix(0, 9, u) } })
		A.cam(V(mix(-1, -.7, u), 5.4, mix(5.4, 3.8, u)), V(.2, 4.7, MZ + 2), 46)
	end },
}
S.STARTS, S.LOOK = {}, {}
for i, q in SHOTS do S.STARTS[i] = i == 1 and 0 or mix(T[q[1]][1], T[q[1]][2], q[2]) - .1 end
for i in SHOTS do local a, b = S.STARTS[i], S.STARTS[i + 1] or S.LENGTH; table.insert(S.LOOK, a + (b - a) * .62) end

function S.update(t)
	local shot = 1
	for i, c in S.STARTS do if t >= c then shot = i end end
	local t0, t1 = S.STARTS[shot], S.STARTS[shot + 1] or S.LENGTH
	local eye, look, fov
	A = { t0 = t0, t1 = t1, crowd = {}, popcorn = {}, cam = function(e, l, f) eye, look, fov = e, l, (f or S.FOV) * 1.15 end }
	SHOTS[shot][3](t, (t - t0) / (t1 - t0))
	local o = A.o or V(0, 0, 0)
	eye, look = eye + o, look + o
	-- the swings carry whoever sits on them
	for i, w in S.swings do
		local a = rad(A.swing and A.swing[i] or 0)
		local top = CF(w.at) * ANG(a, 0, 0)
		w.seat.CFrame = top * CF(0, -7.7, 0)
		for k = 1, 2 do w[k].CFrame = top * CF(k == 1 and -1.1 or 1.1, -3.8, 0) end
		local who_ = A.swing and (A.twinSwing == i and "twin" or A.kidSwing == i and "kid")
		if who_ then A[who_] = { free = top * CF(0, -4.6, 0) * ANG(0, math.pi, 0), face = A.laughing and "laugh" or (who_ == "twin" and "laugh" or "joy"), la = { 150, 0, -6 }, ra = { 150, 0, -6 }, ll = { 80 - (A.swing[i] or 0) * .5, 0, 3 }, rl = { 80 - (A.swing[i] or 0) * .5, 0, 3 }, at = AWAY } end
	end
	local gone = { at = AWAY }
	local function play(a, p)
		if not p then pose(a, gone); return end
		if p.free then pose(a, p); a.rootPart.CFrame = p.free; a.body = p.free
		else local q = p.at; p.at = q + o; pose(a, p); p.at = q end
	end
	play(S.kid, A.kid); play(S.twin, A.twin); play(S.mom, A.mom); play(S.mayor, A.mayor)
	for i, a in S.crowd do play(a, A.crowd[i]) end
	for _, q in S.pins do for k = 3, 4 do q[k].CFrame = q[1].body * CF(q[2] * 1.15, -.12, -.53) * ANG(0, rad(90), 0) end end
	-- props
	local at = CF(o)
	for i, e in S.easels do for _, q in e do q[1].CFrame = A.easel and at * A.easel[i] * q[2] or NOWHERE end end
	show(S.right, A.easel and A.wrote1 and at * A.easel[1] * CF(0, 5.6, .2), A.wrote1); show(S.wrong, A.easel and A.wrote2 and at * A.easel[2] * CF(0, 5.6, .2), A.wrote2)
	local function hand(a, right) return a.body * CF(right and 1 or -1, .5, 0) end
	for i, p in S.pens do
		local n = A.pen and A.pen[i]; p.CFrame = NOWHERE
		if n then local a, r = A[n], n == "twin"; local v = r and a.ra or { a.la[1], a.la[2], -a.la[3] }; p.CFrame = hand(S[n], r) * rot(v) * CF(r and .5 or -.5, -1.7, -.5) end
	end
	S.note.CFrame = A.noteAt and at * A.noteAt or NOWHERE; S.magnet.CFrame = A.noteAt and at * A.noteAt * CF(0, 1.25, .15) or NOWHERE
	show(S.noteInk, A.noteAt and not A.noteBlank and at * A.noteAt * CF(0, 0, .06))
	for _, q in S.book do q[1].CFrame = A.bookAt and at * A.bookAt * q[2] or NOWHERE end
	for i = 1, 2 do show(S.bookInk[i], A.bookAt and at * A.bookAt * CF(i == 1 and -1.18 or 1.18, 0, .18)) end
	for i, m in S.plates do move(m, A.plates and A.plates[i] and at * CF(A.plates[i]) or NOWHERE) end
	for i, m in S.popcorn do move(m, A.popcorn[i] and at * CF(A.popcorn[i]) or NOWHERE) end
	local f = A.forkIn and hand(S[A.forkIn], true) * rot(A[A.forkIn].ra) * CF(.5, -1.6, -.6) * ANG(rad(-40), 0, 0)
	for _, q in S.fork do q[1].CFrame = f and f * q[2] or NOWHERE end
	if A.hideTable ~= S.tableGone and S.table then S.tableGone = A.hideTable; for _, d in S.table.Parent:GetChildren() do if d.Name == "table" or d.Name == "chair" then for _, q in d:GetDescendants() do if q:IsA("BasePart") then q.CFrame += V(0, A.hideTable and -500 or 500, 0) end end end end end
	for _, d in S.doors do for k = 1, 2 do d[k][1].CFrame = d[3] * ANG(0, rad(d[4] * 108 * (A.open or 0)), 0) * d[k][2] end end
	local r = A.ripple
	for i, p in S.ripples do local g = r and (r[2] * 1.4 - (i - 1) * .2) or 0; if r and g > 0 and g < 1 then p.Size = V(g * 7 * (r[3] or 1), g * 7 * (r[3] or 1), .08); p.Transparency = mix(.55, .97, g); p.CFrame = at * CF(r[1] + V(0, 0, i * .02)) else p.CFrame = NOWHERE end end
	-- the clock and the bell
	local h = A.hour or .3
	for i, p in S.hands do p.CFrame = S.clockAt * ANG(0, 0, -(i == 1 and (h + 0) * math.pi / 6 or h * math.pi * 2)) * CF(0, i == 1 and .9 or 1.4, .8 + i * .05) end
	local b = CF(0, 38.6, TZ) * ANG(0, 0, A.ring and rad(34 * sin(A.ring * 8)) or 0)
	for _, q in S.bell do q[1].CFrame = b * q[2] end
	for i, p in S.waves do                        -- short lines that jump out on both sides with every "ding"
		local g = A.ring and (A.ring * 8 / math.pi) % 1
		p.CFrame = g and g < .6 and CF(0, 34.5, TZ + 8) * ANG(0, 0, rad((i <= 5 and 50 or 230) + ((i - 1) % 5) * 20)) * CF(0, 9 + g * 5, 0) or NOWHERE
	end
	-- day and night
	S.clock = A.night and 0 or 13.6
	S.exposure = A.night and (A.o ~= KIT or A.hideTable) and .75 or -.1      -- the dark rooms were too dark in the first recording
	if A.night ~= S.wasNight then S.wasNight = A.night; local c = A.night and RGB(24, 32, 78) or RGB(120, 190, 240); for _, w in S.windows do w.Color = c; for _, d in w:GetDescendants() do if d:IsA("Frame") then d.BackgroundColor3 = c end end end end
	-- a little swing at the start of every shot, and a tiny sway after it, so cuts flow into each other
	local s = t - t0
	local kick = shot > 1 and math.exp(-s * 11) or 0
	local far = (eye - look).Magnitude
	eye += V(sin(t * 1.3) * .006, sin(t * 1.7 + 1) * .005, 0) * far
	for i, d in S.motes do
		local p, q, k = (i * .7549) % 1 - .5, (i * .5698) % 1, (i * .3511 + i * i * .013) % 1 - .5
		d.CFrame = (far > 90 or far < 11 and i % 8 == 0) and NOWHERE or CF(eye:Lerp(look, q * 1.1 + .6) + V(p * 14 + sin(t * .7 + i), k * 11 + sin(t * .5 + i * 2) * .5, sin(i * 5) * 2))
	end
	local cf = CFrame.lookAt(eye, look) * ANG(rad(kick * 1.5), rad(kick * (shot % 2 == 0 and 5 or -5)), 0)
	return cf, (fov or S.FOV) * (1 + kick * .07), A.focus or far, A.tint or A.sepia and { RGB(255, 222, 170), -.55, .02 } or A.night and { RGB(206, 216, 255), -.06, .01 } or { RGB(255, 250, 242), -.08, 0 }
end
return S

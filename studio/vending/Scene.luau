-- "The town in a vending machine". Every shot hangs on a spoken line (T), so a new voice moves the pictures by itself.
S.FOV = 45
S.VERSION = "Version 9"
S.CAST = {      -- everybody has their own hair and clothes; Kid is the mascot: yellow raincoat and frog hat
	Kid = { hat = "124401168038606", shirt = 14919932951, pants = 16776413771, skin = PALE, c = { RGB(232, 184, 30), RGB(40, 62, 110), RGB(110, 180, 70) } },
	Mayor = { hat = "163538941", shirt = 11442958768, pants = 71727134703037, skin = PALE, c = { RGB(26, 36, 84), RGB(24, 40, 90), RGB(16, 16, 18) } },
	YoungMayor = { hat = "163538941", shirt = 5345957544, pants = 14174726989, skin = PALE, c = { RGB(214, 214, 212), RGB(186, 160, 124), RGB(16, 16, 18) } },
	Teacher = { hair = 119537025570923, shirt = 6306009157, pants = 115150243110483, skin = TAN, c = { RGB(160, 190, 170), RGB(34, 36, 48), RGB(92, 70, 54) } },
	Dad = { hat = "13864289919", shirt = 14507160451, pants = 6429478307, skin = PALE, c = { RGB(38, 110, 46), RGB(130, 160, 200), RGB(16, 16, 18) } },
	Pink = { hat = "233615431", shirt = 18226760311, pants = 8504153686, skin = PALE, c = { RGB(240, 190, 210), RGB(236, 214, 220), RGB(200, 150, 60) } },
	Green = { hat = "95865053056811", shirt = 70652089669716, pants = 9874237101, skin = TAN, c = { RGB(180, 30, 30), RGB(30, 120, 70), RGB(150, 60, 36) } },
	Grey = { hair = 16630147, shirt = 134745271075191, pants = 5297574760, skin = BROWN, c = { RGB(70, 70, 74), RGB(30, 30, 34), RGB(18, 16, 16) } },
	Flannel = { hair = 32278814, shirt = 114389149277074, pants = 17408639702, skin = TAN, c = { RGB(180, 36, 34), RGB(50, 50, 54), RGB(60, 40, 30) } },
	Orange = { hat = "262391075", shirt = 6204342937, pants = 119259572331729, skin = BROWN, c = { RGB(90, 150, 180), RGB(120, 130, 140), RGB(150, 50, 220) } },
	Rainbow = { hair = 15913837, shirt = 10157370124, pants = 12802089147, skin = PALE, c = { RGB(30, 30, 34), RGB(44, 44, 48), RGB(14, 14, 16) } },
	Denim = { hat = "236398736", shirt = 12239728653, pants = 126564356923511, skin = PALE, c = { RGB(60, 90, 140), RGB(34, 54, 84), RGB(20, 150, 150) } },
	Stripe = { hat = "16168990105", shirt = 86664651953198, pants = 71790315773304, skin = TAN, c = { RGB(50, 110, 70), RGB(70, 54, 42), RGB(210, 210, 212) } },
	Baker = { hat = "134793570265949", shirt = 90063152845743, pants = 11156354025, skin = BROWN, c = { RGB(240, 130, 170), RGB(96, 72, 66), RGB(230, 200, 30) } },
	Knit = { hat = "221175236", shirt = 11799864811, pants = 8470271078, skin = TAN, c = { RGB(196, 180, 156), RGB(24, 24, 28), RGB(110, 24, 34) } },
	Girl = { hat = "12868069637,13871828823", shirt = 6204335738, pants = 11946484803, skin = PALE, scale = 62, c = { RGB(110, 170, 200), RGB(140, 180, 210), RGB(226, 190, 120) } },
}
local CROWD = { "Pink", "Green", "Grey", "Flannel", "Orange", "Rainbow", "Denim", "Stripe", "Baker", "Knit" }
S.LIGHT = { Brightness = 1.5, Ambient = RGB(130, 122, 128), OutdoorAmbient = RGB(140, 132, 138) }     -- warm shade, so skin and clothes keep their colours

-- ---------------------------------------------------------------- places
local GLASSZ, EDGE, TOPY = 64, 40, 66
local SILL, DEN, ROOM, CHUTE = V(0, 3000, 0), V(-60, -268, 330), V(0, -2000, 0), V(3000, 0, 0)
local WHITE, INK = RGB(226, 230, 240), RGB(22, 20, 28)
local function box(root, name, size, cf, color, mat, shape) return part(root, name, size, cf, color, mat, shape) end

local function put(root, models, name, cf, tint)
	if not models[name] then return end
	local m = models[name]:Clone()
	for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.CFrame = cf * d.CFrame; if cf.Position.Y > 60 and cf.Position.Y < 100 then d.CastShadow = false end; if tint then d.Color = tint end end end
	m.Parent = root
	return m
end
local TINTS = { RGB(214, 40, 44), RGB(30, 112, 214), RGB(240, 176, 34), RGB(44, 150, 92), RGB(226, 104, 34), RGB(150, 70, 170) }
local function snack(root, models, kind, x, y, z, i)
	local c = TINTS[i % #TINTS + 1]
	put(root, models, kind, CF(x, y, z), c)
	if kind == "chips" then
		local p = box(root, "BagLabel", V(22, 12, .6), CF(x, y + 25, z + 9.6) * ANG(0, rad(180), 0), RGB(248, 236, 200)); words(p, "CHIPS", c)
	elseif kind == "gum" then
		local p = box(root, "GumLabel", V(18, 11, .6), CF(x, y + 21, z + 9.4) * ANG(0, rad(180), 0), RGB(255, 226, 236)); words(p, "GUM", RGB(214, 40, 110))
	end
end
local function coil(root, x, y, z0, z1, r)       -- a big metal spiral; turns when somebody buys
	local list, turns = {}, 6
	for i = 0, turns * 12 - 1 do
		local a, z = i / 12 * math.pi * 2, z0 + (z1 - z0) * i / (turns * 12)
		local p = box(root, "Coil", V(1.5, r * .56, 1.5), CF(x, y, z), RGB(150, 160, 182), Enum.Material.Metal, nil)
		table.insert(list, { p, a, z })
	end
	return { x = x, y = y, r = r, list = list }
end
local function turnCoil(c, spin)
	if c.spin == spin then return end
	c.spin = spin
	for _, q in c.list do q[1].CFrame = CF(c.x, c.y, q[3]) * ANG(0, 0, q[2] + spin) * CF(c.r, 0, 0) * ANG(rad(7), 0, 0) end
end

local function repaint(m, color)             -- the same building in another colour: changes its main colour only
	if not m then return end
	local area, main = {}, nil
	for _, d in m:GetDescendants() do if d:IsA("BasePart") then
		local c = d.Color
		if math.max(c.R, c.G, c.B) - math.min(c.R, c.G, c.B) > .12 then local k = string.format("%.2f %.2f %.2f", c.R, c.G, c.B); area[k] = (area[k] or 0) + d.Size.X * d.Size.Y + d.Size.Y * d.Size.Z; if not main or area[k] > area[main] then main = k end end
	end end
	for _, d in m:GetDescendants() do if d:IsA("BasePart") and string.format("%.2f %.2f %.2f", d.Color.R, d.Color.G, d.Color.B) == main then d.Color = color end end
end
local function planter(root, cf)
	box(root, "Planter", V(3, 1.5, 1.8), cf * CF(0, .75, 0), RGB(232, 232, 238))
	for i = -1, 1 do box(root, "Bush", V(1.6, 1.6, 1.6), cf * CF(i * .8, 2 + (i % 2) * .2, 0), i == 0 and RGB(74, 160, 78) or RGB(58, 138, 68), nil, BALL) end
end
local function lights(root, cf)             -- warm bulbs on a string across the street
	local last
	for i = -8, 8 do
		local q = cf * V(i * 1.3, -2.6 + (i / 8) ^ 2 * 2.6, 0)
		if last then local w = box(root, "Wire", V(.08, .08, (q - last).Magnitude), CFrame.lookAt((q + last) / 2, q), RGB(40, 42, 52)); w.CastShadow = false end
		if i % 2 == 0 then local b = box(root, "Light", V(.6, .6, .6), CF(q + V(0, -.36, 0)), RGB(255, 206, 110), Enum.Material.Neon, BALL); b.CastShadow = false end
		last = q
	end
end
local function road(root, cf, w, l)         -- grey road with white dashes and pavements
	box(root, "Road", V(w, .4, l), cf, RGB(78, 82, 98), Enum.Material.Concrete)
	for i = 0, math.floor(l / 9) - 1 do box(root, "Dash", V(.7, .44, 4), cf * CF(0, .02, -l / 2 + 5 + i * 9), RGB(238, 238, 242)) end
	for side = -1, 1, 2 do box(root, "Pavement", V(5, .6, l), cf * CF(side * (w / 2 + 2.4), .05, 0), RGB(190, 190, 200), Enum.Material.Concrete) end
end

local function machine(root, models)
	local steel, wall, red = RGB(138, 142, 156), RGB(74, 128, 160), RGB(204, 34, 40)
	-- shelf B: the town's ground
	box(root, "Shelf", V(200, 5, 112), CF(0, -2.5, -16), steel, Enum.Material.DiamondPlate)
	box(root, "ShelfLip", V(200, 9, 2), CF(0, -4.5, EDGE + 1), RGB(190, 192, 202))
	box(root, "Plaza", V(70, .5, 20), CF(0, .15, 30), RGB(206, 196, 190), Enum.Material.Concrete)
	for i = -4, 4 do box(root, "Gap", V(.16, .54, 18.4), CF(i * 7, .15, 29.2), RGB(168, 158, 156)) end
	box(root, "SafetyLine", V(70, .56, 1), CF(0, .15, 38.9), RGB(250, 206, 40))
	road(root, CF(0, .1, -21), 15, 82)
	for i = 0, 3 do local p = box(root, "Price", V(20, 6, .6), CF(-66 + i * 44, -4.4, EDGE + 2.2) * ANG(0, rad(180), 0), RGB(250, 226, 90)); words(p, "B" .. (i + 3) .. "  $1", RGB(180, 24, 30)) end
	-- roof (the shelf above) and the bulb that is their sun
	local roof = box(root, "Roof", V(200, 4, 112), CF(0, TOPY + 2, -16), RGB(84, 96, 130)); roof.CastShadow = false
	local lip = box(root, "RoofLip", V(200, 8, 2), CF(0, TOPY, EDGE + 1), RGB(190, 192, 202)); lip.CastShadow = false
	S.bulb = mover(models.bulb, root); move(S.bulb, CF(0, TOPY, 6) * ANG(rad(180), 0, 0))
	S.bulbGlow = box(root, "BulbGlow", V(9, 9, 9), CF(0, TOPY - 11.4, 6), RGB(255, 236, 170), Enum.Material.Neon, BALL); S.bulbGlow.CastShadow = false
	-- inside walls
	for i = 0, 19 do local w = box(root, "Back", V(10, 330, 2), CF(-95 + i * 10, -50, -72), i % 2 == 0 and wall or RGB(88, 144, 176)); w.CastShadow = false end
	for _, x in { -101, 101 } do local w = box(root, "Side", V(2, 330, 136), CF(x, -50, -4), RGB(196, 60, 44)); w.CastShadow = false end
	-- the other shelves
	local rows = { { 68, 1 }, { -72, 2 }, { -138, 3 } }
	local kinds = { "soda", "chips", "gum", "chips", "soda" }
	for _, q in rows do
		local y, k = q[1], q[2]
		if k > 1 then box(root, "Shelf", V(200, 5, 112), CF(0, y - 2.5, -16), steel, Enum.Material.DiamondPlate); box(root, "ShelfLip", V(200, 9, 2), CF(0, y - 4.5, EDGE + 1), RGB(190, 192, 202)) end
		for i = 1, 5 do snack(root, models, kinds[(i + k) % 5 + 1], -80 + (i - 1) * 40, y + (k == 1 and 1 or 0), 14, i + k) end
	end
	-- the outside of the machine
	local function o(size, cf, c, m) local p = box(root, "Body", size, cf, c or red, m); p.CastShadow = false; return p end
	o(V(14, 372, 146), CF(-108, -74, -4)); o(V(72, 372, 146), CF(138, -74, -4)); o(V(282, 40, 146), CF(17, 132, -4)); o(V(282, 62, 146), CF(17, -230, -4)); o(V(282, 372, 4), CF(17, -74, -76))
	local top = o(V(200, 26, 2), CF(0, 132, 70) * ANG(0, rad(180), 0), RGB(250, 226, 90)); words(top, "YUM YUM SNACKS", RGB(190, 24, 32))
	o(V(130, 34, 3), CF(0, -226, 70), RGB(30, 30, 40)); o(V(44, 60, 3), CF(138, 60, 70), RGB(36, 38, 50))
	for i = 0, 8 do local b = o(V(10, 10, 3), CF(124 + (i % 3) * 14, 78 - (i // 3) * 15, 72) * ANG(0, rad(180), 0), RGB(232, 236, 244)); words(b, tostring(i + 1), INK) end
	o(V(30, 46, 4), CF(138, -6, 71), RGB(176, 186, 206)); o(V(3.4, 18, 2), CF(138, 0, 73.4), RGB(10, 10, 14))
	-- the glass
	local g = box(root, "Glass", V(200, 300, 1), CF(0, -50, GLASSZ), RGB(200, 226, 246), Enum.Material.Glass); g.Transparency, g.CastShadow = .9, false
	for i = -1, 1, 2 do local s = box(root, "Shine", V(5, 90, .4), CF(i * 40, 26, GLASSZ + 1) * ANG(0, 0, rad(-24)), RGB(255, 255, 255)); s.Transparency, s.CastShadow = .86, false end
	-- the town
	put(root, models, "cafe", CF(-20.5, 0, -1) * ANG(0, rad(-90), 0)); put(root, models, "glass", CF(-19.5, 0, -21)); repaint(put(root, models, "red", CF(-18.7, 0, -44) * ANG(0, rad(180), 0)), RGB(58, 116, 176))
	put(root, models, "red", CF(18.7, 0, -4)); put(root, models, "tower", CF(21.4, 0, -29)); repaint(put(root, models, "cafe", CF(20.5, 0, -52) * ANG(0, rad(90), 0)), RGB(238, 150, 176))
	repaint(put(root, models, "glass", CF(0, 0, -61)), RGB(250, 176, 84))
	for i = 0, 2 do for side = -1, 1, 2 do put(root, models, "streetlamp", CF(side * 10.4, 0, 13 - i * 25) * ANG(0, side > 0 and 0 or rad(180), 0)); planter(root, CF(side * 11, .3, 4 - i * 25)) end end
	for i = 0, 2 do lights(root, CF(0, 15 + i, -8 - i * 16)) end
	-- chips on one side, gum on the other, in their coils
	for _, z in { 0, -36 } do snack(root, models, "chips", -58, 0, z, 2); snack(root, models, "gum", 58, 0, z, 1) end
	snack(root, models, "soda", -88, 0, -10, 0); snack(root, models, "soda", 88, 0, -10, 1); snack(root, models, "soda", 88, 0, -44, 3); snack(root, models, "soda", -88, 0, -44, 2)
	S.coils = { coil(root, -58, 21, -60, 34, 21), coil(root, 58, 21, -60, 34, 21) }
end

-- the giant girl's room. From inside the machine it looks like a painting.
local function outside(root)
	local function far(size, cf, c) return glow(box(root, "Far", size, cf, c), c) end
	far(V(1900, 1300, 6), CF(0, 330, 900), RGB(104, 176, 232)); far(V(6, 1300, 1500), CF(-900, 330, 160), RGB(120, 186, 236)); far(V(6, 1300, 1500), CF(900, 330, 160), RGB(120, 186, 236)); far(V(1900, 1300, 6), CF(0, 330, -150), RGB(236, 172, 200))
	far(V(1900, 6, 1500), CF(0, 960, 160), RGB(232, 238, 248))
	local f = box(root, "RoomFloor", V(1900, 6, 1500), CF(0, -273, 160), RGB(142, 100, 74), Enum.Material.WoodPlanks); f.CastShadow = false
	for i = 1, 16 do
		local x, y = ((i * 397) % 1500) - 750, 30 + (i * 211) % 480
		for k = -1, 1 do local c = round(box(root, "Cloud", V(k == 0 and 130 or 86, k == 0 and 60 or 40, 6), CF(x + k * 52, y + (k == 0 and 8 or 0), 892), RGB(236, 244, 255), Enum.Material.Neon)); c.CastShadow = false end
	end
end

-- the eye that fills the sky
local function eyeball(root)
	S.eye = { parts = {}, on = true }
	local function e(name, size, x, y, z, c, sphere) local p = box(root, name, size, CF(), c); if sphere then round(p) end; p.CastShadow = false; table.insert(S.eye.parts, { p, CF(x, y, z), size }); return p end
	local skin = RGB(236, 190, 152)
	e("Skin", V(260, 260, 4), 0, 0, 14, skin)
	e("White", V(62, 46, 9), 0, 0, 10, RGB(240, 242, 246), true); e("Iris", V(30, 30, 9), 0, 0, 7.6, RGB(62, 134, 84), true); e("Pupil", V(16, 16, 9), 0, 0, 5.6, RGB(12, 12, 16), true); e("Shine", V(5.6, 5.6, 9), -5, 6, 4, RGB(255, 255, 255), true)
	e("Lashes", V(67, 49, 9), 0, 2.6, 11.6, INK, true)
	e("LidTop", V(64, 1, 10), 0, 25, 3, RGB(226, 176, 138), true); e("Lash", V(60, 3, 8), 0, 22, 1, INK, true)
	e("Brow", V(58, 8, 6), 0, 40, 9, RGB(196, 150, 84), true)
end
local function setEye(at, blink)                -- blink 0 = open, 1 = shut
	if not at and not S.eye.on then return end
	S.eye.on = at ~= nil
	for _, q in S.eye.parts do
		local p, cf = q[1], q[2]
		if at then
			local n = p.Name
			if n == "LidTop" then cf = blink > .03 and CF(0, 24 - blink * 25, 3) or CF(0, -4000, 0); p.Size = V(20 + 46 * math.min(1, blink * 2.5), math.max(.1, blink * 51), 10) elseif n == "Lash" then cf = blink > .1 and CF(0, 23 - blink * 40, .4) or CF(0, -4000, 0) end
			p.CFrame = at * cf
		else p.CFrame = CF(0, -9000, 0) end
	end
end

local function board(root, w, h, text)          -- his sign
	local b = { list = {} }
	local p = box(root, "SignBack", V(w, h, .3), CF(), RGB(240, 236, 222)); local t = words(p, text, RGB(196, 26, 32), .88, .74)
	table.insert(b.list, { p, CF() }); b.text = t
	for _, q in { { w + .5, .34, 0, h / 2 }, { w + .5, .34, 0, -h / 2 }, { .34, h, w / 2, 0 }, { .34, h, -w / 2, 0 } } do table.insert(b.list, { box(root, "SignFrame", V(q[1], q[2], .44), CF(), RGB(150, 84, 44), Enum.Material.Wood), CF(q[3], q[4], 0) }) end
	return b
end

local function indoors(root)                     -- dad's living room
	local c = CF(ROOM)
	box(root, "Floor", V(40, 1, 30), c * CF(0, -.5, 0), RGB(196, 158, 118), Enum.Material.WoodPlanks)
	for i = 0, 9 do for _, q in { { -1, 3.2 }, { 13, 8 } } do box(root, "Wall", V(4, q[2] + (q[1] < 0 and 2 or 0), 1), c * CF(-18 + i * 4, q[1] < 0 and 1.4 or 14.5, 9), i % 2 == 0 and RGB(196, 214, 206) or RGB(208, 224, 216)) end end
	for _, x in { -13, 13 } do box(root, "Wall", V(14, 9, 1), c * CF(x, 7, 9), RGB(202, 220, 212)) end
	glow(box(root, "View", V(40, 20, 1), c * CF(0, 7, 14), RGB(104, 176, 232)), RGB(104, 176, 232))
	for _, q in { { -3.4, 8.6 }, { 0, 9.4 }, { 3, 8.6 } } do round(box(root, "Cloud", V(5, 2.6, .5), c * CF(q[1], q[2], 13), RGB(240, 246, 255), Enum.Material.Neon)) end
	for _, q in { { V(13, .6, 1.4), 0, 3 }, { V(13, .6, 1.4), 0, 11 }, { V(.6, 8, 1.4), -6.2, 7 }, { V(.6, 8, 1.4), 6.2, 7 }, { V(.4, 8, 1), 0, 7 } } do box(root, "Frame", q[1], c * CF(q[2], q[3], 8.6), RGB(232, 236, 246)) end
	box(root, "Rod", V(17, .4, .4), c * CF(0, 11.8, 7.6), RGB(90, 50, 30), Enum.Material.Wood)
	S.curtains = {}
	for side = -1, 1, 2 do for k = 0, 5 do table.insert(S.curtains, { box(root, "Curtain", V(1.15, 9.6, .7), CF(), k % 2 == 0 and RGB(240, 120, 90) or RGB(222, 100, 74), Enum.Material.SmoothPlastic), side, k }) end end
	box(root, "Rug", V(12, .2, 8), c * CF(0, .1, 0), RGB(36, 112, 166), Enum.Material.SmoothPlastic)
end

local function windowsill(root, models)          -- the end: outside at last
	local c = CF(SILL)
	local paint = RGB(214, 220, 234)
	box(root, "Sill", V(170, 6, 46), c * CF(0, -3, 0), paint, Enum.Material.SmoothPlastic); box(root, "Grass", V(164, .5, 26), c * CF(0, .2, -7), RGB(72, 140, 62), Enum.Material.Grass); box(root, "Street", V(164, .6, 13), c * CF(0, .1, 13), RGB(78, 82, 98), Enum.Material.Concrete)
	for i, n in { "glass", "red", "cafe", "streetlamp", "cafe", "glass", "tower" } do
		local yaw = ({ red = 90, cafe = 180 })[n] or 0
		local m = put(root, models, n, c * CF(n == "streetlamp" and 9 or -75 + (i - 1) * 25, 0, n == "streetlamp" and 3 or -9) * ANG(0, rad(yaw), 0))
		if i == 5 then repaint(m, RGB(238, 150, 176)) elseif i == 6 then repaint(m, RGB(250, 176, 84)) end
	end
	S.skyPanel = glow(box(root, "HerSky", V(1400, 1000, 4), c * CF(0, 160, -420), RGB(96, 164, 236)), RGB(96, 164, 236))
	S.stars, S.puffs, S.frame = {}, {}, {}
	for i = 1, 70 do S.stars[i] = box(root, "Star", V(2.2, 2.2, 1), c * CF(((i * 397) % 900) - 450, 10 + (i * 211) % 430, -4000), RGB(255, 250, 220), Enum.Material.Neon); S.stars[i].CastShadow = false end
	local sun = box(root, "RealSun", V(70, 70, 10), c * CF(96, 190, -400), RGB(255, 226, 120), Enum.Material.Neon); round(sun); sun.CastShadow = false; S.sun = sun
	for i = 1, 9 do for k = -1, 1 do local q = round(box(root, "Cloud", V(k == 0 and 70 or 46, k == 0 and 28 or 20, 5), c * CF(((i * 263) % 700) - 350 + k * 26, 40 + (i * 97) % 200, -408), RGB(240, 246, 255), Enum.Material.Neon)); q.CastShadow = false; table.insert(S.puffs, q) end end
	for _, q in { { V(10, 260, 10), -92, 130 }, { V(10, 260, 10), 92, 130 }, { V(194, 10, 10), 0, 176 }, { V(6, 176, 6), 0, 90 }, { V(184, 6, 6), 0, 92 } } do local p = box(root, "WindowFrame", q[1], c * CF(q[2], q[3], -30), paint); p.CastShadow = false; table.insert(S.frame, p) end
	for side = -1, 1, 2 do local w = box(root, "Wall", V(300, 600, 6), c * CF(side * 246, 60, -28), RGB(236, 172, 200)); w.CastShadow = false; for k = 0, 4 do box(root, "Drape", V(9, 200, 7), c * CF(side * (100 + k * 9), 90, -20 - (k % 2) * 3), RGB(250, 226, 120)).CastShadow = false end end
	local w = box(root, "Wall", V(200, 300, 6), c * CF(0, -156, -28), RGB(236, 172, 200)); w.CastShadow = false
	S.skyEyes = {}
	for _, x in { -62, 62 } do for k, q in { { 62, 100, RGB(255, 250, 226) }, { 28, 46, INK } } do local e = round(box(root, "SkyEye", V(q[1], q[2], 4), CF(), q[3], k == 1 and Enum.Material.Neon or nil)); e.CastShadow = false; table.insert(S.skyEyes, { e, x, q[1], q[2], k * 4 }) end end
end

function S.build(parent, actors, models)
	local root = Instance.new("Folder"); root.Name = "Stage"
	machine(root, models); outside(root); eyeball(root); indoors(root); windowsill(root, models)
	local function new(name) return actor(actors[name]:Clone(), root) end
	S.kid, S.mayor, S.teacher, S.dad, S.girl, S.young, S.crowd = new("Kid"), new("Mayor"), new("Teacher"), new("Dad"), new("Girl"), new("YoungMayor"), {}
	for i, n in CROWD do S.crowd[i] = new(n) end
	S.everyone = { S.kid, S.mayor, S.teacher, S.dad, S.girl, S.young }; for _, a in S.crowd do table.insert(S.everyone, a) end
	S.sign, S.oldSign = board(root, 7.8, 4, "HELLO?"), board(root, 7, 4, "HELLO?")
	S.oldSign.list[1][1].Color = RGB(214, 196, 156)
	-- writing on the foggy glass
	S.fog = round(box(root, "Fog", V(50, 42, 1), CF(), RGB(236, 244, 252))); S.fog.Transparency, S.fog.CastShadow = .3, false
	S.write = box(root, "Writing", V(33, 26, .4), CF(), WHITE); S.write.Transparency, S.write.CastShadow = 1, false
	S.writing = words(S.write, "HI.", RGB(20, 44, 104), .96, .9)
	S.arm = { box(root, "Finger", V(8, 22, 8), CF(), PALE), box(root, "Hand", V(24, 44, 24), CF(), PALE), box(root, "Sleeve", V(26, 60, 26), CF(), RGB(110, 170, 200)) }
	S.desk, S.popcorn, S.piggy = mover(models.desk, root), mover(models.popcorn, root), mover(models.piggy, root)
	S.coins, S.kernels, S.fallers = {}, {}, {}
	for i = 1, 26 do S.coins[i] = mover(models.coin, root) end
	for i = 1, 14 do S.kernels[i] = box(root, "Kernel", V(.24, .24, .24), CF(), RGB(252, 240, 196), nil, BALL) end
	for _, n in { "cafe", "red", "cafe", "glass", "cafe", "tower", "cafe" } do table.insert(S.fallers, mover(models[n], root)) end
	-- the drop
	for i = -5, 5 do local w = box(root, "Chute", V(12, 420, 2), CF(CHUTE) * CF(i * 12, 0, -46), i % 2 == 0 and RGB(74, 128, 160) or RGB(88, 144, 176)); w.CastShadow = false end
	S.rungs = {}
	for i = 1, 7 do S.rungs[i] = box(root, "Rung", V(130, 5, 4), CF(), RGB(190, 192, 202)); S.rungs[i].CastShadow = false end
	S.den = box(root, "Rug", V(330, 3, 240), CF(DEN) * CF(0, -1, 0), RGB(222, 92, 130), Enum.Material.SmoothPlastic); S.den.CastShadow = false
	S.motes = {}
	for i = 1, 60 do local d = i % 8 == 0 and .12 or .06; S.motes[i] = box(root, "Mote", V(d, d, d), CF(), RGB(240, 244, 255), Enum.Material.Neon, BALL); S.motes[i].CastShadow = false end
	root.Parent = parent
	return root
end

-- ---------------------------------------------------------------- the shots: line, how far into the line it starts, picture
AWAY = V(0, -6000, 0)
local NOWHERE = CF(AWAY)
local A                                          -- what this moment looks like; the shots fill it in
local function who(x, z, yaw, face, more)
	local p = { at = V(x, 0, z), yaw = yaw, face = face }
	for k, v in more or {} do p[k] = v end
	return p
end
local function idle(i, t, x, z, yaw, face, more)      -- standing, never quite still
	local p = who(x, z, yaw + 4 * sin(t * 1.1 + i), face, { up = math.abs(sin(t * 2.2 + i)) * .03, head = { 3, 7 * sin(t * 1.4 + i * 2), 0 }, la = { 5 * sin(t * 2 + i), 0, 4 }, ra = { -5 * sin(t * 2 + i), 0, 4 } })
	for k, v in more or {} do p[k] = v end
	return p
end
local function walk(p, t, speed, size)            -- adds a walk to a pose
	local s = sin(t * speed)
	p.ll, p.rl, p.up = { s * size, 0, 0 }, { -s * size, 0, 0 }, (p.up or 0) + math.abs(s) * .15
	p.la, p.ra = p.la or { -s * size * .9, 0, 4 }, p.ra or { s * size * .9, 0, 4 }
	return p
end
local function crowdAt(t, spots, yaw, faces, more)
	for i, q in spots do A.crowd[i] = idle(i, t, q[1], q[2], type(yaw) == "function" and yaw(q[1], q[2]) or yaw, faces[(i - 1) % #faces + 1], type(more) == "function" and more(i) or more) end
end
local function facing(tx, tz) return function(x, z) return math.deg(math.atan2(-(tx - x), -(tz - z))) end end
local ANGRY, SCARED, BORED = { "angry", "grumpy", "angry", "frown" }, { "scared", "oh", "scared", "worried" }, { "flat", "annoyed", "stare", "flat" }
local UPSET = { { -4, 24 }, { 4, 24.4 }, { -7.6, 22 }, { 7.8, 22.4 }, { -1.6, 21 }, { 2.2, 20.4 }, { -5.4, 18.6 }, { 5.8, 18.4 }, { -9.6, 18.6 }, { 9.8, 18.8 } }
local function held(p, up) return CF(p.at) * CF(0, 8.6 + (up or 0) + (p.up or 0), 0) * ANG(0, rad(p.yaw or 0), 0) * CF(0, 0, -.7) end
local HOLD = { ra = { 172, 0, -8 }, la = { 172, 0, -8 } }

local SHOTS = {
	-- 1  the whole machine, then in toward the town
	{ 1, 0, function(t, u)
		crowdAt(t, UPSET, 180, { "smile", "flat" })
		A.girl = nil
		local e = ease(u, 0, 1)      -- starts close with a wide lens: far away, Studio leaves things out
		A.cam(V(mix(40, 20, e), mix(-6, 14, e), mix(410, 250, e)), V(mix(18, 4, e), mix(-58, 14, e), 0), mix(67, 50, e))
		A.focus = mix(390, 240, e)
	end },
	-- 2  they push him to the edge
	{ 2, 0, function(t, u)
		local s, z = sin(t * 11), mix(33, 36.6, u)
		A.kid = who(0, z, 6, "scared", { lean = { 15 + 3 * s, 0, 0 }, head = { -4 + 5 * s, 20, 0 }, la = { 72 + 9 * s, 0, 6 }, ra = { 64 - 9 * s, 0, 8 }, ll = { -20 + 16 * s, 0, 0 }, rl = { 18 - 16 * s, 0, 0 } })
		A.crowd[1] = who(.5, z - 3.6, 180, "angry", { lean = { -14, 0, 0 }, la = { 84 + 6 * s, 0, 2 }, ra = { 88 - 6 * s, 0, 2 }, ll = { 24 * s, 0, 0 }, rl = { -24 * s, 0, 0 } })
		A.crowd[2] = who(-2, z - 7.4, 176, "grumpy", { la = { 80, 0, 0 }, ra = { 76, 0, 0 } }); A.crowd[3] = who(3, z - 7, 186, "angry", { ra = { 150 + 10 * s, 0, 0 } }); A.crowd[4] = who(.6, z - 10.6, 180, "angry", { la = { 150 - 10 * s, 0, 0 } })
		A.cam(V(mix(-13, -11.4, u), 5.6, z + 1.6), V(0, 3.6, z - 1.2))
	end },
	-- 3  over the drop, looking at him
	{ 3, 0, function(t, u)
		local s = sin(t * 10)
		A.kid = who(0, 38, 180, mouth(t), { la = { 34 + 14 * s, 0, 40 }, ra = { 80 * pop(t, A.t0 + .7, A.t0 + 1), 0, 20 }, head = { 6, 8 * s, 0 } })
		crowdAt(t, { { -3, 34 }, { 3, 34 }, { -5.8, 32.6 }, { 5.8, 32.6 }, { 0, 31.4 }, { -8.6, 31 }, { 8.6, 31 }, { -3.4, 29 }, { 3.4, 29 } }, 180, ANGRY)
		A.mayor = idle(3, t, 0, 27.6, 180, "angry", { up = 1.8 })
		A.cam(V(mix(1.6, .4, u), mix(9.4, 7.6, u), mix(58, 51, u)), V(0, 4.4, 37))
	end },
	-- 4  him, then the chips and the gum
	{ 4, 0, function(t, u)
		local g = pop(t, A.t0 + .3, A.t0 + .6)
		A.kid = who(0, 12, 180, mouth(t), { ra = { 92 * g + 6 * sin(t * 6), 0, -18 }, la = { 8, 0, 6 }, head = { 3, 8 * sin(t * 2), 4 * g } })
		A.crowd[1] = walk(who(mix(-9, 9, u), -9, -90, "flat"), t, 8, 30); A.crowd[2] = idle(2, t, 6.4, -1, 150, "smile"); A.crowd[3] = idle(3, t, 8.4, -2, 220, "flat")
		A.cam(V(mix(-1.6, -.4, u), 4.8, mix(24.6, 22.6, u)), V(.2, 4.3, 12))
	end },
	{ 4, .42, function(t, u)
		A.kid = who(0, 26, 180, mouth(t), { la = { 0, 0, 90 * pop(t, A.t0 + .5, A.t0 + .8) }, ra = { 0, 0, 90 * pop(t, A.t0 + 1.1, A.t0 + 1.4) }, head = { 0, mix(-20, 20, u), 0 } })
		A.crowd[1] = walk(who(mix(-10, 4, u), 10, -90, "flat"), t, 8, 30); A.crowd[2] = idle(2, t, 12, 18, 140, "smile")
		A.cam(V(mix(2, 0, u), mix(6, 17, ease(u, 0, .7)), mix(66, 292, ease(u, 0, .7))), V(0, mix(5, 14, ease(u, 0, .7)), 0)); A.focus = mix(50, 280, ease(u, 0, .7))
	end },
	-- 5  the bulb
	{ 5, 0, function(t, u)
		A.kid = who(1.2, 27, 200, "oh", { head = { 34, 0, 0 }, ra = { 140, 0, 6 } })
		A.crowd[1] = idle(1, t, -2.8, 24, 170, "flat", { head = { 30, 0, 0 } })
		A.flick = t > A.t0 + (A.t1 - A.t0) * .62 and (sin(t * 60) > .1 and 1 or .25) or 1
		A.cam(V(mix(1, .4, u), 1.6, mix(38, 36, u)), V(0, mix(24, 27, u), 6), 62)
	end },
	-- 6  the glass sky
	{ 6, 0, function(t, u)
		A.kid = who(0, 34, 180, "flat", { head = { mix(6, 22, ease(u, 0, .6)), 10 * sin(t), 0 }, ra = { 6, 0, 5 } })
		A.cam(V(mix(3, 0, u), mix(4, 5.4, u), mix(11, 14, u)), V(0, mix(12, 15, u), 64), 58); A.focus = 24
	end },
	-- 7  everybody knows
	{ 7, 0, function(t, u)
		local g = pop(t, A.t0 + .6, A.t0 + .85)
		crowdAt(t, { { -2.6, 15 }, { 2.6, 15.4 }, { -6, 12 }, { 6, 12.4 }, { 0, 10.6 }, { -9, 9 }, { 9, 9.6 }, { -3.4, 6.4 }, { 3.6, 6.6 } }, 180, BORED, function(i) return i <= 3 and { la = { 30, 0, 44 * g }, ra = { 30, 0, 44 * g }, head = { 0, 14 * sin(t * 7 + i), 5 }, face = i == 1 and mouth(t) or (i == 2 and mouth(t + .3)) or "annoyed" } or { head = { 0, 12 * sin(t * 6 + i), 0 } } end)
		A.cam(V(mix(-1.2, .8, u), 5.6, mix(33, 31, u)), V(0, 4.2, 13))
	end },
	-- 8  just a painting
	{ 8, 0, function(t, u)
		local s = sin(t * 5)
		A.mayor = who(3.4, 34.5, 200, mouth(t), { up = 1.8, ra = { 20, 0, 118 + 10 * s }, la = { 40 + 10 * s, 0, 4 }, head = { 4, -10, 0 } })
		A.box = CF(3.4, .9, 34.5)
		crowdAt(t, { { -5.4, 29.4 }, { -3.4, 27 }, { 7.4, 29 }, { -8, 26.4 } }, facing(3, 40), BORED)
		A.cam(V(mix(-3.4, -2, u), 5, mix(17, 18.4, u)), V(1.2, 7.4, 38), 50); A.focus = 18
	end },
	-- 9  the painting blinks
	{ 9, 0, function(t, u)
		A.girl = { at = V(-22, 0, 330), face = u > .74 and u < .9 and "blink" or "smile" }
		A.kid = who(3.4, 33, 180, "scared", { head = { 14, 0, 0 }, la = { 20 * pop(u, .76, .84), 0, 40 * pop(u, .76, .84) }, ra = { 20 * pop(u, .76, .84), 0, 40 * pop(u, .76, .84) }, up = .3 * math.max(0, sin(math.clamp((u - .76) / .1, 0, 1) * math.pi)) })
		A.cam(V(1.4, 4.6, mix(14, 18, ease(u, 0, 1))), V(-1, mix(11, 12, u), 64), mix(54, 44, ease(u, .1, .8))); A.focus = 200
	end },
	-- 10  detention
	{ 10, 0, function(t, u)
		local g = pop(t, A.t0 + 1.3, A.t0 + 1.55)
		A.desk = CF(-1.6, 0, 12) * ANG(0, rad(180), 0)
		A.kid = who(-1.6, 11, 180, u < .45 and mouth(t) or "frown", { up = -.6, ll = { 88, 0, 4 }, rl = { 88, 0, 4 }, la = { 60, 0, 0 }, ra = { u < .45 and 150 or 60, 0, 0 }, head = { u < .45 and 0 or -12, -24, 0 } })
		A.teacher = who(2.6, 10.6, 128, u > .5 and mouth(t) or "annoyed", { ra = { 96 * g, 0, 0 }, la = { 20, 0, 30 }, lean = { -8 * g, 0, 0 } })
		A.cam(V(mix(-1, .4, u), 5.4, mix(29.6, 27, u)), V(.4, 3.5, 11))
	end },
	-- 11  curtains
	{ 11, 0, function(t, u)
		A.shut = ease(t, A.t0 + 1.35, A.t0 + 1.9)
		A.kid = who(-2.2, 0, 176, u < .5 and mouth(t) or "frown", { ra = { u < .5 and 118 or 10, 0, 0 }, head = { 8, -14, 0 } }); A.kid.at += ROOM; A.kid.yaw = 200
		A.dad = who(mix(2.6, 1, ease(u, .3, .6)), 4.4, u < .5 and 60 or 180, u < .5 and "flat" or "annoyed", { la = { u > .45 and 96 or 10, 0, mix(70, 4, A.shut) }, ra = { u > .45 and 96 or 10, 0, mix(70, 4, A.shut) } }); A.dad.at += ROOM
		A.cam(ROOM + V(mix(-.6, .4, u), 6.4, mix(-13.4, -11.6, u)), ROOM + V(0, 5.6, 8), 50); A.indoors = true
	end },
	-- 12  making the sign
	{ 12, 0, function(t, u)
		local s = sin(t * 13)
		A.kid = who(0, 21.6, 180, "smile", { up = -1.1, lean = { -34, 0, 0 }, ra = { 66 + 9 * s, 0, 14 * s }, la = { 46, 0, 12 }, ll = { -58, 0, 6 }, rl = { -58, 0, 6 }, head = { -8, 6 * s, 0 } })
		A.sign, A.signText = CF(0, .6, 26.4) * ANG(rad(90), 0, 0) * ANG(0, 0, rad(180)), math.floor(mix(0, 6.9, ease(u, .1, .85)))
		A.crowd[1] = idle(1, t, -9, 14, 120, "annoyed"); A.crowd[2] = idle(2, t, -10.4, 17, 100, "stare")
		A.cam(V(mix(3.4, 1.4, u), mix(16.6, 18.4, u), mix(41, 39.4, u)), V(0, .6, 24.6))
	end },
	-- 13  HELLO?
	{ 13, 0, function(t, u)
		local g = pop(t, A.t0, A.t0 + .28)
		A.kid = who(0, 34, 180, "joy", HOLD); A.sign = held(A.kid, mix(-4, 0, g))
		A.cam(V(mix(1.4, 0, u), 7, mix(56, 53.4, u)), V(0, 6.3, 34))
	end },
	-- 14  up to the glass
	{ 14, 0, function(t, u)
		A.kid = who(0, 37, 180, "smile", { ra = HOLD.ra, la = HOLD.la, up = .12 * math.abs(sin(t * 6)), head = { 20, 0, 0 } }); A.sign = held(A.kid)
		A.cam(V(0, mix(5, 7.6, u), mix(24, 6, ease(u, 0, 1))), V(0, mix(7, 14, u), 64), 52); A.focus = 24
	end },
	-- 15  a whole week
	{ 15, 0, function(t, u)
		local day = math.floor(u * 6)
		local f = u * 6 % 1
		A.flick = f < .5 and 1 or .2; A.tint = f < .5 and { RGB(255, 248, 232), 0, 0 } or { RGB(120, 140, 210), -.1, -.12 }
		local p = ({ { 0, HOLD, "smile" }, { 0, HOLD, "flat" }, { 0, { ra = { 150, 0, 0 }, la = { 150, 0, 0 } }, "annoyed" } })[day + 1] or { -1.5, { ra = { 120, 0, 10 }, la = { 120, 0, 10 }, ll = { 88, 0, 6 }, rl = { 88, 0, 6 }, head = { -14, 0, 14 } }, "sleep" }
		A.kid = who(0, 34, 180, p[3], p[2]); A.kid.up = p[1]
		A.sign = day < 3 and held(A.kid, day == 2 and -.6 or 0) or CF(3.2, .5, 38) * ANG(rad(80), rad(180), rad(10))
		if day % 2 == 1 then A.crowd[1] = idle(1, t, 5.4, 28, 150, "annoyed") end
		if day >= 4 then A.crowd[2] = idle(2, t, -5.8, 27, 200, "stare") end
		A.cam(V(1.4, 6.6, mix(56, 55, u)), V(0, 5.6, 34))
	end },
	-- 16  the finger
	{ 16, 0, function(t, u)
		A.kid = who(0, 33, 180, "scared", { la = { 0, 0, 34 }, ra = { 0, 0, 34 }, head = { 20, 0, 0 }, lean = { 8 * pop(u, .3, .45), 0, 0 } })
		A.sign = CF(4.6, .5, 32) * ANG(rad(88), 0, .5)
		A.fog, A.text, A.shown = V(0, 26, GLASSZ - 1.4), "HI.", 0
		A.arm = CF(mix(40, 14, ease(u, .1, .6)) + sin(t * 3) * .6, mix(-46, 24, ease(u, .1, .6)), GLASSZ + 8)
		A.cam(V(1.6, 5, mix(6, 9, u)), V(0, mix(15, 18, u), 64), 58); A.focus = 26
	end },
	-- 17  HI.
	{ 17, 0, function(t, u)
		A.kid = who(0, 33, 180, "joy", { la = { 160, 0, 20 }, ra = { 160, 0, 20 }, up = math.abs(sin(t * 9)) * 1.1 })
		A.fog, A.text, A.shown = V(0, 26, GLASSZ - 1.4), "HI.", math.floor(mix(0, 3.9, ease(u, .1, .7)))
		A.arm = CF(mix(14, -17, ease(u, .1, .7)), 19 + sin(t * 16) * 3, GLASSZ + 8)
		A.cam(V(0, 5.6, mix(4, 9, u)), V(0, 20, 64), 58); A.focus = 40
	end },
	-- 18  he runs to tell everybody
	{ 18, 0, function(t, u)
		local s = sin(t * 13)
		local z = mix(12, -8, u)
		A.kid = who(0, z, 0, "yell", { la = { 168 + 10 * s, 0, 20 }, ra = { 168 - 10 * s, 0, 20 }, ll = { s * 58, 0, 0 }, rl = { -s * 58, 0, 0 }, up = math.abs(s) * .5, lean = { -12, 0, 0 } })
		for i = 1, 6 do A.crowd[i] = idle(i, t, (i % 2 == 0 and 1 or -1) * (6 + i % 3), z + 9 - i * 5, i % 2 == 0 and 60 or -60, "oh", { head = { 0, 0, 0 } }) end
		A.cam(V(mix(-1.6, 1.6, u), 4.4, z - 13), V(0, 4.2, z))
	end },
	-- 19  the word is gone
	{ 19, 0, function(t, u)
		A.kid = who(-1, 35, mix(180, 330, pop(u, .5, .62)), "worried", { ra = { u < .5 and 150 or 40, 0, 20 }, la = { 40, 0, 30 } })
		crowdAt(t, { { -4.6, 27 }, { 1.6, 26 }, { 5.6, 27.4 }, { -1.6, 23.6 }, { -8, 25 }, { 9, 25 }, { 4, 22.6 } }, 180, BORED, { head = { 14, 0, 0 } })
		A.cam(V(1, 7.4, mix(6, 9, u)), V(0, 12, 60), 56); A.focus = 26
	end },
	-- 20 21  the mayor
	{ 20, 0, function(t, u)
		local s = sin(t * 26)
		A.mayor = who(0, 24, 180, u > .45 and "yell" or "angry", { la = { 30, 0, 26 + 4 * s }, ra = { 30, 0, 26 - 4 * s }, head = { 4, 3 * s, 0 }, up = u > .45 and math.abs(s) * .1 or 0 })
		crowdAt(t, { { -5, 19 }, { 5, 19.4 }, { -8.6, 16 }, { 8.6, 16.4 }, { 0, 14 } }, 180, ANGRY)
		A.tint = { RGB(255, 226, 214), .1, 0 }
		A.cam(V(mix(.8, 0, u), mix(4.6, 5, u), mix(36, 31.4, ease(u, 0, .7))), V(0, 5, 24))
	end },
	{ 21, 0, function(t, u)          -- ...and she waves right behind him
		local g = pop(t, A.t0 + .1, A.t0 + .4)
		A.girl = { at = V(-34, 0, 330), face = "smile", wave = 150 + 14 * sin(t * 9) }
		A.mayor = who(2.6, 33, 0, u < .7 and mouth(t) or "angry", { up = 1.8, ra = { 120 * g + 8 * sin(t * 12), 0, 24 }, la = { 20, 0, 24 }, head = { -4, 0, 0 } }); A.box = CF(2.6, .9, 33)
		A.kid = who(-3.6, 34, 160, "oh", { ra = { 104, 0, -10 } })
		A.cam(V(mix(.6, 0, u), 5.2, mix(16, 17.6, u)), V(-.6, 8.6, 40), 54); A.focus = 16
	end },
	-- 22  marched to the edge
	{ 22, 0, function(t, u)
		local z = mix(12, 27, u)
		A.kid = walk(who(0, z, 180, "worried", { la = { 100, 0, 60 }, ra = { 100, 0, 60 }, lean = { 8, 0, 0 } }), t, 10, 26)
		for i, q in { { -2.8, -.4 }, { 2.8, -.4 }, { -1.2, -4 }, { 1.6, -4.4 }, { -4.6, -5 }, { 4.8, -5.2 }, { 0, -8 }, { -3.4, -9 }, { 3.6, -9 } } do A.crowd[i] = walk(who(q[1], z + q[2], 180, ANGRY[i % 4 + 1], i <= 2 and { la = { 80, 0, 0 }, ra = { 80, 0, 0 } } or (i % 2 == 0 and { ra = { 160, 0, 6 } } or nil)), t + i * .3, 10, 34) end
		A.cam(V(mix(-6, -4, u), mix(9, 7.4, u), z + 17), V(0, 3.4, z - 1))
	end },
	-- 23  popcorn
	{ 23, 0, function(t, u)
		crowdAt(t, UPSET, 180, ANGRY); A.kid = idle(2, t, 0, 37, 0, "worried")
		A.cam(V(mix(-8, 4, u), 13, mix(50, 53, u)), V(0, 3.4, 26))
	end },
	{ 23, .44, function(t, u)
		local bite = .5 + .5 * sin(t * 9)
		A.crowd[2] = who(0, 22, 180, bite > .5 and "talk" or "happy", { la = { 78, 0, -26 }, ra = { 90 + 50 * bite, 0, -30 }, head = { 2, 10, 0 } })
		A.crowd[1] = idle(1, t, -4.4, 20, 190, "angry"); A.crowd[3] = idle(3, t, 4.4, 20.4, 170, "stare", { head = { 0, 28, 0 } }); A.crowd[4] = idle(4, t, -1.6, 17, 180, "grumpy")
		A.popcorn = CF(.85, 2.3, 23.75); A.crunch = V(-.4, 4.6, 23)
		A.cam(V(mix(.9, .4, u), 4.8, mix(32, 30.4, u)), V(0, 4.2, 22))
	end },
	-- 24  any last words
	{ 24, 0, function(t, u)
		A.mayor = who(3, 36.4, 40, mouth(t), { up = 1.8, ra = { 30 + 10 * sin(t * 5), 0, 20 }, la = { 90 * pop(t, A.t0 + .2, A.t0 + .5), 0, 6 }, head = { -4, 0, 0 } }); A.box = CF(3, .9, 36.4)
		A.kid = idle(2, t, -2.4, 33.6, 230, "annoyed"); A.crowd[1] = who(-5.2, 31.4, 222, "angry", { la = { 80, 0, 0 }, ra = { 80, 0, 0 } })
		A.cam(V(mix(-6.4, -5.2, u), 5.4, mix(22, 23.4, u)), V(.8, 5.2, 36), 48)
	end },
	-- 25  look behind you
	{ 25, 0, function(t, u)
		local g = pop(t, A.t0 + 1, A.t0 + 1.25)
		A.kid = who(0, 32, 180, u < .85 and mouth(t) or "smile", { ra = { 108 * g, 0, 8 }, la = { 6, 0, 6 }, head = { 6, 0, 6 * g } })
		crowdAt(t, { { -3.6, 28 }, { 3.6, 28 }, { -7, 25.6 }, { 7, 25.8 }, { 0, 24 } }, 180, ANGRY)
		A.tint = { RGB(255, 255, 255):Lerp(RGB(150, 160, 210), ease(u, .6, 1)), 0, -.1 * ease(u, .6, 1) }
		A.cam(V(mix(-1, 0, u), 5, mix(43, 40.6, u)), V(0, 4.6, 32))
	end },
	-- 26  one giant EYE
	{ 26, 0, function(t, u)
		A.eye, A.blink = V(0, mix(28, 33, ease(u, 0, .4)), GLASSZ + 3), (u > .8 and u < .87) and 1 or math.max(0, 1 - ease(u, 0, .35))
		A.mayor = who(3.4, 35, mix(0, 180, pop(u, .3, .42)), "scared", { up = 1.8, la = { 0, 0, 30 }, ra = { 0, 0, 30 } }); A.box = CF(3.4, .9, 35)
		A.kid = who(-1.4, 32, 180, "smile", { la = { 0, 0, 0 }, ra = { 0, 0, 0 }, head = { 20, 0, 0 } })
		crowdAt(t, { { -5.6, 25 }, { 0, 23 }, { 6.4, 24 }, { -9.6, 21 }, { 10, 21 }, { -3.2, 18.6 }, { 4, 18.4 }, { -7.6, 15 }, { 8, 15 } }, 180, SCARED, { head = { 24, 0, 0 } })
		A.tint = { RGB(226, 232, 255), 0, -.03 }
		A.cam(V(0, mix(5, 6.4, u), mix(-2, -11.5, ease(u, 0, 1))), V(0, mix(22, 25, u), 64), 58); A.focus = 60
	end },
	-- 27  nobody moved
	{ 27, 0, function(t, u)
		A.eye, A.blink = V(0, 33, GLASSZ + 3), 0
		for i, q in { { -3, 22 }, { 3, 22.4 }, { 0, 19.6 }, { -6.4, 19 }, { 6.4, 19.4 }, { -3.2, 16 }, { 3.4, 16 } } do A.crowd[i] = who(q[1], q[2], 180, SCARED[i % 4 + 1], { head = { 18, 0, 0 }, la = { i == 2 and 78 or 4, 0, i == 2 and -26 or 10 }, ra = { 4, 0, 10 } }) end
		A.popcorn = CF(3.75, 2.75 - 2.75 * ease(u, .55, .7), 24.2) * ANG(rad(90 * ease(u, .55, .7)), 0, 0); A.spill = u > .6 and V(3.6, .2, 25.4) or nil
		A.tint = { RGB(226, 232, 255), 0, -.03 }
		A.cam(V(mix(-1.8, 1.8, u), 4.4, 34), V(0, 4.4, 20))
	end },
	-- 28 29  ARE YOU STUCK?
	{ 28, 0, function(t, u)
		A.girl = { at = V(-46, 0, 330), face = "oh" }
		A.kid = who(-2, 34, 180, "oh", { head = { 20, 0, 0 } }); A.mayor = who(3.4, 34, 180, "scared", { head = { 20, 0, 0 } })
		crowdAt(t, { { -6.6, 27 }, { 0, 26 }, { 7.6, 27 } }, 180, SCARED, { head = { 20, 0, 0 } })
		A.fog, A.text, A.shown = V(0, 26, GLASSZ - 1.4), "ARE YOU\nSTUCK?", math.floor(mix(0, 6, ease(u, .35, 1)))
		A.arm = CF(mix(34, -14, ease(u, .1, .95)), mix(-40, 24, ease(u, 0, .3)) + sin(t * 14) * 2, GLASSZ + 8)
		A.cam(V(1, 5.4, mix(4, 7, u)), V(0, 20, 64), 58); A.focus = 40
	end },
	{ 29, 0, function(t, u)
		A.girl = { at = V(-46, 0, 330), face = "worried" }
		A.kid = who(-2, 34, 180, "oh", { head = { 20, 0, 0 } }); A.mayor = who(3.4, 34, 180, "scared", { head = { 20, 0, 0 } })
		A.fog, A.text, A.shown = V(0, 26, GLASSZ - 1.4), "ARE YOU\nSTUCK?", 14
		A.arm = CF(mix(-16, -40, u), mix(14, -60, u), GLASSZ + 8)
		A.cam(V(0, 7, mix(12, 16, u)), V(0, 23, 64), 58); A.focus = 40
	end },
	-- 30 31  the mayor cries
	{ 30, 0, function(t, u)
		A.mayor = who(0, 32, 180, u < .3 and "worried" or "cry", { up = -.05 * math.abs(sin(t * 12)), la = { 20, 0, 4 }, ra = { mix(20, 140, ease(u, .5, .7)), 0, -24 }, head = { mix(14, -8, u), 0, 0 } })
		crowdAt(t, { { -4.8, 27 }, { 4.8, 27.4 }, { 0, 24 }, { -8, 23 }, { 8, 23.4 } }, facing(0, 32), { "oh", "worried" })
		A.tint = { RGB(222, 230, 255), -.08, 0 }
		A.cam(V(mix(.7, 0, u), 5, mix(42, 39.4, u)), V(0, 4.9, 32))
	end },
	{ 31, 0, function(t, u)
		A.mayor = who(2.2, 32, 150, "cry", { la = { 10, 0, 4 }, ra = { 10, 0, 4 }, head = { -14, 0, 0 } }); A.kid = who(-2.2, 31.6, 236, "worried", { ra = { 6, 0, 4 }, la = { 60 * ease(u, .4, .7), 0, 0 } })
		A.tint = { RGB(222, 230, 255), -.08, 0 }
		A.cam(V(mix(-.8, .2, u), 4.8, mix(48.4, 47, u)), V(0, 4.1, 32))
	end },
	-- 32 33  long ago
	{ 32, 0, function(t, u)
		A.young = who(0, 35, 180, "smile", { ra = HOLD.ra, la = HOLD.la, up = .1 * math.abs(sin(t * 6)) }); A.oldSign = held(A.young)
		A.tint, A.empty = { RGB(255, 214, 150), -.55, .02 }, true
		A.cam(V(mix(-4, -2.4, u), 6.8, mix(54, 52, u)), V(0, 5.8, 35))
	end },
	{ 33, 0, function(t, u)
		A.young = who(0, 36, 180, "cry", { up = -1.5, ll = { 88, 0, 6 }, rl = { 88, 0, 6 }, la = { 30, 0, 0 }, ra = { 30, 0, 0 }, head = { mix(20, -16, ease(u, .3, .8)), 0, 0 } }); A.oldSign = CF(3.8, .4, 34) * ANG(rad(88), 0, .6)
		A.tint, A.empty = { RGB(255, 214, 150), -.55, .02 }, true
		A.cam(V(0, mix(5.4, 9, u), mix(24, 10, u)), V(0, mix(7, 12, u), 64), 54); A.focus = 24
	end },
	-- 34 35  coins!
	{ 34, 0, function(t, u)
		local v = ease(u, .1, .62)
		A.coins = { CF(138, 0, mix(112, 74, v)) * ANG(0, rad(90), 0) * ANG(0, 0, t * 2) }
		if u > .72 then A.coins = {} end
		A.arm = CF(138, -14, mix(116, 90, v) + 26 * ease(u, .66, .95))
		A.cam(V(mix(96, 104, u), 16, mix(170, 158, u)), V(138, -4, 74)); A.focus = 90
	end },
	{ 35, 0, function(t, u)
		A.coins = {}
		for i = 1, 22 do local f = (t - A.t0) * 1.25 - i * .085; A.coins[i] = CF(((i * 37) % 60) - 30, 66 - f * 84 - f * f * 40, 58 - (i % 3) * 3) * ANG(f * 4 + i, i, 0) end
		A.kid = who(-2, 30, 180, "joy", { la = { 150, 0, 20 }, ra = { 150, 0, 20 }, up = math.abs(sin(t * 8)) * .6 }); A.mayor = who(3.4, 31, 180, "oh", { head = { 14, 0, 0 } })
		crowdAt(t, { { -6.6, 25 }, { 0, 24 }, { 7.6, 25 }, { -10, 22 }, { 10.4, 22 } }, 180, { "oh", "joy" })
		A.cam(V(0, 5.6, mix(8, 10, u)), V(0, 15, 60), 58); A.focus = 30
	end },
	-- 36  the shelves turn
	{ 36, 0, function(t, u)
		A.spin = (t - A.t0) * 3.4
		local sh = sin(t * 30) * .16
		for i, q in UPSET do A.crowd[i] = who(q[1] + sin(t * 9 + i) * .5, q[2] + 3, 180, i % 2 == 0 and "scared" or "joy", { la = { 0, 0, 70 + 20 * sin(t * 10 + i) }, ra = { 0, 0, 70 - 20 * sin(t * 10 + i) }, lean = { 0, 0, 7 * sin(t * 6 + i) } }) end
		A.kid = who(0, 33, 180, "joy", { la = { 150, 0, 30 }, ra = { 150, 0, 30 }, lean = { 0, 0, 7 * sin(t * 6) } })
		A.cam(V(mix(24, 4, u) + sh, 17 + sh, mix(250, 150, ease(u, .2, 1))), V(0, 15, 0)); A.focus = mix(230, 130, u)
	end },
	-- 37  she bought them all
	{ 37, 0, function(t, u)
		A.girl = { at = V(8, 0, 300), yaw = 6 * sin(t * 6), face = "joy", hands = 150 + 14 * sin(t * 9), up = 14 + math.abs(sin(t * 7)) * 22 }
		crowdAt(t, { { -5.6, 28 }, { 5.8, 28 }, { 0, 25 }, { -9, 25 }, { 9, 25.4 } }, 180, { "joy" }, { la = { 160, 0, 20 }, ra = { 160, 0, 20 } })
		A.kid = who(-1.6, 33, 180, "joy", { la = { 160, 0, 20 }, ra = { 160, 0, 20 }, up = math.abs(sin(t * 8)) * .7 })
		A.cam(V(0, 5.4, mix(8, 13, u)), V(0, 13, 64), 56); A.focus = 200
	end },
	-- 38  every house, every shop, even the mayor
	{ 38, 0, function(t, u)
		A.fall = t - A.t0
		A.mayor = { at = V(0, 0, 0), free = CF(CHUTE) * CF(1.5 + sin(t * 3), mix(23, -15, math.clamp((u - .56) / .46, 0, 1)), 20) * ANG(rad(24), rad(180), t * 2.2), face = "yell", la = { 170, 0, 30 + 20 * sin(t * 16) }, ra = { 170, 0, 30 - 20 * sin(t * 16) }, ll = { 30 * sin(t * 14), 0, 0 }, rl = { -30 * sin(t * 14), 0, 0 } }
		A.cam(CHUTE + V(mix(-3, 3, u), 0, mix(48, 42, u)), CHUTE + V(0, 0, 0)); A.focus = 40
	end },
	-- 39  the piggy bank
	{ 39, 0, function(t, u)
		local c = CF(DEN)
		A.piggy = c * CF(10, 48 + 5 * math.abs(sin(t * 9)), 0) * ANG(rad(168), rad(30), rad(8 * sin(t * 18)))
		A.coins = {}
		for i = 1, 14 do A.coins[i] = c * CF(((i * 37) % 110) - 50, 2 + (i % 3) * 2.4, ((i * 53) % 90) - 30) * ANG(rad(90), 0, 0) end
		local f = (u * 1.6) % 1; A.coins[15] = c * CF(8, 34 - 32 * f * f, 12) * ANG(f * 5, .4, 0)
		A.cam(DEN + V(mix(-70, -50, u), 74, mix(210, 196, u)), DEN + V(4, 34, 0)); A.focus = 200
	end },
	-- 40  the windowsill
	{ 40, 0, function(t, u)
		A.sill = true
		for i = 1, 8 do A.crowd[i] = idle(i, t, -26 + i * 6.4, 12 + (i % 2) * 3, 180, i % 2 == 0 and "joy" or "smile", { ra = { 150 + 14 * sin(t * 8 + i), 0, 14 }, up = math.abs(sin(t * 7 + i)) * .5 }); A.crowd[i].at += SILL end
		A.kid = who(0, 17.5, 180, u < .2 and mouth(t) or "joy", { la = { 150, 0, 20 }, ra = { 150, 0, 20 }, up = math.abs(sin(t * 7)) * .5 }); A.kid.at += SILL
		A.mayor = idle(3, t, 5, 18, 180, "happy", { ra = { 60, 0, 20 } }); A.mayor.at += SILL
		A.girl = u > .35 and { free = CF(SILL) * CF(-44, mix(-190, -30, pop(u, .42, .62)), -112) * ANG(0, rad(180), 0), face = (t % 1.7 < .15) and "blink" or "smile" } or nil
		A.cam(SILL + V(mix(6, 0, u), mix(8, 62, ease(u, .1, .9)), mix(42, 268, ease(u, .1, .9))), SILL + V(0, mix(6, 40, ease(u, .1, .9)), 0)); A.focus = mix(26, 250, u)
	end },
	-- 41 42  her sky
	{ 41, 0, function(t, u)
		A.sill, A.night = true, true
		A.kid = who(0, 12, 0, "flat", { up = -1.4, ll = { 88, 0, 6 }, rl = { 88, 0, 6 }, la = { -24, 0, 12 }, ra = { -24, 0, 12 }, head = { mix(4, 30, ease(u, .4, .8)), 0, 0 } }); A.kid.at += SILL
		A.tint = { RGB(150, 170, 235), -.05, -.06 }
		A.cam(SILL + V(mix(5, 2, u), mix(6, 4.4, u), mix(30, 27, u)), SILL + V(0, mix(6, 20, ease(u, .3, 1)), -30), 54); A.focus = 18
	end },
	{ 42, 0, function(t, u)
		A.sill, A.night = true, true
		local s = t - A.t0
		A.skyOpen = ease(s, .1, .3) * (1 - ease(s, .52, .6) * (1 - ease(s, .68, .76)))
		A.kid = who(0, 12, 0, "scared", { up = -1.4, ll = { 88, 0, 6 }, rl = { 88, 0, 6 }, la = { -24, 0, 12 }, ra = { -24, 0, 12 }, head = { 32, 0, 0 } }); A.kid.at += SILL
		A.tint = { RGB(150, 170, 235), -.05, -.06 }
		A.cam(SILL + V(0, 4.4, mix(30, 25, ease(s, 0, .9))), SILL + V(0, 20, -30), mix(60, 50, ease(s, 0, .9))); A.focus = 300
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
	A = { t0 = t0, t1 = t1, crowd = {}, coins = {}, cam = function(e, l, f) eye, look, fov = e, l, f end }
	SHOTS[shot][3](t, (t - t0) / (t1 - t0))
	local gone = { at = AWAY }
	pose(S.kid, A.kid or gone); pose(S.mayor, A.mayor or gone); pose(S.teacher, A.teacher or gone); pose(S.dad, A.dad or gone); pose(S.young, A.young or gone)
	if A.mayor and A.mayor.free then S.mayor.rootPart.CFrame = A.mayor.free end
	for i, a in S.crowd do pose(a, A.crowd[i] or gone) end
	-- the giant girl: only her arms and face move
	local g, big = A.girl, S.CAST.Girl.scale
	S.girl.rootPart.CFrame = g and (g.free or CF(g.at.X, -270 + 3 * big + (g.up or 0), g.at.Z) * ANG(0, rad(g.yaw or 0), 0)) or NOWHERE
	if g then
		setFace(S.girl, g.face or "smile")
		local function arm(side, up) return CF(V(side, .5, 0) * big) * ANG(rad(up), 0, rad(side * 8)) * CF(V(side * .5, -.5, 0) * big) end
		local l, r = S.girl.joints.la, S.girl.joints.ra
		l.C0, r.C0 = arm(-1, g.hands or 4) * l.C1, arm(1, g.wave or g.hands or 4) * r.C1
	end
	-- props
	for _, q in S.sign.list do q[1].CFrame = A.sign and A.sign * q[2] or NOWHERE end
	S.sign.text.MaxVisibleGraphemes = A.signText or 6
	for _, q in S.oldSign.list do q[1].CFrame = A.oldSign and A.oldSign * q[2] or NOWHERE end
	S.fog.CFrame, S.write.CFrame = A.fog and CF(A.fog + V(0, 0, .8)) or NOWHERE, A.fog and CF(A.fog) or NOWHERE
	S.writing.Text, S.writing.MaxVisibleGraphemes = A.text or "", A.shown or 0
	local arm = A.arm or NOWHERE
	S.arm[1].CFrame, S.arm[2].CFrame, S.arm[3].CFrame = arm * CF(0, -11, 0), arm * CF(-6, -40, 4), arm * CF(-6, -88, 4)
	if not S.box then S.box = part(S.kid.model.Parent, "Box", V(4.6, 1.8, 3.4), CF(), RGB(48, 96, 190)) end
	S.box.CFrame = A.box or NOWHERE
	move(S.desk, A.desk or NOWHERE); move(S.popcorn, A.popcorn or NOWHERE); move(S.piggy, A.piggy or NOWHERE)
	for i, c in S.coins do move(c, A.coins[i] and A.coins[i] * CF(0, -7, 0) or NOWHERE) end
	for i, k in S.kernels do
		local f = (t * 1.7 + i * .29) % 1
		k.CFrame = A.crunch and i < 6 and CF(A.crunch + V(((i * .618) % 1 - .5) * 1.2, -f * f * 3, f * .8)) or (A.spill and CF(A.spill + V(((i * .618) % 1 - .5) * 3, 0, ((i * .414) % 1 - .5) * 2)) or NOWHERE)
	end
	for i, m in S.fallers do local f = A.fall and A.fall * 1.05 - (i - 1) * .24; move(m, f and f > 0 and CF(CHUTE) * CF(({ -9, 11, 0, -12, 8, 12, -6 })[i], 46 - f * 62 - f * f * 30, ({ -6, -10, 6, -14, -20, -4, 2 })[i]) * ANG(f * 1.4 + i, i, f * 1.1) * CF(0, -8, 0) or NOWHERE) end
	for i, r in S.rungs do r.CFrame = A.fall and CF(CHUTE) * CF(0, ((A.fall * 90 + i * 30) % 210) - 105, -40) or NOWHERE end
	for _, q in S.curtains do local open, k = 1 - (A.shut or 0), q[3]; q[1].CFrame = CF(ROOM) * CF(q[2] * mix(.55 + k * 1.12, 5.2 + k * .56, open), 7, 7.6 - (k % 2) * .3) end
	for _, c in S.coils do turnCoil(c, A.spin or 0) end
	setEye(A.eye and CF(A.eye) or nil, A.blink or 0)
	for _, q in S.skyEyes do local o = A.skyOpen or 0; q[1].Size = V(q[3], math.max(.6, q[4] * o), 4); q[1].CFrame = o > .02 and CF(SILL) * CF(q[2], 156, -404 + q[5]) or NOWHERE end
	if A.night ~= S.wasNight then
		S.wasNight = A.night
		local c = A.night and RGB(22, 28, 74) or RGB(96, 164, 236)
		S.skyPanel.Color = c; for _, d in S.skyPanel:GetDescendants() do if d:IsA("Frame") then d.BackgroundColor3 = c end end
		S.sun.CFrame = CF(SILL) * (A.night and CF(150, 270, -412) or CF(96, 190, -400)); S.sun.Color = A.night and RGB(224, 230, 255) or RGB(255, 226, 120); for _, q in S.puffs do q.Color = A.night and RGB(40, 46, 96) or RGB(240, 246, 255) end; for _, q in S.frame do q.Color = A.night and RGB(58, 58, 88) or RGB(214, 220, 234) end
		for i, q in S.stars do q.CFrame = CF(SILL) * CF(((i * 397) % 900) - 450, 10 + (i * 211) % 430, A.night and -414 or -4000) end
	end
	S.bulbGlow.Color = RGB(90, 84, 70):Lerp(RGB(255, 236, 170), A.flick or 1)
	-- a little swing at the start of every shot, and a tiny sway after it, so cuts flow into each other
	local s = t - t0
	local kick = shot > 1 and math.exp(-s * 11) or 0
	local far = (eye - look).Magnitude
	eye += V(sin(t * 1.3) * .006, sin(t * 1.7 + 1) * .005, 0) * far
	for i, d in S.motes do
		local p, q, h = (i * .7549) % 1 - .5, (i * .5698) % 1, (i * .3511 + i * i * .013) % 1 - .5
		d.CFrame = far > 90 and NOWHERE or CF(eye:Lerp(look, q * 1.1 + .6) + V(p * 14 + sin(t * .7 + i), h * 11 + sin(t * .5 + i * 2) * .5, sin(i * 5) * 2))
	end
	local cf = CFrame.lookAt(eye, look) * ANG(rad(kick * 1.5), rad(kick * (shot % 2 == 0 and 5 or -5)), 0)
	return cf, (fov or S.FOV) * (1 + kick * .07), A.focus or far, A.tint or { RGB(255, 250, 242), -.08, 0 }
end
return S

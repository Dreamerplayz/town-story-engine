-- "Our whole town lives on a ceiling fan": the first 13 seconds, rebuilt with Roblox catalogue items, store models and joint animation.
local S = {}
local V, CF, ANG, RGB = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB
local rad, sin, cos = math.rad, math.sin, math.cos
S.LENGTH, S.FOV = 13.05, 45

-- ---------------------------------------------------------------- Roblox catalogue faces (picture ids). Swapping them is how everybody talks.
S.FACES = {
	oh = 7317691, flat = 8560915, smile = 144080495, scared = 258192246, yell = 405704879, laugh = 226216895, angry = 20418518, worried = 629933140,
	grumpy = 66329524, frown = 7131857, sleep = 20010294, talk = 26619042, annoyed = 13038247, stare = 15637705,
}
local PALE, TAN, BROWN, GREY = RGB(240, 200, 166), RGB(214, 170, 116), RGB(104, 62, 38), RGB(204, 196, 198)
-- shirts, pants, hair and scarves: Roblox catalogue ids
S.CAST = {
	Kid = { hair = 376548738, neck = 8091829338, shirt = 336332099, pants = 80655060409729, skin = PALE, c = { RGB(128, 122, 112), RGB(22, 20, 22), RGB(120, 52, 26) } },
	Judge = { hat = 15047776400, shirt = 9777616374, pants = 9777633420, skin = GREY, c = { RGB(18, 18, 22), RGB(18, 18, 22), RGB(244, 246, 252) } },
	Tan = { hair = 15913837, shirt = 18429605112, pants = 6551958059, skin = TAN, c = { RGB(196, 160, 116), RGB(24, 22, 24), RGB(26, 20, 20) } },
	Ginger = { hair = 62724852, shirt = 191550972, pants = 190903595, skin = PALE, c = { RGB(110, 40, 40), RGB(128, 92, 60), RGB(214, 84, 30) } },
	Dark = { hair = 16630147, shirt = 4718446881, pants = 70671601483449, skin = BROWN, c = { RGB(88, 64, 44), RGB(70, 46, 30), RGB(18, 16, 16) } },
	Old = { hat = 94218155858623, shirt = 9632261308, pants = 16449143448, skin = PALE, c = { RGB(120, 122, 118), RGB(72, 62, 54), RGB(170, 172, 178) } },
	Coat = { hair = 32278814, shirt = 191550303, pants = 113764843878128, skin = TAN, c = { RGB(30, 28, 32), RGB(24, 22, 24), RGB(52, 32, 22) } },
	Sleeper = { hair = 32278814, shirt = 9777616374, pants = 113764843878128, skin = PALE, scale = 32, c = { RGB(80, 170, 220), RGB(80, 170, 220), RGB(60, 36, 24) } },
}
-- who stands in the crowd
local CROWD = { "Tan", "Ginger", "Dark", "Old", "Coat", "Tan", "Ginger", "Dark", "Coat", "Old", "Ginger", "Dark", "Tan", "Old" }

-- ---------------------------------------------------------------- captions: from, to, words
S.CHUNKS = {}
for _, c in { { .1, .95, "IN THIS TOWN" }, { .95, 1.85, "WE LIVE ON" }, { 1.85, 2.25, "ONE BLADE OF" }, { 2.25, 3.7, "A CEILING FAN" }, { 3.7, 4.15, "AND TONIGHT" }, { 4.15, 5.25, "THEY'RE PUSHING ME" }, { 5.25, 5.9, "OFF THE EDGE" }, { 5.9, 6.6, "BECAUSE I SAID" }, { 6.6, 7.3, "WE'RE THE ONE" }, { 7.3, 8.1, "SPINNING" }, { 8.1, 9.3, "EVERYBODY KNOWS THE" }, { 9.3, 10.4, "ROOM GOES AROUND" }, { 10.4, 10.88, "US" }, { 10.88, 11.95, "THE WINDOW PASSES" }, { 11.95, 13.05, "AND IT'S SUMMER" } } do
	table.insert(S.CHUNKS, { from = c[1], to = c[2], text = c[3] })
end
function S.caption(t) for _, c in S.CHUNKS do if t >= c.from and t < c.to then return c.text end end return "" end

-- ---------------------------------------------------------------- building
local function part(parent, name, size, cf, color, material, shape)
	local p = Instance.new("Part")
	p.Name, p.Size, p.CFrame, p.Color = name, size, cf, color
	p.Material = material or Enum.Material.SmoothPlastic
	p.Anchored, p.CanCollide = true, false
	p.TopSurface, p.BottomSurface = Enum.SurfaceType.Smooth, Enum.SurfaceType.Smooth
	if shape then p.Shape = shape end
	p.Parent = parent
	return p
end
local BALL, CYL = Enum.PartType.Ball, Enum.PartType.Cylinder
local UPRIGHT = ANG(0, 0, rad(90))          -- stands a cylinder up
local function round(p) local m = Instance.new("SpecialMesh"); m.MeshType = Enum.MeshType.Sphere; m.Parent = p; return p end
local HUB = -170                              -- the middle of the fan; the plaza is at 0 and the blade's tip at 38
local WOODC = RGB(104, 50, 38)

local function town(root, models)
	local function put(name, cf)              -- a cleaned store model
		if not models[name] then return end
		local m = models[name]:Clone()
		for _, d in m:GetDescendants() do if d:IsA("BasePart") then d.CFrame = cf * d.CFrame end end
		m.Parent = root
	end
	-- the blade
	part(root, "Blade", V(64, 6, 176), CF(0, -3, -82), WOODC, Enum.Material.WoodPlanks)
	part(root, "BladeTip", V(6, 64, 64), CF(0, -3, 6) * UPRIGHT, WOODC, Enum.Material.WoodPlanks, CYL)
	part(root, "Edge", V(5.6, 65.4, 65.4), CF(0, -3.4, 6) * UPRIGHT, RGB(84, 40, 30), Enum.Material.Wood, CYL)
	for k = 1, 3 do
		local b = CF(0, 0, HUB) * ANG(0, rad(k * 90), 0)
		part(root, "OtherBlade", V(64, 6, 170), b * CF(0, -3, 88), WOODC, Enum.Material.WoodPlanks)
		part(root, "OtherTip", V(6, 64, 64), b * CF(0, -3, 173) * UPRIGHT, WOODC, Enum.Material.WoodPlanks, CYL)
	end
	local cobble = RGB(96, 110, 156)
	part(root, "Plaza", V(.3, 47, 47), CF(0, .05, -6) * UPRIGHT, cobble, Enum.Material.Cobblestone, CYL)
	part(root, "Street", V(17, .28, 130), CF(0, .03, -88), cobble, Enum.Material.Cobblestone)
	-- the lamp is our sun
	part(root, "Lamp", V(76, 76, 76), CF(0, -4, HUB), RGB(214, 214, 212), Enum.Material.Neon, BALL)
	part(root, "Motor", V(24, 104, 104), CF(0, 42, HUB) * UPRIGHT, RGB(30, 44, 88), nil, CYL)
	part(root, "MotorTop", V(16, 74, 74), CF(0, 61, HUB) * UPRIGHT, RGB(120, 146, 186), nil, CYL)
	part(root, "Rod", V(150, 24, 24), CF(0, 140, HUB) * UPRIGHT, RGB(120, 146, 186), nil, CYL)
	for i = 0, 11 do part(root, "Slot", V(3, 15, 2), CF(0, 42, HUB) * ANG(0, rad(i * 30), 0) * CF(0, 0, 51.6), RGB(14, 20, 44)) end
	for i = 0, 26 do part(root, "Chain", V(2.6, 2.6, 2.6), CF(0, -46 - i * 3.4, HUB), RGB(130, 140, 160), nil, BALL) end
	part(root, "Pull", V(9, 9, 9), CF(0, -140, HUB), RGB(240, 40, 44), nil, BALL)
	-- houses down both sides of the street, doors toward it
	local L, R = { "stone", "teal", "cream", "cottage", "tudor", "cream" }, { "tudor", "cream", "teal", "cottage", "cream", "stone" }
	local zl, zr = -29, -27
	for i = 1, 6 do
		put(L[i], CF(-21, 0, zl) * ANG(0, rad(L[i] == "teal" and 180 or 90), 0)); zl -= (L[i] == "teal" or L[i] == "stone") and 21 or 19
		put(R[i], CF(21, 0, zr) * ANG(0, rad(R[i] == "teal" and 0 or -90), 0)); zr -= (R[i] == "teal" or R[i] == "stone") and 21 or 19
	end
	put("stall", CF(-20.5, 0, -8) * ANG(0, rad(70), 0))
	for i = 0, 3 do for side = -1, 1, 2 do put("lantern", CF(side * 9.4, 0, -30 - i * 24) * ANG(0, side > 0 and 0 or rad(180), 0)) end end
	for i = 0, 4 do put("flags", CF(0, -1.5, -34 - i * 14)) end
	put("barrel", CF(19, 0, -13)); put("barrel", CF(16.6, 0, -14.6)); put("barrel", CF(20.4, 0, -10))
	for i = -9, 9 do                          -- a little white fence round the tip, with a gap at the end
		local a = rad(i * 9.4)
		if math.abs(i) > 2 then
			local c = CF(0, 0, 6) * ANG(0, a, 0) * CF(0, 0, 30.6)
			part(root, "FencePost", V(.55, 2.7, .55), c * CF(0, 1.35, 0), RGB(238, 242, 252), Enum.Material.Wood)
			if math.abs(i) < 9 or i < 0 then part(root, "FenceRail", V(5, .34, .3), CF(0, 0, 6) * ANG(0, a + rad(4.7), 0) * CF(0, 2, 30.5), RGB(238, 242, 252), Enum.Material.Wood) end
		end
	end
	part(root, "Box", V(5, 1.7, 3.4), CF(0, .95, 0), RGB(176, 104, 58), Enum.Material.WoodPlanks)
	for _, d in { { -7.4, 27.6, 1 }, { -4.6, 31, .8 }, { 9.5, 31, .8 }, { -14, 22, .7 }, { 15, 25, .7 } } do      -- dust bunnies
		local rng = Random.new(3)
		local at = CF(d[1], 1.2 * d[3], d[2])
		round(part(root, "Dust", V(3.6, 2.5, 3.6) * d[3], at, RGB(84, 92, 124)))
		for _ = 1, 110 do
			local c = at * ANG(rng:NextNumber(-3.1, 3.1), rng:NextNumber(-3.1, 3.1), 0)
			part(root, "Fluff", V(.11, .11, rng:NextNumber(.9, 1.9)) * d[3], c * CF(0, 0, -1.45 * d[3]) * ANG(rng:NextNumber(-1.2, 1.2), rng:NextNumber(-1.2, 1.2), 0), RGB(120 + rng:NextInteger(-18, 26), 126 + rng:NextInteger(-18, 26), 162))
		end
	end
end

-- the giant bedroom. It turns round the fan, so every piece remembers its place in the room.
local function bedroom(root)
	S.room, S.front = {}, {}
	local function glow(p, color)            -- shows its exact colour, whatever the light does
		for _, face in p.Size.X < 5 and { "Left", "Right" } or p.Size.Y < 5 and { "Top", "Bottom" } or { "Front", "Back" } do
			local g = Instance.new("SurfaceGui")
			g.Face, g.SizingMode, g.CanvasSize, g.LightInfluence, g.MaxDistance = Enum.NormalId[face], Enum.SurfaceGuiSizingMode.FixedSize, Vector2.new(64, 64), 0, 0
			local f = Instance.new("Frame"); f.Size, f.BackgroundColor3, f.BorderSizePixel, f.Parent = UDim2.fromScale(1, 1), color, 0, g
			g.Parent = p
		end
		return p
	end
	local function r(name, size, cf, color, material, shape) local p = part(root, name, size, cf, color, material, shape); p.CastShadow = false; table.insert(S.room, { p, cf }); return p end
	local H, LOW, TOP = 300, -210, 92
	local mid, high = (LOW + TOP) / 2, TOP - LOW
	r("Floor", V(620, 4, 620), CF(0, LOW, 0), RGB(88, 48, 38), Enum.Material.WoodPlanks)
	glow(r("Ceiling", V(620, 4, 620), CF(0, 150, 0), RGB(96, 148, 226)), RGB(100, 150, 222))
	for i = 1, 22 do
		local a, d = i * 2.4, 60 + (i * 53) % 210
		for k = -1, 1 do round(r("Cloud", V(k == 0 and 34 or 22, 2, k == 0 and 16 or 11), CF(cos(a) * d + k * 13, 146, sin(a) * d), RGB(220, 240, 255), Enum.Material.Neon)) end
	end
	r("WallBack", V(604, high, 4), CF(0, mid, -H), RGB(222, 134, 182))
	table.insert(S.front, r("WallFront", V(604, high, 4), CF(0, mid, H), RGB(34, 92, 178)))
	for i = 0, 19 do                          -- striped walls: blue with the window, and orange
		local z = -285 + i * 30
		local c = i % 2 == 0 and RGB(20, 126, 178) or RGB(34, 152, 204)
		if i >= 6 and i <= 13 then
			r("WallR", V(4, 60 + 0, 30), CF(H, 62, z), c); r("WallR", V(4, 120, 30), CF(H, LOW + 60, z), c)
		else r("WallR", V(4, high, 30), CF(H, mid, z), c) end
		r("WallL", V(4, high, 30), CF(-H, mid, z), i % 2 == 0 and RGB(222, 84, 44) or RGB(204, 68, 38))
	end
	glow(r("Glass", V(2, 124, 240), CF(H + 1, -29, 0), RGB(0, 160, 250)), RGB(0, 164, 255))
	for _, w in { { V(8, 10, 252), CF(H - 1, 34, 0) }, { V(8, 10, 252), CF(H - 1, -92, 0) }, { V(8, 126, 9), CF(H - 1, -29, 0) }, { V(8, 126, 9), CF(H - 1, -29, 122) }, { V(8, 126, 9), CF(H - 1, -29, -122) }, { V(7, 7, 250), CF(H - 1, -46, 0) } } do r("Frame", w[1], w[2], RGB(150, 164, 208)) end
	r("CurtainRod", V(6, 6, 330), CF(H - 8, 52, 0), RGB(18, 26, 60))
	for side = -1, 1, 2 do for k = 0, 5 do r("Curtain", V(5, 150, 7), CF(H - 9 - (k % 2) * 3, -24, side * (128 + k * 7)), RGB(206, 220, 246)) end end
	for _, w in { { V(612, 16, 10), CF(0, TOP, -H) }, { V(10, 16, 612), CF(H, TOP, 0) }, { V(10, 16, 612), CF(-H, TOP, 0) }, { V(612, 14, 8), CF(0, LOW + 8, -H) }, { V(8, 14, 612), CF(H, LOW + 8, 0) } } do r("Trim", w[1], w[2], RGB(178, 198, 230)) end
	table.insert(S.front, r("Trim", V(612, 16, 10), CF(0, TOP, H), RGB(178, 198, 230)))
	for _, w in { { V(604, 60, 3), CF(0, 122, -H - 3) }, { V(3, 60, 604), CF(H + 3, 122, 0) }, { V(3, 60, 604), CF(-H - 3, 122, 0) } } do glow(r("Sky", w[1], w[2], RGB(96, 148, 226)), RGB(100, 150, 222)) end
	S.frontSky = glow(r("Sky", V(604, 60, 3), CF(0, 122, H + 3), RGB(96, 148, 226)), RGB(100, 150, 222)); table.insert(S.front, S.frontSky)
	-- the bed
	local X = -100
	r("Headboard", V(230, 104, 14), CF(X, -122, -290), RGB(78, 48, 42), Enum.Material.Wood)
	r("HeadboardTop", V(240, 12, 20), CF(X, -66, -290), RGB(96, 60, 50), Enum.Material.Wood)
	for k = -1, 1 do r("HeadboardPanel", V(62, 60, 4), CF(X + k * 72, -104, -282), RGB(98, 62, 54), Enum.Material.Wood) end
	r("Mattress", V(204, 60, 330), CF(X, -172, -120), RGB(196, 208, 232))
	r("Pillow", V(172, 34, 74), CF(X, -128, -246) * ANG(rad(28), 0, 0), RGB(176, 198, 236))
	for k = -2, 1 do r("Quilt", V(48, 34, 52), CF(X + 25 + k * 50, -134, -182), RGB(40, 150, 196)) end
	r("SheetRoll", V(214, 32, 32), CF(X, -128, -146), RGB(200, 212, 236), nil, CYL)
	r("Blanket", V(212, 66, 230), CF(X, -160, -34), RGB(0, 80, 204))
	round(r("BlanketTop", V(236, 74, 262), CF(X, -140, -30), RGB(0, 80, 204)))
	r("Table", V(70, 78, 62), CF(X + 156, LOW + 48, -262), RGB(240, 132, 26)); r("TableTop", V(76, 6, 66), CF(X + 156, LOW + 88, -262), RGB(250, 150, 44))
	r("Rug", V(3, 220, 220), CF(170, LOW + 4, -20) * UPRIGHT, RGB(250, 250, 255), nil, CYL); r("Rug", V(4, 184, 184), CF(170, LOW + 4, -20) * UPRIGHT, RGB(226, 70, 110), nil, CYL)
	S.sleeperAt = CF(X, -156, -178) * ANG(rad(-52), 0, 0) * ANG(0, rad(180), 0)
end

-- ---------------------------------------------------------------- stand-in actor, only for my rough preview or if Roblox can't send an outfit
function S.plainRig(name)
	local c, m = S.CAST[name], Instance.new("Model")
	local k = c.scale or 1
	m.Name = name
	local function p(n, size, color) return part(m, n, size * k, CF(), color) end
	local root, torso, head = p("HumanoidRootPart", V(2, 2, 1), c.skin), p("Torso", V(2, 2, 1), c.c[1]), p("Head", V(2, 1, 1), c.skin)
	root.Transparency = 1
	local mesh = Instance.new("SpecialMesh"); mesh.MeshType, mesh.Scale = Enum.MeshType.Head, V(1.25, 1.25, 1.25); mesh.Parent = head
	local la, ra, ll, rl = p("Left Arm", V(1, 2, 1), c.skin), p("Right Arm", V(1, 2, 1), c.skin), p("Left Leg", V(1, 2, 1), c.c[2]), p("Right Leg", V(1, 2, 1), c.c[2])
	for _, j in { { "RootJoint", root, torso, V(0, 0, 0) }, { "Neck", torso, head, V(0, 1.5, 0) }, { "Left Shoulder", torso, la, V(-1.5, 0, 0) }, { "Right Shoulder", torso, ra, V(1.5, 0, 0) }, { "Left Hip", torso, ll, V(-.5, -2, 0) }, { "Right Hip", torso, rl, V(.5, -2, 0) } } do
		local w = Instance.new("Motor6D"); w.Name, w.Part0, w.Part1, w.C0 = j[1], j[2], j[3], CF(j[4] * k); w.Parent = j[2]
	end
	for _, h in { { 1.42, .42, 1.42, 0, .6, 0 }, { 1.42, .8, .34, 0, .3, .6 }, { .26, .6, .9, -.68, .35, .24 }, { .26, .6, .9, .68, .35, .24 } } do
		local q = p("PlainHair", V(h[1], h[2], h[3]), c.c[3])
		local w = Instance.new("Motor6D"); w.Name, w.Part0, w.Part1, w.C0 = "HairJoint", head, q, CF(V(h[4], h[5], h[6]) * k); w.Parent = head
	end
	m.PrimaryPart = root
	return m
end

-- ---------------------------------------------------------------- actors
local JOINTS = { RootJoint = "root", Neck = "head", ["Left Shoulder"] = "la", ["Right Shoulder"] = "ra", ["Left Hip"] = "ll", ["Right Hip"] = "rl" }
local function actor(model, parent)
	local a = { model = model, joints = {} }
	local head = model:FindFirstChild("Head")
	for _, d in model:GetDescendants() do
		if d:IsA("BasePart") then d.Anchored, d.CanCollide = d.Name == "HumanoidRootPart", false end
		if d:IsA("Motor6D") and JOINTS[d.Name] then a.joints[JOINTS[d.Name]] = d end
		if d:IsA("Decal") and d.Parent == head then a.face = d end
	end
	if not a.face then a.face = Instance.new("Decal"); a.face.Name, a.face.Face = "face", Enum.NormalId.Front; a.face.Parent = head end
	a.rootPart, a.torso = model:FindFirstChild("HumanoidRootPart"), model:FindFirstChild("Torso")
	model.Parent = parent
	return a
end
local ZERO = { 0, 0, 0 }
local function rot(r) return ANG(rad(r[1]), rad(r[2]), rad(r[3])) end
local function setFace(a, name) if a.shown ~= name then a.shown = name; a.face.Texture = "rbxassetid://" .. string.format("%d", S.FACES[name]) end end
-- p: at (on the floor), yaw, up, and bends in degrees {forward, twist, out}
local function pose(a, p)
	a.rootPart.CFrame = CF(p.at) * CF(0, 3 + (p.up or 0), 0) * ANG(0, rad(p.yaw or 0), 0)
	local la, ra = p.la or ZERO, p.ra or ZERO
	local want = {
		root = CF(0, -1, 0) * rot(p.lean or ZERO) * CF(0, 1, 0),
		head = CF(0, 1, 0) * rot(p.head or ZERO) * CF(0, .5, 0),
		la = CF(-1, .5, 0) * rot({ la[1], la[2], -la[3] }) * CF(-.5, -.5, 0),
		ra = CF(1, .5, 0) * rot(ra) * CF(.5, -.5, 0),
		ll = CF(-.5, -1, 0) * rot(p.ll or ZERO) * CF(0, -1, 0),
		rl = CF(.5, -1, 0) * rot(p.rl or ZERO) * CF(0, -1, 0),
	}
	for k, j in a.joints do j.C0 = want[k] * j.C1 end
	setFace(a, p.face or "flat")
	a.body = a.rootPart.CFrame * want.root
	return a.body
end

function S.build(parent, actors, models)
	local root = Instance.new("Folder"); root.Name = "Stage"
	town(root, models); bedroom(root)
	local function new(name) return actor(actors[name]:Clone(), root) end
	S.kid, S.judge, S.crowd = new("Kid"), new("Judge"), {}
	for i, n in CROWD do S.crowd[i] = new(n) end
	S.sleeper = actor(actors.Sleeper:Clone(), root); setFace(S.sleeper, "sleep")
	for _, d in S.sleeper.model:GetDescendants() do if d:IsA("BasePart") then d.CastShadow = false end end
	-- things people hold
	S.broom = models.broom and models.broom:Clone(); S.broomParts = {}
	if S.broom then for _, d in S.broom:GetDescendants() do if d:IsA("BasePart") then table.insert(S.broomParts, { d, d.CFrame }) end end; S.broom.Parent = root end
	S.band = part(root, "BroomBand", V(1.35, .6, .86), CF(), RGB(204, 24, 30))
	S.bowl, S.soup = part(root, "Bowl", V(1.1, 1.8, 1.8), CF(), RGB(20, 112, 226), nil, CYL), part(root, "Soup", V(.1, 1.5, 1.5), CF(), RGB(240, 92, 40), nil, CYL)
	S.tail = {}
	for i = 1, 7 do S.tail[i] = part(root, "ScarfTail", V(.75, .62, .12), CF(), i % 2 == 0 and RGB(226, 224, 222) or RGB(214, 18, 26)) end
	S.motes, S.crumbs = {}, {}
	for i = 1, 60 do local d = i % 8 == 0 and .2 or .09; S.motes[i] = part(root, "Mote", V(d, d, d), CF(), RGB(236, 242, 255), Enum.Material.Neon, BALL); S.motes[i].CastShadow = false end
	for i = 1, 26 do S.crumbs[i] = part(root, "Crumb", V(.13, .13, .13), CF(), RGB(238, 206, 160)) end
	root.Parent = parent
	return root
end

-- ---------------------------------------------------------------- timing
local function ease(t, a, b) local u = math.clamp((t - a) / (b - a), 0, 1); return u * u * (3 - 2 * u) end
local function pop(t, a, b) local u = math.clamp((t - a) / (b - a), 0, 1) - 1; return 1 + 2.7 * u * u * u + 1.7 * u * u end      -- goes a bit too far, then settles
local function mix(a, b, u) return a + (b - a) * u end
local TALK = { "oh", "flat", "yell", "flat", "oh", "flat" }
local function mouth(t) return TALK[math.floor(t * 8) % #TALK + 1] end
local AWAY = V(0, -400, 0)
S.CUTS = { 0, 1.66, 3.59, 4.76, 5.92, 8.09, 10.9 }
S.LOOK = { .8, 2.0, 3.4, 4.2, 5.4, 6.4, 7.8, 8.6, 10.2, 11.2, 12.7 }      -- moments worth a preview

function S.update(t)
	local shot = 1
	for i, c in S.CUTS do if t >= c then shot = i end end
	local t0, t1 = S.CUTS[shot], S.CUTS[shot + 1] or S.LENGTH
	local u = (t - t0) / (t1 - t0)
	local kid, judge, crowd = { at = AWAY }, { at = AWAY }, {}
	local turn, shift, eye, look, broomCF, bowlCF, wind, inRoom = 0, V(0, 0, 0), nil, nil, nil, nil, V(1, 0, 0), false
	local crumb
	local function stand(i, x, z, yaw, face, more)      -- somebody in the crowd, never quite still
		local p = { at = V(x, 0, z), yaw = yaw + 4 * sin(t * 1.1 + i), up = math.abs(sin(t * 2.2 + i)) * .03, head = { 4, 7 * sin(t * 1.4 + i * 2), 0 }, la = { 5 * sin(t * 2 + i), 0, 4 }, ra = { -5 * sin(t * 2 + i), 0, 4 }, face = face }
		for k, v in more or {} do p[k] = v end
		crowd[i] = p
	end
	local function sweep(x, z, yaw)          -- both hands on the broom, side to side
		local s = sin(t * 7.5)
		kid = { at = V(x, 0, z), yaw = yaw, lean = { -10, s * 10, s * 5 }, head = { -10, -s * 8, 0 }, ra = { 48 + 8 * s, 0, -16 }, la = { 38 - 8 * s, 0, 14 }, ll = { 12 * s, 0, 0 }, rl = { -12 * s, 0, 0 }, face = t < 1.55 and mouth(t) or "flat" }
		return CF(x, 0, z) * ANG(0, rad(yaw), 0) * CF(.2, .05, -2.5) * ANG(rad(-22), rad(12), rad(s * 27)), s
	end

	if shot == 1 then              -- sweeping at the tip while the whole town marches up behind
		local s; broomCF, s = sweep(0, 25.5, 180)
		for i = 1, 14 do
			local row = i <= 7 and 0 or 1
			local w = sin(t * 8 + i * 1.9)
			stand(i, ((i - 1) % 7 - 3) * 3.3 + row * 1.5, mix(5, 9.5, u) - row * 4, 180, i % 3 == 0 and "grumpy" or "angry", { ll = { w * 34, 0, 0 }, rl = { -w * 34, 0, 0 }, la = { -w * 30, 0, 4 }, ra = { w * 30, 0, 4 }, up = math.abs(w) * .15 })
		end
		judge = { at = V(-6, 0, mix(8, 12, u)), yaw = 180, face = "angry", ra = { 70, 0, -10 }, ll = { sin(t * 8) * 30, 0, 0 }, rl = { -sin(t * 8) * 30, 0, 0 } }
		crumb = V(2.6 + s, .1, 28.2)
		wind, turn, shift = V(1, .05, .1), mix(104, 112, u), V(0, 50, 125)
		eye, look = V(mix(.5, 1.5, u), mix(18.6, 17.4, u), mix(49.5, 47, u)), V(mix(-.4, .4, u), 0, mix(26.2, 27, u))
	elseif shot == 2 then          -- far away: the fan, the bed and the giant
		inRoom = true
		turn = mix(62, 9, ease(t, 1.5, 3.7))
		for i = 1, 14 do stand(i, ((i * 7) % 15 - 7) * 1.6, ((i * 5) % 11 - 5) * 2 + 4, i * 40, "angry") end
		eye, look = V(mix(80, 60, u), 92, mix(560, 530, u)), V(22, -58, 0)
	elseif shot == 3 then          -- a villager shoves him toward the edge
		local s = sin(t * 11)
		local z = mix(27.5, 30.5, u)
		kid = { at = V(0, 0, z), yaw = 8, lean = { 14 + 3 * s, 0, 0 }, head = { -4 + 5 * s, 24, 0 }, la = { 72 + 9 * s, 0, 6 }, ra = { 64 - 9 * s, 0, 8 }, ll = { -20 + 16 * s, 0, 0 }, rl = { 18 - 16 * s, 0, 0 }, face = (math.floor(t * 7) % 3 == 0) and "worried" or "scared" }
		stand(1, .5, z - 3.6, 180, "angry", { lean = { -14, 0, 0 }, la = { 84 + 6 * s, 0, 2 }, ra = { 88 - 6 * s, 0, 2 }, ll = { 24 * s, 0, 0 }, rl = { -24 * s, 0, 0 }, head = { -4, 0, 0 } })
		stand(2, -1.6, z - 8, 180, "grumpy", { la = { 80, 0, 0 } }); stand(3, 3, z - 7, 180, "angry")
		wind, turn = V(.4, .2, 1), mix(84, 96, u)
		eye, look = V(mix(-11.4, -10.2, u), 5.4, z + .8), V(0, 3.6, z - 1)
		broomCF = CF(-3.4, .5, 33) * ANG(rad(90), rad(60), 0)
	elseif shot == 4 then          -- over their shoulders: him, and the giant asleep far below
		local s = sin(t * 10)
		kid = { at = V(0, 0, mix(32.4, 34.6, u)), yaw = 0, lean = { 12 + 6 * ease(t, 5.2, 5.9), 0, 4 * s }, head = { 4, 10 * s, 0 }, la = { 30 + 20 * s, 0, 58 + 18 * s }, ra = { 30 - 20 * s, 0, 58 - 18 * s }, ll = { -14 * s, 0, 0 }, rl = { 14 * s, 0, 0 }, face = "scared" }
		for i, x in { -2.6, 1.5, -5.6, 4.8 } do stand(i + 1, x, mix(28.4, 30.6, u) - (i > 2 and 1 or 0), 180, "angry", { lean = { -12, 0, 0 }, la = { 86 + 6 * sin(t * 9 + i), 0, -4 }, ra = { 86 - 6 * sin(t * 9 + i), 0, -4 } }) end
		wind, turn, shift = V(-1, .1, .2), 150.5, V(0, 40, 186)
		eye, look = V(mix(.7, .1, u), mix(11.5, 12.2, u), mix(18.4, 20, u)), V(0, mix(2.7, 3, u), 35)
		broomCF = CF(3.2, 3.4 + sin(t * 3) * .3, 35) * ANG(rad(70), t * 3, 0.6)
	elseif shot == 5 then          -- on the box, telling everybody
		local g = pop(t, 6.0, 6.3) - .7 * pop(t, 6.9, 7.1) + .75 * pop(t, 7.35, 7.6)
		kid = { at = V(0, 1.8, 0), yaw = 180, up = .04 * sin(t * 9), head = { 4 + 3 * sin(t * 8), 6 * sin(t * 3), 0 }, ra = { 62 * g, 0, -22 * g }, la = { 14 + 6 * sin(t * 4), 0, 7 }, face = mouth(t) }
		judge = { at = V(-4.3, 0, -.6), yaw = 166, face = "angry", ra = { 72, 0, -14 }, head = { 2, -14, 0 } }
		bowlCF = CF(-3.6, 2.9, 1.5)
		local spots = { { -2.6, -4 }, { 3.5, -2.2 }, { 6.2, -1 }, { -8.6, -4.6 }, { 2.6, -6 }, { -1.4, -7 }, { 6, -6 }, { -5.4, -7.6 }, { 9.6, -4 }, { -10.6, -1.4 }, { .8, -9.6 }, { 4.2, -9.6 }, { 9, -8 }, { -8.4, -9.6 } }
		for i, q in spots do stand(i, q[1], q[2], 180 - q[1] * 3, i % 4 == 0 and "frown" or (i % 3 == 0 and "grumpy" or "angry"), i == 2 and { ra = { 95, 0, -40 }, la = { 95, 0, -40 } } or nil) end
		wind, turn = V(1, .1, -.3), mix(4, 26, u)
		eye, look = V(mix(.9, .3, u), mix(5.4, 5.2, u), mix(19.5, 15.4, u)), V(0, mix(5.7, 5.5, u), 0)
	elseif shot == 6 then          -- the judge shakes his head while the room goes round
		local g = pop(t, 8.3, 8.6)
		local shake = sin(t * 7) * 16 * (1 - ease(t, 10.3, 10.6))
		judge = { at = V(0, 0, 9), yaw = 0, face = t > 9.3 and t < 10.7 and mouth(t) or "angry", head = { 2, shake, 0 }, la = { 58, 0, -26 }, ra = { 40 + 34 * g + 8 * sin(t * 6), 0, -10 + 24 * g } }
		bowlCF = CF(-.3, 2.75, 7.4)
		local spots = { { 3.6, 10.6 }, { -4, 10.4 }, { 7, 11 }, { -7.4, 11.4 }, { 1.7, 13.4 }, { -2, 13.6 }, { 5.2, 14 }, { -5.6, 14.2 }, { 9, 14 }, { -9.6, 14.4 }, { 3.4, 17 }, { -.4, 17.2 }, { 7, 17.4 }, { -4, 17.6 } }
		for i, q in spots do stand(i, q[1], q[2], q[1] * 2, i % 3 == 0 and "grumpy" or (i % 5 == 0 and "stare" or "angry"), i % 4 == 1 and { ra = { 92 + 10 * sin(t * 6 + i), 0, 10 } } or nil) end
		kid = { at = V(-3.3, 0, .6), yaw = 172, head = { 0, 8, 0 }, face = "worried" }
		wind, turn = V(-1, .1, -.2), mix(206, 262, u)
		eye, look = V(mix(-.5, -.1, u), 5, mix(-8, -6.6, u)), V(0, mix(5.6, 5.4, u), 9)
	else                           -- the window goes past, and it's summer
		local w = pop(t, 11.2, 11.5)
		kid = { at = V(0, 0, 32), yaw = 180, up = .03 * sin(t * 6), head = { 6, -10 + 24 * ease(t, 11, 12.6), 0 }, la = { 118 * w + 16 * sin(t * 9), 0, 24 * w }, ra = { 32, 0, 14 }, face = "oh" }
		broomCF = CF(-2.7, 0, 33.2) * ANG(0, rad(20), rad(2 * sin(t * 2)))
		stand(2, 5.6, 26.6, 168, "oh", { ra = { 100 + 8 * sin(t * 5), 0, 14 } }); stand(4, -5.4, 26.8, 192, "oh", { la = { 88 + 8 * sin(t * 6), 0, 14 } })
		wind, turn = V(1, .1, .1), mix(-108, -76, u)
		eye, look = V(mix(.6, 0, u), mix(6.6, 6.2, u), mix(11, 12.4, u)), V(0, mix(5.4, 5.9, u), 34)
	end

	-- put everybody and everything in place
	local body = pose(S.kid, kid)
	pose(S.judge, judge)
	for i, a in S.crowd do pose(a, crowd[i] or { at = AWAY }) end
	local room = CF(shift) * CF(0, 0, HUB)
	if inRoom then room = CF(0, 0, HUB) * ANG(0, rad(-turn), 0) else room = room * ANG(0, rad(turn), 0) end
	for _, q in S.room do q[1].CFrame = room * q[2] end
	for _, q in S.front do q.Transparency = inRoom and 1 or 0 end
	for _, g in S.frontSky:GetChildren() do if g:IsA("SurfaceGui") then g.Enabled = not inRoom end end
	S.sleeper.rootPart.CFrame = room * S.sleeperAt * CF(0, sin(t * 2) * 1.2, 0)
	broomCF = broomCF or CF(AWAY)
	for _, q in S.broomParts do q[1].CFrame = broomCF * q[2] end
	S.band.CFrame = broomCF * CF(0, 1.85, 0)
	bowlCF = bowlCF or CF(AWAY)
	S.bowl.CFrame, S.soup.CFrame = bowlCF * UPRIGHT, bowlCF * CF(0, .52, 0) * UPRIGHT
	local at, dir = (body * CF(0, 1, .55)).Position, wind.Unit
	for i, p in S.tail do                    -- the striped scarf end flaps in the wind
		local n = at + dir * .7 + V(0, sin(t * 9 - i * .9) * .07 * i - .02, cos(t * 7 - i) * .05 * i)
		p.CFrame = CFrame.lookAt((at + n) / 2, n) * ANG(0, rad(90), 0) * ANG(rad(12 * sin(t * 8 - i)), 0, 0)
		at = n
	end
	for i, c in S.crumbs do
		local f = (t * 1.6 + i * .37) % 1
		c.CFrame = crumb and CF(crumb + V(f * 5 + (i % 5) * .2, sin(f * 3.1) * (.5 + (i % 4) * .3), ((i * .618) % 1 - .5) * 1.8)) or CF(AWAY)
	end
	if inRoom then eye, look = room * eye, room * look end
	for i, d in S.motes do
		local p, q, h = (i * .7549) % 1 - .5, (i * .5698) % 1, (i * .3511 + i * i * .013) % 1 - .5
		d.CFrame = inRoom and CF(AWAY) or CF(eye:Lerp(look, q * 1.1 + .6) + V(p * 14 + sin(t * .7 + i), h * 11 + sin(t * .5 + i * 2) * .5, sin(i * 5) * 2))
	end
	if not inRoom then eye += V(sin(t * 1.3) * .08, sin(t * 1.7 + 1) * .06, 0) end      -- a tiny handheld sway
	return CFrame.lookAt(eye, look)
end
return S

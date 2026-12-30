-- Shared by every scene: building blocks, actors, poses, timing.
local S = {}
local V, CF, ANG, RGB = Vector3.new, CFrame.new, CFrame.Angles, Color3.fromRGB
local rad, sin, cos = math.rad, math.sin, math.cos
S.FACES = {
	oh = 7317691, flat = 8560915, smile = 144080495, scared = 258192246, yell = 405704879, laugh = 226216895, angry = 20418518, worried = 629933140,
	grumpy = 66329524, frown = 7131857, sleep = 20010294, talk = 26619042, annoyed = 13038247, stare = 15637705, cry = 14123340, joy = 209713384, blink = 27861351, happy = 28999175,
}
local PALE, TAN, BROWN, GREY = RGB(226, 176, 138), RGB(200, 148, 98), RGB(104, 62, 38), RGB(204, 196, 198)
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
local function glow(p, color)            -- shows its exact colour, whatever the light does
	for _, face in p.Size.X < 9 and { "Left", "Right" } or p.Size.Y < 9 and { "Top", "Bottom" } or { "Front", "Back" } do
		local g = Instance.new("SurfaceGui")
		g.Face, g.SizingMode, g.CanvasSize, g.LightInfluence, g.MaxDistance = Enum.NormalId[face], Enum.SurfaceGuiSizingMode.FixedSize, Vector2.new(64, 64), 0, 0
		local q = Instance.new("Frame"); q.Size, q.BackgroundColor3, q.BorderSizePixel, q.Parent = UDim2.fromScale(1, 1), color, 0, g
		g.Parent = p
	end
	p.CastShadow = false
	return p
end
local function words(p, text, ink, w, h, font)      -- writing on the front (-Z) of a part
	local g = Instance.new("SurfaceGui")
	g.Face, g.SizingMode, g.PixelsPerStud, g.LightInfluence, g.MaxDistance = Enum.NormalId.Front, Enum.SurfaceGuiSizingMode.PixelsPerStud, math.clamp(math.min(700 / p.Size.X, 160 / (p.Size.Y * (h or .8))), 4, 90), 1, 0
	local t = Instance.new("TextLabel")
	t.Size, t.Position, t.BackgroundTransparency = UDim2.fromScale(w or .9, h or .8), UDim2.fromScale((1 - (w or .9)) / 2, (1 - (h or .8)) / 2), 1
	t.Text, t.TextColor3, t.TextScaled, t.Font, t.Parent = text, ink, true, font or Enum.Font.FredokaOne, g
	g.Parent = p
	return t
end
local function mover(model, root)        -- a store model that can be moved about
	local m = { list = {} }
	if model then for _, d in model:Clone():GetDescendants() do if d:IsA("BasePart") then table.insert(m.list, { d, d.CFrame }); d.Anchored = true end end end
	for _, q in m.list do q[1].Parent = root end
	return m
end
local function move(m, cf) if m.at ~= cf then m.at = cf; for _, q in m.list do q[1].CFrame = cf * q[2] end end end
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
-- Three small plates bent around the round head: left eye, right eye, mouth. A drawing is 256 wide and high.
local PLATE_W, PLATE_X = 116, { 78, 178, 128 }
local function facePlates(a)
	local head = a.model:FindFirstChild("Head")
	local k = head.Size.Y                    -- 1 for a normal head
	local px, out = 1.22 * k / 256, .645 * k
	local set = { sets = {} }
	for i, x in PLATE_X do
		local turn = (x - 128) * px / out
		local p = part(a.model, "FacePlate" .. i, V(PLATE_W * px, 256 * px, .02), head.CFrame, RGB(255, 255, 255))
		p.Transparency, p.CastShadow, p.CanTouch, p.CanQuery, p.Massless, p.Anchored = 1, false, false, false, true, false
		local w = Instance.new("Motor6D")
		w.Name, w.Part0, w.Part1, w.C0, w.Parent = "FaceJoint", head, p, ANG(0, turn, 0) * CF(0, 0, -out), head
		set[i] = p
	end
	return set
end
local function drawFace(plates, shapes)
	local list = {}
	for i, p in ipairs(plates) do
		local g = Instance.new("SurfaceGui")
		g.Name, g.Face, g.SizingMode, g.CanvasSize, g.LightInfluence, g.MaxDistance = "FaceDrawing", Enum.NormalId.Front, Enum.SurfaceGuiSizingMode.FixedSize, Vector2.new(PLATE_W * 4, 1024), 1, 0
		for z, q in shapes do
			if (q[2] > 140 and math.abs(q[1] - 128) < 44 and 3 or q[1] < 128 and 1 or 2) == i then
				local f = Instance.new("Frame")
				f.AnchorPoint, f.Position, f.Size = Vector2.new(.5, .5), UDim2.fromScale((q[1] - PLATE_X[i]) / PLATE_W + .5, q[2] / 256), UDim2.fromScale(q[3] / PLATE_W, q[4] / 256)
				f.Rotation, f.BackgroundColor3, f.BackgroundTransparency, f.BorderSizePixel, f.ZIndex = q[5], RGB(q[6], q[7], q[8]), q[9], 0, z
				if q[10] == 1 then local c = Instance.new("UICorner"); c.CornerRadius, c.Parent = UDim.new(.5, 0), f end
				f.Parent = g
			end
		end
		g.Parent = p
		table.insert(list, g)
	end
	return list
end
local function setFace(a, name)
	if a.shown == name then return end
	a.shown, a.face.Name = name, "face_" .. name
	if S.SHAPES and S.SHAPES[name] then      -- our own drawn faces (faces/draw.py): shapes on see-through plates in front of the head
		a.face.Transparency = 1
		a.plates = a.plates or facePlates(a)
		for n, set in a.plates.sets do for _, g in set do g.Enabled = n == name end end
		if not a.plates.sets[name] then a.plates.sets[name] = drawFace(a.plates, S.SHAPES[name]) end
		return
	end
	a.face.Texture = "rbxassetid://" .. string.format("%d", S.FACES[name] or S.FACES[S.OLD and (S.OLD[name] or S.OLD[name:match("^%a+")]) or "flat"] or S.FACES.flat)
end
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
	setFace(a, p.face or (S.NEWFACES and "ok_flat") or "flat")
	a.body = a.rootPart.CFrame * want.root
	return a.body
end

local function ease(t, a, b) local u = math.clamp((t - a) / (b - a), 0, 1); return u * u * (3 - 2 * u) end
local function pop(t, a, b) local u = math.clamp((t - a) / (b - a), 0, 1) - 1; return 1 + 2.7 * u * u * u + 1.7 * u * u end      -- goes a bit too far, then settles
local function mix(a, b, u) return a + (b - a) * u end
local TALK = { "oh", "flat", "yell", "flat", "oh", "flat" }
local function mouth(t) return TALK[math.floor(t * 8) % #TALK + 1] end
local AWAY = V(0, -400, 0)

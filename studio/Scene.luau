-- The Lost and Found: test scene. Builds the room and the actors, and says where everything is at any moment.
local S = {}
local V, CF, RGB = Vector3.new, CFrame.new, Color3.fromRGB
local rad, sin = math.rad, math.sin

S.LENGTH = 16
S.FOV = 34
-- start, end, caption (words pop up one at a time)
S.LINES = {
	{ 0.1, 4.0, "In this town, the school's Lost and Found has everything you ever lost." },
	{ 4.3, 6.0, "I went in for one red glove." },
	{ 6.3, 7.3, "I found my teddy." },
	{ 7.6, 8.5, "My baby teeth." },
	{ 8.8, 10.0, "And my dad's HAIR." },
	{ 10.3, 11.9, "Then somebody said my name." },
	{ 12.6, 13.6, "\"Hi, Mia.\"" },
}
-- real Roblox catalogue items
S.CAST = {
	Mia = { hair = 14770789212, hairColor = RGB(92, 52, 34), shirt = 515102972, pants = 9328549614, shirtColor = RGB(142, 36, 32), pantsColor = RGB(51, 66, 92) },
	Leo = { hair = 119537025570923, hairColor = RGB(92, 52, 34), shirt = 11379755463, pants = 11887310541, shirtColor = RGB(215, 195, 150), pantsColor = RGB(110, 106, 98) },
}
S.SKIN = RGB(243, 198, 143)

-- ---------------------------------------------------------------- small helpers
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
local function sign(parent, size, cf, back, ink, text)      -- a board; its words are on the front (-Z) side
	local p = part(parent, "Sign", size, cf, back)
	local g = Instance.new("SurfaceGui")
	g.Face, g.SizingMode, g.PixelsPerStud, g.LightInfluence = Enum.NormalId.Front, Enum.SurfaceGuiSizingMode.PixelsPerStud, 100, 1
	local t = Instance.new("TextLabel")
	t.Size, t.Position, t.BackgroundTransparency = UDim2.fromScale(.92, .8), UDim2.fromScale(.04, .1), 1
	t.Text, t.TextColor3, t.TextScaled, t.Font = text, ink, true, Enum.Font.FredokaOne
	t.Parent = g
	g.Parent = p
	return p
end

-- ---------------------------------------------------------------- the room
S.TEDDY, S.TEETH, S.HAIR = V(5.2, 4.15, -2), V(-5.2, 4.15, -8), V(5.2, 4.15, -14)
local function room(root)
	local wood, dark, wall = RGB(122, 84, 52), RGB(84, 58, 40), RGB(150, 128, 104)
	part(root, "Floor", V(26, 1, 72), CF(0, -.5, -6), RGB(134, 100, 70), Enum.Material.WoodPlanks)
	part(root, "Ceiling", V(26, 1, 72), CF(0, 17.5, -6), RGB(74, 62, 54))
	part(root, "WallL", V(1, 18, 72), CF(-9, 8.5, -6), wall)
	part(root, "WallR", V(1, 18, 72), CF(9, 8.5, -6), wall)
	part(root, "WallBack", V(20, 18, 1), CF(0, 8.5, -39), wall)
	part(root, "WallDoor", V(20, 18, 1), CF(0, 8.5, 27), wall)
	part(root, "DoorFrame", V(6, 9.4, .4), CF(0, 4.7, 26.4), RGB(232, 224, 208))
	part(root, "Door", V(5, 8.8, .4), CF(0, 4.4, 26.2), RGB(150, 44, 38))
	part(root, "Knob", V(.5, .5, .5), CF(1.9, 4.3, 25.8), RGB(222, 184, 90), nil, BALL)
	sign(root, V(8, 1.8, .3), CF(0, 11, 26.2), RGB(240, 230, 206), RGB(150, 44, 38), "LOST AND FOUND")
	local rng = Random.new(7)
	local colors = { RGB(196, 84, 62), RGB(66, 114, 150), RGB(226, 178, 74), RGB(98, 140, 92), RGB(170, 126, 84), RGB(206, 190, 160), RGB(126, 88, 140), RGB(190, 150, 108) }
	for side = -1, 1, 2 do
		local x = side * 6.3
		part(root, "ShelfBack", V(.2, 13, 58), CF(side * 8, 6.5, -8), dark, Enum.Material.Wood)
		for z = -36, 20, 6 do for _, o in { -1.45, 1.45 } do part(root, "Post", V(.3, 13, .3), CF(x + o, 6.5, z), wood, Enum.Material.Wood) end end
		for y = 1, 13, 3 do part(root, "Board", V(3.2, .3, 56.4), CF(x, y, -8), wood, Enum.Material.Wood) end
		for y = 1, 10, 3 do
			local z = -35
			while z < 19 do
				local w, h, d = rng:NextNumber(.7, 1.7), rng:NextNumber(.6, 2.1), rng:NextNumber(1, 2.2)
				local at = z + w / 2
				local post = math.abs(((at + 36) % 6) - 0) < w / 2 + .15 or math.abs(((at + 36) % 6) - 6) < w / 2 + .15
				local hero = false
				for _, h0 in { S.TEDDY, S.TEETH, S.HAIR } do
					if y == 4 and h0.X * side > 0 and math.abs(h0.Z - at) < 2.6 then hero = true end
				end
				if not post and not hero then
					local c = colors[rng:NextInteger(1, #colors)]
					local kind = rng:NextInteger(1, 7)
					if kind == 1 then
						part(root, "BallThing", V(w, w, w), CF(x - side * .3, y + .15 + w / 2, at), c, nil, BALL)
					elseif kind == 2 then
						part(root, "Tin", V(h, w, w), CF(x - side * .3, y + .15 + h / 2, at) * CFrame.Angles(0, 0, rad(90)), c, nil, CYL)
					else
						part(root, "Box", V(d, h, w), CF(x, y + .15 + h / 2, at), c)
						if kind == 3 then part(root, "Tape", V(d + .04, h + .04, .22), CF(x, y + .15 + h / 2, at), RGB(240, 226, 190)) end
					end
				end
				z += w + rng:NextNumber(.08, .5)
			end
		end
	end
	for z = 16, -34, -10 do
		part(root, "Cord", V(.08, 3, .08), CF(0, 15.5, z), RGB(30, 28, 26))
		part(root, "Shade", V(.5, 1.7, 1.7), CF(0, 14, z) * CFrame.Angles(0, 0, rad(90)), RGB(44, 76, 70), nil, CYL)
		local b = part(root, "Bulb", V(.7, .7, .7), CF(0, 13.6, z), RGB(255, 226, 160), Enum.Material.Neon, BALL)
		local l = Instance.new("PointLight")
		l.Color, l.Range, l.Brightness, l.Shadows = RGB(255, 214, 150), 24, 1.1, z == 6 or z == -14 or z == -34
		l.Parent = b
	end
	-- teddy (looks toward the aisle, -X)
	local fur, pale, ink = RGB(168, 112, 62), RGB(226, 186, 136), RGB(28, 22, 20)
	local at = CF(S.TEDDY) * CFrame.Angles(0, rad(90), 0)       -- its front (-Z) now points at -X
	local function b(w, h, d, x, y, z, c) local p = part(root, "Teddy", V(w, h, d), at * CF(x, y, z), c); local m = Instance.new("SpecialMesh"); m.MeshType = Enum.MeshType.Sphere; m.Parent = p end
	b(1.3, 1.4, 1.1, 0, .72, 0, fur) b(.9, .95, .5, 0, .7, -.36, pale) b(1.15, 1.05, 1, 0, 1.78, 0, fur)
	b(.42, .42, .25, -.44, 2.24, 0, fur) b(.42, .42, .25, .44, 2.24, 0, fur) b(.55, .42, .4, 0, 1.62, -.42, pale)
	b(.2, .15, .12, 0, 1.72, -.62, ink) b(.13, .17, .1, -.23, 1.93, -.42, ink) b(.13, .17, .1, .23, 1.93, -.42, ink)
	b(.42, .9, .42, -.72, .85, -.2, fur) b(.42, .9, .42, .72, .85, -.2, fur) b(.5, .5, .95, -.42, .26, -.55, fur) b(.5, .5, .95, .42, .26, -.55, fur)
	b(.36, .36, .12, -.42, .28, -1, pale) b(.36, .36, .12, .42, .28, -1, pale)
	-- baby teeth in a jar (looks toward the aisle, +X)
	at = CF(S.TEETH) * CFrame.Angles(0, rad(-90), 0)
	local jar = part(root, "Jar", V(1.9, 1.5, 1.5), at * CF(0, .95, 0) * CFrame.Angles(0, 0, rad(90)), RGB(196, 226, 232), Enum.Material.Glass, CYL)
	jar.Transparency = .65
	part(root, "Lid", V(.3, 1.6, 1.6), at * CF(0, 2.02, 0) * CFrame.Angles(0, 0, rad(90)), RGB(190, 60, 50), nil, CYL)
	for i = 1, 26 do
		local a, r = i * 2.4, .5 * math.sqrt((i % 9) / 9)
		part(root, "Tooth", V(.2, .26, .16), at * CF(math.cos(a) * r, .16 + math.floor(i / 9) * .2, sin(a) * r) * CFrame.Angles(a, a * 2, 0), RGB(252, 250, 240))
	end
	sign(root, V(1.35, .5, .05), at * CF(0, 1.15, -.8), RGB(246, 236, 208), RGB(60, 46, 40), "MIA'S TEETH")
	-- dad's hair on a stand
	at = CF(S.HAIR) * CFrame.Angles(0, rad(90), 0)
	part(root, "StandFoot", V(.2, 1.3, 1.3), at * CF(0, .1, 0) * CFrame.Angles(0, 0, rad(90)), dark, nil, CYL)
	part(root, "StandPole", V(1, .3, .3), at * CF(0, .6, 0) * CFrame.Angles(0, 0, rad(90)), dark, nil, CYL)
	b(1.2, 1.25, 1.2, 0, 1.55, 0, RGB(236, 226, 208))
	local hairc = RGB(58, 36, 26)
	b(1.42, .8, 1.42, 0, 2.02, .06, hairc)
	for i = 0, 6 do local a = rad(-90 + i * 30); b(.36, .75, .36, sin(a) * .58, 1.95 + math.cos(a) * .22, -.36 + math.abs(sin(a)) * .3, hairc) end
	b(.5, .5, 1.1, .1, 2.42, -.15, hairc)
	sign(root, V(1.5, .5, .06), at * CF(0, .42, -.95), RGB(246, 236, 208), RGB(60, 46, 40), "DAD'S HAIR")
	-- the crate Leo sits on
	part(root, "Crate", V(3, 1.3, 2.4), CF(0, .65, -33.4), RGB(150, 110, 70), Enum.Material.WoodPlanks)
	part(root, "CrateEdge", V(3.1, .25, 2.5), CF(0, 1.2, -33.4), RGB(116, 82, 52), Enum.Material.Wood)
end

-- ---------------------------------------------------------------- faces, drawn from shapes so they can talk and blink
local INK = RGB(26, 20, 20)
local function face(head)
	local p = part(nil, "FacePlate", V(1.2, 1.2, .02), CF(), RGB(255, 255, 255))
	p.Transparency, p.Anchored, p.Massless, p.CastShadow = 1, false, true, false
	local g = Instance.new("SurfaceGui")
	g.Face, g.SizingMode, g.PixelsPerStud, g.LightInfluence = Enum.NormalId.Front, Enum.SurfaceGuiSizingMode.PixelsPerStud, 220, 1
	g.Parent = p
	local f, layer = {}, 0
	local function blob(parent, x, y, w, h, c, rot, square)
		local q = Instance.new("Frame")
		q.AnchorPoint, q.Position, q.Size = Vector2.new(.5, .5), UDim2.fromScale(x, y), UDim2.fromScale(w, h)
		q.BackgroundColor3, q.BorderSizePixel, q.Rotation = c, 0, rot or 0
		if not square then local u = Instance.new("UICorner"); u.CornerRadius = UDim.new(1, 0); u.Parent = q end
		layer += 1; q.ZIndex = layer      -- later shapes go on top
		q.Parent = parent
		return q
	end
	local function group(name) local q = Instance.new("Frame"); q.Name, q.Size, q.BackgroundTransparency, q.Visible = name, UDim2.fromScale(1, 1), 1, false; q.Parent = g; f[name] = q; return q end
	f.eyes = {}
	for _, x in { .355, .645 } do table.insert(f.eyes, blob(g, x, .42, .085, .2, INK)) end
	local function curve(name, y, w, bend)      -- a mouth line: round dots along a curve
		local q = group(name)
		for i = 0, 22 do local u = i / 11 - 1; blob(q, .5 + u * w, y - bend * u * u, .034, .034, INK) end
	end
	curve("smile", .72, .17, .09)
	curve("flat", .69, .09, 0)
	curve("sad", .67, .12, -.05)
	local q = group("talk"); blob(q, .5, .7, .2, .15, INK); blob(q, .5, .735, .12, .06, RGB(206, 74, 66))
	q = group("shock"); blob(q, .5, .73, .15, .2, INK); blob(q, .5, .785, .09, .07, RGB(206, 74, 66))
	q = group("wide"); for _, x in { .355, .645 } do blob(q, x, .4, .2, .25, INK); blob(q, x, .4, .165, .215, RGB(252, 250, 246)); blob(q, x, .4, .05, .07, INK) end
	q = group("worry"); blob(q, .33, .255, .15, .035, INK, -16); blob(q, .67, .255, .15, .035, INK, 16)
	f.plate = p
	return f
end

-- ---------------------------------------------------------------- a plain blocky actor (used if Roblox can't send the real clothes)
function S.plainRig(name)
	local c, m = S.CAST[name], Instance.new("Model")
	m.Name = name
	local function p(n, size, color) return part(m, n, size, CF(), color) end
	local root, torso, head = p("HumanoidRootPart", V(2, 2, 1), S.SKIN), p("Torso", V(2, 2, 1), c.shirtColor), p("Head", V(2, 1, 1), S.SKIN)
	root.Transparency = 1
	local mesh = Instance.new("SpecialMesh"); mesh.MeshType, mesh.Scale = Enum.MeshType.Head, V(1.25, 1.25, 1.25); mesh.Parent = head
	local la, ra = p("Left Arm", V(1, 2, 1), c.shirtColor), p("Right Arm", V(1, 2, 1), c.shirtColor)
	local ll, rl = p("Left Leg", V(1, 2, 1), c.pantsColor), p("Right Leg", V(1, 2, 1), c.pantsColor)
	for _, j in { { "RootJoint", root, torso }, { "Neck", torso, head }, { "Left Shoulder", torso, la }, { "Right Shoulder", torso, ra }, { "Left Hip", torso, ll }, { "Right Hip", torso, rl } } do
		local w = Instance.new("Motor6D"); w.Name, w.Part0, w.Part1, w.Parent = j[1], j[2], j[3], j[2]
	end
	local long = name == "Mia"
	for _, h in { { 1.42, .42, 1.42, 0, .6, 0 }, { 1.42, long and 1.9 or .8, .34, 0, long and -.25 or .3, .6 }, { .26, long and 1.5 or .6, .9, -.68, long and -.1 or .35, .24 }, { .26, long and 1.5 or .6, .9, .68, long and -.1 or .35, .24 }, { 1.36, .26, .2, 0, .47, -.64 } } do      -- simple hair
		local q = p("PlainHair", V(h[1], h[2], h[3]), c.hairColor)
		local w = Instance.new("Motor6D"); w.Name, w.Part0, w.Part1, w.C0 = "HairJoint", head, q, CF(h[4], h[5], h[6]); w.Parent = head
	end
	m.PrimaryPart = root
	return m
end

-- ---------------------------------------------------------------- actors
local JOINTS = { RootJoint = "root", Neck = "head", ["Left Shoulder"] = "la", ["Right Shoulder"] = "ra", ["Left Hip"] = "ll", ["Right Hip"] = "rl" }
local function actor(model, parent)
	local a = { model = model, joints = {} }
	for _, d in model:GetDescendants() do
		if d:IsA("BasePart") then d.Anchored, d.CanCollide = d.Name == "HumanoidRootPart", false end
		if d:IsA("Decal") and d.Parent.Name == "Head" then d:Destroy()
		elseif d:IsA("Motor6D") and JOINTS[d.Name] then a.joints[JOINTS[d.Name]] = d end
	end
	a.rootPart = model:FindFirstChild("HumanoidRootPart")
	local head = model:FindFirstChild("Head")
	a.face = face(head)
	local w = Instance.new("Weld"); w.Part0, w.Part1, w.C0 = head, a.face.plate, CF(0, 0, -.64); w.Parent = a.face.plate
	a.face.plate.Parent = model
	model.Parent = parent
	return a
end
-- p: at (Vector3 on the floor), yaw, and joint bends in degrees {forward, twist, out}
local ZERO = { 0, 0, 0 }
local function rot(r) return CFrame.Angles(rad(r[1]), rad(r[2]), rad(r[3])) end
local function pose(a, p)
	a.rootPart.CFrame = CF(p.at) * CF(0, 3 + (p.up or 0), 0) * CFrame.Angles(0, rad(p.yaw or 0), 0)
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
	local f, e = a.face, p.face or "smile"
	for _, n in { "smile", "flat", "sad", "talk", "shock" } do f[n].Visible = n == e end
	f.wide.Visible, f.worry.Visible = e == "shock", e == "sad"
	for i, eye in f.eyes do eye.Visible = e ~= "shock"; eye.Size = UDim2.fromScale(.085, p.blink and .03 or .2) end
end

function S.build(parent, models)
	local root = Instance.new("Folder"); root.Name = "Stage"
	room(root)
	S.mia, S.leo = actor(models.Mia, root), actor(models.Leo, root)
	-- one red glove, and Leo's tag
	local function wear(a, limb, name, size, c0, color)
		local arm = a.model:FindFirstChild(limb)
		local g = part(a.model, name, size, CF(), color, Enum.Material.Fabric); g.Anchored = false; g.Massless = true
		local w = Instance.new("Weld"); w.Part0, w.Part1, w.C0 = arm, g, c0; w.Parent = g
	end
	wear(S.mia, "Right Arm", "Glove", V(1.08, .62, 1.08), CF(0, -.72, 0), RGB(206, 34, 34))
	wear(S.mia, "Right Arm", "GloveCuff", V(1.16, .2, 1.16), CF(0, -.36, 0), RGB(236, 70, 62))
	wear(S.leo, "Left Arm", "TagString", V(1.06, .08, 1.06), CF(0, -.5, 0), RGB(240, 232, 210))
	wear(S.leo, "Left Arm", "Tag", V(.5, .75, .05), CF(.1, -.95, -.56), RGB(246, 226, 170))
	root.Parent = parent
	return root
end

-- ---------------------------------------------------------------- timing
local function ease(t, a, b) local u = math.clamp((t - a) / (b - a), 0, 1); return u * u * (3 - 2 * u) end
local function pop(t, a, b)      -- quick move that goes a little too far and settles
	local u = math.clamp((t - a) / (b - a), 0, 1) - 1
	return 1 + 2.7 * u * u * u + 1.7 * u * u
end
local function mix(a, b, u) return a + (b - a) * u end
local function talking(t) return math.floor(t * 9) % 2 == 0 end
S.CUTS = { 0, 4.2, 6.2, 7.5, 8.7, 10.2, 12.2, 14.3, S.LENGTH }

function S.update(t)
	local mia, leo, eye, look
	local blink = (t % 2.7) < .1
	local shot = 1
	for i, c in S.CUTS do if t >= c then shot = i end end
	leo = { at = V(0, 0, -33.4), yaw = 180, up = -.15, ll = { 88, 0, -6 }, rl = { 88, 0, 6 }, la = { 38, 0, 0 }, ra = { 38, 0, 0 }, head = { -12, 0, 0 }, face = "flat", blink = blink }
	mia = { at = V(0, 0, -20), yaw = 0, blink = blink }
	if shot == 1 then              -- she walks in between the giant shelves
		local s = sin(t * 9)
		leo.at = V(0, 0, 60)          -- Leo stays hidden until later
		mia = { at = V(0, 0, mix(9, -3, t / 4.2)), up = math.abs(sin(t * 9)) * .12, ll = { s * 34, 0, 0 }, rl = { -s * 34, 0, 0 }, la = { -s * 28, 0, 3 }, ra = { s * 28, 0, 3 }, head = { 8, sin(t * 1.7) * 28, 0 } }
		eye, look = V(0, mix(10.5, 8, ease(t, 0, 4.2)), mix(25, 18, t / 4.2)), V(0, 4.6, -10)
	elseif shot == 2 then          -- holds up her one glove
		local u = pop(t, 4.6, 4.95)
		mia = { at = V(0, 0, 4), up = sin(t * 5) * .03, ra = { 158 * u, 0, 4 + 4 * u }, la = { 10, 0, 8 }, head = { 4, -14 * u, 5 * u }, lean = { 0, 0, 2 * u }, face = talking(t) and t < 5.9 and "talk" or "smile", blink = blink }
		eye, look = V(.6, 4.9, 4 - mix(14.4, 13.2, ease(t, 4.2, 6.2))), V(.5, 4.1, 4)
	elseif shot == 3 then
		eye, look = S.TEDDY + V(-mix(6.6, 5.2, ease(t, 6.2, 7.5)), 1.5, .5), S.TEDDY + V(0, 1.15, 0)
	elseif shot == 4 then
		eye, look = S.TEETH + V(mix(7.4, 6, ease(t, 7.5, 8.7)), 1.5, -.5), S.TEETH + V(0, 1.05, 0)
	elseif shot == 5 then
		eye, look = S.HAIR + V(-mix(8.4, 7, ease(t, 8.7, 10.2)), 1.5, .5), S.HAIR + V(0, .62, 0)
	elseif shot == 6 then          -- she freezes: somebody is sitting at the very back
		local u = pop(t, 10.7, 10.95)
		mia = { at = V(-1.4, 0, -14), yaw = -4, head = { 0, mix(30, -4, u), 0 }, la = { 0, 0, 4 + 8 * u }, ra = { 0, 0, 4 + 8 * u }, up = .12 * math.max(0, sin(math.clamp((t - 10.7) / .25, 0, 1) * math.pi)) }
		eye, look = V(.6, 5.6, mix(-1.5, -3, ease(t, 10.2, 12.2))), V(-.1, 3.6, -30)
	elseif shot == 7 then          -- Leo looks up and waves
		local u, w = pop(t, 12.45, 12.75), pop(t, 12.95, 13.2)
		mia.at = V(0, 0, -5)          -- behind the camera
		leo.head = { mix(-26, 2, u), 0, 5 * u }
		leo.ra = { mix(38, 165, w), 0, w * (14 + 12 * sin(t * 13)) }
		leo.face = (t > 12.6 and t < 13.6) and (talking(t) and "talk" or "smile") or (t >= 13.6 and "smile" or "flat")
		eye, look = V(.3, 4.9, mix(-19, -21, ease(t, 12.2, 14.3))), V(.3, 3.9, -33.4)
	else                           -- Mia can't believe it
		local u = pop(t, 14.45, 14.7)
		mia = { at = V(0, 0, -20), yaw = 0, la = { 24 * u, 0, 26 * u }, ra = { 24 * u, 0, 26 * u }, head = { 4 * u, 0, 0 }, lean = { 5 * u, 0, 0 }, up = .25 * math.max(0, sin(math.clamp((t - 14.45) / .3, 0, 1) * math.pi)), face = t > 14.5 and "shock" or "flat" }
		eye, look = V(0, 4.9, -20 - mix(13, 10, ease(t, 14.5, 16))), V(0, mix(3.9, 4.2, ease(t, 14.5, 16)), -20)
	end
	pose(S.mia, mia); pose(S.leo, leo)
	return CFrame.lookAt(eye, look)
end

function S.caption(t)
	for _, l in S.LINES do
		if t >= l[1] and t < l[2] + .1 then
			local words = string.split(l[3], " ")
			local total = 0
			for _, w in words do total += #w + 2 end
			local at = l[1]
			for _, w in words do
				at += (l[2] - l[1]) * (#w + 2) / total
				if t < at then return (string.gsub(w, "[%.,!%?\"]", "")), string.sub(l[3], 1, 1) == "\"" end
			end
		end
	end
	return "", false
end
return S

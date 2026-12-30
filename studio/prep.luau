-- lune run prep.luau <folder with downloaded models>   cleans, scales and centres Roblox store models -> models/<name>.rbxm
local fs, process, roblox = require("@lune/fs"), require("@lune/process"), require("@lune/roblox")
local V, CF, C3 = roblox.Vector3.new, roblox.CFrame.new, roblox.Color3
-- name, store id, scale, turn (degrees), colour boost
local LIST = {
	{ "tudor", 2652184184, .62, 0, 1.35 }, { "cream", 10834246457, .42, 0, 1.15 }, { "stone", 13265875840, .44, 0, 1.3 }, { "cottage", 9532733400, .46, 0, 1.2 }, { "teal", 11883289727, .95, 0, 1.2 },
	{ "stall", 137604415182055, .62, 0, 1.1 }, { "lantern", 75448664979272, 1.05, 0, 1.2 }, { "flags", 114328121653426, 1.5, 0, 1.2 }, { "nightstand", 230308375, 30, 0, 1.2 }, { "broom", 12989682013, 1.35, 0, 1.35 }, { "barrel", 11090194940, .62, 0, 1.3 },
	-- "h12" means: make it 12 studs tall
	{ "chips", 2472105778, "h46", 0, 1 }, { "gum", 1242176621, "h40", 0, 1 }, { "soda", 109029950873008, "h42", 0, 1 }, { "candybar", 39260999, "h12", 0, 1 }, { "cookie", 2623531347, "h9", 0, 1.1 },
	{ "piggy", 92080015426979, "h70", 0, 1.1 }, { "coin", 1564608051, "h14", 0, 1.1 }, { "popcorn", 1369486824, "h1.7", 0, 1 }, { "bulb", 16336184568, "h16", 0, 1 }, { "desk", 17113476226, "h2.6", 0, 1.2 },
	-- the modern town
	{ "flats", 18828737131, "h30", 0, 1.1 }, { "glass", 277678404, "h44", 0, 1.1 }, { "tower", 3362157216, "h50", 0, 1.1 }, { "cafe", 76052540950155, "h14", 0, 1.1 }, { "red", 10368934263, "h32", 0, 1.1 }, { "streetlamp", 17230614412, "h13", 0, 1.1 },
	-- the copy town: a house and a playground
	{ "bed", 3575663179, "h4.2", 0, 1.1 }, { "wardrobe", 1952004781, "h9", 0, 1.1 }, { "table", 335623488, "h3.7", 0, 1.2 }, { "chair", 400628268, "h4.8", 0, 1.2 }, { "stove", 11516204732, "h4.6", 0, 1.1 }, { "fridge", 16953722369, "h7.6", 0, 1.1 }, { "bedlamp", 120914956799165, "h4.8", 0, 1.1 },
	{ "swing", 31021322, "h11", 0, 1.1 }, { "bench", 9717664338, "h3.4", 0, 1.1 }, { "belltower", 78395307593683, "h46", 0, 1.1 }, { "bookshelf", 5960429043, "h8", 0, 1.1 }, { "spaghetti", 130324987, "h.9", 0, 1.1 },
}
-- repaint: from this colour, to that one (bright red roofs, cream and teal walls)
local PAINT = {
	tudor = { { 255, 255, 255, 232, 200, 142 }, { 235, 126, 55, 206, 40, 46 }, { 228, 181, 92, 232, 200, 142 }, { 220, 218, 223, 74, 92, 134 }, { 160, 77, 0, 142, 70, 30 } },
	stone = { { 255, 255, 230, 222, 208, 184 }, { 204, 95, 40, 206, 40, 46 } },
	cottage = { { 255, 255, 235, 220, 204, 172 }, { 255, 154, 136, 206, 40, 46 } },
	cream = { { 255, 255, 203, 224, 212, 176 }, { 104, 75, 58, 176, 62, 44 } },
	teal = { { 209, 112, 49, 62, 146, 156 }, { 139, 227, 255, 206, 214, 214 } },
}
local FIX = {
	gum = { V(80, 32, 110), V(24, 40, 17.6), 0, true }, candybar = { V(32, 47, 73), V(40, 12, 12), 0 }, chips = { V(19, 23, 13), V(34, 46, 18), 0, true },
}
local SKIP = { "LuaSourceContainer", "Camera", "ValueBase", "RemoteEvent", "RemoteFunction", "BindableEvent", "Sound", "JointInstance", "Smoke", "Fire", "Light", "ParticleEmitter", "ClickDetector", "ProximityPrompt", "Constraint", "BodyMover", "TouchTransmitter", "Humanoid", "Folder", "ProceduralModel" }
for _, l in LIST do
	local name, id, k, turn, boost = table.unpack(l)
	local file = process.args[1] .. "/" .. string.format("%d", id) .. ".bin"
	if not fs.isFile(file) then continue end
	local tops = roblox.deserializeModel(fs.readFile(file))
	local m, parts, gone = roblox.Instance.new("Model"), {}, 0
	m.Name = name
	for _, top in tops do
		local all = top:GetDescendants(); table.insert(all, top)
		local function bad(d) for _, c in SKIP do if d:IsA(c) or d.ClassName == c then return true end end return false end
		for _, d in all do if d:IsA("BasePart") then table.insert(parts, d) end end
		for _, d in all do if bad(d) then d.Parent = nil; if d:IsA("LuaSourceContainer") then gone += 1 end end end
	end
	local lo, hi = V(1e9, 1e9, 1e9), V(-1e9, -1e9, -1e9)
	local rot = roblox.CFrame.Angles(0, math.rad(turn), 0)
	for _, p in parts do
		local c, h = rot * p.CFrame, p.Size / 2
		for x = -1, 1, 2 do for y = -1, 1, 2 do for z = -1, 1, 2 do local q = (c * CF(h.X * x, h.Y * y, h.Z * z)).Position; lo, hi = lo:Min(q), hi:Max(q) end end end
	end
	if type(k) == "string" then k = tonumber(k:sub(2)) / (hi.Y - lo.Y) end
	local base = V((lo.X + hi.X) / 2, lo.Y, (lo.Z + hi.Z) / 2)
	for _, p in parts do
		local c = rot * p.CFrame
		p.CFrame = CF((c.Position - base) * k) * (c - c.Position)
		p.Size = p.Size * k
		p.Anchored, p.CanCollide = true, false
		for _, x in p:GetChildren() do if x:IsA("DataModelMesh") then pcall(function() if x.ClassName == "SpecialMesh" and x.MeshType.Name == "FileMesh" then x.Scale = x.Scale * k end; x.Offset = x.Offset * k end) elseif x:IsA("BasePart") then x.Parent = nil end end
		local r, g, b = p.Color.R, p.Color.G, p.Color.B
		local mean = (r + g + b) / 3
		local function f(v) return math.clamp((mean + (v - mean) * 1.25) * boost, 0, 1) end
		p.Color = C3.new(f(r), f(g), f(b))
		for _, q in PAINT[name] or {} do
			if math.abs(p.Color.R * 255 - q[1]) + math.abs(p.Color.G * 255 - q[2]) + math.abs(p.Color.B * 255 - q[3]) < 9 then p.Color = C3.fromRGB(q[4], q[5], q[6]); break end
		end
		p.Parent = m
	end
	local fix = FIX[name]                 -- meshes whose real shape differs from their block
	if fix then local p = parts[1]; p.Size = fix[2]; p.CFrame = CF(0, fix[2].Y / 2, 0) * roblox.CFrame.Angles(0, fix[3], 0); local x = p:FindFirstChildWhichIsA("SpecialMesh"); x.Scale = fix[1]; x.Offset = V(0, 0, 0); if fix[4] then x.TextureId = "" end end
	if name == "red" then for _, q in m:GetChildren() do if math.max(q.Size.X, q.Size.Y, q.Size.Z) < .45 or (q.CFrame.Position.X > 3 and q.Size.Y < 6) then q.Parent = nil end end end     -- lighter: drops specks and what is behind it
	for _, d in m:GetDescendants() do assert(not d:IsA("LuaSourceContainer"), "script left in " .. name) end
	fs.writeFile("models/" .. name .. ".rbxm", roblox.serializeModel({ m }))
	print(name, #parts, "parts, size", (hi - lo) * k, gone, "scripts removed")
end

-- lune run build.luau <scene folder> <out.rbxl> [preview.json]   puts the scripts in a Roblox place; can also list what each shot shows, for a rough preview
local fs, process, roblox, luau, serde = require("@lune/fs"), require("@lune/process"), require("@lune/roblox"), require("@lune/luau"), require("@lune/serde")
local name, out, prev = process.args[1], process.args[2], process.args[3]
local src = {}
for _, n in { "Scene.luau", "Actors.server.luau", "Player.client.luau" } do src[n] = fs.readFile(n == "Scene.luau" and name .. "/" .. n or n); if n == "Scene.luau" and fs.isFile(name .. "/Timing.luau") then src[n] = fs.readFile("kit.luau") .. "\n" .. fs.readFile(name .. "/Timing.luau") .. "\n" .. src[n] end; luau.compile(src[n]) end
local g = roblox.Instance.new("DataModel")
local function add(class, name, source, parent) local s = roblox.Instance.new(class); s.Name = name; s.Source = source; s.Parent = parent end
add("ModuleScript", "Scene", src["Scene.luau"], g:GetService("ReplicatedStorage"))
if src["Scene.luau"]:find("S.NEWFACES = true", 1, true) then add("ModuleScript", "Faces", fs.readFile("faces/Faces.luau"), g:GetService("ReplicatedStorage")) end
add("Script", "Actors", src["Actors.server.luau"], g:GetService("ServerScriptService"))
local box, store = roblox.Instance.new("Folder"), {}
box.Name = "Models"; box.Parent = g:GetService("ReplicatedStorage")
for _, f in fs.readDir("models") do if not src["Scene.luau"]:find('"' .. f:gsub("%.rbxm$", "") .. '"') and not src["Scene.luau"]:find("models." .. f:gsub("%.rbxm$", ""), 1, true) then continue end local m = roblox.deserializeModel(fs.readFile("models/" .. f))[1]; m.Parent = box; store[m.Name] = m end
local sp = roblox.Instance.new("StarterPlayerScripts"); sp.Parent = g:GetService("StarterPlayer")
add("LocalScript", "Film", src["Player.client.luau"], sp)
g:GetService("Players").CharacterAutoLoads = false
local L, C3, E = g:GetService("Lighting"), roblox.Color3, roblox.Enum
L.Technology, L.GlobalShadows, L.Brightness, L.ClockTime, L.GeographicLatitude = E.Technology.Future, true, 1.9, 13.6, 24
L.Ambient, L.OutdoorAmbient, L.EnvironmentDiffuseScale, L.EnvironmentSpecularScale = C3.fromRGB(92, 104, 150), C3.fromRGB(112, 128, 184), .15, .1
g:GetService("Workspace").FallenPartsDestroyHeight = -50000
L.ShadowSoftness, L.ColorShift_Top = .08, C3.fromRGB(0, 0, 0)
L.ExposureCompensation = -.1
local grade = roblox.Instance.new("ColorCorrectionEffect"); grade.Saturation, grade.Contrast, grade.Brightness, grade.Parent = .12, .12, 0, L
local bloom = roblox.Instance.new("BloomEffect"); bloom.Intensity, bloom.Size, bloom.Threshold, bloom.Parent = .1, 16, 3, L
g:GetService("Workspace").StreamingEnabled = false
fs.writeFile(out, roblox.serializePlace(g))
local back = roblox.deserializePlace(fs.readFile(out))
print("place ok:", #back:GetDescendants(), "things;", back:GetService("StarterPlayer"):FindFirstChildWhichIsA("StarterPlayerScripts").Film.ClassName)
if not prev then return end
local R = {}; R.__index = R
function R.new(s) return setmetatable({ s = s }, R) end
function R:NextNumber(a, b) self.s = (self.s * 16807) % 2147483647; return a + (b - a) * (self.s / 2147483647) end
function R:NextInteger(a, b) return math.floor(self:NextNumber(a, b + .9999)) end
local env = { Random = R }
for k, v in roblox :: any do env[k] = v end
local S = luau.load(src["Scene.luau"], { debugName = "Scene", environment = env, injectGlobals = true })()
local people = {}
if S.NEWFACES then S.SHAPES = luau.load(fs.readFile("faces/Faces.luau"))() end
for n in S.CAST do people[n] = S.plainRig(n) end
local stage = S.build(roblox.Instance.new("Folder"), people, store)
local function nums(cf) return { cf:GetComponents() } end
local function dump(t)
	local cam, fov = S.update(t)
	local all = S.everyone or { S.kid, S.judge, S.sleeper }
	for _, a in S.crowd do if not S.everyone then table.insert(all, a) end end
	for _, a in all do       -- work out where the joints put each limb
		local todo = {}
		for _, d in a.model:GetDescendants() do if d.ClassName == "Motor6D" or d.ClassName == "Weld" then table.insert(todo, d) end end
		local done = { [a.rootPart.Name] = true }
		for _ = 1, 4 do for _, j in todo do if done[j.Part0.Name] then j.Part1.CFrame = j.Part0.CFrame * j.C0 * j.C1:Inverse(); done[j.Part1.Name] = true end end end
	end
	local parts = {}
	for _, p in stage:GetDescendants() do
		if p:IsA("BasePart") and (p.CFrame.Position - cam.Position).Magnitude < 2500 and (p.Transparency < 1 or p.Name == "Writing" or p.Name:sub(1, 9) == "FacePlate") then
			local q = { n = p.Name, cf = nums(p.CFrame), s = { p.Size.X, p.Size.Y, p.Size.Z }, c = { p.Color.R, p.Color.G, p.Color.B }, a = p.Transparency, k = p.ClassName == "Part" and p.Shape.Name or p.ClassName, gui = {} }
			local m = p:FindFirstChildWhichIsA("SpecialMesh"); if m then q.k = m.MeshType.Name end
			local fd = p.Name == "Head" and not S.NEWFACES and p:FindFirstChildWhichIsA("Decal"); if fd then q.face = fd.Texture:match("%d+") end
			local gui = p:FindFirstChildWhichIsA("SurfaceGui"); for _, x in p:GetChildren() do if x.Name == "FaceDrawing" and x.Enabled then gui = x end end
			if gui and gui.Enabled then for _, f in gui:GetDescendants() do
				if f.ClassName == "TextLabel" then q.text = f.MaxVisibleGraphemes and f.MaxVisibleGraphemes >= 0 and f.Text:sub(1, f.MaxVisibleGraphemes) or f.Text; q.ink = { f.TextColor3.R, f.TextColor3.G, f.TextColor3.B }
				elseif f.ClassName == "Frame" and f.BackgroundTransparency < 1 and f.Visible and (f.Parent.ClassName ~= "Frame" or f.Parent.Visible) then
					table.insert(q.gui, { f.Position.X.Scale, f.Position.Y.Scale, f.Size.X.Scale, f.Size.Y.Scale, f.Rotation, f.BackgroundColor3.R, f.BackgroundColor3.G, f.BackgroundColor3.B, f.ZIndex, f:FindFirstChildWhichIsA("UICorner") and 1 or 0 }) end
			end end
			table.sort(q.gui, function(a, b) return a[9] < b[9] end)
			for _, x in q.gui do if p.Name:sub(1, 9) == "FacePlate" then x[9] = x[10] else x[9] = nil end; x[10] = nil end
			table.insert(parts, q)
		end
	end
	return { t = t, cam = nums(cam), fov = fov or S.FOV, cap = (S.caption(t)), fog = S.moodProps and { S.moodProps.FogColor.R, S.moodProps.FogColor.G, S.moodProps.FogColor.B, S.moodProps.FogStart, S.moodProps.FogEnd } or nil, parts = parts }
end
local frames = {}
local movie = process.args[4]       -- a folder: also write every moment at 12 pictures a second
if movie then for i = 0, S.LENGTH * 12 - 1 do fs.writeFile(string.format("%s/%04d.json", movie, i), serde.encode("json", { dump(i / 12) })) end end
local at = tonumber(process.env.AT or "")          -- how far into every shot to look
if at then for i, a in S.STARTS do S.LOOK[i] = a + ((S.STARTS[i + 1] or S.LENGTH) - a) * at end end
for _, t in S.LOOK do table.insert(frames, dump(t)) end
for i = 0, S.LENGTH * 20 do S.update(i / 20.01); S.caption(i / 20) end
fs.writeFile(prev, serde.encode("json", frames))
print("preview ok")

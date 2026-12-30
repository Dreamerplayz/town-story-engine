-- lune run build.luau <out.rbxl> [preview.json]   puts the scripts in a Roblox place; can also list what each shot shows, for a rough preview
local fs, process, roblox, luau, serde = require("@lune/fs"), require("@lune/process"), require("@lune/roblox"), require("@lune/luau"), require("@lune/serde")
local out, prev = process.args[1], process.args[2]
local src = {}
for _, n in { "Scene.luau", "Actors.server.luau", "Player.client.luau" } do src[n] = fs.readFile(n); luau.compile(src[n]) end
local g = roblox.Instance.new("DataModel")
local function add(class, name, source, parent) local s = roblox.Instance.new(class); s.Name = name; s.Source = source; s.Parent = parent end
add("ModuleScript", "Scene", src["Scene.luau"], g:GetService("ReplicatedStorage"))
add("Script", "Actors", src["Actors.server.luau"], g:GetService("ServerScriptService"))
local sp = roblox.Instance.new("StarterPlayerScripts"); sp.Parent = g:GetService("StarterPlayer")
add("LocalScript", "Film", src["Player.client.luau"], sp)
g:GetService("Players").CharacterAutoLoads = false
local L, C3, E = g:GetService("Lighting"), roblox.Color3, roblox.Enum
L.Technology, L.GlobalShadows, L.Brightness, L.ClockTime = E.Technology.Future, true, 1, 14
L.Ambient, L.OutdoorAmbient, L.EnvironmentDiffuseScale, L.EnvironmentSpecularScale = C3.fromRGB(128, 112, 98), C3.fromRGB(110, 100, 92), .3, .1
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
local stage = S.build(roblox.Instance.new("Folder"), { Mia = S.plainRig("Mia"), Leo = S.plainRig("Leo") })
local function nums(cf) return { cf:GetComponents() } end
local function dump(t)
	local cam = S.update(t)
	for _, a in { S.mia, S.leo } do       -- work out where the joints put each limb
		local todo = {}
		for _, d in a.model:GetDescendants() do if d.ClassName == "Motor6D" or d.ClassName == "Weld" then table.insert(todo, d) end end
		local done = { [a.rootPart.Name] = true }
		for _ = 1, 5 do for _, j in todo do if done[j.Part0.Name] then j.Part1.CFrame = j.Part0.CFrame * j.C0 * j.C1:Inverse(); done[j.Part1.Name] = true end end end
	end
	local parts = {}
	for _, p in stage:GetDescendants() do
		if p.ClassName == "Part" then
			local q = { n = p.Name, cf = nums(p.CFrame), s = { p.Size.X, p.Size.Y, p.Size.Z }, c = { p.Color.R, p.Color.G, p.Color.B }, a = p.Transparency, k = p.Shape.Name, gui = {} }
			local m = p:FindFirstChildWhichIsA("SpecialMesh"); if m then q.k = m.MeshType.Name end
			local gui = p:FindFirstChildWhichIsA("SurfaceGui")
			if gui then for _, f in gui:GetDescendants() do
				if f.ClassName == "TextLabel" then q.text = f.Text; q.ink = { f.TextColor3.R, f.TextColor3.G, f.TextColor3.B }
				elseif f.ClassName == "Frame" and f.BackgroundTransparency < 1 and f.Visible and (f.Parent.ClassName ~= "Frame" or f.Parent.Visible) then
					table.insert(q.gui, { f.Position.X.Scale, f.Position.Y.Scale, f.Size.X.Scale, f.Size.Y.Scale, f.Rotation, f.BackgroundColor3.R, f.BackgroundColor3.G, f.BackgroundColor3.B, f.ZIndex }) end
			end end
			table.sort(q.gui, function(a, b) return a[9] < b[9] end)
			for _, x in q.gui do x[9] = nil end
			table.insert(parts, q)
		end
	end
	return { t = t, cam = nums(cam), cap = (S.caption(t)), parts = parts }
end
local frames = {}
for _, t in { .4, 3.4, 5.6, 7.2, 8.3, 9.7, 11.5, 13.4, 15.6 } do table.insert(frames, dump(t)) end
for i = 0, 960 do S.update(i / 60.01); S.caption(i / 60) end
fs.writeFile(prev, serde.encode("json", frames))
print("preview ok")

-- 1. Warm-up: the whole scene, quickly, so everything loads. 2. "Start recording now!" 10 to 1. 3. The scene 3 times slower, no captions, no mouse arrow.
-- It all runs by itself. R goes back to step 2. Claude speeds the recording up again, so a slow computer still gives a smooth video.
local RS, Run, Input, Gui = game:GetService("ReplicatedStorage"), game:GetService("RunService"), game:GetService("UserInputService"), game:GetService("StarterGui")
local Scene = require(RS:WaitForChild("Scene"))
pcall(function() Gui:SetCoreGuiEnabled(Enum.CoreGuiType.All, false) end)
pcall(function() Gui:SetCore("TopbarEnabled", false) end)

local screen = Instance.new("ScreenGui")
screen.IgnoreGuiInset, screen.ResetOnSpawn, screen.Name = true, false, "Film"
screen.Parent = game:GetService("Players").LocalPlayer:WaitForChild("PlayerGui")
local frame = Instance.new("Frame")      -- the tall 9:16 picture in the middle
frame.AnchorPoint, frame.Position, frame.Size, frame.BackgroundTransparency = Vector2.new(.5, .5), UDim2.fromScale(.5, .5), UDim2.fromScale(1, 1), 1
local ratio = Instance.new("UIAspectRatioConstraint"); ratio.AspectRatio = 9 / 16; ratio.Parent = frame
frame.Parent = screen
for side = 0, 1 do                       -- black on both sides
	local b = Instance.new("Frame")
	b.AnchorPoint, b.Position, b.Size = Vector2.new(1 - side, 0), UDim2.fromScale(side, 0), UDim2.fromScale(8, 1)
	b.BackgroundColor3, b.BorderSizePixel, b.Parent = Color3.new(0, 0, 0), 0, frame
end
local function label(y, h, shadow)
	local l = Instance.new("TextLabel")
	l.AnchorPoint, l.Position, l.Size, l.BackgroundTransparency = Vector2.new(.5, .5), UDim2.fromScale(.5 + (shadow and .004 or 0), y + (shadow and .004 or 0)), UDim2.fromScale(1.2, h), 1
	l.TextColor3, l.Text, l.Parent = shadow and Color3.fromRGB(8, 14, 34) or Color3.new(1, 1, 1), "", frame
	l.FontFace = Font.new("rbxasset://fonts/families/Montserrat.json", Enum.FontWeight.Heavy)
	local s = Instance.new("UIStroke"); s.Color, s.LineJoinMode, s.Parent = Color3.fromRGB(8, 14, 34), Enum.LineJoinMode.Round, l
	return l, s
end
local under, underLine = label(.742, .06, true)
local caption, line = label(.742, .06)
local shine = Instance.new("UIGradient")      -- white light sliding over light blue letters
local BLUE, WHITE = Color3.fromRGB(116, 186, 250), Color3.fromRGB(246, 250, 255)
shine.Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, BLUE), ColorSequenceKeypoint.new(.38, BLUE), ColorSequenceKeypoint.new(.5, WHITE), ColorSequenceKeypoint.new(.62, BLUE), ColorSequenceKeypoint.new(1, BLUE) })
shine.Parent = caption
local big, bigLine = label(.45, .12)

big.Text = Scene.VERSION and "Loading " .. Scene.VERSION or "Loading"
local actors = RS:WaitForChild("Actors", 60)
local models = {}
for name in Scene.CAST do      -- Roblox sends the clothes; this gets everybody ready
	local m = actors and actors:FindFirstChild(name)
	models[name] = m and m:Clone() or Scene.plainRig(name)
	local h = models[name]:FindFirstChildWhichIsA("Humanoid")
	if h then
		h.DisplayDistanceType, h.HealthDisplayType = Enum.HumanoidDisplayDistanceType.None, Enum.HumanoidHealthDisplayType.AlwaysOff
		pcall(function() h.EvaluateStateMachine = false end)
	end
end
local store = {}
for _, m in RS:WaitForChild("Models"):GetChildren() do store[m.Name] = m end
-- our own faces: unpack the drawings into pictures (if Studio says no, the old Roblox faces are used)
local pack = RS:FindFirstChild("Faces")
if pack then
	local AS, LETTERS = game:GetService("AssetService"), {}
	for i = 1, 64 do LETTERS[("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"):byte(i)] = i - 1 end
	Scene.PICTURES = {}
	for name, q in require(pack) do
		local ok, why = pcall(function()
			local size, colors, run = 256, {}, q[2]
			for i = 1, #q[1], 8 do
				local r, g, b, a = tonumber(q[1]:sub(i, i + 1), 16), tonumber(q[1]:sub(i + 2, i + 3), 16), tonumber(q[1]:sub(i + 4, i + 5), 16), tonumber(q[1]:sub(i + 6, i + 7), 16)
				table.insert(colors, r + g * 256 + b * 65536 + a * 16777216)
			end
			local data, at = buffer.create(size * size * 4), 0
			for i = 1, #run, 3 do
				local c, n = colors[LETTERS[run:byte(i)] + 1], LETTERS[run:byte(i + 1)] * 64 + LETTERS[run:byte(i + 2)]
				for _ = 1, n do buffer.writeu32(data, at, c); at += 4 end
			end
			local image = AS:CreateEditableImage({ Size = Vector2.new(size, size) })
			image:WritePixelsBuffer(Vector2.zero, Vector2.new(size, size), data)
			Scene.PICTURES[name] = Content.fromObject(image)
		end)
		if not ok then warn("Using the old faces: " .. tostring(why)); Scene.PICTURES = nil; break end
	end
end
local stage = Scene.build(workspace, models, store)
local load = { stage }
for _, id in Scene.FACES do local d = Instance.new("Decal"); d.Texture = "rbxassetid://" .. string.format("%d", id); table.insert(load, d) end
pcall(function() game:GetService("ContentProvider"):PreloadAsync(load) end)

local Lighting = game:GetService("Lighting")
local dof, mood = Instance.new("DepthOfFieldEffect"), Instance.new("ColorCorrectionEffect")
for k, v in Scene.LIGHT or {} do Lighting[k] = v end
dof.Enabled, dof.FarIntensity, dof.NearIntensity, dof.Parent, mood.Parent = false, .14, .06, Lighting, Lighting
local cam, start = workspace.CurrentCamera, os.clock()
local SLOW, FAST, slow = 3, 3, false
local function record() start, slow = os.clock() + 10, true end
Input.InputBegan:Connect(function(k) if k.KeyCode == Enum.KeyCode.R then record() end end)
Run:BindToRenderStep("Film", Enum.RenderPriority.Camera.Value + 1, function()
	local t = os.clock() - start
	if not slow and t * FAST > Scene.LENGTH then record(); t = -10 end
	if t > 0 then t = slow and t / SLOW or t * FAST end
	local over = slow and t > Scene.LENGTH + .4
	big.Text = t < 0 and "Start recording now! " .. math.ceil(-t) or not slow and "Warming up, wait..." or over and "Done! Stop recording" or ""
	Input.MouseIconEnabled = not slow or t < 0 or over
	t = math.clamp(t, 0, Scene.LENGTH - .001)
	local cf, fov, focus, tint = Scene.update(t)
	if Scene.clock and Lighting.ClockTime ~= Scene.clock then Lighting.ClockTime = Scene.clock end
	cam.CameraType, cam.FieldOfView, cam.CFrame = Enum.CameraType.Scriptable, fov or Scene.FOV, cf
	if focus then dof.Enabled, dof.FocusDistance, dof.InFocusRadius = true, focus, math.max(10, focus * .9) end
	mood.TintColor, mood.Saturation, mood.Brightness = tint and tint[1] or Color3.new(1, 1, 1), tint and tint[2] or 0, tint and tint[3] or 0
	local h = frame.AbsoluteSize.Y
	big.TextSize = h * .06
	line.Thickness, underLine.Thickness, bigLine.Thickness = h * .0055, h * .0055, h * .005
	caption.Text = ""      -- drawn on afterwards
	under.Text = caption.Text
	local size = h * .047
	caption.TextSize = size
	if caption.TextBounds.X > frame.AbsoluteSize.X * .95 then size *= frame.AbsoluteSize.X * .95 / caption.TextBounds.X end      -- long ones shrink to fit
	caption.TextSize, under.TextSize = size, size
	local half = caption.TextBounds.X / math.max(1, caption.AbsoluteSize.X) / 2
	shine.Offset = Vector2.new(math.sin(t * 4.2) * half * .8, 0)
end)

-- Plays the scene. Press R to play it again.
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
local function label(y, h)
	local l = Instance.new("TextLabel")
	l.AnchorPoint, l.Position, l.Size, l.BackgroundTransparency = Vector2.new(.5, .5), UDim2.fromScale(.5, y), UDim2.fromScale(.9, h), 1
	l.Font, l.TextScaled, l.TextColor3, l.Text, l.Parent = Enum.Font.ArialBold, true, Color3.fromRGB(248, 247, 243), "", frame
	local s = Instance.new("UIStroke"); s.Thickness, s.Color, s.Parent = 3, Color3.fromRGB(42, 38, 34), l
	return l
end
local caption, big = label(.722, .042), label(.45, .12)

big.Text = "Loading"
local actors = RS:WaitForChild("Actors", 40)
local models = {}
for name in Scene.CAST do
	local m = actors and actors:FindFirstChild(name)
	models[name] = m and m:Clone() or Scene.plainRig(name)
	local h = models[name]:FindFirstChildWhichIsA("Humanoid")
	if h then
		h.DisplayDistanceType, h.HealthDisplayType = Enum.HumanoidDisplayDistanceType.None, Enum.HumanoidHealthDisplayType.AlwaysOff
		pcall(function() h.EvaluateStateMachine = false end)
	end
end
local stage = Scene.build(workspace, models)
pcall(function() game:GetService("ContentProvider"):PreloadAsync({ stage }) end)

local cam, start = workspace.CurrentCamera, os.clock() + 3
Input.InputBegan:Connect(function(k) if k.KeyCode == Enum.KeyCode.R then start = os.clock() + 3 end end)
Run:BindToRenderStep("Film", Enum.RenderPriority.Camera.Value + 1, function()
	local t = os.clock() - start
	big.Text = t < 0 and tostring(math.ceil(-t)) or (t > Scene.LENGTH + 1 and "Press R to play again" or "")
	t = math.clamp(t, 0, Scene.LENGTH - .001)
	cam.CameraType, cam.FieldOfView, cam.CFrame = Enum.CameraType.Scriptable, Scene.FOV, Scene.update(t)
	local word, said = "", false
	if big.Text == "" then word, said = Scene.caption(t) end
	caption.Text, caption.TextColor3 = word, said and Color3.fromRGB(255, 150, 138) or Color3.fromRGB(248, 247, 243)
end)

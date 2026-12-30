-- Asks Roblox for every actor in their real catalogue clothes, hair and scarves. If one can't be sent, a plain one is used.
local Players, RS = game:GetService("Players"), game:GetService("ReplicatedStorage")
local Scene = require(RS:WaitForChild("Scene"))
local box = Instance.new("Folder")
box.Name = "Actors"
local function make(c, extras)
	local d = Instance.new("HumanoidDescription")
	d.Shirt, d.Pants = c.shirt, c.pants
	if extras then
		if c.hair then d.HairAccessory = string.format("%d", c.hair) end
		if c.hat then d.HatAccessory = type(c.hat) == "string" and c.hat or string.format("%d", c.hat) end
		if c.neck then d.NeckAccessory = string.format("%d", c.neck) end
	end
	for _, k in { "HeadColor", "TorsoColor", "LeftArmColor", "RightArmColor", "LeftLegColor", "RightLegColor" } do d[k] = c.skin end
	return Players:CreateHumanoidModelFromDescriptionAsync(d, Enum.HumanoidRigType.R6)
end
local left = 0
for name, c in Scene.CAST do
	left += 1
	task.spawn(function()
		local ok, model = pcall(make, c, true)
		if not ok then warn(name .. ": " .. tostring(model)); ok, model = pcall(make, c, false) end
		if ok and model and model:FindFirstChild("Torso") then
			for _, x in model:GetDescendants() do if x:IsA("LuaSourceContainer") then x:Destroy() end end
			model.Name = name
			local root = model:FindFirstChild("HumanoidRootPart"); if root then root.Anchored = true end
			if c.scale then model:ScaleTo(c.scale) end
			model.Parent = box
		else warn("Using a plain actor for " .. name .. ": " .. tostring(model)) end
		left -= 1
	end)
end
local stop = os.clock() + 30
while left > 0 and os.clock() < stop do task.wait(.1) end
box.Parent = RS

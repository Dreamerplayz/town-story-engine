-- Asks Roblox for the actors in their real clothes and hair. If that fails, the scene uses plain ones.
local Players, RS = game:GetService("Players"), game:GetService("ReplicatedStorage")
local Scene = require(RS:WaitForChild("Scene"))
local box = Instance.new("Folder")
box.Name = "Actors"
for name, c in Scene.CAST do
	local ok, model = pcall(function()
		local d = Instance.new("HumanoidDescription")
		d.HairAccessory, d.Shirt, d.Pants = tostring(c.hair), c.shirt, c.pants
		for _, k in { "HeadColor", "TorsoColor", "LeftArmColor", "RightArmColor", "LeftLegColor", "RightLegColor" } do d[k] = Scene.SKIN end
		return Players:CreateHumanoidModelFromDescriptionAsync(d, Enum.HumanoidRigType.R6)
	end)
	if ok and model and model:FindFirstChild("Torso") then
		for _, x in model:GetDescendants() do
			if x:IsA("LuaSourceContainer") then x:Destroy()
			elseif x:IsA("Accessory") and x:FindFirstChild("Handle") then      -- plain coloured hair, like the reference
				local h = x.Handle
				local s = h:FindFirstChildWhichIsA("SurfaceAppearance"); if s then s:Destroy() end
				local m = h:FindFirstChildWhichIsA("SpecialMesh")
				if m then m.TextureId = "" elseif h:IsA("MeshPart") then h.TextureID = "" end
				h.Color = c.hairColor
			end
		end
		model.Name = name
		local root = model:FindFirstChild("HumanoidRootPart"); if root then root.Anchored = true end
		model.Parent = box
	else
		warn("Using a plain actor for " .. name .. ": " .. tostring(model))
	end
end
box.Parent = RS

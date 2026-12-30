Roblox Studio versions of the videos.
- `<scene>/Scene.luau`: set, cast (catalogue ids), faces (catalogue face ids, swapped to talk), poses, cameras, captions.
- `Actors.server.luau` asks Roblox for the real outfits. `Player.client.luau` plays the scene (R = again).
- `prep.luau <folder>` cleans downloaded store models (removes every script) into `models/` (not in git; ids are in the file).
- `lune run build.luau fan <out.rbxl> [preview.json]` makes the place. `preview.py` is only a rough check of framing, never the video.

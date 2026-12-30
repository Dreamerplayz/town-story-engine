Roblox Studio versions of the videos.
- `<scene>/Scene.luau`: set, cast (catalogue ids), faces (catalogue face ids, swapped to talk), poses, cameras, captions.
- `Actors.server.luau` asks Roblox for the real outfits. `Player.client.luau` plays the scene (R = again).
- `prep.luau <folder>` cleans downloaded store models (removes every script) into `models/` (not in git; ids are in the file).
- `lune run build.luau fan <out.rbxl> [preview.json]` makes the place. `preview.py` is only a rough check of framing, never the video.
- `kit.luau` holds the shared helpers; it is put in front of any scene that has a `Timing.luau`.
- `python3 timing.py <timings.json> vending` turns a voice's timing into `vending/Timing.luau` (line times + captions). Every shot in `vending/Scene.luau` hangs on a line, so a new voice moves all shots by itself.
- `AT=.5 lune run build.luau vending …` previews every shot halfway through (0 = its start, 1 = its end).

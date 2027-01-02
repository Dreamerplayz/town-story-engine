# Town Story Engine: read this first

This folder makes vertical "In this town..." Roblox-style story Shorts (about 30-150 s): blocky characters in real
Roblox clothing, bouncy animation, a cut every second or two, one-word captions and a narrator. Blender draws the
pictures; Python does everything else. It all runs on the user's own computer, free, except Claude itself.

## Who you are talking to

Most people using this folder are beginners: often young, often new to coding and to the terminal. So:

- Talk like a friendly, patient teacher. Short sentences. Plain words. No jargon (say "the program that draws the
  video", not "the renderer"; say "a window where you type commands", not "a shell").
- One step at a time. Say what you are doing and why in one line, then do it.
- Do the work for them. Never tell them to type a command you could run yourself. Only ask them to do what you
  can't: click an installer, sign in to a website, approve a permission, paste their own key into keys.env.
- Never ask them to paste a password, key or cookie into the chat. Keys go in `keys.env` only.
- When something fails, don't dump the error on them. Explain in one sentence, fix it, and carry on.
- Celebrate when the video is done and tell them exactly where the file is.

## Skills (use them)

| when the user... | use skill |
|---|---|
| is new, says "set me up", "get started", "install", "does it work?", or anything fails because something is missing | `setup` |
| wants a video, has an idea or a script, says "make a video" | `make-town-video` |
| wants ideas, a script, a hook or a title | `town-story-scripts` |
| wants a new character, different clothes, their own avatar | `new-character` |

If `settings.json` does not exist yet, the user has not been set up: start with the `setup` skill before anything else.

## The commands (you run these)

```
python setup_check.py [--fix]                        is everything installed? (--fix installs what's missing)
python make_video.py demo                            the built-in test video
python make_video.py cast                            who can be in a video (picture: assets/cast_lineup.jpg)
python make_video.py new <name> --text "script..."   start a video
python make_video.py voice <name> --target <sec>     narration (free voice by default) + word timings
python make_video.py check <name>                    finds staging problems: fix every one
python make_video.py preview <name>                  quick low-res render + contact sheets to look at
python make_video.py final <name>                    full 1080x1920 -> bounce/clips/<name>/out.mp4
python new_character.py ...                          make a character (see CHARACTERS.md)
```

## Rules for every video (the house style)

Full rules: **bounce/STORY_PIPELINE.md**. Read it before staging a video. The main ones:

- **Hook:** the rule is visible and something big moves in the first second.
- **Places:** every line plays in the place it names; backgrounds have extras (`life`); no shot over 3 s.
- **The picture shows what the line says:** every object, place and action a line names is on screen. `check`
  enforces it.
- **No overlaps, no back-of-head shots, nothing blocked or tiny.** `check` reports all of it.
- **Big towns, always (the user's wish):** every new town is about as big as the one in `studio/nosleep/nlib.py`: a real town with a busy centre, curvy neighbourhood roads, hundreds of houses, landmarks and lots of different people (about 50). Reuse that builder, but give each town its own look.
- If the user gives their own script, use it word for word unless they ask for changes.
- You cannot hear the audio. Say so, and ask the user to listen to the voice and music.

## Map

| path | what |
|---|---|
| `make_video.py` | the one command |
| `setup_check.py` | checks and installs everything |
| `settings.json` / `keys.env` | the user's choices (voice etc.) / their private keys (never print these) |
| `audio_tools/make_voice.py` | voices: edge (free, default), kokoro (free, offline), elevenlabs (key) |
| `new_character.py`, `CHARACTERS.md` | making characters |
| `bounce/STORY_PIPELINE.md` | all staging rules, sets, verbs, props, checks |
| `bounce/tools/plan_story.py` | plan.json format (docstring) -> animated segments |
| `bounce/render/`, `bounce/render/setlib/` | sets (built-in and saved) |
| `examples/demo/` | the smallest complete example (script.txt + plan.json) |
| `assets/` | characters, set models, sounds, textures, fonts |

## Style from now on (the user's choice, Dec 2026)
- Videos are made in **Roblox Studio** (`studio/`), with everything taken directly from Roblox: catalogue faces, clothes, hair and accessories, store models, joint animation. No drawn faces or painted clothes.
- Characters talk by swapping real catalogue faces. Look: bright colours, hard shadows, a cut about every 2 seconds, captions of 1-4 words in white and light blue capitals.
- Studio can't run here: the user opens the place, records it, and sends the recording. Remove scripts from every store model.

## Characters (the user's rules, Dec 2026)
- **Mascot / main character of the videos:** a kid in a yellow raincoat (shirt 14919932951), dark jeans (16776413771) and a big-eyed frog hat (124401168038606). Nobody else gets a frog hat or a yellow raincoat.
- Everybody is unique: no copies of a person, no hairstyle used twice, no outfit used twice.
- Never use the bacon hair or the old default hairs (63690008, 376548738, 62724852).
- Modern look: modern clothes, hair and buildings. Pick hair that leaves both eyes clear.
- `studio/cast/`: `dress.py` + `look.py` draw everybody in their real items, to check before sending (they still point at a scratch folder).

## Faces for the NEXT story (the user's pick, Dec 2026)
The user sent a sheet of 33 faces from Roblox shorts and wants that style from the next story on (not the vending machine one, unless they ask).
- Style: thick black lines, big tall oval eyes, heavy moving eyebrows, big simple mouths, red tongue inside open mouths.
- Moods wanted: sad frown, laugh (^ ^ eyes), unsure (flat mouth), shocked (white eyes with outline), scared, happy open mouth, scream, sad with blush, crying (blue tears), white-eyed sad, yell and rage (white eyes, huge mouth, slanted brows), wobbly "m" mouth (sorry), talking, wink, smile, surprised, meh (small o), smirk, smug, worried with tears, angry o.
- Done: `studio/faces/draw.py` draws 49 faces in this style and packs them in `Faces.luau`; `kit.luau` shows them as Frames on three see-through plates in front of each head, so the user uploads nothing. (Pictures made from an EditableImage stayed blank in the user's Studio: don't use that.) A scene switches them on with `S.NEWFACES = true`. Check in the first V2 screenshot or recording that they show up.
- One set of mouths per mood, so characters can talk while staying angry, sad and so on.

## Voice (the user's pick, Dec 2026)
- The user records with ElevenLabs (Adam) and likes it 1.3x higher. Do it by playing the untouched recording 1.3x faster (`asetrate`), never by cutting pauses and pitch-shifting: that sounded choppy. `studio/voice_cut.py 99 99 1.3` makes the matching timings.
- So ask for a recording about 1.3x longer than the video should be (90 s video = about 1:57).

## Where we are (keep this up to date, so a new chat can carry on)
- **How a video gets made now:** idea -> script together -> user makes the voice in ElevenLabs -> Claude times the scene to it and builds the Roblox place -> user opens it in Studio, presses Play, records the screen (Windows + Alt + R, then R in the game) and uploads it -> Claude crops the 9:16 middle, adds voice, song and sound effects -> final video.
- The user calls the Studio file by its version. Raise `S.VERSION` each time and put the file in `studio/download/`, then give the GitHub link.
- **Vending machine short:** finished and sent, made from the user's slow motion recording (Version 9). `studio/vending/sounds.py <voice.wav> <folder>` makes the soundtrack, `studio/finish.py` turns the recording into the final picture. The slow motion way worked very well: use it for every story.
- Finished: The Substitute parts 1 and 2 (Blender style). Stopped: the ceiling fan test.
- Not kept on GitHub: the user's voice files and songs (their song is "Numbers", ask for it again if `assets/music/` is empty) and `studio/models/` (get them again with `prep.luau`, ids are inside).
- **Finished: The Town Where Nobody Sleeps** (the page shows its red last line only at the reveal; keep writing in pictures clear of the captions at 74% of the height; 171.1 s, made with the real voice; post it BEFORE The Voice in the Sky; how it was made follows, the old "voice is missing" notes are done) (`studio/nosleep/lines.txt`), a normal "In this town" video with a sad ending (the user's wish). The user said start making it, and wants the town WAY bigger (a real town, not just a grid, lots of houses) with more people; up to 10 hours of drawing is fine. The mp3 they sent was the old Voice in the Sky one (same file), so the right voice is still missing. Built: `clothes.py` then `people.py` (normal python, makes clothes in scratchpad `ns/`), `nlib.py` (big town: streets, shops, flats, 438 houses on curvy roads, lake, Ferris wheel, coffee-cup tower, swing hill, 26 townspeople + 26 far away ones, Grandpa, dog mailman, moods day/dusk/night/dawn), `fast.py` (quick shapes), `design.py`. `notes.py` = both sides of Grandpa's note. `film.py` = 100 scenes, each with its own clock, drawn about 25% longer than a guess of the voice (the user can't send the voice yet and asked to start without it); pictures in scratchpad `ns/f/<scene>/`, started by `ns/full.sh` (uses a frozen copy in `ns/run_`). When the voice comes: speed 1.15x, match the words, `cut.py` lines the scenes up with it and says which scenes need more pictures; redraw the last scene (its fade follows the guess), then `sounds.py <pictures> <timings.json> <voice.wav> <out>` (sounds belong to scenes, so they follow the voice by themselves; song = `assets/music/nosleep.*`, else voice_sky's), `studio/globe/finish.py`, send. `when.py` = scene changes land on the spoken words. Cutter and sounds were tested with guessed timing and an old voice. Twist: Grandpa swapped bodies on purpose to run one more time. At the very end a Recursion happens (his street turns into paper, clay, pixels) but he doesn't know what it is and the word is never said; a mysterious door appears behind the swing and he goes in (the user's idea). The last line is the first line of The Voice in the Sky, so that video comes right after. The lines before that connect to the Narrator without naming him (the note is a page ripped from his book; a page turns in the clouds). Hide small clues in the pictures: a book-shaped cloud, a purple door far away, ink eyes in the sky for a moment.
- **Put off by the user until later: The First Recursion** (`studio/recursion1/lines.txt`), video 2 of the connected story: the Tall One's town + the Snow Globe. Script written, the user wants more normal "In this town" videos first. Twist: the Narrator is the one shaking the globe; the kid doesn't conquer the towns, he saves them in his pocket, and he stole the Narrator's pen. After it: Copy Town + vending machine.
- **FINISHED and sent: The Voice in the Sky** (`studio/voice_sky/`), first video of the user's connected story: the frog kid is sent through worlds to conquer the towns. The narrator's voice IS a character, the Narrator (star coat, book for a face, ink eyes on the pages); he sends the kid into "Recursions" (worlds that crashed together; the user's word, don't say "blends", and don't name Roblox Studio or Claude in the story). Twist: each town he beats is ERASED, his own name is last. Next video: the Tall One's town with deep snow (Tall One + Snow Globe). Later maybe a Roblox game. Script approved (`lines.txt`), Adam voice in (1.15x, 150.1 s, every word matched), song Numbers unless they say otherwise. Drawn here in Blender like The Snow Globe: `vlib.py` (green town, Narrator, clay world; loads globe/lib.py), `pages.py` (book face pictures, run first), `style.py` (paper, pixel and comic worlds made from a picture of the kid), `design.py`. Design approved ("Love it, animate it"). `props.py` = things (doors, bus, Tall One...), `film.py` = 101 shots, `styl.py` = finishes the drawn-style pictures, `sounds.py`; the finishing script is `studio/globe/finish.py`. Final: 4503 pictures, 576x1024, 5 samples, 30 a second, 150.1 s, about 5 hours with two programs at once. 
- **FINISHED and sent: The Snow Globe** (`studio/globe/`). Made completely here in Blender with path traced light: nothing for the user to record. The user gave full creative freedom; wishes: their Adam voice (received, 1.15x, 101 s, timings in `ref_style/build/globe/timings.json`), song Numbers (`assets/music/globe.mp3`), the frog kid, top-notch shaders. `lib.py` = characters (real Roblox clothes, hair, faces), village, bedroom, light, camera; `film.py` = 66 shots, a function of time (`-- <folder> <width> <samples> shots <0-1> <all or list> <part> <parts>` for one preview per shot, `-- <folder> <width> <samples> <fps> <part> <parts>` for every picture; it skips finished pictures, so it can be restarted); `sheet.py` = contact sheet; `sounds.py` = sound effects and mix. About 2 s a picture at 400 wide with 5 samples. The town in the globe and the bedroom around the town are the same models at two sizes (1:59). Final: 3039 pictures, 576x1024, 5 samples, 30 a second, about 3 hours with two programs at once; then `finish.py <pictures> <timings.json> <out.mp4> <first> <last> 30` (bigger, glow, captions) in two halves, joined with the soundtrack.
- **Finished, user said ready to upload: The Tall One** (`studio/tall/`: lines.txt, Scene.luau, sounds.py). Script approved, voice in (1.15x, 92 s), song Numbers (`assets/music/tall.mp3`), soundtrack mixed. Version 1 of the place sent: `studio/download/TALL_ONE_V1.rbxl` (`S.VERSION` = "Tall One 1"). Recording received and finished at 60 pictures a second with `studio/tall/finish/` (`m.py` measures, `matte.py` learns the mouse arrow and its shadow so it can be removed cleanly, `look.py` = night colours, blue daytime sky swapped for night, mouse arrow painted out, glow; `r.py` makes the parts (turn the picture to bgr24 BEFORE cropping, or odd crop numbers shift it by one dot); FINISHED video sent; start frame 1251, crop 412:732:157:21). In real Roblox the sky panels were not high enough (daytime sky showed in some shots) and the night was too bright: build taller sky walls and darker night next time. They want good light and shading and smooth movement: finish the video at 60 pictures a second (the 3x slow recording has enough). No downloaded shaders. Everything is one place with one time of day (`S.clock` 14.6; night = colours, fog and five glowing sky panels), so the light should not jump; the creature is a rig of parts with real knees and elbows (`newTall`/`playTall`). "Lights Out" (fluffy monster) was turned down.
- **Last story: The Copy Town** (script approved, `studio/copytown/lines.txt`; no part 2 of the vending machine). Song: Numbers (the user's pick). FINISHED: recorded with version 2 (`studio/download/COPY_TOWN_V2.rbxl`), video The_Copy_Town.mp4 (82.6 s) sent. The new faces work in the user's Studio. Studio's light jumped in the middle of about a dozen shots (it catches up late after day/night and place changes), so `studio/copytown/finish/` (m.py measures, jumps.py finds the jumps, light.py matches the colours, mk.py makes r.py out of `studio/finish.py`) evens it out. For the next story: stop the jumps in the place itself (keep ClockTime the same all the time, make night with colours). The frog kid narrates and turns out to be the reflection; at the end Mom is one too. Use the new faces. Hide clues from the start: the narrator's raincoat is mirrored, he uses his left hand. Two frog kids on purpose; everybody else stays unique, apart from their own reflections.
- **Recording trick (the user's laptop records only about 16 new pictures a second, which looks choppy):** from Version 9 the place does a quick warm-up, counts down "Start recording now!", then plays 3 times slower with no captions and no mouse arrow, all by itself (R = count down again). Speed that recording up 3 times and draw the captions on it (`S.CHUNKS` in Timing.luau; blue and white shine, dark outline, middle at 74% of the height).

## Cookie video (long, wide 16:9 video, NOT a Short): started, waiting for the user's main points and script
- The user loves one reference video (a kid buys an abandoned supermarket and gets rich). They want THAT LOOK above everything ("from the faces to the models"), the frog hat kid with no space between hat and head, and a story about cookies instead of a supermarket. Our own story, names, brand and characters; do not copy theirs.
- User approved the faces and look (Jan 2). The frog hat is NOT used in this video any more; USER PICKED: main character = number 7 (messy brown hair, blue hoodie), best friend = number 12 (grey beanie, denim jacket), both in `G2` in `guys.py`; 10 was suggested as a cookie shop worker (not confirmed). User said the sculpted hair was blocky/undetailed: ALWAYS use real detailed catalogue hair with `real(id,tint,up)` in `toy.py` (downloaded by `hair/get.py`, newer file type by `hair/get7.py`, needs `pip install DracoPy`; search = catalog Category=11&Subcategory=54, short words). Hair must cover the forehead (user rule): `bangs()`, `puffs()`, another can be the best friend.
- Look lives in `studio/cookies/`: `toy.py` (people, faces, hat, light), `places.py` (shop, shelves, town), `test2.py` shop, `test3.py` street, `test4.py` front windows, `faces.py` 15 faces sheet, `pics.sh` draws the tests.
- What makes the look (measured): eyes pure black, roundish (.084 x .113), low (.545) and apart (.21); thick even lines with round ends; blocky mouths with bright red or white inside; small deep U smile; freckles; no shine or pink cheeks. Warm skin with soft light inside. Plain smooth clothes. Camera close with a wide lens (20-27mm), soft blurry bright background, one stronger light from the left, "Khronos PBR Neutral" colours. Too cute/shiny, flat far cameras and dull or orange colours were rejected.
- Town feels full because: about 5-8 places used again and again, windows always show town outside, people blurry in front and behind, shelves full of repeated things, big signs, trucks and cars; the whole town is shown only a few times.
- **Story rules from the user (Jan 2): NOT sad (the grandma/bakery idea was rejected). He wants money to buy a new cool thing. 11 minutes. There is ALWAYS a problem and the fun is how he gets over it.**
- How the reference works (re-read from its words, about 2,700 words in 11 min): first 15 s = "In this town...", what he did before, what he is about to do, and "what I didn't realise". Then about 13 problems, roughly one every 50 s: wreck of a building, endless repairs, his own plan is silly, empty shelves, only sells snacks, checkouts read things wrong, checkouts crash on opening day, costs eat the money, ordered too much/too little, customers stop coming, missing products, fridge breaks, he owns none of the brands. Each loop: proud moment -> "only one problem" -> friend's deadpan joke -> simple clever fix -> small win -> which causes the next problem. Nobody is evil, nobody dies, no crying: problems are everyday, funny and get bigger. He makes some mistakes himself, and learns: late on a problem hits and he does not panic. One huge win (viral video) near the end, quick growth 1-2-5-12, then a new idea as teaser ("my next adventure began"). Very short spoken lines between narration; jokes come back later (banana, watermelon).
- Script draft 2 is in `studio/cookies/lines.txt` (6 parts, 14 min at 190 words a minute, user said 14 is fine, a money-making festival and a fuller town): Leo saves for a $3,000 gaming setup, ends with 300 shops, teaser = shop on the moon. Town people who keep coming back and must be VISIBLE in the backgrounds: barber + man with half a haircut, twins in shopping carts, mailman, bus driver, grandpa (green hat), pizza man, mayor, marching band, firefighters, goat in a tiny hat, snail. USER APPROVED THE SCRIPT (Jan 2). Next: their Adam voice in 6 parts, and a movement test.
- **Movement (studied picture by picture, `move.py` = 12 s test, `street.py` = main street, `clip.py` = captions + video):** faces change 3-5 times in one shot and mouths move with the words (`talk`), blinks (`look(k,blink)`), poses glide with a tiny overshoot and the head goes first (`track`/`act`), arms always sway a little, camera glides the whole shot (`cams`), far things paler (`haze()`), fast legs for walking (`walker`). Captions: white thick text, dark edge, 90% down.
- Speed: `weld()` turns the still town into one object; materials must have emission_sampling NONE (haze made everything a lamp: 10x slower). About 10 s a picture at 1280 wide with 6 samples; 14 min x 24 = about 20,000 pictures, so the whole film needs a faster plan before starting.
- Movement test sent (`Cookie_movement_test.mp4`, 12 s, no sound), waiting for the user's opinion. Do better in the film: smell swirls in the bus shot are thick and odd, passers-by cover both boys, the girl's arm blocks the bus shot, captions sit on the table sign (frame the sign higher).
- **USER FEEDBACK on the movement test (Jan 2): every shot must be FULL (no empty space, more town in the bus shot), copy the reference as closely as possible, NOT hazy, take note of timing, people must never walk into things, every DETAIL counts, do not just clump stuff.**
- **Full review of the reference (all 354 shots looked at, sheets in `ref2/rv/`):**
  - Cutting: a new shot every 1.6-2 s (fastest 0.9, slowest 3.3). About a third of the shots have NO person: a sign, screen, clock, calendar, product, hand doing something, whole building. Each spoken idea gets its own picture; the key word is often written in the picture (FOR SALE, OFFLINE, SALES/COSTS, 300 MACHINES).
  - Framing: nearly always straight on to the building or wall, a little turned. Close-ups = head and shoulders filling half the picture, arms coming up big at the sides. Wide = whole shop front with cars and people in front. Shots of the town from above = neat blocks with roads, trees, small cars, numbered pins. Never a view down an empty road.
  - Fullness: background always a wall of something repeated (shelves, shop windows, trees, lockers, towers); people in rows cut off at the picture edge in front; shop front = green wall + big white sign with icon and raised letters + gold ledge + white light strip + blue glass with slanted shines + round stickers + dark posts; bollards, cars, crossing in front; towers just above the roof line.
  - Light/colour measured (day, outdoors): average brightness .54-.61, whites stop at about .83 (only 1-3% near white; mine had 18-24% = hazy), 4-10% near black (navy, dark green), colour strength .37-.45. Almost no haze, blur only in close-ups. Dark navy/dark green edges on everything. Whites are warm grey-white. Soft shadow where things touch, thin light line on rounded edges.
  - Pop-ups: gold 3D question mark, light bulb with little dashes, four-point white sparkle, red X with white edge, green tick, thought bubble with the item in it, little dashes round a shocked head, banknotes, charts that grow, calendar getting crossed off, sunburst background for products.
  - People: every one has details (pocket, name badge, apron with straps, collar and buttons, necklace, glasses, earrings, headphones, stripes, number, white cuff band, belt, white sole line), different glossy sculpted hair. Hands are just arm ends holding BIG props.
  - Faces used: smile, open talk (red), grit teeth >_<, one raised brow + flat eye, heavy flat lids, closed eyes smile, closed eyes flat, sad curve, trapezoid mouth with teeth, wink. Head tilts all the time.
  - Same places again and again at day, sunset and night (night = deep blue glass, lit windows).
- **TIME (user, Jan 2: "look at how he is always aware of the time"):** the reference says a time about 45 times in 11 minutes ("on a Monday morning", "after twenty minutes", "a few weeks later", "at nine in the morning", "a few months passed") and SHOWS it: wall calendar page (MAY, AUG) with days crossed off, clocks, "2:00 AM" stamp + REC frame, OPEN 24/7, day/sunset/night versions of a place. Every big step says how long it took, every deadline has a clock. Rule for us: each time mention in `lines.txt` gets a picture of time: town clock whose hands really move (`sck` in `move.py`), calendar page getting crossed off, kitchen timer, phone time, sky going dark. Script got 11 small time lines (Three days later / first week, second, third / seven in the morning / one week away / nine in the morning / two weeks later / five in the afternoon / by winter, by spring / four months / two years after that very first Saturday).
- `move.py -- <folder> 960 6 0 1 check` = automatic check that nobody overlaps anybody or anything in any picture. Must say 0 before drawing.
- **FULL BUT NOT CLUSTERED (user, Jan 2, in capitals):** the town (shops, towers, windows) fills the picture, but people and things have clear gaps. Max 1-3 passers-by per shot, crowd = 10 people in 3 rows with 3.8+ between them, only some arms up, clear space round the heroes' heads, few things on the table, one cluster of balloons, one effect at a time.
- **EFFECTS like the reference (user, Jan 2: "add vfx like the ref vid"):** in `move.py`: `QM` gold question mark, `BU` light bulb with dashes, `WOW` gold shock dashes over a head, `PF` dust puffs, `ST` white sparkles, `WD` wind streaks; `fx(...)` springs them up, turns them to the camera and takes them away. Still to make for the film: red X, green tick, thought bubble, stamps (SOLD), sunburst behind a product, growing chart, REC frame.
- **LOOK APPROVED (Jan 2, second movement test, `move.py`): "Yeah this is fine".** Keep captions off the sign/price, arms not over faces.
- **TALKING MOUTHS (user, Jan 2: "make sure when they talk their mouths are changing like the reference vid"):** in the reference mouth and eyes change separately. Mouths: wide open red arch, half-open red, teeth, small o, closed line, smile/sad curve when the sentence ends; each one stays .1-.4 s; eyes change every ~.3-1 s (one brow up, tired lids, closed, ^ ^); mouth closes at breaths; small nod on words. Ours: `mouths.py` turns words with times into mouths (A B E O M S D), `Toy.say(eyes,mouth,blink)` shows them, `speak(...)` in `talk.py` is the pattern for EVERY talking shot. Word times come from the real Adam files (faster-whisper word times) when they arrive.
- **Mouths approved (Jan 2).** The user is now making the 6 real voice files (new script with time lines).
- **Faster drawing:** denoiser BALANCED + prefilter FAST is in `setup()`; film = 1280 wide, 3 samples = 5.2 s a picture (was 11.4) with nearly no difference, about 29 h for 14 min. Fast GI and 960 wide were quicker but flat/blurry: don't. Still to check: flicker at 3 samples in a moving clip.
- **Places built (Jan 2, waiting for the user's OK):** `street.py`; `kitchen.py`; `rooms.py` = `gamestore()`, `pizzashop()`, `leoshop()`; `big.py` = `festival()` + `toilets(-3.6,-2.2)` + `cookietable()` + `fireworks()`, `stadium()`, `maproom()`, `factory()`, `moon()`, `bedroom(done)` + `piggy()`/`coins()`; lights `rlight/dlight/nlight/mlight`. Moving parts: `KC_M/KC_H` clock, `FW/FWC` Ferris wheel, `PINS`, `PHR` phone, `MIX`, `BELT`, `SBT` scoreboard. Draw a place: `rtest.py` (see its first line). `extra_()` = tiny simple people for FAR crowds only; near people must be real `Toy` townspeople, all different. To do: oven flames still pinkish, film versions with moving people.
- Our friend must not be called Max (that is the reference's friend).
- Story shape: a reason to want it -> problem -> fix -> bigger problem -> learns what matters -> grows -> teaser. New picture about every 1-1.5 s, camera always drifting, quick poses and blinks, a best friend who jokes.

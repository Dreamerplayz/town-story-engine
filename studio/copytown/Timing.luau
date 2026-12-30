-- made by timing.py from the voice
S.LENGTH = 81.71
local T = {
	{ 0.00, 2.59 }, -- In this town, your reflection gets to leave the mirror.
	{ 2.99, 4.42 }, -- But only for ONE hour a day.
	{ 4.92, 7.94 }, -- They take walks. They eat snacks. Mine likes the swings.
	{ 8.34, 10.10 }, -- Then the bell rings, and they all go back.
	{ 10.50, 11.72 }, -- And there's one big rule.
	{ 12.11, 14.60 }, -- If yours doesn't go back, NEVER let it in your house.
	{ 15.11, 16.21 }, -- Last night, the bell rang.
	{ 16.51, 17.49 }, -- And my mirror was EMPTY.
	{ 17.94, 19.36 }, -- I looked under my bed. Nothing.
	{ 19.77, 21.12 }, -- I looked in the closet. Nothing.
	{ 21.57, 23.34 }, -- Then I heard my mom laughing downstairs.
	{ 23.64, 24.81 }, -- And I saw... ME.
	{ 25.13, 27.05 }, -- Sitting in MY chair. Eating MY spaghetti!
	{ 27.42, 29.74 }, -- "That's not me!" I yelled. "That's the COPY!"
	{ 30.27, 30.92 }, -- But he didn't run.
	{ 31.27, 32.22 }, -- He just started to cry.
	{ 32.59, 34.57 }, -- "Mom," he said. "That's him."
	{ 35.11, 36.54 }, -- So the mayor came over with a test.
	{ 36.93, 39.10 }, -- "Reflections do everything backwards," he said.
	{ 39.38, 41.05 }, -- "Both of you, write the word FROG."
	{ 41.59, 42.57 }, -- The copy wrote FROG.
	{ 42.82, 44.08 }, -- Easy. I wrote it too.
	{ 44.45, 45.77 }, -- And the whole room went quiet.
	{ 46.11, 47.31 }, -- Because mine was BACKWARDS.
	{ 47.64, 49.83 }, -- "No," I said. "No, I'm the real one!"
	{ 50.39, 51.18 }, -- But then I thought about it.
	{ 51.66, 53.41 }, -- Every book I ever read looked wrong.
	{ 53.71, 56.11 }, -- And every night, something knocked inside my mirror.
	{ 56.56, 57.81 }, -- I told Mom it was the pipes.
	{ 58.22, 59.35 }, -- "It was me," he said.
	{ 59.66, 62.20 }, -- "Three years ago, you asked to switch. Just for one hour."
	{ 62.60, 63.70 }, -- "And you never came back."
	{ 64.22, 66.42 }, -- I stayed so long, I FORGOT I was the copy.
	{ 66.86, 68.00 }, -- So I walked back to the mirror.
	{ 68.31, 69.49 }, -- I put my hand on the glass.
	{ 69.70, 70.84 }, -- And he grabbed my other hand.
	{ 71.23, 72.88 }, -- "One hour isn't enough," he said.
	{ 73.30, 74.89 }, -- Then Mom put a second plate on the table.
	{ 75.24, 76.19 }, -- So now I have a brother.
	{ 76.59, 78.23 }, -- And this morning, Mom left us a note.
	{ 78.55, 80.12 }, -- It said, "I love you both."
	{ 80.47, 81.36 }, -- And it was BACKWARDS.
}
S.CHUNKS = {
	{ from = 0.00, to = 0.81, text = "IN THIS TOWN" },
	{ from = 0.90, to = 1.72, text = "YOUR REFLECTION" },
	{ from = 1.60, to = 2.35, text = "GETS TO LEAVE" },
	{ from = 2.23, to = 2.71, text = "THE MIRROR" },
	{ from = 2.99, to = 3.74, text = "BUT ONLY FOR" },
	{ from = 3.62, to = 4.43, text = "ONE HOUR A" },
	{ from = 4.31, to = 4.54, text = "DAY" },
	{ from = 4.92, to = 5.78, text = "THEY TAKE WALKS" },
	{ from = 5.84, to = 6.73, text = "THEY EAT SNACKS" },
	{ from = 6.89, to = 7.71, text = "MINE LIKES THE" },
	{ from = 7.58, to = 8.06, text = "SWINGS" },
	{ from = 8.34, to = 9.02, text = "THEN THE BELL" },
	{ from = 8.90, to = 9.22, text = "RINGS" },
	{ from = 9.32, to = 9.93, text = "AND THEY ALL" },
	{ from = 9.81, to = 10.22, text = "GO BACK" },
	{ from = 10.50, to = 11.32, text = "AND THERE'S ONE" },
	{ from = 11.20, to = 11.84, text = "BIG RULE" },
	{ from = 12.11, to = 13.06, text = "IF YOURS DOESN'T" },
	{ from = 12.94, to = 13.28, text = "GO BACK" },
	{ from = 13.50, to = 14.24, text = "NEVER LET IT" },
	{ from = 14.12, to = 14.72, text = "IN YOUR HOUSE" },
	{ from = 15.11, to = 15.77, text = "LAST NIGHT" },
	{ from = 15.65, to = 16.33, text = "THE BELL RANG" },
	{ from = 16.51, to = 17.23, text = "AND MY MIRROR" },
	{ from = 17.11, to = 17.61, text = "WAS EMPTY" },
	{ from = 17.94, to = 18.71, text = "I LOOKED UNDER" },
	{ from = 18.59, to = 19.34, text = "MY BED" },
	{ from = 19.22, to = 19.48, text = "NOTHING" },
	{ from = 19.77, to = 20.25, text = "I LOOKED IN" },
	{ from = 20.12, to = 20.67, text = "THE CLOSET" },
	{ from = 20.96, to = 21.24, text = "NOTHING" },
	{ from = 21.57, to = 22.12, text = "THEN I HEARD" },
	{ from = 22.00, to = 22.96, text = "MY MOM LAUGHING" },
	{ from = 22.84, to = 23.46, text = "DOWNSTAIRS" },
	{ from = 23.64, to = 24.27, text = "AND I SAW" },
	{ from = 24.57, to = 24.93, text = "ME" },
	{ from = 25.13, to = 25.82, text = "SITTING IN MY" },
	{ from = 25.69, to = 26.11, text = "CHAIR" },
	{ from = 26.17, to = 26.72, text = "EATING MY" },
	{ from = 26.59, to = 27.17, text = "SPAGHETTI" },
	{ from = 27.42, to = 28.29, text = "THAT'S NOT ME" },
	{ from = 28.40, to = 28.94, text = "I YELLED" },
	{ from = 29.03, to = 29.86, text = "THAT'S THE COPY" },
	{ from = 30.27, to = 30.89, text = "BUT HE DIDN'T" },
	{ from = 30.77, to = 31.04, text = "RUN" },
	{ from = 31.27, to = 32.11, text = "HE JUST STARTED" },
	{ from = 31.99, to = 32.34, text = "TO CRY" },
	{ from = 32.59, to = 33.26, text = "MOM" },
	{ from = 33.45, to = 33.82, text = "HE SAID" },
	{ from = 34.01, to = 34.69, text = "THAT'S HIM" },
	{ from = 35.11, to = 35.87, text = "SO THE MAYOR" },
	{ from = 35.75, to = 36.35, text = "CAME OVER WITH" },
	{ from = 36.23, to = 36.66, text = "A TEST" },
	{ from = 36.93, to = 37.88, text = "REFLECTIONS DO" },
	{ from = 37.77, to = 38.30, text = "EVERYTHING" },
	{ from = 38.18, to = 38.70, text = "BACKWARDS" },
	{ from = 38.88, to = 39.22, text = "HE SAID" },
	{ from = 39.38, to = 39.98, text = "BOTH OF YOU" },
	{ from = 40.06, to = 40.88, text = "WRITE THE WORD" },
	{ from = 40.76, to = 41.17, text = "FROG" },
	{ from = 41.59, to = 42.41, text = "THE COPY WROTE" },
	{ from = 42.29, to = 42.69, text = "FROG" },
	{ from = 42.82, to = 43.24, text = "EASY" },
	{ from = 43.47, to = 44.15, text = "I WROTE IT" },
	{ from = 44.03, to = 44.23, text = "TOO" },
	{ from = 44.45, to = 45.12, text = "AND THE WHOLE" },
	{ from = 45.00, to = 45.89, text = "ROOM WENT QUIET" },
	{ from = 46.11, to = 46.93, text = "BECAUSE MINE WAS" },
	{ from = 46.81, to = 47.43, text = "BACKWARDS" },
	{ from = 47.64, to = 48.13, text = "NO" },
	{ from = 48.35, to = 48.68, text = "I SAID" },
	{ from = 48.77, to = 49.16, text = "NO" },
	{ from = 49.04, to = 49.86, text = "I'M THE REAL" },
	{ from = 49.74, to = 49.95, text = "ONE" },
	{ from = 50.39, to = 50.90, text = "BUT THEN I" },
	{ from = 50.78, to = 51.40, text = "THOUGHT ABOUT IT" },
	{ from = 51.66, to = 52.50, text = "EVERY BOOK I" },
	{ from = 52.38, to = 53.34, text = "EVER READ LOOKED" },
	{ from = 53.22, to = 53.53, text = "WRONG" },
	{ from = 53.71, to = 54.53, text = "AND EVERY NIGHT" },
	{ from = 54.68, to = 55.49, text = "SOMETHING KNOCKED" },
	{ from = 55.37, to = 56.23, text = "INSIDE MY MIRROR" },
	{ from = 56.56, to = 57.30, text = "I TOLD MOM" },
	{ from = 57.18, to = 57.65, text = "IT WAS THE" },
	{ from = 57.53, to = 57.93, text = "PIPES" },
	{ from = 58.22, to = 58.90, text = "IT WAS ME" },
	{ from = 59.06, to = 59.47, text = "HE SAID" },
	{ from = 59.66, to = 60.50, text = "THREE YEARS AGO" },
	{ from = 60.38, to = 60.93, text = "YOU ASKED TO" },
	{ from = 60.80, to = 61.28, text = "SWITCH" },
	{ from = 61.43, to = 62.10, text = "JUST FOR ONE" },
	{ from = 61.98, to = 62.32, text = "HOUR" },
	{ from = 62.60, to = 63.35, text = "AND YOU NEVER" },
	{ from = 63.23, to = 63.82, text = "CAME BACK" },
	{ from = 64.22, to = 65.12, text = "I STAYED SO" },
	{ from = 65.00, to = 65.27, text = "LONG" },
	{ from = 65.35, to = 66.09, text = "I FORGOT I" },
	{ from = 65.97, to = 66.54, text = "WAS THE COPY" },
	{ from = 66.86, to = 67.56, text = "SO I WALKED" },
	{ from = 67.44, to = 67.84, text = "BACK TO THE" },
	{ from = 67.71, to = 68.12, text = "MIRROR" },
	{ from = 68.31, to = 68.88, text = "I PUT MY" },
	{ from = 68.76, to = 69.36, text = "HAND ON THE" },
	{ from = 69.24, to = 69.61, text = "GLASS" },
	{ from = 69.70, to = 70.55, text = "AND HE GRABBED" },
	{ from = 70.43, to = 70.96, text = "MY OTHER HAND" },
	{ from = 71.23, to = 72.22, text = "ONE HOUR ISN'T" },
	{ from = 72.10, to = 72.43, text = "ENOUGH" },
	{ from = 72.65, to = 73.00, text = "HE SAID" },
	{ from = 73.30, to = 74.02, text = "THEN MOM PUT" },
	{ from = 73.90, to = 74.65, text = "A SECOND PLATE" },
	{ from = 74.53, to = 75.01, text = "ON THE TABLE" },
	{ from = 75.24, to = 75.84, text = "SO NOW I" },
	{ from = 75.71, to = 76.31, text = "HAVE A BROTHER" },
	{ from = 76.59, to = 77.28, text = "AND THIS MORNING" },
	{ from = 77.31, to = 78.13, text = "MOM LEFT US" },
	{ from = 78.01, to = 78.36, text = "A NOTE" },
	{ from = 78.55, to = 79.05, text = "IT SAID" },
	{ from = 79.26, to = 80.08, text = "I LOVE YOU" },
	{ from = 79.96, to = 80.24, text = "BOTH" },
	{ from = 80.47, to = 80.91, text = "AND IT WAS" },
	{ from = 80.79, to = 81.48, text = "BACKWARDS" },
}
function S.caption(t) for i, c in S.CHUNKS do local n = S.CHUNKS[i + 1]; if t >= c.from and t < math.min(c.to, n and n.from or 1e9) then return c.text end end return "" end

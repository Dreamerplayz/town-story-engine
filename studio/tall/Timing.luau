-- made by timing.py from the voice
S.LENGTH = 92.31
local T = {
	{ 0.00, 3.60 }, -- In this town, if you look up after dark, the Tall One takes you.
	{ 4.18, 5.40 }, -- So nobody ever looks up.
	{ 5.84, 8.25 }, -- We wear big hats. We stare at our shoes.
	{ 8.71, 11.31 }, -- My neighbor walked into the same pole NINE times.
	{ 11.81, 14.44 }, -- But on my street, there are two poles that aren't poles.
	{ 14.81, 15.49 }, -- They're LEGS.
	{ 15.90, 17.52 }, -- Every night, they walk up to my house.
	{ 17.83, 20.37 }, -- And something taps on my window. Three times.
	{ 20.87, 23.49 }, -- "Don't look," says Mom, and she shuts the curtains.
	{ 23.87, 26.06 }, -- Because three years ago, my dad looked up.
	{ 26.45, 27.60 }, -- And we never saw him again.
	{ 28.43, 30.14 }, -- But last night, the mayor had enough.
	{ 30.58, 32.90 }, -- "Tonight, we pull it DOWN!" he yelled.
	{ 33.33, 34.95 }, -- So the whole town came with ropes.
	{ 35.22, 38.11 }, -- They tied its legs. And they pulled. And pulled!
	{ 38.44, 39.94 }, -- And the Tall One started to fall.
	{ 40.28, 41.57 }, -- Right on top of MY house.
	{ 42.12, 43.01 }, -- But it didn't scream.
	{ 43.42, 46.31 }, -- It just reached out one long, long arm.
	{ 46.71, 48.97 }, -- And it tapped on my window. Three times.
	{ 49.50, 50.42 }, -- And that's when I remembered.
	{ 50.87, 54.07 }, -- My dad did that every night. It meant, "Good night, kiddo."
	{ 54.58, 56.50 }, -- So I ran outside. And I looked UP.
	{ 56.81, 59.54 }, -- And it bent down. And down. And DOWN.
	{ 59.94, 62.74 }, -- And on its giant face were my dad's tiny glasses.
	{ 63.17, 64.92 }, -- He never got taken. He GREW.
	{ 65.34, 66.61 }, -- That's what happens when you look up.
	{ 67.13, 69.60 }, -- And every night, he just came to check if I was asleep.
	{ 70.10, 71.76 }, -- "DROP THE ROPES!" I yelled.
	{ 72.12, 74.22 }, -- And one by one, everybody looked up.
	{ 74.67, 76.44 }, -- Then more legs came out of the woods.
	{ 76.80, 78.47 }, -- It was everyone we ever lost.
	{ 78.84, 81.74 }, -- The mayor saw his grandma. She was taller than the bank.
	{ 82.30, 85.40 }, -- Now my dad walks me to school. It takes him one step.
	{ 85.76, 87.49 }, -- And nobody here is scared to look up.
	{ 88.07, 90.23 }, -- But this morning, my pajamas were too short.
	{ 90.55, 91.96 }, -- And I bumped my head on the ceiling.
}
S.CHUNKS = {
	{ from = 0.00, to = 0.89, text = "IN THIS TOWN" },
	{ from = 1.04, to = 1.58, text = "IF YOU LOOK" },
	{ from = 1.46, to = 2.27, text = "UP AFTER DARK" },
	{ from = 2.57, to = 3.46, text = "THE TALL ONE" },
	{ from = 3.34, to = 3.82, text = "TAKES YOU" },
	{ from = 4.18, to = 5.20, text = "SO NOBODY EVER" },
	{ from = 5.08, to = 5.56, text = "LOOKS UP" },
	{ from = 5.84, to = 6.73, text = "WE WEAR BIG" },
	{ from = 6.61, to = 6.98, text = "HATS" },
	{ from = 7.17, to = 7.91, text = "WE STARE AT" },
	{ from = 7.79, to = 8.37, text = "OUR SHOES" },
	{ from = 8.71, to = 9.65, text = "MY NEIGHBOR WALKED" },
	{ from = 9.53, to = 10.21, text = "INTO THE SAME" },
	{ from = 10.09, to = 11.43, text = "POLE NINE TIMES" },
	{ from = 11.81, to = 12.36, text = "BUT ON MY" },
	{ from = 12.24, to = 12.62, text = "STREET" },
	{ from = 12.80, to = 13.34, text = "THERE ARE TWO" },
	{ from = 13.22, to = 14.04, text = "POLES THAT AREN'T" },
	{ from = 14.12, to = 14.56, text = "POLES" },
	{ from = 14.81, to = 15.37, text = "THEY'RE LEGS" },
	{ from = 15.90, to = 16.61, text = "EVERY NIGHT" },
	{ from = 16.49, to = 17.16, text = "THEY WALK UP" },
	{ from = 17.04, to = 17.64, text = "TO MY HOUSE" },
	{ from = 17.83, to = 18.76, text = "AND SOMETHING TAPS" },
	{ from = 18.64, to = 19.36, text = "ON MY WINDOW" },
	{ from = 19.77, to = 20.49, text = "THREE TIMES" },
	{ from = 20.87, to = 21.50, text = "DON'T LOOK" },
	{ from = 21.72, to = 22.47, text = "SAYS MOM" },
	{ from = 22.35, to = 23.16, text = "AND SHE SHUTS" },
	{ from = 23.04, to = 23.61, text = "THE CURTAINS" },
	{ from = 23.87, to = 24.62, text = "BECAUSE THREE" },
	{ from = 24.50, to = 25.04, text = "YEARS AGO" },
	{ from = 25.20, to = 26.09, text = "MY DAD LOOKED" },
	{ from = 25.96, to = 26.18, text = "UP" },
	{ from = 26.45, to = 27.13, text = "AND WE NEVER" },
	{ from = 27.01, to = 27.72, text = "SAW HIM AGAIN" },
	{ from = 28.43, to = 29.14, text = "BUT LAST NIGHT" },
	{ from = 29.23, to = 30.12, text = "THE MAYOR HAD" },
	{ from = 30.00, to = 30.26, text = "ENOUGH" },
	{ from = 30.58, to = 31.13, text = "TONIGHT" },
	{ from = 31.32, to = 32.00, text = "WE PULL IT" },
	{ from = 31.88, to = 32.34, text = "DOWN" },
	{ from = 32.57, to = 33.02, text = "HE YELLED" },
	{ from = 33.33, to = 34.02, text = "SO THE WHOLE" },
	{ from = 33.90, to = 34.71, text = "TOWN CAME WITH" },
	{ from = 34.59, to = 35.07, text = "ROPES" },
	{ from = 35.22, to = 36.03, text = "THEY TIED ITS" },
	{ from = 35.91, to = 36.45, text = "LEGS" },
	{ from = 36.33, to = 37.25, text = "AND THEY PULLED" },
	{ from = 37.51, to = 38.23, text = "AND PULLED" },
	{ from = 38.44, to = 39.09, text = "AND THE TALL" },
	{ from = 38.97, to = 39.86, text = "ONE STARTED TO" },
	{ from = 39.74, to = 40.06, text = "FALL" },
	{ from = 40.28, to = 41.11, text = "RIGHT ON TOP" },
	{ from = 40.99, to = 41.69, text = "OF MY HOUSE" },
	{ from = 42.12, to = 42.85, text = "BUT IT DIDN'T" },
	{ from = 42.73, to = 43.13, text = "SCREAM" },
	{ from = 43.42, to = 44.31, text = "IT JUST REACHED" },
	{ from = 44.19, to = 45.70, text = "OUT ONE LONG" },
	{ from = 45.58, to = 46.43, text = "LONG ARM" },
	{ from = 46.71, to = 47.37, text = "AND IT TAPPED" },
	{ from = 47.25, to = 47.96, text = "ON MY WINDOW" },
	{ from = 48.37, to = 49.09, text = "THREE TIMES" },
	{ from = 49.50, to = 50.09, text = "AND THAT'S WHEN" },
	{ from = 49.97, to = 50.54, text = "I REMEMBERED" },
	{ from = 50.87, to = 51.75, text = "MY DAD DID" },
	{ from = 51.63, to = 52.46, text = "THAT EVERY NIGHT" },
	{ from = 52.68, to = 53.35, text = "IT MEANT" },
	{ from = 53.23, to = 53.91, text = "GOOD NIGHT" },
	{ from = 53.79, to = 54.19, text = "KIDDO" },
	{ from = 54.58, to = 55.39, text = "SO I RAN" },
	{ from = 55.27, to = 55.75, text = "OUTSIDE" },
	{ from = 55.83, to = 56.57, text = "AND I LOOKED" },
	{ from = 56.45, to = 56.65, text = "UP" },
	{ from = 56.81, to = 57.62, text = "AND IT BENT" },
	{ from = 57.50, to = 57.85, text = "DOWN" },
	{ from = 57.98, to = 58.76, text = "AND DOWN" },
	{ from = 58.89, to = 59.66, text = "AND DOWN" },
	{ from = 59.94, to = 60.54, text = "AND ON ITS" },
	{ from = 60.42, to = 61.44, text = "GIANT FACE WERE" },
	{ from = 61.32, to = 62.48, text = "MY DAD'S TINY" },
	{ from = 62.37, to = 62.86, text = "GLASSES" },
	{ from = 63.17, to = 63.88, text = "HE NEVER GOT" },
	{ from = 63.76, to = 64.16, text = "TAKEN" },
	{ from = 64.45, to = 65.04, text = "HE GREW" },
	{ from = 65.34, to = 65.89, text = "THAT'S WHAT" },
	{ from = 65.77, to = 66.52, text = "HAPPENS WHEN YOU" },
	{ from = 66.40, to = 66.81, text = "LOOK UP" },
	{ from = 67.13, to = 67.97, text = "AND EVERY NIGHT" },
	{ from = 68.07, to = 68.68, text = "HE JUST CAME" },
	{ from = 68.56, to = 69.23, text = "TO CHECK IF" },
	{ from = 69.11, to = 69.72, text = "I WAS ASLEEP" },
	{ from = 70.10, to = 71.22, text = "DROP THE ROPES" },
	{ from = 71.41, to = 71.88, text = "I YELLED" },
	{ from = 72.12, to = 72.92, text = "AND ONE BY" },
	{ from = 72.80, to = 73.16, text = "ONE" },
	{ from = 73.29, to = 74.24, text = "EVERYBODY LOOKED" },
	{ from = 74.12, to = 74.34, text = "UP" },
	{ from = 74.67, to = 75.74, text = "THEN MORE LEGS" },
	{ from = 75.62, to = 76.16, text = "CAME OUT OF" },
	{ from = 76.03, to = 76.56, text = "THE WOODS" },
	{ from = 76.80, to = 77.81, text = "IT WAS EVERYONE" },
	{ from = 77.70, to = 78.59, text = "WE EVER LOST" },
	{ from = 78.84, to = 79.70, text = "THE MAYOR SAW" },
	{ from = 79.58, to = 80.23, text = "HIS GRANDMA" },
	{ from = 80.56, to = 81.37, text = "SHE WAS TALLER" },
	{ from = 81.25, to = 81.86, text = "THAN THE BANK" },
	{ from = 82.30, to = 83.18, text = "NOW MY DAD" },
	{ from = 83.06, to = 83.81, text = "WALKS ME TO" },
	{ from = 83.69, to = 83.96, text = "SCHOOL" },
	{ from = 84.24, to = 84.99, text = "IT TAKES HIM" },
	{ from = 84.87, to = 85.52, text = "ONE STEP" },
	{ from = 85.76, to = 86.66, text = "AND NOBODY HERE" },
	{ from = 86.54, to = 87.36, text = "IS SCARED TO" },
	{ from = 87.23, to = 87.64, text = "LOOK UP" },
	{ from = 88.07, to = 88.81, text = "BUT THIS MORNING" },
	{ from = 88.90, to = 89.93, text = "MY PAJAMAS WERE" },
	{ from = 89.81, to = 90.35, text = "TOO SHORT" },
	{ from = 90.55, to = 91.25, text = "AND I BUMPED" },
	{ from = 91.13, to = 91.67, text = "MY HEAD ON" },
	{ from = 91.55, to = 92.08, text = "THE CEILING" },
}
function S.caption(t) for i, c in S.CHUNKS do local n = S.CHUNKS[i + 1]; if t >= c.from and t < math.min(c.to, n and n.from or 1e9) then return c.text end end return "" end

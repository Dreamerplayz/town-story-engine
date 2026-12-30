-- made by timing.py from the voice
S.LENGTH = 90.35
local T = {
	{ 0.00, 2.61 }, -- In this town, we live inside a vending machine.
	{ 2.87, 4.84 }, -- And tonight, they're throwing me off the shelf.
	{ 5.09, 7.12 }, -- Because I said somebody is WATCHING us.
	{ 7.38, 10.89 }, -- I'm twelve. I live on shelf B, between the chips and the gum.
	{ 11.14, 13.43 }, -- Our sun is a light bulb. It buzzes.
	{ 13.69, 15.74 }, -- Our sky is a big piece of glass.
	{ 15.99, 18.48 }, -- And everybody knows there's nothing behind the glass.
	{ 18.74, 20.26 }, -- The mayor says it's just a painting.
	{ 20.52, 23.40 }, -- But every day, at noon, the painting BLINKS.
	{ 23.65, 25.59 }, -- I told my teacher. She gave me detention.
	{ 25.85, 27.84 }, -- I told my dad. He closed the curtains.
	{ 28.09, 30.23 }, -- So I made a sign. A really big one.
	{ 30.51, 31.50 }, -- It said, "HELLO?"
	{ 31.75, 33.18 }, -- And I held it up to the glass.
	{ 33.43, 35.31 }, -- For a whole week, nothing happened.
	{ 35.57, 37.29 }, -- Then a giant finger wrote back.
	{ 37.58, 38.49 }, -- It wrote, "HI."
	{ 38.74, 40.53 }, -- I ran and got the whole town!
	{ 40.78, 42.78 }, -- But when they came, the word was gone.
	{ 43.04, 44.54 }, -- And the mayor was FURIOUS.
	{ 44.79, 46.90 }, -- "There is NOBODY out there!" he yelled.
	{ 47.15, 48.63 }, -- So they marched me to the edge.
	{ 48.89, 51.37 }, -- Everybody came. Somebody even brought popcorn.
	{ 51.62, 53.43 }, -- "Any last words?" said the mayor.
	{ 53.69, 55.52 }, -- "Yeah," I said. "Look behind you."
	{ 55.91, 58.55 }, -- And the whole sky was one giant EYE.
	{ 58.80, 60.94 }, -- Nobody screamed. Nobody even moved.
	{ 61.20, 62.93 }, -- Then the finger wrote one more thing.
	{ 63.22, 64.11 }, -- "ARE YOU STUCK?"
	{ 64.37, 65.73 }, -- And the mayor started to cry.
	{ 65.98, 67.23 }, -- Because he always knew.
	{ 67.48, 69.35 }, -- He made a sign too, when he was a kid.
	{ 69.60, 71.13 }, -- But nobody ever wrote back.
	{ 71.43, 72.75 }, -- Then we heard a coin drop.
	{ 73.01, 74.61 }, -- And another one. And another one!
	{ 74.87, 76.94 }, -- And all the shelves started to turn.
	{ 77.20, 78.28 }, -- She bought us ALL.
	{ 78.54, 81.04 }, -- Every house. Every shop. Even the mayor.
	{ 81.29, 82.73 }, -- It took her whole piggy bank.
	{ 82.98, 86.43 }, -- Now we live on her windowsill, and our sun is the REAL one.
	{ 86.69, 88.82 }, -- But last night, I looked up at HER sky.
	{ 89.25, 89.99 }, -- And it blinked.
}
S.CHUNKS = {
	{ from = 0.00, to = 0.97, text = "IN THIS TOWN" },
	{ from = 0.97, to = 1.85, text = "WE LIVE INSIDE" },
	{ from = 1.73, to = 2.73, text = "A VENDING MACHINE" },
	{ from = 2.87, to = 3.52, text = "AND TONIGHT" },
	{ from = 3.45, to = 4.22, text = "THEY'RE THROWING" },
	{ from = 4.10, to = 4.75, text = "ME OFF THE" },
	{ from = 4.63, to = 4.96, text = "SHELF" },
	{ from = 5.09, to = 5.92, text = "BECAUSE I SAID" },
	{ from = 5.80, to = 6.68, text = "SOMEBODY IS" },
	{ from = 6.56, to = 7.24, text = "WATCHING US" },
	{ from = 7.38, to = 8.15, text = "I'M TWELVE" },
	{ from = 8.23, to = 8.88, text = "I LIVE ON" },
	{ from = 8.76, to = 9.44, text = "SHELF B" },
	{ from = 9.43, to = 10.53, text = "BETWEEN THE CHIPS" },
	{ from = 10.41, to = 11.01, text = "AND THE GUM" },
	{ from = 11.14, to = 12.07, text = "OUR SUN IS" },
	{ from = 11.95, to = 12.69, text = "A LIGHT BULB" },
	{ from = 12.68, to = 13.55, text = "IT BUZZES" },
	{ from = 13.69, to = 14.65, text = "OUR SKY IS" },
	{ from = 14.53, to = 15.33, text = "A BIG PIECE" },
	{ from = 15.21, to = 15.86, text = "OF GLASS" },
	{ from = 15.99, to = 16.73, text = "AND EVERYBODY" },
	{ from = 16.61, to = 17.49, text = "KNOWS THERE'S" },
	{ from = 17.37, to = 18.24, text = "NOTHING BEHIND THE" },
	{ from = 18.12, to = 18.60, text = "GLASS" },
	{ from = 18.74, to = 19.66, text = "THE MAYOR SAYS" },
	{ from = 19.54, to = 20.26, text = "IT'S JUST A" },
	{ from = 20.14, to = 20.38, text = "PAINTING" },
	{ from = 20.52, to = 21.49, text = "BUT EVERY DAY" },
	{ from = 21.52, to = 22.21, text = "AT NOON" },
	{ from = 22.19, to = 23.06, text = "THE PAINTING" },
	{ from = 22.94, to = 23.52, text = "BLINKS" },
	{ from = 23.65, to = 24.39, text = "I TOLD MY" },
	{ from = 24.27, to = 24.63, text = "TEACHER" },
	{ from = 24.59, to = 25.32, text = "SHE GAVE ME" },
	{ from = 25.20, to = 25.71, text = "DETENTION" },
	{ from = 25.85, to = 26.63, text = "I TOLD MY" },
	{ from = 26.51, to = 26.80, text = "DAD" },
	{ from = 26.73, to = 27.52, text = "HE CLOSED THE" },
	{ from = 27.40, to = 27.96, text = "CURTAINS" },
	{ from = 28.09, to = 28.76, text = "SO I MADE" },
	{ from = 28.64, to = 29.15, text = "A SIGN" },
	{ from = 29.28, to = 30.23, text = "A REALLY BIG" },
	{ from = 30.11, to = 30.35, text = "ONE" },
	{ from = 30.51, to = 31.05, text = "IT SAID" },
	{ from = 31.10, to = 31.62, text = "HELLO" },
	{ from = 31.75, to = 32.39, text = "AND I HELD" },
	{ from = 32.27, to = 32.77, text = "IT UP TO" },
	{ from = 32.65, to = 33.30, text = "THE GLASS" },
	{ from = 33.43, to = 34.20, text = "FOR A WHOLE" },
	{ from = 34.09, to = 34.44, text = "WEEK" },
	{ from = 34.67, to = 35.43, text = "NOTHING HAPPENED" },
	{ from = 35.57, to = 36.40, text = "THEN A GIANT" },
	{ from = 36.40, to = 37.41, text = "FINGER WROTE BACK" },
	{ from = 37.58, to = 38.05, text = "IT WROTE" },
	{ from = 38.18, to = 38.61, text = "HI" },
	{ from = 38.74, to = 39.56, text = "I RAN AND" },
	{ from = 39.44, to = 40.32, text = "GOT THE WHOLE" },
	{ from = 40.20, to = 40.65, text = "TOWN" },
	{ from = 40.78, to = 41.48, text = "BUT WHEN THEY" },
	{ from = 41.36, to = 41.78, text = "CAME" },
	{ from = 41.78, to = 42.66, text = "THE WORD WAS" },
	{ from = 42.54, to = 42.90, text = "GONE" },
	{ from = 43.04, to = 43.88, text = "AND THE MAYOR" },
	{ from = 43.76, to = 44.66, text = "WAS FURIOUS" },
	{ from = 44.79, to = 45.96, text = "THERE IS NOBODY" },
	{ from = 45.84, to = 46.38, text = "OUT THERE" },
	{ from = 46.43, to = 47.02, text = "HE YELLED" },
	{ from = 47.15, to = 48.04, text = "SO THEY MARCHED" },
	{ from = 47.92, to = 48.43, text = "ME TO THE" },
	{ from = 48.30, to = 48.75, text = "EDGE" },
	{ from = 48.89, to = 49.88, text = "EVERYBODY CAME" },
	{ from = 49.88, to = 50.60, text = "SOMEBODY EVEN" },
	{ from = 50.48, to = 51.09, text = "BROUGHT POPCORN" },
	{ from = 51.62, to = 52.81, text = "ANY LAST WORDS" },
	{ from = 53.07, to = 53.55, text = "SAID THE MAYOR" },
	{ from = 53.69, to = 54.17, text = "YEAH" },
	{ from = 54.36, to = 54.72, text = "I SAID" },
	{ from = 54.74, to = 55.69, text = "LOOK BEHIND YOU" },
	{ from = 55.91, to = 56.76, text = "AND THE WHOLE" },
	{ from = 56.64, to = 57.82, text = "SKY WAS ONE" },
	{ from = 57.70, to = 58.67, text = "GIANT EYE" },
	{ from = 58.80, to = 59.84, text = "NOBODY SCREAMED" },
	{ from = 59.88, to = 60.93, text = "NOBODY EVEN MOVED" },
	{ from = 61.20, to = 62.09, text = "THEN THE FINGER" },
	{ from = 61.97, to = 62.92, text = "WROTE ONE MORE" },
	{ from = 62.80, to = 63.05, text = "THING" },
	{ from = 63.22, to = 64.23, text = "ARE YOU STUCK" },
	{ from = 64.37, to = 65.19, text = "AND THE MAYOR" },
	{ from = 65.07, to = 65.85, text = "STARTED TO CRY" },
	{ from = 65.98, to = 67.14, text = "BECAUSE HE ALWAYS" },
	{ from = 67.02, to = 67.35, text = "KNEW" },
	{ from = 67.48, to = 68.13, text = "HE MADE A" },
	{ from = 68.01, to = 68.73, text = "SIGN TOO" },
	{ from = 68.61, to = 69.19, text = "WHEN HE WAS" },
	{ from = 69.07, to = 69.47, text = "A KID" },
	{ from = 69.60, to = 70.70, text = "BUT NOBODY EVER" },
	{ from = 70.58, to = 71.25, text = "WROTE BACK" },
	{ from = 71.43, to = 72.35, text = "THEN WE HEARD" },
	{ from = 72.23, to = 72.88, text = "A COIN DROP" },
	{ from = 73.01, to = 73.78, text = "AND ANOTHER ONE" },
	{ from = 73.87, to = 74.73, text = "AND ANOTHER ONE" },
	{ from = 74.87, to = 75.70, text = "AND ALL THE" },
	{ from = 75.58, to = 76.83, text = "SHELVES STARTED TO" },
	{ from = 76.71, to = 77.06, text = "TURN" },
	{ from = 77.20, to = 78.22, text = "SHE BOUGHT US" },
	{ from = 78.10, to = 78.40, text = "ALL" },
	{ from = 78.54, to = 79.44, text = "EVERY HOUSE" },
	{ from = 79.58, to = 80.31, text = "EVERY SHOP" },
	{ from = 80.35, to = 81.16, text = "EVEN THE MAYOR" },
	{ from = 81.29, to = 81.98, text = "IT TOOK HER" },
	{ from = 81.86, to = 82.85, text = "WHOLE PIGGY BANK" },
	{ from = 82.98, to = 83.80, text = "NOW WE LIVE" },
	{ from = 83.68, to = 84.74, text = "ON HER WINDOWSILL" },
	{ from = 84.77, to = 85.72, text = "AND OUR SUN" },
	{ from = 85.60, to = 86.48, text = "IS THE REAL" },
	{ from = 86.36, to = 86.56, text = "ONE" },
	{ from = 86.69, to = 87.50, text = "BUT LAST NIGHT" },
	{ from = 87.47, to = 88.20, text = "I LOOKED UP" },
	{ from = 88.08, to = 88.94, text = "AT HER SKY" },
	{ from = 89.25, to = 90.11, text = "AND IT BLINKED" },
}
function S.caption(t) for i, c in S.CHUNKS do local n = S.CHUNKS[i + 1]; if t >= c.from and t < math.min(c.to, n and n.from or 1e9) then return c.text end end return "" end

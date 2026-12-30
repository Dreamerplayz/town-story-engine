-- made by timing.py from the voice
S.LENGTH = 90.93
local T = {
	{ 0.00, 2.44 }, -- In this town, we live inside a vending machine.
	{ 2.78, 4.76 }, -- And tonight, they're throwing me off the shelf.
	{ 5.10, 7.18 }, -- Because I said somebody is WATCHING us.
	{ 7.52, 10.57 }, -- I'm twelve. I live on shelf B, between the chips and the gum.
	{ 10.91, 12.93 }, -- Our sun is a light bulb. It buzzes.
	{ 13.27, 15.13 }, -- Our sky is a big piece of glass.
	{ 15.47, 18.02 }, -- And everybody knows there's nothing behind the glass.
	{ 18.36, 20.15 }, -- The mayor says it's just a painting.
	{ 20.49, 22.60 }, -- But every day, at noon, the painting BLINKS.
	{ 22.94, 25.44 }, -- I told my teacher. She gave me detention.
	{ 25.78, 28.14 }, -- I told my dad. He closed the curtains.
	{ 28.48, 30.55 }, -- So I made a sign. A really big one.
	{ 30.89, 31.95 }, -- It said, "HELLO?"
	{ 32.29, 33.81 }, -- And I held it up to the glass.
	{ 34.15, 35.89 }, -- For a whole week, nothing happened.
	{ 36.23, 37.97 }, -- Then a giant finger wrote back.
	{ 38.31, 39.30 }, -- It wrote, "HI."
	{ 39.64, 41.10 }, -- I ran and got the whole town!
	{ 41.30, 43.14 }, -- But when they came, the word was gone.
	{ 43.48, 44.82 }, -- And the mayor was FURIOUS.
	{ 45.16, 47.24 }, -- "There is NOBODY out there!" he yelled.
	{ 47.58, 48.96 }, -- So they marched me to the edge.
	{ 49.30, 51.87 }, -- Everybody came. Somebody even brought popcorn.
	{ 52.21, 53.96 }, -- "Any last words?" said the mayor.
	{ 54.30, 56.19 }, -- "Yeah," I said. "Look behind you."
	{ 56.53, 58.85 }, -- And the whole sky was one giant EYE.
	{ 59.19, 61.44 }, -- Nobody screamed. Nobody even moved.
	{ 61.78, 63.54 }, -- Then the finger wrote one more thing.
	{ 63.88, 64.74 }, -- "ARE YOU STUCK?"
	{ 65.08, 66.56 }, -- And the mayor started to cry.
	{ 66.90, 68.18 }, -- Because he always knew.
	{ 68.52, 70.43 }, -- He made a sign too, when he was a kid.
	{ 70.77, 72.30 }, -- But nobody ever wrote back.
	{ 72.64, 73.98 }, -- Then we heard a coin drop.
	{ 74.32, 75.82 }, -- And another one. And another one!
	{ 76.02, 77.74 }, -- And all the shelves started to turn.
	{ 78.08, 79.10 }, -- She bought us ALL.
	{ 79.44, 81.56 }, -- Every house. Every shop. Even the mayor.
	{ 81.90, 83.38 }, -- It took her whole piggy bank.
	{ 83.72, 86.84 }, -- Now we live on her windowsill, and our sun is the REAL one.
	{ 87.18, 89.14 }, -- But last night, I looked up at HER sky.
	{ 89.48, 90.34 }, -- And it blinked.
}
S.CHUNKS = {
	{ from = 0.00, to = 0.81, text = "IN THIS TOWN" },
	{ from = 0.81, to = 1.58, text = "WE LIVE INSIDE" },
	{ from = 1.47, to = 2.65, text = "A VENDING MACHINE" },
	{ from = 2.79, to = 3.47, text = "AND TONIGHT" },
	{ from = 3.36, to = 4.00, text = "THEY'RE THROWING" },
	{ from = 3.89, to = 4.37, text = "ME OFF THE" },
	{ from = 4.26, to = 4.97, text = "SHELF" },
	{ from = 5.10, to = 5.92, text = "BECAUSE I SAID" },
	{ from = 5.81, to = 6.51, text = "SOMEBODY IS" },
	{ from = 6.40, to = 7.39, text = "WATCHING US" },
	{ from = 7.52, to = 8.12, text = "I'M TWELVE" },
	{ from = 8.00, to = 8.72, text = "I LIVE ON" },
	{ from = 8.60, to = 9.15, text = "SHELF B" },
	{ from = 9.03, to = 10.05, text = "BETWEEN THE CHIPS" },
	{ from = 9.93, to = 10.69, text = "AND THE GUM" },
	{ from = 10.91, to = 11.69, text = "OUR SUN IS" },
	{ from = 11.57, to = 12.39, text = "A LIGHT BULB" },
	{ from = 12.27, to = 13.05, text = "IT BUZZES" },
	{ from = 13.29, to = 14.05, text = "OUR SKY IS" },
	{ from = 13.94, to = 14.65, text = "A BIG PIECE" },
	{ from = 14.54, to = 15.34, text = "OF GLASS" },
	{ from = 15.48, to = 16.18, text = "AND EVERYBODY" },
	{ from = 16.07, to = 16.83, text = "KNOWS THERE'S" },
	{ from = 16.72, to = 17.61, text = "NOTHING BEHIND THE" },
	{ from = 17.50, to = 18.23, text = "GLASS" },
	{ from = 18.36, to = 19.17, text = "THE MAYOR SAYS" },
	{ from = 19.05, to = 19.81, text = "IT'S JUST A" },
	{ from = 19.69, to = 20.27, text = "PAINTING" },
	{ from = 20.49, to = 21.19, text = "BUT EVERY DAY" },
	{ from = 21.08, to = 21.71, text = "AT NOON" },
	{ from = 21.60, to = 22.21, text = "THE PAINTING" },
	{ from = 22.10, to = 22.81, text = "BLINKS" },
	{ from = 22.95, to = 23.59, text = "I TOLD MY" },
	{ from = 23.48, to = 24.13, text = "TEACHER" },
	{ from = 24.29, to = 24.86, text = "SHE GAVE ME" },
	{ from = 24.75, to = 25.65, text = "DETENTION" },
	{ from = 25.79, to = 26.43, text = "I TOLD MY" },
	{ from = 26.32, to = 26.83, text = "DAD" },
	{ from = 26.94, to = 27.58, text = "HE CLOSED THE" },
	{ from = 27.47, to = 28.35, text = "CURTAINS" },
	{ from = 28.48, to = 29.21, text = "SO I MADE" },
	{ from = 29.09, to = 29.63, text = "A SIGN" },
	{ from = 29.51, to = 30.46, text = "A REALLY BIG" },
	{ from = 30.34, to = 30.67, text = "ONE" },
	{ from = 30.90, to = 31.44, text = "IT SAID" },
	{ from = 31.33, to = 32.16, text = "HELLO" },
	{ from = 32.30, to = 32.96, text = "AND I HELD" },
	{ from = 32.85, to = 33.30, text = "IT UP TO" },
	{ from = 33.19, to = 34.02, text = "THE GLASS" },
	{ from = 34.16, to = 34.74, text = "FOR A WHOLE" },
	{ from = 34.63, to = 35.07, text = "WEEK" },
	{ from = 34.96, to = 36.10, text = "NOTHING HAPPENED" },
	{ from = 36.23, to = 37.08, text = "THEN A GIANT" },
	{ from = 36.96, to = 38.09, text = "FINGER WROTE BACK" },
	{ from = 38.31, to = 38.87, text = "IT WROTE" },
	{ from = 38.76, to = 39.51, text = "HI" },
	{ from = 39.65, to = 40.28, text = "I RAN AND" },
	{ from = 40.17, to = 40.70, text = "GOT THE WHOLE" },
	{ from = 40.59, to = 41.31, text = "TOWN" },
	{ from = 41.30, to = 41.77, text = "BUT WHEN THEY" },
	{ from = 41.66, to = 42.20, text = "CAME" },
	{ from = 42.16, to = 42.78, text = "THE WORD WAS" },
	{ from = 42.67, to = 43.35, text = "GONE" },
	{ from = 43.49, to = 44.12, text = "AND THE MAYOR" },
	{ from = 44.01, to = 45.03, text = "WAS FURIOUS" },
	{ from = 45.16, to = 46.29, text = "THERE IS NOBODY" },
	{ from = 46.17, to = 46.74, text = "OUT THERE" },
	{ from = 46.62, to = 47.36, text = "HE YELLED" },
	{ from = 47.58, to = 48.40, text = "SO THEY MARCHED" },
	{ from = 48.28, to = 48.89, text = "ME TO THE" },
	{ from = 48.77, to = 49.08, text = "EDGE" },
	{ from = 49.31, to = 50.32, text = "EVERYBODY CAME" },
	{ from = 50.44, to = 51.10, text = "SOMEBODY EVEN" },
	{ from = 50.99, to = 52.08, text = "BROUGHT POPCORN" },
	{ from = 52.21, to = 53.29, text = "ANY LAST WORDS" },
	{ from = 53.17, to = 54.08, text = "SAID THE MAYOR" },
	{ from = 54.30, to = 54.70, text = "YEAH" },
	{ from = 54.58, to = 55.22, text = "I SAID" },
	{ from = 55.10, to = 56.31, text = "LOOK BEHIND YOU" },
	{ from = 56.53, to = 57.53, text = "AND THE WHOLE" },
	{ from = 57.41, to = 58.36, text = "SKY WAS ONE" },
	{ from = 58.24, to = 58.97, text = "GIANT EYE" },
	{ from = 59.23, to = 60.24, text = "NOBODY SCREAMED" },
	{ from = 60.39, to = 61.65, text = "NOBODY EVEN MOVED" },
	{ from = 61.78, to = 62.58, text = "THEN THE FINGER" },
	{ from = 62.47, to = 63.21, text = "WROTE ONE MORE" },
	{ from = 63.10, to = 63.75, text = "THING" },
	{ from = 63.88, to = 64.86, text = "ARE YOU STUCK" },
	{ from = 65.09, to = 65.70, text = "AND THE MAYOR" },
	{ from = 65.59, to = 66.77, text = "STARTED TO CRY" },
	{ from = 66.92, to = 67.87, text = "BECAUSE HE ALWAYS" },
	{ from = 67.76, to = 68.39, text = "KNEW" },
	{ from = 68.52, to = 69.19, text = "HE MADE A" },
	{ from = 69.07, to = 69.60, text = "SIGN TOO" },
	{ from = 69.48, to = 70.19, text = "WHEN HE WAS" },
	{ from = 70.06, to = 70.55, text = "A KID" },
	{ from = 70.77, to = 71.98, text = "BUT NOBODY EVER" },
	{ from = 71.86, to = 72.42, text = "WROTE BACK" },
	{ from = 72.64, to = 73.24, text = "THEN WE HEARD" },
	{ from = 73.13, to = 74.19, text = "A COIN DROP" },
	{ from = 74.33, to = 75.05, text = "AND ANOTHER ONE" },
	{ from = 75.08, to = 76.03, text = "AND ANOTHER ONE" },
	{ from = 76.02, to = 76.70, text = "AND ALL THE" },
	{ from = 76.58, to = 77.65, text = "SHELVES STARTED TO" },
	{ from = 77.53, to = 77.86, text = "TURN" },
	{ from = 78.10, to = 78.80, text = "SHE BOUGHT US" },
	{ from = 78.69, to = 79.31, text = "ALL" },
	{ from = 79.44, to = 80.26, text = "EVERY HOUSE" },
	{ from = 80.14, to = 80.95, text = "EVERY SHOP" },
	{ from = 80.83, to = 81.68, text = "EVEN THE MAYOR" },
	{ from = 81.90, to = 82.40, text = "IT TOOK HER" },
	{ from = 82.29, to = 83.59, text = "WHOLE PIGGY BANK" },
	{ from = 83.72, to = 84.46, text = "NOW WE LIVE" },
	{ from = 84.34, to = 85.50, text = "ON HER WINDOWSILL" },
	{ from = 85.38, to = 86.12, text = "AND OUR SUN" },
	{ from = 86.00, to = 86.75, text = "IS THE REAL" },
	{ from = 86.63, to = 86.96, text = "ONE" },
	{ from = 87.18, to = 88.03, text = "BUT LAST NIGHT" },
	{ from = 87.92, to = 88.52, text = "I LOOKED UP" },
	{ from = 88.41, to = 89.35, text = "AT HER SKY" },
	{ from = 89.48, to = 90.55, text = "AND IT BLINKED" },
}
function S.caption(t) for i, c in S.CHUNKS do local n = S.CHUNKS[i + 1]; if t >= c.from and t < math.min(c.to, n and n.from or 1e9) then return c.text end end return "" end

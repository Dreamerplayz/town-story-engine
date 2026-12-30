-- made by timing.py from the voice
S.LENGTH = 85.00
local T = {
	{ 0.00, 2.14 }, -- In this town, we live inside a vending machine.
	{ 2.58, 4.35 }, -- And tonight, they're throwing me off the shelf.
	{ 4.71, 6.37 }, -- Because I said somebody is WATCHING us.
	{ 6.82, 10.17 }, -- I'm twelve. I live on shelf B, between the chips and the gum.
	{ 10.79, 12.86 }, -- Our sun is a light bulb. It buzzes.
	{ 13.29, 14.95 }, -- Our sky is a big piece of glass.
	{ 15.25, 17.28 }, -- And everybody knows there's nothing behind the glass.
	{ 17.75, 18.99 }, -- The mayor says it's just a painting.
	{ 19.41, 21.91 }, -- But every day, at noon, the painting BLINKS.
	{ 22.45, 24.26 }, -- I told my teacher. She gave me detention.
	{ 24.69, 26.58 }, -- I told my dad. He closed the curtains.
	{ 27.00, 28.89 }, -- So I made a sign. A really big one.
	{ 29.18, 30.17 }, -- It said, "HELLO?"
	{ 30.59, 31.75 }, -- And I held it up to the glass.
	{ 32.21, 33.81 }, -- For a whole week, nothing happened.
	{ 34.15, 35.58 }, -- Then a giant finger wrote back.
	{ 35.82, 36.76 }, -- It wrote, "HI."
	{ 37.23, 38.69 }, -- I ran and got the whole town!
	{ 39.12, 40.89 }, -- But when they came, the word was gone.
	{ 41.28, 42.50 }, -- And the mayor was FURIOUS.
	{ 42.79, 44.64 }, -- "There is NOBODY out there!" he yelled.
	{ 45.05, 46.25 }, -- So they marched me to the edge.
	{ 46.57, 48.74 }, -- Everybody came. Somebody even brought popcorn.
	{ 49.20, 50.78 }, -- "Any last words?" said the mayor.
	{ 51.15, 52.91 }, -- "Yeah," I said. "Look behind you."
	{ 53.40, 55.55 }, -- And the whole sky was one giant EYE.
	{ 55.97, 57.88 }, -- Nobody screamed. Nobody even moved.
	{ 58.28, 59.70 }, -- Then the finger wrote one more thing.
	{ 60.22, 60.95 }, -- "ARE YOU STUCK?"
	{ 61.42, 62.53 }, -- And the mayor started to cry.
	{ 62.87, 63.88 }, -- Because he always knew.
	{ 64.27, 65.79 }, -- He made a sign too, when he was a kid.
	{ 66.18, 67.42 }, -- But nobody ever wrote back.
	{ 68.00, 69.08 }, -- Then we heard a coin drop.
	{ 69.36, 70.79 }, -- And another one. And another one!
	{ 71.08, 72.78 }, -- And all the shelves started to turn.
	{ 73.14, 74.02 }, -- She bought us ALL.
	{ 74.28, 76.47 }, -- Every house. Every shop. Even the mayor.
	{ 76.80, 77.97 }, -- It took her whole piggy bank.
	{ 78.35, 81.26 }, -- Now we live on her windowsill, and our sun is the REAL one.
	{ 81.74, 83.65 }, -- But last night, I looked up at HER sky.
	{ 84.05, 84.66 }, -- And it blinked.
}
S.CHUNKS = {
	{ from = 0.00, to = 0.81, text = "IN THIS TOWN" },
	{ from = 0.80, to = 1.54, text = "WE LIVE INSIDE" },
	{ from = 1.42, to = 2.26, text = "A VENDING MACHINE" },
	{ from = 2.58, to = 3.13, text = "AND TONIGHT" },
	{ from = 3.20, to = 3.87, text = "THEY'RE THROWING" },
	{ from = 3.75, to = 4.30, text = "ME OFF THE" },
	{ from = 4.18, to = 4.47, text = "SHELF" },
	{ from = 4.71, to = 5.41, text = "BECAUSE I SAID" },
	{ from = 5.29, to = 6.03, text = "SOMEBODY IS" },
	{ from = 5.91, to = 6.49, text = "WATCHING US" },
	{ from = 6.82, to = 7.47, text = "I'M TWELVE" },
	{ from = 7.88, to = 8.43, text = "I LIVE ON" },
	{ from = 8.31, to = 8.89, text = "SHELF B" },
	{ from = 8.98, to = 9.90, text = "BETWEEN THE CHIPS" },
	{ from = 9.79, to = 10.29, text = "AND THE GUM" },
	{ from = 10.79, to = 11.57, text = "OUR SUN IS" },
	{ from = 11.45, to = 12.07, text = "A LIGHT BULB" },
	{ from = 12.25, to = 12.98, text = "IT BUZZES" },
	{ from = 13.29, to = 14.09, text = "OUR SKY IS" },
	{ from = 13.97, to = 14.64, text = "A BIG PIECE" },
	{ from = 14.52, to = 15.07, text = "OF GLASS" },
	{ from = 15.25, to = 15.87, text = "AND EVERYBODY" },
	{ from = 15.75, to = 16.49, text = "KNOWS THERE'S" },
	{ from = 16.37, to = 17.11, text = "NOTHING BEHIND THE" },
	{ from = 16.98, to = 17.40, text = "GLASS" },
	{ from = 17.75, to = 18.52, text = "THE MAYOR SAYS" },
	{ from = 18.40, to = 19.01, text = "IT'S JUST A" },
	{ from = 18.89, to = 19.11, text = "PAINTING" },
	{ from = 19.41, to = 20.23, text = "BUT EVERY DAY" },
	{ from = 20.25, to = 20.84, text = "AT NOON" },
	{ from = 20.92, to = 21.66, text = "THE PAINTING" },
	{ from = 21.54, to = 22.03, text = "BLINKS" },
	{ from = 22.45, to = 23.07, text = "I TOLD MY" },
	{ from = 22.95, to = 23.27, text = "TEACHER" },
	{ from = 23.45, to = 24.06, text = "SHE GAVE ME" },
	{ from = 23.94, to = 24.38, text = "DETENTION" },
	{ from = 24.69, to = 25.35, text = "I TOLD MY" },
	{ from = 25.23, to = 25.49, text = "DAD" },
	{ from = 25.66, to = 26.35, text = "HE CLOSED THE" },
	{ from = 26.21, to = 26.70, text = "CURTAINS" },
	{ from = 27.00, to = 27.57, text = "SO I MADE" },
	{ from = 27.45, to = 27.88, text = "A SIGN" },
	{ from = 28.12, to = 28.92, text = "A REALLY BIG" },
	{ from = 28.80, to = 29.01, text = "ONE" },
	{ from = 29.18, to = 29.64, text = "IT SAID" },
	{ from = 29.85, to = 30.29, text = "HELLO" },
	{ from = 30.59, to = 31.14, text = "AND I HELD" },
	{ from = 31.02, to = 31.44, text = "IT UP TO" },
	{ from = 31.32, to = 31.87, text = "THE GLASS" },
	{ from = 32.21, to = 32.86, text = "FOR A WHOLE" },
	{ from = 32.74, to = 33.05, text = "WEEK" },
	{ from = 33.29, to = 33.93, text = "NOTHING HAPPENED" },
	{ from = 34.15, to = 34.85, text = "THEN A GIANT" },
	{ from = 34.85, to = 35.70, text = "FINGER WROTE BACK" },
	{ from = 35.82, to = 36.23, text = "IT WROTE" },
	{ from = 36.51, to = 36.88, text = "HI" },
	{ from = 37.23, to = 37.92, text = "I RAN AND" },
	{ from = 37.80, to = 38.53, text = "GOT THE WHOLE" },
	{ from = 38.41, to = 38.80, text = "TOWN" },
	{ from = 39.12, to = 39.70, text = "BUT WHEN THEY" },
	{ from = 39.59, to = 39.95, text = "CAME" },
	{ from = 40.08, to = 40.81, text = "THE WORD WAS" },
	{ from = 40.69, to = 41.01, text = "GONE" },
	{ from = 41.28, to = 41.98, text = "AND THE MAYOR" },
	{ from = 41.86, to = 42.62, text = "WAS FURIOUS" },
	{ from = 42.79, to = 43.77, text = "THERE IS NOBODY" },
	{ from = 43.65, to = 44.10, text = "OUT THERE" },
	{ from = 44.26, to = 44.76, text = "HE YELLED" },
	{ from = 45.05, to = 45.80, text = "SO THEY MARCHED" },
	{ from = 45.68, to = 46.12, text = "ME TO THE" },
	{ from = 45.98, to = 46.37, text = "EDGE" },
	{ from = 46.57, to = 47.40, text = "EVERYBODY CAME" },
	{ from = 47.52, to = 48.13, text = "SOMEBODY EVEN" },
	{ from = 48.02, to = 48.53, text = "BROUGHT POPCORN" },
	{ from = 49.20, to = 50.19, text = "ANY LAST WORDS" },
	{ from = 50.48, to = 50.90, text = "SAID THE MAYOR" },
	{ from = 51.15, to = 51.56, text = "YEAH" },
	{ from = 51.78, to = 52.10, text = "I SAID" },
	{ from = 52.27, to = 53.09, text = "LOOK BEHIND YOU" },
	{ from = 53.40, to = 54.11, text = "AND THE WHOLE" },
	{ from = 53.99, to = 54.97, text = "SKY WAS ONE" },
	{ from = 54.85, to = 55.67, text = "GIANT EYE" },
	{ from = 55.97, to = 56.84, text = "NOBODY SCREAMED" },
	{ from = 57.01, to = 57.89, text = "NOBODY EVEN MOVED" },
	{ from = 58.28, to = 59.03, text = "THEN THE FINGER" },
	{ from = 58.91, to = 59.71, text = "WROTE ONE MORE" },
	{ from = 59.59, to = 59.82, text = "THING" },
	{ from = 60.22, to = 61.07, text = "ARE YOU STUCK" },
	{ from = 61.42, to = 62.11, text = "AND THE MAYOR" },
	{ from = 61.99, to = 62.65, text = "STARTED TO CRY" },
	{ from = 62.87, to = 63.84, text = "BECAUSE HE ALWAYS" },
	{ from = 63.72, to = 64.00, text = "KNEW" },
	{ from = 64.27, to = 64.82, text = "HE MADE A" },
	{ from = 64.70, to = 65.31, text = "SIGN TOO" },
	{ from = 65.19, to = 65.68, text = "WHEN HE WAS" },
	{ from = 65.56, to = 65.91, text = "A KID" },
	{ from = 66.18, to = 67.10, text = "BUT NOBODY EVER" },
	{ from = 66.98, to = 67.54, text = "WROTE BACK" },
	{ from = 68.00, to = 68.77, text = "THEN WE HEARD" },
	{ from = 68.65, to = 69.22, text = "A COIN DROP" },
	{ from = 69.36, to = 70.02, text = "AND ANOTHER ONE" },
	{ from = 70.19, to = 70.91, text = "AND ANOTHER ONE" },
	{ from = 71.08, to = 71.78, text = "AND ALL THE" },
	{ from = 71.66, to = 72.70, text = "SHELVES STARTED TO" },
	{ from = 72.58, to = 72.90, text = "TURN" },
	{ from = 73.14, to = 74.00, text = "SHE BOUGHT US" },
	{ from = 73.88, to = 74.14, text = "ALL" },
	{ from = 74.28, to = 75.04, text = "EVERY HOUSE" },
	{ from = 75.17, to = 75.79, text = "EVERY SHOP" },
	{ from = 75.91, to = 76.59, text = "EVEN THE MAYOR" },
	{ from = 76.80, to = 77.38, text = "IT TOOK HER" },
	{ from = 77.26, to = 78.09, text = "WHOLE PIGGY BANK" },
	{ from = 78.35, to = 79.04, text = "NOW WE LIVE" },
	{ from = 78.92, to = 79.81, text = "ON HER WINDOWSILL" },
	{ from = 79.91, to = 80.70, text = "AND OUR SUN" },
	{ from = 80.58, to = 81.32, text = "IS THE REAL" },
	{ from = 81.20, to = 81.40, text = "ONE" },
	{ from = 81.74, to = 82.42, text = "BUT LAST NIGHT" },
	{ from = 82.55, to = 83.17, text = "I LOOKED UP" },
	{ from = 83.05, to = 83.77, text = "AT HER SKY" },
	{ from = 84.05, to = 84.78, text = "AND IT BLINKED" },
}
function S.caption(t) for i, c in S.CHUNKS do local n = S.CHUNKS[i + 1]; if t >= c.from and t < math.min(c.to, n and n.from or 1e9) then return c.text end end return "" end

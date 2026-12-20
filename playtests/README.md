# Season 1 playtests

Run `python3 playtests/run.py` from the project root for a full build and two Mesen runs per level. Pass one or more names to narrow the run, e.g. `python3 playtests/run.py baby nachos`. Look in the printed temporary directory for controller logs and PPM screenshots. The script enables Mesen Lua file access for these local tests.

Each run boots a separate copy of the built cartridge. The test sets the initial save to the relevant checkpoint, then uses controller inputs from the title onward. Scripts read symbols to time inputs. They don't test unlocking the whole season in one sitting. The test samples Mesen's SNES audio envelopes every third frame. A pass requires all five music voices to have played, at least one effect to have overlapped music, and music to have been active within 150 frames of victory. Inspect the screenshots and try the timing and sound by hand to judge the feel and mix.

## Winning routes

- **turbo** — Run on green, release during the warning and stay grounded on red. Change lanes around furniture, jump the full-width obstacles early on green. Grab the back glove in the laundry and the front glove in the basement. At the bathroom reverse direction and run left through three rooms. Grab the front glove and then the back one. Vault the furniture without waiting for green on the way back. Once you join, press Start for the six-block outdoor Turbo Cup. Run right on GO, take the back lane past the first dumpster, then vault the striped barriers with B about half to one body length away. Move toward the sidewalk for near bins and toward the curb at the bottom for far bins. Beat both workers to the checkered stripe by the portable toilets. A loss restarts the Cup.
- **cafe** — Buy coffee at the left counter. Tap A in the gold band three times. Walk around the chairs to the booth. Pick answers 2, 1, 3, 2, 1 from the top. Memorize each ticket and wait for GO. Use the face buttons to repeat X-Y-X, A-B-Y-B, then X-A-X-Y-B. Go right to the door and tap A about four times a second during each pull.
- **mud** — Collect and deliver each receipt separately. Jump approaching pies and give the receipt to your wife with A. In the bathroom, check the new direction after every bite. The last bite in room five wins the game.
- **baby** — Follow the carpet right, up, left, up, right. Mirror those turns in the aisles and go right again in the lobby. Tap B as Jarvis reaches each teal strip to build a lead. When a photographer patrols the center of a lane, save the next dash for the B cue. A plain dash lasts half as long but takes just as long to recharge. Keep the GAP meter above zero and collect three crowns per room. The early route runs without a dash until the crowd catches up, then retries. The late route misses a camera, retries, then waits eight frames at each upward turn in the first two rooms. In the lobby it waits twelve frames per turn and skips the last teal strip in the middle lane.
- **gp** — Hold B, follow the blue arrows to draft, pass during the pickup and tap A when Paul exposes his windows. Dodge oil and traffic, taking the wheels to stay in control. In the two-lap runoff collect at least three wheels and finish ahead.
- **nachos** — Work left, right, middle. Cross all three sections of each layer, climb down and tap A to eat. On platter two chase the loaded chips to center, left, right respectively. Reverse the order to right, left, middle on platter three, where the plates arrive at center, right and left.
- **biker** — Hold B. Take the first gold arrow in the near lane for the motorcycle, far for the bicycle, near for the car, far for the bus and near for the stroller. Stay grounded on ramps and jump double barriers about one bike length away. Get both arrows on each of the last two blocks. Start block six far, move near after the ramp and back to far after the bicycle. Reverse this pattern on seven. Jump the middle and final double fences on each.
- **hog** — Tap A as the star crosses the gold band. Hold B after three bites. In heat four check the new position after each swallow. Tests lose that heat, retry with Start and win.
- **tug** — Watch the side dancers for four beats, then copy them for four. Reach 54 hits in 68 including the four encore takes. The first reply is left, right, rest, tug. Tests miss 15 notes, retry and hit all 68.
- **wilson** — Track the tilted wig. The first guest wears green in the back left. Run diagonally up-left and press A when the triangle appears under him. The triangle shows grab range for anyone. B reveals the client once per party. The upper bar measures the current appointment. Party clocks of 16, 19, 21 and 24 seconds only run when you can chase. The last party mirrors the start positions. The late route waits until the last half second of each chase.
- **pink** — Hold Right. Tap B about two body lengths before ground pranks, a little closer for paired cushions. Slide under batter with Down. Watch for the double batter in the park before the home stretch. Jump the last meatball and run until the photo flash.
- **carol** — Hold Right, Down and Y for pavement enemies. Grab gold spread and blue laser pickups. X cycles weapons. Jump as airborne fire comes within two body lengths and press A at full cheer. Expect extra runners in the Bone Gates. In the arena, release Right and stay left. Fire at the legs, jump as the low fireball crosses the central skull, and keep firing while ascending and descending to hit the ribs. Hold Down while jumping for final skull shots. Stay grounded under the high return shot.
- **hotdog** — Hold B, steer up to the blue window, then tap A when the smash prompt appears. Steer toward the airborne jacket, collect it and steer around the barricade and sedan before heading back up. Pick up at least four suits from five stores in each of three districts. In district three look for the single open lane in each barricade. Start retries the current district. The early route tests getting caught, then clips a barrier on purpose and checks that the cruiser closes in and falls out of view again after more pickups. The late route deliberately misses the quota. Both check that the cruiser follows lane changes with a delay.
- **records** — Seed a completed version 4 season and replay Baby through the gallery. Compare the saved best against a low prior score and a higher one. Check the adjacent campaign bytes and an unrelated high score.
- **gallery** — Test Level Select with six and thirteen clears. Check that Right from Christmas and Left from Turbo Time both reach Hot Dog Car. Check L/R page changes. Verify the gold NEXT marker on Biker Guy after clearing Nachos. Check horizontal and vertical movement, the locked eighth card, replay entry via Start and A, Select to return to the same thumbnail, B to exit and unchanged save data. This navigation test ends at the title screen.

## Adding a level

Give each level owner a separate development copy. Keep the shared menu, save format, sound slots and ROM build under one integrator. Prototype a new decision or payoff and record a route that can be played from on-screen cues. Add the level to the runner in save order and supply its Lua play function. Exercise a loss, Start retry, and two timing variants through the win screen. Rerun the full suite after integrating and review screenshots from the combined build.

## Cartridge and save compatibility

The cartridge uses 128 LoROM banks of 32 KiB each (4 MiB total). The linker usage report omits completely empty banks. Use the full ROM size when estimating remaining space.

Keep level indices stable. Append new levels before SKETCH_COUNT, and keep their intro, music module and test order aligned. Level Select has two pages with eight slots each. Each page has a budget of 512 background tiles. The save format supports 64 levels. Version 4 uses 139 bytes of battery-backed SRAM. The first 11 bytes store signature S, version 4, the zero-based next campaign index, and eight bytes of clear flags (least significant bit first). The next 128 bytes hold 64 unsigned 16-bit little-endian personal bests. Version 3 saves retain the checkpoint and clear bits with all records initialized to zero. An index equal to the current level count becomes playable when the next level ships. Start New resets the campaign position and retains replay unlocks and bests. Campaign and gallery wins can set records. Only campaign wins advance the checkpoint.

The early Biker Guy run seeds a completed version 2 six-level campaign and uses Level Select to enter the next campaign stage. The late run uses Continue. Both verify that victory advances the campaign.

For the original six levels, early tests boot from version 2 and late tests from version 3. Both verify the actual SRAM bytes after victory. Old saves convert in memory and are written on the next campaign save or new record. Version 1 infers the next level from consecutive clears. Version 2 saves with all six flags and checkpoint zero count as completed.

## Personal bests

Each win shows the run score and the best for that game. The level card gives the scoring cue, and Level Select shows the best for a cleared game once a record exists. A failed attempt alone cannot set a record.

| Game | What earns extra points |
| --- | --- |
| Turbo Time | Finish the return trip quickly and avoid return retries. Each pixel ahead of the faster worker earns 20 more points. |
| Both Ways | Keep the order and interview accurate, echo orders quickly and open the door early. |
| Mudpies | Deliver all 15 receipts for up to 26,740 points. Each retry costs 500 points down to the score floor. |
| Baby of the Year | Finish quickly, avoid getting caught and save travel time by dashing. |
| Focus Group | Collect more runoff wheels and finish farther ahead of Paul. |
| Loaded Nachos | Finish the last platter early with fewer strikes. |
| Biker Guy | Finish with more time remaining. |
| Best Hog | Aim near the center of each zone and win the heats by more bites. |
| TC Tuggers | Earn 150 per hit and another 150 per perfect beat. |
| Wilson's Toupees | Save time and roars, and minimize misses in each party. |
| Pink Bag | Save time and avoid hits. |
| A Christmas Carol | Drop Bonies and keep armor through checkpoints. Retrying rolls points back to stage entry. |
| Hot Dog Car | Each suit earns 1,000. Each point of police lead at a district exit earns 25. Retry restores the score from the previous district. |

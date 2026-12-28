# Fishing games: what to copy, what to avoid

Checked 28 Dec 2026. Steam scores cover English reviews that day. Player reviews are opinion. Ideas only: copy no files, code, names or art.

## Objective: what should this game copy and avoid?

### Takeaway
Make one deep rod fight, two or three quick net/trap jobs, and short crossings where something happens. The loudest complaints: travel crowding out fishing, slow chores with no skip, and bugs that eat a haul.

### Cited Findings
| Game (year) | Steam positive | Lesson |
|---|---|---|
| Webfishing (2024) | 97% of 50,164 | Simple catch, social play |
| Dredge (2023) | 96% of 33,597 | Short loop; top negative reviews say the catching game barely changes |
| Dave the Diver (2023) | 96% of 52,301 | Catch method changes catch quality |
| Sailwind (2021, 1.0 Dec 2026) | 87% of 1,947 | Sailing can be the game, but waits hurt |
| Fishing Planet (2015) | 84% of 29,921 | Deep tackle; 2–4 hour endgame fights and shop anger players |
| Russian Fishing 4 (2021) | 80% of 7,861 | Realism; unexplained losses frustrate |
| Fishing: North Atlantic (2020) | 77% of 1,511 | Good gear, slow chores, bugs |
| The Angler (2022) | 71% of 3,154 | Beautiful, too much walking |
| Ships at Sea (2024, early access) | 67% of 1,564 | No time skip |

Sources: store pages, e.g. [Dredge](https://store.steampowered.com/app/1562430), [The Angler](https://store.steampowered.com/app/1408610), [Ships at Sea](https://store.steampowered.com/app/1266540); top negative reviews for [Dredge, 2023](https://steamcommunity.com/app/1562430/negativereviews/?browsefilter=toprated) and [Fishing Planet, Jan 2026](https://steamcommunity.com/app/380600/negativereviews/?browsefilter=toprated). Other lessons are sourced below.

### Inferences
| Copy as an idea | Avoid |
|---|---|
| RDR2: tire the fish against its run, reel when it rests | Reel-only or hours-long fights |
| Dredge: failing a skill check slows you, never costs everything | Loud bite prompts that ignore the float |
| Barents Sea: soak times, sort the catch, fines for illegal keeps | Hand-sorting every animal with no speed-up |
| Dave the Diver: gentle capture = better quality | Best gear locked behind non-fishing errands |
| Sea of Thieves: design by encounter frequency; Dredge: time as the resource | A big map filled later; fuel chores |

### Gaps
- No controlled study of fishing feel found.

## Rod and line fights: how do liked games model them?

### Takeaway
The shared pattern: a readable bite, a separate hook set, then steer while it runs and reel while it rests.

### Cited Findings
| Game | Controls and rules | Numbers |
|---|---|---|
| Red Dead Redemption 2 | Hold LT to grip, RT to cast (longer hold = farther), RT to strike after nibbles turn into a firm bite, left stick against the run, rotate right stick to reel. Reeling during a run, or a fish getting behind a rock, snaps the line and loses the lure — [GameSpot, undated](https://www.gamespot.com/articles/red-dead-2-fishing-guide-how-to-fish-tips-for-catc/1100-6462779) | 13 legendary fish — [Digital Trends, 2021](https://www.digitaltrends.com/gaming/red-dead-redemption-2-legendary-fishing-guide); large fish take several minutes (GameSpot) |
| Final Fantasy XV | Hold RT to reel, follow stick cues, stop reeling at the tension warning; line at zero = fish lost — [GameSkinny, undated](https://www.gameskinny.com/tips/final-fantasy-xv-guide-how-to-fish/) | Line durability 1,000 / 1,500 / 2,000; rod defence 60–290; reel attack 130–330; skill cuts wear 25% then 50% — [FFXV wiki, undated](https://finalfantasyxv.fandom.com/wiki/Fishing) |
| Fishing Planet | Separate rod, reel and line load; drag has too few steps, one player says — [Steam thread, 2024–25](https://steamcommunity.com/app/380600/discussions/0/4406291673456245096) | Player rule: drag at 1/3–1/2 of the weakest line or leader (same thread) |
| Russian Fishing 4 | Heavy pressure, reeling during a run, or putting the rod down raises escape chance, per a reply that cites access to catch logs — [Steam thread, 2021+](https://steamcommunity.com/app/766570/discussions/9/4197887985813198362) | None published |
| Sega Bass Fishing | Manage direction, tension and rod height together; turning the fish eases tension; rod vibrates — [GameSpot, undated](https://www.gamespot.com/dreamcast/sports/segabassfishing/review.html) | Weight target against a timer |
| Stardew Valley | Keep the fish inside a rising/falling bar — [wiki, live](https://stardewvalleywiki.com/Fishing) | Bite wait 0.6–30 s; bar 96 of 568 px at level 0, 176 at level 10 |
| Zelda: Twilight Princess | Season changes on each visit and changes the fish; the over-strong sinking lure is confiscated — [Zelda Dungeon, undated](https://www.zeldadungeon.net/wiki/Hena%27s_Fishing_Hole) | – |

- Unexplained loss is the pain point: one Russian Fishing 4 player played hundreds of hours before learning a hook-set input existed (thread above).
- The Angler's launch criticism: monotonous controls, and a flashy bite alert even when the float had not moved — [Automaton, 1 Sep 2022](https://automaton-media.com/articles/newsjp/20220901-217164/).
- A 2018 taxonomy rates visible fish and a real struggle above hidden button prompts — [Game Developer](https://gamedeveloper.com/disciplines/taxonomy-of-fishing-mini-games).

### Inferences
Proposed starting values (mine, to playtest, not from any game):

| Item | Start value |
|---|---|
| Bite wait | 5–25 s, shorter near signs of fish |
| Hook window | 0.6–1.0 s after the float goes under; nibbles first |
| Tension | (fish pull + reel pull − rod give) ÷ line strength |
| Drag slips | at 40% of line strength by default |
| Line break | above 100% for 0.7 s, not instantly |
| Hook slips | below 10% for 1.5 s |
| Fight length | small 10–20 s, good 45–90 s, trophy 3–5 min cap |
| Snag | mangrove roots, rocks, net stakes; steer away or cut the line |

- Feedback order: rod bend, line angle, reel clicks, rising line hum, gamepad rumble, then a thin arc near the hand. Always say why a fish was lost.
- Hold-to-reel by default, circular reel optional; mouse left/right sets rod side.

### Gaps
- No official tension formula found for any game listed.
- Ghost of Tsushima not checked; Twilight Princess rod controls not confirmed.

## Nets, traps and lines: what makes them interesting or boring?

### Takeaway
Nets and pots work as a plan you set, leave and return to. They bore when each unit needs the same hand work.

### Cited Findings
| Game | Mechanic | Numbers |
|---|---|---|
| Dredge | Pots left at a depth; trawl net fishes while you sail — [Gameranx, 2023](https://gameranx.com/features/id/460847/article/dredge-complete-guide-to-fishing/) | Pots last 3–8 days, 1–3 catches a day, cost $20–300, repair $15–40 — [wiki, live](https://dredge.wiki.gg/wiki/Crab_Pots) |
| Fishing: Barents Sea | Net set by steering to keep a marker centred; hauled with matching key presses; mistakes tear it; crew can haul instead — [wiki, undated](https://fishingbarentssea.fandom.com/wiki/Fishing?oldid=872) | Longline soak 4–48 h, best 18–24; crab pots at least 20 h, spoil after 48; 100 or 250 crabs per pot |
| Dave the Diver | Crab traps at bubbling rocks, better bait helps — [Destructoid, undated](https://destructoid.com/?p=415548). Gentle capture gives top grade — [Prima, 2023](https://primagames.com/gaming/how-to-catch-3-star-sharks-in-dave-the-diver) | Trap fills in 1–2 min |
| Moonglow Bay | Net catches the same kinds as the rod; story asks for 90 species — [Node Gamers, 2021, 7/10](https://nodegamers.com/2021/11/23/moonglow-bay-review) | 151 species; net aiming fiddly, repetitive — [Nintendo Life, 2024, 5/10](https://nintendolife.com/reviews/switch-eshop/moonglow-bay) |

What players call boring:
- Placing and baiting 40 pots one by one — [North Atlantic thread, 2020](https://steamcommunity.com/app/1264250/discussions/0/2998794978539621936).
- About 5 minutes to sort one pot, times 20 pots; also saves blocked by a glitched pot — [North Atlantic reviews, 2021–22](https://steamcommunity.com/app/1264250/negativereviews/?browsefilter=toprated).
- Small starter boat too hard to line up with a longline in waves — [Ships at Sea reviews, 2025](https://steamcommunity.com/app/1266540/negativereviews/?browsefilter=toprated).

### Inferences
- Give each water its own gear, e.g. gill or lift net on the lake, tide-timed set-bag net at the river mouth, longline at sea (confirm against the Bangladesh research).
- Set: 20–40 s of steering. Soak: game hours. Haul: 30–60 s with surprises. Sort: one sweep, keep or release.
- Do three units by hand, then crew repeats the rest. Saves must never lose a haul.
- Nets must catch different things from the rod (Moonglow Bay's did not).

### Gaps
- North Atlantic details come from reviews only.

## Boat play and open world: what makes water worth crossing?

### Takeaway
Judge the map in minutes between events, not kilometres. Keep the boat obedient and let players skip dull stretches.

### Cited Findings
- Dredge spends daylight because fuel felt tedious; waves never push the boat; motion is simple damped sines, after about six months of tuning. Places were spaced from the intended top speed — [Game Developer, Apr 2023](https://www.gamedeveloper.com/design/trawling-in-the-deep-how-black-salt-games-made-spooky-fishing-rpg-i-dredge-i-).
- Calm days lure Dredge players into foggy nights — [Game Developer on a GCAP talk, Oct 2023](https://www.gamedeveloper.com/production/leveraging-the-unseen-to-turn-players-worst-fears-against-them-in-dredge). Length: just over 10 hours — [GameSpot, 2023, 7/10](https://gamespot.com/reviews/dredge-review-grant-us-eels/1900-6418049/).
- Sea of Thieves aimed for a ship encounter every 15–30 minutes on average and tuned island counts to fit — [TweakTown, undated, pre-launch](https://www.tweaktown.com/news/60911/sea-thieves-map-15-30-minute-ship-encounters/index.html).
- Wind Waker HD added a sail nearly twice as fast; its producer named boat speed as the top fix — [Zelda Universe, 2013](https://zeldauniverse.net/2013/09/17/aonuma-wwhds-sailing-almost-twice-as-fast-removing-wws-gamecube-island-replacing-the-tingle-tuner-and-more/).
- Sailwind crossings can take real hours; one review wants less waiting, more storms — [Cinevva, Dec 2026](https://app.cinevva.com/game-reviews/2026-12-11-sailwind-indie-game-design).

Complaints about The Angler (one 64 km² preserve at launch — [Game Developer, 2022](https://www.gamedeveloper.com/game-platforms/reeling-in-players-with-the-design-of-call-of-the-wild-angler)):
- One player logged 100 minutes travelling and 20 fishing in a 2-hour session, and wanted fast travel at every water — [Steam reviews, Jan 2023](https://steamcommunity.com/app/1408610/negativereviews/?browsefilter=toprated).
- Others cite 12 launch species, waveless water, no kept trophies, and gear locked behind non-fishing missions (same page, 2022–23).
- Exploring levelled players faster than fishing (Automaton, 1 Sep 2022, above).
- Development ended 14 Jan 2025 because the audience was too small — [Avalanche](https://avalanchestudios.com/stories/angler-important-update).

Complaints about sea sims: North Atlantic removed rough seas after trawlers broke in them, so it felt like a lake (Steam, 2023, above). Ships at Sea has 30-minute autopilot trips without a time skip, and few other boats or birds (Steam, 2024–26, above).

### Inferences
- Targets: first fish within 2 minutes; something to notice every 30–60 s; nearest ground 1–2 min away; longest crossing 4–6 min; 60% or more of a session on fishing.
- Fast travel between visited ghats, rest until tide or dawn, and troll while moving so crossings earn.
- Fill the water: other boats, birds over shoals, net stakes, ferries, weather fronts.
- Real chop, damped steering, a calm-sea option.

### Gaps
- Raft not researched. No published boat speeds in metres per second found.

## Collection and progression: how big, how rolled, why replay?

### Takeaway
The lists checked run from 80 to 151 entries. Bell-curve sizes with a rare tail give endless small records cheaply.

### Cited Findings
| Game | List size | How size and rarity roll |
|---|---|---|
| Dredge | 128 at launch: 67 normal, 61 mutated — [guide, 2023](https://camzillasmom.com/where-are-the-fish-in-dredge-all-encyclopedia-location-guide-dredge-2023/) | Trophy 7.5%, or 40% baited; at least 5 catches between trophies; mutation 1% day, 3% night, cap 35% — [data-mine, undated](https://steamah.com/dredge-aberrant-chance-other-stats-list/) |
| Animal Crossing: New Horizons | 80 — [Nookipedia, live](https://nookipedia.com/wiki/Fish) | Shadow size hints at species; many are year-round, most appear in summer |
| Webfishing | Not confirmed | Normal curve: mean 1.25× and deviation 0.55× the species average. Above 2.25×: 3.45%; above 2.75×: 0.32%. Value 0.6×–4.25× — [wiki, live](https://webfishing.wiki.gg/wiki/Size) |
| Stardew Valley | Not checked | Size = min + (max − min) × (zone ÷ 5) × ((skill + 2) ÷ 10) × 0.9–1.1. Quality steps at 0.33 and 0.66; perfect catch lifts one grade; treasure 15% — [wiki, live](https://stardewvalleywiki.com/Fishing) |

- RDR2 fish have preferred weather, and early morning is best (GameSpot, above).

### Inferences
- Start with 40–60 real species, 15–20 per water, with distinct fights.
- Weight roll: normal curve, mean 1.0×, deviation 0.25×, clipped at 0.3–2.2×. Use weight ≈ a × length³ per species. Trophy = top 3%, with a pity counter of about 25 catches.
- Tide, hour, season, depth, bait and weather each multiply odds by 0.3–3×. The logbook shows learned conditions as local knowledge, not percentages.
- Progress through boats, gear, places and people; no paid gates.

### Gaps
- Odds are from wikis or data-mining, not developers.

## Technical: what works in three.js / WebGL2?

### Takeaway
Use 8–12 Gerstner waves in the shader with the same function on the CPU. FFT is optional visual detail; reading it back is the costly part.

### Cited Findings
| Topic | Evidence |
|---|---|
| GPU readback | Synchronous 256×256 read stalled 5–15 ms; async runs ~2+ frames late. Ocean plus one boat: CPU 5.5 ms sync, 0.46 ms async (GTX 1070 Ti, Unreal) — [Chalmers thesis, 2022](https://odr.chalmers.se/bitstreams/72eeb17c-9864-4265-8b9f-81ab66f05545/download) |
| Matching CPU/GPU waves | Pirate game: 12 Gerstner waves with an exact CPU copy; about 2 MB; players still flagged crest judder at 144 Hz and a hard camera — [forum, Nov 2026](https://discourse.threejs.org/t/tides-of-fortune-an-open-world-pirate-game-in-three-js-with-zero-asset-files/96867) |
| Hull sampling | Pusula blends three seas by colour, wave height and sky, samples four hull points and adapts resolution — [forum, Dec 2026](https://discourse.threejs.org/t/pusula-a-cozy-fishing-game-across-three-seas/98792.md) |
| Water inside the hull | Render the boat silhouette to a mask, clip water by live wave height — [forum, Nov 2025](https://discourse.threejs.org/t/parametric-boat-with-dynamic-water-masking/88150) |
| Underwater look | Paid kit ($75): three FFT bands, Snell's window, fog, rays, caustics; WebGPU first, WebGL2 fallback; no timings — [blog, May 2026](https://ilikekillnerds.com/2026/05/21/i-built-tidewater-threejs-ocean-kit/) |
| Fish shoals | Sway, pivot, travelling body wave and twist in the vertex shader; no bones — [Godot docs, after ABZÛ's GDC talk](https://docs.godotengine.org/en/stable/tutorials/performance/vertex_animation/animating_thousands_of_fish.html) |
| Instancing | 10,000 copies at 6,056 triangles held the 60 fps cap; 100,000 fell to 20 fps (RTX 5070 Ti, 720p) — [forum, Oct 2026](https://discourse.threejs.org/t/three-js-plant-instancing-benchmark-240-desktop-samples-csv-json-and-a-standalone-harness/95719.md) |
| Renderer | 4,000 separate meshes: WebGLRenderer 4.5 ms, WebGPURenderer 9.7 ms CPU (r183, one user's test) — [forum, May 2026](https://discourse.threejs.org/t/webgpurenderer-2x-slower-cpu-and-5-10x-slower-first-frame-than-webglrenderer-on-many-mesh-scenes-r183-same-on-both-backends/91904) |

### Inferences
- My own timing (Node 22, 2.1 GHz Xeon, no rendering): 12 waves with 3 correction passes cost 0.017 ms per frame for 12 hull points; a 48-point verlet line with 20 passes cost 0.05 ms. CPU cost is negligible.
- Stay on WebGLRenderer unless a WebGPU-only effect is essential.
- Line: straight when tight, verlet when slack, drawn as a screen-width ribbon.
- Fish: one detailed hooked fish, 200–500 instanced shoal fish, dark shapes beyond. Prototype the split view early.

### Gaps
- Pusula is the closest browser rival; not played, no timings given. No phone or split-view costs found.

## Ethics: who handles release, size limits and protected species well?

### Takeaway
Fishing: Barents Sea is the best model found: legality is part of sorting. Fishing Planet has rules but new players find them confusing.

### Cited Findings
- Barents Sea (King Crab DLC): open July–October; keep males, return females, or pay a fine in port (wiki above).
- Fishing Planet: basic licences limit keeps and cause fines; advanced ones lift this. New players report surprise fines — [Steam thread, 2017](https://steamcommunity.com/app/380600/discussions/0/135508489637295853).
- The Angler releases every fish; one reviewer says the lack of any kept trophy put a friend off the game (Steam, Feb 2023, above).

### Inferences
- Release should pay: photo, measured record, reputation, healthier stock next season. Never sell legality as a paid licence.
- Teach at the moment of choice: a measuring board, a clear size mark, a first warning from a fellow fisher.
- Closed seasons move the player to other legal work.
- Protected animals (dolphins, turtles, sharks, rays) are net surprises to free, never targets.

### Gaps
- No game found that models hilsa-style closures. Legal sizes, dates and species must come from the Bangladesh research.

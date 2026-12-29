# Three Waters: rules for the builder

A browser fishing game in an open world. Third person, whole boat in view. Start from `reference/`, which already runs. Port it, do not redesign it.

## Never break

1. **Open world.** Every water is open from the first minute. No level gates, no locked areas, no fixed missions, no loading screen between waters. Only the calendar closes fishing, and then there is other work.
2. **The whole boat is on screen, always**, with its wake. A panel may cover the water beside it, never the boat you steer.
3. **Look comes from `reference/look`.** Keep the shaders, light, water and camera. Change a water in `waters.js`, not in a shader.
4. **Two weathers only:** warm light at about four in the afternoon, or real rain. Three seconds from one to the other. No grey, no sunset, no night.
5. **Warm land and sky, cool water.** Compare with `handover/benchmark/00-the-colours-to-follow.jpg` before and after any change to colour.
6. **Speed blur and lens blur stay visible in a still picture.** Do not lower them. Each has a switch in settings.
7. **Screens come from `reference/ui/kit.js`.** Plates lean 6 degrees, letters stand upright, one amber button per screen. No italics. **No outlines** around buttons, cards or panels. What is chosen gets one stroke of white paint with dark letters. Solid amber is for the go button and one live number, and is never see-through. Words that stand in the sky get a dark plate behind them.
8. **`tanziro.com` in the bottom right corner of every screen.** On the phone too.
9. **Jobs never run out.** Use `src/sim/jobs.js`. Same seed, same offers.
10. **You cannot lose.** A fish gets away, a job pays less. Nothing is taken from you. A lost fish always says why.
11. **Protected animals go back and never pay.** Closed seasons are real. Keep dates in `src/sim/calendar.js`.
12. **People and places with respect.** No army camps, borders, refugee camps, real sinkings or debt jokes. Name communities, never "tribal". See `handover/01-game.md`.
13. **No file from anybody else's game.**

## Stack

- Plain JavaScript modules, three.js from `lib/`, WebGL2. No bundler, no framework, no TypeScript, no server. What is in the folder is what runs.
- The game lives in `docs/`. GitHub Pages serves `main` from `/docs`. No GitHub Actions.
- `docs/` starts as a copy of `reference/look` with `reference/ui` beside it. Leave `reference/` untouched so it can be compared.
- No CDN at run time. Relative paths only, lower case names, no spaces.
- Saves in `localStorage` through `sim/skipper.js`. The game must still run when storage is blocked.

## Working

- Build first, test last. Before the last milestone the only check is: the page opens, plays, and shows no console error.
- Push each milestone straight to `main`. Keep `handover/STATUS.md`: done, next, changed from the plan and why. Ten lines at most.
- Every milestone ends with something new to play.
- When a file here is wrong, fix the file and say so.
- Do not add packages, currencies, fuel, energy, upgrades or tutorials that the handover does not ask for.

## Budgets

| | Limit | Now |
|---|---|---|
| First load | 12 MB | 16.8 MB. People (2.5 MB), three.js not minified (2.4 MB) and the lake (4.2 MB) are the largest |
| Each further water | 3 MB | 2.5 to 2.9 MB |
| Waters in memory | 2 | 2 while crossing |
| Draw calls, main picture | 60 | 20 to 48 |
| Triangles, main picture | 750,000 | 128,000 to 858,000 in the 28 pictures. Reserve Bazar, where you start: 653,000 low, 827,000 medium, 950,000 high |
| Frame, on a laptop with built-in graphics, medium | 22 ms | not measured, no graphics card was available |

If medium misses 22 ms, let the picture shrink by itself, never below half. If it still misses, cut in this order: mirror size, `houses`, `near`, `cards`, MSAA. Never the blur or the water.

## Traps already hit

- `new THREE.Vector4()` starts with w = 1. The fish skin reads w as how far it bends. Write all four numbers.
- Two waters that swap must have the **same wave length and direction**, or the sea slides under the boat. Only the height of the waves may change.
- The lake is 13 m higher than the river. The rule for which side you are on is `level()` in `world.js`. The same rule stands in `glsl.js`, `sea.js`, `bake_water.py` and `draw_maps.py`. Change all five or none. When the lake falls in the dry months the water stays at 0 and the bed comes up instead (`sink` in `world.js`), so this rule never changes.
- Moving the player between two sheets moves the camera's last matrix too (`Engine.jump`), or one frame smears.
- Clouds and showers built from the angle round you show a seam in the north. Build them from the direction as a vector.
- Birds and shoals wander. Ask `where(ground, time)`, never `ground.x`.
- A colour bound to a variable in Figma loses its see-through value. Write the opacity back in a second step.
- Colours are what you see on screen. There is no linear or HDR step. Do not turn on three.js colour management or tone mapping.
- A `//` comment inside a one-line shader swallows the rest of that line. Use `/* */`.

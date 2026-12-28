# The world

![The world map](../reference/ui/img/map_world.jpg)

Four square sheets of real land and water, laid out as one world of about 20 by 15 km. Everything is pressed together about 3.6 times, so a real 28 km becomes 7.7 km of game. A slow boat crosses from Kuakata to the Kaptai dam in 23 minutes.

| Sheet | Side | What it is | Places |
|---|---|---|---|
| Kaptai Lake | 7.7 km | Red banks, forest, two arms and a gorge, drowned trees | 13 |
| Kuakata | 7.7 km | Low coast, creeks, mangrove, long shallow sea | 9 |
| The chars | 3.8 km | Mud islands halfway, nobody around | 3 |
| Cox's Bazar | 7.7 km | River mouth, islands, hills behind a long beach, deep water | 8 |

## Real and not real

- **Real:** the shape of the shore, the hills, and where forest, field and town lie. From satellite data, see `credits.md`.
- **Pressed together:** the distance between the three places. Nobody can sail from Rangamati to Cox's Bazar in ten minutes.
- **Moved:** Char Bijoy, Andharmanik, Sonadia and Inani stood outside the squares and were brought in.
- **Opened:** narrow passages on the lake were widened to 78 m, so every place can be reached by water.
- **Ours:** the gorge between the lake and the sea, and the boat trolley over the dam. Whether boats really cross the Kaptai dam on rails was looked for and not confirmed.
- The bed under the water is invented from the slope of the shore. No depth chart was used.

## Reaching places

- All 33 places reach each other. The next place is usually 1.2 km away, two to three minutes. The furthest pair is 29 km.
- Straight over open water with the throttle held, the boat finds a **long pace**, up to 55% faster. It ends when you turn.
- You can go at once to any landing you have been to, unless you carry something. The fish in your ice get as old as the trip would have made them.
- How often something new comes into view is measured in `07-the-open-world.md`. Kuakata's open sea is the emptiest. Fill it first.

## Files

| File | What |
|---|---|
| `handover/tools/world/waters.py` | One entry per sheet: middle, size, places, channels. **Edit this** |
| `handover/tools/world/bake_water.py` | Makes `reference/look/world/<sheet>/` from it |
| `handover/tools/world/draw_maps.py` | Makes the maps of the interface |
| `reference/look/src/sim/voyage.js` | Where the sheets lie, the seams, the gorge, the dam |
| `reference/look/src/sim/places.js` | Names, lines, who buys, finds, runs |

A fourth water is one entry in `waters.py`, one in `waters.js`, one in `places.js` and one seam in `voyage.js`. St Martin's was left out: it is a protected area, and its fishing rules were not found.

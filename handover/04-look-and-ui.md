# Look and interface

## The picture

Warm cream light at about four in the afternoon over cool blue-green water. Or real rain. Nothing between.

`handover/benchmark/00-the-colours-to-follow.jpg` is the picture the colours follow. Open it before touching light. The others in that folder are frames of this prototype.

| Rule | Where |
|---|---|
| Sun 25 degrees up, sky turned towards cream by `glow` | `waters.js`, `WARM` |
| Water keeps its blue: the mirror on the water is cooler than the sky it shows | `sea.js`, `cool` |
| Rain has broken light in it, and rougher water | `waters.js`, `RAIN` |
| Blur: 5.5 pixels far, 11 near at 1080p; streaks on what rushes past | `glsl.js`, `shutter` and `dof` |
| Foam always has a cause: a hull, a splash, a shore, a storm | `sea.js` |
| One wind bends trees, cloth, water and boat | `windK`, `Shower.wind` |

How the frames measured against that picture (`look_check.py` of the game-realism skill): shores and landings pass. **Open sea stays a little cooler than the guard asks**, 0.96 to 1.04 where it wants 1.03, because half of the frame is water. That is accepted. Shuvolong fall is too dark, in the shade of its own cliff: give it a patch of sun.

## What still looks like a prototype

1. **The first ten metres of the shore.** Bare red bank and round bushes. Add roots, stones, reeds, pots, ropes, net poles, steps.
2. **Bushes repeat.** Two more shapes and a mix of three greens.
3. **People** are simple and stand still. Close to the camera only your own fisher is good enough.
4. **Fish skins** are painted by numbers. Good at arm's length, plain in close-up.
5. **Houses** have flat roofs of one colour. Rust, patches, washing on a line.

## Screens

29 screens, 26 for a computer and 3 for a phone, in `reference/ui/kit.js` as lists of shapes. `draw.js` turns them into one SVG. The page, the running prototype and Figma come from the same list.

| Group | Screens |
|---|---|
| Sailing | 01 Title, 02 On the water, 13 A new place, 20 Somebody beside you |
| Rod | 03 Fish under the birds, 04 Waiting, 05 The bite, 06 The fight, 07 It jumps, 08 Landed, 09 It goes back |
| Nets | 10 Throw net, 11 Laying the long net, 12 Hauling and sorting |
| Landings | 14 Selling, 15 Work, 16 Boatyard, 17 Night |
| World | 18 Map, 19 Fish book, 23 Over the dam, 24 Through the gorge |
| Weather | 21 Rain in two minutes, 22 In the rain |
| Stops | 25 Paused, 26 Settings |
| Phone | 27 Sailing, 28 The fight, 29 Landed |

### Rules

- **Plates lean, letters stand.** Dark plates lean 6 degrees. No outlines.
- **Hull paint.** Three strips in the colours of the water you are on, on the edge of every panel and under every big name. This is the one ornament. Do not add a second.
- **Amber** is for the go button and one live number: the distance to where you are going. Never see-through.
- **White paint** is for what is chosen, with dark letters on it.
- **Mint** is good, **coral** is a warning. Nothing else has these colours.
- Words over water have a soft shadow. **Words in the sky stand on a dark plate**, because the sky is cream and white letters drown in it.
- Corners only while you sail. The middle belongs to the water.
- Sentences are short and somebody could say them. "They hear the engine", not "Noise level high".

### Letters

Barlow Condensed for names and numbers, Barlow for sentences, Anek Bangla for Bangla and for the taka sign. Sizes and styles are on the Parts page in Figma.

### Colours

| Name | Value | Use |
|---|---|---|
| Plate | `#0b1216` | Panels 93%, HUD plates 62 to 84% |
| Button | `#18242b` | Everything you can press but should not |
| Amber | `#ffc126` | Go, and the one live number |
| Text, quiet, dim | `#f9faf7`, `#b9c6c9`, `#8fa0a6` | |
| Mint, coral | `#52f7b8`, `#ff7c55` | Good, warning |
| Hull paint | `BAND` in `kit.js` | Lake green, Kuakata orange, chars leaf, Cox's turquoise |

## Sound

Built in the browser, no files (`sound.js`, `sound.worklet.js`). The engine is fired stroke by stroke, a different one for each boat. It stops while you fish. Water, surf, rain and wind are filtered noise. The reel sings when the line is nearly at its end. **Measured, never heard.** Set the loudness by ear in milestone 2.

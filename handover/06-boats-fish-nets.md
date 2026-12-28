# Boats, fish and nets

## Boats

Longer and heavier boats turn wider and ride better. Weight, wind and wave act on all of them. Numbers in `waters.js`, `BOATS`; models from `handover/tools/models/boats.py`.

| Boat | From | Fish | Top speed | Feels like | Taka |
|---|---|---|---|---|---|
| Dingi ডিঙি | Kaptai Lake | 60 kg | 27 km/h | Light, narrow, first to turn | yours |
| Sampan সাম্পান | The south-east | 120 | 32 | High bow, easy in a harbour | 18,000 |
| Beach nouka নৌকা | Kuakata | 160 | 34 | Goes out through the surf | 42,000 |
| Bara nouka বড় নৌকা | Kaptai Lake | 260 | 30 | Long, steady, a roof for the rain | 70,000 |
| Moon boat চাঁদ নৌকা | Cox's Bazar | 300 | 37 | Rides over what others go through | 140,000 |
| Sea trawler ট্রলার | Fishery Ghat | 900 | 42 | Hard to stop, home in any sea | 360,000 |

Sizes follow the research: dingi 6 to 8 m, bara 10 to 12 m, moon boat 8.5 by 2.5 m with a pointed horn and a black hull. **The hull colours are guesses.** Prices are game numbers.

## Fish

39 kinds in `sim/species.js`: names, size, months, bait, where, what it pays, how it looks. All of them can be met; the test checks it.

- **Sourced prices:** chapila, kechki, ilish, koral, kala poa, lal koral, bol (`src: 1`). All other prices are ours.
- **Go back, never sold:** chitol, gojar, baghair, wild pangas, shapla pata (rays), hangor (sharks). Turtles in the net too. This is stricter than daily life, on purpose.
- **Least sizes:** rui, catla, mrigal and kalibaus 23 cm, ilish 25 cm from 1 November to 30 June.
- **Kala poa** pays 16,000 taka a kilo and is as rare as it should be. More often, and it breaks the money.
- Giant trevally has no Bangla name here, because no source gave one. Ask on the coast.
- Bol and lal koral: no source gives the species. Keep the local names.

## The fight

`sim/fight.js`. The line has a tension from 0 to 1. Over 1 for 0.7 seconds and it breaks. Under a tenth for 1.5 seconds and the hook falls out.

| The fish | You |
|---|---|
| Runs to one side | Lean to the other side, let the reel sing |
| Rises | Give line now |
| Jumps | Line loose, or it throws the hook |
| Dives, or makes for the stumps | Hold hard |
| Rests | Reel |

In 1,280 test fights each, a careful hand lands all, an ordinary hand 97%, and a hand that only reels 72%. Half are over in 27 seconds. The longest took two and a half minutes.

## Nets

- **Throw net:** the net opens and closes as you swing. At its widest it covers by far the most water. Small fish become bait.
- **Long net:** 120, 200 or 320 m. Good at 2 to 5 m/s, tangles when faster. Two minutes, then haul. Each fish comes over the side: hold to go on, Down to let it go. Too small shows in coral.
- Fine plastic net (current jal) is banned in Bangladesh and is not in the shop.

## The year

Real dates of 2026, in `sim/calendar.js`. The game starts on 14 September. One night is one week.

| Closed | Dates |
|---|---|
| Kaptai Lake | 25 April to 10 August |
| The sea | 15 April to 11 June |
| Ilish | 8 to 29 October |

For seven weeks both are closed. The boards change to carrying, guests, towing and lost nets. Correct the dates when a new year is announced: the 2027 dates were not found.

# How the open world works

What was learned from the open river in **Baich** (the boat racing game, folder `3d-game`), and what became of it here. Only ideas and numbers were taken. No code and no file, because Baich runs in Godot and this runs in three.js. Nothing in that folder was changed.

## Taken from Baich

| In Baich | Here | File |
|---|---|---|
| Set the pace first, then the content. Ten minutes of empty water must be a pleasure | The long pace: up to 55% faster in a straight line, gone when you turn | `boat.js` |
| Hold one button to go, or let it go on by itself | "Keep going" in settings: the engine stays on, you only steer | `main.js` |
| Never stuck | The boat slides off the ground and turns to deep water | `boat.js` |
| A water says its name when you arrive, once | Big name, Bangla name, one line, hull paint under it | screen 13 |
| The map is drawn by going there | Dark where you have not been. You draw 600 m to each side | `pages.js`, `shade` |
| Go at once to landings you know, not with cargo | The same, and the fish get older by the length of the trip | `pages.js`, `can` |
| Rain is a place, not a switch. You see it, and you can go round it | A shower up to 2 km wide walks over the map. It is told two minutes before. The wind blows out of it | `sim/weather.js` |
| Traffic follows lanes, as rows of numbers | 8 to 15 boats near you, each with a trade and a way | `sim/traffic.js` |
| Pull level with a crew for two seconds and they answer | Heaviest fish in four minutes, or first at the landing | `jobs.js`, `challenge` |
| What you carry changes how the boat moves | Weight, wind, rolling, and never below 40% pay | `jobs.js`, `Load` |
| Three offers that wait for you | The same | `jobs.js`, `board` |
| Finds that dress the boat | 21, with paint, prow pieces or a tin of money | `places.js` |
| A flag from every water | The same, from the first job you bring there | `places.js`, `FLAGS` |
| Runs from place to place against the clock | Eight routes | `places.js`, `RUNS` |
| The button that goes never answers a question | Space sails and fishes, E answers | `main.js` |
| A new save beside the old one | The same | `skipper.js` |
| Ten minutes with no goal. Do you want more? | The last test before it is done | `02-milestones.md` |

## Different here

- **You have a reason to stop.** In Baich you row through. Here every sign on the water is a question: what lives there?
- **Four sheets, not one river.** Two of them are in memory while you cross.
- **Time belongs to you.** It passes only when you sleep. No clock runs while you fish.

## Crossing from one water to the next

1. 2.4 km before the seam the next sheet begins to load. Nothing is shown.
2. At the seam there is only water: the nearest land is 424 m away.
3. Haze closes in to 420 m. The sea lies down.
4. The sheets swap behind the haze. Boat, camera, wake and wind move together. The waves have the same length and direction on both sides, so nobody feels it.
5. The haze opens. The new water says its name.

If the next sheet is late, the boat goes slowly in the haze. It never stops for a loading screen. Nets you left standing are brought to the next landing.

| Way | How it is hidden |
|---|---|
| Kuakata to the chars, the chars to Cox's | Sea haze |
| Lake to Cox's | A gorge with the same 60 m of bank repeated on both sheets. The two ends are equal to the millimetre |
| Lake down to the river | A trolley on rails takes your boat over the dam, 16 seconds, 13 m down |
| The outer edge | Weather. The wind turns you, at most 198 m out |

## Something every minute

Measured on routes between places, as seconds until something new comes into view:

| Water | Half of the way is under | Nine tenths are under | Longest |
|---|---|---|---|
| Lake | 10 s | 28 s | 44 s |
| Kuakata | 10 s | 38 s | 64 s |
| Chars | 10 s | 20 s | 24 s |
| Cox's Bazar | 12 s | 32 s | 89 s |

Measured again after milestone 4, at 10 m/s, on every way between two places. Before it, Kuakata's open sea had holes of three minutes. What fills them is in `docs/src/shore.js`, `sights`: floats with a flag, sleeping boats, racks, beached boats, buffalo, people pulling a net. Animals are in `docs/src/wild.js`.

**Do not** fill the map with marks. The map shows places you know, grounds you have seen, and one old fish. Everything else is found by looking up.

# Jobs, money and saves

## Jobs

`sim/jobs.js`. A landing offers three things. They stay until you take one, or until a night has passed. Same save, same landing, same week: same offers.

| Kind | Example | What can go wrong |
|---|---|---|
| Order | Two rui for Hasina, for a wedding, fresh | Not fresh enough |
| Carry | Clay pots to Shuvolong | Hard knocks, rain, or it melts. Ten goods, each with its own weakness |
| Guests | A painter to the hanging bridge | Rolling and rain. Six kinds of guests |
| Tow | A boat with no engine, 1 km out | A slow way home |
| Set free | A turtle in a net, a lost net | Nothing. It gives a better name, and a little money |

- What you carry changes the boat: weight, wind, how it turns.
- A job never pays below 40%, however badly it went.
- A good name (`S.name`) brings bigger orders. It never falls.
- The test made 19,305 offers: 190 to 25,420 taka. No landing was ever empty.

## Money

| | Hours of play until you can buy it |
|---|---|
| Wheel rod, ice box | 0.2 to 0.3 |
| Sampan | 1.4 |
| Beach nouka | 4.2 |
| Bara nouka | 9 |
| Moon boat | 22 |
| Sea trawler | 33 |

Measured at about 25,000 taka an hour. This is a game number. A real fisher at Kuakata earned 200 to 300 taka a day in 2023.

**Selling the same fish again on one day pays less**, down to 55%. That sends you after other fish and to other landings. Freshness is worth half of the price.

## Saves

`sim/skipper.js`. One save in `localStorage`, under `three-waters`. The old one is kept beside it, so a closed laptop costs nothing. A broken save falls back to the older one. A save from a newer version is left alone.

Saved: the week, money, boats and gear, fish in the ice, orders and job, the map you have drawn, places, finds, the fish book, crews beaten, old fish and their hints. Settings are saved apart.

## State of every part

| Part | State |
|---|---|
| Sailing, four sheets, seams, gorge, trolley | Runs |
| Rod, throw net, long net, 39 fish, eight tempers | Runs |
| Landings: sell, work, boatyard, night | Runs |
| Map, way on the map, going at once | Runs |
| Pause, fish book, settings, sound | Runs |
| Traffic, crews, contests, finds, showers, seasons, old fish | Runs |
| Saves | Runs |
| Mouse on buttons | Runs |
| Paint, prow pieces, flags, words on the bow | Runs. `sim/paint.js` decides, `skin.js` draws |
| Extras: roof keeps rain off | Runs, and all five are seen on the boat |
| Runs against the clock | Runs |
| Phone, gamepad | Runs |
| People at landings with things to say | Runs. `sim/buyers.js` |
| Lake level through the year | Runs. Down 1.5 m by April, back in August, in steps of half a metre (`lakeLow` in `calendar.js`). The land rises, the water stays at 0 (`sink` in `world.js`). At 2 m Bilaichhari is cut off |
| Text size, language | Run. The Bangla words are in `docs/ui/words.js`. What people say at the landings is still English and waits for a native reader |
| Credits | Runs: a button in the settings. Word for word from `credits.md`; the licence texts are in `docs/lib/licences.txt` and `docs/fonts/OFL.txt` |

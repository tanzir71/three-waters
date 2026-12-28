# Milestones

Each one is pushed to `main` and can be played from the link. Most of the logic already runs in `reference/look`. The work is to finish it, dress it and make it fast. **No tests before milestone 8.**

Column "state" in `05-jobs-and-saves.md` and `open-gaps.md` says what runs, what is built but not connected, and what is only planned.

## 1. The lake, a boat, a fish

**You can now:** open a link, sail out from Reserve Bazar, catch your first fish and sell it.

- Copy `reference/look` to `docs/`, and `reference/ui` to `docs/ui`. Fix the relative paths in `main.js`, `pages.js` and `index.html`.
- Remove `window.shoot`, the still mode and the test addresses from `docs/` only.
- Bring the first load under 12 MB: minified three.js, `props.glb` without the huts of other countries, one person model for the shore instead of all poses, and the other three waters after the title has appeared.
- Work out the plants in a worker. `gather.js` has no graphics in it, so it can move as it is.
- Redraw only what changed in the HUD: numbers ten times a second, plates never. Now the whole picture is drawn again every third frame.
- The picture shrinks by itself when a second of frames is slower than 22 ms, never below half.
- **Before going on:** write the frame rate of a laptop with built-in graphics into `handover/STATUS.md`.

## 2. Hands

**You can now:** use all three tools, on a phone too.

- Touch: screens 27, 28 and 29, for a phone held sideways. Thumbs left for turning and leaning, right for go, reel and give. No small keys.
- Gamepad: left stick turns, right trigger goes and reels, left trigger gives line, A strikes. Rumble when it takes the bait and when the line is nearly at its end.
- Arms follow the work: reeling, swinging the net, hauling. The poses are there, the movement between them is not.
- The long net shows how much is out (screen 11). Now it only speaks.
- Listen to every sound and set the loudness by ear. Nobody has heard them yet.

## 3. Every landing is a place

**You can now:** tie up at 33 landings and find people there.

- Three to eight people at each landing, doing what that place does: mending, icing, drying, selling, waiting for the boat.
- One buyer at each landing with a name and a way of talking. Lines in `jobs.js`.
- Umbrellas at Laboni, dry racks at Nazirartek, the hanging bridge, the auction floor at Mohipur. Most of the props are in `things.glb`.
- Fill the first ten metres of the shore. This is the largest gap in the pictures (see `04-look-and-ui.md`).
- Rails of the trolley at Kaptai follow the slope. Now they lie flat.

## 4. The open world is alive

**You can now:** cross from the hills to the open sea, and always see something worth a turn.

- Everything in `07-the-open-world.md`. The crossings, the trolley, the traffic, the crews, the showers, the finds and the map run already.
- Boats greet you when you pass, and a crew you have beaten remembers it.
- Crab colonies on Kauar Char, deer at the edge of Nijhum Dwip, egrets at the creeks, a fin beside the boat now and then. Look, do not catch.
- The run against the clock: eight routes are in `places.js`, `RUNS`. Show the time at the end, bronze, silver and gold.

## 5. Boats of your own

**You can now:** paint your boat, name it and stand its flags on it.

- The Paint button in the boatyard (screen 16). Paints and prow pieces from finds, flags from first jobs on each water, two words on the bow in Bangla or English.
- Repaint by colour and material: the exact hull colours are in `boats.py`.
- Extras show on the boat: roof, lamp, painted eyes, radio, tall flags. The roof already keeps the rain off what you carry.
- Fish lie in the ice where you can see them.

## 6. The year

**You can now:** live through a year, with the lake shut and the ilish running.

- The dates run already. Show them: buoys and a notice at each landing when a water is closed, fewer boats out, nets being mended on land.
- Work for the closed weeks: carrying, guests, towing, lost nets. The boards already change to these.
- Lake level: high in September, low in May. One number, `level`, with the shoreline moving. Do this last, and leave it out if it breaks the shore.

## 7. Old fish and the people who tell of them

**You can now:** follow three hints to a fish nobody has landed.

- The hints, the place on the map and the fish run already. Give each one a name, a mark on its skin and a longer fight.
- The fish book shows where and when you caught your best one, and what each kind likes, once you know.
- Bangla menu. Names are there in Bangla; the sentences need a native reader.

## 8. Test, then finish

**You can now:** trust it.

- `node handover/tools/check/test.mjs` runs every rule of the game without a picture. `play.mjs` presses real keys through every page. Point both at `docs/` and make them pass.
- A laptop with built-in graphics, a Mac, a real phone, a gamepad. Write down frame rates.
- Text size and language in settings.
- **The owner's test:** play ten minutes without a goal. If you want ten more, it is done.

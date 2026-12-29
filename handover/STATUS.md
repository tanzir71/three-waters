# Status

Done: milestone 1. `docs/` plays: sail, fish, sell, take jobs, buy a boat, cross to the sea. First load 10.4 MB, title after 4 seconds.
Speed: AMD Radeon built into a Ryzen 5 5600G, 1600x900, medium: 14.6 ms at Reserve Bazar, 13.2 ms on open water. No dedicated card.
Next: milestone 2.
Changed: sheets, models and heights are packed (`handover/tools/pack.mjs`, `docs/src/unpack.js`), value for value the same. 30 MB became 14 MB.
Changed: one woman and one man, bent into every pose by `docs/src/people.js`, instead of a stored model for each pose. Saves 2 MB and lets the arms move.
Changed: after the catch the camera stands further back, because the card covered the stern.
Not pushed: there is no GitHub repository for this game yet. Every milestone is a commit on `main`.

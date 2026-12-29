# Status

Live: https://tanzir71.github.io/three-waters/ (from `main`, folder `docs`). Done: milestones 1 to 8. `test.mjs` (42 checks of the rules) and `play.mjs` (28 checks with real keys) read `docs/` and pass.
Speed: AMD Radeon built into a Ryzen 5 5600G, 1600x900, medium: 14.4 ms at Reserve Bazar, 15.7 ms at Mohipur, 16.2 ms at worst on the open sea; the slowest 5 % take up to 34 ms. At most 58 draw calls and 723,000 triangles at all 33 landings, open and closed. First load 10.7 MB to the title, 11.0 MB with what follows quietly; each further water up to 1.9 MB.
Long runs: 55 minutes at the keys by a program, in all four waters: no error, 60 frames a second, memory flat.
Next: the owner's ten minutes. Then a Mac, a real phone, a real gamepad and a weaker laptop: none of them was tried.
Needs a native reader: all of `docs/ui/words.js`. What people say at the landings is not in Bangla yet.
Changed: sheets, models and heights are packed (`handover/tools/pack.mjs`, `docs/src/unpack.js`), value for value the same. Far houses are a light copy. The flags of the lake and of Cox's Bazar have new colours: the old ones looked like Andalusia and the Netherlands.
Changed: the camera moves aside for panels and walks round a boat that hides yours. The sea rises before the rain comes. Boats float higher, because storm waves stood over the edge.
Changed: you can see that the boat moves. The hull lifts the water, the bow throws spray, foam and flecks slide past, the view opens with speed, and she moves evenly from picture to picture.

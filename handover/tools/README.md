# Tools

Run everything from the top folder. The checks that need a browser want Chrome and one package: `npm i --no-save playwright-core`.

| What | How | Needs a browser |
|---|---|---|
| Every rule of the game in `docs/`: 33 places, crossings, 3,840 fights, 19,305 offers, saves, rain, traffic | `node handover/tools/check/test.mjs`, or one part: `test.mjs fight` | no |
| Real keys through every page of the game in `docs/`, a picture of each | `node handover/tools/check/play.mjs . /tmp/play` | yes |
| The 28 pictures of the prototype | `node handover/tools/check/shoot.mjs . /tmp/shots reference/look/shots.json 1600 900 high` | yes |
| The 29 screens as they were drawn | `node handover/tools/check/screens.mjs .` | yes |
| The fish for the fish book | `node handover/tools/check/sprites.mjs . reference/ui/img` | yes |
| Colours against the benchmark | `python handover/tools/check/look_check.py out.jpg --ref handover/benchmark/00-the-colours-to-follow.jpg a.jpg b.jpg` | no |
| The four sheets of land and water | `python handover/tools/world/bake_water.py reference/look/world` (numpy, scipy, opencv-python, rasterio; loads real data the first time) | no |
| The maps of the interface | `python handover/tools/world/draw_maps.py reference/look/world reference/ui/img` | no |
| Boats, people, things | `python handover/tools/models/build.py --out raw` then `pack.sh raw reference/look/models` (Blender as `bpy`, and `@gltf-transform/cli`) | no |
| The small files of `docs/` (sheets, models, pictures) from `reference/look` | `node handover/tools/pack.mjs`, or `--models <folder>` after building `crew` and `extra` with `build.py` and `gltf-transform weld` and `meshopt` | no |

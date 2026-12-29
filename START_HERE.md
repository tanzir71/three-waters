# Three Waters

A fishing game in the browser. One open world joins Kaptai Lake at Rangamati, Kuakata, the chars between, and Cox's Bazar. You sail your own boat, and you can go anywhere from the first minute. Sibling of Three Wheels.

## Start the build

1. Open this folder in Codex or Claude Code. Both read `AGENTS.md` by themselves.
2. Paste:

```
Read AGENTS.md, then handover/02-milestones.md. Build milestone 1 now and push it to main so I can play it on GitHub Pages. Then carry on through the other build milestones without stopping, pushing each one. Do not write tests or polish checks until the last milestone. After each push, tell me the link, what I can play now, and anything you changed from the handover.
```

For a long run without you, put the same text after `/goal`.

3. After milestone 1 you can open the page and catch your first fish near Reserve Bazar.

## Play

`node serve.mjs`, then:

- http://localhost:5173/docs/ is the game.
- http://localhost:5173/reference/look/ is the prototype it was built from.
- http://localhost:5173/reference/ui/ shows all 29 screens.
- http://localhost:5173/reference/look/fish.html shows all 39 fish.

| Key | What it does |
|---|---|
| Arrows or W A S D | Sail and steer. While a fish is on: lean, and Down gives line |
| Space | Cast, strike, reel. Swing the throw net. Drop the long net |
| R, B | Change what you fish with, change the bait |
| E | Tie up, ride the trolley over the dam, answer a crew |
| M, P or Esc, C, N | Map, pause, camera, sound |

Figma: https://www.figma.com/design/NZVYezxzolCuidkrrOJ1q0 (Lameh drafts; pages: Screens, Parts, Pictures)

## What is here

| Folder | What |
|---|---|
| `AGENTS.md` | The rules for whoever builds it |
| `handover/` | Game, milestones, world, how the open world works, look, jobs and saves, boats and fish, credits, open gaps |
| `handover/screens/` | Pictures of the 29 screens |
| `handover/benchmark/` | Frames to compare with, and the picture the colours follow |
| `handover/tools/` | Scripts that made the maps and models, and the checks |
| `handover/research/` | The research report and its notes, with sources |
| `docs/` | The game. GitHub Pages serves this folder |
| `reference/look/` | The running prototype: four sheets of water, six boats, 39 fish, the whole fishing logic |
| `reference/ui/` | The screens as data, and the code that draws them |

Name, prices and numbers are proposals. Change them in the data files, not in the code.

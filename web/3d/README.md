# 3D

The files of the 3D version of the story, the experiment the web reader
builds in `lillorepo`
(`packages/interactive_fiction/experiments/draft3d`, preview at
<https://interactive-fiction-draft3d.jorgelillo.workers.dev>). They are kept
here, next to the rest of the story's art, so the art lives in one place.

## What is here

| File | What |
|---|---|
| `worlds.json` | One entry per scene shown in 3D: its World Labs world id, the files below, how the picture was trimmed (`crop`), the camera that reproduces the picture (`fovY`, `pitch`), how far the view may turn (`bounds`), and characters laid in as cut-outs (`figures`) |
| `worlds/<scene>-500k.spz` | The room as Gaussian splats, the version the page loads (~7.5 MB) |
| `worlds/<scene>-collider.glb` | The room's collision mesh: where the clickable spots land |
| `worlds/bano-inside.jpg` | The bathroom painted from inside (the scene's own picture looks in from the doorway); its world grows from this |
| `worlds/cheshire-room-empty.jpg` | Room 207 with the door ajar and the bed empty: the Cheshire room's world grows from this |
| `worlds/cheshire-green.jpg` | The same picture with everything but Cheshire in green: the matte for her cut-out |
| `worlds/cheshire-cutout.png` | Cheshire cut out of the original picture, laid onto the bed in 3D so she stays sharp |
| `worlds/icon-1024.png`, `icon-cheshire-cat.jpg` | The home-screen icon (Cheshire's keychain) |
| `worlds/*-empty.jpg`, `*-inside.jpg` | The pictures worlds grow from, when not the scene's own |
| `worlds/*-cutout.png`, `*-mask.*` | Characters laid into their rooms, and the masks they were cut with |
| `prompts/` | The Gemini requests behind each picture, by chapter |

Every scene of chapters 1 and 2 is here: one world per room, the pictures the
worlds grow from where they differ from the scene's own (a room painted
without its character, a bathroom painted from inside), each character's
cut-out and the mask it was cut with, and `prompts/` — the exact Gemini
requests behind every picture, by chapter.

## How they are made

Every picture comes from the art bible (`art-bible.json`); every world grows
from one picture, so a room in 3D looks like its picture. The procedure, the
tools and their costs are in `lillorepo`'s `scene-3d` skill
(`packages/interactive_fiction/.claude/skills/scene-3d/SKILL.md`).

The full-resolution splats (~27 MB, over the web host's 25 MB per file) are
not kept: World Labs still has every world, and `node fetch.ts <scene>
<world id>` in the draft downloads it again.

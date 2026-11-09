# web/ — the point-and-click reader's files

Everything the web reader at
<https://interactive-fiction.jorgelillo.workers.dev> needs **on top of** the
Twine chapters. Nothing outside this folder is touched: the chapters are read
straight from `Capitulo N/fuente/` and `shared/`, as `tools/build.sh` compiles
them.

## What is here

| File | What it is | Who edits it |
|---|---|---|
| `series.json` | Chapter order, which ones are drafts, the end-code carry (`codigo_final` → `codigo_capitulo_anterior`), the "Acerca de" text. Chapter paths are relative to the repository root (`sourceRoot: ".."`) | Either of us |
| `01-scenes.json`, `02-scenes.json` | Each chapter in point & click: which image each passage shows and where its clickable areas are (percentages of the image) | Jorge |
| `game.json` | The game layer: ambient sound per room, scare stings, passages shown as a document (the diary), the content warning on the title screen | Either of us |
| `art-bible.json` | The description of every character and place, each line quoted from the chapter text, which passages each image is for, and the exact prompt of each image. The build checks the quotes are still in the text, so a rewrite flags the images that may no longer match. Your concept art in `Concept Art/` is the reference for Cheshire, Marta and Hartmann | Jorge |
| `scenes/` | The images the site serves, 1600 px wide | Jorge |
| `art-originals/` | The full-size images as generated, plus `game-ch3-test.json`: the game setup written for the chapter 3 test copy, kept until chapter 3 is finished | Jorge |
| `3d/` | The 3D version: one World Labs world per room, the pictures they grow from, the characters' cut-outs, the home-screen icon (see `3d/README.md`) | Jorge |

All the images are AI-generated (Google Gemini) from the art bible; the site
says so on its "Acerca de" page.

## The two repositories

| Repository | Folder | What it holds | Who edits it |
|---|---|---|---|
| This one (`project-silent-hill`) | `Capitulo N/fuente/` | The chapters, one `.twee` per scene: what the site reads | Alberto |
| | `shared/style/`, `shared/logic/` | CSS and passages shared by every chapter | Alberto |
| | `Capitulo N/build/` | The Tweego build for Netlify, and `resources/`, the media the passages use | Alberto |
| | `bible/`, `prompts/`, `docs/`, `tools/`, `tests/` | Canon, the AI writing workflow, build, lint and walkthrough tests | Alberto |
| | `Concept Art/` | Character sketches; the generated art uses them as references | Alberto |
| | `web/` (here) | The web reader's own files | Jorge, through PRs |
| [`lillorepo`](https://github.com/jorgelillo7/lillorepo) | `packages/interactive_fiction/` | The reader itself: engine, site, the checks, image generation, deploy | Jorge |

## The workflow

1. **Alberto writes** in `Capitulo N/fuente/`, checks it with `tools/build.sh`
   and the walkthrough tests, and merges to `master`. Marking a chapter
   `"draft": true` in `series.json` keeps it off the site.
2. **Jorge pulls** this repository and runs the reader's checks: every
   passage must import cleanly (macros the reader cannot run, broken links,
   variables read but never set), every path is played, and every page is
   compared with real Harlowe. Anything wrong comes back to Alberto by passage
   name.
3. **New rooms or characters** get an entry in `art-bible.json` quoted from
   the text; the images are generated from it (`npm run art` in the reader)
   and reviewed against it; the clickable areas are placed in the chapter's
   scene file and checked by playing the chapter end to end.
4. **Changes to `web/` come to Alberto as a PR** here, with what changed and
   anything worth a second look.
5. **Jorge deploys** with `npm run deploy`. Before uploading, the build checks
   everything again: scene areas pointing at passages that no longer exist,
   quotes in the art bible that are no longer in the text, a chapter the
   reader cannot run. If anything fails, nothing is published.

## What this changes for you

- **Nothing in how you write.** Keep writing in `Capitulo N/fuente/` and
  building for Netlify, on whatever branch you like.
- **The site publishes `master`.** Work in progress on `integration` stays
  private until it reaches `master`. A chapter marked `"draft": true` in
  `series.json` is never published, even from `master`.
- **If you rename or remove a passage** that has an image or a clickable area,
  the next build says which one; we fix the scene file, not your text.
- **Removing this folder** removes the web reader's setup and nothing else.

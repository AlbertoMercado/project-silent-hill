# web/ — the point-and-click reader's files

Everything the web reader at
<https://interactive-fiction.jorgelillo.workers.dev> needs **on top of** the
Twine chapters. Nothing outside this folder is touched: the chapters are read
straight from `Capitulo N/fuente/` and `shared/`, as `tools/build.sh` compiles
them (chapter 3, still unmigrated, from `Capitulo 3/deployment/`).

## What is here

| File | What it is | Who edits it |
|---|---|---|
| `series.json` | Chapter order, which ones are drafts, the end-code carry (`codigo_final` → `codigo_capitulo_anterior`), the "Acerca de" text. Chapter paths are relative to the repository root (`sourceRoot: ".."`) | Either of us |
| `01-scenes.json` | Chapter 1 in point & click: which image each passage shows and where its clickable areas are (percentages of the image) | Jorge |
| `game.json` | The game layer: ambient sound per room, scare stings, passages shown as a document (the diary), the content warning on the title screen | Either of us |
| `art-bible.json` | The description of every character and place, each line quoted from the chapter text. The build checks the quotes are still in the text, so a rewrite flags the images that may no longer match | Jorge |
| `scenes/` | The images the site serves, 1600 px wide | Jorge |
| `art-originals/` | The full-size images as generated, plus `game-ch3-test.json`: the game setup written for the chapter 3 test copy, kept until chapter 3 is finished | Jorge |

All the images are AI-generated (Google Gemini) from the art bible; the site
says so on its "Acerca de" page.

## How it works

On Jorge's Mac this repository is cloned at `~/Projects/project-silent-hill`,
and the reader's build takes the series from this folder. Publishing a change
is:

```bash
git -C ~/Projects/project-silent-hill pull
cd packages/interactive_fiction && npm run deploy
```

Before uploading, the build checks every chapter: macros the reader cannot run,
broken links, variables read but never set, scene areas pointing at passages
that no longer exist, quotes in the art bible that are no longer in the text.
If anything fails, nothing is published, and the message names the passage.

## What this changes for you

- **Nothing in how you write.** Keep writing in `Capitulo N/fuente/` and
  building for Netlify, on whatever branch you like.
- **The site publishes `master`.** Work in progress on `integration` stays
  private until it reaches `master`. A chapter marked `"draft": true` in
  `series.json` is never published, even from `master`.
- **If you rename or remove a passage** that has an image or a clickable area,
  the next build says which one; we fix the scene file, not your text.
- **Removing this folder** removes the web reader's setup and nothing else.

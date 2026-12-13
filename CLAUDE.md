# Building a comp world from reference images

Instructions for a coding agent (Claude Code reads this file automatically). The human drops images into `references/<world>/` and asks for a world. Your job: turn the mood of those images into an animated background that lives **behind** the code, plus a matching machine (palette, font, prompt name).

## 1. Read the references

Look at every image in the folder. Write down, in one line each:

- **Light sources**: where the light comes from, its colour, how soft it is (neon signs, moon, screen glow, sun through haze).
- **Structure**: the shapes that carry the scene (horizon, rain streaks, contour lines, grid, stars, particles, fog bands).
- **Implied motion**: what would move if the image were alive, and how fast (rain falls, fog drifts, stars twinkle, lights pass). If nothing would move, the world is still; that is allowed.
- **Depth**: what is far and what is near. Far layers move slower.

## 2. Get the palette

```sh
python tools/palette.py references/<world> --name comp_<colour> --machine <prompt-name>
```

Check the accent candidates it prints against the images. The identity colour (`id`, `kw`) should be the colour the scene is *about* (the text, the neon, the light), not whatever covers the most pixels. Rerun with `--accent "#rrggbb"` if needed. Paste the printed entry into `THEMES` in `build.py`, write the `about` line, and choose a free, redistributable monospace font (`fontFamily`, `uiFontFamily`).

## 3. Build the world

In `fx.js`, add a function named after the world and register it in `WORLDS`. It returns:

| Key | What goes there |
|---|---|
| `base` | Static background: the far scene as CSS gradients (sky, horizon glow, haze). |
| `l0`, `l1`, `l2` | Three layers, each starting with `${LAYER}`, ordered far to near. |
| `fade` | Optional opacity for `l0` (multiplied by the user's `world` strength). |
| `keyframes` | The `@keyframes` the layers use, named `comp-<something>`. |

If the world needs artwork (stars, rain, particles, contours, glyphs), generate it as SVG in `build.py` (`write_worlds()`, with a fixed random seed) and use it with `svg('<file>.svg')`. Existing generators to copy from: `stars_svg`, `rain_svg`, `bokeh_svg`, `topo_svg`, `hexrain_svg`, `grain_svg`.

## 4. Rules (the human has rejected work that broke these)

1. **Nothing over a letter.** Layers stay at `z-index: -1`. Code must read cleanly at arm's length.
2. **No flashing and no sweeping lines.** A bright line crossing the code (a scan laser) and a hot spot (a lens-flare core) were both removed for distracting. Motion is slow, ambient, and loops seamlessly.
3. **`transform` and `opacity` only** in keyframes. Oversize a layer and translate it by exactly one tile so the loop is seamless. Never animate `background-position`.
4. **Keep lights away from the code column** or keep them dim there; bright discs behind text hurt readability.
5. **Respect `motion: false`** (each animated layer checks `motion`) and `prefers-reduced-motion` (handled globally).
6. **The font has no cut-through lines.** Fonts with scanlines drawn inside the glyphs (Glass TTY) were rejected as hard to read at a distance.
7. **Every text colour passes 4.5:1.** `python build.py` fails otherwise.

## 5. Add the font

Add it to `install-fonts.ps1` and `install-fonts.sh` (official source URL, licence in a comment).

## 6. Prove it in a real VS Code window

```sh
python build.py && node test.js && python tools/test_palette.py
npx @vscode/vsce package
```

Install the VSIX into a separate VS Code profile (`--user-data-dir` / `--extensions-dir`) started with `--remote-debugging-port`, connect with Playwright over CDP, and check:

- a screenshot: code readable, the world visible behind editor and sidebar
- `document.elementsFromPoint` under the code finds no element with a solid background
- `document.getAnimations()` lists the world's animations as running
- 0 console errors

Strip inherited `ELECTRON_RUN_AS_NODE` and `VSCODE_*` variables before launching `Code.exe` from a terminal inside VS Code. Bump the extension version when setting defaults change, or VS Code serves the cached defaults. Let capture scripts finish (don't kill them with short timeouts): a leftover script closes the next window it finds.

## 7. Ship

Add the machine to the tables in `README.md`, record a preview GIF into `screenshots/`, commit with one short line, push.

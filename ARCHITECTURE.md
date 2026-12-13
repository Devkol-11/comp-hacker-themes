# Architecture

comp is a VS Code extension (six machines) made of two halves: **colour themes** (static JSON, the part every theme has) and an **effects layer** (a generated stylesheet that VS Code has no official way to load). One Python script is the single source for both.

```
build.py ──────────────┬─► themes/<name>-color-theme.json   colours, syntax ink   (VS Code loads these)
  palettes + fx         ├─► worlds/*.svg                     star fields, hex rain (generated, seeded)
  defaults per machine  ├─► theme-meta.json                  machine name, world, ink colours
                        └─► package.json                     theme list + compThemes.* settings

extension.js (runs inside VS Code)
  on start / theme change / settings change
    ├─ syncSettings   theme active?  save the user's font/cursor settings once, apply the machine's
    │                 theme left?    restore the saved settings
    ├─ syncEffects    buildCss(settings) ─► comp-fx.css next to VS Code's workbench.html
    │                 patchHtml()        ─► one marked <link> line in workbench.html
    │                 changed?           ─► "Reload" prompt
    └─ startHud       status bar item: [up hh:mm:ss] [keys n]

fx.js (pure functions, also used by test.js)
  buildCss(cfg)   chrome + one world per machine, scoped by theme
  patchHtml(src)  add / remove the marked line, byte-for-byte reversible
```

## Files

| File | Role |
|---|---|
| `build.py` | The four machines: palettes, fonts, effect defaults. Writes everything in the diagram above and fails if any text colour is under 4.5:1 contrast. |
| `fx.js` | The world engine: turns settings into CSS, and adds or removes the `workbench.html` line. No VS Code dependency. |
| `extension.js` | Glue: font swapping, keeping the CSS in sync with settings, the status bar readout. |
| `test.js` | `node test.js`: the patch is reversible, every machine is listed, has settings and gets CSS. |
| `themes/` | Generated colour themes (plus the hand-made Prime Stream theme). |
| `worlds/` | Generated SVG artwork embedded into the CSS as data URIs. |
| `install-fonts.ps1`, `install-fonts.sh` | Download the fonts from their official sources and install them for the current user. |
| `tools/palette.py` | Reference images in `references/<world>/` to a readable machine palette (median-cut colour clusters, background and accent detection, lightness lifted to 4.5:1). `tools/test_palette.py` checks it. |
| `CLAUDE.md` | The recipe a coding agent follows to turn reference images into a world. |

## How a world is drawn

VS Code's workbench element is its own stacking context (`z-index: 1`). Everything comp draws for a world is placed at `z-index: -1` inside it, which puts it **behind every panel and every letter** while staying above the workbench background.

1. **See-through surfaces.** VS Code defines its colours as CSS variables in one rule on `.monaco-workbench`. A more specific rule (`.monaco-workbench[class*="comp_blue"]`) sets the editor, sidebar, tabs, panel, status bar and title bar backgrounds to `transparent`. VS Code 1.150's floating "modern UI" panels use their own variables and `!important` rules, so those are cleared too, with a rule repeated-class specific enough to win. Menus, hovers, suggestions and pickers keep their solid colours.
2. **Base.** The workbench background becomes the world's static base (a gradient: CRT glass, night sky, sonar scope).
3. **Three animated layers**, all `position: fixed; z-index: -1`:
   - `.monaco-workbench::before`
   - `.monaco-workbench > .monaco-grid-view::before`
   - `.monaco-workbench > .monaco-grid-view::after`
4. **Edges.** `.monaco-workbench::after` is the only layer above the content (`z-index: 100000`, `pointer-events: none`): a vignette that darkens the window edges and never reaches the middle of the code.

The theme class comes from the theme's id, which VS Code adds to the workbench element, for example `devkol-local-prime-stream-theme-themes-comp_blue-color-theme-json`. Matching on `comp_blue` scopes every rule to that machine.

## Motion

- Every animation moves layers with `transform` or `opacity`, which the GPU composites without repainting the window. (Animating `background-position` repaints the whole layer every frame; that was replaced.)
- Durations are long (9 s to 15 min loops) so nothing pulls focus while you type.
- `prefers-reduced-motion: reduce` and the `motion: false` setting stop all of it.

## The patch

`patchHtml` inserts one line before `</head>` in VS Code's `out/vs/code/electron-browser/workbench/workbench.html` (or `electron-sandbox` in older versions):

```html
<!-- comp-themes-fx --><link rel="stylesheet" href="./comp-fx.css">
```

VS Code's content security policy allows stylesheets from its own folder, and inline SVG data URIs as images. Removing the line restores the original file byte for byte; `test.js` checks that. On every start the extension compares the file and the generated CSS with what the settings ask for, rewrites them if needed, and offers a reload.

## Testing

`node test.js` covers the pure logic. Visual checks were done in a real VS Code window: a separate VS Code instance with its own profile is started with `--remote-debugging-port`, and Playwright connects over the Chrome DevTools Protocol to take screenshots, read computed styles, list running animations (`document.getAnimations()`), and confirm no solid surface remains under the code. When launching VS Code from a terminal inside VS Code, remove the inherited `ELECTRON_RUN_AS_NODE` and `VSCODE_*` environment variables first, or `Code.exe` starts as a plain Node process.

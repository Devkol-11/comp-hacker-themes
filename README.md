# comp hacker themes

Four dark VS Code themes with a terminal / CRT feel that stay comfortable for a full day of coding, plus the original **Prime Stream** theme.

| Theme | Feel | Code font |
|---|---|---|
| **comp_green** | Green phosphor on a slate CRT screen, soft blue lens flare | IBM Plex Mono (UI in Glass TTY VT220) |
| **comp_blue** | Cyan and blue code in a navy void | Ubuntu Mono |
| **comp_amber** | Amber phosphor on warm black, like an IBM 5151 monitor | Space Mono |
| **comp_red** | Red-team console, crimson on near-black | JetBrains Mono |

![comp_green](screenshots/comp_green.png)
![comp_blue](screenshots/comp_blue.png)
![comp_amber](screenshots/comp_amber.png)
![comp_red](screenshots/comp_red.png)

## The formula: phosphor + signal colours

Built after studying how Tokyo Night, Rosé Pine, One Dark Pro and Ayu separate code:

1. **One seamless surface.** Chrome is one shade darker than the editor and has no borders, so the window reads as a single screen.
2. **One identity hue** per theme carries the hacker look: keywords, functions, the cursor, active tab and selection bars.
3. **Three signal hues** give literals their own colour: strings, numbers, types.
4. **Calm neutral ink** for plain variables, so the eye lands on meaning first.
5. **Style marks meaning:**
   - *italic*: comments, parameters, `this`/`self`, built-ins (`console`, `Math`), interfaces
   - **bold**: declarations of functions, methods and classes
   - underline: mutable variables (Rust, C#) and links
   - ~~strikethrough~~: deprecated code
6. **Effects never draw over a letter.** Scanlines and grid sit behind the text; vignette and flare stay at the edges. Glow is off by default.
7. **Terminal touches:** block cursor, `>` on the active line number and active tab, `>_` in the status bar, inverse-video selection in lists, square corners.

Every text colour is checked against WCAG 4.5:1 contrast by `build.py` (the build fails otherwise).

## Install

1. Fonts (free, per-user, no admin): `powershell -ExecutionPolicy Bypass -File install-fonts.ps1`
2. Package and install the extension:
   ```sh
   npx @vscode/vsce package --allow-missing-repository --skip-license
   code --install-extension prime-stream-theme-*.vsix
   ```
3. Restart VS Code, then `Ctrl+K Ctrl+T` and pick a comp theme.

## Customise

Settings (`Ctrl+,`, search "comp"). Each theme has its own group (`compThemes.green`, `.blue`, `.amber`, `.red`); list only the keys you change:

```jsonc
"compThemes.green": { "fontSize": 16, "scanlines": 0, "glow": 3 }
```

| Key | What it does |
|---|---|
| `fontFamily`, `uiFontFamily` | Code font and interface font |
| `fontSize`, `lineHeight`, `letterSpacing`, `ligatures` | Code typography |
| `glow`, `glowStrength` | Text glow size in px (0 = off) and strength in % |
| `scanlines`, `grid` | Background texture, 0 to 1 |
| `vignette`, `flare` | Edge darkening and lens flare, 0 to 1 |
| `flicker` | Subtle CRT flicker (respects reduced-motion) |

`compThemes.effects: false` removes all CSS effects.

While a comp theme is active it manages the editor and terminal font, cursor, ligature and line-highlight settings. Your own values come back when you switch to another theme.

To change colours: edit the palettes in `build.py`, run `python build.py`, then repackage.

## How the effects work

VS Code has no setting for text glow or overlays, so the extension adds one marked `<link>` line to VS Code's `workbench.html` that loads a generated `comp-fx.css` (the same approach as Synthwave '84's glow). It re-adds the line after VS Code updates and asks for a reload.

- VS Code then says "Your Code installation appears to be corrupt". That's expected: dismiss it with the gear icon, then "Don't show again".
- Before uninstalling the extension, set `compThemes.effects` to `false` and reload, so the line is removed.

## Files

| File | Purpose |
|---|---|
| `build.py` | The four palettes; writes `themes/*.json`, `theme-meta.json` and the theme/settings list in `package.json`; checks contrast |
| `fx.js` | Builds the CSS effects and adds/removes the `workbench.html` line |
| `extension.js` | Swaps fonts on theme change, keeps the CSS in sync with settings |
| `test.js` | `node test.js`: the patch is reversible byte-for-byte, every theme gets CSS and settings |
| `install-fonts.ps1` | Downloads and installs the free fonts |

## Font licences

Glass TTY VT220 (public domain), IBM Plex Mono, JetBrains Mono, Space Mono (SIL Open Font License), Ubuntu Mono (Ubuntu Font Licence). The fonts are downloaded from their official sources by `install-fonts.ps1` and are not stored in this repo.

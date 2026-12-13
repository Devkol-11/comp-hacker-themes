# comp

Four VS Code themes that turn the editor into the screen of a machine you have broken into. Each machine has its own world living behind your code, its own period typeface, and a session prompt where the product labels used to be.

| | |
|---|---|
| ![PHOSPHOR](screenshots/comp_green.gif) | ![NIGHTWATCH](screenshots/comp_blue.gif) |
| **comp_green**: PHOSPHOR | **comp_blue**: NIGHTWATCH |
| ![SONAR](screenshots/comp_amber.gif) | ![BREACH](screenshots/comp_red.gif) |
| **comp_amber**: SONAR | **comp_red**: BREACH |

## The machines

| Theme | Machine | What lives behind the code | Typeface |
|---|---|---|---|
| `comp_green` | PHOSPHOR, a 1983 VT220 terminal in a dark room | Slate CRT glass, scanlines, a slow refresh band rolling down the screen, a blue lens flare. The glow sits on the line you are editing, not on every letter. | Glass TTY VT220 |
| `comp_blue` | NIGHTWATCH, an observatory uplink at 3am | A night sky: two layers of drifting stars, twinkling, a faint Milky Way, a rare shooting star | Departure Mono |
| `comp_amber` | SONAR, a submarine contact console | Range rings, a crosshair, a sweep arm with a fading wake, contacts that ping | PxPlus IBM VGA 9x16 |
| `comp_red` | BREACH, a live intrusion | Falling hex-dump rain, a scan laser, the title bar glitching now and then | Share Tech Mono |

The pack also includes **Prime Stream**, a plain dark theme with no effects.

## How it differs from a normal theme

Most themes change colours and stop there. comp treats the whole window as one screen:

- **A world behind the code.** The panels are made see-through and the world is drawn on a layer below every panel, so it can never sit on top of a letter.
- **Period typefaces.** Each machine sets its own code and interface font, and puts yours back when you switch to another theme.
- **Ink instead of rainbow syntax.** Code uses one hue family per machine; keywords, functions, strings and numbers differ by tint and brightness. Mutable variables are underlined, deprecated code is struck through.
- **A session, not a product.** The status bar shows `root@<machine>:~$` and a live `[up 00:12:44] [keys 1204]` readout of this window's uptime and typing. The sidebar shows `~/explorer` and `./outline`, the active tab and line number get a `>` prompt, and the window flickers on like a CRT when the theme starts.
- **Readable first.** Every text colour passes a 4.5:1 contrast check against its background (the build fails if one doesn't), and all motion is slow, sits behind the text, and stops if your system asks for reduced motion.

## Install

You need VS Code 1.80 or newer. The effects were built and tested on Windows 11 with VS Code 1.150.

### 1. Install the fonts

- **Windows** (no admin needed): `powershell -ExecutionPolicy Bypass -File install-fonts.ps1`
- **macOS or Linux**: `sh install-fonts.sh`

### 2. Install the extension

Download `prime-stream-theme-<version>.vsix` from the [latest release](https://github.com/Devkol-11/comp-hacker-themes/releases/latest), then:

```sh
code --install-extension prime-stream-theme-3.1.0.vsix
```

Or build it yourself; see [Build from source](#build-from-source).

### 3. Pick a machine

Restart VS Code, press `Ctrl+K Ctrl+T` (`Cmd+K Cmd+T` on macOS) and choose `comp_green`, `comp_blue`, `comp_amber` or `comp_red`. When asked, click **Reload** so the world appears.

### About the "installation appears to be corrupt" warning

VS Code has no setting for backgrounds or animation, so the extension adds one marked line to VS Code's own `workbench.html` that loads the generated effects stylesheet. VS Code notices the changed file and shows "Your Code installation appears to be corrupt". This is expected: click the gear on the notification and choose **Don't show again**. After a VS Code update the line is gone; the extension adds it back on the next start and asks you to reload.

### macOS and Linux: let VS Code change its own files

The extension needs write access to VS Code's install folder. If the effects don't appear, give your user ownership of it:

```sh
# macOS
sudo chown -R "$(whoami)" "/Applications/Visual Studio Code.app/Contents/Resources/app/out"
# Linux (deb / rpm installs)
sudo chown -R "$(whoami)" /usr/share/code
```

Snap and Flatpak installs are read-only. The colours and fonts still work there; the worlds and animation do not.

### Other editors

VSCodium, Cursor and Windsurf install VSIX files the same way (`codium --install-extension ...`, `cursor --install-extension ...`). The themes and fonts work in any of them. The effects patch looks for the workbench file in the editor's own install folder; it has only been tested in VS Code, so a fork that moved that file will show the themes without the world.

## Settings

Open Settings (`Ctrl+,`) and search for **comp**. Each machine has its own group, `compThemes.green`, `compThemes.blue`, `compThemes.amber` and `compThemes.red`. List only the keys you want to change:

```jsonc
"compThemes.blue": { "fontSize": 16, "motion": false },
"compThemes.green": { "glow": 0.4, "scanlines": 0 }
```

| Key | What it does |
|---|---|
| `fontFamily`, `uiFontFamily` | Code font and interface font |
| `fontSize`, `lineHeight`, `letterSpacing`, `ligatures` | Code typography |
| `world` | Background strength from 0 (plain colour) to 1 |
| `motion` | Animate the world (`true` / `false`) |
| `glow` | Light on the line you are editing, 0 to 1 |
| `bleed` | Pixels of same-colour spread that thickens thin pixel-font strokes |
| `scanlines`, `vignette` | CRT scanlines and dark edges, 0 to 1 |
| `boot` | Power-on flicker when the theme starts |
| `hud` | The `[up] [keys]` readout in the status bar |

`compThemes.effects: false` removes the effects line from VS Code and leaves plain colour themes.

While a comp theme is active it manages your editor and terminal font, cursor, ligature and line-highlight settings. Your own values come back when you switch to any other theme.

## Uninstall

1. Set `"compThemes.effects": false` and reload the window. This removes the line from VS Code's `workbench.html`.
2. Switch to another theme, so your own font settings are restored.
3. Uninstall the extension.

If you uninstall first, the leftover line is harmless (it only styles comp themes) and disappears at the next VS Code update.

## Build from source

You need Python 3 and Node.js.

```sh
python build.py   # writes themes/, worlds/, theme-meta.json and the settings in package.json; checks contrast
node test.js      # checks the patch is reversible and every machine gets its CSS
npx @vscode/vsce package
code --install-extension prime-stream-theme-*.vsix
```

How the pieces fit together is described in [ARCHITECTURE.md](ARCHITECTURE.md). To add a machine of your own, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

- Glass TTY VT220 by Viacheslav Slavinsky, public domain
- Departure Mono by Helena Zhang, SIL Open Font License 1.1
- PxPlus IBM VGA 9x16 from the Ultimate Oldschool PC Font Pack by VileR, CC BY-SA 4.0
- Share Tech Mono by Carrois Apostrophe, SIL Open Font License 1.1

The fonts are downloaded from their official sources by the install scripts and are not stored in this repository.

## License

MIT, see [LICENSE](LICENSE).

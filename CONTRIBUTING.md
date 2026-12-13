# Contributing

Issues and pull requests are welcome: new machines, fixes for other editors or operating systems, and readability reports.

## Ground rules

1. **Nothing draws over a letter.** World layers live at `z-index: -1`; only the edge vignette sits on top. If an effect makes any code harder to read, it is a bug.
2. **Every text colour passes 4.5:1** against its background. `python build.py` enforces this and fails otherwise.
3. **Motion is slow and optional.** Animate `transform` and `opacity` only, keep loops long, and respect `motion: false` and `prefers-reduced-motion`.
4. **Fonts must be free to redistribute**, and are downloaded by the install scripts rather than committed.

## Add a machine

1. In `build.py`, add an entry to `THEMES` with:
   - `name` (`comp_<colour>`), `machine` (the prompt name) and `world` (the world's function name)
   - the ink palette: `kw`, `fn`, `fnd`, `ink`, `prop`, `type`, `string`, `num`, `punct`, `param`, `self`, `comment`, `muted`
   - surface colours: `bg`, `chrome`, `raised`, `line`, `guide`
   - an `fx` dict with its font and effect defaults
2. In `fx.js`, write the world: a function returning `base` (static background), `l0`, `l1`, `l2` (the three animated layers, each starting with `${LAYER}`) and `keyframes`, then register it in `WORLDS`.
3. If the world needs artwork, generate it in `write_worlds()` in `build.py` (seeded, so the output is stable) and reference it with `svg('name.svg')`.
4. Add its font to both install scripts.
5. Run:
   ```sh
   python build.py
   node test.js
   npx @vscode/vsce package
   ```
   Then install the VSIX, pick the theme, and check it in a real window: code readable, nothing solid hiding the world, the world moving.

## Commit messages

One short present-tense line that says what changed, for example `Add SONAR world` or `Fix hex rain hiding code on small screens`.

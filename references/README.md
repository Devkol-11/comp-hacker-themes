# references

Drop reference images here to turn them into a new comp world.

1. Make a folder named after the world, for example `references/aurora/`.
2. Put 1 to 5 images in it (`.jpg`, `.png` or `.webp`): a Pinterest pin, a film still, a photo. Images that share one mood work best.
3. Get a palette from them:
   ```sh
   python tools/palette.py references/aurora --name comp_aurora --machine aurora
   ```
   This prints the accent colour candidates, a ready-to-paste machine entry for `build.py` (every text colour already passes 4.5:1 contrast), and saves `palette.png` next to your images. If the identity colour is wrong (a big glow can outweigh thin text), pick one from the candidate list with `--accent "#rrggbb"`.
4. Ask your coding agent: *"Build a comp world from references/aurora"*. The recipe it follows is in [`CLAUDE.md`](../CLAUDE.md).

Images in these folders are ignored by git, because most reference images belong to someone else. Only this README is committed.

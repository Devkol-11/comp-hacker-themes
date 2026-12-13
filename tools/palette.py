"""Turn reference images into a comp machine palette.

Usage:
    python tools/palette.py references/<world> [--name comp_<colour>] [--machine <prompt-name>]

Reads every .jpg/.jpeg/.png/.webp in the folder, finds the background and the dominant accent
colours, builds the ink tiers from them (raising lightness until each one passes 4.5:1 contrast),
prints a THEMES entry for build.py and saves palette.png next to the images.
Needs Pillow (pip install pillow).
"""
import argparse
import colorsys
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from build import contrast  # noqa: E402  (one contrast formula for the whole repo)

EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def hexc(rgb):
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(v))) for v in rgb)


def hls(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return colorsys.rgb_to_hls(r, g, b)


def from_hls(h, l, s):
    return hexc(tuple(v * 255 for v in colorsys.hls_to_rgb(h, max(0, min(1, l)), max(0, min(1, s)))))


def lift(color, bg, need, sat=None):
    """Raise lightness (keeping hue) until the colour reaches `need` contrast on `bg`."""
    h, l, s = hls(color)
    s = s if sat is None else sat
    c = from_hls(h, l, s)
    while contrast(c, bg) < need and l < 0.97:
        l += 0.01
        c = from_hls(h, l, s)
    return c


def shade(color, dl):
    h, l, s = hls(color)
    return from_hls(h, l + dl, s)


def clusters(images, k=64):
    """Median-cut every image down to k colours and pool the counts. k is high so thin text keeps its own colour."""
    pooled = {}
    for im in images:
        im = im.convert("RGB")
        im.thumbnail((240, 240))
        q = im.quantize(colors=k, method=Image.Quantize.MEDIANCUT)
        pal = q.getpalette()
        for count, idx in q.getcolors():
            c = hexc(pal[idx * 3:idx * 3 + 3])
            pooled[c] = pooled.get(c, 0) + count
    total = sum(pooled.values())
    return sorted(((n / total, c) for c, n in pooled.items()), reverse=True)


def hue_gap(a, b):
    d = abs(hls(a)[0] - hls(b)[0])
    return min(d, 1 - d) * 360


def accents(cl):
    """Saturated, reasonably bright clusters, most-covered first."""
    def hsv(c):
        return colorsys.rgb_to_hsv(*(int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)))
    # HSV saturation: HLS calls near-white colours "saturated", the eye doesn't.
    vivid = [(share, c) for share, c in cl if hsv(c)[1] > 0.4 and hsv(c)[2] > 0.35 and share > 0.002]
    return vivid or sorted(cl, key=lambda x: -hsv(x[1])[1] * hsv(x[1])[2])[:3]


def build_palette(cl, pick=None):
    # Background: the most common dark colour. Mid-tone screens (slate, navy) keep their tone up to 20% lightness;
    # the inks are lifted to stay readable on it.
    darks = [(w, c) for w, c in cl if hls(c)[1] < 0.25] or sorted(cl, key=lambda x: hls(x[1])[1])[:3]
    # A gradient splits into many small clusters while a black letterbox is one big one, so pool
    # similar tones first and count near-black at half weight.
    groups = {}
    for w, c in darks:
        h, l, s = hls(c)
        key = (round(l * 10), round(h * 12) % 12 if s > 0.15 else -1)
        groups.setdefault(key, []).append((w * (0.5 if l < 0.06 else 1), c))
    best = max(groups.values(), key=lambda g: sum(w for w, _ in g))
    total = sum(w for w, _ in best)
    bg = hexc(tuple(sum(w * int(c[i:i + 2], 16) for w, c in best) / total for i in (1, 3, 5)))
    h, l, s = hls(bg)
    bg = from_hls(h, min(l, 0.2), min(s, 0.6))
    # Accents: saturated, reasonably bright, ranked by how much of the image they cover.
    # Coverage can't tell text colour from a big glow, so `pick` (--accent) lets a person choose.
    vivid = [c for _, c in accents(cl)]
    accent = pick or vivid[0]
    vivid = [accent] + [c for c in vivid if c != accent]
    second = next((c for c in vivid[1:] if hue_gap(c, accent) > 40), from_hls((hls(accent)[0] + 0.5) % 1, 0.65, 0.7))
    third = next((c for c in vivid[1:] if hue_gap(c, accent) > 40 and hue_gap(c, second) > 40),
                 from_hls((hls(accent)[0] + 0.15) % 1, 0.7, 0.75))
    p = dict(
        chrome=shade(bg, -0.03), bg=bg, raised=shade(bg, 0.08), line=shade(bg, 0.05), guide=shade(bg, 0.12),
        id=lift(accent, bg, 4.5),
        kw=lift(accent, bg, 5.5),
        fn=lift(accent, bg, 10, sat=0.9),
        fnd=lift(accent, bg, 15, sat=0.6),
        ink=lift(accent, bg, 8, sat=0.45),
        prop=lift(accent, bg, 7, sat=0.35),
        type=lift(second, bg, 7),
        string=lift(third, bg, 8),
        num=lift(second, bg, 9, sat=0.85),
        punct=lift(accent, bg, 4.6, sat=0.35),
        param=lift(accent, bg, 11, sat=0.5),
        comment=lift(accent, bg, 4.6, sat=0.25),
        muted=lift(accent, bg, 4.0, sat=0.2),
    )
    p["self"] = p["kw"]
    p["find"] = p["type"]
    p["err"], p["warn"] = "#ff6b7b", lift("#e8c66a", bg, 7)
    return p


def swatch(p, path):
    keys = ["bg", "chrome", "id", "kw", "fn", "fnd", "ink", "prop", "type", "string", "num", "punct", "param", "comment"]
    im = Image.new("RGB", (140 * 7, 120), p["bg"])
    d = ImageDraw.Draw(im)
    for i, k in enumerate(keys):
        x, y = (i % 7) * 140, (i // 7) * 60
        d.rectangle([x + 6, y + 6, x + 40, y + 40], fill=p[k])
        d.text((x + 46, y + 12), k, fill=p["fn"])
        d.text((x + 46, y + 28), p[k], fill=p["comment"])
    im.save(path)


def main():
    ap = argparse.ArgumentParser(description="Turn reference images into a comp machine palette.")
    ap.add_argument("folder")
    ap.add_argument("--name", default="comp_new")
    ap.add_argument("--machine", default="newmachine")
    ap.add_argument("--accent", help="identity colour as #rrggbb; default is the most-covered vivid colour")
    a = ap.parse_args()
    folder = Path(a.folder)
    if not folder.is_dir():
        sys.exit(f"{folder} is not a folder. Make it and drop .jpg/.png/.webp references there first.")
    files = sorted(f for f in folder.iterdir() if f.suffix.lower() in EXTS)
    if not files:
        sys.exit(f"No images in {folder}. Drop .jpg/.png/.webp references there first.")
    cl = clusters([Image.open(f) for f in files])
    print("# accent candidates (share of image): " + ", ".join(f"{c} {share:.1%}" for share, c in accents(cl)[:6]))
    p = build_palette(cl, a.accent)
    for k in ["kw", "fn", "fnd", "ink", "prop", "type", "string", "num", "punct", "param", "comment"]:
        assert contrast(p[k], p["bg"]) >= 4.5, f"{k} below 4.5:1"
    swatch(p, folder / "palette.png")
    print(f"# {len(files)} reference image(s) -> {folder / 'palette.png'}")
    print("    dict(")
    print(f'        name="{a.name}", label="{a.name}", machine="{a.machine}", world="{a.machine}",')
    print('        about="<MACHINE>: <one sentence describing the world>",')
    print(f'        chrome="{p["chrome"]}", bg="{p["bg"]}", raised="{p["raised"]}", line="{p["line"]}", guide="{p["guide"]}",')
    print(f'        id="{p["id"]}",')
    print(f'        kw="{p["kw"]}", fn="{p["fn"]}", fnd="{p["fnd"]}", ink="{p["ink"]}", prop="{p["prop"]}",')
    print(f'        type="{p["type"]}", string="{p["string"]}", num="{p["num"]}",')
    print(f'        punct="{p["punct"]}", param="{p["param"]}", self="{p["self"]}",')
    print(f'        comment="{p["comment"]}", muted="{p["muted"]}",')
    print(f'        find="{p["find"]}", err="{p["err"]}", warn="{p["warn"]}",')
    print('        fx=dict(fontFamily="<font>, monospace", uiFontFamily="<font>, monospace",')
    print('                fontSize=15, lineHeight=1.6, letterSpacing=0, ligatures=False,')
    print('                world=1, motion=True, glow=0.6, bleed=0, scanlines=0, vignette=0.4, boot=True, hud=True),')
    print("    ),")


if __name__ == "__main__":
    main()

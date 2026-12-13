"""python tools/test_palette.py : palette extraction on a synthetic image with a known answer."""
import colorsys
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette as P  # noqa: E402

# Dark navy screen with thin orange "text" stripes and a black letterbox on the left.
im = Image.new("RGB", (400, 240), "#0c1530")
d = ImageDraw.Draw(im)
d.rectangle([0, 0, 40, 240], fill="#000000")
for y in range(30, 220, 14):
    d.rectangle([70, y, 360, y + 2], fill="#ff8a1e")

with tempfile.TemporaryDirectory() as tmp:
    im.save(Path(tmp) / "ref.png")
    p = P.build_palette(P.clusters([Image.open(Path(tmp) / "ref.png")]))

hue = lambda c: colorsys.rgb_to_hsv(*(int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)))[0] * 360
assert 200 < hue(p["bg"]) < 250, f"background should stay navy, got {p['bg']}"
assert 15 < hue(p["id"]) < 45, f"identity should be the orange text, got {p['id']}"
for k in ["kw", "fn", "fnd", "ink", "prop", "type", "string", "num", "punct", "param", "comment"]:
    assert P.contrast(p[k], p["bg"]) >= 4.5, f"{k} {p[k]} below 4.5:1 on {p['bg']}"
print("ok (navy background, orange identity, every ink readable)")

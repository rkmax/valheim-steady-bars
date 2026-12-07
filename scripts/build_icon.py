"""Draws package/thunderstore/icon.png (256x256, the size Thunderstore asks for)."""
from pathlib import Path

from PIL import Image, ImageDraw

S, K = 256, 4  # drawn at 4x and scaled down, for smooth edges
INK = (10, 12, 16, 255)
img = Image.new("RGBA", (S * K, S * K), (38, 44, 52, 255))
d = ImageDraw.Draw(img)


def xy(pts):
    return [(x * K, y * K) for x, y in pts]


# map grid
for i in range(0, S, 32):
    d.line(xy([(i, 0), (i, S)]), fill=(52, 60, 70, 255), width=2 * K)
    d.line(xy([(0, i), (S, i)]), fill=(52, 60, 70, 255), width=2 * K)


def bar(x, top, bottom, color, light):
    """Vertical bar with a dark outline and a lighter strip down its left side."""
    w = 54
    d.rounded_rectangle(xy([(x - 5, top - 5), (x + w + 5, bottom + 5)]), radius=12 * K, fill=INK)
    d.rounded_rectangle(xy([(x, top), (x + w, bottom)]), radius=8 * K, fill=color)
    d.rounded_rectangle(xy([(x + 7, top + 10), (x + 17, bottom - 10)]), radius=5 * K, fill=light)


BASE = 222
bar(32, 40, BASE, (214, 54, 54, 255), (240, 120, 110, 255))      # health
bar(101, 22, BASE, (240, 200, 48, 255), (255, 233, 140, 255))    # stamina
bar(170, 84, BASE, (198, 52, 190, 255), (232, 130, 224, 255))    # eitr

out = Path(__file__).resolve().parent.parent / "package" / "thunderstore" / "icon.png"
out.parent.mkdir(parents=True, exist_ok=True)
img.resize((S, S), Image.LANCZOS).save(out)
print(out)

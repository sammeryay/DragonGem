"""Regenerates the tooltip textures in resourcepack/. Needs: pip install pillow

Run from the repo root:  python tools/make_textures.py
The Dragon Gem texture (resourcepack/assets/dragonhearts/textures/item/dragon_gem.png) is hand-made, this script does not touch it.
Edit the colours below to restyle the tooltips.
"""
import json
import os
from PIL import Image

OUT = "resourcepack/assets/dragonhearts/textures/gui/sprites/tooltip"
os.makedirs(OUT, exist_ok=True)

# (r, g, b, a). Background fades top -> bottom, frame does the same.
THEMES = {
    "dragon_heart":   dict(top=(58, 10, 92, 238), bottom=(8, 0, 14, 244),
                           f_top=(176, 64, 255, 255), f_bot=(70, 12, 110, 255)),
    "fragment":       dict(top=(42, 10, 61, 238), bottom=(10, 0, 16, 244),
                           f_top=(138, 43, 226, 255), f_bot=(59, 10, 92, 255)),
    "innocent_heart": dict(top=(92, 10, 24, 238), bottom=(10, 0, 4, 244),
                           f_top=(214, 40, 60, 255), f_bot=(90, 10, 24, 255)),
}

MCMETA = {"gui": {"scaling": {"type": "nine_slice", "width": 16, "height": 16, "border": 4}}}


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(4))


def row_t(y):
    # The tooltip is a 9-slice with a 4px border: only rows 4-11 get stretched,
    # so the gradient ramps there and the border rows hold the end colours.
    if y < 4:
        return 0.0
    if y > 11:
        return 1.0
    return (y - 4) / 7.0


for name, t in THEMES.items():
    bg = Image.new("RGBA", (16, 16))
    fr = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for y in range(16):
        c = lerp(t["top"], t["bottom"], row_t(y))
        fc = lerp(t["f_top"], t["f_bot"], row_t(y))
        for x in range(16):
            bg.putpixel((x, y), c)
            ring = min(x, y, 15 - x, 15 - y)
            if ring == 1:
                fr.putpixel((x, y), fc)
            elif ring == 2:
                fr.putpixel((x, y), (fc[0], fc[1], fc[2], 150))
    bg.save(f"{OUT}/{name}_background.png")
    fr.save(f"{OUT}/{name}_frame.png")
    for suffix in ("background", "frame"):
        with open(f"{OUT}/{name}_{suffix}.png.mcmeta", "w") as f:
            json.dump(MCMETA, f, indent=2)

# Pack icon: diagonal purple -> black gradient.
icon = Image.new("RGBA", (64, 64))
for y in range(64):
    for x in range(64):
        tt = (x + y) / 126.0
        icon.putpixel((x, y), lerp((138, 43, 226, 255), (6, 0, 10, 255), tt))
icon.save("resourcepack/pack.png")

with open("resourcepack/pack.mcmeta", "w") as f:
    json.dump({
        "pack": {
            "description": "DragonHearts tooltip textures",
            "pack_format": 46,
            "supported_formats": {"min_inclusive": 46, "max_inclusive": 99},
            "min_format": 46,
            "max_format": 99
        }
    }, f, indent=2)

print("Textures written to", OUT)

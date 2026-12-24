"""Makes the pale oak and poplar barrel, limited barrel and chest textures.

Usage:
    python -I tools/recolor_wood_textures.py <SophisticatedStorageLegacy dir>

The original has no such woods in its GPLv3 versions, so these are this port's own (ExiledRadio,
GPLv3): the oak textures already in this repository (from the original's GPLv3 1.18.x and 1.20.x
branches, see tools/import_assets.py), with our colours. That is also how the original's own woods
relate to each other, so they match. Nothing from the original's later, All Rights Reserved
versions is used. Bands, handles and frames keep their greys.

To add a wood, add its colours to WOODS and run this, then the model and recipe generators.
Needs Pillow. Safe to re-run.
"""
import os
import sys

from PIL import Image

NS = "sstoragelegacy"
# What an oak pixel of this brightness becomes; in between, the colours blend.
WOODS = {
    "pale_oak": [(35, "463c40"), (85, "85767a"), (108, "a29496"), (120, "bbaeaf"), (136, "d1c6c5"), (150, "e1d9d6"), (163, "efe9e6")],
    "poplar": [(35, "2b2424"), (85, "564b4a"), (108, "6d625e"), (120, "7a6e68"), (136, "8a7e76"), (150, "998d81"), (163, "a99d8e")],
}
FILES = (["block/%s_barrel_" + face + ".png" for face in ("top", "top_open", "side", "bottom")]
         + ["block/limited_%s_barrel_" + str(n) + "_top.png" for n in range(1, 5)]
         + ["entity/chest/" + half + "%s.png" for half in ("", "left_", "right_")])


def rgb(value):
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def recolor(pixel, ramp):
    r, g, b, a = pixel
    light = 0.3 * r + 0.59 * g + 0.11 * b
    if a == 0 or (max(r, g, b) - min(r, g, b) < 22 and light < 140):
        return pixel  # metal, the frame, black
    if light <= ramp[0][0]:
        return rgb(ramp[0][1]) + (a,)
    for (low, dark), (high, bright) in zip(ramp, ramp[1:]):
        if light <= high:
            part = (light - low) / (high - low)
            return tuple(round(p + (q - p) * part) for p, q in zip(rgb(dark), rgb(bright))) + (a,)
    return rgb(ramp[-1][1]) + (a,)


def main():
    textures = os.path.join(sys.argv[1], "src", "main", "resources", "assets", NS, "textures")
    for wood, ramp in WOODS.items():
        for name in FILES:
            image = Image.open(os.path.join(textures, name % "oak")).convert("RGBA")
            image.putdata([recolor(pixel, ramp) for pixel in image.getdata()])
            image.save(os.path.join(textures, name % wood))
    print("made", len(WOODS) * len(FILES), "textures")


if __name__ == "__main__":
    main()

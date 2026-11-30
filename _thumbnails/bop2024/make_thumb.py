# /// script
# dependencies = ["pillow", "numpy"]
# ///
"""Makes assets/img/nguyen2024bop_thumb.jpg: the BOP logo over the 9 images of
the original thumbnail (kept as assets/img/nguyen2024bop_thumb_v1.jpg).

Run from the repository root: uv run _thumbnails/bop2024/make_thumb.py
"""

import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from logo_thumb import grid_background, paste_centered  # noqa: E402

# Tile extents in the original thumbnail (1000x829, white gutters between tiles),
# 2 px inside the gutters to drop the JPEG fringe.
XS = [(0, 325), (338, 662), (674, 1000)]
YS = [(0, 326), (337, 574), (585, 829)]
LOGO_WIDTH = 640
SOLID = 0.72  # pixels this far from white are fully opaque (keeps the strokes solid)


def white_to_alpha(img, solid=SOLID):
    """Makes the white of a logo transparent, keeping its colored strokes opaque."""
    a = np.asarray(img.convert('RGB'), dtype=float) / 255
    alpha = np.clip((1 - a).max(axis=2) / solid, 0, 1)
    with np.errstate(divide='ignore', invalid='ignore'):
        rgb = np.nan_to_num(np.clip((a - (1 - alpha[..., None])) / alpha[..., None], 0, 1))
    rgba = np.dstack([rgb, alpha]) * 255
    return Image.fromarray(np.round(rgba).astype(np.uint8), 'RGBA')


def main():
    img_dir = os.path.join(HERE, '..', '..', 'assets', 'img')
    orig = Image.open(os.path.join(img_dir, 'nguyen2024bop_thumb_v1.jpg')).convert('RGB')
    tiles = [orig.crop((x0, y0, x1, y1)) for (y0, y1) in YS for (x0, x1) in XS]
    bg = grid_background(tiles, wash=0.6)

    logo = Image.open(os.path.join(HERE, 'bop_logo.png')).convert('RGB')  # bop.felk.cvut.cz/static/img/bop_logo.png
    logo = logo.resize((LOGO_WIDTH, round(logo.height * LOGO_WIDTH / logo.width)), Image.LANCZOS)
    out = paste_centered(bg, white_to_alpha(logo))
    out.save(os.path.join(img_dir, 'nguyen2024bop_thumb.jpg'), quality=92)


if __name__ == '__main__':
    main()

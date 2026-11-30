# /// script
# dependencies = ["pillow"]
# ///
"""Makes assets/img/hodan2026boprefer_thumb.jpg: the BOP-Refer logo over 9
images of Fig. 1 of the BOP-Refer paper (tiles/: val images with ground-truth
3D boxes in green and Gemini 4 Carbon predictions in red).

logo_lockup_2x.png is the logo and name as in the header of
bop.felk.cvut.cz/refer, rendered from logo_lockup.html (with the site's
bop_refer_icon.svg) by headless Chrome at 2x:
  chrome --headless --force-device-scale-factor=2 --window-size=1000,750 \
    --screenshot=logo_lockup_2x.png logo_lockup.html

Run from the repository root: uv run _thumbnails/boprefer/make_thumb.py
"""

import os
import sys

from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from logo_thumb import SITE_BLUE, grid_background, paste_centered  # noqa: E402

TILES = ['04_hopev2_q00442', '01_hot3d_quest_q00609', '05_ycbv_q01398',
         '07_lm_q01190', '03_handal_q00139', '10_ipd_q00926',
         '09_itodd_q01014', '06_hb_q00362', '08_tless_q01334']
LOGO_WIDTH = 840


def gap_center(mark):
    """Middle of the widest run of empty columns (between the icon and the name)."""
    empty = [mark.crop((x, 0, x + 1, mark.height)).getbbox() is None for x in range(mark.width)]
    best, start = (0, 0), None
    for x, e in enumerate(empty + [False]):
        if e and start is None:
            start = x
        elif not e and start is not None:
            best = max(best, (x - start, (start + x) // 2))
            start = None
    return best[1]


def main():
    tiles = [Image.open(os.path.join(HERE, 'tiles', n + '_3d.jpg')) for n in TILES]
    bg = grid_background(tiles)

    # Black on white -> the darkness as alpha; the icon in the site's blue, the name black.
    mark = ImageOps.invert(Image.open(os.path.join(HERE, 'logo_lockup_2x.png')).convert('L'))
    mark = mark.crop(mark.getbbox())
    mark = mark.resize((LOGO_WIDTH, round(mark.height * LOGO_WIDTH / mark.width)), Image.LANCZOS)
    logo = Image.new('RGBA', mark.size, (0, 0, 0, 0))
    logo.paste(SITE_BLUE + (0,), (0, 0, gap_center(mark), mark.height))
    logo.putalpha(mark)
    out = paste_centered(bg, logo)
    out.save(os.path.join(HERE, '..', '..', 'assets', 'img', 'hodan2026boprefer_thumb.jpg'), quality=92)


if __name__ == '__main__':
    main()

# /// script
# dependencies = ["pillow"]
# ///
"""Makes assets/img/hodan2026boprefer_thumb.jpg: the BOP-Refer logo on light
blue.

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
from logo_thumb import LIGHT_BLUE, SITE_BLUE, SIZE, paste_centered  # noqa: E402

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
    bg = Image.new('RGB', SIZE, LIGHT_BLUE)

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

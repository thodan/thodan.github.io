# /// script
# dependencies = ["pillow"]
# ///
"""Makes assets/img/tomasini2026clipstral_thumb.png: the Clipstral icon from the
Mistral blog (clipstral_icon.svg) on a light version of the icon's mint, as
light as the gray behind the other logo thumbnails.

clipstral_icon_10x.png is the icon rendered at 10x with a transparent
background by headless Chrome from icon_render.html:
  chrome --headless --window-size=1600,1600 --default-background-color=00000000 \
    --screenshot=clipstral_icon_10x.png icon_render.html

Run from the repository root: uv run _thumbnails/clipstral/make_thumb.py
"""

import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from logo_thumb import LIGHT_GRAY, SIZE  # noqa: E402

ICON_MINT = (0x94, 0xEA, 0xCC)  # the card of the icon


def luma(c):
    return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]


def lighten_to(color, target):
    """Mixes a color with white until its luma reaches the target."""
    t = (target - luma(color)) / (255 - luma(color))
    return tuple(round(c + t * (255 - c)) for c in color)


def main():
    bg_color = lighten_to(ICON_MINT, luma(LIGHT_GRAY))
    icon = Image.open(os.path.join(HERE, 'clipstral_icon_10x.png')).convert('RGBA')
    icon = icon.crop(icon.getchannel('A').getbbox())
    # Exactly 5x: the 8-unit pixel grid of the icon stays aligned, so edges stay crisp.
    icon = icon.resize((icon.width // 2, icon.height // 2), Image.BOX)
    out = Image.new('RGB', SIZE, bg_color)
    out.paste(icon, ((SIZE[0] - icon.width) // 2, (SIZE[1] - icon.height) // 2), icon)
    out.save(os.path.join(HERE, '..', '..', 'assets', 'img', 'tomasini2026clipstral_thumb.png'))
    print('background', '#%02X%02X%02X' % bg_color)


if __name__ == '__main__':
    main()

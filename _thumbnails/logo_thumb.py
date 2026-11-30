"""Shared steps of the logo thumbnails in the publication list.

A 3x3 grid of images without gutters, made grayscale, washed toward white
(cf. the background renders in Fig. 1 of the BOP Challenge 2022 report),
tinted with a muted blue and faded toward white at the top. A logo goes on top.
"""

from PIL import Image, ImageEnhance, ImageOps

SIZE = (1000, 750)
TILE = (400, 300)  # tiles are fit to this size, then the grid is resized to SIZE
SITE_BLUE = (0x13, 0x3A, 0xBA)  # --accent-color of bop.felk.cvut.cz/refer


def muted(color, desat):
    """Mixes a color toward the gray of the same luminance."""
    lum = 0.299 * color[0] + 0.587 * color[1] + 0.114 * color[2]
    return tuple(round(c * (1 - desat) + lum * desat) for c in color)


def grid_background(tiles, wash=0.7, contrast=1.3, desat=0.25, top=0.3):
    """Builds the background from 9 tiles (row-major).

    wash: blend toward white; contrast: extra contrast after autocontrast;
    desat: how much the tint is muted toward gray; top: strength of the grid
    at the top row (1.0 at the bottom row).
    """
    tw, th = TILE
    grid = Image.new('RGB', (3 * tw, 3 * th))
    for i, tile in enumerate(tiles):
        tile = ImageOps.fit(tile.convert('RGB'), (tw, th), Image.LANCZOS)
        grid.paste(tile, ((i % 3) * tw, (i // 3) * th))
    grid = grid.resize(SIZE, Image.LANCZOS)
    gray = ImageEnhance.Contrast(ImageOps.autocontrast(grid.convert('L'), cutoff=1)).enhance(contrast)
    washed = Image.blend(gray, Image.new('L', SIZE, 255), wash)
    tinted = ImageOps.colorize(washed, black=muted(SITE_BLUE, desat), white=(255, 255, 255))
    mask = Image.linear_gradient('L').resize(SIZE).point(lambda v: round(255 * (top + (1 - top) * v / 255)))
    return Image.composite(tinted, Image.new('RGB', SIZE, 'white'), mask)


def paste_centered(bg, logo):
    """Pastes an RGBA logo in the center of the background."""
    out = bg.convert('RGBA')
    out.alpha_composite(logo, ((SIZE[0] - logo.width) // 2, (SIZE[1] - logo.height) // 2))
    return out.convert('RGB')

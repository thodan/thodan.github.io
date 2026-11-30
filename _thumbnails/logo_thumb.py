"""Shared constants and steps of the logo thumbnails in the publication list:
a logo centered on a plain light background."""

SIZE = (1000, 750)
SITE_BLUE = (0x13, 0x3A, 0xBA)  # --accent-color of bop.felk.cvut.cz/refer
LIGHT_GRAY = (0xF5, 0xF5, 0xF5)  # lightness reference of the plain backgrounds
LIGHT_BLUE = (0xF1, 0xF3, 0xFB)  # --news-bg of bop.felk.cvut.cz/refer (the site's blue at 6% on white)


def paste_centered(bg, logo):
    """Pastes an RGBA logo in the center of the background."""
    out = bg.convert('RGBA')
    out.alpha_composite(logo, ((SIZE[0] - logo.width) // 2, (SIZE[1] - logo.height) // 2))
    return out.convert('RGB')

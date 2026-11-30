# Thumbnail sources

Scripts and inputs of the generated publication thumbnails in `assets/img/`.
Jekyll skips this folder (leading underscore), so none of it is published.

- `logo_thumb.py`: shared constants and steps (a logo centered on a plain
  light background).
- `bop2024/`: `nguyen2024bop_thumb.jpg`, the BOP logo (from
  bop.felk.cvut.cz) on light blue. The original thumbnail is kept as
  `assets/img/nguyen2024bop_thumb_v1.jpg`.
  Run `uv run _thumbnails/bop2024/make_thumb.py` from the repository root.
- `boprefer/`: `hodan2026boprefer_thumb.jpg`, the BOP-Refer logo (as on
  bop.felk.cvut.cz/refer) on light blue (the site's panel color).
  Run `uv run _thumbnails/boprefer/make_thumb.py` from the repository root.
- `clipstral/`: `tomasini2026clipstral_thumb.png`, the Clipstral icon (from
  the Mistral blog) on a light version of the icon's mint.
  Run `uv run _thumbnails/clipstral/make_thumb.py` from the repository root.

# Thumbnail sources

Scripts and inputs of the generated publication thumbnails in `assets/img/`.
Jekyll skips this folder (leading underscore), so none of it is published.

- `logo_thumb.py`: shared steps (a 3x3 grid of images without gutters, made
  grayscale, washed out, tinted and faded toward the top; a logo on top).
- `bop2024/`: `nguyen2024bop_thumb.jpg`, the BOP logo (from
  bop.felk.cvut.cz) over the images of the original thumbnail
  (`assets/img/nguyen2024bop_thumb_v1.jpg`).
  Run `uv run _thumbnails/bop2024/make_thumb.py` from the repository root.
- `boprefer/`: `hodan2026boprefer_thumb.jpg`, the BOP-Refer logo (as on
  bop.felk.cvut.cz/refer) over 9 images of Fig. 1 of the BOP-Refer paper.
  Run `uv run _thumbnails/boprefer/make_thumb.py` from the repository root.

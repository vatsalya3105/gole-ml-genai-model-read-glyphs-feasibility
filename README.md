# Can a Model Read Gole Glyphs? (Feasibility Study)

This is my feasibility study for eSetu Solutions Round 2 (Question 2). The goal is to figure out how to train and test a vision model that can read Gole numbers (base-100) from real photos, like someone pointing a phone camera at a printed tag.

## What's in This Repo
- `docs/study-plan.md` — full research plan covering data generation, augmentation, model options, evaluation metrics (per-glyph and whole-number), and things that are still unknown from the public docs.
- `generate_synthetic.py` — a tiny starter script showing how I would render synthetic Gole images using Python's Pillow library and the official `GoleStandard` TTF font (`fonts/PUA`), without hand-drawing shapes.
- `.env.example` — placeholder environment variables (no secrets committed).

## Packages & Fonts Referenced
- Official font repo: `https://github.com/esetu-solutions/gole-number-system-fonts` (using the `fonts/PUA` build in Python with Pillow; font files kept unmodified).
- Official JS package: `@gole-number-system/gole-core` (for decimal <-> Gole conversions and PUA mapping).
- Public dataset: `https://www.kaggle.com/datasets/revelly/gole-numerals-dataset` (kept as training/test reference; check its licence before use).
- **Note on Python:** There is no official Python package listed yet on eSetu's docs, so any Python pipeline should wrap a small adapter mirroring `gole-core`'s function names (`toGole`, `golePairs`, `goleCount`, `fromGole`) and stay easy to swap out once an official package is released.

## Licence & Attribution
My code and docs here are under the MIT License (see `LICENSE`). The Gole Number System and GoleStandard font are covered by the Gole Number System Community Licence (`https://www.esetu.in/gole-number-system/licence`). All font files remain unmodified.

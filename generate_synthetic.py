"""
Starter script to render synthetic Gole glyph images using Pillow
and the official GoleStandard TTF font (fonts/PUA build).

Note: There is no official Python package listed yet, so PUA characters
should come from @gole-number-system/gole-core (toGolePUA) and be saved
into a small JSON vector file before running this on all 100 classes.
"""

import os
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT_PATH = os.getenv("GOLE_FONT_PATH", "./fonts/PUA/GoleStandard.ttf")
OUTPUT_DIR = os.getenv("OUTPUT_DIR", "./data/synthetic")


def render_sample(pua_char, out_path, img_size=128, font_size=72, augment=True):
    # Off-white background to loosely mimic printed paper
    bg = random.randint(230, 255) if augment else 255
    img = Image.new("L", (img_size, img_size), color=bg)
    draw = ImageDraw.Draw(img)

    font = ImageFont.truetype(FONT_PATH, font_size)
    bbox = draw.textbbox((0, 0), pua_char, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]

    x = (img_size - w) // 2 + (random.randint(-8, 8) if augment else 0)
    y = (img_size - h) // 2 + (random.randint(-8, 8) if augment else 0)
    ink = random.randint(0, 40) if augment else 0
    draw.text((x, y), pua_char, fill=ink, font=font)

    if augment:
        angle = random.uniform(-12, 12)
        img = img.rotate(angle, fillcolor=bg)
        if random.random() < 0.4:
            img = img.filter(ImageFilter.GaussianBlur(radius=random.uniform(0.5, 1.2)))

    img.save(out_path)


if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"Ready to generate synthetic samples into {OUTPUT_DIR}")
    print("Pass PUA strings exported from gole-core's toGolePUA() into render_sample().")

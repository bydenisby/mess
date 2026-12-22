#!/usr/bin/env python3
"""Compose a C01 draft review sheet from a front candidate and the v01 profile panel."""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


PROFILE_PANEL = (1234, 64, 1824, 910)
CROWN_Y, CHIN_Y = 101, 681  # Original comparison-sheet coordinates.
PANEL_W = PROFILE_PANEL[2] - PROFILE_PANEL[0]
PANEL_H = PROFILE_PANEL[3] - PROFILE_PANEL[1]
TOP = PROFILE_PANEL[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("front", type=Path)
    parser.add_argument("old_sheet", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--landmarks", type=int, nargs=3, required=True,
                        metavar=("CENTER_X", "CROWN_Y", "CHIN_Y"))
    parser.add_argument("--front-label", default="FRONT / DESIGN DRAFT")
    args = parser.parse_args()

    center_x, crown, chin = args.landmarks
    with Image.open(args.front) as img:
        front = img.convert("RGB")
    if not (0 <= center_x < front.width and 0 <= crown < chin < front.height):
        parser.error("front landmarks must be ordered and within the source image")
    with Image.open(args.old_sheet) as img:
        profile = img.crop(PROFILE_PANEL).convert("RGB")

    scale = (CHIN_Y - CROWN_Y) / (chin - crown)
    front_panel = front.transform(
        (PANEL_W, PANEL_H), Image.Transform.AFFINE,
        (1 / scale, 0, center_x - PANEL_W / (2 * scale),
         0, 1 / scale, crown - (CROWN_Y - TOP) / scale),
        resample=Image.Resampling.BICUBIC, fillcolor=front.getpixel((0, crown)),
    )
    sheet = Image.new("RGB", (18 + PANEL_W + 18 + PANEL_W + 18, 964), "#f6f6f6")
    left, right = 18, 18 + PANEL_W + 18
    sheet.paste(front_panel, (left, TOP))
    sheet.paste(profile, (right, TOP))
    draw = ImageDraw.Draw(sheet)
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    header, footer = ImageFont.truetype(font_path, 19), ImageFont.truetype(font_path, 14)
    draw.text((left + 10, 22), args.front_label, fill="#182125", font=header)
    draw.text((right + 10, 22), "PROFILE / NOSE LEFT / FROM V01", fill="#182125", font=header)
    for y in (CROWN_Y, CHIN_Y):
        for x in range(left, left + PANEL_W, 18):
            draw.line((x, y, min(x + 10, left + PANEL_W - 1), y), fill="#32788e", width=2)
    draw.text((left, 919), "Shared scale: crown to chin = 580 px. No stretching, rotation or mirroring.",
              fill="#182125", font=footer)
    draw.text((left, 940), "Design interpretation only; not verification of real facial geometry.",
              fill="#182125", font=footer)
    with args.output.open("xb") as out:
        sheet.save(out, format="PNG")


if __name__ == "__main__":
    main()

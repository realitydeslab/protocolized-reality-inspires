#!/usr/bin/env python3
"""Draw the share image (assets/og-image.png, 1200x630) and the icons (favicon.ico, assets/apple-touch-icon.png)
from the site's own colours and headline. Run once, or again if the headline or colours change.

Usage: python3 tools/make_icons.py   (needs Pillow and the Inter font, e.g. fonts-inter)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
BG, INK, MUTED, ACCENT = "#0a0a0a", "#f4f4f4", "#8a8a8a", "#6b95ff"
FONTS = Path("/usr/share/fonts/opentype/inter")


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS / name), size)


def og_image() -> None:
    im = Image.new("RGB", (1200, 630), BG)
    d = ImageDraw.Draw(im)
    d.text((72, 64), "reality design lab", font=font("Inter-Regular.otf", 34), fill=INK)
    d.text((72, 106), "design new realities", font=font("Inter-Regular.otf", 18), fill=MUTED)
    big = font("InterDisplay-Medium.otf", 80)
    d.text((68, 236), "Write the rules.", font=big, fill=INK)
    x = 68
    for part, colour in (("Let the crowd", ACCENT), (" make the work.", INK)):
        d.text((x, 330), part, font=big, fill=colour)
        x += d.textlength(part, font=big)
    small = font("Inter-Regular.otf", 26)
    d.line((72, 488, 1128, 488), fill="#2a2a2a", width=2)
    d.text((72, 516), "Protocolized Inspire · a bilingual gallery of protocol art", font=small, fill=INK)
    d.text((72, 556), "protocolized.reality.design", font=small, fill=ACCENT)
    im.save(ROOT / "assets" / "og-image.png", optimize=True)


def icon(size: int) -> Image.Image:
    s = 4  # draw large, then scale down for smooth edges
    im = Image.new("RGBA", (size * s, size * s), BG)
    d = ImageDraw.Draw(im)
    r = size * s
    # three dots joined by lines: a few people following one rule
    pts = [(r * .28, r * .7), (r * .5, r * .3), (r * .72, r * .7)]
    d.line(pts + [pts[0]], fill=INK, width=max(2, r // 22))
    for i, (x, y) in enumerate(pts):
        rad = r * .1
        d.ellipse((x - rad, y - rad, x + rad, y + rad), fill=ACCENT if i == 1 else INK)
    return im.resize((size, size), Image.LANCZOS)


if __name__ == "__main__":
    og_image()
    icon(180).convert("RGB").save(ROOT / "assets" / "apple-touch-icon.png", optimize=True)
    icon(64).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    icon(32).save(ROOT / "assets" / "favicon-32.png", optimize=True)
    print("wrote assets/og-image.png, assets/apple-touch-icon.png, assets/favicon-32.png, favicon.ico")

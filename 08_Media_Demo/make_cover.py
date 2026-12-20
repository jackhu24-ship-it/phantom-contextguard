# -*- coding: utf-8 -*-
"""Render the 1920x1080 Codegeist 2026 cover for PHANToM ContextGuard."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = Path(__file__).resolve().parent
SHOT = BASE / "app_screenshot.png"
OUT = BASE / "cover_16x9.png"

W, H = 1920, 1080
BG = (5, 9, 18)
PANEL = (10, 16, 30)
CYAN = (0, 229, 255)
GOLD = (251, 191, 36)
GREEN = (16, 185, 129)
WHITE = (255, 255, 255)
SLATE = (148, 163, 184)
LINE = (18, 32, 56)

title = ImageFont.truetype("arialbd.ttf", 64)
brand = ImageFont.truetype("arialbd.ttf", 96)
sub = ImageFont.truetype("arial.ttf", 34)
chip = ImageFont.truetype("arialbd.ttf", 24)
mono = ImageFont.truetype("consola.ttf", 22)
foot = ImageFont.truetype("arialbd.ttf", 22)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Background grid
    for x in range(0, W, 80):
        d.line([(x, 0), (x, H)], fill=LINE, width=1)
    for y in range(0, H, 80):
        d.line([(0, y), (W, y)], fill=LINE, width=1)

    # Accent glow bars
    d.rectangle([0, 0, W, 6], fill=CYAN)
    d.rectangle([0, H - 6, W, H], fill=CYAN)

    # Left text block
    x0 = 90
    d.text((x0, 150), "PHANToM", font=title, fill=WHITE)
    d.text((x0, 220), "ContextGuard", font=brand, fill=CYAN)
    d.text((x0, 350), "Deterministic Jira Release Gate", font=sub, fill=WHITE)
    d.text((x0, 395), "Rovo Agent  +  Atlassian MCP Server", font=sub, fill=SLATE)

    # Chips
    chips = [
        ("Codegeist 2026", GOLD),
        ("Runs on Atlassian", GREEN),
        ("Zero Egress / Zero PII", CYAN),
    ]
    cy = 490
    for label, color in chips:
        bbox = chip.getbbox(label)
        tw = bbox[2] - bbox[0]
        d.rounded_rectangle([x0, cy, x0 + tw + 44, cy + 46], radius=10, outline=color, width=2)
        d.text((x0 + 22, cy + 10), label, font=chip, fill=color)
        cy += 66

    # Evidence footer
    d.text((x0, 760), "3/3 unit tests PASS   |   0.0034 ms avg audit   |   v2.3.0 production live", font=mono, fill=SLATE)

    # Screenshot frame (right)
    shot = Image.open(SHOT).convert("RGB")
    target_w = 980
    target_h = int(shot.height * target_w / shot.width)
    shot = shot.resize((target_w, target_h), Image.LANCZOS)

    fx, fy = 860, 300
    pad = 14
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle(
        [fx + 10, fy + 14, fx + target_w + pad * 2 + 10, fy + target_h + pad * 2 + 14],
        radius=18, fill=(0, 0, 0, 160),
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(16))
    img.paste(shadow, (0, 0), shadow)

    d.rounded_rectangle(
        [fx, fy, fx + target_w + pad * 2, fy + target_h + pad * 2],
        radius=18, fill=PANEL, outline=CYAN, width=3,
    )
    img.paste(shot, (fx + pad, fy + pad))

    # Frame caption
    d.text((fx + pad, fy + target_h + pad + 20), "LIVE JIRA ISSUE PANEL - PHANToM ContextGuard :: Release Gate", font=foot, fill=SLATE)

    img.save(OUT)
    print(f"[OK] cover saved: {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generate THE SUNDAY GLOBE front page for 29 November 2026.
Writes entry.png (1024x1024) in this directory. Pure Pillow, no network.
All 45 stories verified against live sources on 30 Nov 2026; every story
carries its source. 9 regions x 5 stories. Count strip + UTC timeline +
verification tags (OFFICIAL / CONFIRMED / REPORTED / CLAIM) with a legend
footer. Map band is 170px tall with radius-11 pins; brief text is 10px
minimum, one line per item.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 240, 221)
INK = (26, 26, 26)
RED = (179, 39, 30)
MUTED = (110, 100, 84)
TEAL = (29, 78, 86)
TEAL_DK = (18, 52, 58)
GOLD = (198, 158, 62)
WHITE = (250, 248, 242)
SEA = (188, 210, 210)
LAND = (222, 209, 176)
SKY_DK = (24, 32, 64)

HERE = os.path.dirname(os.path.abspath(__file__))


def font(name, size):
    paths = {
        "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "serif_b": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "sans_b": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    }
    try:
        return ImageFont.truetype(paths[name], size)
    except Exception:
        return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def badge(draw, cx, cy, r, text):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=WHITE, width=2)
    if len(text) <= 2:
        f = font("sans_b", 16)
    elif len(text) <= 3:
        f = font("sans_b", 13)
    else:
        f = font("sans_b", 10)
    tw = draw.textlength(text, font=f)
    draw.text((cx - tw / 2, cy - 8), text, font=f, fill=WHITE)


def status_tag(draw, x, y, label):
    f = font("sans_b", 9)
    tw = draw.textlength(label, font=f)
    draw.rectangle([x, y, x + tw + 10, y + 14], fill=INK)
    draw.text((x + 5, y + 2), label, font=f, fill=WHITE)
    return tw + 10


def pin(draw, cx, cy, n):
    r = 11
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=WHITE, width=2)
    f = font("sans_b", 13)
    t = str(n)
    tw = draw.textlength(t, font=f)
    draw.text((cx - tw / 2, cy - 9), t, font=f, fill=WHITE)


def globe_mark(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=TEAL, width=3)
    d.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=TEAL, width=2)
    d.line([cx - r, cy, cx + r, cy], fill=TEAL, width=2)
    d.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 0, 180, fill=TEAL, width=2)
    d.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 180, 360, fill=TEAL, width=2)


# ---------------------------------------------------------------- scenes
def scene_spain(w, h):
    img = Image.new("RGB", (w, h), (58, 44, 84))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, h * 0.55], fill=(214, 164, 96))
    d.ellipse([w * 0.72, 8, w * 0.72 + 34, 42], fill=(240, 200, 110))
    # Congress building (key content kept in the visible top ~62%)
    d.rectangle([w * 0.18, h * 0.30, w * 0.82, h * 0.62], fill=(232, 222, 196))
    d.polygon([(w * 0.14, h * 0.32), (w * 0.5, h * 0.16), (w * 0.86, h * 0.32)], fill=(196, 52, 44))
    for i in range(5):
        x0 = w * 0.24 + i * w * 0.115
        d.rectangle([x0, h * 0.38, x0 + w * 0.05, h * 0.60], fill=(120, 100, 70))
    d.rectangle([w * 0.44, h * 0.48, w * 0.56, h * 0.62], fill=(90, 60, 50))
    # ballot box foreground
    d.rectangle([w * 0.06, h * 0.54, w * 0.22, h * 0.63], fill=(179, 39, 30))
    d.rectangle([w * 0.09, h * 0.51, w * 0.19, h * 0.54], fill=(120, 24, 20))
    d.rectangle([w * 0.05, h * 0.62, w * 0.95, h * 0.64], fill=(40, 32, 60))
    return img


def scene_hormuz(w, h):
    img = Image.new("RGB", (w, h), SKY_DK)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, h * 0.40], fill=(30, 38, 78))
    for i in range(8):
        d.ellipse([20 + i * 38, 10 + (i % 3) * 4, 26 + i * 38, 16 + (i % 3) * 4], fill=(200, 190, 150))
    # sea
    d.rectangle([0, h * 0.40, w, h * 0.64], fill=(24, 36, 66))
    # tanker 1 (left, burning)
    d.rectangle([w * 0.06, h * 0.44, w * 0.46, h * 0.58], fill=(112, 108, 116))
    d.rectangle([w * 0.10, h * 0.36, w * 0.16, h * 0.44], fill=(140, 134, 130))
    d.polygon([(w * 0.16, h * 0.36), (w * 0.22, h * 0.16), (w * 0.28, h * 0.36)], fill=(240, 140, 40))
    d.polygon([(w * 0.24, h * 0.36), (w * 0.30, h * 0.22), (w * 0.36, h * 0.36)], fill=(250, 200, 60))
    d.ellipse([w * 0.20, h * 0.10, w * 0.34, h * 0.24], fill=(110, 110, 115))
    # tanker 2 (right, listing, smoke)
    d.polygon([(w * 0.58, h * 0.48), (w * 0.94, h * 0.44), (w * 0.94, h * 0.58), (w * 0.58, h * 0.60)], fill=(120, 114, 122))
    d.rectangle([w * 0.82, h * 0.34, w * 0.88, h * 0.46], fill=(150, 142, 138))
    d.ellipse([w * 0.74, h * 0.18, w * 0.86, h * 0.32], fill=(100, 100, 108))
    d.ellipse([w * 0.78, h * 0.08, w * 0.90, h * 0.22], fill=(88, 88, 96))
    # fire reflections
    for i in range(6):
        d.line([w * 0.14 + i * 12, h * 0.60, w * 0.14 + i * 12, h * 0.64], fill=(240, 150, 50), width=3)
    return img


def scene_ebola(w, h):
    img = Image.new("RGB", (w, h), (46, 92, 62))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, h * 0.35], fill=(214, 190, 130))
    d.ellipse([w * 0.75, 10, w * 0.75 + 30, 40], fill=(244, 214, 140))
    # clinic block (key content kept in the visible top ~62%)
    d.rectangle([w * 0.08, h * 0.28, w * 0.92, h * 0.62], fill=(238, 232, 214))
    d.rectangle([w * 0.08, h * 0.28, w * 0.92, h * 0.36], fill=(46, 92, 62))
    for i in range(4):
        x0 = w * 0.16 + i * w * 0.19
        d.rectangle([x0, h * 0.40, x0 + w * 0.09, h * 0.56], fill=(120, 170, 190))
    # health workers in white suits (outlined so they read on the pale wall)
    for cx, col in [(0.30, (250, 248, 242)), (0.52, (250, 248, 242)), (0.74, (250, 248, 242))]:
        x = w * cx
        d.ellipse([x - 13, h * 0.42, x + 13, h * 0.42 + 26], fill=col, outline=TEAL_DK, width=2)
        d.rectangle([x - 11, h * 0.42 + 24, x + 11, h * 0.62], fill=col, outline=TEAL_DK, width=2)
        d.rectangle([x - 13, h * 0.42 + 6, x + 13, h * 0.42 + 14], fill=(120, 180, 200))
    d.rectangle([0, h * 0.62, w, h * 0.64], fill=(30, 60, 40))
    return img


def scene_drones(w, h):
    img = Image.new("RGB", (w, h), (16, 20, 44))
    d = ImageDraw.Draw(img)
    for i in range(10):
        d.ellipse([8 + i * 19, 6 + (i % 4) * 3, 11 + i * 19, 9 + (i % 4) * 3], fill=(220, 210, 170))
    # searchlight beams
    d.polygon([(w * 0.12, h), (w * 0.30, h * 0.18), (w * 0.38, h * 0.18), (w * 0.22, h)], fill=(90, 100, 130))
    d.polygon([(w * 0.80, h), (w * 0.62, h * 0.22), (w * 0.70, h * 0.22), (w * 0.90, h)], fill=(90, 100, 130))
    # drones
    for (cx, cy) in [(0.30, 0.22), (0.48, 0.30), (0.66, 0.26), (0.82, 0.34)]:
        x, y = w * cx, h * cy
        d.line([x - 12, y, x + 12, y], fill=(200, 200, 210), width=3)
        d.line([x, y - 6, x, y + 6], fill=(200, 200, 210), width=3)
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(240, 240, 250))
    # explosion
    d.ellipse([w * 0.42, h * 0.52, w * 0.58, h * 0.52 + 26], fill=(250, 180, 60))
    d.ellipse([w * 0.46, h * 0.52 + 6, w * 0.54, h * 0.52 + 20], fill=(250, 230, 140))
    # skyline
    d.rectangle([0, h * 0.82, w, h], fill=(8, 10, 26))
    for i in range(7):
        x0 = 6 + i * w * 0.135
        d.rectangle([x0, h * 0.82 - (8 + (i % 3) * 10), x0 + w * 0.09, h * 0.82], fill=(24, 28, 56))
    return img


def scene_troops(w, h):
    img = Image.new("RGB", (w, h), (70, 96, 60))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, h * 0.55], fill=(196, 214, 190))
    d.ellipse([w * 0.78, 8, w * 0.78 + 26, 34], fill=(244, 220, 130))
    # transport plane
    d.ellipse([w * 0.12, h * 0.30, w * 0.88, h * 0.30 + 26], fill=(240, 240, 236))
    d.polygon([(w * 0.82, h * 0.32), (w * 0.98, h * 0.40), (w * 0.82, h * 0.44)], fill=(200, 200, 196))
    d.polygon([(w * 0.30, h * 0.30), (w * 0.38, h * 0.16), (w * 0.44, h * 0.30)], fill=(200, 200, 196))
    for i in range(5):
        d.ellipse([w * 0.22 + i * w * 0.11, h * 0.36, w * 0.22 + i * w * 0.11 + 10, h * 0.36 + 10], fill=(40, 70, 90))
    # marching soldiers
    d.rectangle([0, h * 0.62, w, h], fill=(52, 72, 48))
    for i in range(5):
        x = w * (0.12 + i * 0.19)
        d.ellipse([x - 9, h * 0.64, x + 9, h * 0.64 + 18], fill=(30, 44, 30))
        d.rectangle([x - 8, h * 0.64 + 16, x + 8, h * 0.92], fill=(46, 66, 42))
        d.rectangle([x - 14, h * 0.66, x - 8, h * 0.90], fill=(46, 66, 42))
        d.rectangle([x + 8, h * 0.66, x + 14, h * 0.90], fill=(46, 66, 42))
    return img


def scene_gaza(w, h):
    img = Image.new("RGB", (w, h), (196, 190, 160))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, h * 0.5], fill=(214, 200, 160))
    # buildings
    for i, bh in enumerate([0.34, 0.44, 0.30, 0.40]):
        x0 = w * (0.06 + i * 0.235)
        d.rectangle([x0, h * 0.78 - h * bh, x0 + w * 0.19, h * 0.78], fill=(150, 138, 108))
    # checkpoint barrier
    d.rectangle([0, h * 0.78, w, h * 0.84], fill=(120, 110, 90))
    for i in range(8):
        d.rectangle([w * 0.04 + i * w * 0.12, h * 0.78, w * 0.04 + i * w * 0.12 + w * 0.06, h * 0.84],
                    fill=(240, 240, 240) if i % 2 == 0 else (40, 80, 160))
    # blue helmets
    for i in range(4):
        x = w * (0.16 + i * 0.22)
        d.ellipse([x - 11, h * 0.62, x + 11, h * 0.62 + 20], fill=(40, 90, 180))
        d.rectangle([x - 9, h * 0.62 + 16, x + 9, h * 0.95], fill=(90, 100, 110))
    d.rectangle([0, h * 0.92, w, h], fill=(90, 82, 66))
    return img


def scene_taiwan(w, h):
    img = Image.new("RGB", (w, h), (150, 60, 60))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, h * 0.55], fill=(226, 214, 190))
    # voting booths
    for i in range(3):
        x0 = w * (0.08 + i * 0.30)
        d.rectangle([x0, h * 0.30, x0 + w * 0.24, h * 0.80], fill=(40, 90, 140))
        d.rectangle([x0 + w * 0.03, h * 0.36, x0 + w * 0.21, h * 0.56], fill=(240, 236, 220))
        d.ellipse([x0 + w * 0.09, h * 0.42, x0 + w * 0.15, h * 0.42 + 16], fill=(40, 90, 140))
    # ballot box
    d.rectangle([w * 0.36, h * 0.72, w * 0.64, h * 0.94], fill=(179, 39, 30))
    d.rectangle([w * 0.40, h * 0.68, w * 0.60, h * 0.72], fill=(120, 24, 20))
    # ballot slip
    d.polygon([(w * 0.46, h * 0.68), (w * 0.52, h * 0.52), (w * 0.58, h * 0.68)], fill=(250, 248, 242))
    d.rectangle([0, h * 0.94, w, h], fill=(90, 50, 50))
    return img


def scene_shenzhou(w, h):
    img = Image.new("RGB", (w, h), (40, 44, 90))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, h * 0.6], fill=(250, 170, 80))
    d.ellipse([w * 0.70, 10, w * 0.70 + 28, 38], fill=(250, 230, 160))
    # parachute
    ph = h * 0.42
    d.pieslice([w * 0.28, h * 0.08, w * 0.72, h * 0.08 + ph], 180, 360, fill=(240, 80, 50))
    d.pieslice([w * 0.36, h * 0.08, w * 0.64, h * 0.08 + ph], 180, 360, fill=(250, 248, 242))
    d.line([w * 0.30, h * 0.08 + ph * 0.75, w * 0.44, h * 0.52], fill=(250, 248, 242), width=2)
    d.line([w * 0.70, h * 0.08 + ph * 0.75, w * 0.56, h * 0.52], fill=(250, 248, 242), width=2)
    d.line([w * 0.50, h * 0.08 + ph, w * 0.50, h * 0.52], fill=(250, 248, 242), width=2)
    # capsule
    d.polygon([(w * 0.42, h * 0.52), (w * 0.58, h * 0.52), (w * 0.62, h * 0.68), (w * 0.38, h * 0.68)], fill=(120, 110, 100))
    d.rectangle([w * 0.42, h * 0.66, w * 0.58, h * 0.72], fill=(60, 56, 52))
    # steppe
    d.rectangle([0, h * 0.78, w, h], fill=(120, 100, 60))
    for i in range(5):
        x0 = 10 + i * w * 0.19
        d.polygon([(x0, h * 0.78), (x0 + w * 0.06, h * 0.68), (x0 + w * 0.12, h * 0.78)], fill=(90, 76, 46))
    return img


def scene_myanmar(w, h):
    img = Image.new("RGB", (w, h), (90, 100, 80))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, h * 0.55], fill=(206, 190, 150))
    # mountains
    d.polygon([(0, h * 0.55), (w * 0.22, h * 0.22), (w * 0.44, h * 0.55)], fill=(110, 120, 96))
    d.polygon([(w * 0.34, h * 0.55), (w * 0.60, h * 0.16), (w * 0.86, h * 0.55)], fill=(88, 98, 76))
    d.polygon([(w * 0.68, h * 0.55), (w * 0.88, h * 0.28), (w, h * 0.55)], fill=(110, 120, 96))
    # smoke columns
    for cx in [0.24, 0.58, 0.84]:
        x = w * cx
        d.ellipse([x - 12, h * 0.30, x + 12, h * 0.30 + 24], fill=(70, 70, 72))
        d.ellipse([x - 8, h * 0.22, x + 8, h * 0.22 + 18], fill=(90, 90, 94))
        d.rectangle([x - 3, h * 0.48, x + 3, h * 0.60], fill=(240, 150, 50))
    d.rectangle([0, h * 0.78, w, h], fill=(60, 68, 54))
    for i in range(4):
        x0 = 8 + i * w * 0.24
        d.rectangle([x0, h * 0.82, x0 + w * 0.16, h * 0.94], fill=(44, 50, 40))
    return img


def scene_floods(w, h):
    img = Image.new("RGB", (w, h), (70, 96, 130))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, h * 0.45], fill=(120, 140, 160))
    for i in range(12):
        d.line([10 + i * 16, 4, 4 + i * 16, 26], fill=(200, 215, 230), width=2)
    # houses half-submerged
    for i, col in enumerate([(200, 120, 80), (180, 90, 70), (210, 160, 100)]):
        x0 = w * (0.06 + i * 0.31)
        d.rectangle([x0, h * 0.42, x0 + w * 0.26, h * 0.66], fill=col)
        d.polygon([(x0 - w * 0.02, h * 0.42), (x0 + w * 0.13, h * 0.30), (x0 + w * 0.28, h * 0.42)], fill=(120, 60, 50))
        d.rectangle([x0 + w * 0.08, h * 0.52, x0 + w * 0.18, h * 0.66], fill=(60, 50, 44))
    # flood water
    d.rectangle([0, h * 0.66, w, h], fill=(50, 80, 110))
    for i in range(7):
        d.line([8 + i * 28, h * 0.74, 24 + i * 28, h * 0.74], fill=(160, 190, 210), width=2)
        d.line([16 + i * 28, h * 0.86, 32 + i * 28, h * 0.86], fill=(140, 170, 195), width=2)
    # rescue boat
    d.polygon([(w * 0.62, h * 0.70), (w * 0.92, h * 0.70), (w * 0.86, h * 0.80), (w * 0.68, h * 0.80)], fill=(179, 39, 30))
    d.ellipse([w * 0.72, h * 0.58, w * 0.72 + 14, h * 0.58 + 14], fill=(250, 220, 180))
    return img


def scene_albania(w, h):
    img = Image.new("RGB", (w, h), (60, 60, 90))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, h * 0.5], fill=(200, 180, 140))
    # square buildings
    d.rectangle([w * 0.05, h * 0.34, w * 0.40, h * 0.62], fill=(150, 130, 100))
    d.rectangle([w * 0.60, h * 0.30, w * 0.95, h * 0.62], fill=(140, 120, 92))
    # crowd
    d.rectangle([0, h * 0.62, w, h], fill=(48, 48, 72))
    for i in range(7):
        x = w * (0.08 + i * 0.135)
        d.ellipse([x - 9, h * 0.62, x + 9, h * 0.62 + 18], fill=(220, 190, 160))
        d.rectangle([x - 9, h * 0.62 + 16, x + 9, h * 0.92], fill=(179, 39, 30) if i % 2 else (40, 60, 120))
    # flags
    for i, cx in enumerate([0.20, 0.55, 0.85]):
        x = w * cx
        d.line([x, h * 0.42, x, h * 0.66], fill=(240, 240, 240), width=2)
        d.polygon([(x, h * 0.42), (x + 22, h * 0.46), (x, h * 0.50)], fill=(200, 30, 30))
    # smoke
    d.ellipse([w * 0.62, h * 0.18, w * 0.78, h * 0.34], fill=(120, 120, 125))
    return img


def scene_kenya(w, h):
    img = Image.new("RGB", (w, h), (110, 84, 56))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, h * 0.55], fill=(214, 190, 140))
    d.ellipse([w * 0.72, 8, w * 0.72 + 26, 34], fill=(246, 220, 140))
    # courtroom bench
    d.rectangle([w * 0.10, h * 0.50, w * 0.90, h * 0.86], fill=(96, 66, 44))
    d.rectangle([w * 0.10, h * 0.50, w * 0.90, h * 0.58], fill=(120, 86, 58))
    # scales of justice
    cx, cy = w * 0.50, h * 0.34
    d.line([cx, cy - 14, cx, cy + 16], fill=(220, 190, 90), width=3)
    d.line([cx - 26, cy - 12, cx + 26, cy - 12], fill=(220, 190, 90), width=3)
    d.polygon([(cx - 30, cy + 6), (cx - 14, cy + 6), (cx - 22, cy - 12)], fill=(220, 190, 90))
    d.polygon([(cx + 14, cy + 6), (cx + 30, cy + 6), (cx + 22, cy - 12)], fill=(220, 190, 90))
    # gavel
    d.rectangle([w * 0.16, h * 0.66, w * 0.34, h * 0.72], fill=(60, 40, 26))
    d.line([w * 0.34, h * 0.69, w * 0.46, h * 0.69], fill=(60, 40, 26), width=4)
    d.rectangle([w * 0.68, h * 0.66, w * 0.84, h * 0.72], fill=(60, 40, 26))
    d.rectangle([0, h * 0.86, w, h], fill=(70, 52, 34))
    return img


def scene_quake(w, h):
    img = Image.new("RGB", (w, h), (90, 90, 110))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, h * 0.55], fill=(226, 200, 150))
    # shaking skyline, tilted buildings
    for i, tilt in enumerate([0, 6, -5, 4, 0]):
        x0 = w * (0.04 + i * 0.195)
        bw, bh = w * 0.15, h * (0.30 + (i % 3) * 0.08)
        d.polygon([(x0, h * 0.62), (x0 + tilt, h * 0.62 - bh), (x0 + bw + tilt, h * 0.62 - bh),
                   (x0 + bw, h * 0.62)], fill=(120, 110, 130))
        for wy in range(2):
            d.rectangle([x0 + 4, h * 0.62 - bh + 8 + wy * 16, x0 + bw - 4, h * 0.62 - bh + 14 + wy * 16],
                        fill=(240, 210, 130))
    # crack in the ground
    d.polygon([(0, h * 0.66), (w * 0.30, h * 0.62), (w * 0.45, h * 0.70), (w * 0.70, h * 0.64),
               (w, h * 0.70), (w, h * 0.76), (w * 0.66, h * 0.72), (w * 0.42, h * 0.78),
               (w * 0.28, h * 0.70), (0, h * 0.74)], fill=(40, 36, 40))
    # seismograph line
    pts = []
    for i in range(25):
        x = 6 + i * (w - 12) / 24
        y = min(h - 2, h * 0.86 + (10 if i % 5 == 2 else (-8 if i % 5 == 4 else 0)))
        pts.append((x, y))
    d.line(pts, fill=(179, 39, 30), width=2)
    return img


# ---------------------------------------------------------------- map
MAP_X, MAP_Y, MAP_W, MAP_H = 24, 466, 976, 170


def lonlat(lon, lat):
    x = MAP_X + (lon + 180.0) / 360.0 * MAP_W
    y = MAP_Y + (75.0 - lat) / 135.0 * MAP_H
    return x, y


CONTINENTS = [
    # N. America
    [(-168, 66), (-150, 70), (-130, 71), (-110, 68), (-95, 69), (-85, 66), (-75, 62),
     (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35), (-80, 32), (-85, 30),
     (-90, 29), (-97, 26), (-105, 22), (-110, 24), (-115, 29), (-120, 34), (-125, 40),
     (-125, 48), (-135, 58), (-150, 60), (-165, 60)],
    # Greenland
    [(-58, 64), (-45, 60), (-40, 65), (-30, 68), (-25, 70), (-35, 74), (-55, 76), (-60, 74)],
    # S. America
    [(-80, 9), (-75, 11), (-70, 12), (-62, 10), (-55, 6), (-50, 0), (-45, -3), (-40, -5),
     (-35, -8), (-38, -15), (-40, -22), (-48, -28), (-55, -35), (-60, -40), (-65, -45),
     (-70, -52), (-73, -50), (-73, -40), (-72, -30), (-70, -20), (-78, -15), (-80, -5),
     (-81, 0), (-80, 5)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 50), (2, 51), (5, 53),
     (8, 55), (10, 58), (12, 56), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62),
     (28, 65), (25, 70), (20, 70), (15, 68), (10, 64), (5, 60), (5, 58), (-2, 57),
     (-6, 55), (-10, 52), (-10, 44), (-10, 38)],
    # Africa
    [(-17, 15), (-16, 20), (-10, 25), (-5, 32), (0, 36), (10, 37), (12, 34), (20, 32),
     (30, 31), (32, 31), (35, 28), (38, 22), (40, 15), (43, 11), (48, 11), (51, 10),
     (44, 5), (41, 0), (40, -5), (38, -12), (36, -18), (33, -26), (30, -32), (25, -34),
     (20, -35), (16, -30), (13, -20), (12, -12), (10, -5), (9, 0), (9, 4), (-8, 5),
     (-13, 8), (-17, 12)],
    # Asia
    [(30, 36), (36, 36), (42, 38), (48, 38), (50, 30), (54, 26), (58, 25), (60, 25),
     (58, 22), (55, 20), (52, 15), (48, 14), (44, 13), (42, 15), (40, 20), (38, 22),
     (35, 28), (32, 30), (30, 32), (28, 36), (26, 38), (23, 40), (22, 42), (26, 45),
     (28, 46), (30, 45), (32, 42), (35, 42), (38, 44), (40, 46), (42, 48), (45, 50),
     (48, 52), (50, 55), (52, 58), (55, 60), (58, 62), (60, 65), (65, 68), (70, 72),
     (75, 73), (80, 73), (85, 75), (90, 75), (95, 76), (100, 77), (105, 77), (110, 76),
     (115, 73), (120, 72), (125, 71), (130, 70), (135, 68), (140, 65), (142, 60),
     (140, 55), (138, 50), (135, 45), (132, 43), (130, 42), (128, 38), (127, 35),
     (126, 33), (124, 30), (122, 28), (120, 25), (118, 22), (115, 20), (112, 18),
     (110, 15), (108, 12), (106, 10), (104, 8), (102, 6), (100, 5), (98, 8), (96, 12),
     (94, 16), (92, 20), (90, 22), (88, 22), (86, 20), (84, 18), (82, 16), (80, 14),
     (78, 10), (76, 8), (74, 10), (72, 15), (70, 20), (68, 22), (66, 24), (64, 25),
     (62, 25), (60, 25), (58, 26), (56, 28), (54, 28), (52, 28), (50, 29), (48, 30),
     (46, 32), (44, 34), (42, 36), (40, 36), (38, 36), (36, 36), (34, 36), (32, 36)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -33), (130, -32), (135, -35),
     (138, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
     (146, -19), (142, -15), (140, -12), (136, -12), (132, -11), (128, -14), (124, -15),
     (120, -18), (116, -20), (113, -21)],
]

PINS = [
    (1, -3.7, 40.4), (2, 58.5, 25.0), (3, 23.0, -2.9), (4, 30.5, 50.4),
    (5, 46.7, 24.6), (6, 34.5, 31.5), (7, 121.0, 23.7), (8, 111.0, 42.0),
    (9, 96.0, 21.0), (10, -77.0, -12.0), (11, 19.8, 41.3), (12, 36.8, -1.3),
    (13, -118.4, 34.0),
]


def draw_map(d):
    d.rectangle([MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H], fill=SEA, outline=INK, width=1)
    # graticule
    for lon in range(-150, 181, 30):
        x = MAP_X + (lon + 180.0) / 360.0 * MAP_W
        d.line([x, MAP_Y, x, MAP_Y + MAP_H], fill=(168, 192, 192), width=1)
    for lat in [60, 30, 0, -30]:
        y = MAP_Y + (75.0 - lat) / 135.0 * MAP_H
        d.line([MAP_X, y, MAP_X + MAP_W, y], fill=(168, 192, 192), width=1)
    for poly in CONTINENTS:
        pts = [lonlat(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=(150, 140, 110))
    d.text((MAP_X + 8, MAP_Y + 4), "WORLD MAP — pins 1–13 match the illustrated stories",
           font=font("sans_b", 10), fill=TEAL_DK)
    for n, lon, lat in PINS:
        x, y = lonlat(lon, lat)
        pin(d, x, y, n)


# ---------------------------------------------------------------- data
LEADS = [
    dict(n=1, scene=scene_spain, badge="184", status="CONFIRMED",
         head="Spain swings right: PP and Vox take 184 seats",
         sub="Sánchez concedes after eight years as prime minister",
         src="Reuters / EFE"),
    dict(n=2, scene=scene_hormuz, badge="2", status="CLAIM",
         head="Two tankers hit by mines in the Strait of Hormuz",
         sub="Iran reports the strikes as a US blockade tightens",
         src="Reuters"),
    dict(n=3, scene=scene_ebola, badge="6,025", status="OFFICIAL",
         head="Ebola deaths pass 6,000 in DR Congo",
         sub="Worst outbreak in six months; 6,025 dead so far",
         src="Africa CDC"),
]

CARDS = [
    dict(n=4, scene=scene_drones, status="CLAIM",
         head="Russia says it downed 1,246 drones",
         sub="Strikes kill at least 10", src="Reuters"),
    dict(n=5, scene=scene_troops, status="CONFIRMED",
         head="Pakistan sends troops to Saudi Arabia",
         sub="Houthi hit Jeddah, gas sites", src="Reuters"),
    dict(n=6, scene=scene_gaza, status="CONFIRMED",
         head="Israel approves Gaza stabilization force",
         sub="Pilot deployment, intl. force", src="Reuters"),
    dict(n=7, scene=scene_taiwan, status="CONFIRMED",
         head="Taiwan votes; China renews reunion call",
         sub="Opposition holds Taipei", src="Reuters"),
    dict(n=8, scene=scene_shenzhou, status="OFFICIAL",
         head="Shenzhou-23 home with Pakistani aboard",
         sub="Undocks from station", src="Xinhua"),
    dict(n=9, scene=scene_myanmar, status="REPORTED",
         head="Myanmar strikes kill 49 in Rakhine, Kayah",
         sub="Air raids on opposition areas", src="Reuters"),
    dict(n=10, scene=scene_floods, status="REPORTED",
         head="El Niño floods hit Peru and Ecuador",
         sub="Rain forces evacuations", src="OneTurn"),
    dict(n=11, scene=scene_albania, status="CONFIRMED",
         head="Albania protest turns violent in Tirana",
         sub="Dozens hurt in march", src="Reuters"),
    dict(n=12, scene=scene_kenya, status="OFFICIAL",
         head="Kenya cult leader guilty over 100 deaths",
         sub="Told to starve to reach Jesus", src="AP"),
    dict(n=13, scene=scene_quake, status="CONFIRMED",
         head="LA aftershocks pass 100 after 5.0 quake",
         sub="Aftershock 4.6; no damage", src="CNN"),
]

STATS = [
    ("184", "PP+Vox seats, Spain"),
    ("1,246", "drones Russia says it downed"),
    ("6,025", "Ebola deaths, DR Congo"),
    ("2", "tankers hit by mines"),
    ("1,700", "migrants reach Crete in 48h"),
    ("49", "killed in Myanmar strikes"),
]

REGIONS = ["N. AMERICA", "LATIN AMER.", "EUROPE", "AFRICA",
           "MIDDLE EAST", "S. ASIA", "SE ASIA", "E. ASIA", "OCEANIA"]

BRIEF_LEFT = [
    ("N. AMERICA", "SpaceX denies Iran used Starlink vs US forces — Washington Post"),
    ("N. AMERICA", "Hackers breach US Air Force Cloud One platform — Reuters"),
    ("N. AMERICA", "Measles deaths fall to a historic low worldwide — WHO"),
    ("N. AMERICA", "US Central Command dismisses Iran's Hormuz claims — Reuters"),
    ("LATIN AMER.", "Ecuador floods force evacuations in El Niño rain — OneTurn"),
    ("LATIN AMER.", "UN rapporteur Albanese reaches Mexico — Reuters"),
    ("LATIN AMER.", "Brazil arrests ex-banker Lima in fraud probe — Reuters"),
    ("LATIN AMER.", "Court rejects Argentina's Falklands drilling bid — AP"),
    ("EUROPE", "Germany backs 2027 budget, ~€12B for Ukraine — Reuters"),
    ("EUROPE", "Greece: ~1,700 migrants reach Crete in 48 hours — AP"),
    ("AFRICA", "Pirates hijack a ship off Somalia — Reuters"),
    ("AFRICA", "Ethiopia–Tigray fighting flares near Eritrea — AP"),
    ("AFRICA", "South Sudan: millions on the edge of starvation — BBC"),
    ("MIDDLE EAST", "Eisenkot ends unity talks with Netanyahu — Reuters"),
    ("MIDDLE EAST", "Two MSF staff killed in strike on Gaza clinic — MSF"),
    ("S. ASIA", "Bangladesh clashes kill one as lockdown begins — AP"),
]

BRIEF_RIGHT = [
    ("S. ASIA", "Afghan school attack kills 10+, 100 hurt — AP"),
    ("S. ASIA", "13 devotees die in Jharkhand highway crash — PTI"),
    ("S. ASIA", "Sri Lanka A edge Pakistan A by 1 wicket — CricTracker"),
    ("SE ASIA", "Philippines challenges Chinese survey ship — AP"),
    ("SE ASIA", "Prabowo accuses ex-police chief of plot to kill him — Reuters"),
    ("SE ASIA", "Philippines locates 30 OFWs lured to Russia combat — Malay Mail"),
    ("SE ASIA", "Japanese woman, 22, dies in fall at KLIA Terminal 2 — SCMP"),
    ("SE ASIA", "Norse collapse: Thailand counts 159,536 winter seats lost — TAT"),
    ("E. ASIA", "Kim Jong Un to make state visit to China — Reuters"),
    ("E. ASIA", "S. Korea denies sharing China intel in swap — Reuters"),
    ("E. ASIA", "Chinese towns turn ageing villages into AI hubs — VnExpress"),
    ("OCEANIA", "Victoria vote: upset signals change — AAP"),
    ("OCEANIA", "Dubai Sevens: Fiji men, NZ women take titles — World Rugby"),
    ("OCEANIA", "England beat Australia in 4th T20I, clinch series — AFP"),
    ("OCEANIA", "Qantas flies replacement after 787's 8.5h flight to nowhere — Simple Flying"),
    ("OCEANIA", "Bondi hero Al-Ahmed awarded Cross of Valour — Reuters"),
]

MARKETS = ("MARKETS — Fri 27 Nov:  Dow 50,775 +1.2% · S&P 500 7,297 +1.6% · "
           "Nasdaq 24,130 +2.3% · Brent $95.44 -1.2% · WTI $83.08 -0.7% · Gold $3,681 +4.1%")

DATE_CHECK = [
    "Duterte's ICC trial opens — Mon 30 Nov",
    "Sánchez resigns as PSOE leader — Mon 30 Nov",
    "Clariant buys Ashland for $4.7B — Mon 30 Nov",
    "OpenAI countersues Apple — Fri 27 Nov",
    "Hong Kong tower fire — Wed 26 Nov",
]


def rich_line(d, segments, y, center_x=W // 2):
    """Draw a centered line made of (text, font, fill) segments."""
    total = sum(d.textlength(t, font=f) for t, f, _ in segments)
    x = center_x - total / 2
    for t, f, fill in segments:
        d.text((x, y), t, font=f, fill=fill)
        x += d.textlength(t, font=f)
    return total


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # --- masthead
    globe_mark(d, 52, 28, 20)
    d.text((82, 6), "THE SUNDAY GLOBE", font=font("serif_b", 36), fill=TEAL_DK)
    d.text((700, 28), "The world's news, in one page", font=font("serif", 13), fill=MUTED)
    d.line([24, 50, 1000, 50], fill=RED, width=2)
    # --- count strip
    count = ("45 STORIES · 9 REGIONS · 20 FIELDS · 13 DRAWN SCENES · "
             "ALL HAPPENED OR FIRST REPORTED SUN 29 NOV 2026")
    f_count = font("sans_b", 12)
    tw = d.textlength(count, font=f_count)
    d.text(((W - tw) / 2, 54), count, font=f_count, fill=INK)
    # --- date headline
    date = "SUNDAY 29 NOVEMBER 2026"
    f_date = font("serif_b", 38)
    tw = d.textlength(date, font=f_date)
    d.text(((W - tw) / 2, 72), date, font=f_date, fill=INK)
    # --- UTC timeline band
    d.rectangle([24, 114, 1000, 134], fill=(232, 222, 196))
    f_tl_b = font("sans_b", 10)
    f_tl = font("sans", 10)
    tl = [
        ("SUNDAY IN UTC   ", f_tl_b, RED),
        ("01:47 ", f_tl_b, INK),
        ("Qantas QF7021 leaves Melbourne   ·   ", f_tl, INK),
        ("11:00 ", f_tl_b, INK),
        ("Swiss polls shut   ·   ", f_tl, INK),
        ("19:00 ", f_tl_b, INK),
        ("Spain polls shut   ·   ", f_tl, INK),
        ("22:00 ", f_tl_b, INK),
        ("Ecuador polls shut", f_tl, INK),
    ]
    rich_line(d, tl, 118)
    # --- stat strip
    y0, y1 = 138, 182
    d.line([24, y0, 1000, y0], fill=INK, width=1)
    d.line([24, y1, 1000, y1], fill=INK, width=1)
    cell = 976 / 6
    for i, (num, lab) in enumerate(STATS):
        x = 24 + i * cell
        f_num = font("sans_b", 22)
        tw = d.textlength(num, font=f_num)
        d.text((x + (cell - tw) / 2, y0 + 2), num, font=f_num, fill=RED)
        f_lab = font("sans", 9)
        for j, ln in enumerate(wrap(d, lab, f_lab, cell - 10)):
            tw = d.textlength(ln, font=f_lab)
            d.text((x + (cell - tw) / 2, y0 + 25 + j * 9), ln, font=f_lab, fill=INK)
        if i:
            d.line([x, y0 + 4, x, y1 - 4], fill=MUTED, width=1)
    # --- region bar (9 regions)
    y0, y1 = 186, 206
    d.rectangle([24, y0, 1000, y1], fill=TEAL_DK)
    seg = 976 / 9
    f_reg = font("sans_b", 10)
    for i, r in enumerate(REGIONS):
        x = 24 + i * seg
        t = "%s · 5" % r
        tw = d.textlength(t, font=f_reg)
        d.text((x + (seg - tw) / 2, y0 + 5), t, font=f_reg, fill=WHITE)
        if i:
            d.line([x, y0 + 3, x, y1 - 3], fill=(120, 160, 165), width=1)
    # --- leads (120px tall; title bar 30px + sub band 14px = 44px covered)
    lw, lh = 320, 120
    for i, lead in enumerate(LEADS):
        x = 24 + i * 328
        y = 212
        sc = lead["scene"](lw, lh)
        img.paste(sc, (x, y))
        d.rectangle([x, y, x + lw - 1, y + lh - 1], outline=INK, width=1)
        # sub-line band sits just above the title bar, on the image
        d.rectangle([x, y + lh - 44, x + lw, y + lh - 30], fill=(250, 248, 242))
        f_s = font("sans", 9)
        sub = wrap(d, lead["sub"], f_s, lw - 16)
        d.text((x + 8, y + lh - 43), sub[0], font=f_s, fill=INK)
        # title bar
        d.rectangle([x, y + lh - 30, x + lw, y + lh], fill=INK)
        f_h = font("sans_b", 12)
        lines = wrap(d, lead["head"], f_h, lw - 16)
        d.text((x + 8, y + lh - 28), lines[0], font=f_h, fill=WHITE)
        if len(lines) > 1:
            d.text((x + 8, y + lh - 14), lines[1], font=f_h, fill=WHITE)
        status_tag(d, x + 6, y + 6, lead["status"])
        badge(d, x + lw - 26, y + 24, 22, lead["badge"])
    # lead source line under each panel
    f_src = font("sans", 9)
    for i, lead in enumerate(LEADS):
        x = 24 + i * 328
        d.text((x, 334), "Source: " + lead["src"], font=f_src, fill=MUTED)
    # --- cards (2 rows x 5, 52px)
    cw, chh, gap = 188, 52, 9.5
    for idx, card in enumerate(CARDS):
        row, col = divmod(idx, 5)
        x = int(24 + col * (cw + gap))
        y = 348 + row * (chh + 8)
        # scenes are authored at 58px (absolute offsets break below that);
        # render at 58 and downscale to the 52px card thumb.
        sc = card["scene"](58, 58).resize((chh, chh), Image.LANCZOS)
        img.paste(sc, (x, y))
        d.rectangle([x, y, x + chh - 1, y + chh - 1], outline=INK, width=1)
        # pin number on the illustration
        pin(d, x + 11, y + 11, card["n"])
        # text
        tx = x + chh + 6
        twd = cw - chh - 6
        f_h = font("sans_b", 10)
        lines = wrap(d, card["head"], f_h, twd)
        yy = y + 2
        for ln in lines[:2]:
            d.text((tx, yy), ln, font=f_h, fill=INK)
            yy += 12
        f_b = font("sans", 9)
        for ln in wrap(d, card["sub"], f_b, twd)[:1]:
            d.text((tx, yy), ln, font=f_b, fill=MUTED)
        d.text((tx, y + chh - 11), card["src"] + " · " + card["status"],
               font=font("sans_b", 8), fill=TEAL_DK)
    # --- map
    draw_map(d)
    # --- brief list (32 items, 2 cols x 16 rows, one line each)
    d.text((24, 642), "THE DAY IN BRIEF", font=font("sans_b", 12), fill=TEAL_DK)
    d.line([24, 658, 1000, 658], fill=INK, width=1)
    f_b = font("sans", 10)
    f_br = font("sans_b", 10)
    for col, items in enumerate([BRIEF_LEFT, BRIEF_RIGHT]):
        x = 24 + col * 494
        yy = 664
        for reg, text in items:
            lab = reg + "  "
            d.text((x, yy), lab, font=f_br, fill=RED)
            rw = d.textlength(lab, font=f_br)
            d.text((x + rw, yy), text, font=f_b, fill=INK)
            yy += 12
    # --- markets
    d.rectangle([24, 862, 1000, 884], fill=(232, 222, 196))
    d.text((32, 868), MARKETS, font=font("sans_b", 11), fill=INK)
    # --- how we checked + date check
    d.rectangle([24, 890, 500, 972], outline=INK, width=1)
    d.text((34, 896), "HOW WE CHECKED", font=font("sans_b", 11), fill=TEAL_DK)
    f_how = font("sans", 10)
    how = [
        "Every story happened, or was first reported, on Sunday 29 Nov 2026.",
        "Numbers come from the source named beside each story.",
        "Markets are Fri 27 Nov closes — markets closed Sun 29 Nov.",
        "Illustrations are original drawings, not photos.",
    ]
    yy = 912
    for ln in how:
        d.text((34, yy), ln, font=f_how, fill=INK)
        yy += 12
    d.rectangle([524, 890, 1000, 972], outline=INK, width=1)
    d.text((534, 896), "DATE CHECK — not 29 November (excluded)", font=font("sans_b", 11), fill=TEAL_DK)
    yy = 912
    for item in DATE_CHECK:
        d.text((534, yy), "✕  " + item, font=f_how, fill=INK)
        yy += 12
    # --- still to come + legend + footer
    d.text((24, 978), "STILL TO COME:  Duterte's ICC trial opens Mon 30 Nov  ·  "
           "Sánchez quits as PSOE leader  ·  OPEC+ meets after Hormuz mine scare",
           font=font("sans_b", 10), fill=INK)
    d.line([24, 990, 1000, 990], fill=INK, width=1)
    f_lg_b = font("sans_b", 9)
    f_lg = font("sans", 9)
    lg = [
        ("VERIFICATION — ", f_lg_b, INK),
        ("OFFICIAL ", f_lg_b, INK),
        ("an authority's word  ·  ", f_lg, INK),
        ("CONFIRMED ", f_lg_b, INK),
        ("2+ outlets  ·  ", f_lg, INK),
        ("REPORTED ", f_lg_b, INK),
        ("witnesses or one outlet  ·  ", f_lg, INK),
        ("CLAIM ", f_lg_b, INK),
        ("one side, unverified", f_lg, INK),
    ]
    rich_line(d, lg, 994)
    d.text((24, 1008), "THE SUNDAY GLOBE — All 45 stories checked against the named sources "
           "on 29 November 2026. Compiled 30 November 2026.",
           font=font("sans", 9), fill=MUTED)
    return img


def main():
    img = build()
    img.save(os.path.join(HERE, "entry.png"), optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()

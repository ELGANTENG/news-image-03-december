#!/usr/bin/env python3
"""Draw the front page for Thursday 3 December 2026 as a 1024x1024 PNG.

Deterministic: no network, no randomness, no timestamps. Only Pillow's
built-in default font and simple drawn shapes are used.
"""

import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 244, 236)
INK = (18, 18, 18)
NAVY = (16, 32, 64)
RED = (178, 34, 34)
GREY = (120, 120, 118)
BLUE = (28, 90, 160)
SKY = (168, 205, 232)
GOLD = (201, 162, 39)


def font(size):
    return ImageFont.load_default(size=size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def panel(draw, box, fill=(255, 255, 255), outline=INK, width=2):
    draw.rectangle(box, fill=fill, outline=outline, width=width)


def text_block(draw, x, y, max_w, head, fnt_h, body, fnt_b, gap=4):
    for line in wrap(draw, head, fnt_h, max_w):
        draw.text((x, y), line, font=fnt_h, fill=INK)
        y += fnt_h.size + 2
    y += gap
    for line in wrap(draw, body, fnt_b, max_w):
        draw.text((x, y), line, font=fnt_b, fill=(60, 60, 60))
        y += fnt_b.size + 3
    return y


def draw_skyline(draw, x0, y0, x1, y1):
    """A simple city skyline with a smoke plume rising from one building."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY)
    ground = y1 - 26
    draw.rectangle([x0, ground, x1, y1], fill=(96, 96, 96))
    heights = [70, 110, 88, 130, 96, 120, 78, 104]
    bw = (x1 - x0) // len(heights)
    for i, hgt in enumerate(heights):
        bx = x0 + i * bw + 3
        by = ground - hgt
        draw.rectangle([bx, by, bx + bw - 6, ground], fill=(52, 58, 74))
        for wy in range(by + 12, ground - 8, 18):
            for wx in range(bx + 6, bx + bw - 12, 14):
                draw.rectangle([wx, wy, wx + 6, wy + 8], fill=(240, 214, 130))
    # smoke plume above the tallest building, kept inside the panel
    cx = x0 + 3 * bw + bw // 2
    for i, r in enumerate([9, 13, 17, 21]):
        cy = y0 + 62 - i * 15
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(110, 110, 110))
    # red flash at the impact point
    ix = x0 + 3 * bw + bw // 2
    iy = ground - 130
    for dx, dy in [(0, -16), (12, -8), (16, 6), (6, 16), (-8, 14), (-16, 4), (-12, -10)]:
        draw.line([ix, iy, ix + dx, iy + dy], fill=RED, width=4)
    draw.ellipse([ix - 7, iy - 7, ix + 7, iy + 7], fill=RED)


def draw_waves(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(198, 226, 242))
    for row, yy in enumerate(range(y0 + 18, y1 - 6, 22)):
        for k in range(3):
            wx = x0 + 8 + k * 42 + (row % 2) * 12
            draw.arc([wx, yy, wx + 34, yy + 16], 180, 360, fill=BLUE, width=4)


def draw_space(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(10, 14, 34))
    for sx, sy in [(x0 + 18, y0 + 14), (x0 + 60, y0 + 40), (x0 + 110, y0 + 12),
                   (x0 + 40, y0 + 70), (x0 + 130, y0 + 60)]:
        draw.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    draw.ellipse([x0 + 12, y0 + 52, x0 + 62, y0 + 102], fill=(70, 130, 200))
    draw.ellipse([x0 + 24, y0 + 62, x0 + 50, y0 + 88], fill=(40, 90, 160))
    # probe: small body with two solar panels
    px, py = x0 + 96, y0 + 30
    draw.rectangle([px - 22, py - 3, px - 6, py + 3], fill=BLUE)
    draw.rectangle([px + 6, py - 3, px + 22, py + 3], fill=BLUE)
    draw.rectangle([px - 6, py - 6, px + 6, py + 6], fill=GOLD)
    draw.line([px - 30, py + 12, px + 30, py + 22], fill=(255, 255, 255), width=2)


def pictogram(draw, kind, x, y, s=30):
    """Small square pictogram drawn with basic shapes."""
    if kind == "gavel":
        draw.rectangle([x + 4, y + s - 8, x + s - 4, y + s - 4], fill=(120, 84, 40))
        draw.rectangle([x + s // 2 - 2, y + 8, x + s // 2 + 2, y + s - 8], fill=(120, 84, 40))
        draw.rectangle([x + 6, y + 4, x + s - 6, y + 12], fill=(150, 105, 50))
    elif kind == "mine":
        draw.ellipse([x + 6, y + 6, x + s - 6, y + s - 6], fill=(40, 40, 40))
        for dx, dy in [(0, -6), (0, 6), (-6, 0), (6, 0)]:
            draw.line([x + s // 2, y + s // 2, x + s // 2 + dx, y + s // 2 + dy],
                      fill=(40, 40, 40), width=3)
    elif kind == "flag":
        draw.line([x + 6, y + 4, x + 6, y + s - 4], fill=INK, width=3)
        draw.polygon([(x + 6, y + 4), (x + s - 4, y + 10), (x + 6, y + 16)], fill=BLUE)
    elif kind == "atom":
        draw.ellipse([x + s // 2 - 3, y + s // 2 - 3, x + s // 2 + 3, y + s // 2 + 3], fill=RED)
        draw.ellipse([x + 4, y + 6, x + s - 4, y + s - 6], outline=BLUE, width=2)
        draw.ellipse([x + 6, y + 4, x + s - 6, y + s - 4], outline=BLUE, width=2)
    elif kind == "bell":
        draw.ellipse([x + 7, y + 5, x + s - 7, y + s - 9], fill=GOLD)
        draw.rectangle([x + 5, y + s - 10, x + s - 5, y + s - 6], fill=GOLD)
    elif kind == "shield":
        draw.polygon([(x + s // 2, y + 3), (x + s - 4, y + 9), (x + s - 4, y + 18),
                      (x + s // 2, y + s - 3), (x + 4, y + 18), (x + 4, y + 9)], fill=NAVY)
    elif kind == "flame":
        draw.polygon([(x + s // 2, y + 3), (x + s - 5, y + 16), (x + s - 8, y + s - 4),
                      (x + 8, y + s - 4), (x + 5, y + 16)], fill=(230, 120, 30))
        draw.ellipse([x + s // 2 - 4, y + s // 2, x + s // 2 + 4, y + s // 2 + 8], fill=GOLD)
    elif kind == "tower":
        draw.rectangle([x + s // 2 - 4, y + 4, x + s // 2 + 4, y + s - 6], fill=GREY)
        draw.rectangle([x + 6, y + s - 10, x + s - 6, y + s - 4], fill=GREY)
        draw.line([x + s // 2, y + 4, x + s - 4, y + 12], fill=RED, width=2)
    elif kind == "refinery":
        draw.rectangle([x + 4, y + 12, x + s - 10, y + s - 4], fill=GREY)
        draw.rectangle([x + s - 10, y + 6, x + s - 6, y + s - 4], fill=GREY)
        draw.polygon([(x + s - 10, y + 6), (x + s - 6, y + 6), (x + s - 8, y + 2)], fill=RED)
    elif kind == "cloud":
        draw.ellipse([x + 5, y + 10, x + 20, y + 22], fill=(140, 170, 200))
        draw.ellipse([x + 14, y + 5, x + s - 4, y + 20], fill=(140, 170, 200))
        draw.line([x + 8, y + s - 5, x + 8, y + s - 2], fill=BLUE, width=2)
        draw.line([x + 16, y + s - 5, x + 16, y + s - 2], fill=BLUE, width=2)
        draw.line([x + 24, y + s - 5, x + 24, y + s - 2], fill=BLUE, width=2)
    elif kind == "plane":
        draw.polygon([(x + 4, y + s // 2), (x + s - 4, y + s // 2 - 4),
                      (x + s - 4, y + s // 2 + 4)], fill=NAVY)
        draw.polygon([(x + s // 2 - 4, y + 4), (x + s // 2 + 4, y + 4),
                      (x + s // 2, y + s // 2)], fill=NAVY)
        draw.polygon([(x + s // 2 - 4, y + s - 4), (x + s // 2 + 4, y + s - 4),
                      (x + s // 2, y + s // 2)], fill=NAVY)
    elif kind == "ban":
        draw.ellipse([x + 4, y + 4, x + s - 4, y + s - 4], outline=RED, width=3)
        draw.line([x + 7, y + s - 7, x + s - 7, y + 7], fill=RED, width=3)


GRID = [
    ("gavel", "SOUTH KOREA", "Court upholds ex-first lady's term",
     "Kim Keon Hee's 5-year term stands; 9 years in total."),
    ("mine", "STRAIT OF HORMUZ", "Tanker 'hit a sea mine', IRGC says",
     "Iran's claim is unverified; shipping on alert."),
    ("flag", "ISRAEL", "Eisenkot back in race vs Netanyahu",
     "Ex-general rejoins the contest to unseat PM."),
    ("atom", "DENMARK-FRANCE", "Nuclear-deterrence pact signed",
     "Two allies sign a joint deterrence declaration."),
    ("bell", "NOBEL PRIZE", "Peace committee chair removed",
     "Frydnes ousted as Nobel Peace chair."),
    ("shield", "GAZA", "US: 500 troops ready in 60 days",
     "US general says force could deploy within weeks."),
    ("flame", "SAUDI BASE", "Houthi strike kills 4 officers",
     "Syrian officers dead, navy chief among them."),
    ("tower", "GERMANY", "Berlin summons Russian envoy",
     "Protest over damage to Kyiv embassy."),
    ("refinery", "UKRAINE", "Kyiv hits Taneco refinery",
     "Strike reaches oil plant in Tatarstan."),
    ("cloud", "CLIMATE", "El Nino to last through March",
     "WMO sees the warming pattern holding on."),
    ("plane", "VENEZUELA", "Gonzalez flies home at last",
     "Exiled leader returns after 2+ years away."),
    ("ban", "UNITED KINGDOM", "Ransom payments to be banned",
     "Hospitals, schools and councils barred from paying."),
]

STRIP = [
    ("MIGRANT BOAT", "UN fears hundreds dead after a boat runs aground off Mauritania."),
    ("GAZA STORMS", "Floods swamp 20,000 tents as winter storms hit Gaza."),
    ("US COURT", "Supreme Court split over assault-weapons bans."),
]


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    title_f = font(58)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 12), title, font=title_f, fill=(255, 255, 255))
    date_f = font(26)
    date = "THURSDAY 3 DECEMBER 2026"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 76), date, font=date_f, fill=(255, 120, 110))
    d.rectangle([16, 118, W - 16, 122], fill=RED)

    # ---- hero: Kyiv ----
    panel(d, [16, 134, W - 16, 372])
    draw_skyline(d, 28, 146, 470, 360)
    d.text((492, 150), "KYIV, UKRAINE", font=font(17), fill=RED)
    text_block(d, 492, 176, 500, "Strike hits shopping centre",
               font(30), "A Russian strike on the Obolon mall kills "
               "5 people and injures 36 in the capital.", font(18))

    # ---- two medium panels ----
    panel(d, [16, 384, 504, 542])
    draw_waves(d, 28, 396, 170, 530)
    d.text((184, 398), "NEPAL", font=font(16), fill=RED)
    text_block(d, 184, 422, 306, "3,915 flood missing declared dead",
               font(20), "The flood toll now stands at 5,366.",
               font(15))

    panel(d, [520, 384, W - 16, 542])
    draw_space(d, 532, 396, 674, 530)
    d.text((688, 398), "SPACE", font=font(16), fill=RED)
    text_block(d, 688, 422, 306, "Clipper swings past Earth",
               font(20), "NASA probe flies by at ~3,200 km, "
               "20:14 UTC.", font(15))

    # ---- grid of 12 stories ----
    gx, gy = 16, 554
    cw, ch, gap = 242, 104, 8
    for i, (kind, kicker, head, body) in enumerate(GRID):
        r, c = divmod(i, 4)
        x0 = gx + c * (cw + gap)
        y0 = gy + r * (ch + gap)
        panel(d, [x0, y0, x0 + cw, y0 + ch])
        pictogram(d, kind, x0 + cw - 38, y0 + 8)
        d.text((x0 + 8, y0 + 7), kicker, font=font(12), fill=RED)
        text_block(d, x0 + 8, y0 + 24, cw - 52, head, font(15), body, font(12))

    # ---- ALSO TODAY strip ----
    sy = 554 + 3 * ch + 2 * gap + 8
    panel(d, [16, sy, W - 16, sy + 84], fill=NAVY)
    d.text((28, sy + 8), "ALSO TODAY", font=font(17), fill=(255, 120, 110))
    col_w = (W - 32 - 24) // 3
    for i, (kick, text) in enumerate(STRIP):
        cx = 28 + i * col_w
        d.text((cx, sy + 32), kick, font=font(13), fill=(255, 210, 100))
        for j, line in enumerate(wrap(d, text, font(12), col_w - 16)):
            d.text((cx, sy + 50 + j * 15), line, font=font(12), fill=(255, 255, 255))

    # ---- footer ----
    fy = sy + 84 + 10
    foot = "Every story above was first reported on Thursday 3 December 2026."
    fw = d.textlength(foot, font=font(15))
    d.text(((W - fw) / 2, fy), foot, font=font(15), fill=(80, 80, 80))

    img.save(out, "PNG", optimize=True)
    print("wrote", out)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Draw the front page of 'The World Today' for Thursday 3 December 2026.

Every letter, panel and pictogram is drawn programmatically with Pillow.
No photos, no external assets, no network, no randomness and no
timestamps, so running this twice writes byte-identical output.

Usage:  python3 generate_image.py [output-path]
Default output is entry.png next to this file.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
GREY = (110, 108, 100)
LINE = (180, 172, 150)
PANEL_BG = (255, 252, 245)
HERO_BG = (255, 250, 238)
SKY = (214, 226, 235)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit in width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None):
    """Draw lines starting at (x, y); returns the y after the last line."""
    lh = leading if leading else int(fnt.size * 1.22)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- masthead
def draw_masthead(draw):
    cx, cy, r = 66, 58, 25
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=BLUE, width=3)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=BLUE, width=2)
    draw.line([(cx - r, cy), (cx + r, cy)], fill=BLUE, width=2)
    draw.line([(cx - r + 6, cy - 14), (cx + r - 6, cy - 14)], fill=BLUE, width=2)
    draw.line([(cx - r + 6, cy + 14), (cx + r - 6, cy + 14)], fill=BLUE, width=2)

    title = "THE WORLD TODAY"
    f_title = SERIF_B(54)
    tw = draw.textlength(title, font=f_title)
    draw.text(((W - tw) / 2 + 14, 24), title, font=f_title, fill=INK)
    rule(draw, 24, 96, 1000, width=3)
    rule(draw, 24, 101, 1000, width=1)

    f_date = SANS_B(21)
    date = "THURSDAY  3  DECEMBER  2026"
    dw = draw.textlength(date, font=f_date)
    draw.text(((W - dw) / 2, 110), date, font=f_date, fill=RED)

    f_tag = SANS(12)
    tag = "One day. One page. Every story first reported on 3 December 2026."
    tgw = draw.textlength(tag, font=f_tag)
    draw.text(((W - tgw) / 2, 138), tag, font=f_tag, fill=GREY)


# ---------------------------------------------------------------- pictograms
def icon_blast(draw, x, y, s, ink=RED):
    # starburst explosion
    pts = []
    import math
    for i in range(16):
        ang = i * math.pi / 8
        rr = s * 0.5 if i % 2 == 0 else s * 0.22
        pts.append((x + s * 0.5 + rr * math.cos(ang),
                    y + s * 0.5 + rr * math.sin(ang)))
    draw.polygon(pts, fill=ink)


def icon_wave(draw, x, y, s, ink=BLUE):
    for i, yy in enumerate((0.25, 0.50, 0.75)):
        draw.arc([x, y + s * yy - s * 0.12, x + s, y + s * yy + s * 0.12],
                 start=180, end=360, fill=ink, width=3)


def icon_sat(draw, x, y, s, ink=INK):
    draw.rectangle([x + s * 0.35, y + s * 0.35, x + s * 0.65, y + s * 0.65],
                   outline=ink, width=3)
    draw.rectangle([x, y + s * 0.42, x + s * 0.32, y + s * 0.58], fill=BLUE)
    draw.rectangle([x + s * 0.68, y + s * 0.42, x + s, y + s * 0.58], fill=BLUE)
    draw.line([(x + s * 0.50, y + s * 0.65), (x + s * 0.50, y + s * 0.90)],
              fill=ink, width=3)
    draw.arc([x + s * 0.30, y + s * 0.75, x + s * 0.70, y + s, ],
             start=0, end=180, fill=RED, width=3)


def icon_gavel(draw, x, y, s, ink=INK):
    draw.line([(x + s * 0.15, y + s * 0.75), (x + s * 0.85, y + s * 0.25)],
              fill=ink, width=4)
    draw.rectangle([x + s * 0.60, y + s * 0.02, x + s * 0.95, y + s * 0.28],
                   fill=ink)
    draw.rectangle([x + s * 0.05, y + s * 0.55, x + s * 0.40, y + s * 0.80],
                   fill=ink)
    draw.line([(x + s * 0.10, y + s * 0.92), (x + s * 0.90, y + s * 0.92)],
              fill=RED, width=4)


def icon_tanker(draw, x, y, s, ink=INK):
    draw.polygon([(x, y + s * 0.50), (x + s * 0.95, y + s * 0.50),
                  (x + s * 0.82, y + s * 0.80), (x + s * 0.10, y + s * 0.80)],
                 outline=ink, width=3)
    draw.rectangle([x + s * 0.12, y + s * 0.28, x + s * 0.30, y + s * 0.50],
                   outline=ink, width=2)
    draw.rectangle([x + s * 0.34, y + s * 0.28, x + s * 0.52, y + s * 0.50],
                   outline=ink, width=2)
    draw.rectangle([x + s * 0.56, y + s * 0.28, x + s * 0.74, y + s * 0.50],
                   outline=ink, width=2)
    draw.polygon([(x + s * 0.80, y + s * 0.02), (x + s * 0.70, y + s * 0.28),
                  (x + s * 0.92, y + s * 0.28)], fill=RED)
    draw.arc([x, y + s * 0.82, x + s * 0.30, y + s], start=180, end=360,
             fill=BLUE, width=3)
    draw.arc([x + s * 0.35, y + s * 0.82, x + s * 0.65, y + s],
             start=180, end=360, fill=BLUE, width=3)
    draw.arc([x + s * 0.70, y + s * 0.82, x + s, y + s], start=180,
             end=360, fill=BLUE, width=3)


def icon_ballot(draw, x, y, s, ink=RED):
    draw.rectangle([x, y + s * 0.42, x + s, y + s * 0.95], outline=ink, width=3)
    draw.line([(x + s * 0.08, y + s * 0.42), (x + s * 0.92, y + s * 0.42)],
              fill=ink, width=3)
    draw.rectangle([x + s * 0.38, y + s * 0.10, x + s * 0.62, y + s * 0.42],
                   outline=ink, width=3)
    draw.line([(x + s * 0.22, y + s * 0.68), (x + s * 0.42, y + s * 0.86),
               (x + s * 0.78, y + s * 0.52)], fill=ink, width=3)


def icon_shield(draw, x, y, s, ink=INK):
    draw.polygon([(x + s * 0.10, y + s * 0.05), (x + s * 0.90, y + s * 0.05),
                  (x + s * 0.90, y + s * 0.50), (x + s * 0.50, y + s * 0.95),
                  (x + s * 0.10, y + s * 0.50)], outline=ink, width=3)
    draw.line([(x + s * 0.50, y + s * 0.25), (x + s * 0.50, y + s * 0.55)],
              fill=RED, width=4)
    draw.ellipse([x + s * 0.44, y + s * 0.66, x + s * 0.56, y + s * 0.78],
                 fill=RED)


def icon_medal(draw, x, y, s, ink=INK):
    draw.ellipse([x + s * 0.20, y + s * 0.35, x + s * 0.80, y + s * 0.95],
                 outline=ink, width=3)
    draw.line([(x + s * 0.35, y + s * 0.05), (x + s * 0.45, y + s * 0.40)],
              fill=RED, width=4)
    draw.line([(x + s * 0.65, y + s * 0.05), (x + s * 0.55, y + s * 0.40)],
              fill=RED, width=4)
    draw.ellipse([x + s * 0.42, y + s * 0.55, x + s * 0.58, y + s * 0.71],
                 fill=RED)


def icon_tent(draw, x, y, s, ink=INK):
    draw.polygon([(x + s * 0.05, y + s * 0.85), (x + s * 0.50, y + s * 0.10),
                  (x + s * 0.95, y + s * 0.85)], outline=ink, width=3)
    draw.polygon([(x + s * 0.38, y + s * 0.85), (x + s * 0.50, y + s * 0.50),
                  (x + s * 0.62, y + s * 0.85)], fill=RED)
    draw.line([(x + s * 0.05, y + s * 0.85), (x + s * 0.95, y + s * 0.85)],
              fill=ink, width=3)


def icon_missile(draw, x, y, s, ink=INK):
    draw.line([(x + s * 0.15, y + s * 0.85), (x + s * 0.75, y + s * 0.25)],
              fill=ink, width=4)
    draw.polygon([(x + s * 0.75, y + s * 0.25), (x + s * 0.95, y + s * 0.05),
                  (x + s * 0.95, y + s * 0.35)], fill=RED)
    draw.polygon([(x + s * 0.30, y + s * 0.70), (x + s * 0.15, y + s * 0.95),
                  (x + s * 0.50, y + s * 0.80)], fill=ink)


def icon_letter(draw, x, y, s, ink=INK):
    draw.rectangle([x + s * 0.05, y + s * 0.20, x + s * 0.95, y + s * 0.85],
                   outline=ink, width=3)
    draw.line([(x + s * 0.05, y + s * 0.20), (x + s * 0.50, y + s * 0.58)],
              fill=ink, width=3)
    draw.line([(x + s * 0.95, y + s * 0.20), (x + s * 0.50, y + s * 0.58)],
              fill=ink, width=3)
    draw.line([(x + s * 0.30, y + s * 0.70), (x + s * 0.70, y + s * 0.70)],
              fill=RED, width=3)


def icon_flame(draw, x, y, s, ink=INK):
    draw.polygon([(x + s * 0.50, y + s * 0.02), (x + s * 0.85, y + s * 0.45),
                  (x + s * 0.95, y + s * 0.70), (x + s * 0.75, y + s * 0.95),
                  (x + s * 0.25, y + s * 0.95), (x + s * 0.05, y + s * 0.70),
                  (x + s * 0.15, y + s * 0.45)], outline=ink, width=3)
    draw.polygon([(x + s * 0.50, y + s * 0.40), (x + s * 0.68, y + s * 0.62),
                  (x + s * 0.60, y + s * 0.85), (x + s * 0.40, y + s * 0.85),
                  (x + s * 0.32, y + s * 0.62)], fill=RED)


def icon_sun(draw, x, y, s, ink=INK):
    draw.ellipse([x + s * 0.25, y + s * 0.25, x + s * 0.75, y + s * 0.75],
                 fill=RED, outline=ink, width=2)
    for i in range(8):
        import math
        ang = i * math.pi / 4
        x0 = x + s * 0.5 + s * 0.42 * math.cos(ang)
        y0 = y + s * 0.5 + s * 0.42 * math.sin(ang)
        x1 = x + s * 0.5 + s * 0.50 * math.cos(ang)
        y1 = y + s * 0.5 + s * 0.50 * math.sin(ang)
        draw.line([(x0, y0), (x1, y1)], fill=ink, width=3)


def icon_plane(draw, x, y, s, ink=INK):
    draw.polygon([(x + s * 0.05, y + s * 0.55), (x + s * 0.90, y + s * 0.30),
                  (x + s * 0.98, y + s * 0.42), (x + s * 0.45, y + s * 0.62)],
                 fill=ink)
    draw.polygon([(x + s * 0.42, y + s * 0.48), (x + s * 0.55, y + s * 0.20),
                  (x + s * 0.68, y + s * 0.48)], fill=ink)
    draw.polygon([(x + s * 0.55, y + s * 0.60), (x + s * 0.70, y + s * 0.82),
                  (x + s * 0.78, y + s * 0.58)], fill=ink)


def icon_lock(draw, x, y, s, ink=INK):
    draw.arc([x + s * 0.25, y + s * 0.05, x + s * 0.75, y + s * 0.55],
             start=180, end=360, fill=ink, width=4)
    draw.rectangle([x + s * 0.12, y + s * 0.45, x + s * 0.88, y + s * 0.95],
                   outline=ink, width=3)
    draw.ellipse([x + s * 0.44, y + s * 0.58, x + s * 0.56, y + s * 0.70],
                 fill=RED)
    draw.line([(x + s * 0.50, y + s * 0.70), (x + s * 0.50, y + s * 0.82)],
              fill=RED, width=3)


# ---------------------------------------------------------------- stories
# (num, kicker, headline, body, icon)
HERO = (
    1, "KYIV  ·  WAR IN UKRAINE",
    "Russian strike hits Kyiv mall: 5 killed, 36 hurt",
    "A Russian strike hit the roof of a shopping centre in Kyiv's Obolon "
    "district on Thursday morning, setting it ablaze. Mayor Vitali "
    "Klitschko said five people were killed and 36 injured. Across Ukraine, "
    "24 people were killed in Russian attacks that day, officials said.",
    icon_blast,
    "5 killed · 36 injured · 3rd straight day of strikes on Kyiv",
)

MEDIUM = [
    (2, "NEPAL  ·  DISASTER",
     "Nepal declares 3,915 flood missing dead",
     "Nepal declared dead 3,915 people missing since August's glacier "
     "floods, taking the toll to 5,366 — the country's worst disaster "
     "since the 2015 earthquake. Families can now claim death certificates.",
     icon_wave),
    (3, "SPACE  ·  NASA",
     "Clipper swings past Earth on way to Jupiter",
     "NASA's Europa Clipper flew about 3,200 km past Earth at 20:14 UTC "
     "for a gravity assist on its 1.8-billion-mile trip to Jupiter, where "
     "it will arrive in April 2030 to study the icy moon Europa.",
     icon_sat),
]

PANELS = [
    (4, "SEOUL", "Ex-first lady's nine years confirmed",
     "South Korea's top court upheld Kim Keon Hee's five-year term for "
     "luxury gifts taken for favours. With a four-year term upheld last "
     "month, she faces nine years.", icon_gavel),
    (5, "HORMUZ", "Tanker 'hit mine' in the strait",
     "Iran's Guards say a tanker exploded and caught fire after hitting a "
     "sea mine in the Strait of Hormuz. No vessel was named and the claim "
     "is unverified.", icon_tanker),
    (6, "JERUSALEM", "Eisenkot path to oust Netanyahu",
     "Israel's PM-elect Gadi Eisenkot is back on track to unseat Netanyahu "
     "after allied lawmakers broke ranks over a coalition relying on Arab "
     "parties.", icon_ballot),
    (7, "COPENHAGEN", "Denmark, France eye nuclear pact",
     "Denmark's PM meets Emmanuel Macron to sign a declaration on nuclear-"
     "deterrence cooperation, citing Russian sabotage and cyberattacks in "
     "Europe.", icon_shield),
    (8, "OSLO", "Nobel Peace Prize chair ousted",
     "Jorgen Watne Frydnes, head of the Nobel Peace Prize committee, was "
     "removed from his post by Norway's governing Labour party.",
     icon_medal),
    (9, "GAZA", "500 troops 'could deploy in 60 days'",
     "A US general said about 500 troops could deploy to Gaza within 60 "
     "days as part of an international stabilisation force.",
     icon_tent),
    (10, "RIYADH", "Houthi strike kills 4 Syrian officers",
     "Four Syrian officers, including the navy commander, were killed in a "
     "Houthi strike on a Saudi military base, officials said.",
     icon_missile),
    (11, "BERLIN", "Germany summons Russia envoy",
     "Berlin summoned Russia's ambassador after its Kyiv embassy was "
     "damaged in Wednesday's Russian bombardment of the capital.",
     icon_letter),
    (12, "TATARSTAN", "Ukraine hits refinery 1,000 km away",
     "Ukraine says it struck the Taneco oil refinery in Tatarstan, over "
     "1,000 km from the front. Moscow says it shot down hundreds of "
     "drones.", icon_flame),
    (13, "GENEVA", "El Nino to last into March",
     "The UN weather agency forecasts the record El Nino will last through "
     "March, with drought and floods to follow in its wake.",
     icon_sun),
    (14, "CARACAS", "Gonzalez flies home after exile",
     "Venezuela's opposition leader Edmundo Gonzalez flew home from Spain "
     "after more than two years in exile, to 'restore democratic "
     "institutions'.", icon_plane),
    (15, "LONDON", "UK to ban ransom payments",
     "Britain will ban hospitals, schools, councils and power firms from "
     "paying hackers' ransoms, and make big firms report attacks within "
     "72 hours.", icon_lock),
]

ALSO = ("ALSO TODAY — UN fears hundreds dead after a migrant boat ran aground "
        "off Mauritania · Gaza winter storms flood 20,000 tents · US "
        "Supreme Court divided over state assault-weapons bans")


# ---------------------------------------------------------------- drawing
def draw_hero(draw, x, y, w, h):
    num, kicker, headline, body, icon, key = HERO
    draw.rectangle([x, y, x + w, y + h], fill=HERO_BG, outline=INK, width=2)
    draw.rectangle([x, y, x + w, y + 26], fill=RED)
    f_kick = SANS_B(11)
    draw.text((x + 10, y + 6), f"{num}  ·  {kicker}", font=f_kick,
              fill=(255, 255, 255))
    f_date = SANS_B(11)
    date_txt = "3 DEC 2026"
    dtw = draw.textlength(date_txt, font=f_date)
    draw.text((x + w - 10 - dtw, y + 6), date_txt, font=f_date,
              fill=(255, 255, 255))

    # drawn scene: skyline under a smoke plume, right side of the panel
    sx, sy, sw, sh = x + w - 300, y + 36, 288, 96
    draw.rectangle([sx, sy, sx + sw, sy + sh], fill=SKY, outline=LINE, width=1)
    # buildings
    heights = [52, 70, 44, 78, 58, 66, 40]
    bx = sx + 8
    for hh in heights:
        bw = 34
        draw.rectangle([bx, sy + sh - hh, bx + bw, sy + sh],
                       fill=(120, 122, 128), outline=INK, width=1)
        for wy in range(sy + sh - hh + 6, sy + sh - 6, 10):
            for wx in range(bx + 5, bx + bw - 4, 9):
                draw.rectangle([wx, wy, wx + 4, wy + 4], fill=(247, 243, 234))
        bx += bw + 4
    # smoke plume above the tallest building
    draw.ellipse([sx + 150, sy + 2, sx + 190, sy + 30], fill=(90, 90, 92))
    draw.ellipse([sx + 168, sy - 6, sx + 208, sy + 22], fill=(70, 70, 72))
    draw.ellipse([sx + 190, sy + 4, sx + 224, sy + 30], fill=(100, 100, 102))
    icon(draw, sx + 232, sy + 8, 44)

    ty = y + 36
    f_head = SERIF_B(30)
    ty = text_block(draw, x + 12, ty,
                    wrap(draw, headline, f_head, w - 330), f_head, leading=35)
    ty += 6
    f_body = SANS(13)
    ty = text_block(draw, x + 12, ty,
                    wrap(draw, body, f_body, w - 330), f_body, leading=17)
    # key figures strip
    band_y = y + h - 34
    rule(draw, x + 12, band_y - 6, x + w - 12, width=1, fill=LINE)
    f_key = SANS_B(13)
    draw.text((x + 12, band_y + 2), key, font=f_key, fill=BLUE)


def draw_medium(draw, x, y, w, h, story):
    num, kicker, headline, body, icon = story
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG, outline=INK, width=2)
    draw.rectangle([x, y, x + w, y + 24], fill=BLUE)
    f_kick = SANS_B(11)
    draw.text((x + 10, y + 5), f"{num}  ·  {kicker}", font=f_kick,
              fill=(255, 255, 255))
    draw.text((x + w - 62, y + 5), "3 DEC", font=SANS_B(10),
              fill=(255, 255, 255))
    icon(draw, x + w - 62, y + 34, 48)
    ty = y + 32
    f_head = SANS_B(18)
    ty = text_block(draw, x + 12, ty,
                    wrap(draw, headline, f_head, w - 84), f_head, leading=22)
    f_body = SANS(12)
    text_block(draw, x + 12, ty + 4,
               wrap(draw, body, f_body, w - 24), f_body, leading=16)


def draw_panel(draw, x, y, w, h, story):
    num, kicker, headline, body, icon = story
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG, outline=INK, width=1)
    f_kick = SANS_B(11)
    draw.text((x + 10, y + 6), f"{num} · {kicker}", font=f_kick, fill=RED)
    draw.text((x + w - 46, y + 6), "3 DEC", font=SANS_B(10), fill=GREY)
    icon(draw, x + w - 36, y + 20, 26)
    ty = y + 22
    f_head = SANS_B(13)
    ty = text_block(draw, x + 10, ty,
                    wrap(draw, headline, f_head, w - 52), f_head, leading=16)
    f_body = SANS(10)
    text_block(draw, x + 10, ty + 2,
               wrap(draw, body, f_body, w - 20), f_body, leading=13)


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)

    # hero: full width
    draw_hero(draw, 24, 162, 976, 216)

    # medium row: two panels
    mx, my, mw, mh = 24, 386, 484, 148
    for i, story in enumerate(MEDIUM):
        draw_medium(draw, mx + i * (mw + 8), my, mw, mh, story)

    # grid: 4 columns x 3 rows
    px, py, pw, ph = 24, 542, 238, 120
    for i, story in enumerate(PANELS):
        r, c = divmod(i, 4)
        draw_panel(draw, px + c * (pw + 8), py + r * (ph + 8), pw, ph, story)

    # also strip
    ay = 930
    rule(draw, 24, ay, 1000, width=1, fill=LINE)
    f_a = SANS_B(11)
    text_block(draw, 24, ay + 6, wrap(draw, ALSO, f_a, 976), f_a, leading=14)

    # footer
    fy = 968
    rule(draw, 24, fy, 1000, width=2)
    f_f = SANS(11)
    foot = ("DATE CHECK — Every story on this page was first reported on "
            "Thursday 3 December 2026, in at least one time zone. Figures "
            "are as reported; claims are labelled as claims. Sources: "
            "SOURCES.md")
    text_block(draw, 24, fy + 6, wrap(draw, foot, f_f, 976), f_f, leading=14)
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = draw_page()
    img.save(out, format="PNG")
    print(f"wrote {out} {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()

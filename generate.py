#!/usr/bin/env python3
"""Generate the one-image world-news summary for Sunday 29 November 2026.

Deterministic: pure PIL drawing from fixed data, no network, no randomness.
Output: assets/news-2026-11-29.png (1024x1024).
"""
from PIL import Image, ImageDraw, ImageFont
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "news-2026-11-29.png")

SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"

W = H = 1024
PAPER = (247, 244, 238)
NAVY = (13, 33, 55)
RED = (178, 34, 34)
INK = (24, 26, 30)
GREY = (92, 96, 104)
CARD = (255, 255, 255)
CARD_LINE = (214, 208, 196)

def F(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

M = 28            # page margin
CW = W - 2 * M    # content width = 968

# ---------- masthead ----------
d.rectangle([0, 0, W, 118], fill=NAVY)
d.rectangle([0, 118, W, 124], fill=RED)
d.text((M, 18), "THE WORLD IN ONE DAY", font=F(SERIF_B, 47), fill=(255, 255, 255))
d.text((M, 76), "GLOBAL NEWS SUMMARY  •  ONE IMAGE, THE WHOLE DAY",
       font=F(SANS_B, 16), fill=(168, 188, 210))
date_txt = "SUNDAY"
date2_txt = "29 NOV 2026"
d.text((W - M - d.textlength(date_txt, font=F(SANS_B, 21)), 26), date_txt,
       font=F(SANS_B, 21), fill=(255, 255, 255))
d.text((W - M - d.textlength(date2_txt, font=F(SANS_B, 21)), 54), date2_txt,
       font=F(SANS_B, 21), fill=(255, 255, 255))
d.text((W - M - d.textlength("14 STORIES TODAY", font=F(SANS_B, 15)), 86),
       "14 STORIES TODAY", font=F(SANS_B, 15), fill=(240, 178, 90))

def chip(x, y, text, color, font_size=13):
    f = F(SANS_B, font_size)
    w_ = d.textlength(text, font=f) + 16
    d.rounded_rectangle([x, y, x + w_, y + 22], radius=4, fill=color)
    d.text((x + 8, y + 4), text, font=f, fill=(255, 255, 255))
    return w_

# ---------- lead story ----------
LY = 140
LH = 128
d.rounded_rectangle([M, LY, M + CW, LY + LH], radius=8, fill=CARD, outline=CARD_LINE, width=1)
d.rectangle([M, LY, M + 6, LY + LH], fill=RED)
x = M + 22
chip(x, LY + 14, "TOP STORY — ELECTION", RED)
d.text((x, LY + 44), "Spain swings right: PP and Vox win majority, Sánchez era ends",
       font=F(SANS_B, 27), fill=INK)
lead_detail = ("Madrid — Voters in Sunday's snap election handed Spain's conservative People's Party "
               "and the far-right Vox a combined majority. Prime Minister Pedro Sánchez conceded "
               "defeat, closing his eight years in power; coalition talks come next.")
for i, line in enumerate(wrap(d, lead_detail, F(SANS, 16), CW - 44)):
    d.text((x, LY + 82 + i * 20), line, font=F(SANS, 16), fill=GREY)

# ---------- grid ----------
stories = [
    ("WAR", (178, 34, 34), "Ukraine — Russia",
     "Russia downs 1,246 drones in one night",
     "Moscow reports one of the war's biggest drone barrages intercepted; strikes across Ukraine kill at least 9."),
    ("DEFENSE", (180, 83, 9), "Saudi Arabia — Pakistan",
     "Pakistan sends troops to Saudi Arabia",
     "Deployment follows Houthi attacks on Jeddah and Saudi energy sites, under a pact treating an attack on one as an attack on all."),
    ("DISASTER", (194, 65, 12), "Afghanistan",
     "School blast kills 10, wounds 110",
     "An explosion tore through a school in eastern Afghanistan, killing 10 people and injuring about 110, many of them pupils."),
    ("DISASTER", (194, 65, 12), "United States — California",
     "M5.0 quake, 90+ aftershocks rattle LA",
     "An offshore quake near Manhattan Beach set off more than 90 aftershocks across the Los Angeles area; inspections continue."),
    ("POLITICS", (29, 78, 216), "Israel — Jerusalem",
     "Netanyahu's rotation offer rebuffed",
     "Netanyahu offered rival Gadi Eisenkot the premiership first in a unity rotation deal; Eisenkot ended the talks on Sunday."),
    ("HEALTH", (15, 118, 110), "World — WHO",
     "Measles deaths at record low, WHO warns",
     "Global measles deaths fell to a historic low, but the WHO says the fight is faltering as cases resurge: 'It is back.'"),
    ("ECONOMY", (21, 128, 61), "United States — Banking",
     "Biggest US bank failure since 2024",
     "Regulators seized United Fidelity Bank; its 22 branches in four states and the US Virgin Islands pass to First Citizens Bank."),
    ("TECH", (109, 40, 217), "SpaceX — Starlink",
     "SpaceX denies Iran-Starlink report",
     "SpaceX called a Washington Post report that Iran used Starlink against US forces 'patently false' and demanded a retraction."),
    ("US NEWS", (13, 33, 55), "United States — Washington",
     "Congress faces Dec 11 funding deadline",
     "Lawmakers return with 12 days to fund the government, as Thanksgiving travel peaks: 3M+ airport screenings expected Sunday."),
]

GX, GY = M, 284
GAP = 14
COLW = (CW - 2 * GAP) // 3          # 313
ROWH = 196

for idx, (cat, color, place, head, detail) in enumerate(stories):
    cx = GX + (idx % 3) * (COLW + GAP)
    cy = GY + (idx // 3) * (ROWH + GAP)
    d.rounded_rectangle([cx, cy, cx + COLW, cy + ROWH], radius=8, fill=CARD,
                        outline=CARD_LINE, width=1)
    d.rectangle([cx, cy, cx + COLW, cy + 5], fill=color)
    px = cx + 14
    chip(px, cy + 16, cat, color)
    d.text((px, cy + 46), place.upper(), font=F(SANS_B, 12), fill=GREY)
    hy = cy + 66
    for line in wrap(d, head, F(SANS_B, 19), COLW - 28):
        d.text((px, hy), line, font=F(SANS_B, 19), fill=INK)
        hy += 24
    dy = hy + 4
    for line in wrap(d, detail, F(SANS, 14), COLW - 28):
        d.text((px, dy), line, font=F(SANS, 14), fill=GREY)
        dy += 18

# ---------- also today strip ----------
briefs = [
    ("PERU FLOODS", "Waist-high water swamps streets; residents lose everything"),
    ("BANGLADESH", "One killed in clashes ahead of ex-PM Hasina's avowed return"),
    ("STRAIT OF HORMUZ", "Iran says two tankers struck mines amid US blockade"),
    ("FOOTBALL", "Brentford rout Manchester United 4-0 at Old Trafford"),
]
BY = GY + 3 * ROWH + 2 * GAP + 12          # 912
d.rounded_rectangle([M, BY, M + CW, BY + 62], radius=8, fill=(230, 234, 239))
d.text((M + 14, BY + 5), "ALSO TODAY", font=F(SANS_B, 13), fill=NAVY)
for i, (tag, txt) in enumerate(briefs):
    bx = M + 14 + (i % 2) * ((CW - 28) // 2)
    by = BY + 25 + (i // 2) * 19
    d.text((bx, by), tag + " — ", font=F(SANS_B, 13), fill=RED)
    d.text((bx + d.textlength(tag + " — ", font=F(SANS_B, 13)), by), txt,
           font=F(SANS, 13), fill=INK)

# ---------- footer ----------
FY = BY + 68
d.line([M, FY, M + CW, FY], fill=CARD_LINE, width=1)
d.text((M, FY + 7),
       "Sources: Anadolu Agency • AP via Russell Record • CNA • SCMP • NDTV • Japan Times • OneTurn News — every story dated 29 Nov 2026.",
       font=F(SANS, 12), fill=GREY)
d.text((M, FY + 25),
       "Politics, war, disaster, health, economy, tech and sport — the day the world made headlines, on one page.",
       font=F(SANS, 12), fill=GREY)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, "PNG", optimize=True)
print(OUT, os.path.getsize(OUT), "bytes")

#!/usr/bin/env python3
"""Two-column broadsheet front page: Sunday 29 November 2026 world news.
Renders entry.png (1024x1024, deterministic, PIL build-time only)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
NAVY = (13, 38, 68)
INK = (22, 22, 22)
PAPER = (250, 247, 238)
CREAM = (244, 238, 224)
RED = (178, 32, 32)
DARKRED = (140, 20, 20)
BLUE = (24, 84, 160)
TEAL = (0, 110, 70)
ORANGE = (176, 106, 0)
GREY = (110, 110, 110)
SKY = (186, 216, 235)
SEA = (178, 208, 228)
LAND = (232, 214, 176)

FDIR = "/usr/share/fonts/truetype/dejavu"


def F(sz, bold=False, serif=False, italic=False):
    if serif and italic:
        p = os.path.join(FDIR, "DejaVuSerif-Italic.ttf")
    elif serif and bold:
        p = os.path.join(FDIR, "DejaVuSerif-Bold.ttf")
    elif serif:
        p = os.path.join(FDIR, "DejaVuSerif.ttf")
    elif bold:
        p = os.path.join(FDIR, "DejaVuSans-Bold.ttf")
    else:
        p = os.path.join(FDIR, "DejaVuSans.ttf")
    try:
        return ImageFont.truetype(p, sz)
    except OSError:
        return ImageFont.load_default()


def wrap(d, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(d, xy, s, font, fill=INK, anchor="la"):
    d.text(xy, s, font=font, fill=fill, anchor=anchor)


def pill(d, x, y, label, font, fg=(255, 255, 255), bg=NAVY, pad=7, h=18):
    w = d.textlength(label, font=font) + pad * 2
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=bg)
    d.text((x + pad, y + h / 2), label, font=font, fill=fg, anchor="lm")
    return x + w


BADGE = {"OFFICIAL": (0, 110, 70), "CONFIRMED": (20, 80, 160),
         "REPORTED": (176, 106, 0), "CLAIM": (178, 32, 32)}


def badge(d, x, y, label, font):
    bg = BADGE[label]
    w = d.textlength(label, font=font) + 10
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=bg)
    d.text((x + 5, y + 7.5), label, font=font, fill=(255, 255, 255), anchor="lm")
    return x + w


def numdot(d, x, y, n, r=9):
    d.ellipse([x - r, y - r, x + r, y + r], fill=NAVY, outline=(255, 255, 255), width=1)
    d.text((x, y), str(n), font=F(11, bold=True), fill=(255, 255, 255), anchor="mm")


# ---------------- mini scenes (each draws inside box x,y,w,h) ----------------

def scene(d, kind, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    if kind == "hormuz":
        d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(38, 90, 140))
        for i, sx in enumerate((0.08, 0.42, 0.72)):
            bx = x + w * sx
            d.rectangle([bx, y + h * 0.42, bx + w * 0.2, y + h * 0.55], fill=(40, 40, 40))
            d.rectangle([bx + w * 0.07, y + h * 0.30, bx + w * 0.13, y + h * 0.42], fill=(40, 40, 40))
            d.ellipse([bx + w * 0.24, y + h * 0.60, bx + w * 0.30, y + h * 0.66], fill=(255, 120, 40))
        d.ellipse([x + w * 0.30, y + h * 0.12, x + w * 0.38, y + h * 0.22], fill=(255, 200, 60))
    elif kind == "kyiv":
        d.rectangle([x, y + h * 0.5, x + w, y + h * 0.5 + 3], fill=(0, 90, 170))
        d.rectangle([x, y + h * 0.5 + 3, x + w, y + h], fill=(255, 210, 0))
        d.rectangle([x + w * 0.10, y + h * 0.55, x + w * 0.90, y + h], fill=(120, 110, 100))
        for cx in (0.22, 0.5, 0.78):
            d.rectangle([x + w * cx - 3, y + h * 0.62, x + w * cx + 3, y + h * 0.92], fill=(60, 55, 50))
        d.polygon([(x + w * 0.42, y + h * 0.10), (x + w * 0.58, y + h * 0.10),
                   (x + w * 0.50, y + h * 0.30)], fill=(255, 255, 255))
        d.ellipse([x + w * 0.44, y + h * 0.28, x + w * 0.56, y + h * 0.40], fill=(255, 255, 255))
    elif kind == "shenzhou":
        d.rectangle([x, y, x + w, y + h], fill=(16, 24, 52))
        for sx, sy in ((0.15, 0.15), (0.8, 0.1), (0.6, 0.3), (0.3, 0.08)):
            d.ellipse([x + w * sx, y + h * sy, x + w * sx + 3, y + h * sy + 3], fill=(255, 255, 255))
        d.ellipse([x + w * 0.72, y + h * 0.10, x + w * 0.90, y + h * 0.30], fill=(240, 240, 220))
        d.pieslice([x + w * 0.22, y + h * 0.05, x + w * 0.78, y + h * 0.55], 180, 360, fill=(255, 90, 40))
        d.line([x + w * 0.32, y + h * 0.32, x + w * 0.40, y + h * 0.55], fill=(255, 255, 255), width=2)
        d.line([x + w * 0.68, y + h * 0.32, x + w * 0.60, y + h * 0.55], fill=(255, 255, 255), width=2)
        d.rounded_rectangle([x + w * 0.36, y + h * 0.55, x + w * 0.64, y + h * 0.82], radius=6, fill=(200, 200, 200))
        d.rectangle([x, y + h * 0.86, x + w, y + h], fill=(90, 70, 50))
    elif kind == "bern":
        d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(90, 140, 90))
        d.rectangle([x + w * 0.12, y + h * 0.30, x + w * 0.88, y + h * 0.66], fill=(220, 210, 190))
        d.polygon([(x + w * 0.06, y + h * 0.32), (x + w * 0.50, y + h * 0.08), (x + w * 0.94, y + h * 0.32)], fill=(150, 40, 40))
        for cx in (0.25, 0.5, 0.75):
            d.rectangle([x + w * cx - 3, y + h * 0.40, x + w * cx + 3, y + h * 0.62], fill=(255, 255, 255))
        d.rectangle([x + w * 0.62, y + h * 0.55, x + w * 0.90, y + h * 0.90], fill=(30, 60, 120))
        d.line([x + w * 0.66, y + h * 0.72, x + w * 0.72, y + h * 0.80, x + w * 0.84, y + h * 0.62], fill=(255, 255, 255), width=3)
    elif kind == "jerusalem":
        d.rectangle([x, y + h * 0.60, x + w, y + h], fill=(200, 180, 140))
        d.rectangle([x + w * 0.08, y + h * 0.45, x + w * 0.38, y + h * 0.72], fill=(235, 220, 190))
        d.rectangle([x + w * 0.55, y + h * 0.38, x + w * 0.92, y + h * 0.72], fill=(220, 205, 170))
        d.pieslice([x + w * 0.60, y + h * 0.12, x + w * 0.86, y + h * 0.42], 180, 360, fill=(200, 160, 60))
        d.ellipse([x + w * 0.10, y + h * 0.10, x + w * 0.26, y + h * 0.28], fill=(255, 220, 120))
        d.rectangle([x + w * 0.42, y + h * 0.50, x + w * 0.50, y + h * 0.72], fill=(120, 90, 60))
    elif kind == "kohlu":
        d.polygon([(x, y + h), (x + w * 0.30, y + h * 0.15), (x + w * 0.55, y + h)], fill=(120, 100, 80))
        d.polygon([(x + w * 0.35, y + h), (x + w * 0.65, y + h * 0.05), (x + w * 0.95, y + h)], fill=(90, 75, 60))
        d.polygon([(x + w * 0.24, y + h * 0.15), (x + w * 0.30, y + h * 0.15), (x + w * 0.36, y + h * 0.15),
                   (x + w * 0.30, y + h * 0.30)], fill=(255, 255, 255))
        d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(70, 60, 45))
        d.rectangle([x + w * 0.15, y + h * 0.62, x + w * 0.55, y + h * 0.80], fill=(180, 60, 40))
        d.ellipse([x + w * 0.22, y + h * 0.80, x + w * 0.30, y + h * 0.88], fill=(30, 30, 30))
        d.ellipse([x + w * 0.44, y + h * 0.80, x + w * 0.52, y + h * 0.88], fill=(30, 30, 30))
    elif kind == "sudan":
        d.rectangle([x, y + h * 0.66, x + w, y + h], fill=(210, 180, 130))
        d.ellipse([x + w * 0.68, y + h * 0.08, x + w * 0.90, y + h * 0.32], fill=(255, 190, 60))
        d.rectangle([x + w * 0.08, y + h * 0.42, x + w * 0.42, y + h * 0.66], fill=(160, 140, 110))
        d.rectangle([x + w * 0.55, y + h * 0.50, x + w * 0.90, y + h * 0.68], fill=(140, 120, 95))
        d.rectangle([x + w * 0.18, y + h * 0.66, x + w * 0.72, y + h * 0.82], fill=(200, 60, 40))
        d.ellipse([x + w * 0.26, y + h * 0.82, x + w * 0.34, y + h * 0.90], fill=(30, 30, 30))
        d.ellipse([x + w * 0.58, y + h * 0.82, x + w * 0.66, y + h * 0.90], fill=(30, 30, 30))
    elif kind == "crete":
        d.rectangle([x, y + h * 0.45, x + w, y + h], fill=(40, 110, 170))
        d.rectangle([x, y + h * 0.45, x + w, y + h * 0.52], fill=(250, 230, 180))
        d.rectangle([x + w * 0.18, y + h * 0.55, x + w * 0.82, y + h * 0.72], fill=(120, 60, 30))
        for cx in (0.28, 0.42, 0.56, 0.70):
            d.ellipse([x + w * cx - 3, y + h * 0.44, x + w * cx + 3, y + h * 0.54], fill=(255, 200, 150))
        d.ellipse([x + w * 0.72, y + h * 0.10, x + w * 0.88, y + h * 0.28], fill=(255, 220, 120))
    elif kind == "bangladesh":
        d.rectangle([x, y + h * 0.60, x + w, y + h], fill=(110, 110, 110))
        d.rectangle([x + w * 0.06, y + h * 0.30, x + w * 0.40, y + h * 0.62], fill=(180, 150, 120))
        d.rectangle([x + w * 0.55, y + h * 0.22, x + w * 0.94, y + h * 0.62], fill=(150, 125, 100))
        for cx, cy, c in ((0.22, 0.68, (200, 60, 40)), (0.38, 0.70, (30, 80, 160)),
                          (0.55, 0.68, (0, 120, 70)), (0.72, 0.70, (220, 140, 0)),
                          (0.86, 0.68, (120, 40, 120))):
            d.ellipse([x + w * cx - 4, y + h * cy, x + w * cx + 4, y + h * cy + 8], fill=c)
            d.ellipse([x + w * cx - 3, y + h * cy - 6, x + w * cx + 3, y + h * cy], fill=(255, 210, 180))
    elif kind == "bologna":
        d.rectangle([x, y, x + w, y + h], fill=(30, 120, 60))
        d.rectangle([x + w * 0.08, y + h * 0.12, x + w * 0.92, y + h * 0.88], fill=(60, 160, 90),
                    outline=(255, 255, 255), width=2)
        d.line([x + w * 0.08, y + h * 0.50, x + w * 0.92, y + h * 0.50], fill=(255, 255, 255), width=2)
        d.ellipse([x + w * 0.42, y + h * 0.40, x + w * 0.58, y + h * 0.60], fill=(255, 230, 0))
        d.rectangle([x + w * 0.10, y + h * 0.14, x + w * 0.30, y + h * 0.22], fill=(255, 255, 255))
        d.text((x + w * 0.12, y + h * 0.16), "ITA 2-1", font=F(9, bold=True), fill=NAVY)
    elif kind == "quito":
        d.polygon([(x, y + h), (x + w * 0.30, y + h * 0.20), (x + w * 0.60, y + h)], fill=(90, 120, 80))
        d.polygon([(x + w * 0.40, y + h), (x + w * 0.70, y + h * 0.10), (x + w, y + h)], fill=(70, 95, 65))
        d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(200, 170, 130))
        d.rectangle([x + w * 0.30, y + h * 0.48, x + w * 0.70, y + h * 0.82], fill=(30, 60, 120))
        d.rectangle([x + w * 0.34, y + h * 0.42, x + w * 0.66, y + h * 0.50], fill=(60, 60, 60))
        d.line([x + w * 0.40, y + h * 0.62, x + w * 0.48, y + h * 0.72, x + w * 0.62, y + h * 0.54], fill=(255, 255, 255), width=3)
    elif kind == "canaveral":
        d.rectangle([x, y, x + w, y + h], fill=(20, 30, 60))
        for sx, sy in ((0.12, 0.12), (0.85, 0.08), (0.65, 0.25), (0.25, 0.30), (0.9, 0.45)):
            d.ellipse([x + w * sx, y + h * sy, x + w * sx + 3, y + h * sy + 3], fill=(255, 255, 255))
        d.polygon([(x + w * 0.50, y + h * 0.08), (x + w * 0.42, y + h * 0.30), (x + w * 0.58, y + h * 0.30)], fill=(200, 40, 40))
        d.rectangle([x + w * 0.42, y + h * 0.30, x + w * 0.58, y + h * 0.62], fill=(230, 230, 230))
        d.polygon([(x + w * 0.42, y + h * 0.50), (x + w * 0.32, y + h * 0.68), (x + w * 0.42, y + h * 0.62)], fill=(200, 40, 40))
        d.polygon([(x + w * 0.58, y + h * 0.50), (x + w * 0.68, y + h * 0.68), (x + w * 0.58, y + h * 0.62)], fill=(200, 40, 40))
        d.polygon([(x + w * 0.46, y + h * 0.62), (x + w * 0.50, y + h * 0.90), (x + w * 0.54, y + h * 0.62)], fill=(255, 150, 40))
        d.ellipse([x + w * 0.44, y + h * 0.36, x + w * 0.56, y + h * 0.48], fill=(40, 110, 200))


# ---------------- data ----------------
# n, place, region, topic, badge, headline, sub, source, callout, scene
CARDS = [
    (3, "Kyiv", "Eastern Europe", "DIPLOMACY", "CONFIRMED",
     "Zelensky offers a ceasefire on the current front line",
     "\u201cA very careful compromise,\u201d he says. About 08:00 UTC report.",
     "Al Jazeera · Kyiv Post", "CEASEFIRE OFFER", "kyiv"),
    (4, "Inner Mongolia", "Asia-Pacific", "SPACE", "OFFICIAL",
     "Shenzhou-23 lands with Pakistan's first astronaut",
     "189 days in orbit for two of the three crew. 21:21 UTC landing.",
     "Xinhua · CMSA · RTHK", "LANDED 21:21 UTC", "shenzhou"),
    (2, "Strait of Hormuz", "Middle East", "CONFLICT", "CLAIM",
     "Iran's Guards say 3 tankers hit mines in Hormuz",
     "Not verified: US says main lanes are clear. Sun 29 Nov.",
     "Tasnim · Al Jazeera · CENTCOM", "3 TANKERS, IRAN SAYS", "hormuz"),
    (5, "Bern", "Europe", "REFERENDUM", "OFFICIAL",
     "Swiss voters ease limits on arms exports",
     "54.3% yes in the national referendum. 11:00 UTC polls close.",
     "swissinfo · AFP", "54.3% YES", "bern"),
    (6, "Jerusalem", "Middle East", "SECURITY", "OFFICIAL",
     "Israel backs pilot deployment of Gaza stabilisation force",
     "Its task: disarm Hamas. Ben-Gvir votes no. Sun 29 Nov.",
     "France 24 · CNBC · Arab News", "PILOT APPROVED", "jerusalem"),
    (7, "Kohlu, Pakistan", "South Asia", "ATTACK", "CONFIRMED",
     "Gunmen kill 11 coal miners in Balochistan",
     "11 dead, taken from two trucks, police say. Sun 29 Nov.",
     "Reuters · Dawn · Arab News", "11 MINERS KILLED", "kohlu"),
    (8, "West Kordofan, Sudan", "Africa", "CONFLICT", "REPORTED",
     "Drone strikes kill 14 civilians in Sudan",
     "14 dead: 8 in a car, 6 in a restaurant. Sun 29 Nov.",
     "AFP · Sudan Tribune", "14 KILLED", "sudan"),
    (10, "Shariatpur, Bangladesh", "South Asia", "UNREST", "CONFIRMED",
     "Lockdown clashes kill 2 in Bangladesh",
     "2 dead as Awami League lockdown begins. Sun 29 Nov.",
     "Dhaka Tribune · TBS · ANI", "2 KILLED", "bangladesh"),
    (9, "Crete, Greece", "Europe", "MIGRATION", "OFFICIAL",
     "Crete sees 2,027 migrant arrivals in one day",
     "2,027 in 24 h, most this year, minister says. Sun 29 Nov.",
     "Kathimerini · AA · Greek Herald", "2,027 ARRIVALS", "crete"),
    (11, "Bologna, Italy", "Europe", "SPORT", "OFFICIAL",
     "Italy beat Spain to win a 4th straight Davis Cup",
     "Italy 2-1 Spain, their 4th title in a row. About 22:00 UTC title won.",
     "ITF · Tennis Majors", "ITALY 2-1 SPAIN", "bologna"),
    (12, "Quito, Ecuador", "Latin America", "ELECTION", "CONFIRMED",
     "Ecuador votes early for mayors; Quito mayor Mu\u00f1oz leads",
     "39.9% for Mu\u00f1oz; 79% of tallies counted. 22:00 UTC polls close.",
     "Primicias · Vistazo · Extra", "PARTIAL COUNT", "quito"),
    (13, "Cape Canaveral, USA", "North America", "SPACE", "OFFICIAL",
     "SpaceX launches Cygnus XL cargo ship to the ISS",
     "About 11,000 lb of cargo; due at ISS 1 Dec. 15:47 UTC launch.",
     "NASA · SpaceX · Space.com", "LAUNCHED 15:47 UTC", "canaveral"),
]

BRIEFS = [
    (14, "Kyiv: 101 of 140 Russian drones downed", "Air Force"),
    (15, "Ukraine: Russian strikes kill at least 3", "AP"),
    (16, "Moscow: says it downed 1,017 drones — CLAIM", "MoD"),
    (17, "Russia: drones hit a rubber factory", "Kyiv Independent"),
    (18, "Albania: second day of street clashes", "Euronews"),
    (19, "Moldova: Gagauzia elects a governor", "Moldova 1"),
    (20, "Vatican: Pope Leo XIV opens Advent", "Vatican News"),
    (21, "Football: Arsenal 2-2 Man City", "Premier League"),
    (22, "Rugby: France beat South Africa 40-34", "AP"),
    (23, "MotoGP: Fernandez wins in Valencia", "MotoGP"),
    (24, "Chess: Sindarov leads Gukesh 3-2 in Geneva", "FIDE"),
    (25, "Israel: Netanyahu-Eisenkot talks fail", "Reuters"),
    (26, "Riyadh: says it downed 3 missiles — CLAIM", "Coalition"),
    (27, "Pakistan: to send troops to Saudi Arabia", "AP"),
    (28, "Gulf: US says it hit Iran mine boat — CLAIM", "CENTCOM"),
    (29, "Iran: says US drone hit a fishing boat — CLAIM", "Xinhua"),
    (30, "Jordan: church attack toll rises to 10", "Petra"),
    (31, "OPEC+: puts off 2027 quotas until June", "OPEC"),
    (32, "Formula 1: Antonelli wins Qatar Grand Prix", "F1"),
    (33, "Kazakhstan: council elections, 58.6% turnout", "CEC"),
    (34, "Libya: recalls its ambassador to Ukraine", "AA"),
    (35, "Algeria: FLN leads local election results", "ANIE"),
    (36, "DR Congo: Ebola deaths pass 6,000", "AFP"),
    (37, "Karachi: building collapse toll rises to 16", "Dawn"),
    (38, "India: highway crash kills 13 pilgrims", "Police"),
    (39, "Seoul: Kim-Xi summit not confirmed", "Korea Times"),
    (40, "China: rocket puts 4 satellites in orbit", "Xinhua"),
    (41, "Cricket: NZ lead India by 243 runs", "Cricinfo"),
    (42, "United States: storms delay over 5,000 flights", "AP"),
    (43, "Skiing: Shiffrin's 100th slalom podium", "AP"),
]

REGIONS = [("Europe", 11), ("Middle East", 9), ("Eastern Europe", 5),
           ("South Asia", 4), ("Africa", 4), ("North America", 3),
           ("East Asia", 2), ("Asia-Pacific", 1), ("Latin America", 1),
           ("Central Asia", 1), ("Global", 1), ("Oceania", 1)]

KPI = [("186", "SEATS SPAIN"), ("3", "TANKERS HORMUZ"), ("1,246", "DRONES CLAIMED"),
       ("2,027", "ARRIVALS CRETE"), ("54.3%", "SWISS YES"), ("6,000", "EBOLA DEATHS")]

UTC = [("08:00", "Zelensky offer"), ("11:00", "Swiss polls shut"),
       ("15:47", "Cygnus launch"), ("19:00", "Spain polls shut"),
       ("21:21", "Shenzhou lands"), ("22:00", "Italy win · Ecuador shut")]


def draw_card(d, c, x, y, w, h):
    n, place, region, topic, bdg, head, sub, src, call, kind = c
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=(180, 170, 150), width=1)
    sw = 88
    scene(d, kind, x + 1, y + 1, sw - 1, h - 2)
    tx = x + sw + 7
    tw = w - sw - 12
    # number + place line
    numdot(d, tx + 8, y + 11, n, r=8)
    text(d, (tx + 20, y + 4), f"{place} · {region} · {topic}", F(9, bold=True), fill=RED)
    badge(d, x + w - 78, y + 4, bdg, F(8, bold=True))
    hl = wrap(d, head, F(12, bold=True), tw)
    yy = y + 17
    for ln in hl[:2]:
        text(d, (tx, yy), ln, F(12, bold=True))
        yy += 14
    text(d, (tx, yy + 1), sub, F(10), fill=(60, 60, 60))
    yy += 14
    text(d, (tx, yy + 1), src, F(9), fill=GREY)
    # callout chip bottom-right of text area
    cw = d.textlength(call, font=F(8, bold=True)) + 10
    d.rectangle([x + w - cw - 4, y + h - 15, x + w - 4, y + h - 3], fill=NAVY)
    d.text((x + w - cw / 2 - 4, y + h - 9), call, font=F(8, bold=True), fill=(255, 255, 255), anchor="mm")


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=(180, 170, 150), width=1)
    text(d, (x + 8, y + 4), "WHERE IT HAPPENED", F(11, bold=True), fill=NAVY)
    text(d, (x + w - 8, y + 4), "pins = picture numbers", F(9), fill=GREY, anchor="ra")
    mx, my, mw, mh = x + 6, y + 22, w - 12, h - 52
    d.rectangle([mx, my, mx + mw, my + mh], fill=SEA)
    # rough continents
    d.polygon([(mx + 8, my + 18), (mx + 62, my + 6), (mx + 118, my + 14), (mx + 108, my + 52),
               (mx + 70, my + 62), (mx + 30, my + 48)], fill=LAND)  # N America
    d.polygon([(mx + 78, my + 66), (mx + 112, my + 64), (mx + 118, my + 92), (mx + 96, my + mh - 4),
               (mx + 78, my + 88)], fill=LAND)  # S America
    d.polygon([(mx + 225, my + 10), (mx + 268, my + 6), (mx + 285, my + 22), (mx + 272, my + 40),
               (mx + 238, my + 38), (mx + 222, my + 24)], fill=LAND)  # Europe
    d.polygon([(mx + 232, my + 44), (mx + 282, my + 42), (mx + 292, my + 66), (mx + 272, my + mh - 6),
               (mx + 244, my + 82), (mx + 228, my + 62)], fill=LAND)  # Africa
    d.polygon([(mx + 288, my + 8), (mx + 470, my + 6), (mx + mw - 4, my + 30), (mx + 440, my + 62),
               (mx + 380, my + 66), (mx + 340, my + 52), (mx + 300, my + 40)], fill=LAND)  # Asia
    d.polygon([(mx + 420, my + 84), (mx + 462, my + 82), (mx + 466, my + 96), (mx + 424, my + 98)], fill=LAND)  # Australia
    pins = {1: (234, 40), 2: (306, 54), 3: (272, 22), 4: (396, 24), 5: (248, 28),
            6: (294, 50), 7: (332, 44), 8: (258, 70), 9: (264, 46), 10: (356, 52),
            11: (256, 38), 12: (84, 78), 13: (106, 42)}
    for n, (px, py) in pins.items():
        cx, cy = mx + px, my + py
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=RED, outline=(255, 255, 255), width=1)
        d.text((cx, cy), str(n), font=F(7, bold=True), fill=(255, 255, 255), anchor="mm")
    ly = y + h - 28
    text(d, (x + 8, ly), "1 Madrid · 2 Hormuz · 3 Kyiv · 4 Inner Mongolia · 5 Bern · 6 Jerusalem · 7 Kohlu",
         F(9), fill=(60, 60, 60))
    text(d, (x + 8, ly + 12), "8 West Kordofan · 9 Crete · 10 Shariatpur · 11 Bologna · 12 Quito · 13 Cape Canaveral",
         F(9), fill=(60, 60, 60))


def draw_hero(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=(180, 170, 150), width=1)
    numdot(d, x + 12, y + 12, 1, r=9)
    text(d, (x + 26, y + 5), "MADRID · EUROPE · ELECTION", F(10, bold=True), fill=RED)
    badge(d, x + w - 82, y + 5, "OFFICIAL", F(8, bold=True))
    # scene: parliament left, seat semicircle right
    sy, sh = y + 22, 48
    d.rectangle([x + 1, sy, x + w - 1, sy + sh], fill=SKY)
    # parliament
    bx = x + 14
    d.rectangle([bx, sy + 34, bx + 150, sy + sh - 2], fill=(225, 215, 195))
    d.polygon([(bx - 6, sy + 36), (bx + 75, sy + 12), (bx + 156, sy + 36)], fill=(150, 40, 40))
    for i in range(5):
        cx = bx + 18 + i * 28
        d.rectangle([cx, sy + 44, cx + 10, sy + sh - 2], fill=(255, 255, 255))
    d.rectangle([bx + 150, sy + 30, bx + 158, sy + sh - 2], fill=(200, 40, 40))
    d.rectangle([bx + 150, sy + 30, bx + 158, sy + 38], fill=(255, 210, 0))
    # seat semicircle (PP 132 blue, UPN 2 light blue, Vox 52 green, PSOE 116 red, Others 48 grey)
    cx, cy, r = x + w - 105, sy + sh, 46
    segs = [((24, 84, 160), 132), ((120, 180, 230), 2), ((0, 140, 80), 52),
            ((200, 40, 40), 116), ((150, 150, 150), 48)]
    a0 = 180.0
    for col, seats in segs:
        a1 = a0 + 180.0 * seats / 350.0
        d.pieslice([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=col)
        a0 = a1
    d.ellipse([cx - 16, cy - 28, cx + 16, cy + 4], fill=(255, 255, 255))
    d.text((cx, cy - 20), "186", font=F(13, bold=True), fill=NAVY, anchor="mm")
    d.text((cx, cy - 8), "of 350", font=F(7, bold=True), fill=NAVY, anchor="mm")
    # callout strip at bottom of scene
    d.rectangle([x + 1, sy + sh - 13, x + w - 1, sy + sh], fill=(20, 20, 20))
    text(d, (x + 8, sy + sh - 11), "Reports: turnout over 79%, highest since 1982",
         F(9, bold=True), fill=(255, 255, 255))
    ty = sy + sh + 6
    hl = wrap(d, "Spain's right wins 186 of 350 seats; S\u00e1nchez concedes", F(17, bold=True), w - 16)
    for ln in hl:
        text(d, (x + 8, ty), ln, F(17, bold=True), fill=NAVY)
        ty += 19
    text(d, (x + 8, ty + 1), "SEATS IN CONGRESS · 99.7% COUNTED · INTERIOR MINISTRY",
         F(9, bold=True), fill=GREY)
    ty += 12
    # seat chips
    cxp = x + 8
    for label, col in (("PP 132 + UPN 2", (24, 84, 160)), ("Vox 52", (0, 140, 80)),
                       ("Others 48", (150, 150, 150)), ("PSOE 116", (200, 40, 40))):
        cxp = pill(d, cxp, ty, label, F(9, bold=True), bg=col, h=16, pad=6) + 5
    ty += 17
    text(d, (x + 8, ty), "PP + ally UPN + Vox = 186 of 350 seats, a majority is 176.",
         F(11), fill=INK)
    ty += 12
    text(d, (x + 8, ty), "WHY IT MATTERS: Ends S\u00e1nchez's 8 years in power; Congress meets 23 Dec.",
         F(10), fill=(60, 60, 60))
    text(d, (x + 8, y + h - 13), "Interior Ministry · RT\u00c9 · CNN · France 24",
         F(9), fill=GREY)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # utility bar
    d.rectangle([0, 0, W, 20], fill=NAVY)
    text(d, (8, 4), "THE WORLD IN ONE DAY", F(11, bold=True), fill=(255, 255, 255))
    text(d, (W - 8, 4), "43 STORIES · 12 REGIONS · 13 DRAWN SCENES", F(11, bold=True),
         fill=(255, 210, 90), anchor="ra")
    # masthead: dark navy band (contrast lever vs bright-header entries)
    d.rectangle([0, 20, W, 90], fill=NAVY)
    text(d, (W // 2, 24), "Sunday 29 November 2026", F(40, bold=True, serif=True),
         fill=(255, 255, 255), anchor="ma")
    text(d, (W // 2, 70), "Spain swings right, Iran claims 3 tankers hit Hormuz mines, "
         "Zelensky offers a front-line ceasefire", F(14, serif=True, italic=True),
         fill=(255, 210, 90), anchor="ma")
    # UTC strip
    d.rectangle([8, 92, W - 8, 110], fill=CREAM, outline=(200, 190, 170), width=1)
    ux = 14
    text(d, (ux, 96), "SUNDAY IN UTC", F(10, bold=True), fill=NAVY)
    ux += 92
    for t, label in UTC:
        seg = f"{t} {label}"
        text(d, (ux, 96), t, F(10, bold=True), fill=RED)
        ux += d.textlength(t + " ", font=F(10, bold=True))
        text(d, (ux, 96), label, F(10), fill=INK)
        ux += d.textlength(label + "   ", font=F(10))
    # region pills
    px, py = 8, 114
    for name, cnt in REGIONS:
        lab = f"{name} {cnt}"
        w = d.textlength(lab, font=F(9, bold=True)) + 12
        d.rounded_rectangle([px, py, px + w, py + 18], radius=9, fill=(255, 255, 255),
                            outline=(150, 140, 120), width=1)
        d.text((px + 6, py + 9), lab, font=F(9, bold=True), fill=NAVY, anchor="lm")
        px += w + 3
    # two columns: left hero + 3 cards + map; right 9 cards
    col_y = 136
    lx, lw = 8, 496
    rx, rw = 520, 496
    draw_hero(d, lx, col_y, lw, 188)
    cy = col_y + 192
    for c in CARDS[:3]:
        draw_card(d, c, lx, cy, lw, 59)
        cy += 60
    draw_map(d, lx, cy, lw, 168)
    cy = col_y
    for c in CARDS[3:]:
        draw_card(d, c, rx, cy, rw, 59)
        cy += 60
    # ALSO list
    ay = col_y + 540 + 6
    text(d, (8, ay), "ALSO ON SUNDAY 29 NOVEMBER", F(12, bold=True), fill=NAVY)
    text(d, (W - 8, ay), "30 more stories, each with its source", F(10), fill=GREY, anchor="ra")
    d.line([8, ay + 16, W - 8, ay + 16], fill=NAVY, width=1)
    by = ay + 21
    for col, items in enumerate((BRIEFS[:15], BRIEFS[15:])):
        bx = 8 + col * 512
        yy = by
        for n, head, src in items:
            text(d, (bx, yy), f"{n}  {head}  ({src})", F(11), fill=INK)
            yy += 12
    # DATE CHECK
    dy = by + 15 * 12 + 6
    d.rectangle([8, dy, W - 8, dy + 28], outline=RED, width=2, fill=(255, 240, 240))
    d.rectangle([12, dy + 2, 12 + d.textlength("DATE CHECK", font=F(10, bold=True)) + 10, dy + 15],
                fill=RED)
    text(d, (12 + 5, dy + 3), "DATE CHECK", F(10, bold=True), fill=(255, 255, 255))
    text(d, (12 + d.textlength("DATE CHECK", font=F(10, bold=True)) + 16, dy + 3),
         "Not Sunday's news — Sat 28: Taiwan local elections · Victoria votes · Kunar blast · "
         "Myanmar air strikes · LA quake · Libertadores final · Falklands ruling.",
         F(10), fill=INK)
    text(d, (14, dy + 17), "Not yet happened — Mon 30: Duterte ICC trial opens.",
         F(10), fill=INK)
    # KPI strip (full width, below DATE CHECK)
    ky = dy + 28 + 4
    d.rectangle([8, ky, W - 8, ky + 32], fill=NAVY)
    kx = 8 + 6
    for num, lab in KPI:
        text(d, (kx, ky + 3), num, F(13, bold=True), fill=(255, 210, 90))
        text(d, (kx, ky + 18), lab, F(7, bold=True), fill=(255, 255, 255))
        kx += (W - 16) // 6
    # footer HOW SURE
    fy = ky + 32 + 4
    d.line([8, fy, W - 8, fy], fill=NAVY, width=1)
    fx = 8
    text(d, (fx, fy + 4), "HOW SURE:", F(10, bold=True), fill=NAVY)
    fx += d.textlength("HOW SURE:  ", font=F(10, bold=True))
    for lab, col, desc in (("OFFICIAL", TEAL, "an authority's word"),
                           ("CONFIRMED", BLUE, "2+ outlets"),
                           ("REPORTED", ORANGE, "witnesses or one outlet"),
                           ("CLAIM", RED, "one side, unverified")):
        fx = badge(d, fx, fy + 4, lab, F(8, bold=True))
        text(d, (fx + 4, fy + 4), desc, F(10), fill=(60, 60, 60))
        fx += d.textlength(desc, font=F(10)) + 14
    text(d, (8, fy + 20), "Times are UTC. \u2018Sun 29 Nov\u2019 = hour not reported · all scenes are drawn · "
         "43 stories · 12 regions · 13 drawn scenes", F(10), fill=GREY)
    return img


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    render().save(out, optimize=True)
    print("wrote", out)

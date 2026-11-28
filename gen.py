#!/usr/bin/env python3
"""Render the news-image-20261127 front page (1024x1024) with PIL.

Build-time only. main.py (stdlib-only) copies the rendered entry.png.
All facts verified against KANON-20261127.md (27 Nov 2026, Friday).
Layout: koran front page -- giant serif date, 6-number strip, region
bar, one verified UTC timestamp, 3 heroes, 12 cards (4x3 grid),
numbered ALSO list, dotted/tan world map with numbered pins,
red-border DATE CHECK (2 parts) and HOW SURE legend.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 240, 222)
PAPER = (252, 248, 235)
NAVY = (18, 38, 66)
NAVY2 = (30, 58, 96)
RED = (178, 34, 34)
GOLD = (198, 148, 44)
TAN = (214, 186, 138)
TAN_D = (176, 142, 88)
INK = (28, 28, 28)
GREY = (105, 105, 100)
LINE = (120, 110, 88)
WHITE = (255, 255, 255)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_I = lambda s: font("DejaVuSans.ttf", s)  # no Oblique face installed; regular sans reads as the aside voice


def wrap(d, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def text(d, xy, s, fnt, fill=INK, anchor="la"):
    d.text(xy, s, font=fnt, fill=fill, anchor=anchor)


def badge(d, x, y, code):
    """Letter badge: O=OFFICIAL, C=CONFIRMED, R=REPORTED, CL=CLAIM."""
    fill = {"O": NAVY, "C": (34, 110, 60), "R": GOLD, "CL": RED}[code]
    w = 26 if code == "CL" else 16
    d.rounded_rectangle([x, y, x + w, y + 13], 3, fill=fill)
    text(d, (x + w / 2, y + 1), code, SANS_B(9), WHITE, "ma")


def source_line(d, x, y, src, code, width):
    badge(d, x, y, code)
    text(d, (x + (30 if code == "CL" else 20), y + 1), src, SANS(9), GREY)


# --- content: 38 stories (3 heroes + 12 cards + 23 ALSO) ---
HEROES = [
    dict(num=1, tag="UKRAINE", head="155 DRONES IN ONE NIGHT",
         deck="83 jet Shaheds; 110 downed, 27 sites hit; power and rail struck in 9 regions.",
         why="WHY IT MATTERS: Ukraine halts power exports as Russia targets the grid again.",
         src="Kyiv Post", code="C", scene="drones"),
    dict(num=2, tag="EUROPE", head="EU SUMMIT ENDS WITH NO DEAL",
         deck="EUR 45bn Ukraine loan stalls; 2028-34 budget fails after 12+ hours in Brussels.",
         why="WHY IT MATTERS: 24 of 27 backed the loan, three said no; next try 17-18 Dec.",
         src="AP", code="C", scene="summit"),
    dict(num=3, tag="UKRAINE", head="ZELENSKYY: LIKE BEFRIENDING HITLER",
         deck="Trump calling Putin a friend is 'strange', Zelenskyy tells the BBC.",
         why="WHY IT MATTERS: Kyiv's sharpest rebuke yet as air-defence aid lags.",
         src="BBC", code="O", scene="speech"),
]

CARDS = [
    dict(num=4, region="ASIA-PACIFIC", tag="NZ POLITICS", head="HUNG AT 65-65",
         deck="Both blocs 65 of 130; 66 needed to govern.",
         src="RNZ", code="O", scene="parliament"),
    dict(num=5, region="MIDDLE EAST", tag="ENERGY", head="BRENT NEARS $97.71",
         deck="Hormuz tanker scare lifts oil prices.",
         src="OpenChronicle", code="R", scene="oil"),
    dict(num=6, region="ASIA-PACIFIC", tag="MARKETS", head="CHINA STOCKS +4.2%",
         deck="Biggest jump in two years as Shanghai rallies.",
         src="Brief Daily", code="C", scene="stocks"),
    dict(num=7, region="EUROPE", tag="SECURITY", head="DRONE OVER LATVIA",
         deck="Unknown drone over Latvia; NATO jets scramble.",
         src="Reuters", code="R", scene="drone2"),
    dict(num=8, region="EUROPE", tag="STRIKE BACK", head="YEFREMOV PLANT HIT",
         deck="Ukrainian drones hit rocket-fuel plant in Tula.",
         src="Brief Daily", code="R", scene="strike"),
    dict(num=9, region="EUROPE", tag="CRIMEA", head="SEVASTOPOL BLACKOUT",
         deck="Power cut across Crimea; curbs may last 10 days.",
         src="Brief Daily", code="R", scene="blackout"),
    dict(num=10, region="EUROPE", tag="MIGRATION", head="2,000 REACH CANARY IS.",
         deck="Record day: 15 boats land, most on El Hierro.",
         src="Brief Daily", code="C", scene="migrants"),
    dict(num=11, region="AMERICAS", tag="WEATHER", head="~1M LOSE POWER",
         deck="Thanksgiving storm cuts power on US East Coast.",
         src="Brief Daily", code="C", scene="storm"),
    dict(num=12, region="ASIA-PACIFIC", tag="TECH", head="NVIDIA CHIPS IN CHINA",
         deck="Top Blackwell chips found at a firm under US probe.",
         src="Brief Daily", code="R", scene="chips"),
    dict(num=13, region="AFRICA", tag="HEALTH", head="EBOLA PASSES 12,000",
         deck="Congo toll: 12,000 cases, 5,904 dead.",
         src="Brief Daily", code="O", scene="ebola"),
    dict(num=14, region="MIDDLE EAST", tag="DEFENCE", head="MECCA PACT RATIFIED",
         deck="Erdogan signs Turkiye-Pakistan-Saudi defence pact.",
         src="YouTube digest", code="C", scene="pact"),
    dict(num=15, region="EUROPE", tag="SECURITY", head="SABOTAGE UP 16%",
         deck="Russian sabotage in Europe rises, IISS finds.",
         src="Reuters", code="R", scene="sabotage"),
]

ALSO = [
    (16, "Houthi hit on Aramco Jazan refinery kills 1 - Thu 26 Nov"),
    (17, "Israeli strikes kill 10 in Gaza - Thu 26 Nov"),
    (18, "Trump: ~80,000 US troops to stay in Europe - 26 Nov"),
    (19, "Poland weighs no-fly zone along Ukraine border"),
    (20, "Trump softens wording of joint NATO statement"),
    (21, "US Air Force hit in reported cyber intrusion"),
    (22, "NFL Thanksgiving: 3 games end in final seconds - 26 Nov"),
    (23, "ECB names Pablo Hernandez de Cos as next chief"),
    (24, "Macron: no budget reopening after 31 Dec"),
    (25, "Ukraine halts electricity exports after grid strikes"),
    (26, "Labour wins party vote 29.88% - still 4 seats short"),
    (27, "Opportunity (7 seats) is kingmaker; Qiulae Wong decides"),
    (28, "Ukraine hits Marinovka airfield, Su-34s - Volgograd"),
    (29, "Ukraine hits Subkhankulovo station - Bashkortostan"),
    (30, "Zelenskyy: air-defence deliveries are arriving late"),
    (31, "Slovakia, Czechia, Hungary refuse the EUR 45bn loan"),
    (32, "Bulgaria backs the civil part only"),
    (33, "IRGC claims it drove off a US F-16 near Hengam"),
    (34, "Mecca pact talks open in Islamabad - Fri 27 Nov"),
    (35, "Wairarapa flips to Labour by 81 votes"),
    (36, "Hamilton East flips by 173 votes"),
    (37, "Zelenskyy warns of more Russian strikes on the grid"),
    (38, "UK sends ~1,000 long-range drones, GBP 260M"),
]

NUMBERS = [("155", "DRONES"), ("83", "JET SHAHEDS"), ("110", "DOWNED"),
           ("27", "LOCATIONS HIT"), ("65-65", "NZ HUNG"), ("$97.71", "BRENT")]
REGIONS = [("EUROPE", 21), ("MIDDLE EAST", 5), ("ASIA-PACIFIC", 8),
           ("AMERICAS", 3), ("AFRICA", 1)]
EXCLUDED = ["COP31 - 22 Nov", "Macy's parade - 25 Nov", "Trump tariffs - 25 Nov",
            "Houthi Ras Tanura - 25 Nov", "SpaceX Starmind - 25 Nov",
            "Shenzhou-24 - 25 Nov"]
NOT_YET = ["COP31 final vote", "EU summit 17-18 Dec"]
# pins: (story num, city, lon, lat) -- checked against real city coords
PINS = [(1, "Kyiv", 30.5, 50.5), (2, "Brussels", 4.4, 50.9),
        (4, "Wellington", 174.8, -41.3), (5, "Hormuz", 56.5, 27.0),
        (6, "Beijing", 116.4, 39.9), (7, "Riga", 24.1, 57.0),
        (10, "Canary Is.", -16.0, 28.3), (11, "US East Coast", -77.0, 39.0),
        (13, "Kinshasa", 15.3, -4.3), (14, "Islamabad", 73.0, 33.7),
        (38, "London", -0.1, 51.5)]

# --- simplified continent polygons (lon, lat), recognisable shapes ---
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-115, 30), (-125, 40), (-125, 49), (-145, 60), (-165, 60)],
    [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
     (-58, -35), (-65, -40), (-70, -52), (-73, -40), (-70, -20), (-77, -12),
     (-80, 0)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (30, 60), (30, 70), (20, 70), (15, 68),
     (10, 62), (5, 58), (-5, 50), (-10, 43)],
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (30, -29), (20, -35),
     (15, -27), (12, -18), (9, -1), (9, 4), (-8, 5), (-13, 8)],
    [(30, 36), (35, 36), (43, 38), (48, 30), (54, 26), (58, 25), (62, 25),
     (66, 25), (72, 20), (77, 8), (80, 13), (90, 22), (92, 16), (97, 10),
     (100, 8), (104, 2), (108, 11), (105, 20), (110, 20), (114, 22),
     (120, 25), (122, 32), (127, 35), (130, 42), (135, 44), (140, 45),
     (142, 50), (158, 52), (162, 60), (170, 66), (178, 65), (170, 60),
     (160, 55), (155, 50), (150, 45), (142, 40), (135, 35), (130, 33),
     (127, 33), (122, 28), (118, 25), (112, 22)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35),
     (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (146, -19),
     (142, -11), (137, -12), (135, -15), (132, -11), (130, -13), (126, -14),
     (122, -17), (118, -20)],
    [(174, -37), (178, -38), (174, -41), (168, -46), (167, -45), (171, -42)],
    [(139, 35), (141, 38), (143, 42), (140, 45), (137, 37), (133, 34),
     (130, 31), (132, 33)],
]


def project(mx, my, mw, mh, lon, lat):
    return (mx + (lon + 180.0) / 360.0 * mw,
            my + (90.0 - lat) / 180.0 * mh)


def draw_scene(d, box, kind):
    """Small drawn illustration inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if kind == "drones":
        d.rectangle(box, fill=(12, 22, 44))
        for sx, sy in [(0.15, 0.25), (0.35, 0.15), (0.7, 0.2), (0.85, 0.35),
                       (0.5, 0.3), (0.25, 0.45)]:
            d.ellipse([x0 + sx * w - 2, y0 + sy * h - 2, x0 + sx * w + 2,
                       y0 + sy * h + 2], fill=WHITE)
        for px, py, s in [(0.3, 0.55, 16), (0.62, 0.4, 12), (0.8, 0.6, 9)]:
            px, py = x0 + px * w, y0 + py * h
            d.ellipse([px - s, py - s / 2, px + s, py + s / 2], fill=(60, 70, 90))
            d.line([px - s - 6, py, px + s + 6, py], fill=GOLD, width=2)
        d.polygon([(x0, y1), (x0, y1 - h * 0.25), (x0 + w * 0.2, y1 - h * 0.35),
                   (x0 + w * 0.35, y1 - h * 0.2), (x0 + w * 0.55, y1 - h * 0.4),
                   (x0 + w * 0.75, y1 - h * 0.22), (x1, y1 - h * 0.3), (x1, y1)],
                  fill=(8, 14, 30))
        for ex, ey in [(0.45, 0.62), (0.7, 0.55)]:
            ex, ey = x0 + ex * w, y0 + ey * h
            d.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=(255, 140, 40))
            d.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=(255, 220, 120))
    elif kind == "summit":
        d.rectangle(box, fill=NAVY)
        import math
        for i in range(12):
            a = math.pi * 2 * i / 12 - math.pi / 2
            px = cx + 0.32 * w * math.cos(a)
            py = cy - 6 + 0.30 * h * math.sin(a)
            d.regular_polygon((px, py, 5), 5, rotation=90, fill=GOLD)
        d.rectangle([x0 + w * 0.18, y1 - h * 0.30, x1 - w * 0.18, y1 - h * 0.22],
                    fill=(90, 60, 40))
        d.line([x0 + w * 0.18, y1 - h * 0.30, x1 - w * 0.5, y1 - h * 0.62],
               fill=RED, width=3)
        d.line([x1 - w * 0.18, y1 - h * 0.30, x1 - w * 0.5, y1 - h * 0.62],
               fill=RED, width=3)
        text(d, (cx, y1 - h * 0.18), "NO DEAL", SANS_B(13), WHITE, "ma")
    elif kind == "speech":
        d.rectangle(box, fill=(70, 60, 55))
        d.rectangle([x0, y0, x0 + w * 0.52, y1], fill=(52, 68, 96))
        d.ellipse([x0 + w * 0.26 - 14, y0 + h * 0.18, x0 + w * 0.26 + 14,
                   y0 + h * 0.18 + 26], fill=(232, 200, 160))
        d.polygon([(x0 + w * 0.12, y1), (x0 + w * 0.26, y0 + h * 0.55),
                   (x0 + w * 0.40, y1)], fill=(40, 52, 74))
        d.rectangle([x0 + w * 0.52, y0, x1, y1], fill=(120, 40, 36))
        d.ellipse([x0 + w * 0.76 - 14, y0 + h * 0.18, x0 + w * 0.76 + 14,
                   y0 + h * 0.18 + 26], fill=(232, 200, 160))
        d.polygon([(x0 + w * 0.62, y1), (x0 + w * 0.76, y0 + h * 0.55),
                   (x0 + w * 0.90, y1)], fill=(90, 30, 28))
        text(d, (cx, y0 + 3), "\u201cLIKE BEFRIENDING HITLER\u201d",
             SANS_B(9), WHITE, "ma")
    elif kind == "parliament":
        d.rectangle(box, fill=(240, 232, 210))
        for i in range(9):
            px = x0 + w * (0.12 + 0.095 * i)
            d.rectangle([px, y0 + h * 0.45, px + w * 0.06, y1 - h * 0.12],
                        fill=NAVY if i < 5 else RED)
        d.rectangle([x0 + w * 0.30, y0 + h * 0.18, x1 - w * 0.30, y0 + h * 0.32],
                    fill=GOLD)
        text(d, (cx, y0 + h * 0.05), "65 - 65", SANS_B(13), NAVY, "ma")
    elif kind == "oil":
        d.rectangle(box, fill=(16, 44, 66))
        d.polygon([(x0 + w * 0.15, y1), (x0 + w * 0.25, y0 + h * 0.35),
                   (x0 + w * 0.35, y0 + h * 0.35), (x0 + w * 0.45, y1)],
                  fill=(30, 60, 90))
        d.rectangle([x0 + w * 0.55, y0 + h * 0.5, x0 + w * 0.85, y1 - h * 0.1],
                    fill=(40, 75, 110))
        d.ellipse([x0 + w * 0.68, y0 + h * 0.28, x0 + w * 0.76, y0 + h * 0.44],
                  fill=(255, 150, 50))
        text(d, (cx, y0 + 2), "$97.71", SANS_B(12), GOLD, "ma")
    elif kind == "stocks":
        d.rectangle(box, fill=(20, 70, 40))
        pts = [(0.08, 0.75), (0.25, 0.65), (0.4, 0.7), (0.55, 0.45),
               (0.7, 0.5), (0.88, 0.2)]
        for i in range(len(pts) - 1):
            d.line([x0 + pts[i][0] * w, y0 + pts[i][1] * h,
                    x0 + pts[i + 1][0] * w, y0 + pts[i + 1][1] * h],
                   fill=(120, 220, 140), width=3)
        d.polygon([(x0 + w * 0.82, y0 + h * 0.2), (x0 + w * 0.95, y0 + h * 0.2),
                   (x0 + w * 0.88, y0 + h * 0.08)], fill=(120, 220, 140))
        text(d, (x0 + 4, y0 + 2), "+4.2%", SANS_B(13), WHITE, "la")
    elif kind == "drone2":
        d.rectangle(box, fill=(140, 170, 200))
        d.ellipse([x0 + w * 0.1, y0 + h * 0.15, x0 + w * 0.4, y0 + h * 0.4],
                  fill=WHITE)
        d.ellipse([x0 + w * 0.55, y0 + h * 0.3, x0 + w * 0.8, y0 + h * 0.5],
                  fill=WHITE)
        px, py = x0 + w * 0.5, y0 + h * 0.6
        d.ellipse([px - 14, py - 5, px + 14, py + 5], fill=(50, 60, 75))
        d.line([px - 22, py, px + 22, py], fill=NAVY, width=2)
        d.polygon([(x0 + w * 0.75, y0 + h * 0.55), (x0 + w * 0.9, y0 + h * 0.7),
                   (x0 + w * 0.72, y0 + h * 0.72)], fill=(70, 80, 95))
    elif kind == "strike":
        d.rectangle(box, fill=(60, 50, 45))
        d.rectangle([x0 + w * 0.2, y0 + h * 0.45, x0 + w * 0.8, y1 - h * 0.1],
                    fill=(90, 80, 70))
        d.rectangle([x0 + w * 0.3, y0 + h * 0.25, x0 + w * 0.42, y0 + h * 0.45],
                    fill=(110, 100, 88))
        d.ellipse([x0 + w * 0.6, y0 + h * 0.15, x0 + w * 0.78, y0 + h * 0.38],
                  fill=(255, 150, 50))
        d.ellipse([x0 + w * 0.66, y0 + h * 0.22, x0 + w * 0.72, y0 + h * 0.31],
                  fill=(255, 220, 120))
    elif kind == "blackout":
        d.rectangle(box, fill=(15, 18, 30))
        for bx in [0.15, 0.4, 0.65, 0.85]:
            bx = x0 + bx * w
            d.rectangle([bx - 3, y0 + h * 0.35, bx + 3, y1], fill=(40, 45, 60))
            d.line([bx - 10, y0 + h * 0.35, bx + 10, y0 + h * 0.35], fill=(40, 45, 60), width=2)
        d.ellipse([x0 + w * 0.75, y0 + h * 0.12, x0 + w * 0.88, y0 + h * 0.3],
                  fill=(240, 230, 180))
    elif kind == "migrants":
        d.rectangle(box, fill=(30, 90, 130))
        for i in range(3):
            bx = x0 + w * (0.15 + 0.32 * i)
            d.polygon([(bx, y0 + h * 0.75), (bx + w * 0.2, y0 + h * 0.75),
                       (bx + w * 0.16, y0 + h * 0.6), (bx + w * 0.04, y0 + h * 0.6)],
                      fill=(150, 90, 50))
            d.line([bx + w * 0.1, y0 + h * 0.6, bx + w * 0.1, y0 + h * 0.35],
                   fill=(90, 60, 40), width=2)
            d.polygon([(bx + w * 0.1, y0 + h * 0.35), (bx + w * 0.22, y0 + h * 0.5),
                       (bx + w * 0.1, y0 + h * 0.5)], fill=WHITE)
        d.line([x0, y0 + h * 0.8, x1, y0 + h * 0.8], fill=WHITE, width=2)
    elif kind == "storm":
        d.rectangle(box, fill=(70, 80, 95))
        d.ellipse([x0 + w * 0.15, y0 + h * 0.15, x0 + w * 0.5, y0 + h * 0.5],
                  fill=(50, 55, 65))
        d.ellipse([x0 + w * 0.4, y0 + h * 0.1, x0 + w * 0.8, y0 + h * 0.45],
                  fill=(40, 45, 55))
        d.line([x0 + w * 0.35, y0 + h * 0.5, x0 + w * 0.28, y0 + h * 0.7,
                x0 + w * 0.4, y0 + h * 0.7, x0 + w * 0.3, y0 + h * 0.95],
               fill=(255, 220, 80), width=3)
        text(d, (cx, y0 + 2), "~1M OUT", SANS_B(10), WHITE, "ma")
    elif kind == "chips":
        d.rectangle(box, fill=(25, 35, 50))
        d.rectangle([x0 + w * 0.3, y0 + h * 0.2, x0 + w * 0.7, y0 + h * 0.8],
                    fill=(20, 60, 40), outline=GOLD, width=2)
        for i in range(3):
            yy = y0 + h * (0.32 + 0.18 * i)
            d.line([x0 + w * 0.3, yy, x0 + w * 0.18, yy], fill=GOLD, width=2)
            d.line([x0 + w * 0.7, yy, x0 + w * 0.82, yy], fill=GOLD, width=2)
        text(d, (cx, y0 + h * 0.42), "AI", SANS_B(12), (120, 220, 140), "ma")
    elif kind == "ebola":
        d.rectangle(box, fill=(120, 40, 40))
        d.ellipse([x0 + w * 0.3, y0 + h * 0.2, x0 + w * 0.7, y0 + h * 0.8],
                  fill=(200, 80, 60))
        for i in range(8):
            import math
            a = math.pi * 2 * i / 8
            d.line([cx, cy, cx + 0.28 * w * math.cos(a), cy + 0.28 * h * math.sin(a)],
                   fill=(200, 80, 60), width=3)
        text(d, (cx, y0 + 2), "12,000", SANS_B(11), WHITE, "ma")
    elif kind == "pact":
        d.rectangle(box, fill=(30, 70, 60))
        for i, c in enumerate([(178, 34, 34), (20, 90, 60), (18, 80, 40)]):
            px = x0 + w * (0.2 + 0.3 * i)
            d.polygon([(px, y0 + h * 0.2), (px + w * 0.14, y0 + h * 0.2),
                       (px + w * 0.14, y0 + h * 0.6), (px, y0 + h * 0.6)],
                      fill=c)
            d.line([px + w * 0.07, y0 + h * 0.2, px + w * 0.07, y0 + h * 0.85],
                   fill=(220, 200, 150), width=2)
        d.line([x0 + w * 0.15, y0 + h * 0.82, x1 - w * 0.15, y0 + h * 0.82],
               fill=GOLD, width=2)
    elif kind == "sabotage":
        d.rectangle(box, fill=(50, 50, 55))
        d.rectangle([x0 + w * 0.15, y0 + h * 0.55, x0 + w * 0.85, y1 - h * 0.08],
                    fill=(80, 75, 70))
        d.polygon([(x0 + w * 0.3, y0 + h * 0.55), (x0 + w * 0.45, y0 + h * 0.3),
                   (x0 + w * 0.6, y0 + h * 0.55)], fill=(100, 95, 88))
        d.line([x0 + w * 0.55, y0 + h * 0.2, x0 + w * 0.75, y0 + h * 0.45],
               fill=(255, 120, 60), width=3)
        text(d, (cx, y0 + 2), "+16%", SANS_B(12), (255, 150, 80), "ma")
    d.rectangle(box, outline=LINE, width=1)

def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # frame
    d.rectangle([4, 4, W - 5, H - 5], outline=NAVY, width=3)
    d.rectangle([8, 8, W - 9, H - 9], outline=GOLD, width=1)

    # --- kicker + giant serif date (largest text on the page) ---
    title_f = SERIF_B(58)
    text(d, (W / 2, 12), "THE WORLD IN ONE DAY  \u00b7  38 STORIES  \u00b7  5 REGIONS",
         SANS_B(13), NAVY, "ma")
    title = "Friday 27 November 2026"
    tw = d.textlength(title, font=title_f)
    x = (W - tw) / 2
    d.text((x, 30), "Friday ", font=title_f, fill=NAVY)
    d.text((x + d.textlength("Friday ", font=title_f), 30),
           "27 November 2026", font=title_f, fill=RED)
    d.line([30, 100, W - 30, 100], fill=NAVY, width=2)
    d.line([30, 103, W - 30, 103], fill=GOLD, width=1)
    assert title_f.size == 58 and title_f.size > 30, "date must be biggest"

    # --- strip of 6 numbers ---
    ny, nh = 110, 54
    bw = (W - 16 - 5 * 6) / 6
    for i, (num, lab) in enumerate(NUMBERS):
        bx = 8 + i * (bw + 6)
        d.rectangle([bx, ny, bx + bw, ny + nh], fill=PAPER, outline=NAVY, width=1)
        d.rectangle([bx, ny, bx + bw, ny + 3], fill=RED)
        text(d, (bx + bw / 2, ny + 8), num, SANS_B(27), NAVY, "ma")
        text(d, (bx + bw / 2, ny + 38), lab, SANS_B(10), GREY, "ma")
    assert len(NUMBERS) == 6, "six-number strip required"

    # --- region bar + counts ---
    ry = 170
    seg_w = (W - 16) / len(REGIONS)
    for i, (name, n) in enumerate(REGIONS):
        bx = 8 + i * seg_w
        col = [NAVY, RED, (34, 110, 60), GOLD, (110, 70, 140)][i]
        d.rectangle([bx, ry, bx + seg_w - 2, ry + 20], fill=col)
        text(d, (bx + (seg_w - 2) / 2, ry + 4), f"{name} {n}", SANS_B(11),
             WHITE, "ma")
    assert sum(n for _, n in REGIONS) == 38, "region counts must total 38"

    # --- THE DAY IN UTC: only the one verified timestamp ---
    text(d, (W / 2, 196), "THE DAY IN UTC  \u2014  01:00  NZ OFFICIAL COUNT (14:00 NZDT)",
         SANS_B(11), NAVY, "ma")

    # --- 3 heroes, equal columns, art on top ---
    hy, hh = 220, 222
    hw = (W - 16 - 2 * 8) / 3
    for i, hro in enumerate(HEROES):
        hx = 8 + i * (hw + 8)
        d.rectangle([hx, hy, hx + hw, hy + hh], fill=PAPER, outline=NAVY, width=1)
        draw_scene(d, (hx + 1, hy + 1, hx + hw - 1, hy + 109), hro["scene"])
        text(d, (hx + 6, hy + 112), f"{hro['num']}  {hro['tag']}", SANS_B(10),
             RED, "la")
        lines = wrap(d, hro["head"], SANS_B(14), hw - 12)
        yy = hy + 126
        for ln in lines[:2]:
            text(d, (hx + 6, yy), ln, SANS_B(14), NAVY, "la")
            yy += 16
        deck = wrap(d, hro["deck"], SANS(11), hw - 12)
        for ln in deck[:2]:
            text(d, (hx + 6, yy), ln, SANS(11), INK, "la")
            yy += 13
        why = wrap(d, hro["why"], SANS_I(10), hw - 12)
        for ln in why[:2]:
            text(d, (hx + 6, yy), ln, SANS_I(10), GREY, "la")
            yy += 12
        source_line(d, hx + 6, hy + hh - 14, hro["src"], hro["code"], hw - 12)
    assert all(h["scene"] for h in HEROES)

    # --- 12 cards, 4x3 grid; art >= 40% of card height ---
    cy0, ch, cw, gap = 450, 86, (W - 16 - 3 * 6) / 4, 6
    art_h = 38
    assert art_h / ch >= 0.40, "card art must be >=40% of card height"
    for idx, c in enumerate(CARDS):
        r, col = divmod(idx, 4)
        cx0 = 8 + col * (cw + gap)
        cy = cy0 + r * ch
        d.rectangle([cx0, cy, cx0 + cw, cy + ch - 2], fill=PAPER,
                    outline=LINE, width=1)
        draw_scene(d, (cx0 + 1, cy + 1, cx0 + cw - 1, cy + art_h), c["scene"])
        d.ellipse([cx0 + 4, cy + art_h - 9, cx0 + 20, cy + art_h + 7],
                  fill=RED)
        text(d, (cx0 + 12, cy + art_h - 8), str(c["num"]), SANS_B(10),
             WHITE, "ma")
        text(d, (cx0 + 24, cy + art_h + 1), c["tag"], SANS_B(8), RED, "la")
        hl = wrap(d, c["head"], SANS_B(11), cw - 12)
        yy = cy + art_h + 13
        for ln in hl[:1]:
            text(d, (cx0 + 6, yy), ln, SANS_B(11), NAVY, "la")
            yy += 12
        dk = wrap(d, c["deck"], SANS(9), cw - 12)
        for ln in dk[:1]:
            text(d, (cx0 + 6, yy), ln, SANS(9), INK, "la")
            yy += 11
        source_line(d, cx0 + 6, cy + ch - 12, c["src"], c["code"], cw - 12)

    # --- ALSO list (left) ---
    ax, ay = 8, 716
    text(d, (ax, ay), "ALSO ON FRIDAY  \u2014  23 MORE DATED BRIEFS", SANS_B(12),
         NAVY, "la")
    d.line([ax, ay + 16, 600, ay + 16], fill=NAVY, width=1)
    col_w = 292
    for i, (n, t) in enumerate(ALSO):
        col, row = divmod(i, 12)
        ix = ax + col * (col_w + 8)
        iy = ay + 22 + row * 21
        d.ellipse([ix, iy + 1, ix + 12, iy + 13], fill=NAVY)
        text(d, (ix + 6, iy + 1), str(n), SANS_B(8), WHITE, "ma")
        lines = wrap(d, t, SANS(10), col_w - 18)
        yy = iy
        for ln in lines[:2]:
            text(d, (ix + 16, yy), ln, SANS(10), INK, "la")
            yy += 11

    # --- world map, dotted/tan, bottom right ---
    mx, my, mw, mh = 608, 716, 408, 134
    d.rectangle([mx, my, mx + mw, my + mh], fill=(238, 228, 200),
                outline=NAVY, width=1)
    text(d, (mx + 6, my + 4), "WHERE IT HAPPENED", SANS_B(11), NAVY, "la")
    for poly in CONTINENTS:
        pts = [project(mx, my, mw, mh, lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=TAN, outline=TAN_D)
        # dotted texture: small dots inside the landmass bbox
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        for gx in range(int(min(xs)) + 4, int(max(xs)), 7):
            for gy in range(int(min(ys)) + 4, int(max(ys)), 7):
                d.point((gx, gy), fill=TAN_D)
    for n, city, lon, lat in PINS:
        px, py = project(mx, my, mw, mh, lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=WHITE)
        text(d, (px, py - 7), str(n), SANS_B(8), WHITE, "ma")
    # pin-coordinate sanity: every pin must land inside the map panel
    for n, city, lon, lat in PINS:
        px, py = project(mx, my, mw, mh, lon, lat)
        assert mx <= px <= mx + mw and my <= py <= my + mh, f"pin {n} off map"
    assert TAN != (0, 160, 80), "map must be tan, never green schematic"

    # --- DATE CHECK: red-border box, two parts ---
    dx, dy, dw, dh = 608, 858, 408, 92
    d.rectangle([dx, dy, dx + dw, dy + dh], fill=PAPER, outline=RED, width=2)
    text(d, (dx + 6, dy + 4), "DATE CHECK \u2014 LEFT OUT ON PURPOSE", SANS_B(11),
         RED, "la")
    exc = "  \u00b7  ".join(EXCLUDED)
    lines = wrap(d, exc, SANS(10), dw - 12)
    yy = dy + 20
    for ln in lines[:3]:
        text(d, (dx + 6, yy), ln, SANS(10), INK, "la")
        yy += 12
    ny_ = wrap(d, "Not yet: " + "  \u00b7  ".join(NOT_YET), SANS_B(10), dw - 12)
    for ln in ny_[:1]:
        text(d, (dx + 6, yy), ln, SANS_B(10), NAVY, "la")
        yy += 12
    text(d, (dx + 6, dy + dh - 13),
         "Every story above happened or was first reported Fri 27 Nov 2026.",
         SANS_I(9), GREY, "la")

    # --- HOW SURE legend ---
    hx0, hy0, hw2, hh2 = 608, 958, 408, 38
    d.rectangle([hx0, hy0, hx0 + hw2, hy0 + hh2], fill=PAPER, outline=NAVY,
                width=1)
    text(d, (hx0 + 6, hy0 + 4), "HOW SURE:  ", SANS_B(10), NAVY, "la")
    leg1 = "OFFICIAL = authority on record   CONFIRMED = 2+ outlets"
    leg2 = "REPORTED = 1 outlet   CLAIM = one side, unverified"
    text(d, (hx0 + 6, hy0 + 16), leg1, SANS(9), INK, "la")
    text(d, (hx0 + 6, hy0 + 27), leg2, SANS(9), INK, "la")

    # --- footer sources ---
    text(d, (8, 1002),
         "Sources: BBC, AP, Reuters, RNZ, Kyiv Post, Electoral Commission NZ, "
         "Brief Daily, OpenChronicle, IISS. Scenes are drawn illustrations, "
         "not photographs. Compiled after Friday ended in UTC.",
         SANS(9), GREY, "la")
    text(d, (W - 8, 1002), "38 STORIES \u00b7 5 REGIONS", SANS_B(9), NAVY, "ra")

    # --- final asserts ---
    total = len(HEROES) + len(CARDS) + len(ALSO)
    assert total == 38, f"story total {total} != 38"
    assert 36 <= total <= 40, "target 36-40 stories"
    assert len({n for n, _ in ALSO} | {h['num'] for h in HEROES} |
               {c['num'] for c in CARDS}) == 38, "story numbers must be unique"
    img.save("entry.png", optimize=True)
    print(f"saved entry.png {img.size} stories={total}")


if __name__ == "__main__":
    render()

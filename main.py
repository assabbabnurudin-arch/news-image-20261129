#!/usr/bin/env python3
"""news-image-20261129 V2 -- one-image front page of Sunday 29 Nov 2026.

Renders entry.png (1024x1024 RGB): masthead, lead story (Spain election),
schematic world map with hotspots, UTC timeline, numbers strip and a
44-story grid -- 45 dated stories in total. No network, no randomness,
no timestamps: two runs produce byte-identical output.

Usage:  python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.png  (default: /output/entry.png)
"""
import os

from PIL import Image, ImageDraw, ImageFont

CANVAS = (1024, 1024)
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PLAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

BLACK = (17, 17, 17)
NEWS = (253, 253, 248)
CRIMSON = (178, 34, 34)
NAVY = (24, 68, 126)
MUTED = (110, 110, 105)
RULE = (200, 200, 190)
SEA = (214, 231, 245)
COAST = (232, 220, 196)
BODY = (60, 60, 60)

REGION_COLOR = {
    "EUROPE": (24, 68, 126), "ASIA": (146, 64, 14),
    "MIDEAST": (120, 20, 20), "AMERICAS": (18, 90, 60),
    "AFRICA": (110, 70, 10), "ECONOMY": (90, 40, 120),
    "WORLD": (70, 70, 70), "SPORT": (150, 90, 0),
}

HEADLINE = "SPAIN TURNS RIGHT"
DEK = ("PP and Vox win an absolute majority \u2014 S\u00e1nchez concedes "
       "after eight years in power")
LEAD_LINES = (
    "PP 133 seats \u2022 Vox 52 \u2022 PSOE 115 \u2022 Right bloc 187 of 350",
    "Turnout 78.8%, highest since 1982 \u2022 Feij\u00f3o set to become PM",
)

# region, headline, one hard fact -- 44 stories for the grid
GRID = [
    ("ASIA", "TAIWAN GOES NUCLEAR",
     "Referendum YES 61.99% (7.43m votes) ends nuclear-free policy"),
    ("ASIA", "TAIWAN RECOUNT LOOMS",
     "Yunlin mayor race won by 173 votes; ballots sealed, 2 rosters missing"),
    ("SPORT", "PALMEIRAS WIN LIBERTADORES",
     "Beat Estudiantes 1-0 (Sosa); 4th title, 8th straight Brazilian win"),
    ("MIDEAST", "HORMUZ MINES BLAZE",
     "IRGC: two tankers hit mines, ablaze; US calls claims \u201cfabricated lies\u201d"),
    ("EUROPE", "UKRAINE: 140 DRONES",
     "Russia's overnight barrage; 101 downed; girl, 14, pulled alive in Zaporizhzhia"),
    ("EUROPE", "RUSSIA: 1,017 DOWNED",
     "Moscow says 1,017 Ukrainian drones downed in a single night"),
    ("ASIA", "MYANMAR WEDDING HIT",
     "Airstrike kills 21 at wedding in Moe Bye, incl. 5 children; 40+ hurt"),
    ("ASIA", "MYANMAR MARKET HIT",
     "Strike on Mrauk-U market kills 9; three-day civilian toll tops 70"),
    ("MIDEAST", "MSF STAFF KILLED",
     "Israeli strike kills 2 MSF workers near a Gaza City clinic"),
    ("MIDEAST", "GAZA: 8 KILLED",
     "Strikes kill 8 Palestinians amid ceasefire; 1 killed, 5 hurt elsewhere"),
    ("ASIA", "AFGHAN SCHOOL BLAST",
     "Explosion near Kunar school kills 7 pupils, injures about 100"),
    ("EUROPE", "CRETE INFLUX",
     "~2,000 migrants reach Crete by boat since Friday; 1,000+ rescued"),
    ("MIDEAST", "PAKISTAN TROOPS TO SAUDI",
     "Deployment under defence pact after Houthi attacks"),
    ("MIDEAST", "HOUTHIS TARGET RIYADH",
     "Saudi downs Houthi missile aimed at Riyadh; Ras Isa port hit"),
    ("MIDEAST", "IRAN RIAL CRASHES",
     "Rial nears 3,000,000 per dollar; truckers' strike hits 30 cities, day 8"),
    ("MIDEAST", "IRAN SPY SHAKE-UP",
     "Supreme leader orders Intelligence Ministry overhaul"),
    ("EUROPE", "DRONES OVER UK BASE",
     "US forces repel suspected Iranian drones at RAF Lakenheath"),
    ("MIDEAST", "NETANYAHU'S OFFER",
     "PM offers to step down in rotation deal; Eisenkot cools on unity govt"),
    ("MIDEAST", "AL-AQSA TEMPLE VOW",
     "Israeli minister vows to build Jewish temple at Al-Aqsa"),
    ("EUROPE", "UKRAINE HITS DEEP",
     "Drones strike Tolyatti chemical plant, Samara refinery; 30+ dead at \u201cRubicon\u201d site"),
    ("AFRICA", "SUDAN DRONE KILLS 14",
     "Attack in West Kordofan; army takes Samsour; 257,000 flee Blue Nile"),
    ("ECONOMY", "BLACK FRIDAY RECORD",
     "US online sales $13.1B, +11%; Thanksgiving $7.1B; Cyber Monday seen $15.1B"),
    ("ECONOMY", "BITCOIN ETF EXODUS",
     "Record $5.78B November outflows; BTC under $59,000; fear index 11"),
    ("ECONOMY", "WLFI HALVES",
     "Trump-linked token hits record low ~$0.016; Binance reviews futures"),
    ("ECONOMY", "BINANCE MOVES BTC",
     "7,500 BTC out of SAFU fund; CZ pitches crypto security alliance in Bangkok"),
    ("ECONOMY", "NORSE GOES BUST",
     "Airline files Chapter 11, halts flights as Iran war lifts fuel costs"),
    ("ECONOMY", "OPEC+ MEETS",
     "Producers discuss 2027 output; rollover of current targets expected"),
    ("WORLD", "AMAZON GLOBAL STRIKE",
     "Workers rally in 20 countries for labour action"),
    ("AMERICAS", "JETS COLLIDE",
     "Two US passenger jets collide at Washington airport; wing damaged"),
    ("AMERICAS", "DARK EAGLE DEPLOYS",
     "US Army fields first operational hypersonic missile unit"),
    ("AMERICAS", "DOOMSDAY JETS",
     "Navy orders final E-6B Mercury jets in $1.13B deal; KC-46 buy $2.82B"),
    ("AFRICA", "SOUTH SUDAN VOTES",
     "Voter enrolment opens for country's first-ever election"),
    ("EUROPE", "TBILISI RALLY",
     "Thousands march in Georgia for pro-European course"),
    ("EUROPE", "ALBANIA PROTESTS",
     "Student protests against government turn violent"),
    ("ASIA", "BANGLADESH FREES 317",
     "Migrants freed from Malaysia-bound vessel; Dhaka signs 5-year trade deal with Pakistan"),
    ("AMERICAS", "PERU CHOPPER DOWN",
     "Mi-17 crashes in Shining Path clashes; 8 troops killed"),
    ("ASIA", "PHILIPPINES ACTS",
     "Manila moves against Chinese vessel over \u201cillegal\u201d survey"),
    ("ASIA", "CHINA: REUNIFICATION",
     "Beijing repeats reunification line after Taiwan vote"),
    ("MIDEAST", "IRAQ: ISIS SENTENCES",
     "7 French ISIS members get life; current account swings to $11.66B deficit"),
    ("EUROPE", "TURKEY: 15 IN COURT",
     "15 journalists appear in court in a single week"),
    ("EUROPE", "GERMAN ADVENT ICE",
     "Black-ice alert as wintry rain hits first Sunday of Advent"),
    ("AMERICAS", "FALKLANDS OIL",
     "Argentina's bid to halt Falklands drilling rejected"),
    ("AMERICAS", "COSTA RICA BARS UN",
     "UN rapporteur Albanese denied entry over Gaza stance"),
    ("WORLD", "BONDI HERO HONOURED",
     "Bondi Beach incident hero wins Australia's top bravery award"),
]

DAY_EVENTS = [
    ("00:07", "West Bank \u2014 attack reported"),
    ("04:08", "Somalia \u2014 attack reported"),
    ("06:10", "Hormuz \u2014 drone attack on tanker"),
    ("07:53", "Bangladesh \u2014 attack reported"),
    ("09:45", "Ukraine \u2014 missile strike"),
    ("10:20", "Kharkiv \u2014 explosion"),
    ("12:00", "Gaza \u2014 attack reported"),
    ("15:05", "Myanmar \u2014 airstrike"),
    ("15:16", "Benghazi \u2014 drone hits ship"),
    ("16:28", "Zaporizhzhia \u2014 attack"),
]

BIG_NUMBERS = [
    ("45", "stories"), ("78.8%", "Spain turnout"), ("$13.1B", "Black Friday"),
    ("$5.78B", "BTC ETF outflows"), ("1,017", "drones downed"),
]

# Rough continent outlines as (lon, lat) chains, equirectangular.
LANDMASSES = [
    [(-170, 70), (-140, 70), (-120, 72), (-95, 80), (-75, 72), (-55, 60),
     (-55, 45), (-70, 42), (-80, 25), (-90, 20), (-105, 20), (-115, 30),
     (-125, 40), (-125, 50), (-150, 60), (-170, 66)],
    [(-80, 10), (-60, 10), (-50, 0), (-35, -5), (-40, -20), (-50, -30),
     (-60, -35), (-70, -50), (-75, -40), (-75, -20), (-80, -5)],
    [(-10, 36), (0, 44), (10, 45), (20, 40), (30, 36), (40, 36), (30, 45),
     (20, 55), (10, 58), (0, 58), (-5, 50), (-10, 43)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 10), (48, 0), (40, -10), (35, -20), (30, -30), (20, -35),
     (15, -30), (12, -18), (9, -1), (9, 4), (-8, 5), (-17, 15)],
    [(40, 36), (50, 40), (60, 45), (70, 55), (80, 70), (100, 75), (120, 72),
     (140, 72), (160, 70), (180, 66), (162, 60), (158, 52), (142, 45),
     (135, 35), (127, 33), (120, 25), (110, 20), (105, 10), (100, 8),
     (95, 15), (90, 22), (80, 8), (75, 8), (70, 25), (60, 25), (50, 29),
     (43, 36)],
    [(113, -22), (114, -30), (120, -34), (130, -32), (140, -38), (150, -37),
     (153, -27), (146, -19), (142, -11), (135, -12), (130, -13), (122, -14),
     (114, -22)],
]

# lon, lat, label ("" = dot only), label offset
PINS = [
    (-3.7, 40.4, "Madrid", 6, -5), (121.0, 25.0, "Taipei", 6, -5),
    (-56.2, -34.9, "Montevideo", 6, -5), (56.5, 26.5, "Hormuz", 6, 8),
    (30.5, 50.4, "Kyiv", 6, -14), (97.0, 19.8, "Moe Bye", 6, -5),
    (34.5, 31.5, "Gaza", -32, -5), (71.0, 34.9, "", 0, 0),
    (25.0, 35.2, "", 0, 0), (46.7, 24.6, "", 0, 0),
]


def load(path, size):
    return ImageFont.truetype(path, size)


def fit(draw, text, face, width, limit):
    """Greedy wrap of text into at most `limit` lines of `width` px.

    Overflow on the final line is clipped with an ellipsis so no words
    are silently dropped.
    """
    out, current = [], ""
    for word in text.split():
        attempt = (current + " " + word).strip()
        if draw.textlength(attempt, font=face) <= width:
            current = attempt
        elif len(out) < limit - 1:
            if current:
                out.append(current)
            current = word
        else:
            current = attempt
    if current:
        out.append(current)
    out = out[:limit]
    if out and draw.textlength(out[-1], font=face) > width:
        while out[-1] and draw.textlength(out[-1] + "\u2026", font=face) > width:
            out[-1] = out[-1][:-1]
        out[-1] += "\u2026"
    return out


def paint_map(draw, box):
    """Schematic world map with red pins for the day's hotspots."""
    x0, y0, w, h = box
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=SEA, outline=RULE)

    def project(lon, lat):
        return (x0 + (lon + 180.0) / 360.0 * w,
                y0 + (85.0 - lat) / 140.0 * h)

    for chain in LANDMASSES:
        draw.polygon([project(lon, lat) for lon, lat in chain],
                     fill=COAST, outline=(160, 150, 130))
    small = load(PLAIN, 9)
    for lon, lat, name, dx, dy in PINS:
        cx, cy = project(lon, lat)
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4],
                     fill=CRIMSON, outline=(255, 255, 255))
        if name:
            draw.text((cx + dx, cy + dy), name, font=small, fill=BLACK)


def build_page():
    assert len(GRID) == 44, "grid must hold 44 stories (45 with the lead)"
    page = Image.new("RGB", CANVAS, NEWS)
    draw = ImageDraw.Draw(page)

    # Masthead
    draw.text((512, 12), "THE WORLD IN ONE PAGE",
              font=load(SERIF_BOLD, 36), fill=BLACK, anchor="ma")
    draw.text((512, 56),
              "SUNDAY, 29 NOVEMBER 2026  \u2022  45 STORIES  \u2022  "
              "ONE FULL DAY OF WORLD NEWS",
              font=load(BOLD, 13), fill=CRIMSON, anchor="ma")
    draw.line([(16, 80), (1008, 80)], fill=BLACK, width=2)

    # Lead story box
    draw.rectangle([16, 88, 1008, 212], outline=BLACK, width=2)
    draw.rectangle([16, 88, 26, 212], fill=CRIMSON)
    draw.text((40, 94), "LEAD STORY \u2014 EUROPE",
              font=load(BOLD, 11), fill=CRIMSON)
    draw.text((40, 110), HEADLINE, font=load(SERIF_BOLD, 38), fill=BLACK)
    draw.text((40, 152), DEK, font=load(PLAIN, 15), fill=BLACK)
    draw.text((40, 174), LEAD_LINES[0], font=load(BOLD, 12), fill=BLACK)
    draw.text((40, 192), LEAD_LINES[1], font=load(PLAIN, 12), fill=MUTED)

    # Map + timeline
    draw.text((16, 220), "WHERE THE DAY HAPPENED",
              font=load(BOLD, 11), fill=NAVY)
    paint_map(draw, (16, 238, 620, 172))
    draw.text((652, 220), "TIMELINE \u2014 UTC, 29 NOV",
              font=load(BOLD, 11), fill=NAVY)
    y = 240
    for clock, what in DAY_EVENTS:
        draw.text((652, y), clock, font=load(BOLD, 10), fill=CRIMSON)
        draw.text((698, y), what, font=load(PLAIN, 10), fill=BLACK)
        y += 16

    # Numbers strip
    draw.line([(16, 418), (1008, 418)], fill=BLACK, width=1)
    slot = 992 // len(BIG_NUMBERS)
    for i, (value, label) in enumerate(BIG_NUMBERS):
        cx = 16 + slot * i + slot // 2
        draw.text((cx, 424), value, font=load(SERIF_BOLD, 20),
                  fill=CRIMSON, anchor="ma")
        draw.text((cx, 448), label, font=load(PLAIN, 10),
                  fill=MUTED, anchor="ma")
    draw.line([(16, 462), (1008, 462)], fill=BLACK, width=1)

    # Story grid: 4 columns x 11 rows
    cell_w = (1024 - 32 - 30) // 4
    for n, (region, title, detail) in enumerate(GRID):
        row, col = divmod(n, 4)
        x = 16 + col * (cell_w + 10)
        top = 468 + row * 48
        if col:
            draw.line([(x - 5, top + 2), (x - 5, top + 42)],
                      fill=RULE, width=1)
        draw.text((x, top), region, font=load(BOLD, 9),
                  fill=REGION_COLOR[region])
        head = fit(draw, title, load(BOLD, 11), cell_w, 1)
        draw.text((x, top + 11), head[0] if head else "",
                  font=load(BOLD, 11), fill=BLACK)
        for j, line in enumerate(fit(draw, detail, load(PLAIN, 10),
                                      cell_w, 2)):
            draw.text((x, top + 24 + j * 11), line,
                      font=load(PLAIN, 10), fill=BODY)

    # Footer
    draw.line([(16, 1002), (1008, 1002)], fill=BLACK, width=1)
    draw.text((512, 1008),
              "Sources: Reuters, AP, AFP, BBC, Al Jazeera, EFE, CEC Taiwan "
              "\u2022 Compiled 30 Nov 2026 \u2022 news-image-20261129",
              font=load(PLAIN, 9), fill=MUTED, anchor="ma")
    return page


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    page = build_page()
    assert page.size == CANVAS and page.mode == "RGB"
    page.save(target, format="PNG", optimize=True)
    size = os.path.getsize(target)
    assert size <= 1048576, "entry.png exceeds 1 MiB"
    print("wrote", target, page.size, page.mode, size, "bytes")


if __name__ == "__main__":
    main()

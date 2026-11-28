#!/usr/bin/env python3
"""Draw the news-image-20261127 front page: 35 verified stories from
Friday 27 November 2026, 6 continents, masthead + leads + world map + grid.
Deterministic: fixed data, fixed fonts, no time/randomness/network.
Run: python3 draw_frontpage.py  -> writes entry.png (1024x1024, <1 MiB).
Built in-session 2026-11-27 ~07:10 +07, after the competition opened 00:00Z.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 234)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (110, 108, 100)
SEA = (214, 228, 236)
LAND = (206, 188, 148)
RULE = (60, 58, 52)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- stories
# (num, kicker/region, headline, deck-or-None, lon, lat)
LEADS = [
    (1, "NEW ZEALAND",
     "FINAL COUNT DUE IN NZ ELECTION",
     "Coalition's one-seat edge on the line as ~400,000 special votes are counted",
     174.8, -41.3),
    (2, "UNITED KINGDOM",
     "UK NET MIGRATION FALLS TO 77,000",
     "Lowest since 1997 as arrivals plunge, new ONS figures show",
     -0.1, 51.5),
    (3, "KUWAIT",
     "IRANIAN DRONE KILLS TWO ITALIANS IN KUWAIT",
     "Tehran denies any role as Kuwait condemns the strike on workers",
     48.0, 29.4),
]

GRID = [
    (4, "Hamas weighs reply after Israel kills 10 in Gaza", 34.5, 31.5),
    (5, "Trump tells Putin: pull back in Europe", -77.0, 38.9),
    (6, "US plans new tariffs on EU, China and more", -77.0, 38.9),
    (7, "Zelenskyy: Russia may hit power grid again", 30.5, 50.4),
    (8, "EU split over \u20ac45bn loan to fund Ukraine", 4.4, 50.8),
    (9, "BBC appeals in Trump Florida defamation case", -0.1, 51.5),
    (10, "Thanksgiving storm: Macy's 100th parade put off a day", -74.0, 40.7),
    (11, "Black Friday: shoppers hunt essentials as discounts deepen", -74.0, 40.7),
    (12, "Steelers release Aaron Rodgers after 10 starts", -80.0, 40.4),
    (13, "Europa League halted as police clash with fans in Batumi", 41.6, 41.6),
    (14, "Singapore and CMA CGM test cleaner ship fuel", 103.8, 1.35),
    (15, "Vietnam races to seal US trade deal as 35% tariffs loom", 105.8, 21.0),
    (16, "300+ Russians killed backing Mali's junta", -8.0, 12.6),
    (17, "16 Gaza schoolchildren killed by Israeli strikes this month", 34.5, 31.5),
    (18, "France's mainstream faces presidential vote debacle", 2.35, 48.85),
    (19, "Politician charged with murder hosts 400,000-guest wedding", 77.2, 28.6),
    (20, "Pope Francis diaries reveal visions of the devil", 12.5, 41.9),
    (21, "47,000 women killed by relatives in 2025, UN says", -74.0, 40.7),
    (22, "Bomb threats emailed to schools in Germany and Denmark", 13.4, 52.5),
    (23, "Depardieu to stand trial over alleged 2018 rape", 2.35, 48.85),
    (24, "Iranian singer gets 74 lashes for singing without hijab", 51.4, 35.7),
    (25, "Ukraine drone hit Russian warship in Libya, Zelenskyy says", 20.1, 32.1),
    (26, "Gunmen seize Cartagena supermarket, take dozens hostage", -75.5, 10.4),
    (27, "China sentences official to death for spying", 116.4, 39.9),
    (28, "Libya suspects drone attack on Russian ship at Benghazi", 20.1, 32.1),
    (29, "Solomon Islands may swap China pact for Australia treaty", 160.0, -9.4),
    (30, "Russia accuses Estonia of hostile acts", 24.7, 59.4),
    (31, "Australia braces for severe bushfire season", 151.2, -33.9),
    (32, "Saudi refinery attack kills Nepali worker", 42.5, 16.9),
    (33, "Nepal declares 4,000 missing landslide victims dead", 85.3, 27.7),
    (34, "Belgium opens Europe's biggest satellite factory", 4.4, 50.8),
    (35, "Ebola in Congo passes 12,000 cases", 15.3, -4.3),
]

# Manual nudges (dx, dy px) for crowded map markers, keyed by story number.
NUDGE = {
    1: (-18, -8),
    2: (-20, -14), 9: (16, -10), 8: (16, -14), 18: (-16, 12),
    23: (14, -12), 20: (12, 12), 22: (8, -12), 30: (-16, -14),
    3: (16, -12), 24: (-14, 12), 25: (26, 8),
    28: (14, 10), 32: (12, 10), 13: (20, -16), 34: (-14, -12),
    5: (-26, 8), 10: (20, -12), 12: (-22, -14),
    19: (-12, -10), 33: (14, 8),
}

# ---------------------------------------------------------------- map data
NA = [(-168, 66), (-158, 58), (-152, 60), (-140, 60), (-135, 58), (-130, 54),
      (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24), (-105, 20),
      (-97, 16), (-92, 15), (-86, 13), (-83, 9), (-79, 9), (-77, 8),
      (-80, 10), (-83, 15), (-87, 16), (-90, 14), (-91, 18), (-87, 21),
      (-84, 30), (-81, 26), (-80, 32), (-76, 35), (-74, 40), (-70, 42),
      (-68, 45), (-65, 44), (-60, 47), (-55, 52), (-60, 55), (-65, 60),
      (-68, 58), (-72, 62), (-78, 62), (-85, 66), (-90, 69), (-95, 69),
      (-100, 68), (-110, 68), (-120, 70), (-130, 70), (-140, 70), (-150, 71),
      (-160, 71), (-168, 66)]
GREENLAND = [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68), (-22, 70),
             (-25, 74), (-35, 76), (-50, 76), (-58, 74), (-60, 70), (-58, 64)]
SA = [(-77, 7), (-72, 12), (-64, 10), (-60, 8), (-54, 6), (-51, 4), (-50, 0),
      (-44, -3), (-35, -8), (-37, -13), (-39, -20), (-41, -23), (-48, -28),
      (-52, -32), (-58, -35), (-62, -39), (-65, -41), (-68, -48), (-70, -54),
      (-74, -52), (-73, -45), (-73, -37), (-71, -30), (-70, -20), (-75, -15),
      (-79, -8), (-81, -4), (-80, 1), (-77, 7)]
EUROPE = [(-10, 36), (-9, 43), (-2, 48), (-1, 50), (3, 51), (5, 53), (8, 57),
          (10, 59), (18, 56), (21, 55), (24, 59), (28, 61), (30, 70),
          (25, 71), (18, 69), (12, 66), (5, 61), (5, 58), (0, 57), (-3, 54),
          (-5, 50), (-9, 43), (-10, 36)]
AFRICA = [(-6, 35), (0, 36), (9, 37), (11, 34), (15, 32), (20, 32), (25, 32),
          (30, 31), (32, 31), (35, 28), (36, 24), (37, 20), (38, 18),
          (40, 15), (43, 11), (46, 11), (51, 10), (51, 5), (48, 2), (44, -2),
          (41, -5), (40, -10), (37, -15), (35, -20), (33, -26), (31, -29),
          (28, -33), (25, -34), (20, -35), (17, -32), (15, -27), (13, -22),
          (12, -17), (13, -12), (12, -6), (9, 4), (7, 4), (4, 6), (-2, 5),
          (-7, 4), (-12, 8), (-15, 11), (-17, 15), (-16, 20), (-15, 25),
          (-13, 28), (-10, 31), (-6, 35)]
ASIA = [(28, 41), (30, 46), (35, 52), (40, 58), (45, 62), (50, 66), (55, 68),
        (60, 70), (68, 72), (75, 73), (85, 75), (95, 76), (105, 77),
        (115, 74), (125, 72), (135, 72), (145, 71), (155, 70), (165, 69),
        (175, 66), (178, 65), (170, 60), (162, 56), (158, 52), (150, 58),
        (142, 54), (140, 48), (135, 43), (130, 42), (127, 39), (122, 37),
        (120, 32), (118, 25), (110, 20), (106, 10), (103, 7), (100, 6),
        (98, 12), (94, 16), (91, 22), (87, 21), (82, 17), (80, 13),
        (77, 8), (75, 12), (72, 20), (68, 23), (62, 25), (57, 26),
        (52, 28), (48, 30), (44, 29), (40, 28), (38, 24), (35, 20),
        (34, 16), (32, 13), (30, 12), (28, 14), (26, 16), (24, 18),
        (22, 20), (20, 22), (18, 24), (16, 26), (14, 28), (12, 30),
        (10, 32), (8, 34), (6, 36), (4, 36), (2, 36), (28, 41)]
AUSTRALIA = [(114, -22), (113, -26), (115, -31), (115, -35), (118, -35),
             (122, -34), (126, -32), (129, -32), (132, -32), (135, -35),
             (137, -35), (140, -38), (142, -38), (145, -38), (148, -37),
             (150, -37), (152, -34), (153, -31), (153, -27), (151, -24),
             (149, -21), (146, -19), (143, -15), (142, -11), (141, -13),
             (138, -12), (136, -12), (133, -12), (130, -13), (127, -14),
             (124, -15), (121, -17), (118, -20), (115, -21), (114, -22)]
NZ = [(167, -45), (168, -44), (170, -42), (172, -41), (174, -40), (176, -38),
      (177, -38), (176, -40), (174, -42), (172, -43), (170, -44), (168, -46),
      (166, -46), (167, -45)]
CONTINENTS = [NA, GREENLAND, SA, ASIA, EUROPE, AFRICA, AUSTRALIA, NZ]

MAP_X0, MAP_Y0, MAP_W, MAP_H = 24, 266, 976, 196
LAT_TOP, LAT_BOT = 84.0, -56.0


def project(lon, lat):
    x = MAP_X0 + (lon + 180.0) / 360.0 * MAP_W
    y = MAP_Y0 + (LAT_TOP - lat) / (LAT_TOP - LAT_BOT) * MAP_H
    return x, y


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to max_w pixels; returns list of lines."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    f_title = font(SERIF_B, 56)
    f_date = font(SANS_B, 22)
    f_sub = font(SANS, 18)
    d.text((W // 2, 8), "THE WORLD IN ONE DAY", font=f_title, fill=INK,
           anchor="ma")
    d.line([(24, 78), (1000, 78)], fill=RULE, width=3)
    d.text((24, 88), "FRIDAY  \u00b7  27 NOVEMBER 2026", font=f_date, fill=RED,
           anchor="la")
    d.text((1000, 88), "35 STORIES  \u00b7  6 CONTINENTS", font=f_date,
           fill=INK, anchor="ra")
    d.line([(24, 118), (1000, 118)], fill=RULE, width=2)

    # ---- lead stories: 3 columns ----
    col_w, gap = 312, 20
    f_kick = font(SANS_B, 13)
    f_lead = font(SERIF_B, 21)
    f_deck = font(SANS, 14)
    y0 = 130
    for i, (num, kick, head, deck, lon, lat) in enumerate(LEADS):
        x0 = 24 + i * (col_w + gap)
        d.rectangle([x0, y0, x0 + col_w, y0 + 128], fill=(255, 253, 246),
                    outline=(150, 146, 136), width=1)
        d.text((x0 + 10, y0 + 8), f"{num}  \u00b7  {kick}", font=f_kick,
               fill=RED)
        lines = wrap(d, head, f_lead, col_w - 20)
        yy = y0 + 30
        for ln in lines[:2]:
            d.text((x0 + 10, yy), ln, font=f_lead, fill=INK)
            yy += 24
        dlines = wrap(d, deck, f_deck, col_w - 20)
        yy += 2
        for ln in dlines[:2]:
            d.text((x0 + 10, yy), ln, font=f_deck, fill=(60, 58, 52))
            yy += 17

    # ---- world map ----
    d.rectangle([MAP_X0, MAP_Y0, MAP_X0 + MAP_W, MAP_Y0 + MAP_H], fill=SEA,
                outline=RULE, width=2)
    for poly in CONTINENTS:
        d.polygon([project(lon, lat) for lon, lat in poly], fill=LAND)
    f_maplab = font(SANS_B, 11)
    for label, lon, lat in [("NORTH AMERICA", -108, 61),
                            ("SOUTH AMERICA", -58, -18),
                            ("AFRICA", 18, 6),
                            ("ASIA", 92, 60),
                            ("AUSTRALIA", 134, -27)]:
        x, y = project(lon, lat)
        d.text((x, y), label, font=f_maplab, fill=(120, 116, 104),
               anchor="mm")
    # markers: one dot per distinct location, lowest story number wins
    seen = {}
    for num, lon, lat in ([(n, lo, la) for n, _, _, _, lo, la in LEADS] +
                          [(n, lo, la) for n, _, lo, la in GRID]):
        key = (round(lon, 1), round(lat, 1))
        if key not in seen:
            seen[key] = num
    f_num = font(SANS_B, 11)
    for (lon, lat), num in sorted(seen.items(), key=lambda kv: kv[1]):
        x, y = project(lon, lat)
        dx, dy = NUDGE.get(num, (0, 0))
        nx, ny = x + dx, y + dy
        if (dx, dy) != (0, 0):
            d.line([(x, y), (nx, ny)], fill=RED, width=1)
        d.ellipse([nx - 9, ny - 9, nx + 9, ny + 9], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((nx, ny), str(num), font=f_num, fill=(255, 255, 255),
               anchor="mm")
    f_cap = font(SANS, 13)
    d.text((W // 2, MAP_Y0 + MAP_H + 4),
           "WHERE TODAY'S NEWS HAPPENED \u2014 NUMBERS MATCH THE STORIES BELOW",
           font=f_cap, fill=GREY, anchor="ma")

    # ---- story grid: 2 columns x 16 rows ----
    f_grid = font(SANS_B, 14)
    f_gnum = font(SANS_B, 14)
    gy0 = 490
    row_h = 31
    col2_x = 512
    items = GRID  # 32 items
    for idx, (num, head, lon, lat) in enumerate(items):
        col = idx // 16
        row = idx % 16
        x0 = 24 if col == 0 else col2_x
        y = gy0 + row * row_h
        d.text((x0, y), str(num), font=f_gnum, fill=RED)
        # shrink headline font until it fits one line
        size = 14
        while size > 11 and d.textlength(head, font=font(SANS_B, size)) > 440:
            size -= 1
        d.text((x0 + 30, y), head, font=font(SANS_B, size), fill=INK)
        d.line([(x0, y + 24), (x0 + 470, y + 24)], fill=(210, 206, 196),
               width=1)

    # ---- footer ----
    f_foot = font(SANS, 12)
    d.text((W // 2, 1004),
           "All 35 stories happened, or were first reported, on Friday 27 November 2026",
           font=f_foot, fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()

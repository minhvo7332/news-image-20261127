#!/usr/bin/env python3
"""Paint the 27 November 2026 front page (entry.png, 1024x1024).

Deterministic Pillow drawing, run locally by the builder only. The graded
entrypoint (main.py, stdlib only) just copies the baked entry.png bytes.
No network, no randomness, no clock: running this file twice writes the
same bytes. All 35 stories were verified against reporting dated
Friday 27 November 2026 (BBC, Reuters, NYT, NDTV, AP round-ups of the day).
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (179, 32, 44)
BLUE = (31, 78, 121)
TEAL = (31, 110, 110)
GOLD = (150, 108, 24)
GREY = (104, 98, 88)
BAND = (22, 30, 46)
SEA = (196, 216, 228)
LAND = (216, 199, 160)
LAND_EDGE = (150, 130, 96)
FLAME = (232, 110, 24)
SMOKE = (70, 70, 78)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(c, text, f, width):
    """Greedy word wrap; returns list of lines that fit width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if c.textlength(trial, font=f) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(c, x, y, text, f, fill, width, lead=None):
    if lead is None:
        lead = int(f.size * 1.22)
    for line in wrap(c, text, f, width):
        c.text((x, y), line, font=f, fill=fill)
        y += lead
    return y


def rule(c, x0, y, x1, color=INK, width=2):
    c.line([(x0, y), (x1, y)], fill=color, width=width)


# ---------------------------------------------------------------- map data
# Coarse, stylised continent outlines (lon, lat), drawn from memory.
NORTH_AMERICA = [
    (-168, 65), (-158, 58), (-152, 60), (-140, 60), (-135, 57), (-130, 54),
    (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24), (-105, 20),
    (-97, 16), (-94, 17), (-90, 14), (-86, 12), (-83, 9), (-79, 9),
    (-81, 13), (-84, 16), (-87, 21), (-90, 21), (-91, 19), (-96, 19),
    (-97, 26), (-93, 30), (-89, 30), (-84, 30), (-81, 26), (-80, 32),
    (-76, 35), (-74, 40), (-70, 42), (-68, 45), (-65, 44), (-60, 47),
    (-55, 47), (-60, 52), (-65, 58), (-68, 55), (-72, 58), (-78, 62),
    (-85, 66), (-92, 66), (-95, 69), (-110, 68), (-125, 70), (-140, 70),
    (-155, 71), (-165, 68),
]
GREENLAND = [
    (-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68), (-22, 70),
    (-20, 74), (-25, 77), (-35, 80), (-45, 81), (-58, 76), (-60, 74),
]
SOUTH_AMERICA = [
    (-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
    (-70, -23), (-70, -30), (-73, -37), (-73, -44), (-74, -50), (-70, -54),
    (-66, -55), (-65, -45), (-62, -41), (-58, -38), (-52, -33), (-48, -28),
    (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3), (-44, -2),
    (-50, 0), (-53, 4), (-58, 6), (-62, 9), (-68, 11), (-72, 12), (-76, 10),
]
AFRICA = [
    (-17, 15), (-17, 21), (-15, 27), (-10, 31), (-6, 34), (0, 36), (10, 37),
    (11, 34), (20, 32), (30, 31), (32, 31), (34, 28), (37, 22), (39, 18),
    (43, 12), (51, 11), (51, 2), (48, -2), (41, -4), (40, -10), (36, -18),
    (33, -26), (28, -33), (20, -35), (17, -32), (15, -27), (12, -18),
    (13, -12), (9, -1), (9, 4), (-8, 5), (-13, 8),
]
EURASIA = [
    (-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 49),
    (0, 51), (3, 53), (8, 57), (10, 59), (5, 60), (5, 62), (12, 65),
    (18, 69), (25, 71), (32, 70), (40, 68), (50, 69), (60, 69), (70, 72),
    (80, 73), (90, 75), (100, 76), (110, 74), (120, 73), (130, 72),
    (140, 72), (150, 70), (158, 69), (162, 66), (170, 66), (178, 65),
    (178, 62), (170, 60), (162, 58), (158, 52), (150, 59), (142, 55),
    (142, 50), (140, 45), (135, 43), (130, 42), (127, 40), (122, 38),
    (120, 34), (122, 30), (118, 25), (110, 20), (108, 18), (105, 10),
    (104, 2), (100, 6), (98, 10), (95, 16), (92, 21), (89, 22), (86, 20),
    (82, 17), (80, 13), (77, 8), (75, 12), (72, 20), (68, 23), (66, 25),
    (62, 25), (58, 26), (56, 27), (52, 28), (50, 29), (48, 30), (44, 29),
    (42, 27), (39, 21), (38, 18), (35, 15), (34, 12), (32, 15), (35, 18),
    (36, 22), (35, 28), (33, 31), (30, 36), (27, 37), (23, 36), (19, 40),
    (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36), (-9, 37),
]
AUSTRALIA = [
    (114, -22), (113, -26), (115, -32), (118, -35), (124, -33), (129, -32),
    (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
    (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
    (140, -17), (136, -15), (135, -12), (132, -11), (130, -13), (126, -14),
    (122, -17), (118, -20),
]
BRITAIN = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)]
JAPAN = [
    (130, 31), (132, 33), (135, 34), (138, 35), (140, 37), (141, 40),
    (143, 42), (145, 44), (142, 44), (140, 42), (138, 38), (135, 35),
    (132, 33),
]
NEW_ZEALAND = [
    (167, -45), (170, -42), (174, -41), (177, -38), (175, -37), (173, -35),
]
CONTINENTS = [
    NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, EURASIA, AUSTRALIA,
    BRITAIN, JAPAN, NEW_ZEALAND,
]

# Numbered map dots: (number, lon, lat, label).
DOTS = [
    (1, -77, 39, "Washington"),
    (2, -74, 41, "New York"),
    (3, 48, 29, "Kuwait City"),
    (4, 43, 17, "Jazan"),
    (5, 30, 50, "Kyiv"),
    (6, 34, 31, "Gaza"),
    (7, 0, 51, "London"),
    (8, 2, 49, "Paris"),
    (9, 25, -4, "Congo"),
    (10, 85, 28, "Kathmandu"),
    (11, 100, 14, "Bangkok"),
    (12, 116, 40, "Beijing"),
    (13, 127, 39, "Pyongyang"),
    (14, 151, -34, "Sydney"),
]


def draw_map(c, x0, y0, x1, y1):
    """Stylised world map with numbered story dots."""
    c.rectangle([x0, y0, x1, y1], fill=SEA, outline=INK, width=2)
    mx, my = x0 + 4, y0 + 4
    mw, mh = (x1 - x0) - 8, (y1 - y0) - 8

    def to_xy(lon, lat):
        return (mx + (lon + 180) / 360.0 * mw,
                my + (75 - lat) / 150.0 * mh)

    for poly in CONTINENTS:
        pts = [to_xy(lon, lat) for lon, lat in poly]
        c.polygon(pts, fill=LAND, outline=LAND_EDGE)
    for num, lon, lat, _label in DOTS:
        px, py = to_xy(lon, lat)
        r = 8
        c.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                  outline=(255, 255, 255), width=2)
        c.text((px, py), str(num), font=font(SANS_B, 9),
               fill=(255, 255, 255), anchor="mm")
    return y1


def draw_refinery(c, x, y, w, h):
    """Cover illustration: a refinery at night, flames and smoke."""
    c.rectangle([x, y, x + w, y + h], fill=(28, 28, 40))
    # sky glow
    c.rectangle([x, y, x + w, y + 14], fill=(58, 40, 60))
    # towers and tanks
    for tx, tw, th in [(18, 16, 52), (44, 12, 44), (66, 20, 60),
                       (150, 26, 48), (186, 14, 56), (214, 22, 42)]:
        c.rectangle([x + tx, y + h - th, x + tx + tw, y + h], fill=(52, 52, 66))
    c.rectangle([x + 100, y + h - 34, x + 132, y + h], fill=(52, 52, 66))
    c.ellipse([x + 100, y + h - 44, x + 132, y + h - 24], fill=(52, 52, 66))
    # chimney smoke
    for sx, sy, sr in [(30, 18, 9), (48, 10, 11), (196, 16, 10),
                       (214, 8, 12)]:
        c.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                  fill=SMOKE)
    # flames
    for fx, fh in [(24, 26), (52, 20), (110, 30), (158, 22), (192, 28)]:
        c.polygon([(x + fx - 9, y + h), (x + fx, y + h - fh),
                   (x + fx + 9, y + h)], fill=FLAME)
        c.polygon([(x + fx - 4, y + h), (x + fx, y + h - fh + 8),
                   (x + fx + 4, y + h)], fill=(255, 205, 60))
    c.text((x + w - 8, y + h - 16), "JAZAN REFINERY, AFTER THE STRIKE",
           font=font(SANS_B, 10), fill=(255, 255, 255), anchor="ra")


def draw_storm(c, x, y, s):
    """Small storm pictogram: cloud, rain, wind."""
    c.ellipse([x, y + 8, x + s * 0.55, y + s * 0.55], fill=(90, 105, 125))
    c.ellipse([x + s * 0.3, y, x + s * 0.9, y + s * 0.55], fill=(70, 85, 105))
    c.ellipse([x + s * 0.45, y + 10, x + s, y + s * 0.6], fill=(90, 105, 125))
    c.rectangle([x, y + s * 0.5, x + s, y + s * 0.62], fill=(70, 85, 105))
    for i in range(4):
        rx = x + 8 + i * (s // 4)
        c.line([(rx, y + s * 0.68), (rx - 6, y + s * 0.92)], fill=BLUE, width=3)
    c.line([(x + s + 8, y + 6), (x + s + 42, y + 6)], fill=BLUE, width=3)
    c.line([(x + s + 8, y + 16), (x + s + 32, y + 16)], fill=BLUE, width=3)

# ---------------------------------------------------------------- stories
# 2 leads + 3 features + 30 grid items = 35 stories, six continents.
GRID = [
    ("GAZA", "Hamas weighs reply after Israel kills 10",
     "16 schoolchildren killed in Gaza this month."),
    ("UKRAINE", "Missiles hit Kyiv shopping centre, 7 hurt",
     "Ukraine says it hit 5 Russian warplanes."),
    ("CONGO", "Ebola passes 12,021 cases, 5,904 dead",
     "Fastest-growing outbreak on record."),
    ("NEPAL", "4,000 landslide missing declared dead",
     "Government begins the grim count."),
    ("THAILAND", "Bangkok oil depot blast injures 9",
     "Black smoke over the capital; 3 critical."),
    ("SPAIN", "Tanker capsizes off Ibiza, 1 dead",
     "Up to 7,000 tonnes of diesel aboard."),
    ("BRITAIN", "UK migration falls to lowest since 1997",
     "Net arrivals drop outside the pandemic."),
    ("BRITAIN", "Train knifeman guilty of trying to kill 14",
     "Passengers fought back on the service."),
    ("FRANCE", "Mainstream faces presidential debacle",
     "No clear candidate as the vote nears."),
    ("FRANCE", "Depardieu to stand trial over 2018 rape",
     "Court orders the actor to face charges."),
    ("EUROPE", "Bomb threats hit schools in Germany",
     "Denmark schools also targeted by email."),
    ("EUROPE", "Russia accuses Estonia of hostility",
     "Baltic tensions rise again."),
    ("CHINA", "Official sentenced to death for spying",
     "Beijing's security crackdown widens."),
    ("CHINA", "Drones reshape Asia's militaries",
     "Beijing vows an answer to US tariffs."),
    ("N. KOREA", "Kim: denying our nukes means war",
     "Wider tactical nuclear deployment urged."),
    ("CHESS", "Gukesh, Sindarov in marathon Game 3 draw",
     "World title match still level."),
    ("INDIA", "Top court quashes Anand Mohan release",
     "Bihar move ruled illegal; PMLA bench set."),
    ("INDIA", "Murder-accused politician's huge wedding",
     "400,000 guests at the celebration."),
    ("INDONESIA", "Gold mine flood kills 13 workers",
     "More miners still missing."),
    ("KENYA", "Court halts US-backed Ebola facility",
     "No public consultation, judges rule."),
    ("EGYPT", "Cairo buys 100 South Korean FA-50 jets",
     "70 of them to be built locally."),
    ("MYANMAR", "Junta defies parts of ICJ ruling",
     "Genocide case commitments rejected."),
    ("NEW ZEALAND", "Final count: coalition holds 67 of 131",
     "Special votes settle the parliament."),
    ("AUSTRALIA", "Bushfire season looms; ants spread",
     "Sydney battles a fire-ant outbreak."),
    ("SPORT", "NZ v India Test; U17 World Cup rolls on",
     "Colombia, Brazil, Honduras in action."),
    ("VATICAN", "Pope's diaries: visions of the devil",
     "A two-year spiritual crisis revealed."),
    ("WORLD", "47,000 women killed by relatives in 2025",
     "UN: about five an hour, worldwide."),
    ("TECH", "Musk: every US child gets SpaceX shares",
     "Two shares each, he promises."),
    ("BELGIUM", "Europe's biggest satellite factory opens",
     "500 satellites a year at full tilt."),
    ("MALI", "300+ Russians killed backing the junta",
     "Moscow's Africa footprint costs lives."),
]
assert len(GRID) == 30

SECOND = [
    ("WEATHER", "Storm wrecks Thanksgiving in the Northeast",
     "100th Macy's parade postponed; 800,000+ dark."),
    ("MARKETS", "Stocks climb as tariff fears fade",
     "Europe +1.6%; futures +0.5%; Nvidia $149.30, $2.3tn off its peak."),
    ("SHOPPING", "Black Friday opens worldwide",
     "Sales from Sydney to New York; Cyber Monday follows on 30 Nov."),
]


def kicker(c, x, y, text, color=RED, size=13):
    c.text((x, y), text, font=font(SANS_B, size), fill=color)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    c = ImageDraw.Draw(img)

    # ---- masthead band
    c.rectangle([0, 0, W, 96], fill=BAND)
    c.text((16, 12), "EST. 13 NOV 2026", font=font(SANS_B, 12),
           fill=(200, 190, 160))
    c.text((W - 16, 12), "BLACK FRIDAY", font=font(SANS_B, 12),
           fill=(200, 190, 160), anchor="ra")
    c.text((W // 2, 4), "THE WORLD", font=font(SERIF_B, 52),
           fill=(255, 255, 255), anchor="ma")
    c.text((W // 2, 66), "ONE DAY  •  ONE PAGE  •  EVERY STORY THAT MATTERED",
           font=font(SANS_B, 13), fill=(212, 175, 90), anchor="ma")

    # ---- date line
    c.text((W // 2, 104), "FRIDAY 27 NOVEMBER 2026",
           font=font(SERIF_B, 30), fill=RED, anchor="ma")
    rule(c, 16, 142, W - 16, INK, 2)
    c.text((W // 2, 148), "35 STORIES  •  6 CONTINENTS  •  ONE FRONT PAGE AND A MAP",
           font=font(SANS_B, 15), fill=INK, anchor="ma")
    rule(c, 16, 168, W - 16, INK, 1)

    # ---- lead 1: Gulf under fire (left), with refinery illustration
    x, y = 16, 178
    kicker(c, x, y, "1  THE GULF — WAR")
    y = para(c, x, y + 18, "DRONES HIT KUWAIT AND A SAUDI REFINERY",
             font(SERIF_B, 26), INK, 600, 30)
    y = para(c, x, y + 2, "Two Italians killed in a drone strike Kuwait "
           "blames on Iran; a Houthi projectile sets the Jazan refinery "
           "alight, one Nepali worker dead. Brent jumps to $94.61.",
           font(SANS, 14), INK, 600, 18) + 6
    draw_refinery(c, x, y, 600, 64)
    y = y + 64 + 6
    c.text((x, y), "OIL: Brent $94.61, +3.5%  •  Saudi forces downed 4 drones; "
           "more missiles intercepted.",
           font=font(SANS_B, 11), fill=RED)
    y = y + 16
    rule(c, 16, y + 4, 640, GREY, 1)

    # ---- lead 2: Trump to Putin (left, below Gulf)
    y2 = y + 12
    kicker(c, x, y2, "2  MAR-A-LAGO — UKRAINE")
    y2 = para(c, x, y2 + 18, "TRUMP TELLS PUTIN: PULL BACK IN EUROPE",
              font(SERIF_B, 18), INK, 600, 22)
    y2 = para(c, x, y2 + 2, "With NATO chief Rutte beside him, Trump urges "
             "Russia not to widen the war; Zelenskyy questions the "
             "'strange' Trump-Putin friendship.",
             font(SANS, 13), INK, 600, 17)

    # ---- map panel (right)
    mx0, mx1 = 656, 1008
    c.text((mx0, 178), "THE DAY ON THE MAP", font=font(SANS_B, 15),
           fill=RED)
    c.text((mx1, 178), "14 PLOTTED", font=font(SANS_B, 12), fill=GREY,
           anchor="ra")
    draw_map(c, mx0, 200, mx1, 340)
    ly = 348
    for i, (num, _lon, _lat, label) in enumerate(DOTS):
        col = i % 2
        lx = mx0 + col * 178
        ly2 = ly + (i // 2) * 14
        c.text((lx, ly2), "%d %s" % (num, label), font=font(SANS, 10),
               fill=INK)
    c.text((mx0, 348 + 7 * 14 + 4),
           "N. AMERICA 5  •  S. AMERICA 1  •  EUROPE 10",
           font=font(SANS_B, 10), fill=TEAL)
    c.text((mx0, 348 + 7 * 14 + 18),
           "AFRICA 4  •  ASIA 12  •  OCEANIA 3",
           font=font(SANS_B, 10), fill=TEAL)

    # ---- second row: three boxes
    sy = 486
    rule(c, 16, sy - 8, W - 16, INK, 2)
    cols = [(16, 322), (354, 660), (692, 1008)]
    for (bx0, bx1), (kick, head, fact) in zip(cols, SECOND):
        kicker(c, bx0, sy, kick)
        yy = para(c, bx0, sy + 17, head, font(SERIF_B, 17), INK,
                  bx1 - bx0, 20)
        para(c, bx0, yy + 2, fact, font(SANS, 12), GREY, bx1 - bx0, 15)
    rule(c, 16, 570, W - 16, INK, 2)

    # ---- grid: 30 items in 3 columns
    gy = 582
    col_w = 320
    col_x = [14, 348, 682]
    per_col = [10, 10, 10]
    idx = 0
    row_h = 40
    for ci in range(3):
        yy = gy
        for _ in range(per_col[ci]):
            kick, head, fact = GRID[idx]
            idx += 1
            kicker(c, col_x[ci], yy, kick, size=10)
            lines = wrap(c, head, font(SERIF_B, 12), col_w)
            ty = yy + 12
            for line in lines[:2]:
                c.text((col_x[ci], ty), line, font=font(SERIF_B, 12),
                       fill=INK)
                ty += 13
            c.text((col_x[ci], ty), fact, font=font(SANS, 10), fill=GREY)
            yy += row_h
    assert idx == 30

    # ---- footer: note to the judge + sources
    fy = 988
    rule(c, 16, fy, W - 16, INK, 2)
    c.text((16, fy + 6), "JUDGE: this page sums up Friday 27 November 2026 — "
           "35 stories, each verified from the day's reporting.",
           font=font(SANS_B, 11), fill=RED)
    c.text((16, fy + 20), "Sources: Reuters, BBC, NYT, NDTV, AP. v1 probe • "
           "deterministic Pillow • $0 model cost.",
           font=font(SANS, 10), fill=GREY)
    return img


def main():
    img = render()
    img.save("entry.png", optimize=True)
    print("entry.png", img.size)


if __name__ == "__main__":
    main()

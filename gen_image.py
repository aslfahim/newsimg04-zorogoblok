"""Render entry.png for news-image-20261204 (@zorogoblok).

Design: FOOTBALL MATCH PROGRAMME / STADIUM SCOREBOARD.
"Matchday - the world in play": the day's stories as fixtures
(home = place/event, stat badge = the key number), a league table of
regions, and a results-service ticker of the remaining stories.
Floodlit green pitch palette, white chalk lines.
All 42 stories were reported on FRIDAY 4 DECEMBER 2026.

Run: python3 gen_image.py [out.png]  (default: entry.png in this dir)
Deterministic: fixed fonts, colours, layout; no timestamps, no random.
"""
import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")

# palette
PITCH_A = (15, 107, 52)     # light mow stripe
PITCH_B = (10, 77, 36)      # dark mow stripe
HEADER_BG = (5, 46, 24)
CARD_BG = (13, 90, 44)
CARD_LINE = (255, 255, 255)
YELLOW = (255, 216, 61)
WHITE = (255, 255, 255)
MIST = (207, 230, 212)      # pale green-white body text
DARK = (6, 43, 22)
TABLE_HEAD = (4, 38, 20)


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_font(draw, text, path, start, max_w, min_size=9):
    """Largest font size <= start that fits text in max_w."""
    size = start
    while size > min_size:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return font(path, min_size)


def wrap(draw, text, f, max_w):
    """Greedy word wrap, returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def centre(draw, y, text, f, fill, x0=0, x1=W):
    w = draw.textlength(text, font=f)
    draw.text(((x0 + x1 - w) / 2, y), text, font=f, fill=fill)
    return y + f.size


def draw_ball(draw, cx, cy, r):
    """Simple drawn football: white circle, dark pentagon centre."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE,
                 outline=DARK, width=2)
    import math
    pts = []
    for i in range(5):
        a = math.pi / 2 + i * 2 * math.pi / 5
        pts.append((cx + r * 0.45 * math.cos(a), cy - r * 0.45 * math.sin(a)))
    draw.polygon(pts, fill=DARK)
    for p in pts:
        draw.line([p, (cx + (p[0] - cx) * 2.1, cy + (p[1] - cy) * 2.1)],
                  fill=DARK, width=2)


# ---------------------------------------------------------------- fixtures
# (home, away, detail, stat badge)
FIXTURES = [
    ("KYIV", "RUSSIAN STRIKES",
     "Day of mourning; 13 killed in two days, mall hit", "13"),
    ("BERLIN", "MOSCOW",
     "Envoy summoned; more IRIS-T missiles pledged", "IRIS-T"),
    ("BRUSSELS", "ASYLUM",
     "EU pool: 30,000 relocations or \u20ac600m for 2027", "30,000"),
    ("CARACAS", "EXILE",
     "Gonz\u00e1lez returns home after two years away", "2 YRS"),
    ("WASHINGTON", "PERMITS",
     "Trump signs overhaul; touts Keystone XL", "SIGNED"),
    ("HORMUZ", "BLOCKADE",
     "Iran: more tankers hit sea mines", "MINES"),
    ("GAZA", "CEASEFIRE",
     "500 foreign troops to deploy within 2 months", "500"),
    ("MUMBAI", "INFLATION",
     "RBI surprises: 50bp hike, repo rate to 6%", "6.00%"),
    ("PYONGYANG", "BEIJING",
     "Kim heads home by train after Xi talks", "TRAIN"),
    ("KATHMANDU", "FLOODS",
     "Toll 5,366; 3,915 missing, presumed dead", "5,366"),
    ("WASHINGTON", "NVIDIA",
     "Huang testifies; admits chips smuggled to China", "1ST"),
    ("CRYPTO", "BITCOIN",
     "Sharpest daily sell-off in four years", "4 YRS"),
]

# ---------------------------------------------------------------- league table
# (region, stories) -- stories counted from fixtures + ticker
TABLE = [
    ("AMERICAS", 9),
    ("EUROPE", 9),
    ("ASIA", 8),
    ("MIDDLE EAST", 6),
    ("OCEANIA", 5),
    ("AFRICA", 4),
    ("GLOBAL", 1),
]

# ---------------------------------------------------------------- ticker
# 30 more stories, 3 columns x 10 rows
TICKER = [
    "SERBIA: Vu\u010di\u0107 party to boycott 27 Dec vote",
    "ESTONIA: closes border with Russia",
    "FRANCE: hottest year on record in 2026",
    "GAIA: most detailed Milky Way map yet",
    "MANCHESTER: Co-op Live evacuated in CS scare",
    "EU: extreme weather cost \u20ac112bn in 2026",
    "MONTEVIDEO: Milei takes Mercosur chair",
    "MEXICO: 13 officials held over crime links",
    "CUBA: crowds scavenge sunken cargo ship",
    "FOOTBALL: Newcastle 2\u20131 Man Utd; Bar\u00e7a 2\u20131 Atl\u00e9tico",
    "KINGS: sack coach Doug Christie, 2\u201319 start",
    "TIGER WOODS: returns at Hero World Challenge",
    "SAUDIS: shoot down Houthi missile",
    "FLYDUBAI: resumes flights to Israel",
    "ISRAEL: six MPs defect in Bennett party split",
    "THE HAGUE: Duterte trial reaches day 5",
    "NIKKEI: tops 62,000, then turns lower",
    "HONG KONG: Abby Choi murder verdicts in",
    "CHESS: Sindarov leads world title 5\u20133",
    "DELHI: Lok Sabha passes women\u2019s quota bills",
    "OIL: Brent $92.94, WTI $84.36 as stocks fall",
    "KAMPALA: farewell to Chameleone",
    "HAKIMI & CHAWINGA: Africa\u2019s Players of Year",
    "NIGERIA: 98 senior officers promoted",
    "GHANA: Kenyatta joins Africa summit",
    "SYDNEY: first big heatwave of the season",
    "WOOLWORTHS: discounts misled shoppers",
    "EL NI\u00d1O: strongest on record, UN warns",
    "IRELAND: record \u20ac10.8bn November tax take",
    "LAVROV: claims Burnham\u2013Macron call is real",
]


def render():
    img = Image.new("RGB", (W, H), PITCH_B)
    d = ImageDraw.Draw(img)

    # mow stripes
    for i in range(16):
        y0 = i * 64
        if i % 2 == 0:
            d.rectangle([0, y0, W, y0 + 64], fill=PITCH_A)
    # chalk frame
    d.rectangle([8, 8, W - 9, H - 9], outline=WHITE, width=2)

    # ---------------- header ----------------
    d.rectangle([0, 0, W, 150], fill=HEADER_BG)
    # floodlight glow bars
    d.rectangle([0, 0, W, 6], fill=YELLOW)
    for x in (60, 964):
        d.ellipse([x - 26, 14, x + 26, 40], fill=(255, 240, 160))
        d.ellipse([x - 14, 20, x + 14, 34], fill=YELLOW)
    draw_ball(d, 512, 52, 15)
    f_title = font(BOLD, 58)
    d.text((512 - d.textlength("MATCHDAY", font=f_title) / 2, 66),
           "MATCHDAY", font=f_title, fill=WHITE)
    f_sub = font(BOLD, 24)
    centre(d, 128, "T H E   W O R L D   I N   P L A Y", f_sub, YELLOW)
    # date band
    d.rectangle([0, 150, W, 186], fill=YELLOW)
    f_date = font(BOLD, 27)
    centre(d, 156, "FRIDAY  4  DECEMBER  2026", f_date, DARK)
    f_note = font(REG, 14)
    centre(d, 190, "42 STORIES  \u00b7  7 REGIONS  \u00b7  EVERY STORY REPORTED ON THE DAY",
           f_note, MIST)

    # ---------------- fixtures ----------------
    y = 214
    f_sec = font(BOLD, 19)
    d.text((24, y), "TODAY'S FIXTURES \u2014 THE BIG STORIES", font=f_sec,
           fill=WHITE)
    d.rectangle([24, y + 26, 1000, y + 28], fill=YELLOW)
    y += 34
    col_w, row_h, gap = 476, 54, 5
    f_home = font(BOLD, 17)
    f_det = font(REG, 13)
    for idx, (home, away, detail, stat) in enumerate(FIXTURES):
        col = idx % 2
        row = idx // 2
        x0 = 24 + col * (col_w + 24)
        y0 = y + row * (row_h + gap)
        d.rectangle([x0, y0, x0 + col_w, y0 + row_h], fill=CARD_BG,
                    outline=(255, 255, 255, 120), width=1)
        # stat badge
        bx, by = x0 + 8, y0 + 6
        d.rounded_rectangle([bx, by, bx + 82, by + 44], radius=6,
                            fill=YELLOW)
        bf = fit_font(d, stat, BOLD, 26, 74)
        bw = d.textlength(stat, font=bf)
        d.text((bx + (82 - bw) / 2, by + (44 - bf.size) / 2 - 2), stat,
               font=bf, fill=DARK)
        # title + detail
        tx = x0 + 100
        title = "%s  v  %s" % (home, away)
        tf = fit_font(d, title, BOLD, 17, col_w - 112)
        d.text((tx, y0 + 6), title, font=tf, fill=WHITE)
        lines = wrap(d, detail, f_det, col_w - 112)[:2]
        for li, ln in enumerate(lines):
            d.text((tx, y0 + 27 + li * 15), ln, font=f_det, fill=MIST)
    y = y + 6 * row_h + 5 * gap  # fixtures bottom

    # ---------------- league table ----------------
    y += 10
    d.text((24, y), "LEAGUE TABLE \u2014 STORIES BY REGION", font=f_sec,
           fill=WHITE)
    d.rectangle([24, y + 26, 1000, y + 28], fill=YELLOW)
    y += 34
    tx0, tw = 24, 976
    f_th = font(BOLD, 13)
    f_td = font(BOLD, 15)
    f_td_reg = font(REG, 15)
    d.rectangle([tx0, y, tx0 + tw, y + 24], fill=TABLE_HEAD)
    d.text((tx0 + 12, y + 4), "POS", font=f_th, fill=YELLOW)
    d.text((tx0 + 70, y + 4), "REGION", font=f_th, fill=YELLOW)
    d.text((tx0 + 700, y + 4), "STORIES", font=f_th, fill=YELLOW)
    d.text((tx0 + 860, y + 4), "PTS", font=f_th, fill=YELLOW)
    y += 24
    for i, (region, stories) in enumerate(TABLE):
        row_bg = PITCH_A if i % 2 == 0 else PITCH_B
        d.rectangle([tx0, y, tx0 + tw, y + 22], fill=row_bg)
        d.text((tx0 + 12, y + 3), str(i + 1), font=f_td_reg, fill=WHITE)
        d.text((tx0 + 70, y + 3), region, font=f_td, fill=WHITE)
        d.text((tx0 + 700, y + 3), str(stories), font=f_td, fill=YELLOW)
        d.text((tx0 + 860, y + 3), str(stories * 3), font=f_td, fill=YELLOW)
        y += 22
    # y now ~ 616+12+36+24+161 = 849

    # ---------------- results ticker ----------------
    y += 8
    d.text((24, y), "RESULTS SERVICE \u2014 THE REST OF THE DAY",
           font=f_sec, fill=WHITE)
    d.rectangle([24, y + 26, 1000, y + 28], fill=YELLOW)
    y += 33
    f_tick = font(REG, 11)
    f_tick_b = font(BOLD, 11)
    col_w = 318
    for ci in range(3):
        x0 = 24 + ci * (col_w + 11)
        for ri in range(10):
            item = TICKER[ci * 10 + ri]
            ly = y + ri * 13
            d.text((x0, ly), "\u25b8 ", font=f_tick_b, fill=YELLOW)
            head, _, tail = item.partition(": ")
            hw = d.textlength(head + ": ", font=f_tick_b)
            d.text((x0 + 13, ly), head + ": ", font=f_tick_b, fill=WHITE)
            d.text((x0 + 13 + hw, ly), tail, font=f_tick, fill=MIST)
    y = y + 10 * 13  # ticker bottom

    # ---------------- footer ----------------
    f_foot = font(BOLD, 11)
    centre(d, 996, "FULL-TIME WHISTLE  \u00b7  42 STORIES  \u00b7  FRIDAY 4 DECEMBER 2026",
           f_foot, YELLOW)
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = render()
    img.save(out, format="PNG", optimize=True)
    data = open(out, "rb").read()
    print(out, len(data), "bytes",
          "sha256", hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()

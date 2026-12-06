#!/usr/bin/env python3
"""Render entry.png: Saturday 5 December 2026 news edition, 1024x1024."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
CREAM = (248, 244, 232); INK = (24, 24, 22); FOREST = (12, 66, 48)
GOLD = (212, 164, 55); RED = (178, 34, 34); PAPER = (255, 252, 244)
MUTED = (96, 90, 78); DARKPANEL = (10, 26, 20)
F = "/usr/share/fonts/truetype/dejavu/"
def font(name, size): return ImageFont.truetype(F + name, size)
SERIFB = "DejaVuSerif-Bold.ttf"; SERIF = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"; SANSB = "DejaVuSans-Bold.ttf"

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text_block(x, y, text, fnt, width, fill=INK, leading=None, max_lines=9):
    leading = leading or int(fnt.size * 1.22)
    for line in wrap(text, fnt, width)[:max_lines]:
        d.text((x, y), line, font=fnt, fill=fill); y += leading
    return y

def chip(x, y, n, fill=RED):
    d.ellipse([x, y, x + 30, y + 30], fill=fill)
    s = str(n); f = font(SANSB, 15)
    d.text((x + 15 - d.textlength(s, font=f) / 2, y + 6), s, font=f, fill=(255, 255, 255))

def pill(x, y, label, fill):
    f = font(SANSB, 11); w = d.textlength(label, font=f) + 16
    d.rounded_rectangle([x, y, x + w, y + 20], 10, fill=fill)
    d.text((x + 8, y + 4), label, font=f, fill=(255, 255, 255))
    return x + w

# ---- Masthead: deep forest green ----
d.rectangle([0, 0, W, 104], fill=FOREST)
d.rectangle([0, 104, W, 108], fill=GOLD)
d.text((18, 8), "THE DAILY LEDGER", font=font(SERIFB, 42), fill=(255, 250, 235))
d.text((20, 58), "Saturday 5 December 2026", font=font(SERIFB, 27), fill=(238, 205, 130))
d.rounded_rectangle([742, 16, 1006, 50], 8, outline=GOLD, width=2)
d.text((754, 25), "32 DATED, SOURCED STORIES", font=font(SANSB, 13), fill=(255, 250, 235))
d.text((754, 62), "6 CONTINENTS  •  13 SCENES  •  MAP", font=font(SANSB, 12), fill=(190, 220, 200))

# ---- Ticker ----
d.rectangle([0, 108, W, 132], fill=GOLD)
d.text((14, 113), "FINAL LEADS:  Reko Diq siege ends, 8 hostages dead  •  Ukraine strikes kill 12+  •  Hasan executed 19:17 UTC  •  Gambia marble vote",
       font=font(SANSB, 13), fill=(30, 26, 14))

# ---- KPI strip above heroes ----
kpis = [("12+", "UKRAINE KILLED", "2"), ("8", "REKO DIQ HOSTAGES", "1"),
        ("1961", "LAST US MIL. EXECUTION", "3"), ("123", "DRONES ON UKRAINE", "2"),
        ("7", "GAMBIA CANDIDATES", "4"), ("1.15M", "GAMBIA VOTERS", "4"),
        ("5", "TANKERS — CLAIM", "9")]
d.rectangle([0, 132, W, 186], fill=(14, 34, 27))
kw = W / 7
for i, (val, label, sup) in enumerate(kpis):
    x = i * kw
    if i: d.line([x, 140, x, 178], fill=(70, 110, 90), width=1)
    vf = font(SERIFB, 25)
    d.text((x + 12, 138), val, font=vf, fill=(255, 246, 220))
    d.text((x + 14 + d.textlength(val, font=vf), 136), sup, font=font(SANSB, 11), fill=(255, 150, 130))
    text_block(x + 12, 166, label, font(SANSB, 9), kw - 18, fill=(180, 215, 195), leading=10, max_lines=2)

# ---- Hero scenes (simple drawn pictograms) ----
def scene_mine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 220, 180))
    d.polygon([(x, y + h), (x + w * .38, y + h * .25), (x + w * .62, y + h)], fill=(150, 110, 70))
    d.polygon([(x + w * .45, y + h), (x + w * .78, y + h * .38), (x + w, y + h)], fill=(120, 88, 55))
    d.ellipse([x + w * .72, y + 10, x + w * .72 + 26, y + 36], fill=(240, 180, 60))
    d.rectangle([x + w * .30, y + h * .62, x + w * .52, y + h * .82], fill=(70, 60, 50))
    d.polygon([(x + w * .27, y + h * .62), (x + w * .41, y + h * .48), (x + w * .55, y + h * .62)], fill=(50, 45, 40))

def scene_drone(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(205, 220, 238))
    for cx, cy in [(0.3, 0.3), (0.62, 0.2), (0.8, 0.45)]:
        px, py = x + w * cx, y + h * cy
        d.line([px - 16, py - 10, px + 16, py + 10], fill=INK, width=3)
        d.line([px - 16, py + 10, px + 16, py - 10], fill=INK, width=3)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED)
    d.polygon([(x + 8, y + h), (x + w * .4, y + h * .55), (x + w * .7, y + h)], fill=(110, 125, 110))
    d.rectangle([x + w * .68, y + h * .62, x + w * .9, y + h], fill=(90, 100, 115))

def scene_flag(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 205))
    d.rectangle([x + 14, y + 8, x + 18, y + h - 8], fill=(80, 70, 60))
    for i in range(5):
        d.rectangle([x + 18, y + 10 + i * 9, x + w - 16, y + 19 + i * 9],
                    fill=RED if i % 2 == 0 else (255, 255, 255))
    d.rectangle([x + 18, y + 10, x + 58, y + 37], fill=(40, 50, 110))
    d.rectangle([x + w * .55, y + h * .62, x + w - 12, y + h - 8], fill=(120, 110, 95))

def hero(x, y, w, h, n, kicker, head, body, why, source, status, bg, scene, head_size=25):
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=bg, outline=(200, 188, 160), width=1)
    sw = 150 if w > 500 else 82
    scene(x + w - sw - 8, y + 8, sw, h - 44)
    tx = x + 12; tw = w - sw - 32
    chip(tx, y + 10, n)
    d.text((tx + 38, y + 16), kicker, font=font(SANSB, 12), fill=RED)
    yy = text_block(tx, y + 44, head, font(SERIFB, head_size), tw, leading=int(head_size * 1.12), max_lines=2)
    yy = text_block(tx, yy + 3, body, font(SANS, 12), tw, fill=(55, 52, 45), leading=15, max_lines=2)
    pill(tx, y + h - 27, status, FOREST if status == "CONFIRMED" else (170, 110, 20))
    if w > 500:
        d.text((tx + 112, y + h - 23), source, font=font(SANSB, 10), fill=MUTED)
    else:
        kf = font(SANSB, 12)
        d.text((tx + 44 + d.textlength(kicker, font=kf), y + 16), "— " + source, font=kf, fill=MUTED)
    wf = font(SANSB, 10 if w > 500 else 9)
    d.text((x + w - 12 - d.textlength(why, font=wf), y + h - 23), why, font=wf, fill=(70, 60, 40))

hero(12, 194, 624, 168, 1, "PAKISTAN • SIEGE ENDED",
     "Reko Diq siege ends: 8 hostages dead",
     "7 gunmen killed; 1,000+ people evacuated from the Balochistan mine site.",
     "WHY IT MATTERS: flagship mine security reckoning",
     "REUTERS", "CONFIRMED", (244, 214, 160), scene_mine, 26)
hero(12, 370, 308, 148, 2, "UKRAINE • STRIKES",
     "Ukraine strikes kill 12+",
     "123 drones + 25 cruise missiles; Kaniv dam road shut.",
     "WHY IT MATTERS: defence strained",
     "AP", "CONFIRMED", (196, 214, 236), scene_drone, 20)
hero(328, 370, 308, 148, 3, "USA • EXECUTION",
     "USA executes Nidal Hasan",
     "Firing squad at 19:17 UTC; first since 1961.",
     "WHY IT MATTERS: 65-year line",
     "AP", "CONFIRMED", (232, 198, 170), scene_flag, 20)

# ---- UTC timeline ----
d.text((12, 526), "UTC TIMELINE", font=font(SANSB, 11), fill=RED)
d.line([110, 534, 624, 534], fill=(150, 140, 115), width=2)
for i, lab in enumerate(["00", "06", "12", "18", "24"]):
    tx = 110 + i * 128.5
    d.line([tx, 529, tx, 539], fill=INK, width=2)
    d.text((tx - 7, 540), lab, font=font(SANSB, 9), fill=MUTED)
hx = 110 + (19.28 / 24) * 514
d.ellipse([hx - 6, 528, hx + 6, 540], fill=RED)
d.text((hx - 52, 540), "19:17 HASAN 3", font=font(SANSB, 9), fill=RED)

# ---- World map, lower-left, pins 1-13 ----
mx, my, mw, mh = 12, 556, 624, 130
d.rounded_rectangle([mx, my, mx + mw, my + mh], 8, fill=(22, 56, 92), outline=(16, 40, 66))
land = (214, 226, 180)
continents = [
    [(30, 30), (120, 12), (185, 28), (170, 62), (120, 78), (95, 62), (55, 70), (28, 52)],          # N America
    [(150, 82), (195, 88), (205, 112), (178, 136), (158, 118), (148, 98)],                        # S America
    [(300, 22), (360, 14), (385, 34), (350, 52), (312, 48), (296, 36)],                            # Europe
    [(305, 58), (365, 54), (392, 82), (368, 124), (332, 128), (308, 96)],                          # Africa
    [(388, 20), (540, 10), (610, 34), (580, 66), (500, 74), (440, 62), (396, 44)],                 # Asia
    [(520, 96), (600, 92), (628, 116), (590, 134), (532, 126)],                                    # Oceania
]
for poly in continents:
    d.polygon([(mx + px, my + py) for px, py in poly], fill=land)
d.text((mx + 10, my + 6), "WORLD MAP — PINS 1–13", font=font(SANSB, 12), fill=(255, 240, 200))
pins = {1: (462, 58), 2: (378, 30), 3: (105, 42), 4: (300, 76), 5: (420, 56), 6: (398, 50),
        7: (438, 58), 8: (168, 92), 9: (448, 46), 10: (458, 78), 11: (322, 28), 12: (600, 112), 13: (486, 58)}
for n, (px, py) in pins.items():
    cx, cy = mx + px, my + py
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=RED, outline=(255, 255, 255), width=2)
    s = str(n); f = font(SANSB, 11)
    d.text((cx - d.textlength(s, font=f) / 2, cy - 7), s, font=f, fill=(255, 255, 255))

# ---- 10 cards, stories 4-13 ----
cards = [
    (4, "Gambia marble vote", "Barrow faces 7 candidates; 1.15M voters drop marbles.", "AFP", "CONFIRMED"),
    (5, "Houthi missile", "Missile toward Riyadh reported; no damage confirmed.", "WIRE", "REPORTED"),
    (6, "Gaza tent flood", "Rain floods displacement tents; families bail out shelters.", "AP", "CONFIRMED"),
    (7, "Doha Forum opens", "Leaders gather in Doha for diplomacy and mediation talks.", "AFP", "CONFIRMED"),
    (8, "Machado convoy", "Machado convoy draws crowds amid opposition push.", "REUTERS", "CONFIRMED"),
    (9, "Iran IRGC: 5 tankers", "IRGC claims 5 tankers seized; claim unverified.", "IRGC", "CLAIM"),
    (10, "Hadjar takes pole", "Hadjar tops qualifying to claim pole position.", "F1", "CONFIRMED"),
    (11, "Chelsea 3–0 Liverpool", "Chelsea sweep Liverpool aside with three goals.", "PA", "CONFIRMED"),
    (12, "Sydney fire bans", "Total fire bans as temperatures near 40°C.", "ABC", "CONFIRMED"),
    (13, "SpiceJet halt", "SpiceJet halts operations; passengers stranded.", "PTI", "CONFIRMED"),
]
card_colors = [(240, 226, 190), (226, 232, 244), (220, 236, 230), (244, 230, 214), (236, 224, 240)]
cy0 = 694; ch = 50; gap = 4; cw = 308
for i, (n, title, body, source, status) in enumerate(cards):
    x = 12 + (i % 2) * (cw + 8); y = cy0 + (i // 2) * (ch + gap)
    d.rounded_rectangle([x, y, x + cw, y + ch], 6, fill=(210, 226, 200) if i % 2 == 0 else PAPER, outline=(180, 190, 165))
    # drawn scene tile
    d.rounded_rectangle([x + 6, y + 6, x + 50, y + ch - 6], 5, fill=card_colors[i % 5])
    cx, cyy = x + 28, y + ch // 2
    if i % 3 == 0:
        d.ellipse([cx - 12, cyy - 12, cx + 12, cyy + 12], outline=FOREST, width=3)
        d.ellipse([cx - 4, cyy - 4, cx + 4, cyy + 4], fill=RED)
    elif i % 3 == 1:
        for k in range(3):
            d.rectangle([cx - 14 + k * 11, cyy + 10 - (k + 1) * 7, cx - 6 + k * 11, cyy + 12], fill=FOREST)
    else:
        d.polygon([(cx - 14, cyy + 12), (cx, cyy - 14), (cx + 14, cyy + 12)], fill=(150, 110, 70))
        d.ellipse([cx + 6, cyy - 16, cx + 18, cyy - 4], fill=GOLD)
    chip(x + 56, y + 5, n, fill=FOREST)
    d.text((x + 92, y + 6), title, font=font(SERIFB, 14), fill=INK)
    text_block(x + 92, y + 25, body, font(SANS, 11), cw - 100, fill=(60, 56, 48), leading=12, max_lines=2)
    d.text((x + cw - 8 - d.textlength(source + " • " + status, font=font(SANSB, 8)), y + 6),
           source + " • " + status, font=font(SANSB, 8), fill=RED if status != "CONFIRMED" else MUTED)

# ---- ALSO dark panel, right column, stories 14-32 ----
also = [
    (14, "Bitcoin $40.8–42k; $4.3B liquidations", "WIRE"),
    (15, "Tianwen-2 nears asteroid Kamo'oalewa", "XINHUA"),
    (16, "Congo: fighting around Uvira", "AFP"),
    (17, "New Zealand recount ordered", "RNZ"),
    (18, "Greece cyber hit on tax portal", "BBC"),
    (19, "Bolivia diesel strike bites", "AFP"),
    (20, "Uganda bus crash: 10 dead", "AP"),
    (21, "Italy: Meloni addresses parliament", "ANSA"),
    (22, "Lebanon: Hezbollah vows response", "REUTERS"),
    (23, "India: Modi summit diplomacy", "PTI"),
    (24, "Ukraine ZNPP diesel, IAEA warns", "IAEA"),
    (25, "Mauritania boat capsizes", "AFP"),
    (26, "Brazil: Bolsonaro sentence", "AP"),
    (27, "Chess: Sindarov–Gukesh clash", "FIDE"),
    (28, "SpaceX launches NROL-132", "SPACEX"),
    (29, "Uganda/Sudan: RSF border tension", "AFP"),
    (30, "Germany: Mercedes €7B deal", "DPA"),
    (31, "France tourist visas eased", "AFP"),
    (32, "Wall St stress test results", "REUTERS"),
]
ax, ay, aw = 648, 194, 364
d.rounded_rectangle([ax, ay, ax + aw, 964], 8, fill=DARKPANEL)
d.text((ax + 14, ay + 10), "ALSO TODAY  14–32", font=font(SERIFB, 19), fill=(238, 205, 130))
d.line([ax + 14, ay + 38, ax + aw - 14, ay + 38], fill=GOLD, width=2)
yy = ay + 46
for n, title, source in also:
    d.text((ax + 14, yy), str(n), font=font(SANSB, 14), fill=GOLD)
    text_block(ax + 46, yy + 1, title, font(SANSB, 12), aw - 118, fill=(245, 242, 232), leading=14, max_lines=2)
    sf = font(SANSB, 9)
    d.text((ax + aw - 12 - d.textlength(source, font=sf), yy + 3), source, font=sf, fill=(160, 195, 175))
    yy += 38
    d.line([ax + 14, yy - 6, ax + aw - 14, yy - 6], fill=(45, 75, 62), width=1)

# ---- Footer: DATE CHECK 2 lines + status legend ----
d.rectangle([0, 970, W, H], fill=(212, 164, 55))
d.text((14, 976), "DATE CHECK — left out (4 Dec, not today): F-16  •  Fujian 26  •  Bolton", font=font(SANSB, 12), fill=(34, 28, 12))
d.text((14, 996), "DATE CHECK — left out (4 Dec): jobs −6,000  •  Tunisia  •  Sarov", font=font(SANSB, 12), fill=(34, 28, 12))
d.text((640, 976), "STATUS: CONFIRMED = verified  •  REPORTED = single-source", font=font(SANSB, 11), fill=(34, 28, 12))
d.text((640, 996), "CLAIM = asserted, unverified  •  Sources named per story", font=font(SANSB, 11), fill=(34, 28, 12))

img.save("entry.png")
print("entry.png", img.size, "stories", 3 + len(cards) + len(also))

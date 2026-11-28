#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Render the front page from stories.py.

The grammar is the point: a navy top bar, the date as masthead, region counts,
a UTC strip, three heroes beside a numbers panel, two rows of five cards with
one drawn subject each, a numbered ALSO list, a pinned map, then the honesty
furniture (date check, how-sure legend, sources). Thirteen pictured, 23 briefs.

Bands come from HEIGHTS: every block is created from it and the cursor advances
by the same value, so a height edit can never desynchronise from the layout.
Deterministic: no clock, no network, no unseeded randomness.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

import stories as S_

FS = 2                      # supersampling factor
W = 1024 * FS
FONT_DIR = os.environ.get("FONT_DIR", "/usr/share/fonts/truetype/dejavu")


def ft(name, size):
    path = name if name.startswith("/") else os.path.join(FONT_DIR, name)
    if not os.path.exists(path):
        raise FileNotFoundError(f"font missing: {path}")
    return ImageFont.truetype(path, int(size * FS))


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS, SANS_B = "DejaVuSans.ttf", "DejaVuSans-Bold.ttf"

CREAM, PAPER = (247, 242, 231), (253, 250, 243)
NAVY, RED, GOLD, INK, GREY, LINE = (16, 38, 63), (168, 32, 28), (198, 148, 42), (26, 26, 26), (92, 92, 92), (178, 168, 148)
SKY, SKY2, SLATE = (214, 226, 236), (188, 205, 222), (70, 84, 102)
GREEN_OK = (44, 110, 60)

CHIP_FILL = {"REPORTED": GREEN_OK, "CLAIM": GOLD, "ONGOING": (36, 92, 160), "FORECAST": (36, 92, 160)}

img = Image.new("RGB", (W, W), CREAM)
d = ImageDraw.Draw(img)
_cache = {}


def F(name, size):
    key = (name, size)
    if key not in _cache:
        _cache[key] = ft(name, size)
    return _cache[key]


def rect(x, y, w, h, fill=None, outline=None, width=1):
    d.rectangle([x * FS, y * FS, (x + w) * FS - 1, (y + h) * FS - 1],
                fill=fill, outline=outline, width=max(1, int(width * FS)))


def line(x1, y1, x2, y2, fill=INK, width=1):
    d.line([x1 * FS, y1 * FS, x2 * FS, y2 * FS], fill=fill, width=max(1, int(width * FS)))


def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x * FS, y * FS), s, font=font, fill=fill, anchor=anchor)


def tw(s, font):
    return d.textlength(s, font=font) / FS


def fit(s, name, max_w, start):
    size = start
    while size > 10 and tw(s, F(name, size)) > max_w:
        size -= 2
    return F(name, size)


def wrap(s, font, max_w):
    out, cur = [], ""
    for word in s.split():
        trial = (cur + " " + word).strip()
        if tw(trial, font) <= max_w:
            cur = trial
        else:
            out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def para(x, y, s, font, max_w, leading, fill=INK, max_lines=None):
    lines = wrap(s, font, max_w)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines[-1] and tw(lines[-1] + "…", font) > max_w:
            lines[-1] = lines[-1][:-1]
        lines[-1] += "…"
    for ln in lines:
        text(x, y, ln, font, fill)
        y += leading
    return y


def chip(x, y, label, fill):
    f = F(SANS_B, 8.5)
    w = tw(label, f) + 10
    rect(x, y, w, 13, fill=fill)
    text(x + w / 2, y + 2.2, label, f, fill=(255, 255, 255), anchor="ma")


def badge(x, y, n):
    d.ellipse([x * FS, y * FS, (x + 17) * FS, (y + 17) * FS], fill=NAVY)
    text(x + 8.5, y + 2.5, str(n), F(SANS_B, 10), fill=(255, 255, 255), anchor="ma")


def corner_tag(x, y, w, label, fill):
    bw = tw(label, F(SANS_B, 10)) + 12
    rect(x + w - bw - 5, y + 5, bw, 18, fill=fill)
    text(x + w - bw / 2 - 5, y + 7.5, label, F(SANS_B, 10), fill=(255, 255, 255), anchor="ma")


# ------------------------------------------------------------------ scenes
# One bold subject per panel; a second competing shape is what reads as clutter.

def _chart(x, y, w, h, bg, pts, tag, tag_fill=GREEN_OK):
    rect(x, y, w, h, fill=bg)
    x0, y0, x1, y1 = x + w * .10, y + h * .84, x + w * .88, y + h * .16
    pts = [(x0 + (x1 - x0) * px, y0 - (y0 - y1) * py) for px, py in pts]
    for a, b in zip(pts, pts[1:]):
        line(a[0], a[1], b[0], b[1], fill=GREEN_OK, width=3)
    for px, py in pts:
        d.ellipse([(px - 2.6) * FS, (py - 2.6) * FS, (px + 2.6) * FS, (py + 2.6) * FS], fill=GREEN_OK)
    corner_tag(x, y, w, tag, tag_fill)


def sc_drone(x, y, w, h):
    rect(x, y, w, h, fill=(118, 130, 148))
    cx, cy = x + w * .44, y + h * .52
    d.polygon([((cx - w * .34) * FS, (cy + h * .16) * FS), (cx * FS, (cy - h * .34) * FS),
               ((cx + w * .34) * FS, (cy + h * .16) * FS), ((cx + w * .10) * FS, (cy + h * .10) * FS),
               ((cx + w * .05) * FS, (cy + h * .30) * FS), ((cx - w * .05) * FS, (cy + h * .30) * FS),
               ((cx - w * .10) * FS, (cy + h * .10) * FS)], fill=(12, 14, 18))
    d.ellipse([(cx - 7) * FS, (cy - 4) * FS, (cx + 7) * FS, (cy + 10) * FS], fill=RED)
    corner_tag(x, y, w, "155", RED)


def sc_tanker(x, y, w, h):
    rect(x, y, w, h, fill=SKY2)
    rect(x, y + h * .62, w, h * .38, fill=(52, 84, 118))
    hx, hy, hw, hh = x + w * .10, y + h * .52, w * .80, h * .16
    d.polygon([(hx * FS, hy * FS), ((hx + hw) * FS, hy * FS),
               ((hx + hw * .94) * FS, (hy + hh) * FS), ((hx + hw * .06) * FS, (hy + hh) * FS)],
              fill=(30, 30, 34))
    rect(hx + hw * .08, hy - h * .10, hw * .70, h * .10, fill=(96, 40, 36))
    rect(hx + hw * .80, hy - h * .24, hw * .09, h * .24, fill=(30, 30, 34))
    corner_tag(x, y, w, "$96.57", NAVY)


def sc_seats(x, y, w, h):
    rect(x, y, w, h, fill=PAPER)
    cx, cy, idx = x + w / 2, y + h * .92, 0
    for r, count in [(34, 22), (48, 30), (62, 38)]:
        for i in range(count):
            a = math.pi * (i + .5) / count
            px, py = cx + r * math.cos(a) * 1.55, cy - r * math.sin(a)
            col = NAVY if idx < 65 else (168, 60, 52)
            if idx >= 125:
                col = GOLD
            d.ellipse([(px - 3.4) * FS, (py - 3.4) * FS, (px + 3.4) * FS, (py + 3.4) * FS], fill=col)
            idx += 1
    corner_tag(x, y, w, "66 NEEDED", RED)


def sc_storm(x, y, w, h):
    rect(x, y, w, h, fill=SLATE)
    cx, cy = x + w * .42, y + h * .42
    for dx, dy, r in [(0, 0, 30), (-30, 6, 22), (30, 4, 24), (-8, -14, 20), (16, -12, 18)]:
        d.ellipse([(cx + dx - r) * FS, (cy + dy - r * .62) * FS,
                   (cx + dx + r) * FS, (cy + dy + r * .62) * FS], fill=(226, 232, 238))
    for i in range(9):
        px, py = x + 12 + i * (w - 24) / 8, y + h * .78 + (i % 3) * 4
        d.ellipse([(px - 2) * FS, (py - 2) * FS, (px + 2) * FS, (py + 2) * FS], fill=(255, 255, 255))
    corner_tag(x, y, w, "961,000 OUT", NAVY)


def sc_radar(x, y, w, h):
    rect(x, y, w, h, fill=(196, 178, 140))
    cx, by = x + w * .40, y + h * .92
    line(cx, by, cx, by - h * .52, fill=(40, 40, 40), width=3)
    d.polygon([(cx * FS, (by - h * .52) * FS), ((cx - w * .26) * FS, (by - h * .86) * FS),
               ((cx + w * .26) * FS, (by - h * .86) * FS)], fill=(40, 40, 40))
    d.ellipse([(cx - 4) * FS, (by - h * .60) * FS, (cx + 4) * FS, (by - h * .52) * FS], fill=RED)
    corner_tag(x, y, w, "2 KILLED", RED)


def sc_missile(x, y, w, h):
    rect(x, y, w, h, fill=(52, 58, 70))
    cx = x + w * .46
    d.polygon([((cx - 11) * FS, (y + h * .92) * FS), ((cx - 11) * FS, (y + h * .34) * FS),
               (cx * FS, (y + h * .10) * FS), ((cx + 11) * FS, (y + h * .34) * FS),
               ((cx + 11) * FS, (y + h * .92) * FS)], fill=(18, 20, 24))
    for sgn in (-1, 1):
        d.polygon([((cx + sgn * 11) * FS, (y + h * .92) * FS), ((cx + sgn * 22) * FS, (y + h * .98) * FS),
                   ((cx + sgn * 11) * FS, (y + h * .80) * FS)], fill=(18, 20, 24))
    d.ellipse([(cx - 4) * FS, (y + h * .40) * FS, (cx + 4) * FS, (y + h * .48) * FS], fill=RED)


def sc_chart_up(x, y, w, h):
    _chart(x, y, w, h, (233, 238, 226),
           [(0, .25), (.25, .38), (.5, .34), (.75, .62), (1, .85)], "+1.60%")


def sc_skyline(x, y, w, h):
    rect(x, y, w, h, fill=(240, 230, 216))
    base = y + h * .86
    for i, bh in enumerate([.30, .45, .40, .62, .80]):
        rect(x + w * .10 + i * w * .16, base - h * bh, w * .10, h * bh, fill=(178, 44, 40))
    corner_tag(x, y, w, "+4.2%", (178, 44, 40))


def sc_stars(x, y, w, h):
    rect(x, y, w, h, fill=(30, 52, 110))
    cx, cy, r = x + w * .36, y + h * .52, h * .32
    for i in range(12):
        a = 2 * math.pi * i / 12 - math.pi / 2
        px, py = cx + r * math.cos(a), cy + r * math.sin(a)
        d.polygon([(px * FS, (py - 4.5) * FS), ((px - 4) * FS, (py + 3) * FS),
                   ((px + 4) * FS, (py + 3) * FS)], fill=GOLD)
    corner_tag(x, y, w, "NO DEAL", RED)


def sc_balloon(x, y, w, h):
    rect(x, y, w, h, fill=(206, 220, 234))
    cx, cy = x + w * .42, y + h * .46
    d.ellipse([(cx - 30) * FS, (cy - 20) * FS, (cx + 30) * FS, (cy + 20) * FS], fill=(198, 84, 60))
    d.polygon([((cx - 6) * FS, (cy + 18) * FS), ((cx + 6) * FS, (cy + 18) * FS),
               (cx * FS, (cy + 34) * FS)], fill=(150, 60, 44))
    line(cx - 14, cy + 32, cx - 20, y + h * .96, fill=GREY, width=1.5)
    line(cx + 14, cy + 32, cx + 20, y + h * .96, fill=GREY, width=1.5)
    corner_tag(x, y, w, "POSTPONED", NAVY)


def sc_rubble(x, y, w, h):
    rect(x, y, w, h, fill=(238, 214, 178))
    d.ellipse([(x + w * .62) * FS, (y + h * .10) * FS, (x + w * .86) * FS, (y + h * .52) * FS], fill=(226, 158, 60))
    for bx, bw_, bh in [(.04, .16, .44), (.22, .12, .30), (.36, .18, .52), (.56, .12, .34),
                        (.70, .16, .42), (.88, .10, .28)]:
        rect(x + w * bx, y + h - h * bh, w * bw_, h * bh, fill=(74, 62, 54))
    corner_tag(x, y, w, "SURVIVED", NAVY)


def sc_shelter(x, y, w, h):
    rect(x, y, w, h, fill=(226, 222, 206))
    cx, cy = x + w * .42, y + h * .50
    d.polygon([((cx - 20) * FS, (cy - 18) * FS), ((cx + 20) * FS, (cy - 18) * FS),
               ((cx + 20) * FS, (cy + 6) * FS), (cx * FS, (cy + 24) * FS),
               ((cx - 20) * FS, (cy + 6) * FS)], fill=(90, 104, 74))
    rect(cx - 2.5, cy - 11, 5, 20, fill=(255, 255, 255))
    rect(cx - 8, cy - 6, 16, 5, fill=(255, 255, 255))
    corner_tag(x, y, w, "17 DEAD", RED)


SCENES = {"drone": sc_drone, "tanker": sc_tanker, "seats": sc_seats, "storm": sc_storm,
          "radar": sc_radar, "missile": sc_missile, "chart_up": sc_chart_up,
          "skyline": sc_skyline, "stars": sc_stars, "balloon": sc_balloon,
          "rubble": sc_rubble, "shelter": sc_shelter}


def card(x, y, w, h, n, kicker, headline, summary, source, chip_label, scene, hero=False):
    rect(x, y, w, h, fill=PAPER, outline=LINE)
    sh = 78 if hero else 38
    SCENES[scene](x + 3, y + 3, w - 6, sh)
    badge(x + 7, y + 7, n)
    ky = y + sh + 9
    text(x + 8, ky, kicker, F(SANS_B, 9.5 if hero else 8.5), fill=RED)
    hf = F(SERIF_B, 14.5 if hero else 12.5)
    hy = para(x + 8, ky + (15 if hero else 13), headline, hf, w - 16,
              17 if hero else 15, max_lines=3 if hero else 2)
    para(x + 8, hy + 1, summary, F(SANS, 10.5 if hero else 9), w - 16,
         12 if hero else 10.5, fill=(52, 52, 52), max_lines=2)
    text(x + 8, y + h - 15, source, F(SANS, 8.5), fill=GREY)
    chip(x + w - (tw(chip_label, F(SANS_B, 8.5)) + 10) - 7, y + h - 17, chip_label,
         CHIP_FILL[chip_label])


# ------------------------------------------------------------------ bands
HEIGHTS = {"topbar": 25, "masthead": 88, "strap": 20, "chips": 20, "timeline": 30,
           "stats": 44, "heroes": 200, "row1": 128, "row2": 128, "also": 266,
           "datecheck": 36, "footer": 34}
BAND, y = {}, 0
for name, h in HEIGHTS.items():
    BAND[name] = (y, y + h)
    y += h
assert y <= 1024, f"bands overflow the canvas: {y}"

GAP, M = 8, 12


def assert_clear(band, label, bottom):
    start = BAND[band][0]
    assert bottom <= start, f"{label} bottom {bottom:.1f} overlaps band {band} at {start}"


# ------------------------------------------------------------------ header
y0 = BAND["topbar"][0]
rect(0, y0, 1024, HEIGHTS["topbar"], fill=NAVY)
text(M, y0 + 6, S_.BRAND, F(SANS_B, 11.5), fill=(255, 255, 255))
head = f"{S_.story_count()} STORIES · {len(S_.REGIONS)} REGIONS · ALL FROM THIS ONE DAY"
text(1024 - M, y0 + 6, head, F(SANS_B, 11.5), fill=(255, 255, 255), anchor="ra")
assert tw(S_.BRAND, F(SANS_B, 11.5)) + tw(head, F(SANS_B, 11.5)) + 3 * M <= 1024

assert S_.story_count() == 56, f"page carries {S_.story_count()} stories, not 56"
assert S_.region_total() == S_.story_count(), "region counts do not sum to the story count"

my = BAND["masthead"][0]
mf = fit(S_.MASTHEAD_DATE, SERIF_B, 996, 92)
text(512, my, S_.MASTHEAD_DATE, mf, fill=NAVY, anchor="ma")
bot = my + tw("X", mf) * 0.75
rect(M, BAND["masthead"][1] - 3, 1000, 2, fill=NAVY)
assert_clear("strap", "masthead rule", BAND["masthead"][1])

sy = BAND["strap"][0]
assert tw(S_.STRAP, F(SERIF_I, 15.5)) <= 1000, "strap wider than the page"
text(512, sy, S_.STRAP, F(SERIF_I, 15.5), fill=RED, anchor="ma")

cy = BAND["chips"][0]
rx = M
for name, count, col in S_.REGIONS:
    label = f"{name} {count}"
    w = tw(label, F(SANS_B, 9)) + 12
    rect(rx, cy, w, 16, fill=col)
    text(rx + w / 2, cy + 2.5, label, F(SANS_B, 9), fill=(255, 255, 255), anchor="ma")
    rx += w + 5
assert rx <= 1024 - M, f"region chips overflow: {rx:.0f}"

ty = BAND["timeline"][0]
rect(M, ty, 1000, 30, fill=NAVY)
text(M + 10, ty + 7, "FRIDAY · UTC", F(SANS_B, 11), fill=GOLD)
sx = 128
for tme, lab in S_.TIMELINE:
    text(sx, ty + 4, tme, F(SANS_B, 11.5), fill=(255, 255, 255))
    text(sx, ty + 17, lab, F(SANS, 8), fill=(205, 216, 230))
    sx += 148
assert sx - 148 + tw(S_.TIMELINE[-1][1], F(SANS, 8)) <= 1012

# ------------------------------------------------------------------ stat strip
ty2 = BAND["stats"][0]
rect(M, ty2, 1000, 38, fill=NAVY)
tw_ = 1000 / len(S_.STATS)
for i, (big, cap) in enumerate(S_.STATS):
    sx2 = M + i * tw_
    text(sx2 + 6, ty2 + 3, big, F(SERIF_B, 15), fill=GOLD)
    para(sx2 + 6, ty2 + 22, cap, F(SANS, 7), tw_ - 10, 9, fill=(205, 216, 230), max_lines=1)

# ------------------------------------------------------------------ heroes + numbers
HY = BAND["heroes"][0]
HH, HW = 198, 244
for i, st in enumerate(S_.HEROES):
    card(M + i * (HW + GAP), HY, HW, HH, *st, hero=True)
assert_clear("row1", "hero cards", HY + HH)

nx = M + 3 * (HW + GAP)
rect(nx, HY, 1024 - M - nx, HH, fill=NAVY)
text(nx + 14, HY + 12, "THE DAY IN NUMBERS", F(SANS_B, 13), fill=GOLD)
ny = HY + 30
for big, cap in S_.NUMBERS:
    text(nx + 14, ny, big, F(SERIF_B, 16.5), fill=(255, 255, 255))
    para(nx + 14, ny + 21, cap, F(SANS, 8), 1024 - M - nx - 24, 10.5,
         fill=(196, 208, 224), max_lines=1)
    ny += 27
assert ny <= HY + HH, "numbers panel overflows its band"

# ------------------------------------------------------------------ card rows
CW = 193
ROW_H = 126
for band, rows in (("row1", S_.ROW1), ("row2", S_.ROW2)):
    ry = BAND[band][0]
    for i, st in enumerate(rows):
        card(M + i * (CW + GAP), ry, CW, ROW_H, *st)
    assert_clear("row2" if band == "row1" else "also", f"{band} cards", ry + ROW_H)
    assert M + (len(rows) - 1) * (CW + GAP) + CW <= 1024 - M, f"{band} overflows horizontally"

# ------------------------------------------------------------------ also + map
AY = BAND["also"][0]
text(M, AY, "ALSO ON FRIDAY 27 NOVEMBER", F(SANS_B, 12), fill=NAVY)
rect(M, AY + 20, 730, 1.5, fill=NAVY)
af = F(SANS, 9)
for i, item in enumerate(S_.ALSO):
    col, row = divmod(i, 22)
    ax, ayy = M + col * 372, AY + 24 + row * 11.0
    text(ax, ayy, str(14 + i), F(SANS_B, 9.5), fill=RED)
    para(ax + 22, ayy, item, af, 342, 11.5, max_lines=1)
assert AY + 24 + 21 * 11.0 + 10 <= BAND["also"][1]

MX, MW, MH = 758, 254, 138
rect(MX, AY, MW, MH, fill=(233, 238, 240), outline=LINE)
text(MX + 8, AY + 5, "WHERE IT HAPPENED", F(SANS_B, 9.5), fill=NAVY)
text(MX + MW - 8, AY + 5, "pins = pictured stories", F(SANS, 8), fill=GREY, anchor="ra")
BLOBS = [[(18, 30), (70, 24), (86, 40), (66, 58), (44, 54), (26, 44)],
         [(52, 66), (70, 62), (74, 82), (62, 106), (50, 88)],
         [(108, 26), (132, 24), (138, 40), (120, 44), (108, 38)],
         [(110, 50), (140, 48), (146, 68), (132, 94), (116, 80), (108, 64)],
         [(140, 24), (205, 22), (216, 40), (196, 54), (168, 50), (150, 40)],
         [(196, 68), (214, 64), (226, 76), (240, 98), (228, 108), (206, 88), (192, 78)]]
for blob in BLOBS:
    d.polygon([((MX + px) * FS, (AY + 16 + py) * FS) for px, py in blob], fill=(178, 192, 168))
for n, (px, py) in S_.PINS.items():
    cx, cy2 = MX + px, AY + 16 + py
    assert px < MW and py < MH - 16, f"pin {n} falls outside the map"
    d.ellipse([(cx - 6.5) * FS, (cy2 - 6.5) * FS, (cx + 6.5) * FS, (cy2 + 6.5) * FS], fill=RED)
    text(cx, cy2 - 4.5, str(n), F(SANS_B, 8), fill=(255, 255, 255), anchor="ma")
assert_clear("datecheck", "map", AY + MH)

# ------------------------------------------------------------------ honesty furniture
DY = BAND["datecheck"][0]
rect(M, DY, 1000, 34, fill=PAPER, outline=RED, width=1.5)
text(20, DY + 4, S_.DATE_CHECK_LABEL, F(SANS_B, 10), fill=RED)
text(992, DY + 4, S_.DATE_CHECK_TAG, F(SANS_B, 9), fill=RED, anchor="ra")
for i, item in enumerate(S_.DATE_CHECK_ITEMS):
    col, row = divmod(i, 4)
    text(20 + col * 372, DY + 18 + row * 9.5, "x " + item, F(SANS, 8.5), fill=INK)

FY = BAND["footer"][0]
hbot = para(M, FY, S_.HOW_SURE, F(SANS, 9), 1000, 11.5, max_lines=2)
text(M, hbot + 2, S_.SOURCES, F(SANS, 8.5), fill=GREY)
assert hbot + 15 <= 1024, "footer runs off the canvas"
assert tw(S_.SOURCES, F(SANS, 8.5)) <= 1000, "sources line wider than the page"

img = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print(f"wrote entry.png {img.size} {os.path.getsize('entry.png')} bytes")

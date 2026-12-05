#!/usr/bin/env python3
"""Draw 'THE WORLD IN ONE PAGE' — a newspaper front page summarising
Sunday 6 December 2026 world news. Stdlib + PIL only. Output: entry.png 1024x1024."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 243, 234)   # off-white newsprint
INK = (18, 18, 18)        # near-black
RULE = (120, 110, 95)     # thin rule grey-brown
MUTED = (90, 84, 72)

def font(bold=False, serif=False, size=28):
    candidates = []
    if serif:
        candidates += [
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold else
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        ]
    else:
        candidates += [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default(size=size)

def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def draw_wrapped(draw, x, y, text, fnt, max_w, fill=INK, leading=6):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y

# ---- Small scene illustrations (simple flat shapes) ----
def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 84, 110))          # storm sky
    for i in range(14):                                            # rain
        rx = x + 12 + (i * 67) % (w - 20)
        ry = y + 6 + (i * 13) % (h - 22)
        d.line([rx, ry, rx - 5, ry + 12], fill=(190, 210, 225), width=2)
    for i in range(3):                                             # tents
        tx = x + 30 + i * (w // 3)
        d.polygon([(tx, y + h - 8), (tx + 34, y + h - 42), (tx + 68, y + h - 8)],
                  fill=(226, 214, 178), outline=(120, 100, 70))
        d.line([tx + 34, y + h - 42, tx + 34, y + h - 8], fill=(120, 100, 70), width=2)
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(46, 66, 88))    # wet ground

def scene_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(22, 26, 48))           # night sky
    for i, (sx, sy) in enumerate([(0.12, 0.2), (0.3, 0.12), (0.55, 0.28), (0.8, 0.15), (0.92, 0.35)]):
        d.ellipse([x + sx * w - 2, y + sy * h - 2, x + sx * w + 2, y + sy * h + 2],
                  fill=(240, 240, 220))
    d.polygon([(x + w - 14, y + h - 6), (x + w - 14, y + 16),
               (x + w - 40, y + h - 6)], fill=(120, 118, 110))    # tower
    for k in range(4):                                             # lit windows
        d.rectangle([x + w - 34 + (k % 2) * 10, y + 24 + (k // 2) * 12,
                     x + w - 28 + (k % 2) * 10, y + 32 + (k // 2) * 12],
                    fill=(240, 200, 90))
    cx, cy = x + int(w * 0.42), y + int(h * 0.42)                  # intercept burst
    for ang in range(0, 360, 45):
        import math
        ex = cx + int(20 * math.cos(math.radians(ang)))
        ey = cy + int(20 * math.sin(math.radians(ang)))
        d.line([cx, cy, ex, ey], fill=(240, 180, 60), width=3)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 220, 120))
    d.arc([x + 8, y + h - 30, x + int(w * 0.55), y + h + 6], 200, 340,
          fill=(200, 200, 200), width=2)                          # missile trail

def scene_texas(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(176, 118, 16))         # dusk sky
    d.ellipse([x + w - 46, y + 8, x + w - 14, y + 40], fill=(245, 220, 150))
    for i, bh in enumerate([0.55, 0.8, 0.62, 0.9, 0.7]):           # skyline
        bx = x + 10 + i * (w // 5)
        bw = w // 5 - 12
        d.rectangle([bx, y + h - int(h * bh), bx + bw, y + h - 6], fill=(64, 52, 44))
        for wy in range(2):
            d.rectangle([bx + 4, y + h - int(h * bh) + 8 + wy * 16,
                         bx + 12, y + h - int(h * bh) + 16 + wy * 16], fill=(245, 220, 150))
    d.rectangle([x, y + h - 6, x + w, y + h], fill=(52, 44, 38))   # street

def scene_pakistan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 196, 160))        # desert dusk
    d.polygon([(x, y + h), (x + int(w * 0.3), y + 12), (x + int(w * 0.55), y + h)],
              fill=(120, 96, 66))
    d.polygon([(x + int(w * 0.45), y + h), (x + int(w * 0.75), y + 6),
               (x + w, y + h)], fill=(96, 76, 52))
    d.rectangle([x + int(w * 0.42), y + h - 30, x + int(w * 0.62), y + h - 6],
                fill=(40, 32, 24))                                # mine entrance
    d.ellipse([x + int(w * 0.7), y + 8, x + int(w * 0.7) + 26, y + 34],
              fill=(245, 220, 150))                               # sun

def scene_gambia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(32, 96, 56))           # green field
    d.rectangle([x + int(w * 0.36), y + h - 40, x + int(w * 0.64), y + h - 6],
                fill=(226, 214, 178))                             # ballot box
    d.rectangle([x + int(w * 0.36), y + h - 48, x + int(w * 0.64), y + h - 40],
                fill=(180, 40, 32))                              # lid
    d.ellipse([x + int(w * 0.48), y + h - 46, x + int(w * 0.52), y + h - 42],
              fill=(18, 18, 18))                                  # slot
    for i in range(5):                                             # crowd dots
        d.ellipse([x + 14 + i * 16, y + h - 18, x + 24 + i * 16, y + h - 8],
                  fill=(247, 243, 234))
    for i in range(5):                                             # queue on the right
        d.ellipse([x + w - 24 - i * 16, y + h - 18, x + w - 14 - i * 16, y + h - 8],
                  fill=(247, 243, 234))

SCENES = {"gaza": scene_gaza, "riyadh": scene_riyadh, "texas": scene_texas,
          "pakistan": scene_pakistan, "gambia": scene_gambia}

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

M = 36  # outer margin

# ---- Masthead ----
d.rectangle([0, 0, W, 118], fill=(24, 24, 24))
d.text((W // 2, 26), "THE WORLD IN ONE PAGE",
       font=font(bold=True, serif=True, size=58), fill=(247, 243, 234), anchor="ma")
d.text((W // 2, 92), "SUNDAY  ·  6 DECEMBER 2026",
       font=font(bold=True, size=22), fill=(212, 175, 105), anchor="ma")
d.line([M, 134, W - M, 134], fill=RULE, width=2)
d.text((W // 2, 142), "FIVE STORIES THAT DEFINED THE DAY  —  IN ONE IMAGE",
       font=font(size=18), fill=MUTED, anchor="ma")
d.line([M, 172, W - M, 172], fill=RULE, width=2)

# ---- Panels ----
# (key, label, accent, headline, summary, source)
STORIES = [
    ("gaza", "GAZA", (32, 64, 110),
     "Winter floods swamp Gaza's tent camps",
     "More than 103,000 tents are flooded and 220,000 displaced people hit as heavy rain soaks Gaza; aid groups warn of disease and cold as winter sets in.",
     "Associated Press"),
    ("riyadh", "RIYADH", (150, 40, 32),
     "Coalition downs missile bound for Riyadh",
     "Saudi air defences intercept a Houthi missile aimed at Riyadh; civil defence alerts the city, then says the danger has passed.",     "Associated Press"),
    ("texas", "TEXAS", (176, 118, 16),
     "ICE agent critically injures man in Texas shooting",
     "An immigration agent shoots a man in San Antonio after a traffic stop; police say he is critical, ICE says stable, and two inquiries open.",
     "Agence France-Presse"),
    ("pakistan", "PAKISTAN", (90, 40, 90),
     "Gunmen attack mine camp in Pakistan",
     "Five people are killed and foreign hostages seized in a militant attack on a gold mine in the south-west of the country.",
     "Associated Press"),
    ("gambia", "GAMBIA", (32, 96, 56),
     "Gambia votes; results due tonight",
     "Gambians voted on Saturday in a presidential poll; incumbent Adama Barrow seeks a third term; results are due tonight.",
     "Al Jazeera"),
]

def panel(x, y, w, h, key, label, accent, headline, summary, source, scene_h=48):
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=2)
    d.rectangle([x, y, x + w, y + 34], fill=accent)
    d.text((x + 12, y + 6), label, font=font(bold=True, size=19), fill=(255, 255, 255))
    d.text((x + w - 12, y + 8), source.upper(), font=font(size=13),
           fill=(255, 255, 255), anchor="ra")
    SCENES[key](d, x + 2, y + 36, w - 4, scene_h)
    ty = y + 36 + scene_h + 10
    y2 = draw_wrapped(d, x + 14, ty, headline, font(bold=True, serif=True, size=26),
                      w - 28, leading=4)
    draw_wrapped(d, x + 14, y2 + 4, summary, font(size=18), w - 28, fill=(52, 48, 40), leading=4)

COL_W = (W - 2 * M - 16) // 2
LEAD_H = 220
ROW_H = 222
panel(M, 188, W - 2 * M, LEAD_H, *STORIES[0], scene_h=56)
panel(M, 188 + LEAD_H + 16, COL_W, ROW_H, *STORIES[1])
panel(M + COL_W + 16, 188 + LEAD_H + 16, COL_W, ROW_H, *STORIES[2])
panel(M, 188 + LEAD_H + 16 + ROW_H + 16, COL_W, ROW_H, *STORIES[3])
panel(M + COL_W + 16, 188 + LEAD_H + 16 + ROW_H + 16, COL_W, ROW_H, *STORIES[4])

# ---- Small strip ----
sy = 188 + LEAD_H + 16 + 2 * (ROW_H + 16) + 2
d.line([M, sy, W - M, sy], fill=RULE, width=2)
draw_wrapped(d, M, sy + 12,
             "ALSO: China tunnel fire kills 26 — a truck blaze traps motorists in Fujian's Jikeng tunnel, "
             "the world's deadliest road tunnel fire in years (Agence France-Presse).  ·  Chess: Game 10 today — "
             "Gukesh, trailing Sindarov 3½–5½, has White in Geneva (FIDE).",
             font(size=18), W - 2 * M, fill=MUTED, leading=4)
d.line([M, H - 34, W - M, H - 34], fill=RULE, width=1)
d.text((W // 2, H - 28), "All stories as reported on 6 December 2026  ·  Sources named in each panel",
       font=font(size=14), fill=MUTED, anchor="ma")

img.save(OUT, format="PNG", optimize=True)
print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")

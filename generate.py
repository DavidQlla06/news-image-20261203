#!/usr/bin/env python3
"""news-image-20261203: draw one 1024x1024 PNG summing up the world news of
Thursday 3 December 2026. Fresh code written for this edition only.

Layout: newspaper front page. Masthead names the day; lead story is the
Russian strike on a Kyiv shopping centre; four panels cover the Hormuz
tanker-mine claim, Bitcoin's two-year low, Jensen Huang's Senate grilling
and Nepal's flood-dead declaration; a footer strip carries four more
verified stories from the same day. All drawing is done with Pillow
primitives; no network, no external images, no randomness (a fixed seed
drives the few star positions, so the output is deterministic).
"""
import random

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT_DIR = "/usr/share/fonts/truetype"
SERIF_B = f"{FONT_DIR}/dejavu/DejaVuSerif-Bold.ttf"
SERIF = f"{FONT_DIR}/dejavu/DejaVuSerif.ttf"
SANS_B = f"{FONT_DIR}/liberation/LiberationSans-Bold.ttf"
SANS = f"{FONT_DIR}/liberation/LiberationSans-Regular.ttf"

PAPER = (244, 239, 228)
INK = (20, 20, 20)
RED = (179, 18, 31)
NAVY = (18, 30, 61)
NAVY_LT = (35, 48, 84)
GOLD = (212, 160, 32)
WHITE = (255, 255, 255)
GREY = (90, 90, 90)
PANEL_BG = (255, 255, 255)
RULE = (120, 110, 95)


def font(path, size):
    return ImageFont.truetype(path, size)


def vgrad(draw, x0, y0, x1, y1, top, bottom):
    """Vertical gradient as stacked 1px bands."""
    h = max(1, y1 - y0)
    for i in range(h):
        t = i / h
        c = tuple(int(top[j] + (bottom[j] - top[j]) * t) for j in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def wrap(text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading=None):
    """Draw lines of text; returns y after the last line."""
    lh = leading or int(fnt.size * 1.22)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def fit_lines(text, fnt, max_w, max_lines):
    """Wrap text; if it needs more lines than allowed, shrink the font."""
    size = fnt.size
    path = fnt.path
    while size > 12:
        f = font(path, size)
        lines = wrap(text, f, max_w)
        if len(lines) <= max_lines:
            return lines, f
        size -= 1
    f = font(path, size)
    return wrap(text, f, max_w)[:max_lines], f


# ---------------------------------------------------------------- illustrations

def draw_kyiv(draw, x0, y0, w, h):
    """Night skyline: a shopping centre burning after a missile strike."""
    vgrad(draw, x0, y0, x0 + w, y0 + h, (11, 16, 38), (38, 52, 92))
    rng = random.Random(7)
    for _ in range(26):
        sx = x0 + rng.randint(6, w - 6)
        sy = y0 + rng.randint(6, int(h * 0.45))
        r = rng.choice([1, 1, 2])
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(230, 230, 220))
    # distant skyline
    base = y0 + h
    for bx, bw, bh in [(0, 70, 60), (80, 55, 90), (150, 80, 55), (250, 60, 105),
                       (330, 70, 70), (420, 60, 95)]:
        draw.rectangle([x0 + bx, base - bh, x0 + bx + bw, base], fill=(16, 22, 44))
    # main building with a broken roof
    bx0, bx1 = x0 + 120, x0 + 400
    by0, by1 = base - 190, base
    draw.rectangle([bx0, by0 + 26, bx1, by1], fill=(28, 30, 38))
    draw.polygon([(bx0, by0 + 26), (bx0 + 90, by0 - 6), (bx0 + 150, by0 + 26),
                  (bx0 + 210, by0 + 4), (bx1, by0 + 26)], fill=(28, 30, 38))
    # lit windows
    for wx in range(bx0 + 18, bx1 - 24, 34):
        for wy in range(by0 + 52, by1 - 24, 36):
            if (wx // 34 + wy // 36) % 3:
                draw.rectangle([wx, wy, wx + 16, wy + 20], fill=(255, 196, 90))
    # fire glow and flames on the roof
    cx, cy = x0 + 265, by0 + 8
    for r, col in [(70, (255, 110, 20)), (50, (255, 150, 40)), (34, (255, 200, 70))]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    draw.polygon([(cx - 40, cy + 14), (cx - 22, cy - 44), (cx - 6, cy - 4),
                  (cx + 10, cy - 50), (cx + 24, cy - 8), (cx + 40, cy + 14)],
                 fill=(255, 220, 90))
    # smoke columns (kept inside the panel)
    for i, (sx, sy, sr) in enumerate([(cx - 46, cy - 56, 18), (cx - 8, cy - 84, 22),
                                      (cx + 34, cy - 66, 16), (cx + 4, cy - 96, 22)]):
        col = (110 + i * 8, 110 + i * 8, 118 + i * 8)
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=col)
    draw.rectangle([x0, base - 8, x0 + w, base], fill=(10, 12, 22))


def draw_hormuz(draw, x0, y0, w, h):
    """Dusk strait: a tanker, an explosion, a mine in the water."""
    vgrad(draw, x0, y0, x0 + w, y0 + int(h * 0.62), (64, 40, 26), (214, 120, 52))
    draw.ellipse([x0 + w - 42, y0 + 12, x0 + w - 10, y0 + 44], fill=(255, 214, 140))
    sea_y = y0 + int(h * 0.62)
    draw.rectangle([x0, sea_y, x0 + w, y0 + h], fill=(16, 42, 74))
    for i in range(4):
        wy = sea_y + 14 + i * 16
        draw.line([(x0 + 8, wy), (x0 + w - 8, wy)], fill=(40, 80, 120), width=2)
    # tanker silhouette
    tx0, tx1 = x0 + 18, x0 + w - 22
    ty = sea_y + 26
    draw.rectangle([tx0, ty, tx1, ty + 26], fill=(12, 14, 18))
    draw.rectangle([tx0 + 14, ty - 18, tx0 + 52, ty], fill=(12, 14, 18))
    draw.rectangle([tx0 + 58, ty - 10, tx0 + 66, ty], fill=(12, 14, 18))
    # explosion burst above the tanker
    ex, ey = x0 + int(w * 0.62), ty - 34
    for r, col in [(34, (255, 120, 20)), (22, (255, 170, 50)), (12, (255, 225, 120))]:
        draw.ellipse([ex - r, ey - r, ex + r, ey + r], fill=col)
    pts = []
    for k in range(12):
        ang = k * 30
        import math
        r = 46 if k % 2 == 0 else 20
        pts.append((ex + r * math.cos(math.radians(ang)),
                    ey + r * math.sin(math.radians(ang))))
    draw.polygon(pts, fill=(255, 190, 60))
    # naval mine in the foreground water
    mx, my = x0 + 30, y0 + h - 26
    for k in range(8):
        import math
        a = math.radians(k * 45)
        draw.line([(mx, my), (mx + 16 * math.cos(a), my + 16 * math.sin(a))],
                  fill=(8, 10, 12), width=3)
    draw.ellipse([mx - 11, my - 11, mx + 11, my + 11], fill=(8, 10, 12))
    # flame reflection on the water
    for i, rw in enumerate([10, 16, 8]):
        rx = ex - rw // 2 + (i - 1) * 4
        draw.rectangle([rx, ty + 30 + i * 8, rx + rw, ty + 36 + i * 8],
                       fill=(255, 150, 40))


def draw_bitcoin(draw, x0, y0, w, h):
    """Orange coin and a plunging red chart."""
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(16, 22, 40))
    cx, cy, r = x0 + w // 2, y0 + 62, 44
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 200, 120), width=3)
    bf = font(SANS_B, 62)
    draw.text((cx, cy - 4), "B", font=bf, fill=WHITE, anchor="mm")
    draw.line([(cx - 12, cy - 34), (cx - 12, cy + 34)], fill=WHITE, width=4)
    draw.line([(cx + 12, cy - 34), (cx + 12, cy + 34)], fill=WHITE, width=4)
    # plunging chart
    pts = [(x0 + 14, y0 + 128), (x0 + 48, y0 + 134), (x0 + 82, y0 + 130),
           (x0 + 116, y0 + 152), (x0 + 148, y0 + 176)]
    draw.line(pts, fill=(230, 40, 40), width=5, joint="curve")
    ax, ay = pts[-1]
    draw.polygon([(ax, ay + 12), (ax - 12, ay - 4), (ax + 10, ay - 8)], fill=(230, 40, 40))
    draw.text((x0 + 14, y0 + h - 26), "-13%", font=font(SANS_B, 26), fill=(230, 40, 40))


def draw_huang(draw, x0, y0, w, h):
    """Senate hearing: Capitol dome, desk, microphones, witness."""
    vgrad(draw, x0, y0, x0 + w, y0 + h, (24, 36, 64), (58, 74, 110))
    cx = x0 + w // 2
    # Capitol dome silhouette
    draw.rectangle([cx - 52, y0 + 92, cx + 52, y0 + 118], fill=(226, 226, 216))
    for i, cw in enumerate([96, 84, 68, 48, 26]):
        draw.rectangle([cx - cw // 2, y0 + 78 - i * 9, cx + cw // 2, y0 + 88 - i * 9],
                       fill=(226, 226, 216))
    draw.rectangle([cx - 3, y0 + 26, cx + 3, y0 + 40], fill=(226, 226, 216))
    draw.ellipse([cx - 6, y0 + 18, cx + 6, y0 + 30], fill=(226, 226, 216))
    for i in range(5):
        col_x = cx - 44 + i * 22
        draw.rectangle([col_x, y0 + 118, col_x + 8, y0 + 146], fill=(226, 226, 216))
    draw.rectangle([cx - 58, y0 + 146, cx + 58, y0 + 152], fill=(226, 226, 216))
    # witness at the desk
    draw.ellipse([cx - 16, y0 + 118, cx + 16, y0 + 150], fill=(20, 20, 24))
    draw.polygon([(cx - 34, y0 + h), (cx - 30, y0 + 152), (cx + 30, y0 + 152),
                  (cx + 34, y0 + h)], fill=(20, 20, 24))
    # desk
    draw.rectangle([x0 + 8, y0 + 158, x0 + w - 8, y0 + h - 8], fill=(96, 58, 32))
    draw.rectangle([x0 + 8, y0 + 158, x0 + w - 8, y0 + 166], fill=(120, 76, 44))
    # microphones
    for mx in (cx - 52, cx + 52):
        draw.line([(mx, y0 + 158), (mx - 8, y0 + 132)], fill=(30, 30, 30), width=3)
        draw.ellipse([mx - 14, y0 + 122, mx - 2, y0 + 134], fill=(30, 30, 30))
    # nameplate
    draw.rectangle([cx - 26, y0 + 168, cx + 26, y0 + 182], fill=(240, 236, 220))
    draw.text((cx, y0 + 175), "NVIDIA", font=font(SANS_B, 11),
              fill=(20, 20, 20), anchor="mm")


def draw_nepal(draw, x0, y0, w, h):
    """Himalayan peaks above flood water; small houses in the torrent."""
    vgrad(draw, x0, y0, x0 + w, y0 + int(h * 0.55), (168, 196, 220), (226, 232, 238))
    # mountain layers
    draw.polygon([(x0, y0 + 108), (x0 + 55, y0 + 22), (x0 + 110, y0 + 108)],
                 fill=(96, 116, 140))
    draw.polygon([(x0 + 42, y0 + 40), (x0 + 55, y0 + 22), (x0 + 68, y0 + 40)],
                 fill=(245, 245, 245))
    draw.polygon([(x0 + 70, y0 + 108), (x0 + 128, y0 + 8), (x0 + 170, y0 + 108)],
                 fill=(70, 90, 118))
    draw.polygon([(x0 + 112, y0 + 32), (x0 + 128, y0 + 8), (x0 + 144, y0 + 32)],
                 fill=(245, 245, 245))
    draw.polygon([(x0 + 130, y0 + 108), (x0 + 168, y0 + 52), (x0 + 200, y0 + 108)],
                 fill=(110, 128, 150))
    # flood water
    wy = y0 + 108
    draw.rectangle([x0, wy, x0 + w, y0 + h], fill=(64, 130, 168))
    for i in range(3):
        yy = wy + 16 + i * 20
        for k in range(4):
            xx = x0 + 6 + k * 44 + (i * 12)
            draw.arc([xx, yy, xx + 30, yy + 12], 0, 180, fill=(220, 240, 250), width=3)
    # houses caught in the water
    for hx, hy, tilt in [(x0 + 22, wy + 34, 0), (x0 + 96, wy + 52, 0)]:
        draw.rectangle([hx, hy, hx + 34, hy + 22], fill=(150, 96, 52))
        draw.polygon([(hx - 3, hy), (hx + 17, hy - 14), (hx + 37, hy)],
                     fill=(120, 40, 32))
        draw.rectangle([hx + 12, hy + 8, hx + 22, hy + 22], fill=(40, 40, 40))
    # debris plank
    draw.line([(x0 + 60, wy + 76), (x0 + 108, wy + 70)], fill=(120, 82, 44), width=5)


# ---------------------------------------------------------------- composition

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    def clip_art(art, x0, y0, w, h):
        """Draw an illustration onto its own layer, then paste it: nothing
        can spill past the panel's edges."""
        layer = Image.new("RGB", (w, h))
        art(ImageDraw.Draw(layer), 0, 0, w, h)
        img.paste(layer, (x0, y0))

    # outer frame
    d.rectangle([10, 10, W - 10, H - 10], outline=INK, width=3)
    d.rectangle([18, 18, W - 18, H - 18], outline=RULE, width=1)

    # ---- masthead: the day, named plainly
    d.text((W // 2, 44), "T H E   W O R L D   I N   O N E   I M A G E",
           font=font(SANS_B, 20), fill=GREY, anchor="mm")
    d.text((W // 2, 88), "THURSDAY, 3 DECEMBER 2026",
           font=font(SERIF_B, 50), fill=INK, anchor="mm")
    d.line([(28, 122), (W - 28, 122)], fill=INK, width=3)
    d.line([(28, 128), (W - 28, 128)], fill=INK, width=1)

    # ---- lead story: Kyiv
    lx, ly, lw, lh = 28, 140, 512, 306
    clip_art(draw_kyiv, lx, ly, lw, lh)
    d.rectangle([lx, ly, lx + lw, ly + lh], outline=INK, width=2)
    tx = lx + lw + 20
    tw = W - 28 - tx
    d.text((tx, 152), "KYIV, UKRAINE", font=font(SANS_B, 21), fill=RED)
    head = ["MISSILE HITS KYIV", "MALL \u2014 4 KILLED"]
    text_block(d, tx, 182, head, font(SANS_B, 40), INK, leading=46)
    d.line([(tx, 282), (tx + tw, 282)], fill=RULE, width=2)
    body = ("A Russian strike sets an Obolon shopping centre "
            "ablaze, a day after attacks killed 21 across Ukraine.")
    lines, bf = fit_lines(body, font(SANS, 24), tw, 5)
    text_block(d, tx, 296, lines, bf, INK, leading=30)

    # ---- section label
    d.text((28, 462), "MORE FROM 3 DECEMBER", font=font(SANS_B, 18), fill=GREY)
    d.line([(238, 470), (W - 28, 470)], fill=RULE, width=1)

    # ---- four panels
    panels = [
        ("HORMUZ", "TANKER HITS MINE\nIN HORMUZ",
         "Iran says a tanker exploded and burned in the strait \u2014 "
         "the fifth such claim in two days. Unverified.",
         draw_hormuz),
        ("MARKETS", "BITCOIN'S\n2-YEAR LOW",
         "Down 13% to about $51,000 as quantum fears rattle "
         "crypto markets.",
         draw_bitcoin),
        ("WASHINGTON", "HUANG GRILLED\nIN SENATE",
         "Nvidia's chief admits AI chips were smuggled into China.",
         draw_huang),
        ("NEPAL", "NEPAL DECLARES\n3,915 DEAD",
         "Missing from August's glacier floods are declared dead; "
         "the toll is now 5,366.",
         draw_nepal),
    ]
    px0, py0, pw, ph, gap = 28, 482, 484, 196, 12
    for i, (kick, head, body, art) in enumerate(panels):
        x = px0 + (i % 2) * (pw + gap)
        y = py0 + (i // 2) * (ph + gap)
        d.rectangle([x, y, x + pw, y + ph], fill=PANEL_BG, outline=INK, width=2)
        iw = 150
        clip_art(art, x, y, iw, ph)
        d.line([(x + iw, y), (x + iw, y + ph)], fill=INK, width=2)
        tx2 = x + iw + 14
        tw2 = x + pw - 14 - tx2
        d.text((tx2, y + 12), kick, font=font(SANS_B, 16), fill=RED)
        hy = y + 34
        for line in head.split("\n"):
            d.text((tx2, hy), line, font=font(SANS_B, 25), fill=INK)
            hy += 30
        lines, bf = fit_lines(body, font(SANS, 19), tw2, 3)
        text_block(d, tx2, hy + 6, lines, bf, (50, 50, 50), leading=23)

    # ---- footer strip: more verified stories from the same day
    fx0, fy0, fx1, fy1 = 28, 892, W - 28, 996
    d.rectangle([fx0, fy0, fx1, fy1], fill=NAVY)
    d.text((fx0 + 16, fy0 + 22), "ALSO TODAY \u2014 3 DECEMBER",
           font=font(SANS_B, 18), fill=GOLD)
    foot1 = ("Houthi missile debris injures 4 in Riyadh   \u2022   "
             "Gaza hospitals ration fuel as deliveries stop")
    foot2 = ("Germany summons Russia's envoy over Kyiv embassy blast   "
             "\u2022   Eisenkot's coalition bid back on track")
    for j, line in enumerate((foot1, foot2)):
        f = font(SANS, 20)
        while f.getlength(line) > fx1 - fx0 - 32 and f.size > 14:
            f = font(SANS, f.size - 1)
        d.text((fx0 + 16, fy0 + 48 + j * 26), line, font=f, fill=WHITE)

    img.save(OUT, "PNG", optimize=True)
    import os
    size = os.path.getsize(OUT)
    print(f"saved {OUT}: {img.size[0]}x{img.size[1]}, {size} bytes "
          f"({size / 1048576:.2f} MiB), limit 1048576")


if __name__ == "__main__":
    main()

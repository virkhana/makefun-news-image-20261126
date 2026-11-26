#!/usr/bin/env python3
"""Paint the front page for Thursday 26 November 2026.

A one-page newspaper, 1024x1024, drawn with Pillow from fixed text and
fixed positions, so every run paints the same bytes. No network, no
clock, no randomness: the picture is fully determined by this file.

Run:  python3 draw.py        (writes entry.png next to this file)
Needs: Pillow and the DejaVu fonts in /usr/share/fonts/truetype/dejavu/.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)      # warm newsprint cream
INK = (26, 26, 26)           # near-black text
GREEN = (22, 56, 43)         # deep green masthead
GREEN_DARK = (14, 38, 28)
RED = (166, 25, 46)          # date band and kickers
GOLD = (176, 138, 46)        # thin rules
GREY = (107, 107, 107)       # small print
SKY = (217, 230, 240)        # lead illustration sky
STEEL = (43, 58, 74)         # skyline silhouette
FLAME = (232, 122, 26)       # refinery flame
CREAM = (246, 241, 229)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_I = lambda s: font("DejaVuSans.ttf", s)  # no oblique face installed


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, max_w, text, fnt, fill=INK, leading=None, spacing=0):
    """Draw wrapped text; returns the y just below the last line."""
    if leading is None:
        leading = fnt.size + 6
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading + spacing
    return y


def hline(draw, x0, x1, y, fill=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(draw, x, y, text):
    draw.text((x, y), text, font=SANS_B(15), fill=RED)
    return y + 22


def headline(draw, x, y, max_w, text, size=30):
    fnt = SERIF_B(size)
    return block(draw, x, y, max_w, text, fnt, leading=size + 7)


def body(draw, x, y, max_w, text, size=16):
    return block(draw, x, y, max_w, text, SANS(size), leading=size + 7)


def draw_lead_picture(draw, x0, y0, x1, y1):
    """Riyadh at night: skyline, refinery towers, a flame, two missile
    trails meeting their intercept bursts."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY)
    # distant skyline
    base = y1 - 14
    for bx, bw, bh in [(0, 52, 96), (58, 34, 128), (98, 44, 84), (148, 30, 118),
                       (184, 56, 70), (246, 36, 104), (288, 48, 88)]:
        draw.rectangle([x0 + bx, base - bh, x0 + bx + bw, base], fill=STEEL)
    # lit windows
    for wx, wy in [(12, base - 80), (30, base - 56), (70, base - 110),
                   (108, base - 66), (160, base - 96), (200, base - 52),
                   (256, base - 84), (300, base - 66)]:
        draw.rectangle([x0 + wx, wy, x0 + wx + 6, wy + 8], fill=(240, 200, 90))
    # refinery towers on the right
    tx = x1 - 96
    draw.rectangle([tx, y0 + 118, tx + 14, base], fill=(70, 70, 70))
    draw.rectangle([tx + 22, y0 + 96, tx + 36, base], fill=(70, 70, 70))
    draw.rectangle([tx - 6, y0 + 112, tx + 42, y0 + 118], fill=(70, 70, 70))
    # flame on the taller tower
    fx, fy = tx + 29, y0 + 96
    draw.polygon([(fx - 9, fy), (fx, fy - 26), (fx + 9, fy),
                  (fx + 4, fy - 8), (fx, fy - 2), (fx - 4, fy - 8)],
                 fill=FLAME)
    draw.polygon([(fx - 4, fy), (fx, fy - 14), (fx + 4, fy)], fill=(250, 210, 90))
    # missile trails: two arcs from the upper left, intercepted mid-sky
    draw.line([(x0 + 6, y0 + 18), (x0 + 120, y0 + 74)], fill=RED, width=3)
    draw.line([(x0 + 30, y0 + 8), (x0 + 168, y0 + 88)], fill=RED, width=3)
    # intercept bursts
    for cx, cy in [(x0 + 120, y0 + 74), (x0 + 168, y0 + 88)]:
        for dx, dy in [(0, -12), (0, 12), (-12, 0), (12, 0),
                       (-8, -8), (8, -8), (-8, 8), (8, 8)]:
            draw.line([(cx, cy), (cx + dx, cy + dy)], fill=(255, 190, 60), width=2)
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(255, 220, 120))
    # ground
    draw.rectangle([x0, base, x1, y1], fill=(24, 34, 44))


def draw_eu_stars(draw, cx, cy, r=26):
    """A blue disc with a ring of twelve gold stars."""
    import math
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(31, 58, 147))
    for i in range(12):
        a = math.pi * 2 * i / 12 - math.pi / 2
        sx, sy = cx + int((r - 8) * math.cos(a)), cy + int((r - 8) * math.sin(a))
        draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(250, 210, 90))


def draw_jet(draw, x, y, s=1.0):
    """A small jet silhouette, nose to the right."""
    pts = [(x, y + 10 * s), (x + 34 * s, y + 4 * s), (x + 78 * s, y + 8 * s),
           (x + 92 * s, y + 10 * s), (x + 78 * s, y + 12 * s),
           (x + 34 * s, y + 16 * s), (x + 30 * s, y + 22 * s),
           (x + 18 * s, y + 22 * s), (x + 12 * s, y + 12 * s)]
    draw.polygon(pts, fill=(60, 60, 60))
    draw.polygon([(x + 40 * s, y + 8 * s), (x + 52 * s, y - 6 * s),
                  (x + 60 * s, y - 6 * s), (x + 54 * s, y + 8 * s)],
                 fill=(60, 60, 60))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- frame: double rule around the whole page ----
    d.rectangle([12, 12, W - 13, H - 13], outline=INK, width=2)
    d.rectangle([18, 18, W - 19, H - 19], outline=GOLD, width=1)

    # ---- masthead ----
    d.rectangle([28, 28, 996, 124], fill=GREEN)
    title = "THE GLOBAL LEDGER"
    tw = d.textlength(title, font=SERIF_B(58))
    d.text(((W - tw) / 2, 36), title, font=SERIF_B(58), fill=CREAM)
    tag = "T H E   W O R L D ' S   N E W S   ·   I N   O N E   P A G E"
    tw2 = d.textlength(tag, font=SANS(15))
    d.text(((W - tw2) / 2, 100), tag, font=SANS(15), fill=(200, 214, 200))

    # ---- date band ----
    d.rectangle([28, 132, 996, 164], fill=RED)
    date = "THURSDAY  26  NOVEMBER  2026"
    dw = d.textlength(date, font=SANS_B(20))
    d.text(((W - dw) / 2, 139), date, font=SANS_B(20), fill=(255, 255, 255))

    # ---- lead story: text left, picture right ----
    lx, lw = 28, 560
    y = 182
    y = kicker(d, lx, y, "GULF  ·  MISSILES OVER RIYADH")
    y = headline(d, lx, y + 2, lw,
                 "Houthis strike Saudi refinery; Riyadh says missiles downed", 40)
    y = body(d, lx, y + 6, lw,
             "Yemen's Houthis claimed attacks on Saudi Arabia's Ras Tanura "
             "refinery and its ports, sending Brent crude up 3.5%. Saudi air "
             "defences said they destroyed two ballistic missiles fired at "
             "Riyadh.", 17)
    y = body(d, lx, y + 2, lw,
             "A blast near a tanker west of Dubai added to the fears.", 16)

    px0, py0, px1, py1 = 616, 182, 996, 392
    draw_lead_picture(d, px0, py0, px1, py1)
    cap = "Saudi defences said they destroyed two missiles."
    d.text((px0, py1 + 8), cap, font=SANS_I(13), fill=GREY)

    hline(d, 28, 996, 448, fill=INK, width=2)
    hline(d, 28, 996, 452, fill=GOLD, width=1)

    # ---- middle row: two stories ----
    my = 470
    col_w = 468
    # left: Brussels
    x = 28
    y = kicker(d, x, my, "BRUSSELS")
    draw_eu_stars(d, x + 132, my + 10, r=10)
    y = headline(d, x, y + 2, col_w,
                 "EU leaders clash over €45bn Ukraine loan", 27)
    body(d, x, y + 6, col_w,
         "Leaders met in Brussels to bridge divisions over a big new loan "
         "for Ukraine next year and the bloc's 2028–34 budget, with the "
         "summit exposing the deepest rift in years.", 15)
    # right: Ukraine war
    x = 528
    draw_jet(d, x, my + 78, s=0.9)
    y = kicker(d, x + 96, my, "WAR IN UKRAINE")
    y = headline(d, x + 96, y + 2, col_w - 96,
                 "Kyiv says it hit five jets at Russian airbase", 27)
    body(d, x, y + 6, col_w,
         "Ukraine said it damaged three MiG-31s and two Su-34s at "
         "Savasleyka airbase east of Moscow. Russia hit a Kyiv shopping "
         "mall with ballistic missiles, wounding seven.", 15)

    hline(d, 28, 996, 664, fill=INK, width=1)

    # ---- bottom row: three stories ----
    by = 682
    bw = 304
    cols = [
        ("PYONGYANG",
         "Kim orders wider spread of tactical nukes",
         "Kim Jong Un said North Korea should deploy tactical nuclear "
         "weapons across more domains, state media KCNA reported, calling "
         "denial of its nuclear status a declaration of war."),
        ("SPACE",
         "FCC clears SpaceX plan for a million satellites",
         "The US regulator approved SpaceX's orbital data centres — up to "
         "one million Starlink satellites — with the first launch expected "
         "in 2027."),
        ("MARKETS",
         "AI sell-off drags Nasdaq toward bear market",
         "Nvidia fell 3.9% as AI shares slid again and the Nasdaq neared "
         "bear territory. The S&P 500 lost 2.2% on the day."),
    ]
    for i, (kick, head, txt) in enumerate(cols):
        x = 28 + i * (bw + 28)
        y = kicker(d, x, by, kick)
        y = headline(d, x, y + 2, bw, head, 23)
        body(d, x, y + 4, bw, txt, 14)
        if i < 2:
            d.line([(x + bw + 14, by), (x + bw + 14, 884)], fill=GOLD, width=1)

    # ---- markets strip ----
    d.rectangle([28, 900, 996, 936], fill=GREEN_DARK)
    tick = "MARKETS   ·   Brent +3.5%   ·   S&P 500 −2.2%   ·   Nasdaq −3.2%   ·   Nvidia −3.9%"
    tw3 = d.textlength(tick, font=SANS_B(16))
    d.text(((W - tw3) / 2, 911), tick, font=SANS_B(16), fill=CREAM)

    # ---- also today ----
    also = ("Also today: 13 miners trapped in a flooded mine in Indonesia · "
            "Puerto Rico cancels its Luma power deal · Liverpool 3–0 Club Brugge · "
            "Miss Universe: Jennifer Barreto of Puerto Rico")
    block(d, 28, 948, 968, also, SANS_I(14), fill=INK, leading=19)

    # ---- footer ----
    foot = "Sources: BBC · Reuters · AP  —  Thursday 26 November 2026"
    fw = d.textlength(foot, font=SANS(13))
    d.text(((W - fw) / 2, 988), foot, font=SANS(13), fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()

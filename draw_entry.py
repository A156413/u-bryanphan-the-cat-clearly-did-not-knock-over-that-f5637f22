#!/usr/bin/env python3
"""Draw entry.png: a cat who clearly did not knock over that mug.

Original flat illustration, drawn shape by shape with Pillow at 2x and
downscaled to 1024x1024. No external assets. The joke must read in one
glance: calm cat, tipped mug, coffee everywhere, paw prints in it.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

INK = (52, 42, 44)
FUR = (148, 156, 170)
FUR_D = (104, 112, 130)
FUR_L = (196, 202, 214)
CREAM = (250, 244, 234)
PINK = (244, 164, 172)
COFFEE = (96, 54, 30)
COFFEE_L = (140, 86, 46)
TEAL = (46, 138, 140)
RED = (214, 84, 72)


def font(size):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(path):
            return ImageFont.truetype(path, int(size * S))
    return ImageFont.load_default()


class Canvas:
    def __init__(self):
        self.img = Image.new("RGB", (W * S, H * S), (250, 232, 210))
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def box(self, b):
        return [v * S for v in b]

    def ellipse(self, b, fill=None, outline=None, width=1):
        self.d.ellipse(self.box(b), fill=fill, outline=outline,
                       width=max(1, int(width * S)))

    def circle(self, cx, cy, r, fill=None, outline=None, width=1):
        self.ellipse([cx - r, cy - r, cx + r, cy + r], fill, outline, width)

    def rrect(self, b, radius, fill=None, outline=None, width=1):
        self.d.rounded_rectangle(self.box(b), radius=radius * S, fill=fill,
                                 outline=outline, width=max(1, int(width * S)))

    def rect(self, b, fill=None, outline=None, width=1):
        self.d.rectangle(self.box(b), fill=fill, outline=outline,
                         width=max(1, int(width * S)))

    def poly(self, pts, fill=None, outline=None, width=1):
        p = [(x * S, y * S) for x, y in pts]
        self.d.polygon(p, fill=fill)
        if outline:
            self.d.line(p + [p[0]], fill=outline, width=max(1, int(width * S)),
                        joint="curve")

    def line(self, pts, fill, width=4):
        p = [(x * S, y * S) for x, y in pts]
        self.d.line(p, fill=fill, width=max(1, int(width * S)), joint="curve")
        for x, y in (p[0], p[-1]):
            r = width * S / 2
            self.d.ellipse([x - r, y - r, x + r, y + r], fill=fill)

    def arc(self, b, start, end, fill, width=5):
        self.d.arc(self.box(b), start, end, fill=fill,
                   width=max(1, int(width * S)))

    def text(self, xy, s, size, fill, anchor="mm"):
        self.d.multiline_text((xy[0] * S, xy[1] * S), s, font=font(size),
                              fill=fill, anchor=anchor, align="center",
                              spacing=6 * S)


def paw_print(c, x, y, scale=1.0, col=COFFEE, alpha=235):
    fill = col + (alpha,) if len(col) == 3 else col
    c.ellipse([x - 17 * scale, y - 6 * scale, x + 17 * scale, y + 20 * scale],
              fill=fill)
    for dx, dy in ((-24, -14), (-8, -22), (9, -22), (24, -13)):
        c.circle(x + dx * scale, y + dy * scale, 8.5 * scale, fill)


def draw():
    c = Canvas()
    # warm kitchen wall, gentle vertical gradient
    for y in range(760):
        t = y / 760
        col = tuple(int(a + (b - a) * t) for a, b in
                    zip((252, 236, 214), (246, 214, 182)))
        c.d.line([(0, y * S), (W * S, y * S)], fill=col, width=S)
    # wall tiles hint
    for x in range(0, W + 1, 128):
        c.line([(x, 0), (x, 760)], (255, 255, 255, 60), 3)
    for y in range(0, 761, 128):
        c.line([(0, y), (W, y)], (255, 255, 255, 60), 3)

    # window with blinds, top left
    c.rrect([56, 56, 330, 360], 14, (196, 226, 238), INK, 7)
    c.circle(250, 140, 40, (255, 214, 110))
    for i in range(6):
        y = 92 + i * 44
        c.line([(66, y), (320, y - 16)], (255, 252, 246, 215), 17)
    c.line([(193, 56), (193, 360)], INK, 6)
    # plant on the sill, one leaf suspiciously bent
    c.poly([(96, 360), (168, 360), (156, 420), (108, 420)], fill=(196, 110, 74),
           outline=INK, width=5)
    for dx, dy, bend in ((-34, -52, -14), (0, -72, 4), (36, -50, 26)):
        c.line([(132, 362), (132 + dx + bend, 362 + dy)], (70, 156, 92), 11)
        c.ellipse([132 + dx + bend - 24, 362 + dy - 18,
                   132 + dx + bend + 24, 362 + dy + 18], fill=(92, 180, 108),
                  outline=INK, width=4)

    # clock + tilted picture, top right (the picture did not survive either)
    c.circle(884, 150, 78, CREAM, INK, 8)
    for i in range(12):
        a = i * math.pi / 6
        c.line([(884 + 62 * math.cos(a), 150 + 62 * math.sin(a)),
                (884 + 70 * math.cos(a), 150 + 70 * math.sin(a))], INK, 5)
    c.line([(884, 150), (884, 102)], INK, 9)
    c.line([(884, 150), (922, 168)], INK, 9)
    c.circle(884, 150, 9, RED)
    pic = Image.new("RGBA", (230 * S, 180 * S), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pic, "RGBA")
    pd.rounded_rectangle([6 * S, 6 * S, 224 * S, 174 * S], radius=10 * S,
                         fill=(255, 250, 240), outline=INK, width=7 * S)
    pd.ellipse([70 * S, 34 * S, 160 * S, 124 * S], fill=FUR, outline=INK,
               width=5 * S)
    pd.polygon([(82 * S, 52 * S), (88 * S, 14 * S), (112 * S, 40 * S)], fill=FUR)
    pd.polygon([(148 * S, 52 * S), (142 * S, 14 * S), (118 * S, 40 * S)], fill=FUR)
    for ex in (100, 130):
        pd.ellipse([(ex - 6) * S, 72 * S, (ex + 6) * S, 88 * S], fill=INK)
    pd.arc([98 * S, 88 * S, 132 * S, 112 * S], 15, 165, INK, width=4 * S)
    pd.multiline_text((115 * S, 148 * S), "GOOD CAT", font=font(24), fill=INK,
                      anchor="mm")
    pic = pic.rotate(-9, expand=True, resample=Image.BICUBIC)
    c.img.paste(pic, (648 * S, 286 * S), pic)
    c.d = ImageDraw.Draw(c.img, "RGBA")


    # floor: wood planks + rug
    c.rect([0, 760, W, H], fill=(196, 146, 102))
    for y in (824, 888, 952):
        c.line([(0, y), (W, y)], (168, 118, 76), 5)
    for x, y in ((180, 760), (560, 824), (880, 760), (320, 888), (720, 952)):
        c.line([(x, y), (x, y + 64)], (168, 118, 76), 5)
    c.rect([0, 742, W, 764], fill=(255, 250, 240))
    c.ellipse([70, 800, 700, 1006], fill=(178, 92, 84), outline=INK, width=6)
    c.ellipse([116, 828, 654, 980], fill=(206, 122, 104))
    c.ellipse([170, 852, 600, 956], fill=(226, 156, 128))

    # soft shadow under the cat
    c.ellipse([238, 856, 640, 946], fill=(120, 80, 60, 90))

    # --- the cat: sitting very still, being innocent ---
    # tail curled around the front, striped
    c.arc([226, 702, 656, 952], 18, 168, FUR, 46)
    c.arc([226, 702, 656, 952], 18, 168, INK, 4)
    for a_deg in (36, 62, 90, 118, 144):
        a = math.radians(a_deg)
        x, y = 441 + 215 * math.cos(a), 827 + 125 * math.sin(a)
        c.line([(x - 11 * math.cos(a), y - 11 * math.sin(a)),
                (x + 11 * math.cos(a), y + 11 * math.sin(a))], FUR_D, 14)
    # body: a calm pear
    c.ellipse([262, 428, 620, 902], fill=FUR, outline=INK, width=7)
    c.ellipse([356, 540, 528, 884], fill=CREAM)          # chest/belly
    for bx, by, ang in ((300, 560, 24), (292, 650, 18), (584, 560, -24),
                        (592, 650, -18)):
        c.line([(bx, by), (bx + ang * 1.6, by + 34)], FUR_D, 17)
    # hind paws at the sides
    for px in (300, 582):
        c.ellipse([px - 58, 826, px + 58, 896], fill=FUR_L, outline=INK, width=6)
        for dx in (-26, 0, 26):
            c.line([(px + dx, 862), (px + dx, 884)], FUR_D, 6)
    # front legs straight down, paws neatly together (one is coffee-stained)
    for lx in (398, 486):
        c.rrect([lx - 34, 640, lx + 34, 880], 30, FUR, INK, 6)
    c.ellipse([356, 842, 440, 902], fill=CREAM, outline=INK, width=6)
    c.ellipse([444, 842, 528, 902], fill=CREAM, outline=INK, width=6)
    for dx in (-22, 2, 26):
        c.line([(398 + dx, 872), (398 + dx, 892)], FUR_D, 6)
    # the evidence: brown toes on the right paw
    for dx in (-24, 0, 24):
        c.ellipse([486 + dx - 13, 866, 486 + dx + 13, 900], fill=COFFEE_L)
    c.ellipse([462, 848, 516, 880], fill=(140, 86, 46, 150))

    # head
    c.poly([(318, 330), (292, 150), (442, 240)], fill=FUR, outline=INK, width=7)
    c.poly([(330, 296), (318, 196), (408, 248)], fill=PINK)
    c.poly([(566, 330), (592, 150), (442, 240)], fill=FUR, outline=INK, width=7)
    c.poly([(554, 296), (566, 196), (476, 248)], fill=PINK)
    c.ellipse([286, 222, 598, 532], fill=FUR, outline=INK, width=7)
    c.ellipse([356, 380, 528, 532], fill=CREAM)          # muzzle
    # forehead tabby stripes
    for dx, ln in ((-52, 44), (-18, 56), (18, 56), (52, 44)):
        c.line([(442 + dx, 248), (442 + dx, 248 + ln)], FUR_D, 15)
    for sx, sy, ex in ((306, 400, 352), (578, 400, 532), (312, 452, 356),
                       (572, 452, 528)):
        c.line([(sx, sy), (ex, sy + 12)], FUR_D, 13)
    # half-lidded eyes, looking firmly away from the mug (to the left)
    for ex in (386, 498):
        c.ellipse([ex - 34, 348, ex + 34, 410], fill=(255, 255, 255),
                   outline=INK, width=5)
        c.ellipse([ex - 30, 362, ex + 2, 406], fill=(84, 168, 110))
        c.ellipse([ex - 21, 366, ex - 7, 402], fill=INK)
        c.circle(ex - 17, 374, 5, (255, 255, 255))
        c.poly([(ex - 38, 340), (ex + 38, 340), (ex + 38, 368), (ex - 38, 360)],
               fill=FUR)                                  # heavy lid
        c.line([(ex - 38, 362), (ex + 38, 370)], INK, 8)  # lid line
        c.arc([ex - 40, 318, ex + 40, 356], 205, 335, FUR_D, 8)
    # nose + flat, unbothered mouth
    c.poly([(428, 438), (456, 438), (442, 456)], fill=(226, 120, 132),
           outline=INK, width=4)
    c.line([(442, 456), (442, 470)], INK, 6)
    c.arc([408, 452, 442, 486], 20, 150, INK, 7)
    c.arc([442, 452, 476, 486], 30, 160, INK, 7)
    c.ellipse([322, 438, 388, 480], fill=(250, 170, 160, 130))
    c.ellipse([496, 438, 562, 480], fill=(250, 170, 160, 130))
    # whiskers, perfectly composed
    for sx, sy, ex, ey in ((352, 448, 238, 428), (352, 468, 244, 478),
                           (532, 448, 646, 428), (532, 468, 640, 478)):
        c.line([(sx, sy), (ex, ey)], (120, 116, 124), 5)
    # collar + bell (a good cat, obviously)
    c.arc([352, 470, 532, 580], 25, 155, RED, 20)
    c.circle(442, 552, 21, (250, 196, 70), INK, 5)
    c.line([(428, 558), (456, 558)], INK, 5)
    c.circle(442, 566, 5, INK)

    # speech bubble: the official statement
    c.poly([(438, 196), (392, 266), (498, 204)], fill=(255, 255, 255),
           outline=INK, width=5)
    c.ellipse([356, 66, 744, 210], fill=(255, 255, 255), outline=INK, width=6)
    c.text((550, 138), "I saw nothing.", 45, INK)

    # --- the mug, on its side, and the coffee, everywhere ---
    # puddle first (under the mug), glossy with a lighter rim
    c.ellipse([566, 806, 986, 962], fill=COFFEE)
    c.ellipse([600, 824, 950, 940], fill=COFFEE_L)
    c.ellipse([660, 842, 900, 922], fill=COFFEE)
    c.ellipse([640, 838, 790, 868], fill=(255, 255, 255, 70))
    for dx, dy, r in ((560, 900, 17), (986, 884, 13), (930, 968, 11),
                      (700, 968, 10), (1010, 820, 8), (540, 830, 9)):
        c.circle(dx, dy, r, COFFEE)
    # splash droplets mid-air
    for dx, dy, r in ((640, 742, 10), (700, 706, 8), (930, 730, 9),
                      (978, 776, 7), (600, 788, 7)):
        c.circle(dx, dy, r, COFFEE_L)
    # paw prints walking away from the scene, straight to the cat
    paw_print(c, 632, 922, 0.95, alpha=215)
    paw_print(c, 566, 946, 0.9, alpha=185)
    # tipped mug: body lying down, opening toward the puddle's left
    mug = Image.new("RGBA", (360 * S, 300 * S), (0, 0, 0, 0))
    md = ImageDraw.Draw(mug, "RGBA")
    md.rounded_rectangle([70 * S, 60 * S, 300 * S, 240 * S], radius=26 * S,
                         fill=TEAL, outline=INK, width=7 * S)
    md.ellipse([52 * S, 60 * S, 118 * S, 240 * S], fill=(24, 92, 96),
               outline=INK, width=7 * S)                 # open mouth
    md.ellipse([66 * S, 82 * S, 104 * S, 218 * S], fill=COFFEE)
    md.arc([268 * S, 96 * S, 356 * S, 206 * S], 270, 90, TEAL, width=30 * S)
    md.arc([268 * S, 96 * S, 356 * S, 206 * S], 270, 90, INK, width=5 * S)
    md.multiline_text((196 * S, 150 * S), "NOT\nME", font=font(40),
                      fill=(255, 255, 255), anchor="mm", align="center",
                      spacing=4 * S)
    mug = mug.rotate(24, expand=True, resample=Image.BICUBIC)
    c.img.paste(mug, (606 * S, 612 * S), mug)
    c.d = ImageDraw.Draw(c.img, "RGBA")
    # coffee still pouring out of the mouth
    c.poly([(706, 838), (734, 832), (748, 892), (688, 892)], fill=COFFEE_L)
    c.ellipse([676, 880, 762, 906], fill=COFFEE_L)
    # steam curls off the spill
    for sx in (700, 800, 900):
        pts = [(sx + 16 * math.sin(t * 5.2), 800 - t * 92) for t in
               [i / 24 for i in range(25)]]
        c.line(pts, (255, 255, 255, 150), 9)

    img = c.img.resize((W, H), Image.LANCZOS)
    img.save(OUT, optimize=True)
    print(f"wrote {OUT}: {img.size[0]}x{img.size[1]}, "
          f"{os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    draw()

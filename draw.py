#!/usr/bin/env python3
"""Draw entry.png: a flour-dusted kitchen robot proudly lifting a wonky loaf."""
import math
import random
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = 1024 * S
img = Image.new("RGB", (W, W), (250, 226, 190))
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(x0, y0, x1, y1, fill, outline=None, width=1):
    d.ellipse(box(x0, y0, x1, y1), fill=fill, outline=outline, width=int(sc(width)))


def rrect(x0, y0, x1, y1, r, fill, outline=None, width=1):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), fill=fill,
                        outline=outline, width=int(sc(width)))


def line(pts, fill, width):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=int(sc(width)), joint="curve")


def poly(pts, fill, outline=None, width=1):
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=fill)
    if outline:
        d.line([(sc(x), sc(y)) for x, y in pts] + [(sc(pts[0][0]), sc(pts[0][1]))],
               fill=outline, width=int(sc(width)), joint="curve")


INK = (92, 58, 40)
CREAM = (255, 243, 214)
FLOUR = (255, 252, 244)

# ---- warm kitchen wall: soft horizontal bands + tile dots ----
for i, col in enumerate([(252, 231, 197), (250, 224, 186), (248, 216, 176), (246, 208, 168)]):
    d.rectangle([0, sc(i * 170), W, sc((i + 1) * 170)], fill=col)
for gy in range(70, 660, 86):
    for gx in range(46, 1024, 92):
        ell(gx - 5, gy - 5, gx + 5, gy + 5, (255, 240, 210, 110))

# round window, top right, morning light
ell(726, 58, 962, 294, (255, 214, 140))
ell(744, 76, 944, 276, (174, 220, 226))
ell(806, 96, 884, 174, (255, 224, 120))
poly([(762, 262), (822, 198), (878, 244), (924, 214), (936, 262)], (146, 196, 160))
line([(844, 76), (844, 276)], (255, 214, 140), 12)
line([(744, 176), (944, 176)], (255, 214, 140), 12)
d.arc(box(726, 58, 962, 294), 0, 360, fill=INK, width=int(sc(7)))

# shelf with jars, top left
rrect(58, 252, 356, 274, 8, (176, 116, 72), INK, 5)
for jx, jw, jh, col, lid in [(84, 62, 96, (244, 183, 106), (198, 92, 70)),
                             (168, 54, 76, (170, 205, 190), (92, 140, 130)),
                             (242, 68, 110, (250, 236, 205), (176, 116, 72))]:
    rrect(jx, 252 - jh, jx + jw, 252, 14, col, INK, 5)
    rrect(jx - 4, 252 - jh - 18, jx + jw + 4, 252 - jh + 4, 8, lid, INK, 5)
    ell(jx + 10, 252 - jh + 22, jx + jw - 10, 238, (255, 255, 255, 70))
# hanging utensils under shelf
for ux in (110, 190, 278):
    line([(ux, 274), (ux, 322)], INK, 6)
ell(94, 318, 126, 366, (210, 216, 222), INK, 5)
rrect(178, 318, 202, 372, 10, (226, 160, 96), INK, 5)
poly([(262, 320), (294, 320), (286, 374), (270, 374)], (210, 216, 222), INK, 5)

# counter + floor shadow
d.rectangle([0, sc(820), W, W], fill=(196, 132, 84))
d.rectangle([0, sc(820), W, sc(846)], fill=(222, 162, 108))
for gx in range(0, 1024, 128):
    line([(gx, 846), (gx - 40, 1024)], (176, 114, 70), 5)
ell(272, 922, 752, 984, (120, 70, 40, 90))

# ---- arms first (behind head), raised to the board ----
for sx, hx in [(420, 298), (604, 726)]:
    ex = hx - 30 if hx < 512 else hx + 30
    line([(sx, 748), (ex, 596), (hx, 400)], INK, 40)
    line([(sx, 748), (ex, 596), (hx, 400)], (214, 204, 192), 29)
    ell(ex - 24, 572, ex + 24, 620, (232, 224, 210), INK, 6)
    ell(ex - 9, 587, ex + 9, 605, (244, 183, 106), INK, 4)
    ell(sx - 22, 726, sx + 22, 770, (232, 224, 210), INK, 6)
    ell(hx - 34, 356, hx + 34, 424, (232, 240, 244), INK, 6)   # mitt hand
    for fx in (-18, 0, 18):
        line([(hx + fx, 366), (hx + fx, 392)], INK, 5)

# ---- body: small torso, dusty blue apron ----
rrect(392, 700, 632, 940, 70, (196, 214, 222), INK, 7)
poly([(438, 724), (586, 724), (620, 940), (404, 940)], (96, 146, 196), INK, 6)
line([(512, 724), (512, 940)], (72, 116, 164), 6)
rrect(468, 836, 556, 904, 16, (76, 124, 176), INK, 5)          # pocket
ell(486, 812, 512, 838, (255, 205, 110), INK, 4)               # heart-ish button
ell(512, 812, 538, 838, (255, 205, 110), INK, 4)
poly([(512, 848), (488, 822), (536, 822)], (255, 205, 110))
# feet
ell(408, 928, 500, 968, (120, 140, 154), INK, 6)
ell(524, 928, 616, 968, (120, 140, 154), INK, 6)

# ---- big cream head ----
rrect(330, 400, 694, 726, 120, CREAM, INK, 8)
# ear caps
ell(296, 536, 356, 636, (244, 183, 106), INK, 7)
ell(668, 536, 728, 636, (244, 183, 106), INK, 7)
ell(314, 562, 340, 610, (198, 92, 70))
ell(684, 562, 710, 610, (198, 92, 70))
# face plate
rrect(376, 462, 648, 676, 86, (255, 250, 232), (214, 178, 138), 5)
# proud narrowed glowing eye (left) + dusty wink (right)
ell(408, 512, 492, 596, (255, 214, 92), INK, 7)
ell(420, 524, 480, 584, (255, 236, 150))
d.chord(box(408, 512, 492, 596), 180, 360, fill=CREAM)          # heavy proud lid
line([(406, 552), (494, 540)], INK, 9)
ell(438, 546, 466, 574, (92, 58, 40))
ell(446, 548, 458, 560, (255, 255, 255))
d.arc(box(540, 522, 624, 592), 15, 165, fill=INK, width=int(sc(11)))  # wink arc
for fx, fy in [(552, 536), (584, 524), (612, 540), (570, 556)]:
    ell(fx - 9, fy - 7, fx + 9, fy + 7, FLOUR)                  # flour on wink
# raised proud brow + smug mouth
line([(408, 502), (486, 490)], INK, 10)
d.arc(box(468, 586, 566, 656), 20, 130, fill=INK, width=int(sc(9)))
line([(548, 622), (570, 610)], INK, 8)
# pink cheeks
ell(388, 600, 456, 644, (252, 166, 166, 200))
ell(568, 600, 636, 644, (252, 166, 166, 200))
# flour dusting on head
random.seed(7)
for _ in range(34):
    fx, fy = random.uniform(344, 680), random.uniform(406, 458)
    r = random.uniform(4, 15)
    ell(fx - r, fy - r * 0.6, fx + r, fy + r * 0.6, (255, 252, 244, 215))
for _ in range(26):
    fx, fy = random.uniform(420, 610), random.uniform(740, 930)
    r = random.uniform(4, 13)
    ell(fx - r, fy - r * 0.6, fx + r, fy + r * 0.6, (255, 252, 244, 190))

# ---- wooden board held overhead, slight tilt ----
board = Image.new("RGBA", (int(sc(560)), int(sc(120))), (0, 0, 0, 0))
bd = ImageDraw.Draw(board)
bd.rounded_rectangle([sc(6), sc(30), sc(554), sc(86)], radius=sc(26),
                     fill=(206, 150, 96), outline=INK, width=int(sc(7)))
for gy in (46, 60, 74):
    bd.line([(sc(30), sc(gy)), (sc(530), sc(gy + 4))], fill=(176, 116, 72), width=int(sc(4)))
board = board.rotate(4, expand=True, resample=Image.BICUBIC)
img.paste(board, (int(sc(232)), int(sc(318))), board)
d = ImageDraw.Draw(img, "RGBA")

# ---- the loaf: very tilted, sliding and drooping off the board ----
loaf = Image.new("RGBA", (int(sc(470)), int(sc(300))), (0, 0, 0, 0))
ld = ImageDraw.Draw(loaf)
# drooping tip hanging down at the low end
ld.ellipse([sc(330), sc(132), sc(448), sc(298)], fill=(210, 140, 68), outline=INK, width=int(sc(8)))
ld.ellipse([sc(350), sc(152), sc(428), sc(258)], fill=(228, 164, 88))
ld.line([(sc(368), sc(190)), (sc(372), sc(252))], fill=(196, 122, 58), width=int(sc(6)))
ld.line([(sc(402), sc(196)), (sc(404), sc(262))], fill=(196, 122, 58), width=int(sc(6)))
# main body
ld.rounded_rectangle([sc(28), sc(66), sc(420), sc(224)], radius=sc(78),
                     fill=(222, 152, 76), outline=INK, width=int(sc(8)))
ld.rounded_rectangle([sc(48), sc(80), sc(404), sc(168)], radius=sc(60), fill=(240, 182, 102))
ld.ellipse([sc(28), sc(110), sc(120), sc(224)], fill=(204, 132, 64))
ld.arc([sc(28), sc(66), sc(420), sc(224)], 90, 270, fill=INK, width=int(sc(8)))
# white scoring slashes
for i, sx in enumerate((110, 190, 270, 344)):
    ld.line([(sc(sx), sc(100 + i * 6)), (sc(sx + 40), sc(146 + i * 6))],
            fill=(255, 248, 230), width=int(sc(15)))
    ld.line([(sc(sx), sc(100 + i * 6)), (sc(sx + 40), sc(146 + i * 6))],
            fill=(255, 252, 240), width=int(sc(8)))
# flour dust on crust
random.seed(11)
for _ in range(30):
    fx, fy = random.uniform(60, 400), random.uniform(76, 150)
    r = random.uniform(4, 12)
    ld.ellipse([sc(fx - r), sc(fy - r * 0.55), sc(fx + r), sc(fy + r * 0.55)],
               fill=(255, 252, 244, 200))
loaf = loaf.rotate(-18, expand=True, resample=Image.BICUBIC)
img.paste(loaf, (int(sc(300)), int(sc(96))), loaf)
d = ImageDraw.Draw(img, "RGBA")

# falling crumbs + flour puffs from the sliding loaf
random.seed(3)
for cx, cy, r in [(748, 420, 13), (792, 486, 11), (736, 540, 9), (806, 566, 8)]:
    ell(cx - r, cy - r * 0.8, cx + r, cy + r * 0.8, (222, 152, 76), INK, 4)
for cx, cy, r in [(700, 300, 26), (760, 268, 20), (660, 262, 16)]:
    ell(cx - r, cy - r * 0.62, cx + r, cy + r * 0.62, (255, 252, 244, 170))

# antenna peeking out in front of the board, flour on its ball
line([(424, 426), (352, 372), (294, 334)], INK, 10)
ell(256, 288, 328, 360, (255, 205, 110), INK, 7)
ell(268, 276, 320, 316, FLOUR)
ell(278, 304, 302, 328, (255, 236, 170))
# mitts gripping the board ends
for hx, hy in [(292, 388), (732, 362)]:
    ell(hx - 36, hy - 32, hx + 36, hy + 40, (240, 246, 248), INK, 7)
    for fx in (-18, 0, 18):
        line([(hx + fx, hy - 26), (hx + fx, hy + 2)], INK, 5)
    ell(hx - 30, hy + 18, hx + 6, hy + 44, FLOUR)

# ---- tipped flour sack, bottom left, spilling ----
sack = Image.new("RGBA", (int(sc(300)), int(sc(240))), (0, 0, 0, 0))
sd = ImageDraw.Draw(sack)
sd.rounded_rectangle([sc(40), sc(60), sc(240), sc(220)], radius=sc(34),
                     fill=(240, 222, 188), outline=INK, width=int(sc(7)))
sd.rounded_rectangle([sc(40), sc(52), sc(240), sc(108)], radius=sc(18),
                     fill=(226, 202, 160), outline=INK, width=int(sc(7)))
sd.ellipse([sc(96), sc(58), sc(184), sc(102)], fill=FLOUR, outline=INK, width=int(sc(5)))
sd.ellipse([sc(104), sc(112), sc(176), sc(184)], fill=(252, 196, 120), outline=INK, width=int(sc(5)))
for wx in (118, 140, 162):  # wheat sprig, no text
    sd.line([(sc(wx), sc(172)), (sc(wx), sc(126))], fill=(176, 116, 72), width=int(sc(5)))
    sd.ellipse([sc(wx - 11), sc(118), sc(wx + 11), sc(140)], fill=(240, 190, 100), outline=INK, width=int(sc(3)))
for sx in range(58, 232, 26):  # stitched seams
    sd.line([(sc(sx), sc(196)), (sc(sx + 14), sc(196))], fill=(176, 140, 96), width=int(sc(5)))
    sd.line([(sc(sx), sc(124)), (sc(sx + 14), sc(124))], fill=(176, 140, 96), width=int(sc(5)))
sd.ellipse([sc(122), sc(38), sc(158), sc(70)], fill=(198, 92, 70), outline=INK, width=int(sc(5)))
sd.line([(sc(128), sc(62)), (sc(104), sc(96))], fill=(198, 92, 70), width=int(sc(8)))
sd.line([(sc(152), sc(62)), (sc(178), sc(96))], fill=(198, 92, 70), width=int(sc(8)))
sack = sack.rotate(16, expand=True, resample=Image.BICUBIC)
img.paste(sack, (int(sc(36)), int(sc(748))), sack)
d = ImageDraw.Draw(img, "RGBA")
ell(252, 928, 420, 970, FLOUR)                                  # spill pile
ell(296, 908, 384, 944, FLOUR)
for fx, fy, r in [(150, 940, 16), (410, 948, 12), (452, 928, 9)]:
    ell(fx - r, fy - r * 0.55, fx + r, fy + r * 0.55, FLOUR)

# rolling pin resting bottom right
pin = Image.new("RGBA", (int(sc(330)), int(sc(90))), (0, 0, 0, 0))
pd = ImageDraw.Draw(pin)
pd.rounded_rectangle([sc(70), sc(22), sc(260), sc(68)], radius=sc(22),
                     fill=(226, 176, 120), outline=INK, width=int(sc(6)))
pd.rounded_rectangle([sc(14), sc(34), sc(76), sc(56)], radius=sc(11),
                     fill=(176, 116, 72), outline=INK, width=int(sc(5)))
pd.rounded_rectangle([sc(254), sc(34), sc(316), sc(56)], radius=sc(11),
                     fill=(176, 116, 72), outline=INK, width=int(sc(5)))
pin = pin.rotate(-8, expand=True, resample=Image.BICUBIC)
img.paste(pin, (int(sc(668)), int(sc(884))), pin)

# soft vignette glow
glow = Image.new("L", (W, W), 0)
gd = ImageDraw.Draw(glow)
gd.ellipse([sc(-260), sc(-320), sc(1284), sc(1120)], fill=70)
glow = glow.filter(ImageFilter.GaussianBlur(sc(120)))
img = Image.composite(Image.new("RGB", (W, W), (255, 240, 210)), img, glow)

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("entry.png written")

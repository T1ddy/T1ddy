"""Mèo trắng ghép nét mặt meme (mat-meme.png). Chạy: python3 meo_meme.py"""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H, S = 1340, 1250, 3
INK, PINK, EAR = (13, 13, 15), (226, 132, 146), (240, 186, 188)
DY = 0  # dời cả cụm nét lên/xuống
random.seed(7)
big = Image.new('RGB', (W * S, H * S), 'white')
D = ImageDraw.Draw(big)


def curve(p, n=240, closed=False):
    """Đường cong mượt qua các điểm (toạ độ theo ảnh gốc 736x938)."""
    p = np.array(p, float)
    p = np.c_[(p[:, 0] + 38) * 1.46, (p[:, 1] + DY - 75) * 1.46 + 40]
    q = np.vstack([p[-1], p, p[0], p[1]]) if closed else np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    m, out = len(q) - 3, []
    for u in np.linspace(0, m, n):
        i = min(int(u), m - 1); t = u - i; a, b, c, d = q[i:i + 4]
        out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)


def fill(p, color, closed=True):
    D.polygon([(x * S, y * S) for x, y in curve(p, closed=closed)], fill=color)


def ink(p, w, taper=False, closed=False, color=INK):
    c = curve(p, closed=closed)
    a, b = random.random() * 6, random.random() * 6
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]
    for s in np.arange(0, L[-1], .4):
        x, y = np.interp(s, L, c[:, 0]), np.interp(s, L, c[:, 1])
        r = w / 2 * (1 + .09 * math.sin(s / 17 + a) + .06 * math.sin(s / 7 + b))
        if taper: r *= 1 - .75 * s / L[-1]
        j = min(.9, w * .07)
        x += j * math.sin(s / 13 + b); y += j * math.sin(s / 16 + a)
        D.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=color)


def paste(box, src, dst, scale, deg):
    """Dán một mảng của mat-meme.png: điểm src (toạ độ hình meme) rơi vào dst (toạ độ ảnh mèo)."""
    g = Image.open('mat-meme.png').convert('L')
    full = Image.new('L', (736, 736), 255); full.paste(g, (100, 180))
    part = Image.new('L', full.size, 255); part.paste(full.crop(box), box[:2])
    k = 4
    part = part.filter(ImageFilter.GaussianBlur(2.1)).resize((736 * k, 736 * k), Image.BICUBIC)
    X, Y = curve([dst, dst], 1)[0] * S
    f = k / (scale * 1.46 * S); c, s = math.cos(math.radians(deg)) * f, math.sin(math.radians(deg)) * f
    m = part.transform(big.size, Image.AFFINE, (c, s, src[0] * k - c * X - s * Y, -s, c, src[1] * k + s * X - c * Y), Image.BICUBIC, fillcolor=255)
    big.paste(INK, mask=m.point(lambda v: 255 if v < 128 else 0))


# ---- nét gạch sau lưng ----
for x, y, l in ((700, 232, 150), (688, 262, 175), (676, 300, 130), (668, 330, 190), (662, 364, 150), (655, 396, 190), (648, 430, 130), (640, 462, 185), (628, 496, 150),
                (612, 526, 175), (594, 556, 150), (580, 590, 120), (812, 372, 45), (800, 432, 55), (786, 520, 40), (770, 585, 35)):
    ink([(x, y), (x + l * .4, y + l * .33), (x + l * .78, y + l * .66)], 5)

# ---- thân ----
back = [(190, 418), (140, 426), (95, 450), (45, 486), (5, 532), (-14, 590), (-18, 650), (-24, 730), (-20, 796), (-4, 824), (18, 818), (42, 790), (78, 750)]
ink(back, 14)
ink([(36, 688), (58, 716), (78, 750), (150, 753), (230, 764), (320, 782), (400, 785), (462, 768)], 13)
ink([(214, 585), (180, 625), (164, 690), (156, 748)], 6)
ink([(516, 640), (580, 690), (640, 740), (700, 783), (742, 792), (762, 815), (754, 846), (726, 857), (688, 849), (640, 834), (600, 811), (548, 782)], 14)
fill([(392, 700), (470, 684), (524, 640), (590, 696), (566, 716), (520, 722), (450, 722)], INK)
for y in (704, 712, 720): ink([(330, y - 6), (400, y), (480, y)], 5)
ink([(576, 612), (552, 652), (506, 686), (448, 711), (396, 718), (326, 706)], 7, color=(255, 255, 255))
paw = [(464, 768), (467, 736), (490, 720), (528, 719), (549, 740), (547, 776), (522, 794), (486, 791)]
fill(paw, 'white'); ink(paw, 12, closed=True)
for t in ([(492, 792), (494, 766)], [(520, 793), (519, 767)], [(722, 855), (714, 832)], [(748, 850), (738, 826)], [(-2, 822), (-2, 798)], [(20, 816), (16, 793)]): ink(t, 7)

# ---- đầu ----
face = [(200, 292), (188, 332), (182, 382), (186, 432), (192, 482), (204, 532), (221, 577), (242, 618), (270, 652), (310, 682), (352, 699), (396, 704), (442, 696), (492, 672), (532, 640), (553, 602), (562, 564), (592, 530), (624, 480), (643, 430), (651, 382), (656, 330)]
top = [(300, 230), (342, 219), (386, 213), (410, 204), (438, 217), (490, 225), (532, 239), (566, 248)]
earL = [(200, 292), (182, 236), (171, 180), (175, 131), (190, 130), (240, 180), (300, 230)]
earR = [(566, 248), (620, 216), (680, 172), (720, 154), (729, 170), (712, 220), (682, 276), (656, 330)]
D.polygon([(x * S, y * S) for c in (face, earR[::-1], top[::-1], earL[::-1]) for x, y in curve(c)], fill='white')
fill([(203, 262), (189, 200), (186, 152), (215, 180), (262, 226), (226, 246)], EAR)
fill([(640, 300), (606, 250), (650, 212), (708, 172), (698, 216), (670, 272)], EAR)
for c in (face, top, earL, earR): ink(c, 14)
for t in ([(208, 272), (204, 238), (194, 206)], [(222, 262), (222, 234), (212, 206)], [(238, 256), (242, 236), (236, 218)],
          [(638, 296), (652, 262), (676, 230)], [(626, 280), (640, 250), (666, 222)], [(616, 262), (630, 240), (650, 224)]): ink(t, 5, 1)

# ---- mảng bóng đen bên phải mặt ----
outer = [(405, 205), (438, 217), (490, 225), (532, 239), (566, 248), (618, 290), (656, 330), (651, 382), (643, 430), (624, 480), (592, 530), (562, 564), (553, 602), (532, 640), (492, 672), (442, 696), (396, 704), (330, 692)]
inner = [(405, 209), (450, 226), (504, 246), (552, 284), (590, 326), (603, 380), (600, 430), (586, 480), (566, 526), (538, 562), (524, 602), (500, 636), (462, 662), (410, 684), (330, 694)]
D.polygon([(x * S, y * S) for x, y in np.vstack([curve(outer), curve(inner)[::-1]])], fill=INK)
B = np.array(inner, float)
for n in range(34):  # nét xước dọc mép bóng
    i = random.randrange(1, len(B) - 3); q = B[i:i + 3] + [random.uniform(-9, 2), random.uniform(-3, 7)]
    ink(q, random.uniform(3, 6), 1)
for n in range(26):  # đốm trắng lấm tấm
    i = random.randrange(3, len(B) - 3); p = B[i] + [random.uniform(6, 22), random.uniform(-14, 18)]
    ink([p, p + [random.uniform(-3, 3), random.uniform(3, 11)]], random.uniform(2, 3.5), color=(255, 255, 255))

# ---- mắt, lông mày, miệng của meme ----
paste((100, 180, 440, 388), (289, 305), (424, 372), 1.25, 9)
paste((220, 388, 440, 445), (290, 408), (376, 648), 1.32, 3)

# ---- mũi ----
DY = -24
nose = [(328, 520), (344, 508), (365, 509), (388, 520), (415, 524), (448, 525), (467, 538), (473, 551), (455, 558), (435, 563), (422, 580), (420, 602), (406, 624), (381, 640), (366, 620), (361, 598), (368, 578), (366, 556), (352, 542), (332, 533)]
fill(nose, PINK)
fill([(316, 518), (331, 534), (352, 542), (366, 556), (369, 580), (361, 599), (344, 596), (327, 572), (316, 545)], INK)
fill([(474, 551), (455, 558), (435, 563), (422, 580), (421, 602), (437, 594), (460, 576), (482, 553), (484, 541)], INK)
ink(nose, 8, closed=True)
ink([(352, 521), (376, 530), (396, 535)], 6, 1, color=(246, 196, 202))
ink([(381, 640), (380, 654)], 8)
ink([(450, 462), (462, 482)], 5, color=(196, 60, 72)); ink([(462, 464), (451, 478)], 4, color=(196, 60, 72))
for x, y in ((262, 566), (284, 584), (258, 596), (506, 578), (526, 594), (500, 604)): ink([(x, y), (x + 1.5, y + .5)], 6)

DY = 0

# ---- râu, lông ----
for t in ([(252, 548), (170, 528), (60, 536)], [(246, 572), (150, 566), (40, 590)], [(250, 600), (160, 612), (84, 660)],
          [(536, 572), (640, 556), (718, 520)], [(540, 592), (650, 592), (752, 640)], [(534, 612), (620, 634), (698, 700)],
          [(322, 224), (290, 160), (246, 96)], [(340, 220), (322, 160), (298, 108)], [(540, 242), (566, 178), (600, 112)]): ink(t, 5, 1)
for x, y in ((606, 512), (616, 497), (626, 480), (634, 462), (641, 444), (646, 425), (650, 405)): ink([(x, y), (x + 12, y + 7)], 5, 1)
for x, y in ((190, 460), (186, 440), (184, 420), (183, 400), (183, 380), (185, 360)): ink([(x, y), (x - 11, y + 8)], 5, 1)
for x in (392, 404, 417): ink([(x, 210), (x - 6 + (x - 392) * .5, 190)], 5, 1)

out = big.resize((W, H), Image.LANCZOS)
out.save('meo-meme.png')
# Nền trong suốt: thân + đầu luôn đặc, bên ngoài chỉ giữ nét mực
sil = Image.new('L', big.size, 0); d = ImageDraw.Draw(sil)
belly = [(78, 750), (150, 753), (230, 764), (320, 782), (400, 785), (462, 768), (486, 791), (522, 794), (548, 782)]
arm = [(516, 640), (580, 690), (640, 740), (700, 783), (742, 792), (762, 815), (754, 846), (726, 857), (688, 849), (640, 834), (600, 811), (548, 782)]
for g in ((back, belly, arm[::-1]), (face, earR[::-1], top[::-1], earL[::-1])):
    d.polygon([(x * S, y * S) for c in g for x, y in curve(c)], fill=255)
sil = np.array(sil.resize((W, H), Image.LANCZOS)).astype(float)
rgb = np.array(out).astype(float)
al = np.maximum(sil, 255 - rgb.min(axis=2))[..., None] / 255
rgb = np.where(al > .02, (rgb - 255 * (1 - al)) / np.maximum(al, .02), 0).clip(0, 255)
Image.fromarray(np.dstack([rgb, al * 255]).astype('uint8')).save('meo-meme-trong-suot.png')

"""Clip POV 26 giây. python3 pov.py [khung...]  (không ghi gì thì xuất cả video câm ra tmp/)
Số liệu: Nghị định 399/2026/NĐ-CP (lương tối thiểu giờ từ 1/1/2027); trả thiếu phải bù đủ + lãi: Nghị định 283/2026/NĐ-CP. Chuyện là hư cấu."""
import sys, os, subprocess, functools
import numpy as np, cv2
from multiprocessing import Pool
from lib import *
T = dict(giuong=0, tin=75, guong=195, dep=285, chay=345, quan=435, sep=525, tien=600, lai=705, het=780); TOTAL = T['het']
WHITE, SKIN = (255, 255, 255), (255, 255, 255); boil = lambda f: (f // 4) % 3
class Layer(Ink):                                                # như Ink nhưng nền trong suốt
    def __init__(s, seed): super().__init__(seed, 0); s.m = np.zeros((CH, CW), 'uint8')
    def ink(s, p, w, c, taper): st = s.r.bit_generator.state; super().ink(p, w, c, taper); a, s.a = s.a, s.m; s.r.bit_generator.state = st; Ink.ink(s, p, w, 255, taper); s.a = a
    def f(s, p, c, w=11, soft=False, wob=1.4):
        q = s.path(list(p) + [p[0]], soft, wob); z = [np.round(q).astype(int)]; cv2.fillPoly(s.a, z, c, cv2.LINE_AA); cv2.fillPoly(s.m, z, 255, cv2.LINE_AA); w and s.ink(q, w, INK, False)
    def out(s): return np.dstack([s.a, s.m]).astype(np.float32)
def lay(fr, L, dx=0, dy=0, rot=0, z=1, px=540, py=960):          # đặt lớp (tay, điện thoại) lên khung
    m = cv2.getRotationMatrix2D((px + M, py + M), -rot, z); m[:, 2] += (dx - M, dy - M); return over(fr, cv2.warpAffine(L, m, (W, H), flags=cv2.INTER_LINEAR, borderValue=0))
def say(fr, txt, x, y, k=1, rot=0, z=70, **o): return stick(fr, label(txt, z, **o), x, y, k, rot)
cache = lambda fn: functools.lru_cache(None)(fn)
def paw(s, tip, base, w=120, lines=2):                           # tay tròn ú của nhân vật
    a, b = np.array(tip, float), np.array(base, float); e = (a - b) / np.hypot(*(a - b)); n = np.array([-e[1], e[0]]); q = [b + n * w * 1.15, b + (a - b) * .5 + n * w * .92, a - e * w * .8 + n * w * 1.02, a - e * w * .15 + n * w * .72, a, a - e * w * .15 - n * w * .72, a - e * w * .8 - n * w * 1.02, b + (a - b) * .5 - n * w * .92, b - n * w * 1.15]
    s.f(q, SKIN, 13, True)
    for k in np.linspace(-.3, .3, lines): s.l([a + n * w * k * 1.3 - e * w * .1, a + n * w * k * 1.2 - e * w * .52], 9, taper=True)
def slipper(s, x, y, k, rot):                                    # dép tổ ong
    r = np.radians(rot); R = lambda u, v: (x + k * (u * np.cos(r) - v * np.sin(r)), y + k * (u * np.sin(r) + v * np.cos(r)))
    s.f([R(*q) for q in [(-58, 170), (-72, 90), (-74, 0), (-92, -90), (-78, -176), (-20, -216), (44, -204), (88, -140), (92, -50), (76, 40), (74, 110), (54, 180), (0, 206)]], (246, 226, 150), 13, True)
    for u, v in [(X + (n % 2) * 17, Y) for n, Y in enumerate((-186, -156, 40, 70, 100, 130)) for X in (-50, -16, 18, 50)]:
        if abs(u) < 60: s.o(*R(u, v), 9 * k, 9 * k, (166, 134, 60), 0)
    s.f([R(*q) for q in [(-104, -20), (-100, -84), (-60, -128), (0, -138), (58, -126), (102, -76), (104, -8), (60, 6), (0, -34), (-58, 2)]], (255, 246, 196), 13, True)
    for u, v in ((-70, -52), (-40, -88), (0, -102), (40, -86), (72, -46), (-20, -62), (22, -62)): s.o(*R(u, v), 10 * k, 10 * k, (166, 134, 60), 0)
def lizard(k, x, y, z=1.):
    P = lambda l: [(x + u * z, y + v * z) for u, v in l]
    for q in ([(40, 12), (30, -14)], [(52, 14), (74, 32)], [(8, 46), (-16, 36)], [(20, 40), (34, 66)]): k.l(P(q), 6 * z)
    k.l(P([(0, 60), (30, 20), (64, 0)]), 20 * z); k.l(P([(0, 60), (30, 20), (64, 0)]), 11 * z, (196, 160, 104)); k.l(P([(0, 60), (-20, 96), (-4, 126)]), 9 * z); k.f(P([(56, 8), (74, -26), (100, -26), (92, 4)]), (196, 160, 104), 6, True); k.o(x + 82 * z, y - 14 * z, 4, 4, INK, 0)
# ================= 1. nằm nhìn lên trần, giơ điện thoại
@cache
def bg_ceiling(b):
    k = Ink(b, (128, 120, 56)); P = lambda X, Y, Z: (560 + 560 * X / Z, 820 + 560 * Y / Z); c = [(-1.5, -2.3), (1.5, -2.3), (1.5, 2.3), (-1.5, 2.3)]
    for i, col in enumerate(((150, 142, 68), (134, 126, 58), (120, 112, 50), (142, 134, 62))): (x0, y0), (x1, y1) = c[i], c[(i + 1) % 4]; k.f([P(x0, y0, 2.3), P(x1, y1, 2.3), P(x1, y1, .45), P(x0, y0, .45)], col, 13)
    k.f([P(x, y, 2.3) for x, y in c], (184, 176, 104), 14)
    k.f([P(-1.5, -1.1, 1.9), P(-1.5, .7, 1.9), P(-1.5, .7, 1.0), P(-1.5, -1.1, 1.0)], (110, 72, 50), 13); k.f([P(-1.5, -.95, 1.8), P(-1.5, .55, 1.8), P(-1.5, .55, 1.07), P(-1.5, -.95, 1.07)], (58, 48, 96), 9)
    for y in (-.55, -.2, .2): k.l([P(-1.5, y, 1.8), P(-1.5, y, 1.07)], 8, soft=False)
    k.f([P(1.5, -1.4, 1.9), P(1.5, -.5, 1.9), P(1.5, -.5, 1.15), P(1.5, -1.4, 1.15)], (240, 234, 214), 11); k.f([P(1.5, -1.4, 1.9), P(1.5, -.5, 1.9), P(1.5, -.5, 1.72), P(1.5, -1.4, 1.72)], (186, 58, 50), 9); k.l([P(1.5, -1.05, 1.5), P(1.5, -.85, 1.62), P(1.5, -.9, 1.28)], 13, soft=False)
    for q in ([(-1.5, 2.3), (-1.1, 1.8), (-1.2, 1.4), (-.8, 1.1)], [(-1.1, 1.8), (-.7, 1.75)], [(1.5, -2.3), (1.1, -1.9), (1.2, -1.6)]): k.l([P(*p, 2.3) for p in q], 6, soft=False, taper=True)
    k.f([P(-1.2 + dx, -1.4 + dy, 2.3) for dx, dy in ((0, 0), (.5, -.15), (.75, .2), (.4, .5), (.05, .35))], (166, 156, 84), 0, True); lizard(k, 760, 420, 1.25)
    k.glow([(560 + 330 * np.cos(t), 330 + 300 * np.sin(t)) for t in np.linspace(0, 6.28, 40)]); k.o(560, 330, 120, 116, (250, 222, 110), 13); k.o(560, 330, 46, 44, (60, 56, 56), 9); k.l([(560, 330), (420, 200), (300, 60), (180, -180)], 10)
    return k.a
def phone_text(l, txt, x, y, z, fg=INK, bg=None, left=True, **o):
    t = label(txt, z, bg, fg, 10, 6 if bg else 0, **o); return stick(l, t, x + (t.shape[1] / 2 if left else 0), y)
@cache
def phone_far(b, st):                                            # st: 0 một tin, 1 hai tin, 2..: cảnh cuối
    s = Layer(40 + b); s.f([(292, 520), (760, 508), (792, 1392), (306, 1410)], (44, 42, 52), 15); s.f([(322, 580), (736, 570), (762, 1332), (334, 1348)], (232, 238, 244), 8); s.f([(322, 580), (736, 570), (740, 680), (324, 690)], (70, 128, 190), 7); s.o(372, 632, 32, 32, (52, 132, 84), 6)
    n = st if st < 2 else st - 2
    s.f([(346, 740), (724, 734), (728, 930), (350, 938)], WHITE, 7)
    if n >= 1: s.f([(346, 976), (690, 970), (694, 1086), (350, 1094)], WHITE, 7)
    if n >= 2: s.f([(470, 1130), (740, 1126), (744, 1236), (474, 1242)], (150, 214, 130), 7)
    paw(s, (330, 1290), (90, 2150), 150, 3); paw(s, (780, 1275), (1020, 2150), 150, 3); l = s.out()
    l = phone_text(l, 'Sếp' if st < 2 else 'Sếp mới', 414 + M, 630 + M, 52, WHITE)
    l = phone_text(l, 'Lương em\n18K/giờ nha', 352 + M, 836 + M, 52, (196, 40, 36))
    if n >= 1: l = phone_text(l, 'Chốt nhé!', 356 + M, 1032 + M, 52)
    if n >= 2: l = phone_text(l, 'ỦA ALO?', 484 + M, 1184 + M, 52)
    return l
def sc_bed(f, last=False):
    st = (2 + (f > 26) + (f > 48)) if last else int(f > 34); k = spring(f, 0, .45, .2) if last else 1; fr = camera(bg_ceiling(boil(f)), 540 + 16 * np.sin(f / 19), 960 + 12 * np.sin(f / 13), 1.05 + .0006 * f, 1.2 * np.sin(f / 23))
    buzz = sum(6 * np.exp(-(f - a) * .25) * np.sin(f * 2.6) for a in ((27, 49) if last else (35,)) if f >= a); end = ez(f, 60, 74) if last else 0
    if last: st = st if f < 62 else 0; buzz *= 1 - end
    return lay(fr, phone_far(boil(f), st if not (last and f >= 62) else 0), 8 * np.sin(f / 15) + buzz, (1 - k) * 900 + 14 * np.sin(f / 11), 1.6 * np.sin(f / 17), 1)
# ================= 2. dí mắt vô điện thoại đọc tin
@cache
def phone_near(b):
    s = Layer(60 + b); s.f([(60, -160), (1010, -160), (1020, 2060), (70, 2060)], (44, 42, 52), 18); s.f([(108, -160), (962, -160), (970, 2060), (116, 2060)], (240, 234, 216), 11); return s.out()
@cache
def news(b):
    s = Layer(70 + b); s.f([(150, 60), (928, 50), (936, 190), (154, 200)], (186, 58, 50), 10); l = s.out(); l = stick(l, label('LƯƠNG TỐI THIỂU GIỜ', 62, None, WHITE, 6, 0), 542 + M, 124 + M); l = stick(l, label('từ 1/1/2027', 62, None, INK, 6, 0), 542 + M, 270 + M); return l
@cache
def row(i):
    n, v = (('Vùng I', '27.400đ'), ('Vùng II', '24.400đ'), ('Vùng III', '21.400đ'), ('Vùng IV', '19.400đ'))[i]; s = Layer(80 + i); s.f([(160, 900), (920, 894), (924, 1040), (164, 1048)], ((178, 214, 190), (246, 214, 120), (244, 184, 120), (240, 160, 150))[i], 10); l = s.out(); l = phone_text(l, n, 190 + M, 968 + M, 64); return phone_text(l, v, 512 + M, 968 + M, 76)
@cache
def thumb(b): s = Layer(90 + b); paw(s, (820, 1330), (1240, 2160), 150); return s.out()
def sc_news(f):
    fr = camera(bg_ceiling(boil(f)), 540, 900, 1.5); fr = cv2.GaussianBlur(fr, (0, 0), 9) * .8; z = 1.25 - .25 * ez(f, 0, 9); r = 1.2 * np.sin(f / 21); dx, dy = 7 * np.sin(f / 13), 7 * np.sin(f / 17); scroll = 230 * (1 - ez(f, 6, 18))
    fr = lay(fr, phone_near(boil(f)), dx, dy, r, z); fr = lay(fr, news(boil(f)), dx, dy + 170 + scroll * 2, r, z)
    for i in range(4):
        k = spring(f, 18 + i * 9, .55, .2); shake = 9 * np.sin(f * 2.4) * np.exp(-max(0, f - 74) * .12) if i == 3 and f > 74 else 0
        if f >= 18 + i * 9: fr = lay(fr, row(i), dx + (1 - k) * 700 + shake, dy - 360 + i * 178, r, z)
    k = spring(f, 72, .6, .2)
    if f >= 72: fr = say(fr, '18K < cả 4 vùng!', 540 + dx, 1440 + dy, k, -4, 86, bg=(196, 40, 36), fg=WHITE)
    fr = say(fr, 'Nguồn: Nghị định 399/2026/NĐ-CP', 500 + dx, 1586 + dy, 1, r, 34, bg=None, pad=4)
    sw = np.sin(np.clip((f - 4) / 16, 0, 1) * np.pi); return lay(fr, thumb(boil(f)), 60 + dx + 40 * ez(f, 24, 40), 160 - 330 * sw + 200 * ez(f, 24, 40), -8 * sw)
# ================= 3. soi gương
@cache
def bg_mirror(b):
    k = Ink(110 + b, (120, 164, 160))
    for y in range(-100, 2100, 150): k.l([(-160, y), (1240, y + 10)], 5, (84, 122, 120), False)
    for x in range(-120, 1300, 170): k.l([(x, -160), (x + 12, 2090)], 5, (84, 122, 120), False)
    k.f([(110, 190), (966, 170), (984, 1370), (104, 1390)], (150, 98, 60), 16); k.f([(160, 240), (916, 222), (932, 1320), (156, 1338)], (190, 214, 206), 11); k.f([(560, 236), (916, 228), (926, 760), (640, 700)], (168, 196, 190), 0); k.f([(700, 330), (850, 326), (854, 560), (704, 566)], (120, 82, 58), 9)
    k.f([(-160, 1560), (1240, 1540), (1240, 2100), (-160, 2100)], (226, 226, 214), 15); k.f([(180, 1660), (900, 1650), (840, 1960), (240, 1966)], (182, 190, 184), 12, True); k.f([(490, 1420), (590, 1418), (592, 1600), (620, 1690), (560, 1712), (486, 1610)], (160, 164, 160), 12); k.o(420, 1540, 48, 26, (196, 64, 54), 9); k.o(670, 1536, 48, 26, (70, 112, 168), 9)
    k.f([(800, 1440), (930, 1436), (916, 1580), (818, 1584)], (246, 214, 120), 11); k.l([(850, 1440), (820, 1330)], 12, (70, 112, 168)); k.f([(804, 1290), (832, 1282), (846, 1340), (818, 1346)], WHITE, 7); k.l([(890, 1440), (916, 1340)], 12, (196, 64, 54)); return k.a
@cache
def mirror_front(b):
    s = Layer(120 + b); s.l([(220, 420), (330, 300)], 13, WHITE, taper=True); s.l([(230, 520), (420, 310)], 9, WHITE, taper=True)
    return s.out()
@cache
def mask_mirror(): m = np.zeros((CH, CW, 1), np.float32); cv2.fillPoly(m, [np.array([(166, 246), (910, 228), (926, 1314), (162, 1332)]) + M], 1); return m
@cache
def my_hand(b): s = Layer(130 + b); paw(s, (300, 1300), (60, 2160), 135); return s.out()
def sc_mirror(f):
    A = 45; bad = f >= A; c = bg_mirror(boil(f)).astype(np.float32); base = c.copy(); wave = 24 * np.sin(f / 3.2)
    if not bad: c = put(c, pose('cuoi', L=10 + wave, R=6 * np.sin(f / 5), wob=8, t=f / 6, lean=.03 * np.sin(f / 9)), 'cuoi', 545, 1500 - 8 * abs(np.sin(f / 5)), .56)
    else: g = f - A; c = put(c, pose('quau', L=18 + 9 * np.sin(g * .9), R=18 + 14 * np.sin(g * .7), mouth=.1 + .12 * abs(np.sin(g * .8)), wob=14 * np.exp(-g * .08), t=g), 'quau', 545 + 7 * np.sin(g * 2.2), 1620, .62 + .05 * spring(g, 0, .6, .12), sq=.18 * np.exp(-g * .25) * np.cos(g * .7))
    c = base * (1 - mask_mirror()) + c * mask_mirror(); c = over(c, mirror_front(boil(f))); sh = 16 * np.exp(-(f - A) * .13) * np.sin(f * 2.3) if bad else 0
    fr = camera(c, 540 + sh, 910 + 8 * np.sin(f / 12), 1.03 + .1 * ez(f, 20, 44) + (.1 * spring(f, A, .5, .2) if bad else 0), 1.4 * np.sin(f / 17) - (3 if bad else 0))
    if not bad: fr = lay(fr, my_hand(boil(f)), wave * 1.4, 90 + 10 * np.sin(f / 5), wave * .3, 1, 60, 1900)
    else:
        for a in np.linspace(0, 6.28, 27)[:-1]: r = 640 + 60 * ((int(a * 9) + f // 3) % 3); p = (int(540 + r * np.cos(a)), int(820 + 1.35 * r * np.sin(a))); q = (int(540 + 1500 * np.cos(a)), int(820 + 1900 * np.sin(a))); cv2.line(fr, p, q, INK, 9, cv2.LINE_AA)
    return say(fr, 'Khoan…\nvậy là trả thiếu?', 540, 330, spring(f, 6, .55, .2), -2, 74) if not bad else say(fr, 'THIẾU THIỆT!', 540, 330, spring(f, A, .7, .16), 3, 118, bg=(196, 40, 36), fg=WHITE)
# ================= 4. cúi nhìn bụng mình, lượm dép
@cache
def bg_down(b):
    k = Ink(140 + b, (178, 138, 104)); P = lambda u, v: (540 + (u - 540) * (1 - .1 * v), 60 + 1500 * v - 160 * v * v)
    for i in range(-3, 12):
        for j in range(-1, 8):
            if (i + j) % 2: k.f([P(i * 190 - 160, j / 5), P(i * 190 + 30, j / 5), P(i * 190 + 30, (j + 1) / 5), P(i * 190 - 160, (j + 1) / 5)], (150, 108, 80), 0)
    for i in range(-3, 13): k.l([P(i * 190 - 160, -.3), P(i * 190 - 160, 1.5)], 6, soft=False)
    for j in range(-1, 8): k.l([P(-600, j / 5), P(1700, j / 5)], 6, soft=False)
    k.f([(-160, -160), (330, -160), (300, 120), (170, 210), (-160, 200)], (68, 134, 136), 16); k.l([(-160, 60), (290, 50)], 9); k.o(900, 130, 120, 60, (206, 202, 190), 12); k.shade([(560, 520), (820, 480), (900, 640), (760, 760), (580, 700)], .8); return k.a
@cache
def belly(b):
    s = Layer(150 + b)
    for sg, x in ((-1, 330), (1, 750)):
        s.f([(x - 80, 1080), (x - 96, 930), (x - 118, 820), (x - 60, 756), (x + 60, 756), (x + 118, 820), (x + 96, 930), (x + 80, 1080)], SKIN, 13, True)
        for u in (-62, -22, 22, 62): s.l([(x + u, 770), (x + u * .96, 822)], 9, taper=True)
        for u, v in ((-50, 880), (-10, 900), (40, 872), (62, 930), (-30, 950), (14, 966)): s.l([(x + u, v), (x + u + 10, v + 14), (x + u + 2, v + 32)], 6)
    s.f([(130, 1500), (150, 1130), (210, 1000), (440, 1000), (530, 1120), (560, 1120), (640, 1000), (880, 1000), (936, 1130), (960, 1500)], (88, 178, 226), 14)
    for i, (x, y) in enumerate(((230, 1080), (390, 1060), (320, 1190), (700, 1060), (850, 1090), (780, 1200), (470, 1180), (620, 1190))):
        for a in range(5): s.o(x + 21 * np.cos(a * 1.257), y + 21 * np.sin(a * 1.257), 15, 15, ((255, 111, 145), WHITE)[i % 2], 0)
        s.o(x, y, 11, 11, (255, 205, 60), 0)
    s.f([(-120, 2140), (-60, 1620), (120, 1350), (360, 1236), (540, 1212), (720, 1236), (960, 1350), (1140, 1620), (1200, 2140)], SKIN, 16, True); s.l([(524, 1400), (540, 1424), (558, 1398)], 11); s.l([(240, 1420), (300, 1372)], 8, taper=True); s.l([(800, 1380), (850, 1416)], 8, taper=True); return s.out()
@cache
def slip_floor(b): s = Layer(160 + b); slipper(s, 720, 540, .95, 24); return s.out()
@cache
def reach(b, hold): s = Layer(170 + b); (slipper(s, 742, 520, .95, 24) if hold else 0); paw(s, (740, 640), (1190, 1700), 125); return s.out()
def sc_down(f):
    G = 30; c = bg_down(boil(f)); look = ez(f, 0, 12); fr = camera(c, 540, 700 + 200 * look, 1.12, 2 * np.sin(f / 14)); up = ez(f, G + 5, G + 17)
    if f < G: fr = lay(fr, slip_floor(boil(f)), 0, 200 * (1 - look))
    fr = lay(fr, belly(boil(f)), 6 * np.sin(f / 6), 330 * (1 - look) + 12 * np.sin(f / 5), 1.2 * np.sin(f / 9), 1 + .02 * np.sin(f / 5)); fr = lay(fr, reach(boil(f), f >= G), (1 - ez(f, 10, G - 2)) * 520 - 180 * up, (1 - ez(f, 10, G - 2)) * 800 + 330 * up + 8 * np.sin(f), -14 * up, 1 + .55 * up)
    return say(fr, 'Dép đâu rồi?', 380, 220, spring(f, 4, .6, .2), -3, 92) if f < G + 4 else say(fr, 'ĐÂY RỒI!', 380, 220, spring(f, G + 4, .7, .16), 3, 116, bg=(250, 214, 80))
# ================= 5. cầm dép chạy ngoài hẻm
@cache
def fist(b): s = Layer(180 + b); slipper(s, 770, 1040, 1.5, 10); paw(s, (750, 1330), (1200, 2160), 165); return s.out()
@cache
def fist2(b): s = Layer(185 + b); paw(s, (270, 1420), (60, 2200), 160); return s.out()
def sc_run(f):
    k = Ink(boil(f), (58, 48, 96)); D = f * .3; hz = 850; P = lambda X, Y, Z: (540 + 760 * X / Z, hz + 760 * Y / Z); N0 = .42
    k.o(800, 330, 90, 90, (240, 226, 160), 10); [k.o(x, y, 5, 5, (240, 226, 160), 0) for x, y in ((130, 200), (330, 420), (520, 160), (980, 560), (420, 610))]
    k.f([(-170, hz), (1250, hz), (1250, 2100), (-170, 2100)], (112, 104, 110), 10)
    items = []
    for n in range(-1, 10):
        for sg in (-1, 1): items.append((n * 2.6 - D % 2.6, sg, n + int(D // 2.6)))
    for z, sg, n in sorted(items, key=lambda q: -q[0]):
        r = np.random.default_rng((n * 2 + (sg > 0)) % 14); a, b = max(N0, z), z + 2.6
        if b <= N0 + .02: continue
        h = 2.2 + 1.8 * r.random(); X = sg * 1.55; col = [(176, 92, 70), (196, 160, 70), (88, 140, 130), (150, 110, 150), (104, 132, 84)][r.integers(5)]; dk = tuple(int(v * .7) for v in col)
        if z > N0: k.f([P(X, 1, z), P(X * 3, 1, z), P(X * 3, -h, z), P(X, -h, z)], dk, 9)
        k.f([P(X, 1, a), P(X, 1, b), P(X, -h, b), P(X, -h, a)], col, max(5, min(15, 26 / a)))
        def quad(z0, z1, y0, y1, c, w):
            z0, z1 = max(z0, N0), z1
            if z1 > z0 + .04: k.f([P(X, y0, z0), P(X, y0, z1), P(X, y1, z1), P(X, y1, z0)], c, w)
        if z < 13: quad(z + .3, z + 1.1, 1, -.3, (74, 50, 36), 7); quad(z + 1.5, z + 2.3, .1, -.7, (238, 196, 70) if r.random() < .6 else (40, 36, 62), 7); quad(z + .4, z + 1.2, -1.1, -1.8, (40, 36, 62) if r.random() < .5 else (238, 196, 70), 7)
        if z < 13 and n % 3 == 0: q0, q1 = max(N0, z + .2), z + 1.3; (q1 > q0 + .05) and k.f([P(X, -.35, q0), P(X, -.35, q1), P(X * .72, -.2, q1), P(X * .72, -.2, q0)], (196, 64, 54), 8)
    for n in range(12):
        z = n * 1.3 - D % 1.3
        if z > N0: k.f([P(-.06, 1, z), P(.06, 1, z), P(.06, 1, z + .55), P(-.06, 1, z + .55)], (236, 226, 190), 0)
    for i in range(3): k.l([P(-1.5, -2.2 - i * .15, 9), (540 + (-200 + 90 * i), 300 + 40 * i), P(1.5, -2.4 - i * .15, 3)], 5)
    ph = f * .72; fr = camera(k.a, 540 + 26 * np.sin(ph / 2), 960 + 26 * abs(np.sin(ph / 2)), 1.09, 2.6 * np.sin(ph / 2))
    r = np.random.default_rng(f // 2)
    for a in r.uniform(0, 6.28, 16): p = (540 + 700 * np.cos(a), hz + 900 * np.sin(a)); cv2.line(fr, tuple(map(int, p)), (int(540 + 1300 * np.cos(a)), int(hz + 1700 * np.sin(a))), WHITE, 7, cv2.LINE_AA)
    s = np.sin(ph / 2); fr = lay(fr, fist2(boil(f)), -30 + 40 * s, 250 + 330 * s, 8 * s); fr = lay(fr, fist(boil(f)), 30 + 50 * s, 60 - 260 * s, -12 * s - 4)
    return say(fr, 'ĐI ĐÒI LƯƠNG!', 540, 330 + 14 * abs(s), spring(f, 3, .6, .2), -3, 104, bg=(250, 214, 80))
# ================= 6. tới quán, gặp sếp
@cache
def bg_shop(b):
    k = Ink(200 + b, (206, 170, 108)); k.f([(-160, -160), (1240, -160), (1240, 90), (-160, 110)], (120, 74, 48), 13)
    for i in range(8): k.f([(-160 + i * 180, 90), (20 + i * 180, 90), (20 + i * 180, 190), (-70 + i * 180, 226), (-160 + i * 180, 190)], ((196, 64, 54), (244, 236, 214))[i % 2], 10)
    k.f([(56, 470), (400, 456), (410, 900), (62, 912)], (50, 66, 58), 14)
    for i, y in enumerate((620, 690, 760, 830)): k.l([(100, y), (250 - 20 * (i % 2), y - 4)], 7, (236, 230, 210)); k.l([(310, y - 6), (368, y - 8)], 7, (246, 214, 120))
    k.f([(700, 700), (1160, 690), (1160, 736), (700, 748)], (130, 84, 56), 11)
    for i, c in enumerate(((196, 120, 60), (110, 150, 90), (180, 80, 90), (220, 200, 120))): x = 740 + i * 108; k.f([(x, 560), (x + 76, 556), (x + 80, 698), (x - 2, 702)], c, 10); k.f([(x - 6, 528), (x + 82, 524), (x + 82, 562), (x - 6, 566)], (90, 62, 46), 8)
    k.l([(560, 100), (566, 330)], 8); k.f([(470, 420), (520, 330), (612, 328), (668, 418)], (70, 112, 168), 12); k.glow([(476, 424), (664, 422), (1000, 1300), (160, 1300)], k=.22); return k.a
@cache
def counter(b):
    s = Layer(210 + b); s.f([(-160, 1250), (1240, 1230), (1240, 1420), (-160, 1440)], (176, 122, 78), 15); s.f([(-160, 1440), (1240, 1420), (1240, 2100), (-160, 2100)], (134, 84, 54), 15)
    for x in (120, 420, 720, 1020): s.l([(x, 1450), (x - 10, 2080)], 8, soft=False)
    s.f([(110, 1130), (250, 1124), (232, 1340), (130, 1344)], (214, 150, 96), 11); s.f([(96, 1100), (264, 1094), (266, 1132), (98, 1138)], WHITE, 9); s.l([(200, 1100), (226, 990)], 13, (224, 52, 27)); [s.o(x, y, 13, 13, (50, 34, 28), 0) for x, y in ((152, 1310), (182, 1320), (212, 1306), (166, 1284), (200, 1280))]
    return s.out()
@cache
def point(b): s = Layer(220 + b); slipper(s, 800, 1240, 1.2, -32); paw(s, (890, 1450), (1160, 2240), 160); return s.out()
def sc_shop(f):
    c = bg_shop(boil(f)).astype(np.float32); A = 34; g = f - A; sc = f >= A
    p = pose('chu', L=6 * np.sin(f / 5), R=8 * np.sin(f / 6), wob=6, t=f / 6) if not sc else pose('chu', L=34 + 16 * np.sin(g * 1.3), R=30 + 16 * np.sin(g * 1.3 + 1), wob=9, t=g * 1.4, lean=-.05)
    c = put(c, p, 'chu', 470 + (5 * np.sin(g * 2.4) if sc else 0), 1470 - (110 * np.sin(min(1, g / 12) * np.pi) if sc else 0), .6, sq=(-.12 * np.exp(-g * .2) if sc else .02 * np.sin(f / 5))); c = over(c, counter(boil(f)))
    fr = camera(c, 540 + 10 * np.sin(f / 13), 940, 1.35 - .3 * ez(f, 0, 14) + (.1 * spring(f, A, .5, .2) if sc else 0), 1.5 * np.sin(f / 15) + (3 * spring(f, A, .5, .2) if sc else 0)); k = spring(f, A - 8, .5, .18) if f >= A - 8 else 0
    k = min(k, 1.05); fr = lay(fr, point(boil(f)), (1 - k) * 700 + 12 * np.sin(f * .7), (1 - k) * 900 + 60 + 14 * np.sin(f * .9), 5 * np.sin(f * .5))
    return say(fr, 'Quán của sếp', 540, 330, spring(f, 3, .6, .2), -2, 76) if not sc else say(fr, 'Ơ ơ… có gì\ntừ từ nói em!', 420, 330, spring(f, A + 3, .65, .17), -4, 84)
# ================= 7. đổi vai: mắt của sếp, nhìn từ dưới lên
@cache
def bg_low(b):
    k = Ink(230 + b, (206, 170, 108)); V = (560, 330); far = [(330, 200), (800, 190), (812, 480), (322, 490)]; k.f([(-160, -160), (1240, -160), far[1], far[0]], (150, 104, 70), 13); k.f([(1240, -160), (1240, 2100), far[2], far[1]], (186, 150, 92), 13); k.f([(-160, -160), far[0], far[3], (-160, 2100)], (196, 160, 98), 13); k.f([far[3], far[2], (1240, 2100), (-160, 2100)], (128, 92, 66), 13); k.f(far, (58, 48, 96), 12)
    for t in np.linspace(.12, .88, 5): a = (330 + 470 * t, 200); q = (-160 + 1400 * t, -160); k.l([a, q], 7, soft=False)
    k.f([(500, 20), (650, 16), (690, 90), (460, 96)], (250, 222, 110), 11); k.f([(900, 260), (1160, 60), (1180, 620), (912, 560)], (50, 66, 58), 13); [k.l([(940, 330 + i * 60), (1130, 230 + i * 90)], 7, (236, 230, 210)) for i in range(4)]; k.shade([(100, 1500), (540, 1300), (1000, 1500), (900, 2000), (160, 2000)], .75); return k.a
@cache
def give_up(b): s = Layer(240 + b); paw(s, (170, 1240), (60, 2160), 130, 3); paw(s, (910, 1260), (1040, 2160), 130, 3); s.f([(-160, 1700), (1240, 1680), (1240, 2100), (-160, 2100)], (176, 122, 78), 16); return s.out()
@cache
def big_slip(b): s = Layer(250 + b); slipper(s, 540, 960, 2.1, 0); return s.out()
def sc_low(f):
    c = bg_low(boil(f)).astype(np.float32); A = 38; hit = ez(f, A, A + 7); q = pose('quau', L=20 + 10 * np.sin(f * .8), R=26 + 12 * np.sin(f * .6) - 40 * hit, mouth=.12 + .16 * abs(np.sin(f * .55)), wob=8, t=f / 3)
    c = put(c, q, 'quau', 540 + 5 * np.sin(f * 1.9), 1850, .8 + .06 * ez(f, 0, 30), .74, 1.25, 1.0, -4 + 2 * np.sin(f / 8)); fr = camera(c, 540, 940, 1.02 + .1 * ez(f, 0, 60), -4 + 2 * np.sin(f / 11)); sh = 11 * np.sin(f * 2.1)
    fr = lay(fr, give_up(boil(f)), sh, 40 + 8 * np.sin(f * 1.7))
    if f >= A: h = spring(f, A, .5, .2); fr = lay(fr, big_slip(boil(f)), 230 * (1 - hit) + 40, -420 * (1 - hit) + 30 + 6 * np.sin(f * 1.8), 70 * (1 - hit) + 14, .25 + 1.0 * h)
    fr = say(fr, 'POV: bạn là sếp', 540, 220, spring(f, 2, .6, .2), -2, 76)
    return say(fr, 'TRẢ ĐỦ!', 540, 400, spring(f, A - 2, .7, .16), 4, 150, bg=(196, 40, 36), fg=WHITE) if f >= A - 2 else fr
# ================= 8. nhận tiền
@cache
def bg_desk(b):
    k = Ink(260 + b, (176, 122, 78)); [k.l([(-160, y), (400, y + 16 * (-1) ** i), (1240, y - 10)], 5, (140, 92, 58)) for i, y in enumerate(range(-60, 2100, 210))]; k.f([(-160, -160), (1240, -160), (1240, 170), (-160, 190)], (255, 205, 218), 15); [k.l([(x, -160), (x + 4, 176)], 5, (226, 120, 140)) for x in range(-100, 1240, 130)]
    k.shade([(250, 560), (870, 530), (900, 1240), (270, 1270)], .8); k.f([(222, 520), (846, 500), (872, 1200), (240, 1226)], (246, 240, 222), 13); k.f([(222, 520), (846, 500), (850, 626), (226, 646)], (52, 132, 84), 10)
    for y in (770, 900, 1030, 1150): k.l([(270, y), (824, y - 12)], 5, (190, 180, 160))
    k.o(960, 420, 86, 80, (206, 202, 190), 11); k.o(960, 420, 60, 55, (150, 90, 50), 7); k.f([(80, 1300), (200, 1290), (206, 1322), (84, 1332)], (70, 112, 168), 9); l = np.dstack([k.a, np.full((CH, CW), 255)]).astype(np.float32); l = stick(l, label('PHIẾU LƯƠNG', 60, None, WHITE, 4, 0), 536 + M, 572 + M, 1, -2); l = stick(l, label('18K/giờ', 60, None, (150, 140, 130), 4, 0), 430 + M, 712 + M, 1, -2); return l
@cache
def line_txt(t): l = np.zeros((CH, CW, 4), np.float32); return phone_text(l, t, 290 + M, 960 + M, 56)
@cache
def cash(b):
    s = Layer(270 + b)
    for i in range(4): s.f([(360 + 14 * i, 1030 - 16 * i), (720 + 14 * i, 1010 - 16 * i), (732 + 14 * i, 1190 - 16 * i), (372 + 14 * i, 1210 - 16 * i)], ((120, 180, 130), (150, 205, 150))[i % 2], 10)
    s.o(590, 1070, 52, 46, (190, 226, 180), 8); s.l([(440, 1030), (450, 1110)], 7); s.l([(730, 1014), (738, 1090)], 7); paw(s, (560, 970), (660, -300), 130); return s.out()
@cache
def take(b): s = Layer(280 + b); paw(s, (330, 1290), (120, 2160), 150); paw(s, (770, 1280), (980, 2160), 150); return s.out()
def sc_pay(f):
    c = bg_desk(boil(f)); l = lay(np.dstack([np.zeros((H, W, 3)), np.zeros((H, W, 1))]).astype(np.float32), c, 0, 0)[..., :3].copy(); cv2.line(l, (300, 726), (300 + int(270 * ez(f, 12, 20)), 700), (196, 40, 36), 12, cv2.LINE_AA) if f > 12 else 0
    for i, t in enumerate(('+ Bù phần thiếu', '+ Tiền lãi')):
        if f >= 24 + i * 14: k = spring(f, 24 + i * 14, .6, .2); l = lay(l, line_txt(t), 0, -118 + i * 132, -1.6, .6 + .4 * k, 520, 960)
    fr = cv2.warpAffine(l, cv2.getRotationMatrix2D((540, 960), 2 * np.sin(f / 19), 1.12 - .06 * ez(f, 0, 20)), (W, H), borderMode=cv2.BORDER_REPLICATE); d = ez(f, 52, 66); up = ez(f, 76, 90)
    if f >= 50: fr = lay(fr, cash(boil(f)), 0, -1300 * (1 - d) + 110 * up + 6 * np.sin(f * .9), 3 * np.sin(f / 6))
    fr = lay(fr, take(boil(f)), 0, 420 * (1 - ez(f, 42, 58)) - 70 * d + 260 * up + 10 * np.sin(f / 5), 1.5 * np.sin(f / 7))
    fr = say(fr, 'Trả thiếu là phải\nbù đủ + tiền lãi', 540, 340, spring(f, 4, .6, .2), -2, 78, bg=(250, 214, 80)); return say(fr, 'Theo Nghị định 283/2026 · Chuyện hư cấu', 520, 1560, 1, 0, 34, pad=12, bd=5)
SC = [('giuong', sc_bed), ('tin', sc_news), ('guong', sc_mirror), ('dep', sc_down), ('chay', sc_run), ('quan', sc_shop), ('sep', sc_low), ('tien', sc_pay), ('lai', lambda f: sc_bed(f, True))]
def lids(fr, k):                                                 # chớp mắt
    if k <= 0: return fr
    x = np.arange(0, W + 60, 60); y = 1 - ((x - 540) / 900.) ** 2 * .5
    for up in (1, -1): e = (960 * k * 1.25 * (.55 + .45 * y)) if up == 1 else H - 960 * k * 1.25 * (.55 + .45 * y); p = np.stack([x, e], 1).tolist() + [[W + 9, -9 if up == 1 else H + 9], [-9, -9 if up == 1 else H + 9]]; cv2.fillPoly(fr, [np.array(p, int)], (24, 18, 22), cv2.LINE_AA)
    return fr
def frame(F):
    n = max(i for i, (k, _) in enumerate(SC) if F >= T[k]); f = F - T[SC[n][0]]; fr = SC[n][1](f).astype(np.float32).copy()
    if F < T['tin'] or (n == 8 and f >= 62): fr = say(fr, 'POV: sếp trả bạn\n18K một giờ', 540, 330, 1 if n == 0 else spring(f, 62, .6, .3), -2, 92, bg=(250, 214, 80))
    for c in (T['guong'], T['lai']): fr = lids(fr, 1 - abs(F - c) / 5.)
    if F in (T['guong'] + 45, T['sep'] + 45): fr = fr * .35 + 255 * .65
    return fr.clip(0, 255).astype('uint8')
def part(a):
    i, lo, hi = a; cv2.setNumThreads(1); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', f'{HERE}/tmp/{i}.mp4'], stdin=subprocess.PIPE)
    for F in range(lo, hi): p.stdin.write(frame(F).tobytes())
    p.stdin.close(); return p.wait()
def main(av):
    if av:
        fs = [int(q) for q in av[1:]]
        with Pool(4) as p: im = p.map(frame, fs)
        im = [cv2.resize(q, None, fx=.42, fy=.42, interpolation=cv2.INTER_AREA) for q in im]; n = 5; im += [np.zeros_like(im[0])] * (-len(im) % n); Image.fromarray(np.vstack([np.hstack(im[i:i + n]) for i in range(0, len(im), n)])).save(av[0])
    else:
        os.makedirs(HERE + '/tmp', exist_ok=True); e = list(range(0, TOTAL, 39)) + [TOTAL]
        with Pool(4) as p: assert not any(p.map(part, [(i, a, b) for i, (a, b) in enumerate(zip(e, e[1:]))], 1))
        open(HERE + '/tmp/l.txt', 'w').write(''.join(f"file '{i}.mp4'\n" for i in range(len(e) - 1))); subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', HERE + '/tmp/l.txt', '-c', 'copy', HERE + '/tmp/cam.mp4'])
if __name__ == '__main__': main(sys.argv[1:])

"""Clip POV 21 giây: mai 1/1 mà sếp kêu đi làm. python3 le.py [anh.png khung...]
Bộ luật Lao động 2019: Điều 112 (1/1 nghỉ 1 ngày, hưởng nguyên lương), Điều 98 (làm ngày lễ ít nhất 300%, chưa kể lương ngày lễ với người hưởng lương ngày). Chuyện hư cấu."""
import sys, os, subprocess
from pov import *
import pov
T = dict(phao=0, cua=78, lich=150, tu=240, tinh=315, goi=450, vui=540, het=630); TOTAL = T['het']; YEL, RED = (250, 214, 80), (196, 40, 36)
BUR = [(250, 640, 4, (255, 111, 145)), (820, 520, 16, (250, 222, 110)), (540, 830, 30, (120, 210, 230)), (190, 1000, 44, (250, 222, 110)), (880, 900, 56, (255, 111, 145)), (420, 560, 68, (150, 230, 140)), (760, 760, 80, (250, 222, 110))]
def fireworks(fr, f, off=0, z=1.):                               # pháo hoa nở ra rồi rủ xuống
    for i, (x, y, t0, c) in enumerate(BUR):
        t = (f + off - t0) % 88
        if t > 34: continue
        if t < 5: cv2.line(fr, (int(x), int(y + 420 - 84 * t)), (int(x), int(y + 520 - 84 * t)), c, 9, cv2.LINE_AA); continue
        u = t - 5; r = 300 * z * (1 - np.exp(-u / 6)); w = max(1, int(15 * (1 - u / 30)))
        for k, a in enumerate(np.linspace(0, 6.283, 15)[:-1] + i):
            q = r * (1 if k % 2 else .68); r0 = q * (.35 + .5 * min(1, u / 18)); g = .28 * u * u; p = lambda R: (int(x + R * np.cos(a)), int(y + R * np.sin(a) + g * R / 300)); cv2.line(fr, p(r0), p(q), INK, w + 9, cv2.LINE_AA); cv2.line(fr, p(r0), p(q), c, w, cv2.LINE_AA)
    return fr
@cache
def bg_city(b):
    k = Ink(300 + b, (42, 36, 84)); r = np.random.default_rng(3); [k.o(*p, 5, 5, (240, 226, 160), 0) for p in r.uniform((0, 0), (1080, 1100), (22, 2))]
    for i, (x, w, h) in enumerate(((-170, 230, 1180), (50, 190, 1020), (230, 150, 1230), (370, 230, 1100), (590, 160, 960), (740, 210, 1160), (940, 320, 1050))):
        k.f([(x, h), (x + w, h - 8), (x + w, 2100), (x, 2100)], ((66, 58, 112), (54, 48, 98))[i % 2], 11)
        for u in range(int(w // 58)):
            for v in range(6):
                if r.random() < .55: X, Y = x + 24 + u * 58, h + 50 + v * 84; k.f([(X, Y), (X + 28, Y), (X + 28, Y + 38), (X, Y + 38)], (238, 196, 70), 5)
    return k.a
@cache
def rail(b):
    s = Layer(310 + b); s.f([(-160, 1540), (1240, 1520), (1240, 1580), (-160, 1600)], (150, 98, 60), 14)
    for x in range(-120, 1240, 150): s.f([(x, 1600), (x + 34, 1600), (x + 34, 2090), (x, 2090)], (150, 98, 60), 11)
    return s.out()
@cache
def phone(b, n):
    s = Layer(320 + b); s.f([(270, 700), (780, 688), (806, 1500), (284, 1514)], (44, 42, 52), 15); s.f([(300, 756), (756, 746), (776, 1446), (312, 1460)], (232, 238, 244), 8); s.f([(300, 756), (756, 746), (760, 856), (303, 866)], (70, 128, 190), 7); s.o(354, 808, 32, 32, (52, 132, 84), 6); s.f([(326, 906), (738, 900), (742, 1086), (330, 1094)], WHITE, 7)
    if n: s.f([(500, 1124), (746, 1120), (750, 1220), (504, 1226)], (150, 214, 130), 7)
    paw(s, (320, 1400), (80, 2150), 150, 3); paw(s, (770, 1385), (1030, 2150), 150, 3); l = s.out(); l = phone_text(l, 'Sếp', 396 + M, 806 + M, 52, WHITE); l = phone_text(l, 'Mai 1/1\nđi làm nha em', 332 + M, 998 + M, 52, RED); return phone_text(l, 'Ủa lễ mà?', 508 + M, 1172 + M, 42) if n else l
HOOK = 'POV: mai lễ mà\nsếp kêu đi làm'
def sc_phao(f, last=False):
    fr = camera(bg_city(boil(f)), 540 + 12 * np.sin(f / 17), 950, 1.06, 1.1 * np.sin(f / 21)).copy(); fr = lay(fireworks(fr, f, 24), rail(boil(f)), 8 * np.sin(f / 15), 0)
    bz = 7 * np.exp(-(f - 1) * .2) * np.sin(f * 2.6); fr = lay(fr, phone(boil(f), int(f > 40)), 8 * np.sin(f / 15) + bz, 14 * np.sin(f / 11), 1.6 * np.sin(f / 17)); return say(fr, HOOK, 540, 330, 1, -2, 96, bg=YEL)
# ---- 2. dòm mắt mèo trên cửa: ảnh cong như mắt cá
@cache
def bg_hall(b):
    k = Ink(330 + b, (150, 178, 160)); far = [(360, 620), (720, 616), (724, 1180), (356, 1186)]; k.f([(-160, 2090), far[3], far[2], (1240, 2090)], (176, 122, 78), 13); k.f([(-160, -160), far[0], far[3], (-160, 2090)], (124, 154, 136), 13); k.f([(1240, -160), far[1], far[2], (1240, 2090)], (134, 164, 146), 13); k.f(far, (96, 124, 110), 13); k.f([(450, 760), (630, 758), (632, 1180), (448, 1184)], (150, 98, 60), 10); k.o(600, 980, 10, 10, (250, 214, 80), 5); k.f([(420, 120), (660, 116), (620, 200), (460, 204)], (250, 222, 110), 11); k.f([(40, 700), (190, 760), (192, 1240), (44, 1330)], (150, 98, 60), 12); return k.a
def sc_cua(f):
    A = 30; near = ez(f, A, A + 8); g = f - A; c = bg_hall(boil(f)).astype(np.float32)
    c = put(c, pose('chu', L=14 + 12 * np.sin(f * .55), R=12 * np.sin(f * .4), wob=9, t=f / 4, mouth=.2 * near), 'chu', 540 + 10 * np.sin(f / 5), 1330 + 560 * near - 26 * abs(np.sin(f / 4)), .42 + .42 * near); fr = camera(c, 540, 960, 1)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); R = 500.; dx, dy = (x - 540) / R, (y - 1000) / R; r = np.hypot(dx, dy); m = .55 + .75 * r * r; fr = cv2.remap(fr, 540 + dx * R * m, 1000 + dy * R * m, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); a = np.clip((1 - r) * R, 0, 1)[..., None]; sh = (1 - .45 * sm((r - .7) / .3))[..., None]; fr = fr * sh * a + np.array((34, 26, 28)) * (1 - a)
    for rr, w, col in ((500, 34, (196, 160, 70)), (524, 11, INK), (482, 9, INK)): cv2.circle(fr, (540, 1000), rr, col, w, cv2.LINE_AA)
    return say(fr, 'Cốc cốc cốc!', 540, 330, spring(f, 3, .6, .2), -3, 96) if f < A + 4 else say(fr, 'ĐI LÀM HÔNG EM?', 540, 330, spring(f, A + 4, .7, .2), 3, 84, bg=RED, fg=WHITE)
# ---- 3. xé lịch
def page(b, sd, num, col, head):
    s = Layer(sd + b); s.f([(180, 560), (890, 548), (902, 1330), (186, 1346)], (246, 240, 222), 14); s.f([(180, 560), (890, 548), (893, 700), (182, 712)], col, 12); l = s.out(); l = stick(l, label(head, 74, None, WHITE, 4, 0), 536 + M, 628 + M, 1, -1); return stick(l, label(num, 400, None, col, 4, 0), 542 + M, 1000 + M, 1, -1)
p31 = cache(lambda b: page(b, 340, '31', (60, 60, 70), 'THÁNG 12 · 2026')); p1 = cache(lambda b: page(b, 350, '1', RED, 'THÁNG 1 · 2027'))
@cache
def bg_wall(b): k = Ink(360 + b, (158, 150, 74)); k.shade([(230, 600), (930, 580), (960, 1390), (240, 1400)], .75); lizard(k, 60, 1440, 1.3); k.f([(-160, 1720), (1240, 1700), (1240, 2090), (-160, 2090)], (112, 84, 58), 13); [k.l(q, 6, soft=False, taper=True) for q in ([(900, 20), (960, 120), (930, 200), (1010, 300)], [(960, 120), (1060, 140)])]; return k.a
@cache
def grab(b): s = Layer(370 + b); paw(s, (800, 1270), (1180, 2160), 150, 3); return s.out()
def sc_lich(f):
    A = 16; u = ez(f, A, A + 12); fr = camera(bg_wall(boil(f)), 540, 960, 1.05, 1.5 * np.sin(f / 18)); fr = lay(fr, p1(boil(f)), 0, 0, 1.2 * np.sin(f / 9))
    if u < 1: fr = lay(fr, p31(boil(f)), -900 * u * u, 700 * u * u, -50 * u, 1, 200, 560)
    fr = lay(fr, grab(boil(f)), 300 * (1 - ez(f, 0, 9)) - 900 * u * (u < 1) + 500 * (u >= 1), 500 * (1 - ez(f, 0, 9)) + 500 * u, -20 * u)
    if f >= 34: fr = say(fr, 'Nghỉ 1 ngày', 400, 1280, spring(f, 34, .6, .2), -5, 92, bg=(178, 214, 190))
    if f >= 46: fr = say(fr, 'VẪN CÓ LƯƠNG!', 560, 1470, spring(f, 46, .65, .17), 3, 104, bg=YEL)
    return say(fr, 'Khoan, luật nói gì?', 520, 330, spring(f, 3, .6, .2), -2, 80)
# ---- 4. từ trong tủ lạnh nhìn ra
@cache
def bg_kitchen(b):
    k = Ink(380 + b, (62, 66, 96))
    for y in range(-100, 1300, 180): k.l([(-160, y), (1240, y)], 5, (46, 48, 74), False)
    for x in range(-100, 1300, 180): k.l([(x, -160), (x, 1400)], 5, (46, 48, 74), False)
    k.f([(-160, 1380), (1240, 1370), (1240, 2090), (-160, 2090)], (84, 70, 78), 13); k.f([(640, 420), (960, 414), (964, 760), (644, 766)], (110, 72, 50), 12); k.f([(670, 450), (930, 444), (934, 730), (674, 736)], (42, 36, 84), 8); k.o(850, 540, 34, 34, (240, 226, 160), 6); k.glow([(250, 2090), (830, 2090), (1000, 300), (80, 300)], (255, 246, 200), .4); return k.a
@cache
def fridge(b):
    s = Layer(390 + b); W1 = (226, 236, 240)
    s.f([(-168, -168), (110, -168), (180, 150), (180, 1640), (90, 2090), (-168, 2090)], W1, 15); s.f([(1248, -168), (980, -168), (905, 150), (905, 1640), (1000, 2090), (1248, 2090)], W1, 15); s.f([(-168, -168), (1248, -168), (905, 150), (180, 150)], (206, 220, 226), 15); s.f([(-168, 2090), (90, 1640), (995, 1640), (1248, 2090)], (206, 220, 226), 15)
    s.f([(180, 1480), (905, 1476), (990, 1560), (90, 1566)], (170, 206, 220), 11); s.f([(220, 1500), (216, 1290), (246, 1240), (250, 1170), (306, 1168), (310, 1240), (340, 1290), (336, 1500)], (110, 160, 90), 12); s.f([(218, 1340), (338, 1338), (337, 1430), (217, 1432)], (246, 240, 222), 8)
    [s.o(x, 1484, 44, 54, (244, 224, 196), 10) for x in (420, 510, 600)]; s.f([(700, 1520), (690, 1400), (880, 1396), (872, 1520)], (196, 64, 54), 12); s.f([(680, 1400), (686, 1360), (884, 1356), (890, 1396)], (244, 236, 214), 10); return s.out()
def sc_tu(f):
    o = ez(f, 0, 12); c = bg_kitchen(boil(f)).astype(np.float32); c = put(c, pose('cuoi', L=20 + 10 * np.sin(f / 4), R=14 * np.sin(f / 5), wob=9, t=f / 5, mouth=.1 * ez(f, 30, 40)), 'cuoi', 540, 1640 + 14 * np.sin(f / 5), .58 + .16 * ez(f, 28, 60)); fr = camera(c, 540, 960, 1.02, 2 * np.sin(f / 14)); fr = lay(fr, fridge(boil(f)), 4 * np.sin(f / 9), 0)
    if o < 1: e = int(W * o); cv2.rectangle(fr, (e, 0), (W, H), (30, 32, 44), -1); cv2.line(fr, (e, 0), (e, H), WHITE, 16); cv2.line(fr, (e + 14, 0), (e + 14, H), INK, 14)
    return say(fr, 'Còn lỡ đi làm\nthì được nhiêu?', 540, 330, spring(f, 10, .55, .2), -2, 88)
# ---- 5. bấm máy tính
ROW = ('Lương ngày lễ', '250K'), ('Đi làm: +300%', '750K')
@cache
def bg_calc(b, scr):
    k = Ink(400 + b, (196, 128, 92)); [k.l([(-160, y), (500, y + 14 * (-1) ** i), (1240, y)], 5, (160, 98, 68)) for i, y in enumerate(range(-60, 2100, 200))]; k.shade([(140, 520), (960, 500), (980, 1000), (160, 1010)], .8); k.f([(110, 470), (930, 456), (940, 960), (116, 972)], (246, 240, 222), 13); [k.l([(150, y), (900, y - 10)], 5, (190, 180, 160)) for y in (640, 790)]
    k.f([(190, 1040), (850, 1032), (874, 1900), (180, 1910)], (68, 134, 136), 16); k.f([(236, 1084), (806, 1078), (810, 1216), (238, 1222)], (186, 210, 160), 11)
    for r in range(4):
        for c in range(4): x, y = 244 + c * 146, 1262 + r * 146; k.f([(x, y), (x + 118, y - 2), (x + 120, y + 112), (x + 2, y + 114)], (250, 214, 80) if c == 3 else (244, 236, 214), 10)
    l = np.dstack([k.a, np.full((CH, CW), 255)]).astype(np.float32)
    for i, t in enumerate('789÷456×123-0.=+'): l = stick(l, label(t, 60, None, INK, 4, 0), 304 + (i % 4) * 146 + M, 1318 + (i // 4) * 146 + M)
    t = label(scr, 100, None, INK, 4, 0); return stick(l, t, 790 - t.shape[1] / 2 + M, 1150 + M)
@cache
def press(b): s = Layer(410 + b); paw(s, (745, 1420), (1120, 2260), 135); return s.out()
@cache
def rtxt(i): l = np.zeros((CH, CW, 4), np.float32); l = phone_text(l, ROW[i][0], 140 + M, 0, 62) if 0 else phone_text(l, ROW[i][0], 140 + M, 570 + i * 150 + M, 60); return phone_text(l, ROW[i][1], 690 + M, 570 + i * 150 + M, 78, (RED if i else INK))
KEYS = (14, 34, 58, 74)
def sc_tinh(f):
    scr = '0' if f < 14 else '250' if f < 34 else '250+750' if f < 74 else '1000'; c = bg_calc(boil(f), scr); fr = cv2.warpAffine(c[..., :3].copy(), cv2.getRotationMatrix2D((540 + M, 960 + M), 1.5 * np.sin(f / 21), 1.04) + np.float32([[0, 0, -M], [0, 0, -M]]), (W, H))
    for i, a in enumerate((16, 40)):
        if f >= a: fr = lay(fr, rtxt(i), 0, 0, 0, .6 + .4 * spring(f, a, .6, .2), 540, 570 + 150 * i)
    if f >= 76: fr = say(fr, '= 1 TRIỆU!', 540, 880, spring(f, 76, .6, .15), -3, 128, bg=YEL)
    d = sum(np.exp(-((f - k) / 3.) ** 2) for k in KEYS); fr = lay(fr, press(boil(f)), -150 * (f < 34) * ez(f, 6, 12) + 20 * np.sin(f / 7) + 130 * ez(f, 82, 92), 110 * (1 - d) + 40 + 700 * (1 - ez(f, 2, 10)) + 420 * ez(f, 82, 94))
    fr = say(fr, 'Ví dụ lương ngày 250K', 520, 250, spring(f, 3, .6, .2), -2, 72); return say(fr, 'Mức tối thiểu với người hưởng lương ngày\nĐiều 98, 112 Bộ luật Lao động 2019', 520, 390, 1, 0, 34, pad=14, bd=6)
# ---- 6. gọi video cho sếp
@cache
def pip(b): k = Ink(420 + b, (68, 134, 136)); k.f([(-160, 1300), (1240, 1300), (1240, 2090), (-160, 2090)], (148, 119, 88), 13); return k.a
@cache
def ui(b):
    s = Layer(430 + b)
    for x, c in ((300, (120, 124, 130)), (540, RED), (780, (120, 124, 130))): s.o(x, 1660, 84, 84, c, 12)
    s.l([(494, 1676), (510, 1648), (540, 1640), (570, 1648), (586, 1676)], 24, WHITE); s.f([(276, 1636), (276, 1690), (300, 1690), (300, 1636)], WHITE, 0); s.l([(262, 1670), (300, 1712), (338, 1670)], 8, WHITE); s.f([(744, 1634), (796, 1632), (796, 1690), (744, 1692)], WHITE, 0); s.f([(804, 1656), (830, 1636), (830, 1688), (804, 1668)], WHITE, 0); return s.out()
def sc_goi(f):
    A = 42; g = f - A; no = f >= A; c = pov.bg_shop(boil(f)).astype(np.float32)
    c = put(c, pose('chu', L=(36 + 14 * np.sin(g * 1.4)) if no else 6 * np.sin(f / 5), R=(30 + 14 * np.sin(g * 1.2)) if no else 6 * np.sin(f / 6), wob=14 if no else 7, t=f / (1.5 if no else 6), lean=.05 * np.sin(f / 7)), 'chu', 520 + (8 * np.sin(g * 2.5) if no else 0), 1960, .92, sq=.1 * np.exp(-g * .2) * np.cos(g * .6) if no else 0); fr = camera(c, 540, 1000, 1.02 + (.08 * spring(f, A, .5, .2) if no else 0), 3 * np.sin(f / 13))
    if no:
        for i in range(7): t = (g * 1.0 + i * 5) % 22; x, y = 520 + (-1) ** i * (170 + 14 * t), 960 - 22 * t + 1.6 * t * t + 30 * (i % 3); cv2.ellipse(fr, (int(x), int(y)), (17, 26), 0, 0, 360, (182, 226, 240), -1, cv2.LINE_AA); cv2.ellipse(fr, (int(x), int(y)), (17, 26), 0, 0, 360, INK, 7, cv2.LINE_AA)
    q = put(pip(boil(f)).astype(np.float32), pose('cuoi', L=12 + 14 * np.sin(f / 3), R=10 * np.sin(f / 4), wob=8, t=f / 4), 'cuoi', 540, 1560, .72); q = cv2.resize(camera(q, 540, 960, 1), (250, 380), interpolation=cv2.INTER_AREA); fr[560:940, 690:940] = q; cv2.rectangle(fr, (690, 560), (940, 940), INK, 13, cv2.LINE_AA); fr = lay(fr, ui(boil(f)), 0, 0)
    return say(fr, 'Mai sếp trả em\n1 triệu nha?', 480, 340, spring(f, 5, .6, .2), -2, 88, bg=(150, 214, 130)) if not no else say(fr, 'THÔI NGHỈ LỄ\nĐI EM!!!', 480, 350, spring(f, A, .7, .16), 3, 108, bg=RED, fg=WHITE)
# ---- 7. gác chân coi pháo hoa
@cache
def legs(b): return pov.belly(b)
def sc_vui(f):
    fr = camera(bg_city(boil(f)), 540 + 12 * np.sin(f / 17), 950, 1.06, 1.1 * np.sin(f / 21)).copy(); d = ez(f, 74, 88); fr = lay(fireworks(fr, f, 24 + T['vui'] % 88 - T['vui'] % 88 + 86), rail(boil(f)), 0, 0); k = spring(f, 2, .4, .16)
    fr = lay(fr, legs(boil(f)), 10 * np.sin(f / 6), 560 + 500 * (1 - k) + 14 * np.sin(f / 5) + 900 * d, 2 * np.sin(f / 6), 1.02)
    if f < 76: fr = say(fr, 'Nghỉ lễ vui nha!', 540, 300, spring(f, 6, .6, .2), -2, 100, bg=YEL); fr = say(fr, 'Đi làm thì nhớ đòi đủ', 540, 450, spring(f, 28, .6, .2), 2, 72); fr = say(fr, 'Chuyện hư cấu, luật thiệt', 520, 1500, 1, 0, 36, pad=12, bd=6)
    if d > 0: fr = lay(fr, phone(boil(f), 0), 0, 1500 * (1 - d))
    return say(fr, HOOK, 540, 330, spring(f, 78, .6, .35), -2, 96, bg=YEL) if f >= 78 else fr
SC = [('phao', sc_phao), ('cua', sc_cua), ('lich', sc_lich), ('tu', sc_tu), ('tinh', sc_tinh), ('goi', sc_goi), ('vui', sc_vui)]
def frame(F):
    n = max(i for i, (k, _) in enumerate(SC) if F >= T[k]); fr = SC[n][1](F - T[SC[n][0]]).astype(np.float32).copy(); fr = lids(fr, 1 - abs(F - T['lich']) / 5.)
    if F == T['goi'] + 42: fr = fr * .35 + 255 * .65
    return fr.clip(0, 255).astype('uint8')
if __name__ == '__main__': pov.frame, pov.TOTAL = frame, TOTAL; pov.main(sys.argv[1:])

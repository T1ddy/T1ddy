"""Clip 3 giây "Con muỗi": nét nhân vật mảnh, nền nét dày, ít màu, không lời. python3 muoi.py [anh.png khung...]"""
import sys
import pov
from pov import *
TOTAL = 90
WALL, WALL2, SOFA, SOFA2, WOOD, WOOD2 = (196, 142, 112), (176, 124, 98), (74, 112, 112), (56, 88, 92), (126, 96, 76), (98, 74, 60); PINK, HEART, TEA, NOSE = (255, 190, 206), (222, 44, 72), (205, 126, 44), (250, 160, 176)
class Pen(Ink):                                                  # vẽ đè lên nền có sẵn; wk chỉnh độ dày nét
    def __init__(s, seed, base): s.r = np.random.default_rng(seed); s.a = base.copy(); s.wk = 1.
    def ink(s, p, w, c, taper): super().ink(p, w * s.wk, c, taper)
def mosquito(s, x, y, z, f, rot=0):
    r = np.radians(rot); R = lambda l: [(x + z * (u * np.cos(r) - v * np.sin(r)), y + z * (u * np.sin(r) + v * np.cos(r))) for u, v in l]; w = max(2.2, 3 * z ** .5); fl = 26 * np.sin(f * 2.7)
    for sg in (-1, 1): s.f(R([(0, -6), (sg * 30, -44 - fl), (sg * 66, -50 - fl), (sg * 62, -26 - fl * .5), (sg * 26, -6)]), (232, 238, 244), w, True, .4)
    for sg in (-1, 1):
        for i, u in enumerate((-10, 2, 14)): s.l(R([(u, 6), (u + sg * 26, 14 + 4 * i), (u + sg * 34, 42 + 3 * i)]), w, taper=False, wob=.3)
    s.f(R([(-9, -8), (9, -8), (12, 12), (6, 44), (0, 54), (-6, 44), (-12, 12)]), (70, 62, 72), w, True, .3); [s.l(R([(-9, v), (9, v)]), w, (214, 206, 200), wob=.2) for v in (14, 26, 38)]
    s.o(*R([(0, -18)])[0], 13 * z, 12 * z, (70, 62, 72), w); [s.o(*R([(sg * 7, -21)])[0], 5.5 * z, 6 * z, WHITE, w * .6) for sg in (-1, 1)]; [s.o(*R([(sg * 6, -20)])[0], 2 * z, 2 * z, INK, 0) for sg in (-1, 1)]; s.l(R([(0, -8), (0, 24)]), w, wob=.2)
def guy(s, x, y, k, look=None, lid=0., brow=0., mouth='cuoi', L=(-330, -430), R=(310, -300), lean=0., sq=0., wind=0., lw=4., mad=0., hold=None, mark=False, stand=False, cross=False, puff=0.):
    P = lambda u, v: (x + k * (u * (1 + sq * .7) + lean * -v), y + k * v * (1 - sq)); f = lambda l, c, w=lw, soft=True: s.f([P(*q) for q in l], c, w, soft, .55); ln = lambda l, w=lw, c=INK, soft=True, tp=True: s.l([P(*q) for q in l], w, c, soft, tp, .55)
    def arm(a, b, sg):                                           # tay: tô trước, viền hở ở vai
        a, b = np.array(a, float), np.array(b, float); m = (a + b) / 2 + np.array([sg * 26, 34]); e = b - m; e /= np.hypot(*e) + 1e-6; n = np.array([-e[1], e[0]]); q = [a + n * 40, m + n * 50, b - e * 20 + n * 48, b + e * 22 + n * 24, b + e * 26 - n * 12, b - e * 12 - n * 48, m - n * 50, a - n * 40]; c = curve(q, 10)
        s.f([P(*t) for t in c[::4]], WHITE, 0, True, .3); s.l([P(*t) for t in q], lw, INK, True, False, .55); [ln([b + e * 20 + n * t, b - e * 12 + n * t * .9]) for t in (-14, 12)]
    foot = lambda sg: (f([(sg * 90, -40), (sg * 100, 8), (sg * 128, 30), (sg * 200, 34), (sg * 238, 8), (sg * 232, -46), (sg * 180, -80), (sg * 120, -76)], WHITE), [ln([(sg * u, 30), (sg * u, 8)]) for u in (150, 178, 206)])
    if stand: [foot(sg) for sg in (-1, 1)]
    w = 16 * wind
    f([(-250, -20), (-246, -120), (-222, -240), (-182, -350), (-130, -470), (-84, -570), (-40, -622), (0, -634), (42, -622), (86, -570), (134, -470), (186, -350), (224, -240), (248, -120), (252, -20), (120, 0), (-120, 0)], WHITE)
    f([(-250, -132), (-120, -112), (0, -106), (120, -112), (248, -132), (262, -20), (240, 6), (60, -4), (0, -34), (-60, -4), (-240, 6), (-262, -20)], PINK)
    for u, v in ((-200, -74), (-128, -44), (-70, -80), (70, -78), (134, -44), (204, -76)): [s.o(*P(u + d, v), 9.5 * k, 9 * k, HEART, 0) for d in (-7, 7)]; f([(u - 16, v + 3), (u + 16, v + 3), (u, v + 22)], HEART, 0, False)
    if not stand: [foot(sg) for sg in (-1, 1)]
    ln([(-6, -186), (0, -178), (7, -187)])
    # mầm cây bị gió thổi
    b = (12 + w * 2.4, -688 + abs(w) * .6); s.l([P(0, -632), P(3 + w, -662), P(*b)], lw * 1.3, (72, 150, 60), True, False, .4)
    for sg in (-1, 1): f([b, (b[0] + sg * 24 + w, b[1] - 26), (b[0] + sg * 58 + w * 1.6, b[1] - 20 + abs(w) * .4), (b[0] + sg * 32 + w, b[1] + 2)], (126, 200, 80))
    g = 9 * mad; eyes = ((-58, -452 - g), (62, -458 + g)); [s.o(*P(sg * 116, -392), 26 * k, 16 * k, (255, 214, 220) if mad < .5 else (250, 150, 150), 0) for sg in (-1, 1)]
    for i, (u, v) in enumerate(eyes):
        s.o(*P(u, v), 49 * k, 49 * k, WHITE, 0)
        if mad > .6:                                             # nhắm tịt, nhăn nhúm
            sg = (1, -1)[i]; [ln([(u - sg * 32, v - 20 + 5 * t), (u + sg * 6, v + 2), (u + sg * 24, v + 6)][::1]) for t in (0, 2)]; ln([(u + sg * 24, v + 6), (u - sg * 10, v + 14), (u - sg * 32, v + 28)]); ln([(u - sg * 26, v + 36), (u, v + 30)])
        else:
            ex, ey = P(u, v); d = np.array(look if look is not None else (ex, ey + 9), float) - (ex, ey); n = np.hypot(*d) + 1e-6; o = d / n * min(25 * k, n * .5); s.o(ex + o[0], ey + o[1], 19 * k, 20 * k, INK, 0); s.o(ex + o[0] - 6 * k, ey + o[1] - 7 * k, 5.5 * k, 5.5 * k, WHITE, 0)
            if lid > .03:
                h = -49 + 98 * lid; cv2_p = [(u + 50 * np.cos(t), v + 50 * np.sin(t)) for t in np.linspace(np.pi, 2 * np.pi, 13)]; cut = [(p, min(q, v + h)) for p, q in cv2_p]; yy = h; hw = (max(0, 49 ** 2 - yy ** 2)) ** .5; f([(u + 49 * np.cos(t), v + 49 * np.sin(t)) for t in np.linspace(np.pi + np.arcsin(-yy / 49), 2 * np.pi - np.arcsin(-yy / 49), 12)], WHITE, 0, False); ln([(u - hw, v + yy), (u, v + yy + 5), (u + hw, v + yy)], tp=False)
        s.l([P(u + 50 * np.cos(t), v + 50 * np.sin(t)) for t in np.linspace(0, 6.4, 15)], lw * 1.25, INK, True, False, .5)
    ln([(-9, -455 - g * .5), (4, -460), (13, -456 + g * .5)], lw * 1.25, tp=False); ln([(-107, -456 - g), (-128, -462)]); ln([(111, -460 + g), (132, -468)])
    if mark: ln([(36, -484), (58, -462), (48, -446), (74, -428)]); ln([(58, -462), (84, -474)])
    for sg, (u, v) in zip((-1, 1), eyes): ln([(u - 34, v - 66 - 26 * brow + sg * -0 + (26 * mad if sg == 1 else 0)), (u, v - 76 - 34 * brow), (u + 34, v - 66 - 26 * brow + (26 * mad if sg == -1 else 0))], lw * 2)
    f([(-17, -392), (0, -400), (18, -393), (12, -378), (0, -372), (-11, -379)], NOSE, lw * .7)
    M0 = -322
    if mouth == 'cuoi': ln([(-92, -352), (-50, M0 + 2), (0, M0 + 8), (52, M0), (94, -356)], tp=False); f([(-18, M0 + 6), (16, M0 + 6), (15, M0 + 32), (-16, M0 + 32)], WHITE, lw, False); ln([(-1, M0 + 8), (-1, M0 + 30)]); f([(24, M0 + 4), (56, M0 - 2), (60, M0 + 50), (42, M0 + 66), (24, M0 + 50)], (255, 142, 170))
    elif mouth == 'hut': [ln([(sg * (14 + puff * 10), -346), (sg * 26, -330), (sg * 14, -312)]) for sg in (-1, 1)]; s.o(*P(0, -328), 13 * k, 11 * k, INK, 0)
    elif mouth == 'ngang': ln([(-44, -326), (0, -330), (46, -324)], tp=False)
    elif mouth == 'o': s.o(*P(0, -318), 20 * k, 26 * k, (120, 40, 50), lw)
    elif mouth == 'meo': ln([(-52, -312), (-26, -326), (0, -314), (26, -328), (52, -312)], tp=False)
    elif mouth == 'nghien':
        q = [(-104, -346), (-50, -358), (0, -360), (52, -358), (106, -348), (112, -300), (96, -262), (40, -250), (-40, -250), (-98, -262), (-112, -300)]; f(q, WHITE, lw * 1.5); f([(-30, -357), (4, -359), (5, -306), (-30, -306)], (250, 200, 40), 0, False); f([(38, -303), (74, -302), (70, -254), (40, -252)], INK, 0, False)
        ln([(-110, -306), (0, -304), (110, -304)], tp=False); [ln([(u, -355), (u * .96, -254)], tp=False) for u in (-70, -31, 5, 38, 74)]; [ln([(sg * 128, -350), (sg * 142, -310), (sg * 126, -266)]) for sg in (-1, 1)]; ln([(-18, -500), (-8, -478), (-22, -462)]); ln([(16, -502), (8, -480), (20, -464)])
    if mark:                                                     # hằn dấu dép
        for u in range(-3, 4):
            for v in range(-4, 5): (lambda a, b: (a / 62) ** 2 + (b / 104) ** 2 < 1 and s.o(*P(34 + a * .97 - b * .22, -392 + a * .22 + b * .97), 7 * k, 6 * k, (242, 128, 130), 0))(u * 24 + (v % 2) * 12, v * 25)
    arm((-140, -290), L, -1)
    if hold == 'tra':                                            # bịch trà đá, ống hút tới miệng
        c = lambda l, col, w=lw, soft=True: f([(R[0] + u, R[1] + v) for u, v in l], col, w, soft); c([(-24, 30), (-60, 70), (-70, 130), (-50, 176), (10, 190), (62, 172), (74, 120), (58, 66), (22, 30)], (238, 246, 248)); c([(-66, 104), (-68, 136), (-50, 174), (10, 188), (60, 170), (72, 122), (66, 98), (0, 108)], TEA, lw * .8); [c([(u, v), (u + 24, v - 4), (u + 28, v + 20), (u + 4, v + 24)], (250, 226, 186), lw * .8, False) for u, v in ((-44, 118), (0, 110), (-10, 146), (34, 128))]; s.l([P(R[0] + 8, R[1] + 150), P(R[0] - 14, R[1] - 6), P(4, -326)], lw * 2.6, (224, 52, 27), True, False, .4)
    if hold == 'dep': s.wk = .45; slipper(s, *P(R[0] + 34, R[1] - 150), .78 * k / .8 * .9, 12 + 20 * lean); s.wk = 1.
    arm((142, -290), R, 1)
@cache
def bg_room(b):                                                  # ghế to bị cắt mép, nền ít màu
    k = Ink(500 + b, WALL); k.f([(-160, 1500), (1240, 1440), (1240, 2090), (-160, 2090)], WOOD, 0); k.f([(-160, 1840), (300, 1820), (700, 1740), (1240, 1700), (1240, 2090), (-160, 2090)], WOOD2, 0, True); k.l([(-160, 1500), (1240, 1440)], 13, soft=False); [k.l([(-160, y), (1240, y - 90)], 6, soft=False) for y in (1690, 1880)]
    k.f([(560, 130), (900, 116), (910, 470), (566, 482)], WALL2, 15); k.l([(600, 440), (690, 300), (740, 370), (800, 250), (880, 430)], 8, soft=False); k.o(660, 220, 34, 34, WALL, 8); [k.l(q, 6, taper=True) for q in ([(940, 640), (970, 610)], [(966, 652), (1000, 616)], [(60, 200), (96, 260), (74, 330)], [(96, 260), (140, 276)])]
    k.f([(-168, 640), (100, 612), (420, 610), (640, 660), (726, 800), (740, 1300), (-168, 1330)], SOFA2, 21, True); k.f([(-168, 1130), (300, 1112), (760, 1120), (768, 1300), (-168, 1310)], SOFA, 17); k.f([(-168, 1300), (770, 1284), (774, 1500), (-168, 1530)], SOFA2, 20); k.f([(700, 1000), (724, 900), (800, 860), (900, 884), (936, 980), (930, 1560), (712, 1580)], SOFA, 21, True); k.l([(850, 1010), (800, 1020), (780, 970), (816, 926), (872, 936), (888, 990)], 11); k.f([(730, 1574), (800, 1570), (790, 1640), (744, 1642)], WOOD2, 13); k.l([(280, 1390), (330, 1362)], 9, taper=True); k.l([(320, 1410), (352, 1396)], 7, taper=True); k.l([(560, 760), (600, 736)], 9, taper=True); return k.a
def fan(s, f):                                                   # quạt cắt ở mép phải
    s.l([(1062, 1080), (1058, 1900)], 40); s.l([(1062, 1080), (1058, 1900)], 20, (206, 202, 190)); s.o(1064, 960, 190, 194, (176, 170, 156), 19)
    for a in f * .9 + np.array((0, 2.094, 4.189)): s.f([(1064 + r * np.cos(a + o), 960 + r * np.sin(a + o)) for r, o in ((20, -.6), (120, -.5), (155, 0), (120, .5), (22, .6))], SOFA, 9, True)
    [s.l([(1064 + 34 * np.cos(a), 960 + 34 * np.sin(a)), (1064 + 186 * np.cos(a + .1), 960 + 186 * np.sin(a + .1))], 5) for a in np.linspace(0, 6.283, 13)[:-1]]; s.o(1064, 960, 34, 34, (176, 76, 62), 12)
wind = lambda f: -1.2 - .5 * np.sin(f * .55) - .25 * np.sin(f * 1.3); blink = lambda f, *t: max([0.] + [1 - abs(f - a) / 3.5 for a in t])
def fly(f):  return 1130 - 9.2 * f + 60 * np.sin(f / 5), 560 + 90 * np.sin(f / 7) + 26 * np.sin(f / 2.3)
def sc_ngoi(f):
    s = Pen(boil(f), bg_room(boil(f))); fan(s, f); mx, my = fly(max(0, f - 34)); seen = f > 52; suck = .5 + .5 * np.sin(f * .7); look = (mx, my) if seen else (390, 1130)
    guy(s, 330, 1290, .62, look, lid=max(.5 * (1 - ez(f, 50, 55)), blink(f, 20, 53)), brow=.7 * ez(f, 52, 58), mouth='hut', puff=suck, L=(-226, -140 + 5 * np.sin(f / 6)), R=(150, -262), hold='tra', wind=wind(f), sq=.012 * np.sin(f / 6), lean=-.02 + .03 * ez(f, 52, 60))
    if f > 34: mosquito(s, mx, my, .62, f, 12 * np.sin(f / 4))
    z = 1.02 + .0012 * f; return camera(s.a, 548 - .25 * f, 985, z, -1.6)
@cache
def bg_near(b): k = Ink(520 + b, WALL); k.f([(-168, 760), (300, 700), (900, 712), (1250, 800), (1250, 2090), (-168, 2090)], SOFA2, 24, True); k.l([(640, 706), (650, 2090)], 17); k.l([(900, 960), (970, 920)], 11, taper=True); return k.a
def orbit(f):                                                    # bay vòng quanh đầu rồi đáp lên mũi
    a = f / 8.; u = ez(f, 46, 62); return (540 + (420 - 2 * f) * np.cos(a)) * (1 - u) + 541 * u, (760 + 250 * np.sin(a * 1.6)) * (1 - u) + 888 * u + 5 * np.sin(f * 1.3) * (1 - u)
KM, YM = 1.55, 1540
def sc_mat(f):
    s = Pen(boil(f), bg_near(boil(f))); mx, my = orbit(f); on = f >= 62; g = f - 62; lean = .00022 * (mx - 540) * (not on)
    guy(s, 540, YM, KM, (mx, my) if not on else (541, 900), lid=max(blink(f, 8), blink(f, 74, 81) if on else 0), brow=.5 + .7 * ez(f, 60, 66), mouth='hut' if f < 40 else 'o' if on and g < 14 else 'ngang', puff=.5 + .5 * np.sin(f * .7), L=(-250, -110), R=(160, -240 + 60 * ez(f, 38, 50)), hold='tra' if f < 42 else None, wind=wind(f), lean=lean, sq=.03 * np.exp(-max(0, g) * .2) * on, lw=5)
    mosquito(s, mx, my - 34 * on, .95, f if not on else 0, 14 * np.sin(f / 4) * (not on)); return camera(s.a, 540 + .03 * (mx - 540), 900, 1.0 + .16 * ez(f, 60, 90), 1.2 * np.sin(f / 23))
def sc_mui(f):                                                   # sát mũi: mắt lé, muỗi chùi chân
    s = Pen(boil(f), bg_near(boil(f))); m = ez(f, 30, 40); sh = 7 * m * np.sin(f * 2.2); guy(s, 540 + sh, 2260, 3.1, (545, 1085), lid=.12 + .38 * ez(f, 16, 30) + blink(f, 7), brow=.8 * (1 - ez(f, 14, 26)), mad=.55 * ez(f, 14, 28) if f < 34 else 1., mouth='ngang', L=(-250, -60), R=(250, -60), wind=wind(f), lw=6); y = 1010 + 60 * ez(f, 9, 13) * (1 - ez(f, 18, 22)) * .35
    mosquito(s, 541 + sh, y, 2., f if 24 < f < 30 else 0, 5 * np.sin(f / 5)); fr = camera(s.a, 540, 920, 1.0 + .1 * ez(f, 0, 40), -2 + 4 * m); return fr
@cache
def bg_floor(b): k = Ink(540 + b, WOOD); [k.l([(-160, y), (1240, y - 60)], 9, soft=False) for y in range(-60, 2200, 330)]; [k.l([(x, y), (x + 10, y + 320)], 8, soft=False) for x, y in ((250, 262), (820, 560), (140, 905), (930, 1230))]; k.f([(-168, -168), (1250, -168), (1250, 210), (-168, 330)], SOFA2, 24); k.shade([(380, 760), (690, 700), (800, 1040), (700, 1330), (420, 1300)], .75); return k.a
def reach_arm(s, tip, base, w, lw):
    a, b = np.array(tip, float), np.array(base, float); e = (a - b) / np.hypot(*(a - b)); n = np.array([-e[1], e[0]]); s.f([b + n * w * 1.1, (a + b) / 2 + n * w * .95, a - e * w * .8 + n * w, a - e * w * .1 + n * w * .6, a, a - e * w * .1 - n * w * .6, a - e * w * .8 - n * w, (a + b) / 2 - n * w * .95, b - n * w * 1.1], WHITE, lw, True, .6); [s.l([a - e * w * .12 + n * w * t, a - e * w * .55 + n * w * t], lw, taper=True) for t in (-.35, 0, .35)]
def sc_dep(f):
    s = Pen(boil(f), bg_floor(boil(f))); G = 22; u = ez(f, 3, 14); tap = 24 * abs(np.sin((f - 12) * .7)) * (12 < f < G); up = ez(f, G + 4, G + 14); s.wk = .5; slipper(s, 560 + 500 * up, 1000 - 900 * up, 1.5 + .5 * up, 20 - 40 * up); s.wk = 1.
    reach_arm(s, (600 + 500 * up + 40 * (1 - u), 1180 - 900 * up + 900 * (1 - u) - tap), (1080 + 300 * up, 2240 - 300 * up), 120, 6); return camera(s.a, 540, 960, 1.04, 5)
@cache
def bg_up(b): k = Ink(560 + b, WALL); k.f([(-168, -168), (1250, -168), (1000, 120), (90, 140)], WALL2, 15); k.f([(-168, 1500), (300, 1420), (800, 1424), (1250, 1510), (1250, 2090), (-168, 2090)], SOFA, 24, True); k.l([(540, 1424), (536, 2090)], 17); return k.a
def sc_vung(f):
    H0 = 33; s = Pen(boil(f), bg_up(boil(f))); u = spring(f, 0, .5, .2); hit = ez(f, H0 - 4, H0); sh = 7 * np.sin(f * 2.3) * (1 - hit); wind_up = ez(f, 18, H0 - 5); R = np.array((262, -560)) + np.array((24, -60)) * wind_up; R = R * (1 - hit) + np.array((70, -330)) * hit
    guy(s, 520 + sh, 1500 - 26 * u, 1.18, mad=1., mouth='nghien', L=(-330, -440 + 14 * np.sin(f)), R=tuple(R), hold='dep', wind=.4 * np.sin(f), lean=.05 * wind_up - .12 * hit, sq=.1 * np.exp(-f * .25) * np.cos(f * .7) - .05 * wind_up + .1 * hit, stand=True, lw=5); mosquito(s, 535 + sh, 1500 - 1.18 * 440 + 24 * 0 - 0, .75, 0) if hit < .5 else 0
    fr = camera(s.a, 540, 880, 1.0 + .1 * ez(f, 10, H0), -5 + 9 * hit)
    if f >= H0:
        g = f - H0; r = np.random.default_rng(4); fr = fr.copy()
        for a in np.linspace(0, 6.283, 17)[:-1] + .1: q = (560 + 34 * g) * r.uniform(.85, 1.2); p = lambda R_, o: (int(540 + R_ * np.cos(a + o)), int(900 + 1.35 * R_ * np.sin(a + o))); t = np.array([p(q, 0), p(1500, .05), p(1500, -.05)]); cv2.fillPoly(fr, [t], WHITE, cv2.LINE_AA); cv2.polylines(fr, [t], True, INK, 9, cv2.LINE_AA)
        fr = say(fr, 'BỐP!', 560, 420, .7 + .3 * spring(f, H0, .7, .2), -8, 230, bg=(250, 214, 80)); fr = fr + (255 - fr) * (.75 if g == 0 else 0)
        fr = cv2.warpAffine(fr.astype(np.float32), np.float32([[1, 0, 26 * np.sin(g * 2.4) * np.exp(-g * .2)], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    return fr
def sc_do(f):                                                    # đơ người, muỗi vẫn sống nhăn
    s = Pen(boil(f), bg_near(boil(f))); u = ez(f, 18, 40); mx, my = 1200 - 640 * u + 60 * np.sin(f / 5) * (1 - u), 420 + 60 * np.sin(f / 4) * (1 - u) + 30 * u; seen = f > 30; fall = max(0, f - 6)
    guy(s, 540, YM, KM, (mx, my) if seen else (420, 1010), lid=max(.35 * (1 - ez(f, 28, 32)), blink(f, 12, 46, 52)), brow=-.1 + .6 * ez(f, 30, 36), mouth='meo', L=(-250, -110), R=(262, -110), wind=wind(f) * .4, mark=True, sq=.12 * np.exp(-f * .16) * np.cos(f * .6), lw=5, lean=.02 * np.sin(f / 9)); t = f - 5
    if 0 <= t < 26: s.f([(590 + 5 * t + a, 1050 - 16 * t + 1.7 * t * t + b) for a, b in ((-17, -20), (17, -20), (15, 22), (-14, 22))], WHITE, 5, False)
    mosquito(s, mx, my, .95, f, 12 * np.sin(f / 4) * (1 - u)); return camera(s.a, 540, 900, 1.1 - .0008 * f, 2)
def sc_may(f):                                                   # muỗi bay thẳng vô ống kính
    s = Pen(boil(f), bg_near(boil(f))); u = (f / 24.) ** 3; z = .95 + 26 * u; guy(s, 540, YM, KM, (560, 460 + 500 * min(1, u * 3)), brow=.9, mouth='o' if f > 8 else 'meo', L=(-250, -110), R=(250, -110), wind=wind(f) * .4, mark=True, lw=5)
    mosquito(s, 560 + 26 * np.sin(f / 2.) * (1 - min(1, u)), 450 + 430 * min(1, u * 1.6), z, f, 10 * np.sin(f / 3)); fr = camera(s.a, 540, 900, 1.05, 2); k = ez(f, 21, 25); return fr * (1 - k) + np.array((40, 34, 42)) * k
# (khung bắt đầu, cảnh, khung bắt đầu trong cảnh, tốc độ); sc_ngoi, sc_dep, sc_may để dành cho bản dài
CUT = ((0, sc_mat, 46, 1.), (33, sc_mui, 22, 1.), (47, sc_vung, 15, 1.), (71, sc_do, 22, 1.25))
def frame(F): a, sc, f0, v = [c for c in CUT if F >= c[0]][-1]; return sc(f0 + int((F - a) * v)).astype(np.float32).clip(0, 255).astype('uint8')
if __name__ == '__main__': pov.frame, pov.TOTAL = frame, TOTAL; pov.main(sys.argv[1:])

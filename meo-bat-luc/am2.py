"""Nhạc và tiếng động cho phim2.py, không giọng nói. python3 am2.py -> tmp/am2.wav"""
from tieng import *
import tieng
from phim2 import END, RUN, GRAB, BL, BH
tieng.start(END)
def boing(n=57, s=.5, up=9): x = t(s); return np.sin(2 * np.pi * np.cumsum(hz(n + up * np.exp(-x * 6) * np.sin(2 * np.pi * 11 * x) + up * x / s * .5)) / SR) * np.exp(-x * 6)
def tuba(n, s=.22): x = t(s); w = 2 * np.pi * hz(n) * x; return np.tanh(2.2 * (np.sin(w) + .4 * np.sin(2 * w))) * np.exp(-x * 7) * np.minimum(1, x * 70) * np.minimum(1, (s - x) * 40)
def wah(n, s, dn=1.): x = t(s); q = 2 * np.pi * np.cumsum(hz(n - dn * x / s + .25 * np.sin(2 * np.pi * 6 * x) * np.minimum(1, x * 3))) / SR; b = .5 + .5 * np.sin(2 * np.pi * 3.2 * x - 1.2); return sum(np.sin(k * q) / k ** (2.2 - 1.2 * b) for k in range(1, 9)) * np.minimum(1, x * 25) * np.minimum(1, (s - x) * 9)
def rip(s): x = t(s); return noise(s, 900, 9000) * (.35 + .65 * (np.sin(2 * np.pi * (38 + 60 * x) * x) > .1)) * np.minimum(1, x * 30) * np.minimum(1, (s - x) * 12)
def thud(): x = t(.4); return np.sin(2 * np.pi * (58 * x + 5 * (1 - np.exp(-x * 30)))) * np.exp(-x * 11) + .35 * noise(.4, 80, 1400) * np.exp(-x * 26)
def scrape(s): x = t(s); return noise(s, 300, 1700) * (.6 + .4 * np.sin(2 * np.pi * 31 * x)) * np.sin(np.pi * x / s)
# ---- mở đầu: tuba lạch bạch + nhạc lofi vui
ch = [(41, 57, 60, 64), (43, 59, 62, 65), (40, 55, 59, 62), (45, 60, 64, 67)]
for b in range(4):
    f = b * 60 + 4; c = ch[b]
    for q, n in ((0, c[0]), (15, c[0] + 7), (30, c[0]), (45, c[0] + 7)): put(f + q, tuba(n), .17)
    for q in (7.5, 22.5, 37.5, 52.5): [put(f + q, ep(n, .5), .07, -.3 + .3 * k, .3) for k, n in enumerate(c[1:])]
    for q, x, v in ((0, kick(), .45), (30, kick(), .4), (15, rim(), .14), (45, rim(), .16)): put(f + q, x, v)
    for q in range(8): put(f + q * 7.5, hat(), .04, .2)
for f, n in ((34, 76), (41, 79), (49, 77), (57, 74), (64, 76), (79, 72), (94, 74), (101, 77), (109, 76)): put(f, mar(n), .12, .2, .5)
# đấu mắt: im phăng phắc, sáo gió, tim đập, vắt mì lăn
x = t(4.3); put(268, (np.sin(2 * np.pi * 55 * x) + .5 * np.sin(2 * np.pi * 82.4 * x)) * np.minimum(1, x * 2) * np.minimum(1, (4.3 - x) * 3), .12); put(270, swish(4., 300, 1300), .07)
for f, n, s in ((274, 81, .2), (279, 86, .2), (284, 81, .2), (289, 86, .2), (294, 81, .9), (316, 77, .4), (326, 79, .4), (336, 74, 1.1)): put(f, whis(n, s), .10, -.1, .8)
for f in (300, 308, 318, 327, 335, 342, 348, 353, 358, 363, 367): put(f, kick(), .5)
for f, n in ((304, 38), (311, 41)): put(f, wood(n), .5); put(f, swish(.3), .14)
for i in range(5): put(315 + i * 10, boing(64 + i, .25, 4), .045, -.8 + .4 * i)
# ---- khuân nhà: nhạc xiếc càng lúc càng nhanh
f = 470.; i = 0; bs = (41, 48, 43, 50, 45, 52, 43, 50); ml = (77, 76, 77, 81, 79, 77, 76, 74, 76, 74, 76, 79, 77, 76, 74, 72)
while f < 672:
    st = 5.2 - 2.0 * (f - 470) / 202; k = i // 16
    if i % 2 == 0: put(f, tuba(bs[(i // 4) % 8] + (7 if i % 4 else 0) + k), .2); put(f, kick(), .3)
    else: [put(f, ep(n + k, .2), .07) for n in (60, 64, 67)]; put(f, rim(), .10)
    put(f, mar(ml[i % 16] + k), .15, .15, .3); put(f, hat(), .04, .2); f += st; i += 1
# ---- hết sạch: kèn thở dài
for f, n, s in ((692, 65, .42), (703, 64, .42), (714, 63, .42), (725, 62, 1.5)): put(f, wah(n, s, .3 if s < 1 else 1.2), .055, -.1, .7); put(f, tuba(n - 24, .4), .12)
for f, n in ((872, 65), (881, 64), (890, 57)): put(f, ep(n, 1.2), .13, 0, .7); put(f, tuba(n - 24, .35), .15)
put(902, wood(36), .4)
# ---- "lời thoại" bằng mắt: mèo mộc cầm, con đội nón gỗ trầm
for f, n in ((50, 76), (70, 72), (92, 79), (142, 72), (148, 79), (246, 72), (254, 81), (276, 79), (296, 72), (302, 79), (336, 74), (344, 79), (692, 72), (708, 71), (722, 64), (782, 74), (806, 76), (818, 79), (826, 69), (838, 71), (870, 64)): put(f, mar(n), .24, -.25, .35); put(f + 1.3, mar(n + (3 if n > 76 else -2)), .13, -.25, .35)
for f, n in ((124, 48), (146, 53), (202, 48), (212, 53), (228, 47), (234, 53), (278, 48), (286, 53), (312, 50), (344, 46), (802, 50), (830, 46)): put(f, wood(n), .5, .3, .3); put(f + 2, wood(n - 3), .3, .3, .3)
for f in BL: put(f, mar(88, .12), .06, -.2)
for f in BH: put(f, wood(60), .13, .3)
# ---- tiếng động
put(86, scrape(1.0), .13, .5); put(112, boing(50), .16, .2); put(150, swish(.35), .10); put(238, boing(69, .4, 12), .12); put(440, boing(72, .5, 14), .15)
for a, b, p, q in (RUN[2], RUN[3], RUN[10], RUN[11]): [put(f, step(), .4, np.clip((p + (q - p) * (f - a) / (b - a) - 540) / 700, -.9, .9), .1) for f in range(a, b, 6)]
for a, b, p, q in RUN[4:10]:
    put(a, swish((b - a) / 24, 300, 4000), .12, 0, .1); [put(f, step(), .42, np.clip((p + (q - p) * (f - a) / (b - a) - 540) / 700, -.9, .9), .05) for f in range(a, b, 3)]
put(GRAB['bowl'] - 1, swish(.35, 600, 5000), .12, -.4); put(GRAB['bowl'] + 7, clink(), .10, -.4, .4)
for n, v in (('fan', .3), ('sofa', .6), ('window', .5), ('frame', .35), ('stool', .35)): put(GRAB[n], thud(), v); put(GRAB[n], boing(52, .35, 6), .07)
put(GRAB['window'] + 1, clink(), .06); put(GRAB['cactus'], boing(76, .3, 8), .09); put(GRAB['gecko'], boing(82, .35, 12), .09); put(GRAB['bulb'], clink(), .06)
put(634, rip(1.65), .13, 0, .1); put(674, thud(), .5)
x = t(1.25); put(748, noise(1.25, 250, 2300) * np.minimum(1, x * 7) * np.exp(-x * 2.4), .16, 0, .3); put(750, whis(64, .8, -60), .025, 0, .5)
put(806, swish(.55, 500, 4000), .12); put(820, clink(), .16, -.1, .5); put(820, thud(), .45); put(822, boing(60, .6, 7), .12)
tieng.finish('tmp/am2.wav')

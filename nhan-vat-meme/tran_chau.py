"""Clip 8 giây "Trân châu": mèo buồn bị chó Mày Cong hút ké trân châu. Không thoại. python3 tran_chau.py | python3 tran_chau.py thu.png 0 40 ..."""
import sys, os, wave, subprocess, functools, tempfile
from multiprocessing import Pool
import cv2, numpy as np
from PIL import Image
import meo_gao, cho_may
from cho_net_heo import anh
from canh_net import Canh
from lop import dat, tron, W, H, SR, VANG, DO, NGOC, TRA, KEM, TROI, DAT
TOTAL, S1, S2, S3, S4, S5, S6 = 240, 36, 84, 114, 147, 192, 210; TS = (232, 196, 148); DEN = (38, 30, 28); TW, TH = 1700, 2500      # TW, TH: khổ quán (máy quay lia trong đó)
nho = functools.lru_cache(None)
@nho
def meo(**k): return anh(meo_gao.ve(**k))[:, ::-1]                                # lật cho mèo quay về phía chó
@nho
def cho(**k): return anh(cho_may.ve(**{'le': 0, **k}))
OA = [(716, 1500), (690, 1380), (650, 1290), (606, 1240)]; OB = [(752, 1500), (774, 1300), (840, 1180), (960, 1140), (1090, 1180), (1180, 1240), (1234, 1276)]; OB2 = [(752, 1500), (776, 1330), (840, 1230), (930, 1250), (985, 1360), (1010, 1480)]      # OB2: chó nhả ống
def ong(s, p, w, mau):                                                            # ống hút: hai mép song song
    q = np.array(p, float); t = np.linspace(0, len(q) - 1, 40); i = np.arange(len(q)); c = np.array([np.interp(t, i, q[:, 0]), np.interp(t, i, q[:, 1])]).T; c[2:-2] = sum(c[2 + d:len(c) - 2 + d] for d in range(-2, 3)) / 5; d = np.gradient(c, axis=0); d = np.stack([-d[:, 1], d[:, 0]], 1) / np.hypot(*d.T)[:, None] * w; s.h([tuple(v) for v in np.vstack([c + d, (c - d)[::-1]])[::3]], 3.8, .8, mau=mau)
def quan(s):
    s.to([(-40, -40), (1740, -40), (1740, 2540), (-40, 2540)], NGOC); [s.l([(a, b), (a + 90, b - 5)], 2.6) for a, b in ((60, 760), (100, 830), (840, 760), (880, 1000), (1560, 900), (1500, 960), (70, 1180), (1580, 1260), (820, 1060))]
    for i in range(9): a = -20 + i * 200; s.h([(a, -20), (a + 200, -20), (a + 200, 250), (a + 160, 292), (a + 100, 306), (a + 40, 292), (a, 250)], 4.4, mau=(DO, KEM)[i % 2])
    s.h([(216, 380), (800, 364), (806, 660), (222, 676)], 5, mau=KEM); s.chu("TRA` SU+=A", 512, 418, 74, 8); s.n([(260, 540), (500, 532), (766, 536)], 3); s.chu("THE^M TRA^N CHA^U", 510, 572, 40, 4.6)
    s.h([(1010, 372), (1370, 362), (1378, 668), (1016, 676)], 4.6, mau=VANG); s.chu("TRUY NA=", 1194, 414, 58, 7); s.den([(1080, 580), (1100, 542), (1136, 530), (1166, 548), (1170, 562), (1136, 550), (1108, 562), (1092, 588)], 1., .8); s.den([(1310, 580), (1290, 542), (1254, 530), (1224, 548), (1220, 562), (1254, 550), (1282, 562), (1298, 588)], 1., .8); s.chu("TRO^_M TRA^N CHA^U", 1196, 624, 26, 3.2)      # truy nã đúng cặp lông mày
def ban(s):
    s.h([(-40, 1510), (860, 1500), (1740, 1512), (1740, 1610), (-40, 1604)], 4.8, mau=VANG); s.h([(-40, 1604), (860, 1610), (1740, 1610), (1740, 2540), (-40, 2540)], 4.6, mau=DO); s.n([(-20, 1660), (860, 1668), (1720, 1664)], 3.4); [s.n([(x, 1670), (x + 6, 2100), (x - 4, 2520)], 3) for x in range(120, 1700, 230)]; s.gach([(-10, 1672), (1710, 1674), (1710, 1720), (900, 1740), (-10, 1716)], 2., 20, 2.8)
def ly(n):
    def f(s):
        s.h([(640, 1330), (838, 1326), (812, 1584), (668, 1588)], 4.8, mau=(250, 246, 236)); s.to([(652, 1392), (828, 1388), (810, 1580), (670, 1584)], TS); s.n([(652, 1392), (740, 1398), (828, 1388)], 3); [s.n(p, 4.8) for p in ([(640, 1330), (668, 1588)], [(668, 1588), (812, 1584)], [(812, 1584), (838, 1326)])]
        for x, y in ((700, 1556), (744, 1560), (786, 1554))[:n]: s.den(tron(x, y, 18, 12), 1., .8)
        s.h([(626, 1310), (852, 1304), (856, 1338), (630, 1344)], 4.6, mau=KEM)
    return f
@nho
def lop(t):
    s = Canh(21, TW, TH); s.m[:] = 255 * (t == 'quan'); {'quan': quan, 'ban': ban, 'ly3': ly(3), 'ly0': ly(0), 'oa': lambda s: ong(s, OA, 11, DO), 'oa2': lambda s: ong(s, [(716, 1500), (700, 1330), (690, 1210)], 11, DO), 'ob': lambda s: ong(s, OB, 15, TROI), 'ob2': lambda s: ong(s, OB2, 15, TROI)}[t](s); return s.rgba()
@nho
def vien(r):                                                                      # một viên trân châu
    a = np.zeros((2 * r + 8, 2 * r + 8, 4), 'uint8'); c = r + 4; cv2.circle(a, (c, c), r, (*DEN, 255), -1, cv2.LINE_AA); cv2.ellipse(a, (c - r // 3, c - r // 3), (max(2, r // 4), max(2, r // 7)), -35, 0, 360, (255, 255, 255, 255), -1, cv2.LINE_AA); return a
def quay(z, m, c, n=0, oa='oa2', hat=(), rung=0, ob=1):                            # dựng quán: nền, mèo, chó, bàn, ly, ống
    im = dat(np.zeros((H, W, 3), np.float32), lop('quan'), 0, 0, 1, z); im = dat(im, meo(**m), 500 - 598.8 + rung, 696, .6, z); im = dat(im, cho(**c), 600, 692, .62, z)
    for t in ('ban', 'ly' + str(n), oa) + (('', 'ob', 'ob2')[ob],): im = dat(im, lop(t), 0, 0, 1, z)
    q = np.array(OB, float)
    for u in hat:
        if 0 <= u <= 1: t = 1.2 + u * 4.6; x, y = (np.interp(t, range(7), q[:, i]) for i in (0, 1)); im = dat(im, vien(12), x - 16, y - 16, 1, z)
    return im
em = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))
C0 = dict(nhin=(.4, -.6), mo=(.7, .8), to=.7)                                      # chó giả bộ ngó trời
def canh1(f):                                                                     # mèo hút, nhìn xuống ly
    g = f // 3; a = [dict(nhin=(.2, 0))] * 3 + [dict(mo=(.05, .05), may=.4)] + [dict(nhin=(.2, 0))] * 3 + [dict(nhin=(-.8, 1.), mo=(.8, .8), may=.3)] * 5; return quay((1.28 + .1 * f / S1, 520, 1120), a[g], C0, 3, 'oa', rung=(0, 3)[g % 2])
def nhin_ly(s):                                                                   # góc mèo: ngó thẳng xuống miệng ly
    s.to([(-40, -40), (1120, -40), (1120, 1960), (-40, 1960)], VANG); [s.n([(x, -20), (x + 14, 900), (x - 6, 1940)], 2.8) for x in (90, 420, 800)]
    s.h([(80, 150), (500, 120), (524, 440), (300, 452), (102, 466)], 4.4, mau=(255, 255, 250)); s.chu("HO'A ĐO+N", 298, 176, 44, 5); s.n([(120, 260), (300, 250), (486, 240)], 3); s.chu("TRA^N CHA^U X3", 304, 296, 38, 4.6); s.chu("30K", 312, 372, 50, 6)
    s.h(tron(540, 980, 424, 30), 6, 2.4, True, KEM); s.h(tron(540, 980, 372, 28), 5, 2.4, True, TS); s.n([(300, 900), (380, 790), (520, 730), (680, 760)], 3); s.n([(420, 1200), (560, 1240), (700, 1190), (780, 1090)], 3)
    for x, y, r in ((400, 1090, .3), (680, 860, -.4)): c, d = 58 * np.cos(r), 58 * np.sin(r); s.h([(x - c + d, y - d - c), (x + c + d, y + d - c), (x + c - d, y + d + c), (x - c - d, y - d + c)], 3.6, mau=(244, 240, 228))
def tay(s):
    for g in (-1, 1): q = lambda p: [(540 + g * u, v) for u, v in p]; s.h(q([(560, 1960), (250, 1960), (300, 1700), (350, 1420), (330, 1300), (362, 1236), (420, 1250), (470, 1330), (560, 1480)]), 6, 2.2, True); [s.n(q(p), 4) for p in ([(346, 1330), (384, 1318)], [(356, 1390), (398, 1376)])]
@nho
def lop2(t):
    s = Canh(22, W, 2300); s.m[:] = 255 * (t == 'nen'); {'nen': nhin_ly, 'tay': tay, 'a': lambda s: ong(s, [(390, 2280), (440, 1600), (500, 1080)], 30, DO), 'b': lambda s: ong(s, [(1130, 640), (900, 760), (700, 900)], 34, TROI)}[t](s); return s.rgba()
HAT = ((600, 1080, 6), (450, 930, 18), (640, 960, 30))                            # chỗ nằm, khung bị hút
def canh2(f):
    g = f // 3 * 3; z = (1.03 + .06 * f / 48, 540, 960); im = dat(np.zeros((H, W, 3), np.float32), lop2('nen'), 0, 0, 1, z); b = np.array([90., 40.]); a = np.array([-60., 90.])
    for i, (x, y, t) in enumerate(HAT):
        toi = np.array([x - 690, y - 895.]); u = em((g - t + 6) / 6) if g < t + 6 else 0
        if g < t + 6 and g >= t - 6: b = b * (1 - u) + toi * u
        elif g >= t + 6: b = toi * (1 - em((g - t - 6) / 6))
        v = em((g - t - 3) / 6)
        if g >= t - 3: a = a * (1 - v) + np.array([x - 500, y - 1090.]) * v                                                                                    # ống mèo luôn tới trễ
        if g < t + 3: im = dat(im, vien(44), x - 48 + (0, 3, -2)[g // 3 % 3], y - 48, 1 - .35 * em((g - t) / 3), z)
    if g >= 42: a = a + [(0, 26, -20)[g // 3 % 3], 0]
    im = dat(im, lop2('a'), a[0], a[1], 1, z); im = dat(im, lop2('b'), b[0], b[1], 1, z); return dat(im, lop2('tay'), 0, (0, 5)[f // 6 % 2], 1, z)
def canh3(f):                                                                     # cận mặt: ngỡ ngàng, mếu, liếc theo ống hút
    g = f // 3; a = [dict(meu=2, mo=(1.12, 1.12), may=1.2)] * 3 + [dict(mo=(.05, .05), may=.8)] + [dict(meu=1, may=1.)] * 3 + [dict(nhin=(-1.4, .4), meu=1, may=.8, mo=(.85, .85))] * 3; return quay((1.55 + .35 * em(f / 24), 520, 1050), a[g], C0, rung=(0, 4)[g % 2 if 4 <= g < 7 else 0])
def canh4(f):                                                                     # lia theo ống hút qua thủ phạm
    u = em((f - 3) / 18); g = f // 3; c = C0 if g < 8 else dict(nhin=(.9, -.4), mo=(.8, .8), to=.62); return quay((1.5 - .12 * u, 560 + 600 * u, 1130 - 30 * u), dict(nhin=(-1.4, 0), may=.6), c, hat=[(f - 3 - d) / 20 for d in (0, 5, 10)])
def canh5(f):                                                                     # bị nhìn: liếc, nhướng mày, lông mày rớt thành ria
    g = f // 3; m = dict(nhin=(-1.4, 0), may=.6) if g != 9 else dict(mo=(.05, .05), may=.6)
    R = dict(nhin=(-.9, 0), to=.6, lac=.1); c = dict(nhin=(.9, -.4), mo=(.8, .8), to=.62) if g < 3 else dict(mo=(.05, .05)) if g == 3 else R if g < 6 else dict(**R, mo=(.8, 1.2), may=(-8, 36), xoay=(12, 0)) if g < 9 else dict(**R, mo=(1.3, 1.3), may=(-60, -40), xoay=(-20, 10), dx=(20, 0)) if g == 9 else dict(**R, mo=(1.3, 1.3), may=(-210, -190), xoay=(24, -20), dx=(50, -6)) if g == 10 else dict(nhin=(.1, 0), to=.62, lac=.1, mo=(1.1, 1.1) if g != 13 else (.05, .05), may=(-304, -304), dx=(74, -10))
    return quay((.86 + .3 * em((f - 14) / 16), 860 + 180 * em((f - 14) / 16), 1150 - 30 * em((f - 14) / 16)), m, c, ob=1 + (g > 9))
RIA = dict(may=(-304, -304), dx=(74, -10), to=.62, lac=.1)
def canh6(f): g = f // 3; a = [{}, {}, dict(mo=(.05, .05)), {}, dict(meu=1, may=1.), dict(meu=1, may=1.2)]; return quay((1.75 + .1 * f / 18, 515, 1050), a[g], dict(nhin=(.1, 0), **RIA), rung=(0, 5)[g % 2] if g > 3 else 0, ob=2)      # nín
def canh7(f):                                                                     # gào
    g = f // 3; r = max(0., 1 - f / 34); q = np.random.default_rng(g).uniform(-1, 1, 2) * 16 * r; c = dict(nhin=(-.9, 0), mo=(1.4, 1.4), **RIA) if g < 4 else dict(mo=(.05, .05), **RIA) if g == 4 else dict(nhin=(.1, 0), mo=(1., 1.), **RIA); return quay((.98 - .12 * em(f / 10), 840 + q[0], 1140 + q[1]), dict(ho=(.6, 1.1, 1., 1.12)[min(g, 1 + g % 3)], may=1.2, mo=(1., 1.) if g < 3 else (.05, .05)), c, rung=(0, 9, -7)[g % 3], ob=2)
def frame(F):
    for a, b, fn in ((0, S1, canh1), (S1, S2, canh2), (S2, S3, canh3), (S3, S4, canh4), (S4, S5, canh5), (S5, S6, canh6), (S6, TOTAL, canh7)):
        if F < b: return np.clip(fn(F - a), 0, 255).astype('uint8')
def tieng(ra):
    n = TOTAL * SR // 30; r = np.random.default_rng(5); T = lambda s: np.arange(int(s * SR)) / SR; mix = np.zeros((n, 2)); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    def put(F, y, v, pan=0.): i = int(F * SR / 30); y = y[:max(0, n - i)] * v; mix[i:i + len(y)] += np.stack([y * (1 - max(0, pan)), y * (1 + min(0, pan))], 1)
    def on(s, lo, hi): k = int(s * SR); F = np.fft.rfft(r.normal(size=k)); q = np.fft.rfftfreq(k, 1 / SR); F[(q < lo) | (q > hi)] = 0; y = np.fft.irfft(F, k); return y / abs(y).max()
    def ep(m, s): t = T(s); w = 2 * np.pi * hz(m) * t; return np.sin(w + 1.1 * np.exp(-t * 5) * np.sin(w)) * np.exp(-t * 1.9) * np.minimum(1, t * 120) * np.minimum(1, (s - t) * 14)
    def rot(s): t = T(s); return on(s, 250, 1600) * (.35 + .65 * (np.sin(2 * np.pi * (19 + 7 * np.sin(9 * t)) * t) > 0)) * np.minimum(1, t * 30) * np.minimum(1, (s - t) * 20)      # hút rột rột
    kick = lambda: np.sin(2 * np.pi * (48 * T(.26) + 9 * (1 - np.exp(-T(.26) * 34)))) * np.exp(-T(.26) * 13); snare = lambda: on(.16, 700, 4200) * np.exp(-T(.16) * 26); bell = lambda m: np.sin(2 * np.pi * hz(m) * T(.4)) * np.exp(-T(.4) * 10); bup = lambda f: np.sin(2 * np.pi * (f * T(.12) + 3200 * T(.12) ** 2)) * np.exp(-T(.12) * 24)
    for i, ch in enumerate(((65, 69, 72, 76), (64, 67, 71, 74), (62, 65, 69, 72), (60, 64, 67, 71), (58, 62, 65, 69))):                                 # lofi, tắt lúc mèo nín
        for m in ch: put(i * 40, ep(m, 1.3), .085, .2 * (m % 3 - 1))
        put(i * 40, ep(ch[0] - 24, 1.2), .22); put(i * 40, kick(), .45); put(i * 40 + 20, snare(), .16); put(i * 40 + 30, kick(), .25)
    mix[int((S4 + 30) * SR / 30):] = 0
    put(2, rot(.55), .13, -.2); put(20, rot(.3), .1, -.2)
    for i, (_, _, t) in enumerate(HAT): put(S1 + t - 4, rot(.2), .14, .4); put(S1 + t + 2, bup(300 + 90 * i), .4, .3); 
    put(S1 + 42, rot(.22), .12, -.3); put(S2, bell(64), .14); put(S2 + 3, bell(63), .14); put(S3 + 2, on(.5, 300, 2600) * np.sin(np.pi * T(.5) / .5) ** 2, .12, .2); [put(S3 + 20 + 5 * i, bup(420), .2, .4) for i in range(3)]; put(S3 + 8, rot(.7), .1, .4)
    for F, m in ((9, 72), (18, 79), (39, 72)): put(S4 + F, bell(m)[:int(.13 * SR)] * np.linspace(1, 0, int(.13 * SR)), .14, .3)
    t = T(.22); put(S4 + 27, np.sin(2 * np.pi * (1500 * t - 2600 * t * t)) * np.minimum(1, (.22 - t) * 30), .13, .3); put(S4 + 33, on(.06, 600, 3000) * np.exp(-T(.06) * 60), .4, .3); put(S4 + 33, kick(), .5)                          # lông mày trượt xuống, tạch
    put(S5 + 6, bell(60), .08); [put(S5 + 12 + 2 * i, np.sin(2 * np.pi * (520 + 40 * (i % 2)) * T(.07)) * np.sin(np.pi * T(.07) / .07), .05, -.2) for i in range(3)]
    s = .98; t = T(s); f = 560 + 260 * np.minimum(1, t / .14) - 330 * np.clip((t - .5) / .48, 0, 1) + 22 * np.sin(2 * np.pi * 7 * t) + 9 * np.cumsum(r.normal(size=len(t))) / 60; p = 2 * np.pi * np.cumsum(f) / SR; y = sum(np.sin(k * p) * (np.exp(-((k * f - 1150) / 420) ** 2) + .6 * np.exp(-((k * f - 2700) / 600) ** 2) + .25 / k) for k in range(1, 9)); put(S6, np.tanh(1.6 * y) * np.minimum(1, t * 40) * np.minimum(1, (s - t) * 7), .3, -.15); put(S6, kick(), .7)      # tiếng gào
    mix += (on(TOTAL / 30, 60, 500)[:n] * .012)[:, None]; y = (np.tanh(mix * 1.3) * .8 * 32767).astype('<i2')
    with wave.open(ra, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())
if __name__ == '__main__':
    cv2.setNumThreads(1)
    with Pool(4) as P:
        if sys.argv[1:]: L = [cv2.resize(q, (432, 768), interpolation=cv2.INTER_AREA) for q in P.map(frame, map(int, sys.argv[2:]), 1)]; L += [L[0] * 0] * (-len(L) % 5); Image.fromarray(np.vstack([np.hstack(L[i:i + 5]) for i in range(0, len(L), 5)])).save(sys.argv[1]); sys.exit()
        am = os.path.join(tempfile.mkdtemp(), 'am.wav'); tieng(am)
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i {am} -af loudnorm=I=-15:TP=-1.5 -ar 48000 -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -t 8 -movflags +faststart tran-chau.mp4'.split(), stdin=subprocess.PIPE); [p.stdin.write(q.tobytes()) for q in P.imap(frame, range(TOTAL), 6)]; p.stdin.close(); p.wait()

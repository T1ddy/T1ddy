"""Clip 8 giây "Lốp dự phòng": không thoại, diễn bằng mắt. python3 lop.py (xuất) | python3 lop.py thu.png 0 40 ..."""
import sys, os, wave, subprocess, functools, tempfile
from multiprocessing import Pool
import cv2, numpy as np
from PIL import Image
import meo_cam, cho_bam
from cho_net_heo import anh
from canh_net import Canh
W, H, TOTAL, SR = 1080, 1920, 240, 48000
VANG, DO, NGOC, TRA, KEM, TROI, DAT = (246, 196, 62), (222, 74, 52), (52, 158, 148), (214, 124, 40), (253, 240, 208), (206, 234, 226), (240, 214, 168)
S1, S2, S3, S4, S5 = 36, 78, 108, 147, TOTAL                     # khung kết thúc mỗi cảnh
nho = functools.lru_cache(None)
@nho
def meo(nhin=(.55, 0.), mo=1., may=0., tai=0., to=1.): return anh(meo_cam.ve(nhin, (mo, mo), may, tai, to))
@nho
def cho(nhin=(0, 0), mo=1.): return cho_bam.ve(nhin, mo)
def dat(im, a, x, y, k, z=(1., 540, 960), che=None):             # dán lớp RGBA: gốc (x, y), tỉ lệ k, rồi zoom máy z = (độ phóng, tâm x, tâm y)
    Z, cx, cy = z; M = np.float32([[k * Z, 0, (x - cx) * Z + 540], [0, k * Z, (y - cy) * Z + 960]]); I = cv2.INTER_AREA if k * Z < .7 else cv2.INTER_LINEAR; a = a.astype(np.float32); w = a[..., 3:] / 255.
    if k * Z < .7: f = k * Z; b = cv2.resize(np.dstack([a[..., :3] * w, w * 255]), None, fx=f, fy=f, interpolation=cv2.INTER_AREA); M[:, :2] /= f
    else: b = np.dstack([a[..., :3] * w, w * 255])
    b = cv2.warpAffine(b, M, (W, H), flags=cv2.INTER_LINEAR); w = b[..., 3:] / 255.
    if che is not None: q = cv2.warpAffine(che, np.float32([[Z, 0, 540 - cx * Z], [0, Z, 960 - cy * Z]]), (W, H))[..., None]; w = w * q; b = b * q
    return im * (1 - w) + b[..., :3]
def lop_ve(ve, seed, nen=False): s = Canh(seed); s.m[:] = 255 * nen; ve(s); return s.rgba()
def tron(x, y, r, n=22): return [(x + r * np.cos(t), y + r * np.sin(t)) for t in np.linspace(0, 6.283, n + 1)[:-1]]
# ---- cảnh 1: phòng trọ, mèo ngồi chán
CUA = (596, 300, 1000, 800)
def phong(s):
    s.to([(-40, -40), (1120, -40), (1120, 1500), (-40, 1500)], VANG); [s.l([(a, b), (a + 70, b - 6)], 2.2) for a, b in ((60, 700), (440, 180), (380, 240), (90, 940), (1000, 1010), (930, 1050))]
    x, y, u, v = CUA; s.h([(x - 26, y - 26), (u + 26, y - 20), (u + 22, v + 24), (x - 22, v + 28)], 4, mau=NGOC); s.h([(x, y), (u, y), (u, v), (x, v)], 3.4, mau=(44, 66, 104)); s.h(tron(690, 400, 40, 12), 3, 1.2, True, (255, 244, 180)); [s.l([(a, b), (a + 7, b + 1)], 4) for a, b in ((800, 360), (930, 420), (860, 330))]
    s.h([(70, 170), (420, 150), (430, 560), (80, 574)], 4, mau=KEM); s.chu("MU.C TIE^U".replace('.', '_'), 246, 200, 44, 4.4); s.chu('2026', 250, 280, 40, 4); s.chu("CO' BO^`", 246, 380, 46, 4.6); s.quet([(130, 400), (250, 404), (370, 398)], 20, 26, 2); s.chu("CO' BO^`", 246, 476, 46, 4.6)
def song(s): x, y, u, v = CUA; [s.h([(a, y), (a + 13, y), (a + 12, v), (a + 1, v)], 3, mau=NGOC) for a in (x + 56, x + 334)]
def ban(s):
    s.h([(-30, 1440), (400, 1420), (1110, 1436), (1110, 1960), (-30, 1960)], 4.6, mau=NGOC); s.n([(-20, 1500), (400, 1482), (1100, 1498)], 3.4); s.to([(-40, 1720), (1120, 1712), (1120, 1970), (-40, 1970)], (38, 122, 118)); s.n([(-20, 1716), (1100, 1708)], 4); s.gach([(-10, 1726), (1090, 1718), (1090, 1790), (500, 1816), (-10, 1780)], 2., 18, 2.6)
    s.h([(90, 1500), (300, 1496), (276, 1660), (120, 1664)], 4, mau=DO); s.h([(80, 1476), (310, 1470), (306, 1502), (86, 1506)], 4, mau=KEM); s.chu("MI`", 196, 1550, 56, 5.4); s.n([(230, 1474), (300, 1380), (330, 1310)], 4.4); s.n([(214, 1474), (276, 1376), (300, 1306)], 4.4)
def may(sang):
    def f(s): s.h([(640, 1530), (930, 1506), (990, 1640), (690, 1672)], 5, mau=(60, 62, 70)); s.h([(662, 1542), (918, 1520), (966, 1628), (706, 1654)], 3, mau=(255, 252, 214) if sang else (92, 98, 110)); sang and (s.chu("1", 816, 1560, 54, 7), s.h(tron(918, 1536, 26, 10), 3.4, 1, True, DO), [s.n(p, 5) for p in ([(610, 1500), (570, 1460)], [(1000, 1480), (1036, 1440)], [(780, 1486), (776, 1436)])])
    return f
@nho
def lop1(t): return lop_ve({'phong': phong, 'song': song, 'ban': ban, 'tat': may(0), 'sang': may(1)}[t], 6, t == 'phong')
def canh1(f):
    g = f // 3; z = (1.05 + .05 * f / S1, 548, 972); im = np.zeros((H, W, 3), np.float32); im = dat(im, lop1('phong'), 0, 0, 1, z)
    q = np.zeros((H, W), np.float32); q[CUA[1]:CUA[3], CUA[0]:CUA[2]] = 1; im = dat(im, cho((-1, .3), 0 if g == 7 else .8), 640, 372 - 6 * min(g, 6), .36, z, q); im = dat(im, lop1('song'), 0, 0, 1, z)     # chó bầm mắt rình ngoài cửa sổ
    a = [dict(nhin=(.1, -.9), mo=.9)] * 2 + [dict(mo=.03)] + [dict(nhin=(.1, -.9), mo=.9)] * 2 + [dict(nhin=(.5, .6), mo=.95)] + [dict(nhin=(.6, 1.3), mo=1.1, may=.3)] * 9
    im = dat(im, meo(**a[g]), -130, 690, .66, z); im = dat(im, lop1('ban'), 0, 0, 1, z); on = 12 <= f; return dat(im, lop1('sang' if on else 'tat'), (0, 7, -7)[g % 3] if 12 <= f < 27 else 0, 0, 1, z)
# ---- cảnh 2, 4: góc nhìn của mèo, cầm điện thoại
def dt(muc):                                                     # muc: 0 đang gõ, 1 tin đầu, 2 đang gõ tiếp, 3 tin chốt
    def f(s):
        s.to([(-40, -40), (1120, -40), (1120, 1960), (-40, 1960)], NGOC); s.gach([(-10, 1500), (200, 1500), (200, 1920), (-10, 1920)], 2.1, 24, 3); s.gach([(900, 0), (1090, 0), (1090, 420), (900, 420)], 2.1, 24, 3)
        s.h([(170, 214), (190, 196), (890, 188), (914, 210), (926, 1690), (906, 1712), (176, 1720), (156, 1700)], 6, mau=(52, 54, 62)); s.h([(196, 262), (884, 254), (894, 1640), (186, 1650)], 4, mau=KEM); s.h([(196, 262), (884, 254), (886, 420), (194, 428)], 4, mau=DO); s.h(tron(280, 342, 52, 14), 4, 1.4, True, VANG); s.den([(280, 372), (250, 340), (254, 320), (270, 318), (280, 330), (292, 318), (308, 322), (308, 342)], 1., .8); s.chu('CRUSH', 480, 306, 72, 8)
        s.chu("3 THA'NG TRU+O+'C", 540, 466, 30, 3.2); s.h([(420, 530), (850, 524), (858, 640), (846, 652), (424, 656), (412, 640)], 4, mau=(150, 214, 202)); s.chu("ĐI PHO+~ KHO^NG?", 636, 570, 42, 4.6); s.chu("ĐA~ XEM", 780, 674, 26, 3)
        s.chu("HO^M NAY", 540, 760, 30, 3.2)
        if muc in (0, 2): y = 850 if muc == 0 else 1120; s.h([(230, y), (400, y - 4), (408, y + 90), (236, y + 94)], 4, mau=(255, 255, 255)); [cv2.circle(s.d, (276 + 42 * i, y + 44), 10, 1., -1, cv2.LINE_AA) for i in range(3)]
        if muc: s.h([(226, 836), (690, 828), (704, 850), (698, 1040), (232, 1048), (218, 1030)], 5, mau=(255, 255, 255)); s.chu("ĐANG LA`M", 460, 866, 58, 7); s.chu("GI` ĐO'?", 440, 958, 58, 7)
        if muc == 3: s.h([(226, 1100), (796, 1092), (812, 1112), (804, 1330), (232, 1338), (218, 1320)], 5, mau=(255, 255, 255)); s.chu("NGU+O+`I YE^U", 510, 1140, 62, 7.4); s.chu("EM BA^_N RO^`I", 512, 1248, 62, 7.4)
    return f
def tay(s):
    for sg in (-1, 1):
        q = lambda p: [(540 + sg * u, v) for u, v in p]; s.h(q([(600, 1960), (330, 1960), (318, 1720), (306, 1500), (300, 1330), (330, 1260), (376, 1262), (410, 1330), (450, 1450), (600, 1560)]), 6, 2.4, True); [s.n(q(p), 4) for p in ([(316, 1400), (350, 1404)], [(318, 1470), (354, 1474)])]
@nho
def lop2(m): return lop_ve(tay, 8) if m == 'tay' else lop_ve(dt(m), 7, True)
def canh2(f, m, moc):                                            # tin nhắn bật ra ở khung moc
    p = f - moc; z = (1.02 + .05 * min(1, max(0, p / 5)) - .02 * min(1, max(0, (p - 5) / 5)) + .0008 * f, 540, 960); im = dat(np.zeros((H, W, 3), np.float32), lop2(m if p < 0 else m + 1), 0, 0, 1, z); return dat(im, lop2('tay'), 0, (0, 5, 0, -4)[f // 6 % 4], 1, z)
# ---- cảnh 3: cận mắt
def tia(s): s.to([(-40, -40), (1120, -40), (1120, 1960), (-40, 1960)], VANG); [s.gach([(560 + 330 * np.cos(t), 900 + 330 * np.sin(t)), (560 + 1500 * np.cos(t - .07), 900 + 1500 * np.sin(t - .07)), (560 + 1500 * np.cos(t + .07), 900 + 1500 * np.sin(t + .07))], t, 20, 4) for t in np.linspace(0, 6.283, 15)[:-1]]
@nho
def lop3(): return lop_ve(tia, 9, True)
def canh3(f):
    g = f // 3; a = [dict(nhin=(.2, .8)), dict(nhin=(.1, .3), mo=1.4, may=.6), dict(nhin=(0, 0), mo=2., may=1.2, to=1.), dict(nhin=(0, 0), mo=1.9, may=1.2, to=1.35), dict(nhin=(0, 0), mo=1.8, may=1.1, to=1.55), dict(nhin=(-.2, 0), mo=1.7, may=1.2, to=1.55), dict(nhin=(-.2, 0), mo=1.35, may=.3, to=1.4), dict(nhin=(-.2, 0), mo=1.7, may=1.3, to=1.5), dict(nhin=(-.2, 0), mo=1.35, may=.3, to=1.4), dict(nhin=(-.2, 0), mo=1.7, may=1.3, to=1.5)][g]
    e = 1 - (1 - f / 30) ** 3; k = .98 + .24 * e; im = dat(np.zeros((H, W, 3), np.float32), lop3(), 0, 0, 1, (1.02 + .1 * e, 560, 900)); return dat(im, meo(**a), 560 - 1150 * k, 860 - 430 * k + (g % 2) * 5, k)
# ---- cảnh 5: máy lùi ra lộ hai cái lốp
MEO, CHO = (318, 1190, 330, 226), (800, 800, 262, 182)
def tiem(s):
    s.to([(-40, -40), (1120, -40), (1120, 1600), (-40, 1600)], VANG); s.to([(-40, 1560), (1120, 1550), (1120, 1960), (-40, 1960)], DAT); s.n([(-20, 1560), (500, 1552), (1100, 1550)], 4); [s.l([(a, b), (a + 90, b - 5)], 2.4) for a, b in ((40, 420), (120, 480), (420, 560), (380, 620), (980, 1180), (900, 1240), (40, 760))]
    s.h([(80, 120), (1000, 96), (1010, 330), (90, 352)], 5, mau=DO); s.h([(106, 146), (976, 124), (984, 306), (114, 326)], 3.4, mau=KEM); s.chu("LO^'P DU+_ PHO`NG", 545, 196, 74, 9)
    s.n([(800, 350), (796, 460), (800, 560)], 4); s.h([(770, 1440), (1010, 1430), (1016, 1590), (766, 1596)], 4, mau=NGOC); s.n([(840, 1436), (850, 1392), (930, 1388), (940, 1432)], 4); s.chu("VA' XE", 890, 1490, 46, 5); s.n([(640, 1640), (700, 1600), (690, 1560), (720, 1540)], 6)
def vo(x, y, R, r, chu=None):                                    # vỏ lốp có gai
    def f(s):
        s.h(tron(x, y, R), 5.5, 2.4, True, (96, 98, 106)); [s.n([(x + (R - 6) * np.cos(t), y + (R - 6) * np.sin(t)), (x + (R - 40) * np.cos(t + .05), y + (R - 40) * np.sin(t + .05))], 7, 1., False) for t in np.linspace(0, 6.283, 40)[:-1]]
        s.n(tron(x, y, R - 48) + [(x + R - 48, y)], 3.4); s.h(tron(x, y, r), 5, 2., True, (70, 60, 52)); s.gach(tron(x, y, r - 6), 2.2, 15, 3)
    return f
def truoc(s):                                                    # chân bấu vành + bảng số
    for (x, y, R, r), t, w in ((CHO, "SO^' 1", 1.), (MEO, "SO^' 2", 1.2)):
        for sg in (-1, 1): c = x + sg * r * (.5 if w > 1 else .9); b = y + r * (.9 if w > 1 else .74); s.h([(c - 34 * w, b - 34 * w), (c, b - 50 * w), (c + 34 * w, b - 34 * w), (c + 38 * w, b + 22 * w), (c, b + 40 * w), (c - 38 * w, b + 22 * w)], 4.6, 1.6, True); [s.l([(c + d * w, b + 8 * w), (c + d * w, b + 34 * w)], 3.6) for d in (-13, 13)]
        d = y + R - 34 * w; s.n([(x - 40 * w, d - 24), (x, d - 44 * w), (x + 40 * w, d - 24)], 3.4); s.h([(x - 96 * w, d - 22 * w), (x + 94 * w, d - 28 * w), (x + 98 * w, d + 50 * w), (x - 92 * w, d + 56 * w)], 4.4, mau=VANG if w > 1 else KEM); s.chu(t, x, d - 2 * w, 42 * w, 5.6)
@nho
def lop5(t): return lop_ve({'tiem': tiem, 'cho': vo(*CHO), 'meo': vo(*MEO), 'truoc': truoc}[t], 11, t == 'tiem')
@nho
def che(v, day): x, y, R, r = v; q = np.zeros((H, W), 'uint8'); cv2.circle(q, (x, y), r - 3, 255, -1, cv2.LINE_AA); q[:day] = 255; return q.astype(np.float32) / 255
def canh5(f):
    g = f // 3; u = min(1, max(0, (f - 18) / 24)); u = u * u * (3 - 2 * u); Z = 3.1 * (1.02 / 3.1) ** u; z = (Z, *(np.array([338, 1130]) + (np.array([540, 960]) - [338, 1130]) * (1 / Z - 1 / 3.1) / (1 / 1.02 - 1 / 3.1)))
    if f < 9: m = dict(nhin=(-.2, 0), mo=1.7, may=1.2, to=(1.5, 1.2, .8)[g])
    elif f < 18: m = (dict(nhin=(-.1, .3), mo=1.15, may=.5, to=.8), dict(nhin=(0, .9), mo=.85, to=.9), dict(nhin=(0, 1.3), mo=.8))[g - 3]
    elif f < 51: m = dict(nhin=(0, 1.3), mo=.8)
    elif f < 72: m = dict(nhin=(1., -.7), mo=1.05, may=.4) if f >= 54 else dict(mo=.03)                          # liếc lên nhìn đàn anh
    elif f < 75: m = dict(mo=.03)
    else: m = dict(nhin=(-.3, 0), mo=.03 if 84 <= f < 88 else .85, tai=1)                              # nhìn khán giả, chớp, cụp tai
    c = dict(nhin=(.1, -.6)) if f < 45 else dict(mo=0) if f < 48 else dict(nhin=(-1, .9)) if f < 66 else dict(mo=0) if f < 69 else dict(nhin=(.1, .1), mo=.8 if f < 84 or f >= 90 else 0)
    im = dat(np.zeros((H, W, 3), np.float32), lop5('tiem'), 0, 0, 1, z); im = dat(im, lop5('cho'), 0, 0, 1, z); im = dat(im, cho(**c), 800 - 515 * .5, 796 - 440 * .5, .5, z, che(CHO, 960))
    im = dat(im, lop5('meo'), 0, 0, 1, z); im = dat(im, meo(**m), 318 - 1020 * .46, 1186 - 570 * .46, .46, z, che(MEO, 1290)); return dat(im, lop5('truoc'), 0, 0, 1, z)
def frame(F):
    im = canh1(F) if F < S1 else canh2(F - S1, 0, 12) if F < S2 else canh3(F - S2) if F < S3 else canh2(F - S3, 2, 9) if F < S4 else canh5(F - S4); return np.clip(im, 0, 255).astype('uint8')
def tieng(ra):
    n = TOTAL * SR // 30; r = np.random.default_rng(3); T = lambda s: np.arange(int(s * SR)) / SR; mix = np.zeros((n, 2)); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    def put(F, y, v, pan=0.): i = int(F * SR / 30); y = y[:max(0, n - i)] * v; mix[i:i + len(y)] += np.stack([y * (1 - max(0, pan)), y * (1 + min(0, pan))], 1)
    def ep(m, s): t = T(s); w = 2 * np.pi * hz(m) * t; return np.sin(w + 1.1 * np.exp(-t * 5) * np.sin(w)) * np.exp(-t * 1.9) * np.minimum(1, t * 120) * np.minimum(1, (s - t) * 14)
    def on(s, lo, hi): k = int(s * SR); F = np.fft.rfft(r.normal(size=k)); q = np.fft.rfftfreq(k, 1 / SR); F[(q < lo) | (q > hi)] = 0; y = np.fft.irfft(F, k); return y / abs(y).max()
    kick = lambda: np.sin(2 * np.pi * (48 * T(.26) + 9 * (1 - np.exp(-T(.26) * 34)))) * np.exp(-T(.26) * 13); snare = lambda: on(.16, 700, 4200) * np.exp(-T(.16) * 26); hat = lambda: on(.05, 6500, 14000) * np.exp(-T(.05) * 80); bell = lambda m: (np.sin(2 * np.pi * hz(m) * T(.5)) + .4 * np.sin(2 * np.pi * hz(m) * 2.76 * T(.5))) * np.exp(-T(.5) * 9); pop = lambda: np.sin(2 * np.pi * (300 * T(.09) + 2400 * T(.09) ** 2)) * np.exp(-T(.09) * 30)
    B = 20                                                       # một phách = 20 khung (90 nhịp/phút)
    for i, ch in enumerate(((60, 64, 67, 71), (57, 60, 64, 67), (62, 65, 69, 72))):                               # lofi tới lúc tin chốt bật ra thì tắt ngúm
        for m in ch: put(i * 40, ep(m, 1.32 if i < 2 else 1.2), .1, .2 * (m % 3 - 1))
        put(i * 40, ep(ch[0] - 24, 1.2), .24)
    for b in range(6): put(b * B, kick() if b % 2 == 0 else snare(), .5 if b % 2 == 0 else .2); put(b * B, hat(), .07); put(b * B + 11, hat(), .05)
    mix[int((S3 + 9) * SR / 30):] = 0
    for d in (0, 5): put(12 + d, bell(88 - d), .2, .3)                                                              # ting
    put(12, np.sign(np.sin(2 * np.pi * 150 * T(.42))) * (np.sin(2 * np.pi * 26 * T(.42)) > -.2), .05); put(S1 + 12, pop(), .4); [put(S2 + 6 + 3 * i, bell(76 + (0, 4, 7, 12, 16)[i]), .13, -.3 + .15 * i) for i in range(5)]      # rung, tin tới, mắt long lanh
    put(S3 + 9, pop(), .45); x = T(.3); put(S3 + 9, on(.3, 500, 5000) * np.sign(np.sin(2 * np.pi * (60 * x + 160 * x * x))) * np.exp(-x * 9), .22)                               # xước đĩa
    for i, (m, s) in enumerate(((58, .3), (57, .3), (56, .3), (55, .95))): t = T(s); f = hz(m) * (1 - .05 * (t / s) ** 2 * (i == 3)) * (1 + .018 * np.sin(2 * np.pi * 6 * t) * (i == 3)); p = 2 * np.pi * np.cumsum(f) / SR; put(S4 + 18 + 9.5 * i, np.tanh(2.2 * sum(np.sin(k * p) / k ** 1.3 for k in range(1, 8))) * np.minimum(1, t * 50) * np.minimum(1, (s - t) * 12) * (.72 + .28 * np.sin(2 * np.pi * 6 * t) * (i == 3)), .2)     # kèn thất vọng
    for F, m in ((45, 64), (51, 72), (66, 64), (72, 72)): put(S4 + F, bell(m)[:int(.12 * SR)] * np.linspace(1, 0, int(.12 * SR)), .12, .3 if m == 64 else -.3)                       # tiếng chớp mắt
    put(S4 + 85, bell(60), .12); put(S4 + 85, kick(), .35); mix += (on(TOTAL / 30, 60, 500)[:n] * .012)[:, None]; y = (np.tanh(mix * 1.3) * .8 * 32767).astype('<i2')
    with wave.open(ra, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())
if __name__ == '__main__':
    cv2.setNumThreads(1)
    with Pool(4) as P:
        if sys.argv[1:]: L = [cv2.resize(q, (432, 768), interpolation=cv2.INTER_AREA) for q in P.map(frame, map(int, sys.argv[2:]), 1)]; L += [L[0] * 0] * (-len(L) % 5); Image.fromarray(np.vstack([np.hstack(L[i:i + 5]) for i in range(0, len(L), 5)])).save(sys.argv[1]); sys.exit()
        am = os.path.join(tempfile.mkdtemp(), 'am.wav'); tieng(am)
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i {am} -af loudnorm=I=-15:TP=-1.5 -ar 48000 -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -t 8 -movflags +faststart lop.mp4'.split(), stdin=subprocess.PIPE); [p.stdin.write(q.tobytes()) for q in P.imap(frame, range(TOTAL), 6)]; p.stdin.close(); p.wait()

"""Clip 10 giây "Trà sữa": mèo đi, ngồi xuống, mất trân châu, đứng lên; chó hút ké, đeo ria chuồn. 10 góc máy. python3 tra_sua.py | python3 tra_sua.py thu.png 0 40 ..."""
import sys, os, wave, subprocess, functools, tempfile
from multiprocessing import Pool
import cv2, numpy as np
from PIL import Image
import dang, tran_chau as T0
from dang import meo, cho, cho_lung, gy
from canh_net import Canh
from lop import dat, tron, W, H, SR, VANG, DO, NGOC, TRA, KEM, TROI, DAT
from tran_chau import ong, vien, em, TS
CAT = (42, 24, 39, 42, 24, 24, 27, 24, 30, 24); MOC = [sum(CAT[:i]) for i in range(len(CAT) + 1)]; TOTAL = MOC[-1]
PW, PH, Y, K = 2900, 2200, 1480, .46; U = 2 * K; AC, HC, HD = 1587, 1500, 2050      # mặt đất, cỡ nhân vật; cổ chân mèo, hông mèo, hông chó lúc ngồi
nho = functools.lru_cache(None)
def xa(s):
    s.to([(-40, -40), (2940, -40), (2940, 2240), (-40, 2240)], TROI)
    for x, y, w in ((120, 300, 210), (760, 190, 260), (1500, 270, 230), (2280, 180, 250)): s.h([(x, y), (x + w * .2, y - 44), (x + w * .5, y - 70), (x + w * .8, y - 40), (x + w, y), (x + w * .5, y + 16)], 3.4, 1.4, True, (255, 253, 244))
    for x, w, t, m in ((-20, 420, 520, DAT), (420, 360, 400, KEM), (800, 460, 560, (226, 178, 120)), (1290, 380, 430, KEM), (1700, 480, 520, DAT), (2210, 400, 390, KEM), (2630, 320, 540, (226, 178, 120))):
        s.h([(x, t), (x + w, t - 6), (x + w, 1500), (x, 1500)], 3.6, mau=m); [s.h([(a, b), (a + 70, b), (a + 70, b + 90), (a, b + 90)], 3, mau=(150, 196, 196)) for a in range(x + 50, x + w - 90, 130) for b in (t + 70, t + 230)]
def pho(s):
    s.h([(-40, 1390), (2940, 1384), (2940, 1650), (-40, 1656)], 4.4, mau=DAT); [s.n([(x, 1394), (x - 60, 1648)], 2.6) for x in range(80, 2960, 210)]; s.n([(-20, 1500), (1400, 1494), (2920, 1498)], 2.6)
    s.h([(-40, 1652), (2940, 1648), (2940, 1692), (-40, 1700)], 4, mau=KEM); s.h([(-40, 1696), (2940, 1690), (2940, 2240), (-40, 2240)], 4, mau=(120, 126, 132)); [s.h([(x, 1900), (x + 210, 1896), (x + 190, 1936), (x - 24, 1940)], 3.4, mau=KEM) for x in range(60, 2900, 430)]
    # nhà trọ
    s.h([(-40, 520), (760, 506), (764, 1392), (-40, 1396)], 5, mau=VANG); s.h([(-40, 460), (800, 444), (770, 530), (-40, 540)], 4.6, mau=TRA); s.h([(90, 860), (330, 856), (332, 1390), (92, 1392)], 4.6, mau=DO); s.h([(120, 896), (302, 892), (302, 1100), (122, 1102)], 3.4, mau=(150, 196, 196)); s.den(tron(300, 1160, 9), 1., .5); s.h([(440, 800), (690, 794), (692, 1090), (442, 1094)], 4.6, mau=(60, 84, 116)); [s.n([(x, 800), (x, 1090)], 4) for x in (500, 566, 630)]; s.n([(442, 944), (690, 940)], 4)
    s.h([(100, 610), (420, 602), (424, 760), (104, 768)], 4, mau=KEM); s.chu("CHO THUE^", 262, 636, 44, 5); s.chu("PHO`NG", 262, 706, 40, 4.8)
    s.h([(560, 1240), (676, 1238), (656, 1396), (584, 1398)], 4, mau=TRA); [s.h([(618, 1246), (618 + dx * .5, 1190 - h * .4), (618 + dx, 1180 - h), (618 + dx * .3, 1200 - h * .2)], 3.4, 1.2, True, NGOC) for dx, h in ((-90, 0), (-50, 70), (10, 100), (70, 60), (100, -10))]
    # cột điện, dây nhợ
    s.h([(900, -30), (948, -30), (956, 1430), (892, 1434)], 4.6, mau=(196, 190, 178)); s.h([(820, 170), (1030, 164), (1030, 190), (820, 196)], 4, mau=TRA); s.h([(872, 420), (980, 416), (982, 560), (874, 566)], 4, mau=(170, 176, 180)); [s.n([(-20, 120 + i * 26), (430, 230 + i * 34), (850, 178 + i * 6)], 3.2) for i in range(4)]; [s.n([(1000, 176 + i * 6), (1700, 250 + i * 30), (2920, 100 + i * 30)], 3.2) for i in range(4)]; s.n([(880, 560), (850, 640), (900, 700), (960, 640), (930, 570)], 3.2)
    s.h([(876, 860), (974, 852), (978, 980), (880, 988)], 3.6, mau=KEM); s.chu("TI`M", 926, 880, 30, 4); s.chu("BO^`", 928, 932, 30, 4)
    # quán trà sữa
    s.h([(1140, 380), (2620, 366), (2624, 1392), (1144, 1398)], 5, mau=NGOC); s.h([(1240, 196), (1960, 184), (1966, 372), (1246, 384)], 5, mau=KEM); s.chu("TRA` SU+=A", 1610, 240, 92, 10)
    for i in range(7): a = 1130 + i * 116; s.h([(a, 420), (a + 116, 420), (a + 122, 560), (a + 92, 596), (a + 58, 604), (a + 24, 596), (a - 6, 560)], 4.2, mau=(DO, KEM)[i % 2])
    s.h([(1190, 640), (1880, 632), (1884, 1010), (1194, 1018)], 4.6, mau=(255, 236, 176)); s.n([(1194, 760), (1530, 754), (1880, 758)], 3.6); [(s.h([(x, y), (x + 44, y), (x + 38, y + 72), (x + 6, y + 72)], 3.2, mau=m), s.n([(x + 24, y), (x + 34, y - 26)], 3.4)) for x, y, m in ((1240, 684, TRA), (1310, 684, KEM), (1380, 684, DO), (1690, 684, TRA), (1760, 684, NGOC))]; s.h([(1160, 1010), (1910, 1000), (1914, 1060), (1164, 1070)], 4.6, mau=TRA)
    s.h([(2170, 340), (2560, 330), (2566, 648), (2176, 660)], 4.8, mau=VANG); s.chu("TRUY NA=", 2366, 384, 60, 7.4); [s.den([(2366 + g * u, v) for u, v in ((124, 560), (104, 520), (64, 506), (30, 524), (26, 540), (64, 530), (96, 542), (112, 568))], 1., .8) for g in (-1, 1)]; s.chu("TRO^_M TRA^N CHA^U", 2368, 602, 27, 3.4)
    s.h([(2440, 860), (2600, 856), (2602, 1390), (2442, 1392)], 4.6, mau=TRA); s.den(tron(2466, 1130, 9), 1., .5)
def ghe(s): s.h([(28, 40), (232, 36), (246, 118), (212, 120), (204, 72), (58, 74), (48, 122), (14, 120)], 4.4, mau=DO); s.h([(16, 22), (244, 18), (248, 44), (12, 48)], 4.4, mau=DO)
def ly(n, tay=True):
    def f(s):
        ong(s, [(150, 340), (146, 230), (128, 160), (106, 114)], 8, DO); s.h([(102, 226), (198, 224), (186, 352), (114, 354)], 4, mau=TS); s.to([(106, 232), (194, 230), (193, 250), (108, 252)], (250, 246, 236)); [s.den(tron(x, 336, 11, 10), 1., .5) for x in (130, 152, 174)[:n]]; s.h([(94, 212), (206, 208), (208, 230), (96, 234)], 4, mau=KEM)
        if tay: s.h([(70, 262), (112, 260), (146, 268), (152, 286), (144, 306), (110, 314), (70, 310)], 4, 1.2, True); cv2.fillPoly(s.d, [np.array([(60, 266), (92, 266), (92, 306), (60, 306)])], 0.); [s.n([(120, y), (146, y + 1)], 3, .5) for y in (280, 294)]
    return f
def hem(s):                                                                       # con hẻm nhìn sâu vào
    q = (640, 700); s.to([(-40, -40), (1120, -40), (1120, 1960), (-40, 1960)], TROI); s.h([(540, 520), (740, 520), (760, 860), (520, 860)], 3.6, mau=KEM); s.h([(740, 590), (820, 600), (820, 850), (740, 850)], 3.4, mau=TRA)
    s.h([(-40, 1960), (520, 850), (770, 850), (1120, 1400), (1120, 1960)], 4.4, mau=DAT); [s.n([(640 + (x - 640) * .05, 852), (x, 1950)], 2.6) for x in (150, 520, 900)]; [s.n([(640 - w, y), (640 + w * .9, y)], 2.4) for y, w in ((920, 150), (1030, 210), (1200, 300), (1460, 440))]
    s.h([(-40, 60), (330, 380), (520, 560), (520, 852), (330, 1230), (-40, 1960)], 4.8, mau=VANG); s.h([(1120, 120), (900, 420), (770, 580), (770, 852), (900, 1050), (1120, 1410)], 4.8, mau=NGOC)
    s.h([(60, 760), (220, 800), (220, 1440), (60, 1740)], 4.4, mau=DO); s.h([(330, 660), (420, 700), (420, 900), (330, 940)], 3.8, mau=(60, 84, 116)); s.h([(930, 620), (1040, 580), (1040, 900), (930, 880)], 4, mau=KEM); s.h([(820, 690), (870, 672), (870, 850), (820, 830)], 3.6, mau=DO)
    [s.n([(-20, 300 + i * 40), (500, 470 + i * 14), (1100, 260 + i * 36)], 3.2) for i in range(3)]
    for x, m in ((420, KEM), (500, DO), (590, NGOC), (680, KEM)): s.h([(x, 440), (x + 22, 432), (x + 48, 434), (x + 70, 442), (x + 58, 466), (x + 58, 520), (x + 12, 520), (x + 12, 464)], 3.4, mau=m)      # dây phơi áo
def tren(s):                                                                      # ngó xuống ly, dưới đất
    s.to([(-40, -40), (1120, -40), (1120, 1960), (-40, 1960)], DAT); [s.n([(x, -20), (x + 10, 900), (x - 6, 1940)], 2.8) for x in (170, 560, 950)]; [s.n([(-20, y), (540, y + 8), (1100, y - 4)], 2.8) for y in (330, 760, 1200, 1640)]
    for x, y in ((960, 420), (930, 610)): s.h([(x - 130, y - 40), (x - 80, y - 66), (x + 40, y - 60), (x + 200, y - 66), (x + 200, y + 62), (x + 20, y + 56), (x - 90, y + 58), (x - 136, y + 24)], 5, 1.6, True); [s.n([(x - 128, y + d), (x - 86, y + d * .9)], 3.6) for d in (-18, 14)]      # chân chó thò vào khung
    s.h([(70, 120), (470, 90), (492, 410), (92, 436)], 4.4, mau=(255, 255, 250)); s.chu("HO'A ĐO+N", 278, 146, 44, 5); s.n([(110, 230), (290, 220), (460, 210)], 3); s.chu("TRA^N CHA^U X3", 284, 266, 36, 4.6); s.chu("30K", 292, 342, 50, 6)
    s.h(tron(540, 980, 424, 30), 6, 2.4, True, KEM); s.h(tron(540, 980, 372, 28), 5, 2.4, True, TS); s.n([(300, 900), (380, 790), (520, 730), (680, 760)], 3); s.n([(420, 1200), (560, 1240), (700, 1190), (780, 1090)], 3)
    for x, y, r in ((400, 1090, .3), (680, 860, -.4)): c, d = 58 * np.cos(r), 58 * np.sin(r); s.h([(x - c + d, y - d - c), (x + c + d, y + d - c), (x + c - d, y + d + c), (x - c - d, y - d + c)], 3.6, mau=(244, 240, 228))
CUP = (HC + 118, Y + (650 - 872) * U); MCHO = (HD + 12, Y + (462 - 872) * U); OB = [(CUP[0] + 6, CUP[1] + 40), (CUP[0] + 30, CUP[1] - 60), (CUP[0] + 100, CUP[1] - 170), (CUP[0] + 200, CUP[1] - 210), (CUP[0] + 330, CUP[1] - 180), (MCHO[0] - 40, MCHO[1] - 26), MCHO]
def truoc(s): s.h([(60, 900), (330, 896), (296, 1290), (96, 1296)], 6, mau=DO); [s.h([(196, 910), (196 + d * .4, 700 - h * .5), (196 + d, 560 - h), (196 + d * .5 + 50, 720 - h * .3)], 5.5, 1.6, True, NGOC) for d, h in ((-170, -120), (-110, 80), (0, 200), (120, 90), (190, -90))]
@nho
def lop(t):
    kt = dict(xa=(PW, PH), pho=(PW, PH), ob=(PW, PH), ob2=(PW, PH), ghe=(260, 140), truoc=(460, 1320)).get(t, (300, 420) if t.startswith('ly') else (W, H)); s = Canh(31, *kt); s.m[:] = 255 * (t in ('xa', 'hem', 'tren'))
    {'xa': xa, 'pho': pho, 'ghe': ghe, 'truoc': truoc, 'ly3': ly(3), 'ly0': ly(0), 'hem': hem, 'tren': tren, 'ob': lambda s: ong(s, OB, 11, TROI), 'ob2': lambda s: ong(s, OB[:3] + [(CUP[0] + 180, CUP[1] - 130), (CUP[0] + 216, CUP[1] + 10), (CUP[0] + 226, CUP[1] + 130)], 11, TROI)}[t](s); return s.rgba()
def nghieng(a, g, goc, sy):                                                       # nghiêng / bóp quanh bàn chân
    if not goc and sy == 1: return a
    M = cv2.getRotationMatrix2D((1000, g * 2), goc, 1.); M[:, 1] *= 1; S = np.array([[2 - sy, 0, 1000 * (sy - 1)], [0, sy, g * 2 * (1 - sy)], [0, 0, 1]]); M = M @ S; b = a.astype(np.float32); w = b[..., 3:] / 255; b = cv2.warpAffine(np.dstack([b[..., :3] * w, b[..., 3:]]), M, (2000, 2000)); w = np.maximum(b[..., 3:], 1) / 255; return np.dstack([b[..., :3] / w, b[..., 3:]]).clip(0, 255)
def dv(im, a, g, x, z, y=Y, k=K, goc=0, sy=1.): return dat(im, nghieng(a, g, goc, sy), x - 1000 * k, y - g * 2 * k, k, z)
def goc_may(im, d):                                                               # d > 0 máy thấp ngước lên, d < 0 máy cao ngó xuống
    a, b = (0, d) if d > 0 else (-d, 0); return cv2.warpPerspective(im.astype(np.float32), cv2.getPerspectiveTransform(np.float32([[a, 0], [W - a, 0], [W - b, H], [b, H]]), np.float32([[0, 0], [W, 0], [W, H], [0, H]])), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def nen(z, ghe2=True):
    im = dat(np.zeros((H, W, 3), np.float32), lop('xa'), .45 * (z[1] - 1200), 0, 1, z); im = dat(im, lop('pho'), 0, 0, 1, z)
    for x in (HC, HD): im = dat(im, lop('ghe'), x - 130, Y - 88, 1, z)
    return im
def cam_ly(im, x, tu, z, n, dy=0., goc=0): g = gy(tu); return dat(im, lop('ly' + str(n)), x + 118 - 150, Y + (650 - g) * U - 290 + dy, 1, z)
def canh(z, m=None, c=None, xm=HC, xc=HD, tm=('ngoi', 1, 'cam'), tc=('ngoi', 1, 'om'), n=3, ob=0, hat=(), sm=1., sc=1., gm=0, rm=0, ox=0, latc=False, gc=0):
    im = nen(z)
    if c is not None: im = dv(im, cho(tc, latc, **c), gy(tc), xc, z, sy=sc, goc=gc)
    if m is not None: im = dv(im, meo(tm, **m), gy(tm), xm + rm, z, sy=sm, goc=gm); im = cam_ly(im, xm + rm, tm, z, n, (1 - sm) * 200)
    if ob: im = dat(im, lop(('', 'ob', 'ob2')[ob]), ox, 0, 1, z)
    q = np.array(OB, float)
    for u in hat:
        if 0 <= u <= 1: t = .9 + u * 5; x, y = (np.interp(t, range(7), q[:, i]) for i in (0, 1)); im = dat(im, vien(9), x - 13, y - 13, 1, z)
    return im
C0 = dict(nhin=(.4, -.6), mo=(.7, .8), to=.7); RIA = dict(may=(-304, -304), dx=(74, -10), to=.62, lac=.1); LIEC = dict(nhin=(-1.4, 0), may=.6)
VX = 4 * 56 * U / 24                                                              # tốc độ đi khớp bước chân
def c1(f):                                                                        # máy chạy theo mèo đi
    g = f // 2; x = 330 + VX * f; z = (1.02, max(536, x + 130), 1010); tm = ('di', g % 12, 'cam'); im = canh(z, dict(mo=(.05, .05), may=.4) if g in (9, 10) else dict(nhin=(-.4, .3)), None, xm=x, tm=tm, gm=(-2, 0, 2, 0)[g // 3 % 4]); return dat(im, lop('truoc'), 1500 - f * 26 - 540 + z[1] - 60, 900, 1, z)
def c2(f):                                                                        # máy sát đất, chỉ thấy chân
    k = 24 * em(f / 18) if f < 18 else 24; d = min(f, 15); x = AC - VX * (15 - d); g = f // 2; tm = ('di', (g + 5) % 12, 'cam') if f < 15 else ('ngoi', 0, 'cam'); return goc_may(canh((2.5, x + 190 - 60, 1330), {}, C0, xm=x, tm=tm), 200)
def ngoi(n): return ('ngoi', n, 'cam')
def c3(f):                                                                        # toàn cảnh: ngồi xuống
    g = f // 3; n = (0, 0, 0, .15, .45, .85, 1, 1, 1, 1, 1, 1, 1)[g]; s = (1, 1, 1, 1.02, 1.02, 1, .92, 1.04, 1, 1, 1, 1, 1)[g]; m = dict(nhin=(-1.2, .2)) if g < 3 else dict(nhin=(0, .5)) if g < 6 else dict(mo=(.05, .05), may=.3) if g in (6, 7, 10) else dict(nhin=(-.2, 0)); c = dict(nhin=(-1, .2), to=.6, lac=.1) if g < 8 else C0
    im = canh((1.0 + .05 * f / 39, 1772, 1020), m, c, xm=AC - 87.4 * n, tm=ngoi(n), sm=s, sc=(1, 1.05, .97)[g - 6 + 0] if g in (7, 8) else 1., ob=1 if g > 8 else 0, ox=(0, 60, 0, 0, 0)[0] + max(0, 260 * (1 - em((f - 27) / 9)))); return im
HAT = ((600, 1080, 6), (450, 930, 18), (640, 960, 30))
def c4(f):                                                                        # mắt mèo: ngó xuống ly
    F = f * 48 / 42; g = int(F // 3 * 3); z = (1.03 + .06 * f / 42, 540, 960); im = dat(np.zeros((H, W, 3), np.float32), lop('tren'), 0, 0, 1, z); b = np.array([90., 40.]); a = np.array([-60., 90.])
    for i, (x, y, t) in enumerate(HAT):
        toi = np.array([x - 690, y - 895.]); u = em((g - t + 6) / 6) if g < t + 6 else 0
        if t - 6 <= g < t + 6: b = b * (1 - u) + toi * u
        elif g >= t + 6: b = toi * (1 - em((g - t - 6) / 6))
        v = em((g - t - 3) / 6)
        if g >= t - 3: a = a * (1 - v) + np.array([x - 500, y - 1090.]) * v
        if g < t + 3: im = dat(im, vien(44), x - 48 + (0, 3, -2)[g // 3 % 3], y - 48, 1 - .35 * em((g - t) / 3), z)
    if g >= 42: a = a + [(0, 26, -20)[g // 3 % 3], 0]
    im = dat(im, T0.lop2('a'), a[0], a[1], 1, z); im = dat(im, T0.lop2('b'), b[0], b[1], 1, z); return dat(im, T0.lop2('tay'), 0, (0, 5)[f // 6 % 2], 1, z)
def c5(f): g = f // 3; a = [dict(meu=2, mo=(1.12, 1.12), may=1.2)] * 2 + [dict(mo=(.05, .05), may=.8)] + [dict(meu=1, may=1.)] * 3 + [dict(nhin=(-1.4, .4), meu=1, may=.8, mo=(.85, .85))] * 2; return canh((1.75 + .4 * em(f / 20), HC + 40, 1010), a[g], C0, n=0, ob=1, rm=(0, 4)[g % 2 if 3 <= g < 6 else 0])      # cận mặt
def c6(f): u = em((f - 2) / 16); return canh((1.8 - .15 * u, HC + 90 + (HD - HC - 100) * u, 1020), LIEC, C0 if f < 18 else dict(nhin=(.9, -.4), mo=(.8, .8), to=.62), n=0, ob=1, hat=[(f - 2 - d) / 17 for d in (0, 4, 8)])      # lia theo ống hút
def c7(f):                                                                        # máy cao: chó bị nhìn, lông mày rớt thành ria
    g = f // 3; R = dict(nhin=(-.9, 0), to=.6, lac=.1); c = R if g < 2 else dict(**R, mo=(.8, 1.2), may=(-8, 36), xoay=(12, 0)) if g < 4 else dict(**R, mo=(1.3, 1.3), may=(-60, -40), xoay=(-20, 10), dx=(20, 0)) if g == 4 else dict(**R, mo=(1.3, 1.3), may=(-210, -190), xoay=(24, -20), dx=(50, -6)) if g == 5 else dict(nhin=(.1, 0), mo=(1.1, 1.1) if g != 7 else (.05, .05), **RIA)
    return goc_may(canh((1.12 + .16 * em(f / 20), 1800 + 90 * em(f / 20), 1090), LIEC, c, n=0, ob=1 + (g > 4)), -170)
def c8(f):                                                                        # máy thấp: mèo đứng lên
    g = f // 3; n = (1, 1, .9, .5, .15, 0, 0, 0)[g]; s = (1, .94, .97, 1.03, 1.05, 1.02, 1, 1)[g]; return goc_may(canh((1.06, 1815, 1090 - 60 * em((f - 6) / 9)), dict(meu=1, may=.7, nhin=(-1.4, .6)), dict(nhin=(-.9, -1), mo=(1.3, 1.3), **RIA), xm=AC - 87.4 * n, tm=ngoi(n), sm=s, n=0, sc=1 - .05 * em((f - 9) / 6)), 230)
def c9(f):                                                                        # hẻm sâu: chó chuồn, ngoái lại
    g = f // 2; u = f / 30 if f < 20 else 20 / 30; y = 1500 - 420 * u; k = .40 * (1 - .55 * u); z = (1.02 + .04 * f / 30, 542, 960); im = dat(np.zeros((H, W, 3), np.float32), lop('hem'), 0, 0, 1, z)
    if f < 20: im = dv(im, cho_lung(g % 12), gy(('lung', 0, '')), 690 - 40 * u, z, y=y, k=k, goc=(3, 0, -3, 0)[g // 3 % 4])
    else: im = dv(im, cho(('ngoi', 0, ''), nhin=(-.3, 0), mo=(1.1, 1.1) if f not in (24, 25, 26) else (.05, .05), **RIA), gy(('ngoi', 0, '')), 663, z, y=y, k=k)
    return dat(im, meo(('ngoi', 0, 'cam'), nhin=(-1.4, 0), may=.9, meu=int(f > 14)), -640, 930, .72, z)
def c10(f):                                                                       # gào, máy lao vào mặt
    g = f // 3; r = 1 - f / 40; q = np.random.default_rng(g).uniform(-1, 1, 2) * 14 * r; e = em(f / 7); Z = 1.05 + .75 * e; im = canh((Z, AC + 10 + q[0] / Z, 1000 - 100 * e + q[1] / Z), dict(ho=(.6, 1.1, 1., 1.12)[min(g, 1 + g % 3)], may=1.2, mo=(1., 1.) if g < 2 else (.05, .05)), None, xm=AC, tm=ngoi(0), n=0, rm=(0, 7, -5)[g % 3]); return goc_may(im, 120)
FN = (c1, c2, c3, c4, c5, c6, c7, c8, c9, c10)
def frame(F): i = next(i for i in range(10) if F < MOC[i + 1]); return np.clip(FN[i](F - MOC[i]), 0, 255).astype('uint8')
if __name__ == '__main__':
    cv2.setNumThreads(1)
    with Pool(4) as P:
        if sys.argv[1:]: L = [cv2.resize(q, (432, 768), interpolation=cv2.INTER_AREA) for q in P.map(frame, map(int, sys.argv[2:]), 1)]; L += [L[0] * 0] * (-len(L) % 5); Image.fromarray(np.vstack([np.hstack(L[i:i + 5]) for i in range(0, len(L), 5)])).save(sys.argv[1]); sys.exit()
        import tieng_tra_sua; am = os.path.join(tempfile.mkdtemp(), 'am.wav'); tieng_tra_sua.tieng(am, MOC)
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i {am} -af loudnorm=I=-15:TP=-1.5 -ar 48000 -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -t {TOTAL / 30} -movflags +faststart tra-sua.mp4'.split(), stdin=subprocess.PIPE); [p.stdin.write(q.tobytes()) for q in P.imap(frame, range(TOTAL), 6)]; p.stdin.close(); p.wait()

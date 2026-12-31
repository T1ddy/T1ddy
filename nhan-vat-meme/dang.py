"""Dáng có khớp cho mèo và chó: đi, đứng, ngồi xuống, đứng lên, nhìn sau lưng. Mặt vẫn dùng meo_gao / cho_may. python3 dang.py ra.png"""
import sys, functools
import numpy as np
import meo_gao, cho_may
from cho_net_heo import anh
from ve import cat
HX, HY, DAI, BAN = 500, 760, 95, 17                                               # hông, độ dài đùi = cẳng, bề dày bàn chân (khung 1000, mặt quay trái)
def buoc(i, n=12, A=56):                                                          # cổ chân so với hông ở pha i/n, đi sang trái
    f = 2 * np.pi * i / n; return (-A * np.cos(f), 172 - 40 * max(0., -np.sin(f))), .5 * max(0., -np.sin(f + .5))
def goi(h, c):                                                                    # khớp gối gập về phía trước
    h, c = np.array(h, float), np.array(c, float); d = c - h; L = min(np.hypot(*d), 2 * DAI - 1); m = h + d / 2; e = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-6); q = np.sqrt(max(0., DAI ** 2 - (L / 2) ** 2)); return min((m + e * q, m - e * q), key=lambda p: p[0] + p[1] * .3)
def ong(s, k, w0, w1, bit=False, bo=0):                                           # chi: ống mềm qua các khớp, hở đầu gốc; bit = bo tròn đầu ngọn
    q = cat(k, 6); d = np.gradient(q, axis=0); d = d / (np.hypot(*d.T)[:, None] + 1e-6); e = np.stack([-d[:, 1], d[:, 0]], 1) * np.linspace(w0, w1, len(q))[:, None]; a, b = (q + e)[::2], (q - e)[::2][::-1]; dau = [tuple(q[-1] + d[-1] * w1 * .9 + e[-1] * .55), tuple(q[-1] + d[-1] * w1 * .9 - e[-1] * .55)] if bit else []
    p = [tuple(v) for v in a] + dau + [tuple(v) for v in b]; n = len(a)
    if bit: s.h(p, 4., 1.3, vien=(bo, len(p) - bo)); [s.l([tuple(q[-1] + e[-1] * t + d[-1] * u) for u in (2, w1 * .8)], 3, 1., .5) for t in (-.35, .3)]
    else: s.h(p, 4., 1.3, vien=(bo, n)); s.n(p[n:len(p) - bo], 4., 1.3)
def chan(s, h, c, g=0., bo=2):                                                    # bàn chân + chân
    z, y = np.cos(-g), np.sin(-g); R = lambda p: [(c[0] + u * z - v * y, c[1] + u * y + v * z) for u, v in p]; s.h(R([(24, -14), (26, 8), (18, BAN), (-20, BAN + 1), (-58, BAN), (-68, 4), (-56, -12), (-24, -18)]), 4., 1.2); [s.l(R([(x, 0), (x - 1, BAN - 2)]), 3, 1., .5) for x in (-52, -36)]; ong(s, [h, goi(h, c), c], 29, 23, bo=bo)
THAN = dict(meo=([(410, 480), (394, 560), (360, 632), (338, 700), (348, 764), (404, 796), (500, 806), (590, 797), (642, 762), (652, 700), (628, 632), (596, 560), (580, 480)], None),
            cho=([(300, 267), (291, 313), (284, 400), (296, 480), (306, 560), (312, 640), (304, 706), (330, 768), (404, 797), (500, 806), (596, 797), (668, 768), (694, 706), (686, 620), (690, 520), (690, 440), (645, 366), (632, 333), (590, 340), (480, 320), (360, 290)], (0, 18)))
VAI = dict(meo=((566, 548), (436, 548)), cho=((652, 470), (330, 470)))            # vai gần, vai xa
def than(s, ai, tu):
    kieu, i, tay = tu; (vx, vy), (wx, wy) = VAI[ai]; lung = kieu == 'lung'; f = 2 * np.pi * i / 12; ho = 1.25 if ai == 'cho' else 1.
    if kieu == 'di': (c1, g1), (c2, g2) = buoc(i), buoc(i + 6)
    elif lung: c1, c2 = (0, 172 - 34 * max(0., np.sin(f))), (0, 172 - 34 * max(0., -np.sin(f))); g1 = g2 = 0.
    else: c1, c2 = ((-95 * i, 178 - 83 * i),) * 2; g1 = g2 = 0.                    # i: 0 đứng .. 1 ngồi
    d = np.cos(f) if kieu == 'di' else 0.; q = 16 * np.sin(f) if kieu != 'ngoi' else 0
    duoi = lambda: s.h([(630, 768), (700, 764), (758, 712 - q), (778, 650 - q), (764, 612 - q), (736, 620 - q), (724, 664 - q), (690, 706), (630, 716)], 4, vien=(0, 9))
    if not lung: duoi()
    if lung:
        for x, c, g in ((436, c1, -1), (566, c2, 1)): s.h([(x - 30, HY), (x - 27, HY + c[1] - 10), (x - 36, HY + c[1] + BAN), (x + 36, HY + c[1] + BAN), (x + 27, HY + c[1] - 10), (x + 30, HY)], 4., 1.3, vien=(0, 6))
        a = 14 * np.sin(f); p, v = THAN[ai]; ong(s, [(wx, wy + 20), (wx - 44 * ho, wy + 110), (wx - 40 * ho, wy + 200 + a)], 30, 24, True, 1); ong(s, [(vx, vy + 20), (vx + 44 * ho, vy + 110), (vx + 40 * ho, vy + 200 - a)], 30, 24, True, 1); s.h(p, 4., 1.8, vien=v)
        w = 30 * np.sin(f); s.h([(478, 742), (470, 690), (470 + w * .6, 640), (480 + w, 600), (512 + w, 598), (518 + w * .6, 644), (516, 694), (520, 742)], 4., 1.2, vien=(0, 8)); return
    hx = HX + 34; h2 = HX - 34; chan(s, (h2, HY), (h2 + c2[0], HY + c2[1]), g2)                                     # chân xa
    if tay != 'om': ong(s, [(wx, wy), (wx - 26 * ho - 30 * d, wy + 88), (wx - 28 * ho - 74 * d, wy + 168 - 14 * abs(d))], 28, 22, True, 1)
    p, v = THAN[ai]; s.h(p, 4., 1.8, vien=v); s.l([(462, 742), (469, 751), (478, 742)], 3.6, 1., .5)
    chan(s, (hx, HY), (hx + c1[0], HY + c1[1]), g1, bo=2 if kieu == 'di' or i < .4 else 3)                                    # chân gần
    if tay == 'cam': ong(s, [(vx, vy), (vx + 2, vy + 104), (vx - 84, vy + 124), (392, 640)], 28, 21, True, 1)                              # tay cầm ly đưa ra trước
    elif tay == 'om': ong(s, [(wx, wy), (wx - 12, wy + 100), (wx + 30, wy + 170)], 28, 21, True, 1); ong(s, [(vx, vy), (vx + 26, vy + 104), (vx - 40, vy + 176)], 28, 21, True, 1)       # hai tay đặt trên đùi
    elif tay == 'chong': ong(s, [(vx, vy), (vx + 92, vy + 70), (vx + 40, vy + 150)], 28, 21, True, 1)                                           # chống nạnh
    else: ong(s, [(vx, vy), (vx + 26 * ho + 30 * d, vy + 88), (vx + 24 * ho + 74 * d, vy + 168 - 14 * abs(d))], 28, 22, True, 1)
def gy(tu): return HY + BAN + (172 if tu[0] != 'ngoi' else 178 - 83 * tu[1])        # mặt đất trong khung vẽ
@functools.lru_cache(None)
def meo(tu=('ngoi', 0, ''), lat=True, **k):
    meo_gao.than = lambda s: than(s, 'meo', tu); a = anh(meo_gao.ve(**k)); return a[:, ::-1] if lat else a
@functools.lru_cache(None)
def cho(tu=('ngoi', 0, ''), lat=False, **k): cho_may.than = lambda s: than(s, 'cho', tu); a = anh(cho_may.ve(**{'le': 0, **k})); return a[:, ::-1] if lat else a
@functools.lru_cache(None)
def cho_lung(i):                                                                  # chó nhìn từ phía sau
    from cho_net_heo import Cho
    s = Cho(47); X = cho_may.X; than(s, 'cho', ('lung', i, '')); s.h(X([(480, 920), (390, 905), (322, 870), (280, 790), (246, 690), (228, 600), (220, 500), (222, 420), (252, 338), (310, 294), (370, 264), (450, 255), (530, 264), (592, 300), (640, 364), (672, 460), (682, 560), (690, 680), (676, 780), (640, 856), (570, 902)]), 4., 1.7)
    s.h(X([(256, 338), (200, 384), (150, 450), (102, 538), (112, 578), (150, 622), (190, 606), (226, 540), (262, 450)]), 4., 1.6); s.h(X([(640, 364), (690, 384), (716, 440), (752, 520), (770, 570), (750, 620), (716, 606), (676, 540), (642, 452)]), 4., 1.6); s.quet(X([(380, 800), (460, 830), (560, 800)]), 16, 16, 1); return anh(s)
if __name__ == '__main__':
    from PIL import Image
    L = [meo(('di', i, 'cam')) for i in (0, 2, 4, 6, 8)] + [meo(('ngoi', n, 'cam')) for n in (0, .5, 1)] + [cho(('ngoi', 1, 'om')), cho(('ngoi', 0, ''))] + [cho(('di', 1, '')), cho(('di', 4, '')), cho_lung(0), cho_lung(3), meo(('ngoi', 0, 'chong'))]
    A = Image.new('RGB', (2000, 1230), 'white')
    for i, a in enumerate(L): q = Image.fromarray(np.ascontiguousarray(a)).resize((400, 400)); A.paste(q, (i % 5 * 400, i // 5 * 410), q)
    A.save(sys.argv[1])

"""Con chó riêng, bản vẽ tay: bút chì + chì màu trên giấy. python3 cho_ve_tay.py"""
import cv2, numpy as np
from PIL import Image
import cho_dung, cho_rieng
from cho_non import Ve, Z, TR
CHI = (52, 50, 54); WW, HH = 800 * Z, 1200 * Z
class Tay(Ve):
    def q(s, p, j, soft=True): return Ve.q(s, p, j * 1.7 if j else 0, soft)
    def l(s, p, w=5., c=CHI, j=.8, soft=True, vot=0.):           # phác 2-3 lượt, lượt sau lệch lượt trước
        c = CHI if max(c) < 40 else c; n = 3 if w > 4.5 else 2 if w > 3 else 1; P = np.array(p, float)
        for i in range(n):
            o = P + s.r.normal(0, .9 + .5 * i, 2) + (np.linspace(-1, 1, len(P))[:, None] * s.r.normal(0, 1.1, 2)); g = tuple(int(x + (150 - x) * (0, .3, .45)[i]) for x in c); T = s.q(o, j + .35, soft); m = len(T); t = np.linspace(0, 1, m); k = np.arange(0, m + 14, 14); v = w * (.62, .4, .3)[i] * Z * np.interp(np.arange(m), k, s.r.uniform(.55, 1.3, len(k))) * np.minimum(1, 5 * np.minimum(t + .06, 1 - t + .04)); d = s.r.random() * .5
            for h, (a, b, x) in enumerate(zip(T, T[1:], v)):
                if i and d < h / m < d + .22: continue                                    # nhấc bút giữa chừng
                cv2.line(s.a, tuple(int(e * 16) for e in a), tuple(int(e * 16) for e in b), (*g, 255), max(1, round(x)), cv2.LINE_AA, 4)
    def to(s, q, c):                                             # tô chì màu: nền nhạt + gạch chéo, hơi lệch viền
        m = np.zeros(s.a.shape[:2], 'uint8'); cv2.fillPoly(m, [np.round(q).astype(np.int32)], 255); s.a[m > 0] = (*TR, 255)
        if min(c) > 238: return
        x0, y0 = q.min(0); x1, y1 = q.max(0); m2 = np.zeros_like(m); cv2.fillPoly(m2, [np.round(q + s.r.normal(0, 3, 2)).astype(np.int32)], 255); m2[s.a[..., 3] == 0] = 0; L = s.a.copy(); c = np.array(c, float); L[..., :3] = (c * .5 + 127).astype('uint8'); L[..., 3] = 255
        g = (-.95 if c[0] > 180 and c[1] < 90 else -.6) + s.r.normal(0, .06); u = np.array((np.cos(g), np.sin(g))); n = np.array((-u[1], u[0])); C = np.array(((x0 + x1) / 2, (y0 + y1) / 2)); D = np.hypot(x1 - x0, y1 - y0) / 2 + 20
        for lan in range(2):
            v = -D
            while v < D:
                t = -D + s.r.uniform(-60, 0)
                while t < D: e = s.r.uniform(70, 170); a = C + u * t + n * (v + s.r.normal(0, 3)); b = C + u * (t + e) + n * (v + s.r.normal(0, 5)); z = np.clip(c * s.r.uniform(.82, 1.0) + s.r.uniform(0, 46), 0, 255); cv2.line(L, tuple(int(i) for i in a), tuple(int(i) for i in b), (*map(int, z), 255), int(s.r.integers(4, 9)), cv2.LINE_AA); t += e * .8
                v += s.r.uniform(8, 13)
        s.a[m2 > 0] = L[m2 > 0]
    def f(s, p, c, j=.4, soft=True): s.to(s.q(list(p) + [p[0]], j, soft), c)
    def c(s, x, y, r, m, day=-1):
        if day != -1 or r < 12: return Ve.c(s, x, y, r, CHI if max(m) < 40 else m, day)
        Ve.c(s, x, y, r, (70, 68, 72)); [s.l([(x + (r / Z) * .8 * np.cos(a), y + (r / Z) * .8 * np.sin(a)), (x - (r / Z) * .8 * np.cos(a + .5), y - (r / Z) * .8 * np.sin(a + .5))], 3.4, (30, 29, 32), .3, False) for a in s.r.uniform(0, 3.14, 9)]
def kin(s, p, w=6, j=.7, c=TR): q = s.q(p, j * .6); s.to(q, c); s.l(p, w, j=j * .6)
def nhieu(r, sh, g): a = cv2.GaussianBlur(r.normal(0, 1, sh).astype(np.float32), (0, 0), g); return a / a.std()
if __name__ == '__main__':
    cho_dung.kin = cho_rieng.kin = kin; cho_rieng.Ve = Tay; cho_dung.TR = TR; s = Tay(5, WW, HH)
    s.a[:] = 0; cho_dung.than(s, dom=cho_rieng.dom); cho_rieng.dau_moi(s)
    r = np.random.default_rng(2); sh = s.a.shape[:2]; a = s.a[..., 3:].astype(np.float32) / 255; c = s.a[..., :3].astype(np.float32); g = nhieu(r, sh, 1.5) * .6 + nhieu(r, sh, .8) * .4; muc = 1 - c.min(2) / 255   # hạt giấy ăn vào chì
    k = np.clip(1.02 - np.clip(g - .15 - muc * .75, 0, 1) * 1.1, .12, 1)[..., None]
    giay = np.array((246, 242, 232), np.float32) + (nhieu(r, sh, 1.1) * 2.2 + nhieu(r, sh, 90) * 3)[..., None]; con = giay + 5                       # thân để màu giấy
    hinh = con * (c / 255 * k + (1 - k)); bong = Tay(9, WW, HH); [bong.l([(x, 1108 + d), (x + e, 1106 + d)], 3, (140, 138, 140), .8, False) for x, d, e in ((228, 8, 330), (250, 16, 350), (300, 24, 260), (210, 12, 180))]
    b = bong.a[..., 3:] / 255. * .75; nen = giay * (1 - b) + giay * (bong.a[..., :3] / 255.) * b; ra = nen * (1 - a) + hinh * a; Image.fromarray(ra.clip(0, 255).astype('uint8')).crop((100 * Z, 150 * Z, 720 * Z, 1160 * Z)).save('cho-ve-tay.png')
    t = np.dstack([hinh.clip(0, 255), a * 255]).astype('uint8'); y, x = np.nonzero(t[..., 3]); Image.fromarray(np.pad(t[y.min():y.max() + 1, x.min():x.max() + 1], ((50, 50), (50, 50), (0, 0)))).save('cho-ve-tay-trong-suot.png')

"""Khung cảnh cùng cây bút với nhân vật: nét đen mảnh run, nảy gai, bóng quẹt bậy, chữ viết tay, để trắng."""
import cv2, numpy as np
from mat_to import Ve
from ve import cat
CHU = {'A': [[(0, 1), (.48, 0), (1, 1)], [(.2, .64), (.84, .62)]], 'B': [[(0, 0), (0, 1)], 'c', [(0, 0), (.75, .08), (.72, .42), (.05, .5)], 'c', [(.05, .5), (.92, .6), (.82, .96), (0, 1)]], 'C': ['c', [(.95, .16), (.55, -.02), (.08, .3), (.1, .76), (.5, 1.02), (.98, .84)]],
 'D': [[(0, 0), (0, 1)], 'c', [(0, 0), (.7, .08), (1, .5), (.66, .95), (0, 1)]], 'E': [[(.9, 0), (0, 0), (0, 1), (.95, 1)], [(0, .5), (.7, .48)]], 'G': ['c', [(.95, .16), (.55, -.02), (.08, .3), (.1, .76), (.5, 1.02), (.95, .82)], [(.95, .86), (.95, .54), (.6, .54)]], 'H': [[(0, 0), (0, 1)], [(.92, 0), (.92, 1)], [(0, .5), (.92, .48)]],
 'I': [[(.4, 0), (.4, 1)]], 'K': [[(0, 0), (0, 1)], [(.88, 0), (.04, .55), (.95, 1)]], 'L': [[(0, 0), (0, 1), (.85, 1)]], 'M': [[(0, 1), (.06, 0), (.5, .62), (.94, 0), (1, 1)]], 'N': [[(0, 1), (0, 0), (.92, 1), (.92, 0)]], 'O': ['c', [(.5, 0), (.06, .3), (.1, .76), (.52, 1), (.94, .7), (.9, .24), (.46, .01)]],
 'R': [[(0, 1), (0, 0)], 'c', [(0, 0), (.8, .06), (.8, .42), (.04, .52)], [(.34, .52), (.95, 1)]], 'T': [[(0, .02), (1, 0)], [(.5, 0), (.48, 1)]], 'U': ['c', [(0, 0), (.02, .7), (.45, 1), (.88, .72), (.92, 0)]], 'Y': [[(0, 0), (.48, .5), (1, 0)], [(.48, .5), (.46, 1)]], '2': ['c', [(.05, .22), (.45, -.02), (.86, .24), (.5, .66), (.02, 1)], [(.02, 1), (.92, .98)]],
 '4': [[(.7, 1), (.66, 0), (0, .66), (.95, .66)]], '5': [[(.85, 0), (.14, 0), (.08, .44)], 'c', [(.08, .44), (.6, .36), (.92, .68), (.6, 1), (.04, .92)]], '0': ['c', [(.5, 0), (.1, .3), (.12, .76), (.5, 1), (.84, .7), (.82, .24), (.46, .01)]], '9': ['c', [(.86, .3), (.5, .54), (.1, .3), (.45, 0), (.86, .2), (.8, .7), (.5, 1)]], '/': [[(.8, 0), (.1, 1)]], '.': [[(.1, .95), (.2, 1)]], '?': ['c', [(.05, .2), (.45, -.02), (.86, .22), (.45, .6), (.44, .72)], [(.44, .95), (.46, 1)]]}
CHU['6'] = ['c', [(.8, .02), (.3, .3), (.06, .7), (.4, 1.02), (.86, .76), (.56, .48), (.1, .66)]]; CHU.update(P=[[(0, 1), (0, 0)], 'c', [(0, 0), (.85, .08), (.82, .46), (.04, .56)]], S=['c', [(.9, .14), (.5, -.02), (.1, .2), (.3, .46), (.75, .6), (.86, .86), (.45, 1.02), (.04, .86)]], V=[[(0, 0), (.48, 1), (.96, 0)]], X=[[(0, 0), (.95, 1)], [(.92, 0), (.02, 1)]], **{'1': [[(.2, .22), (.52, 0), (.5, 1)]], '3': ['c', [(.08, .1), (.6, -.02), (.8, .24), (.36, .48)], 'c', [(.36, .48), (.9, .6), (.7, .98), (.05, .92)]]})
CHU['Q'] = CHU['O'] + [[(.6, .74), (1, 1.1)]]; CHU['Đ'] = CHU['D'] + [[(-.2, .5), (.4, .48)]]
DAU = {'`': [(.28, -.34), (.58, -.16)], "'": [(.42, -.14), (.72, -.36)], '^': [(.2, -.1), (.48, -.3), (.78, -.1)], '_': [(.44, 1.2), (.5, 1.24)], '+': [(.9, .14), (1.16, .06), (1.1, -.14)], '~': [(.34, -.3), (.58, -.32), (.5, -.14)], '=': [(.16, -.14), (.36, -.3), (.6, -.16), (.82, -.32)]}      # ~ hỏi, = ngã
class Canh(Ve):
    def __init__(s, seed, W=1080, H=1920): s.r = np.random.default_rng(seed); s.d = np.zeros((H, W), np.float32); s.m = np.zeros((H, W), 'uint8'); s.c = np.full((H, W, 3), 255, np.float32); s.van = cv2.GaussianBlur(np.random.default_rng(1).normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.2, sigmaY=22)
    def l(s, p, w=3.2, k=1., j=1.6, soft=True, vot=0.):
        q = s.pts(p, j, soft); n = len(q); t = np.linspace(0, 1, n); u = np.arange(0, n + 9, 9); ww = w * np.interp(np.arange(n), u, s.r.uniform(.72, 1.2, len(u))) * (1 - vot + vot * np.minimum(1, 3.2 * np.minimum(t + .06, 1 - t)))
        a = np.maximum(q.min(0) - 12, 0).astype(int); b = np.minimum(q.max(0) + 12, s.d.shape[::-1]).astype(int)
        if (b <= a).any(): return
        L = np.zeros((b[1] - a[1], b[0] - a[0]), 'uint8'); g = np.round((q - a) * 16).astype(int)
        for c, e, v in zip(g, g[1:], ww): cv2.line(L, tuple(map(int, c)), tuple(map(int, e)), 255, max(1, int(round(v))), cv2.LINE_AA, 4)
        R = s.d[a[1]:b[1], a[0]:b[0]]; np.maximum(R, L / 255. * k, out=R)
    def den(s, p, k=1., j=1.5): L = np.zeros(s.d.shape, 'uint8'); cv2.fillPoly(L, [np.round(s.pts(list(p) + [p[0]], j)).astype(np.int32)], 255, cv2.LINE_AA); s.d = np.maximum(s.d, L / 255. * k)
    def to(s, p, mau, soft=False, lech=(7, 6)):                  # tô màu lệch nét một chút, có vân sáp
        L = np.zeros(s.d.shape, 'uint8'); cv2.fillPoly(L, [np.round(s.pts(list(p) + [p[0]], 2., soft) + lech).astype(np.int32)], 255, cv2.LINE_AA); s.m = np.maximum(s.m, L); a = (L / 255.)[..., None]; s.c = s.c * (1 - a) + a * np.clip(np.array(mau, np.float32) + 34 * s.van[..., None], 0, 255)
    def h(s, p, w=3.4, j=1.8, soft=False, mau=None):             # hình kín, che phía sau
        q = [np.round(cat(list(p) + [p[0]]) if soft else np.array(p)).astype(np.int32)]; cv2.fillPoly(s.d, q, 0., cv2.LINE_AA); cv2.fillPoly(s.m, q, 255); cv2.fillPoly(s.c, q, (255, 255, 255)); mau and s.to(p, mau, soft)
        if soft: s.v(list(p) + [p[0]], w, j)
        else:                                                    # từng cạnh một, lố góc như vẽ vội
            for a, b in zip(p, list(p[1:]) + [p[0]]): a, b = np.array(a, float), np.array(b, float); e = (b - a) / (np.hypot(*(b - a)) + 1e-6); c = (a + b) / 2 + s.r.normal(0, 1 + np.hypot(*(b - a)) * .006, 2); s.v([a - e * s.r.uniform(0, 7), c, b + e * s.r.uniform(0, 9)], w, j)
    def n(s, p, w=3., j=1.6, soft=True): s.v(p, w, j, soft)
    def gach(s, p, goc=2.2, buoc=11, w=2.2, k=1.):                # quẹt bóng zíc zắc trong vùng p
        M = np.zeros(s.d.shape, 'uint8'); cv2.fillPoly(M, [np.round(np.array(p)).astype(np.int32)], 1); P = np.array(p, float); e = np.array([np.cos(goc), np.sin(goc)]); n = np.array([-e[1], e[0]]); a, b = (P @ n).min(), (P @ n).max(); lo, hi = (P @ e).min(), (P @ e).max(); t = np.arange(lo, hi, 4); Z = []; H, W = M.shape
        for i, u in enumerate(np.arange(a + buoc / 2, b, buoc)):
            q = u * n + t[:, None] * e; x, y = np.round(q).astype(int).T; ok = (x >= 0) & (y >= 0) & (x < W) & (y < H); ok[ok] = M[y[ok], x[ok]] > 0; z = np.nonzero(ok)[0]
            if len(z) < 2: continue
            c = [q[z[0]] + e * s.r.normal(0, 6) + n * s.r.normal(0, 2), q[z[-1]] + e * s.r.normal(0, 7) + n * s.r.normal(0, 2)]; Z += c[::1 if i % 2 else -1]
            if s.r.random() < .13 and len(Z) > 2: s.l(Z, w, k, 1.3, False); Z = []
        len(Z) > 1 and s.l(Z, w, k, 1.3, False)
    def chu(s, t, x, y, z, w=4., nen=False):                     # chữ viết tay, x là tâm, y là đỉnh; dấu ghi sau chữ
        T = []; 
        for c in t: T[-1:] = [T[-1] + c] if c in DAU else [*T[-1:], c]
        r = [z * (.34 if c[0] in ' I.' else .8 if c[0] == 'M' else .64) for c in T]; tong = sum(r) + z * .16 * (len(T) - 1); X = x - tong / 2
        if nen: b = z * .42; cv2.fillPoly(s.d, [np.round(cat([(X - b, y - b), (x, y - b * 1.4), (X + tong + b, y - b), (X + tong + b * 1.3, y + z / 2), (X + tong + b, y + z + b), (x, y + z + b * 1.2), (X - b, y + z + b), (X - b * 1.3, y + z / 2), (X - b, y - b)])).astype(np.int32)], 0.)
        for c, q in zip(T, r):
            dy, g, k = s.r.normal(0, z * .035), s.r.normal(0, .05), s.r.uniform(.93, 1.06); R = lambda p: [(X + (u * np.cos(g) - (v - .5) * np.sin(g)) * (z * .5 if c[0] == 'I' else q) * k, y + dy + z / 2 + (u * np.sin(g) + (v - .5) * np.cos(g)) * z * k) for u, v in p]; m = False
            for p in CHU.get(c[0], []):
                if p == 'c': m = True; continue
                s.l(R(p), w, 1., z * .012, m); m = False
            for d in c[1:]: s.l(R([(a, b - (.24 if d in "`'~=" and '^' in c else 0)) for a, b in DAU[d]]), w, 1., z * .01, d == '+' or d in '~=')
            X += q + z * .16
    def rgba(s): d = np.clip((s.d - .5) * 2.2 + .5, 0, 1); a = np.maximum(d, s.m / 255.); return np.dstack([s.c * (1 - d)[..., None] + 12 * d[..., None], a * 255]).clip(0, 255).astype('uint8')

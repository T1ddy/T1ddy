"""Bộ đồ nghề: nét mực run tay, hộp 3D xiên, con rối, máy quay."""
import sys, glob, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../ve-tay-chan')
from ve import curve
from phong_tro import man
W, H, M = 1080, 1920, 170; CW, CH = W + 2 * M, H + 2 * M; INK = (10, 8, 8); TOP = 120
sm = lambda x: (lambda u: u * u * (3 - 2 * u))(np.clip(x, 0, 1)); ez = lambda f, a, b: float(sm((f - a) / (b - a)))
def spring(f, t, w=.5, d=.16): x = f - t; return 0. if x < 0 else 1 - np.exp(-d * x) * np.cos(w * x)
class Ink:
    def __init__(s, seed, bg): s.r = np.random.default_rng(seed); s.a = np.full((CH, CW, 3), bg, 'uint8')
    def path(s, p, soft, wob):
        p = [np.array(q, float) for q in p]
        c = curve(p, 22) if soft else np.vstack([np.linspace(a, b, max(3, int(np.hypot(*(b - a)) / 9)), endpoint=False) for a, b in zip(p, p[1:])] + [p[-1][None]])
        n = len(c); return c + np.stack([np.convolve(s.r.normal(0, 1, n + 14), np.ones(15) / 15, 'valid') for _ in 'xy'], 1) * wob * 2.3 + M
    def ink(s, p, w, c, taper):
        n = len(p); v = np.convolve(s.r.normal(0, 1, n + 30), np.ones(31) / 31, 'valid') * 1.7; t = np.linspace(0, 1, n); q = w * (1 + np.clip(v, -.42, .5)) * (np.minimum(1, 5 * np.minimum(t, 1 - t) + .15) if taper else 1); p = p * 16
        for i in range(n - 1): cv2.line(s.a, tuple(map(int, p[i])), tuple(map(int, p[i + 1])), c, max(1, round(q[i])), cv2.LINE_AA, 4)
    def l(s, p, w=11, c=INK, soft=True, taper=False, wob=1.4): s.ink(s.path(p, soft, wob), w, c, taper)
    def f(s, p, c, w=11, soft=False, wob=1.4):
        q = s.path(list(p) + [p[0]], soft, wob); cv2.fillPoly(s.a, [np.round(q).astype(int)], c, cv2.LINE_AA); w and s.ink(q, w, INK, False)
    def o(s, x, y, rx, ry, c, w=9): s.f([(x + rx * np.cos(t), y + ry * np.sin(t)) for t in np.linspace(0, 6.283, 13)[:-1]], c, w, True, 1)
    def shade(s, p, k=.72):
        m = np.zeros((CH, CW), 'uint8'); cv2.fillPoly(m, [np.round(np.array(curve(p + [p[0]], 14)) + M).astype(int)], 255, cv2.LINE_AA); a = m[..., None] / 255. * (1 - k); s.a = (s.a * (1 - a)).astype('uint8')
    def glow(s, p, c=(255, 220, 110), k=.25):
        m = np.zeros((CH, CW), 'uint8'); cv2.fillPoly(m, [np.round(np.array(p, float) + M).astype(int)], 255, cv2.LINE_AA); a = m[..., None] / 255. * k; s.a = (s.a * (1 - a) + np.array(c) * a).astype('uint8')
class Iso:                                                       # nhìn xiên từ trên cao
    def __init__(s, k, ox, oy, z=.86): s.k, s.ox, s.oy, s.z = k, ox, oy, z
    def P(s, u, v, w=0): return (s.ox + .9 * u - .9 * v, s.oy + .42 * u + .44 * v - s.z * w)
    def box(s, u, v, w, du, dv, dw, c, lw=11):
        P, d = s.P, lambda k: tuple(int(x * k) for x in c)
        s.k.f([P(u, v + dv, w), P(u + du, v + dv, w), P(u + du, v + dv, w + dw), P(u, v + dv, w + dw)], d(.78), lw)
        s.k.f([P(u + du, v, w), P(u + du, v + dv, w), P(u + du, v + dv, w + dw), P(u + du, v, w + dw)], d(.6), lw); s.k.f([P(u, v, w + dw), P(u + du, v, w + dw), P(u + du, v + dv, w + dw), P(u, v + dv, w + dw)], c, lw)
# ---------- con rối
Q = .7
J = {'quau': dict(L=((508, 612), (382, 820)), R=((1232, 680), (1313, 842)), foot=(870, 1430), waist=1080, mouth=(835, 770, 380, 260)), 'cuoi': dict(L=((537, 682), (392, 888)), R=((1143, 706), (1235, 873)), foot=(858, 1475), waist=1060, mouth=(845, 730, 260, 170))}
SP = {}
def sprite(n):                                                   # tách sẵn: thân, tay trái, tay phải
    if n in SP: return SP[n]
    b = 'quau' if n == 'quau' else 'cuoi'; a = np.asarray(man(f'{HERE}/../ve-tay-chan/bua-{b}-trong-suot.png', Q)).copy(); g = dict(J[b])
    if n in ('lung', 'chu'):
        h, w = a.shape[:2]; cx = int(850 * Q)
        if n == 'lung':                                          # lưng: xoá mặt, soi gương nửa trái cho cân
            y, x = np.mgrid[0:h, 0:w] / Q; ins = cv2.erode(cv2.morphologyEx((a[..., 3] > 128).astype('uint8'), cv2.MORPH_OPEN, np.ones((25, 25))), np.ones((17, 17))) > 0; a[ins & (y < 1020) & (y > 370), :3] = 255
            m = a[:, :cx][:, ::-1]; a[:, cx:] = 0; a[:, cx:cx * 2] = m[:, :w - cx]; g['R'] = tuple((1700 - X, Y) for X, Y in g['L'])
        im = Image.fromarray(a); d = ImageDraw.Draw(im); p = lambda q: [(X * Q, Y * Q) for X, Y in curve(q)]
        if n == 'chu':                                           # ông chủ: nón xanh, ria mép
            q = p([(640, 446), (664, 352), (740, 300), (840, 286), (940, 300), (1020, 356), (1050, 440), (1120, 470), (1100, 496), (840, 470), (600, 492), (640, 446)]); d.polygon(q, fill=(52, 132, 84, 255)); d.line(q, fill=INK, width=10)
            for sg in (-1, 1): q = p([(845, 628), (845 + sg * 60, 606), (845 + sg * 130, 640), (845 + sg * 170, 600), (845 + sg * 120, 672), (845 + sg * 50, 660), (845, 640)]); d.polygon(q, fill=INK)
        a = np.asarray(im)
    a = a.astype(np.float32).copy(); a[..., :3] *= a[..., 3:] / 255; h, w = a.shape[:2]; y, x = np.mgrid[0:h, 0:w] / Q; body, arms = a.copy(), {}
    for k, sg in (('L', -1), ('R', 1)):
        p0, p1 = (np.array(v, float) for v in g[k]); e = (p1 - p0) / np.hypot(*(p1 - p0)); nn = np.array([e[1], -e[0]]); nn *= np.sign(nn[0]) * sg; d = (x - p0[0]) * nn[0] + (y - p0[1]) * nn[1]
        far = (sg * (x - p1[0]) > 125) & (y < 1145); m = (sg * (x - p0[0]) > -4) & (((d > 0) & (y < p1[1] + 14)) | far)
        arm = a * m[..., None]; body[m] = 0; J0 = (p0 + p1) / 2; L = np.hypot(*(p1 - p0)); t = (x - p0[0]) * e[0] + (y - p0[1]) * e[1]
        lid = (d <= 1) & (d > -46) & (t > 10) & (t < L - 10); arm[lid] = 255                       # nắp trắng che khớp
        line = np.zeros((h, w), 'uint8'); cv2.line(line, tuple((p0 * Q).astype(int)), tuple((p1 * Q).astype(int)), 255, 7, cv2.LINE_AA); la = line[..., None] / 255.; body = body * (1 - la) + np.array([*INK, 255]) * la
        arms[k] = (arm.astype(np.float32), J0)
    SP[n] = (body.astype(np.float32), arms, g); return SP[n]
def pose(n, L=0, R=0, sl=0, sr=0, lean=0, mouth=0, wob=0, t=0):  # góc tay, nhấc chân, nghiêng, há miệng, rung bụng
    b, arms, g = sprite(n); o = b.copy(); h, w = o.shape[:2]
    for k, ang, sg in (('L', L, 1), ('R', R, -1)):
        m, (jx, jy) = arms[k]; A = cv2.getRotationMatrix2D((jx * Q, jy * Q), -ang * sg, 1); o = over(o, cv2.warpAffine(m, A, (w, h), flags=cv2.INTER_LINEAR)) if ang else over(o, m)
    if not (sl or sr or lean or mouth or wob): return o
    y, x = np.mgrid[0:h, 0:w].astype(np.float32) / Q; X, Y = x + lean * (g['foot'][1] - y) + wob * np.sin(y / 170 + t) * sm((y - 300) / 500), y.copy(); Y += (sl * (x < g['foot'][0]) + sr * (x >= g['foot'][0])) * sm((y - g['waist'] - 40) / 170)
    if mouth: cx, cy, rx, ry = g['mouth']; r = np.clip(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2, 0, 1); m = 1 - mouth * (1 - r) ** 2; X, Y = cx + (X - cx) * m, cy + (Y - cy) * m
    return cv2.remap(o, (X * Q).astype(np.float32), (Y * Q).astype(np.float32), cv2.INTER_LINEAR, borderValue=0)
def put(c, s, n, x, y, k=.4, top=1., bot=1., hh=1., rot=0, sq=0):  # (x,y) là chỗ đứng; top/bot phóng đầu/chân để ra góc nhìn cao hay thấp
    fx, fy = J['quau' if n == 'quau' else 'cuoi']['foot']; h, w = s.shape[:2]; wf, hf = w / Q, h / Q; q = []
    for X, Y in ((0, 0), (wf, 0), (wf, hf), (0, hf)):
        z = top + (bot - top) * Y / fy; dx, dy = (X - fx) * k * z * (1 + sq * .6), (Y - fy) * k * hh * (1 - sq); r = np.radians(rot); q.append((x + M + dx * np.cos(r) - dy * np.sin(r), y + M + dx * np.sin(r) + dy * np.cos(r)))
    m = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), np.float32(q)); return over(c, cv2.warpPerspective(s, m, (CW, CH), flags=cv2.INTER_AREA, borderValue=0))
def over(c, l):
    k = 1 - l[..., 3:] / 255; o = c * k; o[..., :3] += l[..., :3]
    if c.shape[2] == 4: o[..., 3:] += l[..., 3:]
    return o
def shadow(c, x, y, rx, ry, k=.4): m = np.zeros((CH, CW), np.float32); cv2.ellipse(m, (int(x + M), int(y + M)), (max(1, int(rx)), max(1, int(ry))), 0, 0, 360, k, -1, cv2.LINE_AA); return c * (1 - m[..., None])
FP = [p for p in glob.glob('/root/.claude/skills/**/BeVietnamPro-ExtraBold.ttf', recursive=True) + glob.glob('/root/.claude/plugins/**/BeVietnamPro-ExtraBold.ttf', recursive=True) + glob.glob(HERE + '/*.ttf')]
def font(z): return ImageFont.truetype(FP[0], z)
CA = {}
def label(txt, z=70, bg=(247, 240, 220), fg=INK, pad=26, bd=9):
    key = (txt, z, bg, fg, bd)
    if key not in CA:
        F = font(z); ls = txt.split('\n'); d = ImageDraw.Draw(Image.new('L', (9, 9))); lw = [d.textlength(q, font=F) for q in ls]; lh = int(z * 1.24); w, h = int(max(lw)) + pad * 2 + 24, lh * len(ls) + pad + 34
        im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = np.random.default_rng(len(txt)); e = lambda: r.uniform(-5, 5)
        if bg: p = [(12 + e(), 12 + e()), (w / 2, 10 + e()), (w - 12 + e(), 13 + e()), (w - 11 + e(), h / 2), (w - 13 + e(), h - 12 + e()), (w / 2, h - 11 + e()), (12 + e(), h - 13 + e()), (11 + e(), h / 2)]; d.polygon(p, fill=bg); d.line(p + p[:2], fill=INK, width=bd, joint='curve')
        for i, q in enumerate(ls): d.text(((w - lw[i]) / 2, 10 + pad / 2 + i * lh), q, font=F, fill=fg)
        a = np.asarray(im).astype(np.float32).copy(); a[..., :3] *= a[..., 3:] / 255; CA[key] = a
    return CA[key]
def stick(c, l, x, y, k=1., rot=0):                              # dán nhãn, (x,y) là tâm
    if k <= .01: return c
    h, w = l.shape[:2]; m = cv2.getRotationMatrix2D((w / 2, h / 2), -rot, k); m[:, 2] += (x - w / 2, y - h / 2); return over(c, cv2.warpAffine(l, m, (c.shape[1], c.shape[0]), flags=cv2.INTER_LINEAR, borderValue=0))
def camera(c, x=540, y=960, z=1., rot=0):                        # máy quay nhìn vào (x,y)
    m = cv2.getRotationMatrix2D((x + M, y + M), rot, z); m[:, 2] += (W / 2 - x - M, H / 2 - y - M); return cv2.warpAffine(c.astype(np.float32), m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

"""Con rối cho phim câm "Tô mì cuối": mèo meme, con đội nón, phòng trọ. Tự dựng một lần rồi cất vào tmp/."""
import os, sys, re, inspect
import numpy as np, cv2
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); VE = HERE + '/../ve-tay-chan'; TMP = HERE + '/tmp'
sys.path.insert(0, VE); os.makedirs(TMP, exist_ok=True)
INK = (13, 13, 15)


def premul(rgb, a): return np.dstack([(rgb * (a[..., None] / 255.)), a]).round().clip(0, 255).astype('uint8')


# ---------- mèo: lấy nét từ meo_meme.py, tách thành từng lớp để cử động
def build_cat():
    src = open(VE + '/meo_meme.py').read(); old = os.getcwd(), sys.argv; os.chdir(VE); sys.argv = ['x', 'hai-chan']; ns = {}
    exec(src[:src.index('# ---- nét gạch sau lưng')].replace('S = 3', 'S = 2'), ns)
    aura = src[src.index('for x, y, l in (('):src.index('# ---- thân ----')]
    head = src[src.index('# ---- đầu ----'):src.index('out = big.resize')]
    body = src[src.index('def hai_chan():'):src.index('def bon_chan():')].split('\n')[1:]
    body = [l[4:] for l in body if l.strip()]
    i = [k for k, l in enumerate(body) if l.startswith('part([')]            # đuôi, thân, tay trái, tay phải
    leg = next(k for k, l in enumerate(body) if l.startswith('for leg'))
    belly = next(k for k, l in enumerate(body) if l.startswith('ink([(392, 1030)'))
    toes = body[belly - 1]
    split = lambda n: toes.replace('((240, 1034), (262, 1036), (542, 1036), (564, 1034))', n)
    code = dict(tail=body[i[0]:leg], legs=body[leg:i[1]], torso=body[i[1]:i[2]] + body[belly:], armL=[body[i[2]], split('((240, 1034), (262, 1036))')],
                armR=body[i[3]:belly - 1] + [split('((542, 1036), (564, 1034))')], head=[aura, head])
    out = {}
    for seed in range(3):
        for name, c in code.items():
            ns['SIL'].clear(); ns['big'] = Image.new('RGB', (1340 * 2, 1880 * 2), 'white'); ns['D'] = ImageDraw.Draw(ns['big'])
            ns['paste'] = lambda *a: None; ns['DY'] = 0; ns['random'].seed(seed * 10 + 3)
            exec('\n'.join(c), ns)
            m = Image.new('L', ns['big'].size, 0); d = ImageDraw.Draw(m)
            G = list(ns['SIL']) + ([(ns['face'], ns['earR'][::-1], ns['top'][::-1], ns['earL'][::-1])] if name == 'head' else [])
            for g in G: d.polygon([(x * 2, y * 2) for q in g for x, y in ns['curve'](q)], fill=255)
            z = (1340, 1880); rgb = np.asarray(ns['big'].resize(z, Image.LANCZOS)).astype(float); s = np.asarray(m.resize(z, Image.LANCZOS)).astype(float)
            a = np.maximum(s, 255 - rgb.min(2)); L = a[..., None] / 255
            out[f'{name}{seed}'] = np.dstack([(rgb - 255 * (1 - L)).clip(0, 255), a]).round().astype('uint8')
    os.chdir(old[0]); sys.argv = old[1]; return out


def build_hat():
    a = np.asarray(Image.open(HERE + '/non.png').convert('RGB')).copy(); m = np.zeros((a.shape[0] + 2, a.shape[1] + 2), 'uint8'); b = a.copy()
    cv2.floodFill(b, m, (2, 2), (0, 255, 0), (12,) * 3, (12,) * 3, cv2.FLOODFILL_FIXED_RANGE)
    for p in ((1010, 1150), (590, 1450)):                                      # nền kẹt giữa đuôi và chân
        if a[p[1], p[0]].min() > 240 and p != (1010, 1150): cv2.floodFill(b, m, p, (0, 255, 0), (12,) * 3, (12,) * 3, cv2.FLOODFILL_FIXED_RANGE)
    al = cv2.GaussianBlur(np.where(np.all(b == (0, 255, 0), 2), 0, 255).astype('uint8'), (3, 3), 0)
    return dict(hat=premul(a.astype(float), al.astype(float)))


def build_room():
    import phong_tro as pt
    s = inspect.getsource(pt.room); k = s.index('    # ghế nhựa đỏ'); prop = s[k:s.index('    return s')].split('\n')
    exec(s[:k] + '    return s\n', pt.__dict__); out = {}
    for seed in range(3):
        pt.rng = np.random.default_rng(5 + seed); out[f'room{seed}'] = cv2.resize(pt.room().a, (1080, 1920), interpolation=cv2.INTER_AREA)
        for name, l in (('stool', prop[1:2]), ('bowl', prop[2:3])):
            v = []
            for bg in (0, 255):
                pt.rng = np.random.default_rng(9 + seed); q = pt.Scene(); q.a[:] = bg; exec('\n'.join(x.strip() for x in l), {'s': q, 'f': q.fill, 'l': q.line, 'np': np})
                v.append(cv2.resize(q.a, (1080, 1920), interpolation=cv2.INTER_AREA).astype(float))
            a = 255 - (v[1] - v[0]).mean(2); out[f'{name}{seed}'] = np.dstack([v[0], a]).clip(0, 255).round().astype('uint8')[1300:1780, 0:300]
    return out


def load():
    p = TMP + '/rig.npz'
    if not os.path.exists(p): np.savez(p, **build_cat(), **build_hat(), **build_room())
    return dict(np.load(p))


# ---------- nét vẽ nhanh trên lớp RGBA
def curve(p, n=14):
    p = np.array(p, float); q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); t = np.linspace(0, 1, n, endpoint=False)[:, None]; o = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]): o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(o + [p[-1:]])


def stroke(im, p, w, col=INK, taper=.35, seed=0):
    c = curve(p); n = len(c); t = np.linspace(0, 1, n); q = w * (taper + (1 - taper) * np.sin(np.pi * np.clip(t * .8 + .1, 0, 1))) * (1 + .1 * np.sin(t * 19 + seed * 2.1)); c = c + np.c_[np.sin(t * 15 + seed * 2), np.sin(t * 13 + seed * 3)] * .9
    for a, b, k in zip(c, c[1:], q): cv2.line(im, tuple(np.int32(a * 16)), tuple(np.int32(b * 16)), (*col, 255), max(1, int(round(k))), cv2.LINE_AA, 4)


def poly(im, p, col): cv2.fillPoly(im, [np.int32(np.round(np.array(p) * 16))], (*col, 255), cv2.LINE_AA, 4)
mix = lambda a, b, t: np.array(a, float) * (1 - t) + np.array(b, float) * t


# ---------- mặt mèo: mắt, lông mày, miệng
P = lambda x, y: np.array([(x + 38) * 1.46, (y - 75) * 1.46 + 40])
R9 = np.array([[.988, -.156], [.156, .988]]) * 1.25 * 1.46
EL, ER = P(305, 354), P(543, 391)
def cat_face(im, gx=0, gy=0, lid=0, sad=0, big=1, mouth=0, seed=0, dark=False):
    """gx, gy: hướng liếc (-1..1). lid: 0 mở, 1 nhắm. sad: 0 lì, 1 bất lực. big: cỡ tròng. mouth: há miệng thở dài."""
    skin = (6, 6, 9) if dark else (255, 255, 255); line = (6, 6, 9) if dark else INK
    for side, C in ((0, EL), (1, ER)):
        T = lambda p: np.array(p, float) @ R9.T + C
        if side == 0: up, dn, rx, ry, ox = [(-68, -4), (-30, -35), (4, -38), (34, -28), (52, -12)], [(-60, 8), (-28, 38), (4, 43), (34, 35), (50, 0)], 28, 38, -4
        else: up, dn, rx, ry, ox = [(-76, -14), (-40, -42), (-5, -48), (26, -40), (42, -22)], [(-64, 2), (-34, 38), (-4, 46), (24, 38), (40, 0)], 35, 43, -10
        u, d = curve(up), curve(dn); eye = np.vstack([u, d[::-1]])
        m = np.zeros(im.shape[:2], 'uint8'); cv2.fillPoly(m, [np.int32(T(eye))], 255, cv2.LINE_AA)
        e = np.zeros_like(im); e[:] = (255, 255, 255, 255)
        c = np.array([ox + gx * 25, 1 + gy * 15]); k = big; an = np.linspace(0, 6.283, 40)
        poly(e, T(np.c_[c[0] + rx * k * np.cos(an) * (1 + .04 * np.sin(3 * an + seed)), c[1] + ry * k * np.sin(an)]), INK)
        for hx, hy, a, b in ((-.36, -.34, .15, .3), (.02, .55, .3, .12), (.42, .28, .07, .1)): poly(e, T(np.c_[c[0] + rx * k * (hx + a * np.cos(an)), c[1] + ry * k * (hy + b * np.sin(an))]), (255, 255, 255))
        top = mix(u, d, np.clip(lid, 0, 1)); poly(e, T(np.vstack([u + [0, -30], top[::-1]])), skin)
        w = m[..., None] / 255.; im[:] = (im * (1 - w) + e * w).astype('uint8')
        stroke(im, T(mix(up, dn, lid)), 17 if side == 0 else 19, line, .3, seed)
        if not dark:
            if lid > .12: stroke(im, T(np.array(up) + [0, -3]), 6, INK, .3, seed)
            stroke(im, T([dn[1], dn[2], dn[3]]), 5, INK, .1, seed)
            if side == 0: A, B, l1, l2 = [(-51, -50), (-23, -72), (7, -71), (38, -52)], [(-62, -44), (-28, -56), (6, -72), (36, -98)], [(-16, 72), (12, 62), (38, 48)], [(12, 82), (24, 72), (34, 58)]
            else: A, B, l1, l2 = [(-74, -36), (-46, -66), (-14, -82), (24, -82)], [(-66, -104), (-36, -84), (-8, -70), (24, -60)], [(-38, 54), (-12, 62), (6, 72)], [(-30, 50), (4, 58), (34, 60)]
            stroke(im, T(mix(A, B, sad)), 21 if side == 0 else 17, INK, .35, seed); stroke(im, T(l1), 9, INK, .3, seed); stroke(im, T(l2), 8, INK, .3, seed)
            if side == 0 and sad < .9:                                         # nếp nhăn lì giữa trán
                for q, w_ in (([(40, -103), (58, -76), (64, -44), (55, -12)], 24), ([(72, -72), (80, -50), (76, -30)], 11), ([(28, -82), (44, -66), (54, -54)], 8)): stroke(im, T(q), max(1, w_ * (1 - sad)), INK, .3, seed)
    if dark: return
    M = lambda q: [P(x, y + 6 * sad * abs(x - 385) / 60) for x, y in q]
    if mouth > .05:
        an = np.linspace(0, 6.283, 30); c = P(392, 656); poly(im, np.c_[c[0] + 30 * np.cos(an) * (.7 + .3 * mouth), c[1] + 26 * mouth * np.sin(an)], INK)
    else:
        stroke(im, M([(312, 652), (334, 641), (362, 648), (392, 642), (424, 642), (462, 652), (500, 650)]), 15, INK, .4, seed); stroke(im, M([(344, 667), (372, 676), (410, 668), (446, 672)]), 14, INK, .4, seed)


# ---------- mắt con đội nón
def hat_face(im, gx=0, gy=0, lid=0, seed=0):
    for up, dn, c, r, k in (([(214, 596), (247, 579), (287, 573), (317, 575), (330, 572)], [(222, 604), (240, 612), (284, 610), (310, 592), (318, 582)], (264, 590), 23, 25),
                            ([(484, 553), (517, 540), (550, 533), (600, 529), (643, 534), (668, 536)], [(500, 562), (530, 582), (560, 592), (600, 594), (636, 580), (656, 552)], (584, 556), 37, 46)):
        u, d = curve(up), curve(dn); n = min(len(u), len(d)); u, d = u[np.linspace(0, len(u) - 1, n).astype(int)], d[np.linspace(0, len(d) - 1, n).astype(int)]
        m = np.zeros(im.shape[:2], 'uint8'); cv2.fillPoly(m, [np.int32(np.vstack([u, d[::-1]]))], 255, cv2.LINE_AA); e = np.zeros_like(im); e[:] = (244, 238, 234, 255)
        cv2.circle(e, (int(c[0] + gx * k), int(c[1] + gy * r * .4)), r, (*INK, 255), -1, cv2.LINE_AA); cv2.circle(e, (int(c[0] + gx * k + r * .3), int(c[1] + gy * r * .4 - r * .3)), max(3, r // 6), (255, 255, 255, 255), -1, cv2.LINE_AA)
        L = .22 + .78 * lid; poly(e, np.vstack([u + [0, -30], mix(u, d, L)[::-1]]), (226, 178, 162) if lid > .3 else INK)
        w = m[..., None] / 255.; im[:] = (im * (1 - w) + e * w).astype('uint8'); stroke(im, mix(u, d, L if lid > .3 else 0)[::4], 12, INK, .5, seed); stroke(im, d[::4], 5, INK, .3, seed)

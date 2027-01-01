"""Đồ nghề vẽ cho kênh: cảnh nét mực có màu, nhân vật trắng đen, chữ viết tay."""
import functools, sys
from pathlib import Path
import cv2, numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent / 'ink'))
import canh_net, meo_cam, cho_may
from canh_net import Canh
from cho_net_heo import anh
VANG, DO, NGOC, NGOCD, KEM, TIEN, TIEND, DEN = (246, 196, 62), (222, 74, 52), (52, 158, 148), (38, 122, 118), (253, 240, 208), (150, 200, 120), (104, 160, 86), (52, 54, 62)
CHU = canh_net.CHU
CHU.update({'J': ['c', [(.8, 0), (.78, .7), (.45, 1.02), (.05, .8)]], 'W': [[(0, 0), (.24, 1), (.5, .35), (.76, 1), (1, 0)]], 'Z': [[(.05, .02), (.92, 0), (.04, 1), (.96, .98)]], 'F': [[(.9, 0), (0, 0), (0, 1)], [(0, .5), (.7, .48)]],
 '7': [[(.05, .02), (.9, 0), (.35, 1)]], '8': ['c', [(.5, .46), (.12, .24), (.46, 0), (.82, .22), (.5, .46), (.08, .74), (.46, 1.02), (.9, .74), (.5, .46)]], '$': canh_net.CHU['S'] + [[(.5, -.16), (.46, 1.18)]],
 '%': ['c', [(.2, 0), (.02, .16), (.2, .34), (.36, .16), (.2, 0)], [(.9, 0), (.1, 1)], 'c', [(.8, .66), (.62, .82), (.8, 1), (.98, .82), (.8, .66)]], ',': [[(.3, .92), (.2, 1.18)]], "'": [[(.4, -.02), (.36, .24)]], '!': [[(.4, 0), (.38, .68)], [(.38, .94), (.4, 1)]], '+': [[(.1, .5), (.8, .5)], [(.45, .16), (.45, .86)]], '=': [[(.1, .36), (.8, .36)], [(.1, .66), (.8, .66)]], '&': ['c', [(.95, 1), (.3, .34), (.44, 0), (.68, .2), (.1, .72), (.36, 1.02), (.9, .56)]], ':': [[(.3, .3), (.36, .34)], [(.3, .85), (.36, .9)]], '-': [[(.15, .52), (.8, .5)]]})
nho = functools.lru_cache(None)
_van = {}
class But(Canh):                                                 # như Canh nhưng vân giấy chỉ tính một lần
    def __init__(s, seed, W, H):
        s.r = np.random.default_rng(seed); s.d = np.zeros((H, W), np.float32); s.m = np.zeros((H, W), 'uint8'); s.c = np.full((H, W, 3), 255, np.float32)
        if (W, H) not in _van: _van[W, H] = cv2.GaussianBlur(np.random.default_rng(1).normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.2, sigmaY=22)
        s.van = _van[W, H]
    def chu(s, t, x, y, z, w=None):                              # chữ viết tay không dấu, x là tâm, y là đỉnh
        w = w or z * .125; X = x - wide(t, z) / 2
        for c in t:
            q = z * RONG.get(c, .64); dy, g, k = s.r.normal(0, z * .03), s.r.normal(0, .045), s.r.uniform(.94, 1.05); m = False; f = z * .5 if c in 'I1' else z * .64 if c in ',.:' else q
            for p in CHU.get(c, []):
                if p == 'c': m = True; continue
                s.l([(X + (u * np.cos(g) - (v - .5) * np.sin(g)) * f * k, y + dy + z / 2 + (u * np.sin(g) + (v - .5) * np.cos(g)) * z * k) for u, v in p], w, 1., z * .012, m); m = False
            X += q + z * .16
RONG = {' ': .34, 'I': .3, '.': .16, ',': .16, ':': .2, 'M': .8, 'W': .85, '1': .36}
def ring(x, y, rx, ry=None, n=18): ry = ry or rx; return [(x + rx * np.cos(t), y + ry * np.sin(t)) for t in np.linspace(0, 6.283, n + 1)[:-1]]
def wide(text, z): return sum(z * RONG.get(c, .64) + z * .16 for c in text) - z * .16

# ---------- nhân vật (trắng đen)
import cho_bam, meo_gao, meo_sua, cho_net_heo, coc_heo
@nho
def cat(nhin=(.55, 0.), mo=1., may=0., tai=0., to=1.): return anh(meo_cam.ve(nhin, (mo, mo), may, tai, to))
@nho
def dog(**k): return anh(cho_may.ve(**k))
@nho
def coach(nhin=(0, 0), mo=.8): return cho_bam.ve(nhin, mo)
@nho
def medic(**k): return anh(meo_gao.ve(**k))
@nho
def spar(mieng=0, nham=False): return anh(meo_sua.ve(mieng, nham))
@nho
def promo(mieng=0, nham=False): return anh(cho_net_heo.ve(mieng, nham))
@nho
def toad(mieng=0, nham=False): return anh(coc_heo.coc(mieng, nham))
@nho
def pig(): return anh(coc_heo.heo())

# ---------- khung hình
PROP = {}
def prop(w, h):                                                  # đồ vật vẽ trong khung riêng w x h, tâm ở giữa
    def deco(f): PROP[f.__name__] = (f, w, h); return f
    return deco
@nho
def drawn(name, args, seed): f, w, h = PROP[name]; s = But(seed, w, h); f(s, *args); return s.rgba()
_spr = {}
def sprite(a, k, rot=0, flip=False):                             # cắt sát, thu phóng, xoay sẵn; trả về (màu nhân alpha, alpha, lệch tâm)
    key = (id(a), round(k, 3), round(rot, 1), flip)
    if key not in _spr:
        if len(_spr) > 260: _spr.clear()
        b = a[:, ::-1] if flip else a; h, w = b.shape[:2]; ys, xs = np.nonzero(b[..., 3] > 4); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; b = b[y0:y1, x0:x1].astype(np.float32); al = b[..., 3:] / 255; b = np.dstack([b[..., :3] * al, al * 255])
        cx, cy = ((x0 + x1) / 2 - w / 2) * k, ((y0 + y1) / 2 - h / 2) * k; b = cv2.resize(b, (max(1, round(b.shape[1] * k)), max(1, round(b.shape[0] * k))), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR)
        if rot:
            h, w = b.shape[:2]; r = np.radians(rot); W2, H2 = int(abs(w * np.cos(r)) + abs(h * np.sin(r))) + 2, int(abs(w * np.sin(r)) + abs(h * np.cos(r))) + 2; M = cv2.getRotationMatrix2D((w / 2, h / 2), -rot, 1); M[:, 2] += (W2 / 2 - w / 2, H2 / 2 - h / 2); b = cv2.warpAffine(b, M, (W2, H2)); cx, cy = cx * np.cos(r) - cy * np.sin(r), cx * np.sin(r) + cy * np.cos(r)
        _spr[key] = (a, b[..., :3], b[..., 3:] / 255, cx, cy)
    return _spr[key][1:]

class Frame:
    def __init__(s, t, d, W=1920, H=1080): s.t, s.d, s.W, s.H, s.cam, s.b = t, d, W, H, (1 + .05 * min(1., t / max(d, 4)), W / 2, H * .46), int(t * 4) % 2; s.im = np.full((H, W, 3), 255, np.float32)
    def blit(s, rgb, al, x, y):
        x, y = int(round(x)), int(round(y)); h, w = al.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(s.W, x + w), min(s.H, y + h)
        if x1 > x0 and y1 > y0: v = slice(y0 - y, y1 - y), slice(x0 - x, x1 - x); R = s.im[y0:y1, x0:x1]; R *= 1 - al[v]; R += rgb[v]
    def bg(s, name, *a): s.im = drawn(name, a, 6)[..., :3].astype(np.float32)
    def put(s, name, x, y, *a, k=1., rot=0, still=False, flip=False):
        if k < .03: return
        c, al, cx, cy = sprite(drawn(name, a, 6 + (0 if still else s.b)), k, rot, flip); s.blit(c, al, x + cx - al.shape[1] / 2, y + cy - al.shape[0] / 2)
    def who(s, a, x, top, h, flip=False, rot=0, day=None):                   # x là tâm, top là đỉnh đầu, h là chiều cao cả người, day là mép dưới bị cắt
        ys = np.nonzero(a[::8, :, 3].max(1) > 8)[0]; k = h / ((ys[-1] - ys[0] + 1) * 8); c, al, _, _ = sprite(a, k, rot, flip); n = None if day is None else max(1, int(day - top)); s.blit(c[:n], al[:n], x - al.shape[1] / 2, top)
    def out(s):
        z, x, y = s.cam; im = s.im.clip(0, 255).astype('uint8')
        if z > 1.001: im = cv2.warpAffine(im, np.float32([[z, 0, s.W / 2 - x * z], [0, z, s.H / 2 - y * z]]), (s.W, s.H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        return im
def ease(t, a, b): u = min(1., max(0., (t - a) / (b - a))); return u * u * (3 - 2 * u)
def pop(t, a, s=.32):                                            # bật ra, lố một chút rồi về 1
    u = (t - a) / s; return 0. if u <= 0 else 1. if u >= 1 else round(1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2, 2)

def glove(s, x, y, k=1., d=1):                                   # găng đỏ
    P = lambda l: [(x + d * u * k, y + v * k) for u, v in l]
    s.h(P([(-60, 70), (-66, 150), (62, 152), (58, 70)]), 5, mau=KEM); s.h(P([(-70, 84), (-100, 10), (-92, -70), (-30, -112), (50, -104), (98, -50), (100, 20), (70, 84)]), 5.5, 2, True, DO); s.h(P([(60, 40), (112, 20), (120, -40), (92, -74), (58, -52), (50, 0)]), 5, 1.6, True, DO); s.n(P([(-60, -40), (-30, -76), (10, -84)]), 3.4)
def arm(s, tip, base, w=52, sleeve=None):                        # bàn tay thò ra, ngón chụp vào tiền; sleeve là màu tay áo
    a, b = np.array(tip, float), np.array(base, float); e = (a - b) / np.hypot(*(a - b)); n = np.array([-e[1], e[0]]); P = lambda u, v: tuple(a + e * u + n * v)
    s.h([tuple(b + n * w), P(-150, w * .92), P(-90, w * 1.15), P(-20, w * .95), P(6, w * .4), P(8, -w * .3), P(-14, -w * .9), P(-70, -w * 1.12), P(-150, -w * .9), tuple(b - n * w)], 5.5, 2, True)
    for v in (-.34, .06, .46): s.n([P(-2, w * v), P(-46, w * v * 1.05)], 4.4)
    s.h([P(-108, -w * .95), P(-60, -w * 1.62), P(-28, -w * 1.5), P(-44, -w * .82)], 5, 1.4, True)
    if sleeve: s.h([P(-160, w * 1.25), P(-164, -w * 1.25), tuple(b - n * w * 1.6), tuple(b + n * w * 1.6)], 5.5, mau=sleeve); s.h([P(-150, w * 1.1), P(-154, -w * 1.1), P(-176, -w * 1.15), P(-172, w * 1.15)], 4, mau=KEM)

LAM, NAUD = (70, 92, 150), (150, 112, 74)
# ---------- đồ vật
@prop(1100, 260)
def hand(s, c): arm(s, (60, 130), (1080, 130), 50, c)
def reach(f, x, y, goc, c, k=1.): r = np.radians(goc); f.put('hand', x + 490 * k * np.cos(r), y + 490 * k * np.sin(r), c, k=k, rot=goc, still=True)      # tay thò tới (x, y) từ hướng goc
@prop(420, 160)
def bundle(s, i):
    x, y, w = 200, 100, 270; s.h([(x - w / 2, y - 32), (x + w / 2, y - 34), (x + w / 2 + 2, y), (x - w / 2, y + 3)], 4, mau=TIEN); s.h([(x - 30, y - 33), (x + 30, y - 34), (x + 31, y), (x - 29, y + 1)], 3, mau=KEM); s.n([(x - w / 2 + 12, y - 15), (x - 46, y - 17)], 2.4); s.n([(x + 46, y - 16), (x + w / 2 - 14, y - 18)], 2.4)
    s.h([(x - w / 2, y - 32), (x - w / 2 + 44, y - 72), (x + w / 2 + 40, y - 75), (x + w / 2, y - 34)], 4, mau=TIEND); s.h([(x - 30, y - 33), (x + 12, y - 73), (x + 72, y - 74), (x + 30, y - 34)], 3, mau=KEM)
def stack(f, x, y, n, k=1., fall=None):                          # n xấp tiền, đáy ở y; fall(i) là độ rơi
    for i in range(int(np.ceil(n))): f.put('bundle', x + [0, 9, -7, 5, -10][i % 5] * k, y - 20 * k - i * 34 * k - (fall(i) if fall else 0), i % 3, k=k * (1 if i < int(n) else .8), still=True)
@prop(1500, 640)
def tag(s, text, z, bg): r = wide(text, z) / 2 + z * .5; y = 320 - z / 2; s.h([(750 - r, y - z * .42), (750 + r, y - z * .5), (750 + r + 6, y + z * 1.45), (750 - r - 4, y + z * 1.5)], 5, mau=bg); s.chu(text, 750, y, z)
@prop(1800, 300)
def text(s, t, z): s.chu(t, 900, 150 - z / 2, z)
@prop(1700, 900)
def board(s, rows, bg, z):                                       # tờ giấy nhiều dòng; ~ là gạch bỏ, ^ là chừa chỗ mà chưa hiện
    n = len(rows); g = z * 1.75; h = n * g + z * .9; w = max(wide(r.lstrip('~^'), z) for r in rows) + z * 1.7; y = 450 - h / 2; x = 850 - w / 2; s.h([(x, y), (x + w, y - 8), (x + w + 6, y + h), (x - 5, y + h + 6)], 5, mau=bg)
    for i, r in enumerate(rows):
        yy = y + z * .75 + i * g; q = r.lstrip('~^'); r[0] != '^' and s.chu(q, 850, yy, z)
        if r[0] == '~': s.quet([(850 - wide(q, z) / 2 - 10, yy + z * .5), (850, yy + z * .55), (850 + wide(q, z) / 2 + 10, yy + z * .5)], 20, 26, 2)
@prop(300, 330)
def gloveL(s): glove(s, 150, 150)
@prop(300, 330)
def gloveR(s): glove(s, 150, 150, 1, -1)
@prop(460, 180)
def hat(s): s.h([(20, 118), (360, 96), (430, 120), (426, 142), (24, 152)], 5, mau=DEN); s.h([(80, 120), (94, 34), (310, 20), (332, 104)], 5, mau=DEN); s.h([(86, 92), (326, 74), (331, 102), (82, 120)], 4, mau=DO)
@prop(140, 260)
def tie(s): s.h([(40, 14), (96, 10), (84, 50), (54, 52)], 4, mau=DEN); s.h([(54, 52), (84, 50), (108, 200), (72, 240), (36, 202)], 4, mau=DO)
def boss(f, x, top, h, flip=False, hatdy=0, **k): k = {**dict(nhin=(-.8, .3), to=.6, lac=.1, mo=(.9, .9), may=(0, 10)), **k}; q = h / 760; f.who(dog(**k), x, top, h, flip); f.put('tie', x - 12 * q, top + 450 * q, k=q, still=True); f.put('hat', x - 24 * q, top - 34 * q - hatdy, k=q * .95, still=True)
@prop(760, 960)
def news(s, big, small):
    s.h([(40, 30), (720, 20), (728, 930), (34, 940)], 6, mau=KEM); s.chu('DAILY PUNCH', 380, 60, 66); s.n([(60, 150), (700, 144)], 5); s.chu(big, 380, 180, 92); s.chu(small, 380, 300, 44); s.h([(80, 380), (680, 374), (684, 720), (76, 726)], 5, mau=VANG)
    for y in range(760, 910, 32): s.n([(80, y), (360, y - 3)], 3); s.n([(400, y), (680, y - 3)], 3)
@prop(560, 620)
def paper(s, title, n):                                          # tờ hợp đồng, n dòng kẻ
    s.h([(40, 30), (520, 24), (528, 590), (34, 596)], 5, mau=KEM); s.chu(title, 280, 56, 46)
    for i in range(n): y = 150 + i * 44; s.n([(80, y), (420 + 50 * (i % 3) - 40 * (i % 2), y - 3)], 3.4)
    s.n([(300, 540), (330, 510), (350, 548), (380, 512), (420, 540), (490, 530)], 4)
@prop(420, 1000)
def receipt(s, title, rows):
    h = 170 + len(rows) * 70; o = 500 - h / 2; b = [(380 - i * 34, o + h + (26 if i % 2 else 0)) for i in range(11)]; s.h([(40, o + 20), (380, o + 16)] + b, 5, mau=(255, 255, 255)); s.chu(title, 210, o + 44, 40); s.n([(66, o + 116), (354, o + 112)], 3)
    for i, r in enumerate(rows): s.chu(r, 210, o + 140 + i * 70, 34)
@prop(200, 360)
def phone(s): s.h([(50, 30), (150, 26), (156, 330), (48, 334)], 6, mau=DEN); s.h([(64, 60), (138, 58), (141, 270), (63, 272)], 4, mau=NGOC)
@prop(900, 420)
def belt(s):
    s.h([(20, 150), (330, 120), (330, 300), (20, 270)], 6, mau=DEN); s.h([(570, 120), (880, 150), (880, 270), (570, 300)], 6, mau=DEN); s.h(ring(450, 210, 190, 176, 16), 6, 2, True, VANG); s.h(ring(450, 210, 134, 122, 14), 4.4, 2, True, DO); s.chu('CHAMP', 450, 182, 54)
    for x in (110, 220, 680, 790): s.h(ring(x, 210, 42, 46, 10), 4.4, 1.6, True, VANG)
@prop(500, 500)
def clock(s, h, m):
    s.h(ring(250, 250, 200, 200, 22), 7, 2, True, KEM)
    for i in range(12): a = i * np.pi / 6; s.n([(250 + 168 * np.sin(a), 250 - 168 * np.cos(a)), (250 + 188 * np.sin(a), 250 - 188 * np.cos(a))], 5)
    for a, r, w in ((h * np.pi / 6 + m * np.pi / 360, 96, 12), (m * np.pi / 30, 150, 8)): s.n([(250, 250), (250 + r * np.sin(a), 250 - r * np.cos(a))], w, .6)
@prop(1300, 260)
def bar(s, a, b, c):                                             # thanh 0..1, tô đoạn a..b
    s.h([(50, 60), (1250, 54), (1252, 196), (48, 202)], 6, mau=KEM); s.h([(50 + 1200 * a, 60), (50 + 1200 * b, 57), (50 + 1200 * b, 197), (50 + 1200 * a, 200)], 5, mau=c)
@prop(640, 640)
def pie(s, part, c):
    s.h(ring(320, 320, 270, 270, 26), 6, 2, True, KEM); q = [(320, 320)] + [(320 + 270 * np.sin(a), 320 - 270 * np.cos(a)) for a in np.linspace(0, 6.283 * part, 14)]; s.h(q, 6, mau=c)
@prop(980, 720)
def calendar(s, title, n, done):                                 # n ô, done ô đã gạch
    s.h([(40, 40), (940, 34), (946, 690), (34, 696)], 6, mau=KEM); s.h([(40, 40), (940, 34), (941, 150), (39, 156)], 5, mau=DO); s.chu(title, 490, 64, 60); c = 4 if n <= 8 else 13; r = -(-n // c); w, h = 860 / c, 500 / r
    for i in range(n):
        x, y = 60 + i % c * w, 176 + i // c * h; s.h([(x, y), (x + w - 10, y), (x + w - 10, y + h - 10), (x, y + h - 10)], 3.6, mau=(255, 255, 255)); n <= 8 and s.chu(str(i + 1), x + w / 2 - 5, y + 24, 60)
        if i < done: s.n([(x + 14, y + 14), (x + w - 24, y + h - 24)], 7); s.n([(x + w - 24, y + 14), (x + 14, y + h - 24)], 7)
@prop(420, 420)
def icon(s, k):
    if k == 'plane': s.h([(40, 230), (330, 170), (384, 190), (370, 226), (90, 280)], 6, mau=KEM); s.h([(170, 216), (110, 90), (160, 86), (260, 196)], 5, mau=NGOC); s.h([(190, 250), (170, 360), (216, 354), (276, 236)], 5, mau=NGOC); s.h([(60, 226), (30, 150), (74, 150), (110, 218)], 5, mau=DO)
    if k == 'bed': s.h([(40, 220), (380, 214), (384, 300), (38, 306)], 6, mau=NGOC); s.h([(60, 160), (170, 156), (174, 220), (56, 224)], 5, mau=KEM); s.n([(44, 110), (46, 360)], 9); s.n([(378, 214), (380, 360)], 9)
    if k == 'food': s.h(ring(210, 250, 160, 70), 6, 2, True, KEM); s.h(ring(200, 210, 96, 56), 5, 3, True, (214, 124, 40)); s.h([(280, 200), (350, 130), (376, 150), (306, 222)], 5, mau=(255, 255, 255))
    if k == 'gym': s.n([(60, 210), (360, 206)], 14); [s.h([(x, 130), (x + 44, 128), (x + 46, 290), (x, 292)], 6, mau=DEN) for x in (70, 306)]; [s.h([(x, 160), (x + 30, 158), (x + 30, 262), (x, 264)], 5, mau=DO) for x in (120, 270)]
    if k == 'coach': s.h(ring(170, 230, 100, 90), 6, 2, True, DO); s.h([(230, 150), (370, 140), (374, 196), (262, 206)], 6, mau=DO); s.den(ring(170, 230, 34, 30)); s.n([(100, 160), (60, 90), (120, 40), (200, 60)], 5)
    if k == 'test': s.h([(150, 60), (270, 56), (272, 96), (148, 100)], 5, mau=DEN); s.h([(164, 100), (256, 98), (256, 320), (210, 366), (166, 322)], 6, mau=(255, 255, 255)); s.h([(166, 220), (256, 214), (256, 320), (210, 366), (166, 322)], 5, mau=DO)
@prop(900, 700)
def burst(s, c):
    r = np.random.default_rng(3); s.h([(450 + (430 if i % 2 else 300) * r.uniform(.92, 1.05) * np.cos(i * np.pi / 14), 350 + (330 if i % 2 else 230) * r.uniform(.92, 1.05) * np.sin(i * np.pi / 14)) for i in range(28)], 6, mau=c)
@prop(520, 560)
def jar(s, name, fill, c):
    y = 500 - 360 * fill; s.h([(90, 130), (430, 126), (436, 500), (84, 506)], 6, mau=(236, 244, 240)); s.h([(92, y), (430, y - 4), (434, 498), (88, 502)], 4, mau=c); s.h([(76, 80), (446, 74), (446, 130), (74, 136)], 5, mau=DEN); s.h([(110, 270), (410, 264), (412, 370), (108, 376)], 4, mau=KEM); s.chu(name, 260, 296, 46 if len(name) < 8 else 38)
@prop(1000, 520)
def check(s, amt, z): s.h([(40, 40), (960, 30), (966, 480), (34, 490)], 6, mau=(200, 226, 214)); s.chu('PAY TO: THE BOXER', 380, 80, 40); s.n([(80, 170), (640, 164)], 3.4); s.h([(80, 210), (920, 200), (924, 360), (78, 368)], 4, mau=(255, 255, 255)); s.chu(amt, 500, 284 - z / 2, z); s.n([(600, 440), (640, 400), (670, 446), (710, 410), (780, 440), (900, 430)], 4)
@prop(500, 460)
def chain(s):
    for a in np.linspace(.3, 2.84, 11): s.h(ring(250 + 180 * np.cos(a + 0), 60 + 260 * np.sin(a), 30, 24, 9), 5, 1.4, True, VANG)
    s.h(ring(250, 370, 62, 62, 12), 6, 2, True, VANG); s.chu('$', 250, 334, 72)
@prop(900, 620)
def shop(s, name, c): s.h([(60, 170), (840, 160), (846, 600), (54, 606)], 6, mau=KEM); s.h([(30, 60), (870, 50), (876, 180), (26, 190)], 6, mau=c); s.chu(name, 450, 84, 72); s.h([(120, 260), (440, 254), (444, 470), (118, 476)], 5, mau=(206, 234, 226)); s.h([(560, 260), (750, 256), (754, 602), (558, 604)], 5, mau=NGOC); s.den(ring(724, 440, 9, 9))
@prop(300, 420)
def swab(s): s.n([(60, 380), (230, 80)], 12); s.h(ring(236, 72, 34, 26, 10), 5, 3, True, (255, 255, 255))
@prop(1000, 700)
def clapper(s, a, b):
    s.h([(60, 220), (940, 214), (944, 660), (56, 666)], 7, mau=KEM); s.h([(50, 110), (930, 40), (940, 130), (60, 206)], 7, mau=DEN); [s.h([(x, 194 - (x - 60) * .08), (x + 70, 188 - (x - 60) * .08), (x + 120, 100 - (x - 60) * .08), (x + 50, 106 - (x - 60) * .08)], 4, mau=(255, 255, 255)) for x in (110, 310, 510, 710)]; s.chu(a, 500, 300, 100); s.chu(b, 500, 470, 76)
@prop(520, 260)
def plaster(s): s.h([(60, 170), (400, 40), (450, 110), (110, 236)], 5, mau=(240, 206, 160)); [s.den(ring(x, y, 5, 5)) for x, y in ((230, 130), (262, 118), (240, 156), (274, 142))]
@prop(240, 240)
def comment(s): s.h([(20, 30), (220, 24), (224, 160), (120, 164), (70, 214), (74, 166), (18, 164)], 5, mau=(255, 255, 255)); s.chu('?', 118, 54, 84)
@prop(420, 900)
def rope(s): [s.n([(-10, y), (430, y + 6)], 12) for y in (200, 420, 640)]

# ---------- phông nền
def den_ke(s, c, n): r = np.random.default_rng(n); [s.l([(a, b), (a + 74, b - 5)], 2.6) for a, b in zip(r.uniform(60, 1800, 9), r.uniform(60, 760, 9))]
@prop(1920, 1080)
def plain(s, c): s.m[:] = 255; s.to([(-40, -40), (1960, -40), (1960, 1120), (-40, 1120)], c); den_ke(s, c, 5); s.gach([(-10, 0), (150, 0), (100, 700), (-10, 700)], 2.1, 26, 3); s.gach([(1800, 300), (1930, 300), (1930, 1080), (1760, 1080)], 2.1, 26, 3)
@prop(1920, 1080)
def rays(s, c, e):
    s.m[:] = 255; s.to([(-40, -40), (1960, -40), (1960, 1120), (-40, 1120)], c)
    for i in range(0, 32, 2): a, b = i * np.pi / 16, (i + 1) * np.pi / 16; s.to([(960, 470), (960 + 1600 * np.cos(a), 470 + 1600 * np.sin(a)), (960 + 1600 * np.cos(b), 470 + 1600 * np.sin(b))], e, lech=(0, 0)); s.l([(960 + 420 * np.cos(a), 470 + 420 * np.sin(a)), (960 + 1300 * np.cos(a), 470 + 1300 * np.sin(a))], 3.4, soft=False)
@prop(1920, 1080)
def gym(s):
    s.m[:] = 255; s.to([(-40, -40), (1960, -40), (1960, 900), (-40, 900)], VANG); den_ke(s, VANG, 5); s.gach([(-10, 0), (170, 0), (120, 760), (-10, 760)], 2.1, 26, 3); s.h([(210, 130), (480, 118), (490, 470), (218, 482)], 5, mau=KEM); s.chu('FIGHT', 348, 160, 58); s.chu('NIGHT', 348, 236, 58); s.h([(240, 316), (460, 308), (464, 384), (244, 392)], 4, mau=DO); s.chu('TONIGHT', 352, 334, 32); s.chu('NO REFUNDS', 352, 422, 25)
    s.n([(1822, -10), (1820, 60)], 6); s.h([(1742, 60), (1900, 54), (1912, 420), (1882, 470), (1762, 474), (1734, 424)], 6, mau=DO); s.h([(1740, 180), (1906, 174), (1908, 226), (1738, 232)], 4, mau=DEN); s.gach([(1746, 330), (1904, 324), (1892, 462), (1758, 466)], 2.2, 18, 3); s.to([(-40, 880), (1960, 880), (1960, 1120), (-40, 1120)], NGOCD)
@prop(1920, 1080)
def office(s):
    s.m[:] = 255; s.to([(-40, -40), (1960, -40), (1960, 1120), (-40, 1120)], LAM); den_ke(s, LAM, 8); s.h([(1240, 110), (1640, 100), (1648, 480), (1234, 488)], 6, mau=KEM); s.h([(1262, 132), (1618, 124), (1624, 460), (1258, 466)], 5, mau=(34, 40, 74)); s.h(ring(1530, 210, 46), 4, 1.4, True, (255, 244, 180)); s.n([(1440, 126), (1442, 462)], 7); s.h([(150, 200), (440, 190), (446, 560), (144, 566)], 5, mau=(150, 112, 74)); [s.n([(150, y), (440, y - 4)], 5) for y in (320, 440)]; [s.h([(170 + i * 42, 236), (200 + i * 42, 234), (202 + i * 42, 314), (170 + i * 42, 316)], 4, mau=(DO, NGOC, VANG, KEM)[i % 4]) for i in range(6)]
@prop(1920, 1080)
def arena(s, c):                                                 # sàn đấu ban đêm
    s.m[:] = 255; s.to([(-40, -40), (1960, -40), (1960, 1120), (-40, 1120)], (44, 48, 86)); [s.to([(x, -20), (x + 60, -20), (x + 330 * d + 160, 760), (x + 330 * d - 200, 760)], (92, 98, 140), lech=(0, 0)) for x, d in ((300, 1), (1560, -1), (930, 0))]
    r = np.random.default_rng(4); [s.h(ring(x, 640 + 24 * (i % 2), 42, 50, 9), 4, 2, True, (70, 76, 120)) for i, x in enumerate(range(20, 1920, 92))]; s.h([(-30, 760), (1950, 750), (1950, 1120), (-30, 1120)], 6, mau=c); [s.n([(-10, y), (960, y + 10), (1930, y - 4)], 10) for y in (560, 700)]; [s.h([(x, 470), (x + 46, 468), (x + 48, 800), (x, 802)], 6, mau=DO) for x in (120, 1750)]
@prop(1920, 1080)
def table(s): s.h([(-30, 800), (900, 786), (1950, 802), (1950, 1120), (-30, 1120)], 6, mau=NGOC); s.n([(-20, 846), (900, 832), (1940, 848)], 4)
@prop(1920, 1080)
def vegas(s):
    s.m[:] = 255; s.to([(-40, -40), (1960, -40), (1960, 1120), (-40, 1120)], (44, 48, 86)); r = np.random.default_rng(2); [s.h(ring(x, y, 5, 5, 6), 2, .6, True, KEM) for x, y in zip(r.uniform(40, 1880, 40), r.uniform(20, 420, 40))]
    for x, w, h, c in ((60, 200, 420, DO), (280, 150, 300, NGOC), (1430, 170, 360, VANG), (1620, 240, 470, NGOC)): s.h([(x, 800 - h), (x + w, 794 - h), (x + w, 820), (x, 820)], 5, mau=c); [s.h([(x + 24 + i * 46, 830 - h + j * 60), (x + 46 + i * 46, 830 - h + j * 60), (x + 46 + i * 46, 858 - h + j * 60), (x + 24 + i * 46, 858 - h + j * 60)], 2.4, mau=(255, 244, 180)) for i in range(w // 50) for j in range(h // 70)]
    s.h([(620, 90), (960, 30), (1300, 90), (1300, 300), (960, 360), (620, 300)], 7, mau=KEM); s.h([(650, 110), (960, 56), (1270, 110), (1270, 282), (960, 334), (650, 282)], 4, mau=DO); s.chu('LAS VEGAS', 960, 160, 78); s.n([(700, 312), (704, 810)], 9); s.n([(1220, 312), (1224, 810)], 9)

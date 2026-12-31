"""Đồ nghề vẽ cho kênh: cảnh nét mực có màu, nhân vật trắng đen, chữ viết tay."""
import functools, sys
from pathlib import Path
import cv2, numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent / 'ink'))
import canh_net, meo_cam, cho_may
from canh_net import Canh
from cho_net_heo import anh
VANG, DO, NGOC, NGOCD, KEM, TIEN, TIEND, DEN = (246, 196, 62), (222, 74, 52), (52, 158, 148), (38, 122, 118), (253, 240, 208), (150, 200, 120), (104, 160, 86), (52, 54, 62)
canh_net.CHU.update({'J': ['c', [(.8, 0), (.78, .7), (.45, 1.02), (.05, .8)]], 'W': [[(0, 0), (.24, 1), (.5, .35), (.76, 1), (1, 0)]], 'Z': [[(.05, .02), (.92, 0), (.04, 1), (.96, .98)]], 'F': [[(.9, 0), (0, 0), (0, 1)], [(0, .5), (.7, .48)]],
 '7': [[(.05, .02), (.9, 0), (.35, 1)]], '8': ['c', [(.5, .46), (.12, .24), (.46, 0), (.82, .22), (.5, .46), (.08, .74), (.46, 1.02), (.9, .74), (.5, .46)]], '$': canh_net.CHU['S'] + [[(.5, -.16), (.46, 1.18)]],
 '%': ['c', [(.2, 0), (.02, .16), (.2, .34), (.36, .16), (.2, 0)], [(.9, 0), (.1, 1)], 'c', [(.8, .66), (.62, .82), (.8, 1), (.98, .82), (.8, .66)]], ',': [[(.3, .92), (.2, 1.18)]], ':': [[(.3, .3), (.36, .34)], [(.3, .85), (.36, .9)]], '-': [[(.15, .52), (.8, .5)]]})
nho = functools.lru_cache(400)

def layer(fn, seed, W, H, solid=False): s = Canh(seed, W, H); s.m[:] = 255 * solid; fn(s); return s.rgba()
def ring(x, y, rx, ry=None, n=18): ry = ry or rx; return [(x + rx * np.cos(t), y + ry * np.sin(t)) for t in np.linspace(0, 6.283, n + 1)[:-1]]
@nho
def cat(nhin=(.55, 0.), mo=1., may=0., tai=0., to=1.): return anh(meo_cam.ve(nhin, (mo, mo), may, tai, to))
@nho
def dog(**k): return anh(cho_may.ve(**k))

def paste(im, a, x, y, k=1., rot=0., flip=False):                # dán lớp RGBA, (x, y) là góc trên trái, k là tỉ lệ
    a = a[:, ::-1] if flip else a; a = a.astype(np.float32); w = a[..., 3:] / 255.; b = np.dstack([a[..., :3] * w, w * 255]); H, W = im.shape[:2]
    if k < .7: b = cv2.resize(b, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); k = 1.
    h, v = b.shape[1] / 2, b.shape[0] / 2; M = cv2.getRotationMatrix2D((h, v), -rot, k); M[:, 2] += (x + h * k - h, y + v * k - v); b = cv2.warpAffine(b, M, (W, H), flags=cv2.INTER_LINEAR); return im * (1 - b[..., 3:] / 255.) + b[..., :3]

def glove(s, x, y, k=1., d=1):                                   # găng đỏ
    P = lambda l: [(x + d * u * k, y + v * k) for u, v in l]
    s.h(P([(-60, 70), (-66, 150), (62, 152), (58, 70)]), 5, mau=KEM); s.h(P([(-70, 84), (-100, 10), (-92, -70), (-30, -112), (50, -104), (98, -50), (100, 20), (70, 84)]), 5.5, 2, True, DO); s.h(P([(60, 40), (112, 20), (120, -40), (92, -74), (58, -52), (50, 0)]), 5, 1.6, True, DO); s.n(P([(-60, -40), (-30, -76), (10, -84)]), 3.4)
def cash(s, x, y, n, w=230):                                     # chồng tiền: mỗi xấp là một nấc
    for i in range(n): dx = [0, 9, -7, 5, -10][i % 5]; t = y - i * 34; s.h([(x - w / 2 + dx, t - 30), (x + w / 2 + dx, t - 34), (x + w / 2 + dx + 2, t), (x - w / 2 + dx, t + 3)], 4, mau=TIEN); s.h([(x - 30 + dx, t - 32), (x + 30 + dx, t - 33), (x + 31 + dx, t), (x - 29 + dx, t + 1)], 3, mau=KEM); s.n([(x - w / 2 + dx + 10, t - 14), (x - 44 + dx, t - 16)], 2.4)
    t = y - n * 34; dx = [0, 9, -7, 5, -10][(n - 1) % 5]; s.h([(x - w / 2 + dx, t + 4), (x - w / 2 + 46 + dx, t - 40), (x + w / 2 + 40 + dx, t - 44), (x + w / 2 + dx, t)], 4, mau=TIEND); s.h([(x - 26 + dx, t + 2), (x + 14 + dx, t - 42), (x + 74 + dx, t - 43), (x + 34 + dx, t + 1)], 3, mau=KEM)
def arm(s, tip, base, w=52, sleeve=None):                        # bàn tay thò ra, ngón chụp vào tiền; sleeve là màu tay áo
    a, b = np.array(tip, float), np.array(base, float); e = (a - b) / np.hypot(*(a - b)); n = np.array([-e[1], e[0]]); P = lambda u, v: tuple(a + e * u + n * v)
    s.h([tuple(b + n * w), P(-150, w * .92), P(-90, w * 1.15), P(-20, w * .95), P(6, w * .4), P(8, -w * .3), P(-14, -w * .9), P(-70, -w * 1.12), P(-150, -w * .9), tuple(b - n * w)], 5.5, 2, True)
    for v in (-.34, .06, .46): s.n([P(-2, w * v), P(-46, w * v * 1.05)], 4.4)
    s.h([P(-108, -w * .95), P(-60, -w * 1.62), P(-28, -w * 1.5), P(-44, -w * .82)], 5, 1.4, True)
    if sleeve: s.h([P(-160, w * 1.25), P(-164, -w * 1.25), tuple(b - n * w * 1.6), tuple(b + n * w * 1.6)], 5.5, mau=sleeve); s.h([P(-150, w * 1.1), P(-154, -w * 1.1), P(-176, -w * 1.15), P(-172, w * 1.15)], 4, mau=KEM)
def tag(s, text, x, y, z, bg=KEM, w=None):                       # nhãn giấy có chữ
    r = sum(z * (.34 if c in ' I.,:' else .8 if c == 'M' else .64) + z * .16 for c in text) / 2 + z * .5; s.h([(x - r, y - z * .4), (x + r, y - z * .5), (x + r + 6, y + z * 1.45), (x - r - 4, y + z * 1.5)], 5, mau=bg); s.chu(text, x, y, z, w or z * .13)

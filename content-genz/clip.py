"""Clip 'Mục tiêu năm mới' 1080x1920: có dolly in và POV. Không giọng nói.
python3 clip.py still 0 40 ... -> tmp/bang.png | python3 clip.py part i n -> tmp/c<i>.mp4"""
import os, sys, subprocess
from functools import lru_cache
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../meo-bat-luc')
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import rig, nen, phim, phim2 as p
from rig import INK, stroke, poly
from phim import blit, mv, rs, about, cam, key, ez, bump, sm
W, H, FPS, END = 1080, 1920, 24, 876; I = np.eye(3); YEL, CREAM, WHITE, RED = (255, 214, 70), (255, 247, 228), (255, 255, 255), (232, 66, 60)
S = dict(bia=0, vi=78, luong=168, dem=234, luot=288, guong=366, nghi=402, hop=450, clean=516, to=564, ta=630, ket=768)    # mốc các cảnh
F = lambda n, s: ImageFont.truetype(f'{HERE}/font/{n}_400Regular.ttf', int(s)); L = N = None
blink = lambda f, l, w=1.6: max(bump(f, b, w) for b in l)
def load():
    global L, N
    L = p.L = phim.L = p.load_rig(); N = p.N = nen.load(); p.GRAB = {n: 1e9 for n in p.HOME}; cv2.setNumThreads(1)


# ================= nhân vật
def cat(c, f, C, x=540, gx=0., gy=0., lid=0., sad=0., big=1., mouth=0., sl=0., sig=0., hop=0., shake=0., arm=0., drool=0, sweat=0, bowl=0, eyes=0, shade=1):
    k = int(f // 4) % 3; B = mv(x + shake, 1716 - hop) @ rs(0, .53) @ mv(-639, -1814); X = lambda q: B @ q; drop = 34 * sl; st = 1 + hop / 400.
    Hm = about(640, 940, 3.4 * gx + 5 * sl + 1.2 * np.sin(f / 13.), 1 / st ** .5, st, 6 * gx, 48 * sl - 12 * sig + 3 * np.sin(f / 9.) + 14 * lid * (lid > .6)); h = L[f'head{k}'][:1010].copy() if not eyes else np.zeros((1010, 1340, 4), 'uint8')
    if not eyes:
        if shade: p.shadow(c, x, C)
        blit(c, L[f'tail{k}'], X(about(830, 1500, 5 * np.sin(f / 11.) + 16 * sl)), C); blit(c, L[f'legs{k}'], B, C); blit(c, L[f'torso{k}'], X(about(639, 1600, 0, 1 + .03 * sl, 1 + np.sin(f / 9.) * .006 + .02 * sig - .045 * sl)), C)
        for n, ax, sg in (('armL', 540, 1), ('armR', 738, -1)): blit(c, L[f'{n}{k}'], X(about(ax, 1030, sg * (2.5 * np.sin(f / 10. + sg) - 4 * sl + arm), dy=drop - 14 * sig)), C)
    rig.cat_face(h, gx, gy, min(1, lid), sad, big, mouth, k, bool(eyes))
    if drool:
        ln = 40 + 60 * ((f % 30) / 30.); a = rig.P(322, 662); q = [a + [2 * np.sin(j + f / 5.), j * ln / 4] for j in range(5)]
        for w, r, col in ((25, 18, INK), (13, 12, (150, 225, 250))): stroke(h, q, w, col, .75); cv2.circle(h, tuple(np.int32(q[-1])), r, (*col, 255), -1, cv2.LINE_AA)
    if sweat:
        for j, (sx, sy) in enumerate(((214, 300), (560, 250))):
            a = rig.P(sx, sy + 200 * (((f + j * 11) % 24) / 24.)); T = np.array(((0, -26), (13, 2), (9, 15), (0, 19), (-9, 15), (-13, 2))); poly(h, a + 1.35 * T, INK); poly(h, a + .85 * T, (150, 225, 250))
    blit(c, h, B @ Hm, C)
    if bowl:
        t = (B @ Hm @ [650, 250, 1])[:2]; p.obj(c, 'empty', f, C, mv(*t) @ rs(172 + 3.4 * gx, 1.3) @ mv(-151, -1488)); o = np.zeros((420, 200, 4), 'uint8'); n = [(100 + 13 * np.sin(j * 1.1 + f / 9.), 10 + j * 46) for j in range(7)]; stroke(o, n, 30, INK, .8); stroke(o, n, 17, YEL, .8); blit(c, o, B @ Hm @ mv(396, 226), C)
    return B @ Hm
def guy(c, f, C, xf, gx=0., gy=.1, lid=0., flip=False, load=None):
    """Con đội nón ở vị trí xf(khung); load(c, đỉnh nón) vẽ đồ nó đội."""
    g = f + 3000; p.hat_x = lambda q: xf(q - 3000); p.flip = lambda q: flip; p.hat_state = lambda q: dict(gx=gx, gy=gy, lid=lid); p.draw_hat(c, g, C)
    if load: load(p.HAT_TOP(g))


# ================= máy quay
def dolly(t, fx=540, fy=1000, sy=1000, z=1.):                                  # tiến t đơn vị: vật càng gần càng phóng nhanh
    return lambda d: mv(540, sy) @ rs(0, z * d / (d - t)) @ mv(-fx, -fy)
flat = lambda C: (lambda d: C)
def room(f, D, hide=(), fire=None, blur=0, gaze=0., sleep=0., mid=None, front=True, full=True):
    """D(độ sâu) -> ma trận. Tường 3.4, sofa 2.7, quạt 2.4, nhân vật 1.8, ghế 1.35."""
    p.crowd_gaze = lambda q: gaze; p.blink = lambda *a: sleep; g = f + 3000; C = D(3.4); c = cv2.warpAffine(N[f'bg{(f // 6) % 3}'][0][..., :3], (C @ rs(0, .5))[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    for n, d in (('window', 3.4), ('cactus', 3.2), ('frame', 3.4), ('gecko', 3.4), ('bulb', 2.5), ('undies', 3.1), ('sofa', 2.7), ('fan', 2.4)):
        if n not in hide: p.thing(c, n, g, D(d))
        if n == 'window' and fire is not None: phim.works(c, fire, C)
    if blur: c = cv2.GaussianBlur(c, (0, 0), blur)
    if mid: mid(c)
    if front:
        C = D(1.35); p.obj(c, 'stool', g, C)
        if full: p.obj(c, 'bowl', g, C); p.steam(c, (150, 1420), f, C)
    return c
def night(c, x, y, s=1., k=1.):                                                # tối om, chỉ có ánh điện thoại
    yy, xx = np.mgrid[:H, :W]; g = np.exp(-(((xx - x) / (310. * s)) ** 2 + ((yy - y) / (400. * s)) ** 2))[..., None] * k; return (c * (np.array([.12, .12, .23]) + g * np.array([.45, .66, .9]))).astype(np.float32)
def lids(c, o):                                                                # mí mắt khép/mở của người đang nhìn (POV)
    if o >= 1: return c
    m = np.zeros((H, W), 'uint8'); cv2.ellipse(m, (540, 960), (int(700 + 300 * o), max(1, int(1300 * o))), 0, 0, 360, 255, -1); m = cv2.GaussianBlur(m, (0, 0), 14)[..., None] / 255.; return (c * m).astype(np.float32)


# ================= chữ dán
def pm(im): a = np.array(im); a[..., :3] = (a[..., :3].astype(int) * a[..., 3:] // 255); return a
@lru_cache(None)
def tag(s, size, bg):
    f = F('Itim', size * 2); b = ImageDraw.Draw(Image.new('L', (9, 9))).multiline_textbbox((0, 0), s, font=f, align='center', spacing=8); w, h = int(b[2] - b[0]) + 92, int(b[3] - b[1]) + 72; t = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(t); d.rounded_rectangle((4, 4, w - 5, h - 5), 28, fill=bg, outline=INK, width=12); d.multiline_text((46 - b[0], 36 - b[1]), s, font=f, fill=INK, align='center', spacing=8); return pm(t)
def pop(f, t, d=7): u = (f - t) / d; return 0 if u <= 0 else 1 if u >= 1.6 else float(1 + 1.9 * (min(u, 1.6) / 1.6 - 1) ** 3 + .9 * (min(u, 1.6) / 1.6 - 1) ** 2)
def lab(c, f, t, s, x, y, rot=-3, bg=WHITE, size=54, end=1e9):
    k = pop(f, t)
    if k > .02 and f < end: a = tag(s, size, bg); w = a.shape[1] / 4 * k; x = float(np.clip(x, w + 24, W - w - 24)) if -200 < x < W + 200 else x; blit(c, a, mv(x, y) @ rs(rot + 1.2 * np.sin(f / 6.), k / 2) @ mv(-a.shape[1] / 2, -a.shape[0] / 2), I)
@lru_cache(None)
def plate(num, title, sub):
    im = Image.new('RGBA', (1960, 460)); d = ImageDraw.Draw(im); d.rounded_rectangle((6, 6, 1953, 453), 44, fill=CREAM, outline=INK, width=15); s = 200; room_ = 1560 if num else 1800
    while F('Bangers', s).getlength(title) > room_: s -= 3
    w = F('Bangers', s).getlength(title); x = 330 if num else 980 - w / 2
    if num: d.ellipse((56, 86, 280, 310), fill=YEL, outline=INK, width=14); d.text((166, 200), num, font=F('Bangers', 160), fill=INK, anchor='mm')
    d.text((x, 190), title, font=F('Bangers', s), fill=INK, anchor='lm'); d.text((x if num else 980, 358), sub, font=F('Itim', 88), fill=INK, anchor='lm' if num else 'mm')
    k = Image.new('RGBA', im.size); r = np.random.default_rng(len(title)); ImageDraw.Draw(k).line([(x - 24 + (w + 48) * t, 200 + 13 * np.sin(t * 9) + r.normal(0, 3)) for t in np.linspace(0, 1, 30)], fill=RED, width=25, joint='curve'); return pm(im), pm(k), int(x - 24), int(w + 48)
def card(c, f, t, title, sub, num=None, cut=None, y=130):
    u = pop(f, t, 8); im, k, x, w = plate(num, title, sub); M = mv(50, y - 420 * (1 - u) + (6 * bump(f, cut + 4, 3) if cut else 0)) @ rs(0, .5); blit(c, im, M, I)
    if cut and f > cut: q = k.copy(); q[:, int(x + w * min(1, (f - cut) / 6.)):] = 0; blit(c, q, M, I)


# ================= đạo cụ POV: điện thoại, tay mèo, tạ, miệng tô
@lru_cache(None)
def prop(name, s=0):
    k = nen.Pen(s * 5 + 2); f, l = k.f, k.l
    if name == 'phone': k.f([(206, 560), (240, 520), (840, 520), (876, 560), (876, 1700), (840, 1740), (240, 1740), (206, 1700)], (52, 54, 74), 13); k.hatch([(846, 540), (876, 560), (876, 1700), (846, 1730)], 9)
    if name == 'pawL':
        f([(-60, 1960), (-60, 1500), (60, 1390), (170, 1300), (250, 1290), (292, 1330), (270, 1390), (232, 1420), (300, 1470), (306, 1530), (262, 1560), (300, 1610), (290, 1670), (240, 1690), (200, 1800), (190, 1960)], WHITE, 13, True)
        l([(232, 1420), (180, 1436), (150, 1470)], 8); l([(262, 1560), (200, 1566), (170, 1586)], 8); k.hatch([(-60, 1700), (60, 1760), (150, 1960), (-60, 1960)], 13, 4)
    if name == 'thumb': f([(1140, 1960), (1140, 1480), (1040, 1400), (930, 1330), (840, 1300), (782, 1318), (776, 1376), (830, 1430), (900, 1500), (900, 1640), (940, 1960)], WHITE, 13, True); l([(800, 1346), (822, 1338), (840, 1350)], 6); l([(900, 1500), (930, 1520), (936, 1560)], 8); k.hatch([(1010, 1600), (1140, 1500), (1140, 1960), (1000, 1960)], 13, 4)
    if name == 'bar':
        f([(180, 1640), (900, 1636), (900, 1660), (180, 1664)], (170, 176, 196), 7)
        for x, h, w, col in ((150, 120, 42, RED), (110, 90, 38, YEL), (888, 120, 42, RED), (932, 90, 38, YEL)): f([(x, 1650 - h), (x + w, 1650 - h), (x + w, 1650 + h * .75), (x, 1650 + h * .75)], col, 9); k.hatch([(x + w * .55, 1650 - h), (x + w, 1650 - h), (x + w, 1650 + h * .75), (x + w * .55, 1650 + h * .75)], 8)
    if name == 'rim':                                                          # nhìn từ trong tô ra
        f([(-90, -90), (1170, -90), (1170, 2010), (-90, 2010)], CREAM, 0); k.hatch([(620, 1000), (1170, 500), (1170, 2010), (200, 2010)], 13, 4)
        for i in range(26):
            a = i / 26 * 6.283; x, y = 540 + 565 * np.cos(a), 1130 + 775 * np.sin(a); f([(x + 40 * np.cos(a + q), y + 40 * np.sin(a + q)) for q in (0, 1.571, 3.142, 4.712)], RED, 0)
        k.o(540, 1130, 505, 705, INK, 0); cv2.ellipse(k.a, (1080, 2260), (980, 1380), 0, 0, 360, (0, 0, 0, 0), -1, cv2.LINE_AA)
    if name == 'soup':
        f([(60, 2000), (70, 1640), (200, 1560), (340, 1590), (520, 1540), (700, 1590), (880, 1550), (1010, 1640), (1030, 2000)], YEL, 11, True)
        for i in range(12): x = 90 + i * 76; l([(x, 1900), (x + 26, 1760), (x + 70, 1690), (x + 96, 1610)], 6); l([(x + 40, 1900), (x + 20, 1800), (x - 14, 1720), (x + 10, 1630)], 6)
        k.o(330, 1650, 112, 78, WHITE, 10); k.o(336, 1650, 48, 38, (255, 140, 50), 7)
        for x in (720, 800): l([(x, 1640), (x + 190, 700)], 27, INK, False); l([(x, 1640), (x + 190, 700)], 15, (196, 98, 52), False)
    im, x, y = k.cut(); return im, x, y
def put(c, name, M=I, s=0): im, x, y = prop(name, s); blit(c, im, M @ mv(x, y) @ rs(0, 1 / nen.K), I)
PX, PY, PW, PH = 242, 600, 600, 1090                                           # khung màn hình điện thoại
def hold(c, f, scr, thumb=0.):                                                 # POV: hai tay mèo ôm điện thoại
    M = mv(5 * np.sin(f / 9.), 7 * np.sin(f / 7.)); k = (f // 6) % 2; put(c, 'phone', M, k); a = np.dstack([scr, np.full((PH, PW), 255, 'uint8')]); blit(c, a, M @ mv(PX, PY), I); put(c, 'pawL', M @ about(-20, 1350, 0, 1.08, 1.08), k); put(c, 'thumb', M @ about(1090, 1420, 0, 1.2, 1.2) @ about(1080, 1800, 7 * thumb), k)
def screen(bg): im = Image.new('RGB', (PW, PH), bg); return im, ImageDraw.Draw(im)
def spr(im, name, k, box, rot=0):                                              # dán một món trong phòng lên màn hình
    a = N[f'{name}{k}'][0]; q = np.array(im).astype(np.float32); s = min(box[2] / a.shape[1], box[3] / a.shape[0]); blit(q, a, mv(box[0], box[1]) @ rs(rot, s) @ mv(-a.shape[1] / 2, -a.shape[0] / 2), I); return Image.fromarray(q.clip(0, 255).astype('uint8'))
vnd = lambda v: f'{int(v):,}'.replace(',', '.') + 'đ'

BILL = ((14, 'lương về', 8000000), (28, 'tiền trọ', -3500000), (39, 'sale 1.1', -2890000), (49, 'giày giảm 50%', -1290000), (58, 'trà sữa cả phòng', -283000))
def wallet(g):                                                                 # số dư tụt dần
    im, d = screen((236, 250, 246)); d.rectangle((0, 0, PW, 330), fill=(34, 150, 146)); d.text((36, 34), '9:41', font=F('Itim', 38), fill=WHITE); d.text((300, 112), 'ví của mình', font=F('Itim', 52), fill=WHITE, anchor='mm'); v = sum(m * float(np.clip((g - t) / 7, 0, 1)) for t, _, m in BILL)
    d.text((300 + (6 * np.sin(g * 2.5) if 28 < g < 66 else 0), 222), vnd(round(v / 1000) * 1000), font=F('Bangers', 108), fill=YEL if v > 1e6 or g < 28 else (255, 190, 180), anchor='mm')
    n = [b for b in BILL if g > b[0]]
    for i, (t, s, m) in enumerate(n[::-1]): y = 356 + i * 138 - 138 * (1 - ez(g, n[-1][0], n[-1][0] + 4)) * (i > 0); d.rounded_rectangle((22, y, PW - 22, y + 122), 22, fill=WHITE, outline=INK, width=5); d.text((46, y + 60), s, font=F('Itim', 38), fill=INK, anchor='lm'); d.text((PW - 44, y + 60), ('+' if m > 0 else '-') + vnd(abs(m)), font=F('Itim', 40), fill=(30, 140, 90) if m > 0 else RED, anchor='rm')
    return np.array(im)
FEED = (('bowl', (255, 132, 60), 'mukbang 3kg mì'), ('gecko', (72, 198, 188), 'thằn lằn bắt trend'), ('cactus', (255, 170, 190), 'chữa lành cùng xương rồng'), ('fan', (150, 110, 210), 'ASMR tiếng quạt 10 tiếng'), ('sofa', (255, 214, 70), '3 mẹo để ngủ sớm')); CLOCK = ('23:00', '00:12', '01:35', '02:50', '03:47'); STEP = 14
def post(i, g):
    n, col, s = FEED[i]; im, d = screen(col)
    for a in range(12): x = a / 12 * 6.283 + g / 20.; d.polygon([(300, 500), (300 + 900 * np.cos(x), 500 + 900 * np.sin(x)), (300 + 900 * np.cos(x + .26), 500 + 900 * np.sin(x + .26))], fill=tuple(min(255, v + 22) for v in col))
    im = spr(im, n, (g // 3) % 3, (290, 470 + 24 * abs(np.sin(g * .7)), 400, 440), 12 * np.sin(g * .7)); d = ImageDraw.Draw(im); d.rectangle((0, 116, PW, 216), fill=INK); d.text((300, 166), s, font=F('Itim', 46), fill=WHITE, anchor='mm'); d.rectangle((0, 860, PW, PH), fill=INK); d.text((300, 960), '@khong_ngu_duoc', font=F('Itim', 38), fill=(180, 180, 190), anchor='mm')
    q = 1 + .12 * np.sin(g * .8); d.polygon([(540 + q * a, 610 + q * b) for a, b in ((0, 34), (-36, -2), (-34, -24), (-16, -32), (0, -16), (16, -32), (34, -24), (36, -2))], fill=RED, outline=INK, width=5); return np.array(im)
def feed(g):
    i = min(len(FEED) - 1, g // STEP); u = ez(g % STEP, 0, 5) if i and g // STEP == i else 1; a = post(i, g)
    if u < 1: b = post(i - 1, g); y = int(PH * u); a = np.vstack([b[y:], a[:y]]) if 0 < y else b
    im = Image.fromarray(a); d = ImageDraw.Draw(im); d.rounded_rectangle((190, 18, 410, 92), 30, fill=INK); d.text((300, 55), CLOCK[i], font=F('Itim', 54), fill=WHITE, anchor='mm'); return np.array(im), 1 - u


# ================= từng cảnh
def frame(f):
    if f < S['vi']:                                                            # bìa: DOLLY IN, pháo hoa ngoài cửa sổ
        t = 1.02 * ez(f, 6, 76); D = dolly(t, 540, 1090, 1130); bl = blink(f, (30, 58)); c = room(f, D, gaze=-.1, fire=676 + f, mid=lambda c: (guy(c, f, D(2.1), lambda q: 930, gx=-1, gy=.2, lid=blink(f, (44,), 2.6)), cat(c, f, D(1.8), x=505, gx=key(f, [(0, -.4), (14, 0)]), lid=max(.1, bl), big=1.05)))
        card(c, f, -9, 'Mục tiêu năm mới', 'năm nay mình khác rồi nha'); lab(c, f, 14, 'mình', 440, 1560 + 90 * t, end=60); lab(c, f, 24, 'cuộc đời', 915, 1500 + 60 * t, 4, YEL, end=60); return c
    if f < S['luong']:                                                         # POV: ví của mình
        g = f - S['vi']; z = 1.25 + .5 * ez(g, 0, 88); C = cam(560, 1130 + 285 * ez(g, 18, 36), z, 0, 760); c = room(f, flat(C), gaze=0, blur=5, front=False, mid=lambda c: guy(c, f, C, lambda q: 560, gx=-.1, gy=1., lid=blink(g, (46,), 2.6))); hold(c, f, wallet(g), bump(g, 40, 4)); c = lids(c, ez(g, 0, 9) - .75 * bump(g, 72, 2)); card(c, f, S['vi'] + 4, 'Tiết kiệm tiền', 'POV: ngày lương về', '1', S['vi'] + 74); return c
    if f < S['dem']:                                                           # lương bị đội đi
        g = f - S['luong']; D = dolly(.12 * ez(g, 0, 60), 540, 1010, 1010); xf = lambda q: 470 + (-420 - 470) * ez(q - S['luong'], 22, 62)
        c = room(f, D, gaze=np.clip((xf(f) - 600) / 400, -1, 1), full=False, mid=lambda c: (cat(c, f, D(1.9), x=780, gx=key(g, [(0, -.7), (30, -1)]), lid=blink(g, (14, 48)), sad=ez(g, 4, 16), big=.62, mouth=.8 * (g > 6), hop=60 * bump(g, 5, 3), arm=22 * bump(g, 6, 6)), guy(c, f, D(1.8), xf, gx=.7 if g < 20 else -.5, lid=blink(g, (12,), 2.4), load=lambda t: (p.obj(c, 'bowl', f, D(1.8), mv(*t) @ rs(-5 + 3 * np.sin(f * .7), 1) @ mv(-151, -1592)), p.steam(c, (t[0], t[1] - 170), f, D(1.8))))))
        x = xf(f); lab(c, f, S['luong'] + 4, 'lương tháng này', x + 210, 640, 3, YEL); lab(c, f, S['luong'] + 10, 'sale 1.1', x, 1510, 3); lab(c, f, S['luong'] + 16, 'mình', 790, 1510); card(c, f, 0, 'Tiết kiệm tiền', 'lương về được đúng 4 phút', '1', 1); return c
    if f < S['luot']:                                                          # đêm: DOLLY IN vào mắt mèo
        g = f - S['dem']; t = .95 * ez(g, 0, 54); D = dolly(t, 540, 1080, 1090); st = dict(x=540, gx=.12 * np.sin(g / 3.), gy=.8, lid=max(.3, blink(g, (24, 44))), sad=.6, big=1.05); q = D(1.8) @ [540, 1330, 1]; c = room(f, D, gaze=0, sleep=1., mid=lambda c: cat(c, f, D(1.8), **st)); c = night(c, q[0], q[1], D(1.8)[0, 0], 1 + .12 * np.sin(g * 1.3)); cat(c, f, D(1.8), eyes=1, **st)
        o = np.zeros((300, 200, 4), 'uint8'); cv2.rectangle(o, (30, 30), (170, 270), (*INK, 255), 26, cv2.LINE_AA); cv2.rectangle(o, (30, 30), (170, 270), (60, 62, 80, 255), -1); cv2.circle(o, (62, 62), 15, (*INK, 255), -1, cv2.LINE_AA); blit(c, o, mv(448, 1345) @ rs(-6 + np.sin(g / 4.), .86), D(1.7))
        card(c, f, S['dem'] + 2, 'Ngủ trước 11 giờ', '"thêm 1 clip nữa thôi"', '2'); return c
    if f < S['nghi']:                                                          # POV lướt điện thoại, rồi màn hình tắt soi thấy mặt mình
        g = f - S['luot']; c = room(f, flat(cam(540, 900, 1.15, 2)), sleep=1., blur=7, front=False); c = night(c, 540, 1150, 1.7, .8 if f < S['guong'] else .1)
        if f < S['guong']: a, th = feed(g); hold(c, f, a, th * (g > STEP)); c = lids(c, min(ez(g, 0, 7), 1 - .8 * bump(g, 40, 2.2)) - .25 * ez(g, 44, 74))
        else:
            h = f - S['guong']; r = np.zeros((H, W, 3), np.float32); r[:] = (26, 28, 44); cat(r, f, cam(540, 1040, 1.72, 0, 1140), x=540, gx=0, gy=.1, lid=max(.38, blink(h, (18,), 2)), sad=1, big=1.02, shade=0); r = r[PY:PY + PH, PX:PX + PW] * np.array([.5, .55, .74]) * ez(h, 2, 9); hold(c, f, r.clip(0, 255).astype('uint8')); lab(c, f, S['guong'] + 9, 'mình, sáng 7 giờ học', 540, 1610, -3, WHITE, 52)
        card(c, f, 0, 'Ngủ trước 11 giờ', 'POV: hồi nãy mới 11 giờ mà', '2', S['guong'] + 4); return c
    if f < S['hop']:                                                           # DOLLY ZOOM: nền lùi, mặt mèo đứng yên
        g = f - S['nghi']; u = ez(g, 6, 46); D = lambda d: mv(540, 1050) @ rs(1.5 * np.sin(g / 6.) * u, (1.75 if d < 2 else 2.75 - 1.6 * u)) @ mv(-540, -1040); c = room(f, D, blur=1 + 2 * u, front=False, gaze=0, mid=lambda c: cat(c, f, D(1.8), gx=0, gy=0, lid=blink(g, (4,)), sad=u, big=1.05 - .5 * u, sweat=g > 14)); r = cv2.GaussianBlur(cv2.ellipse(np.zeros((H, W), 'uint8'), (540, 1060), (640, 900), 0, 0, 360, 255, -1), (0, 0), 120)[..., None] / 255.; c = (c * (1 - .75 * u * (1 - r))).astype(np.float32); card(c, f, S['nghi'] + 2, 'Bớt overthinking', '2 giờ sáng, họp khẩn trong đầu', '3'); return c
    if f < S['clean']:                                                         # bốn đôi mắt
        g = f - S['hop']; z = 1 + .1 * ez(g, 0, 66); c = np.full((H, W, 3), 13, np.float32); h = 366; gz = key(g, [(0, -.1), (30, .8), (38, -.8), (46, 0)])
        V = [(lambda C: room(f, flat(C), blur=5, front=False, mid=lambda c: cat(c, f, C, x=540, gx=gz, gy=.4, lid=blink(g, (24, 52)), sad=1, big=.6, sweat=1)), cam(540, 1000, 2.1 * z)), (lambda C: room(f, flat(C), blur=5, front=False, mid=lambda c: guy(c, f, C, lambda q: 560, gx=-.6, gy=.2, lid=blink(g, (30,), 2.6))), cam(520, 1150, 2.1 * z)), (lambda C: room(f, flat(C), front=False, gaze=-.2), cam(657, 452, 4. * z, 3)), (lambda C: room(f, flat(C), front=False, gaze=.2), cam(378, 480, 4.2 * z, -3))]
        for i, (fn, C) in enumerate(V):
            if g >= i * 7: s = fn(C)[960 - h // 2:960 + h // 2]; x = int(W * (1 - ez(g, i * 7, i * 7 + 5))); y = 392 + i * 380; c[y:y + h, x:] = s[:, :W - x]
        for i, (s, x) in enumerate((('mình', 980), ('câu mình lỡ nói\nhồi lớp 8', 210), ('tin nhắn "ừ."\nkhông icon', 850), ('"tương lai em\ntính sao?"', 210))): lab(c, f, S['hop'] + i * 7 + 4, s, x, 640 + i * 380, 3 if i % 2 else -3, YEL if i else WHITE, 50)
        card(c, f, 0, 'Bớt overthinking', '2 giờ sáng, họp khẩn trong đầu', '3', S['hop'] + 50); return c
    if f < S['to']:                                                            # healthy: ngày 1
        g = f - S['clean']; D = dolly(.35 * ez(g, 0, 48), 420, 1180, 1160); c = room(f, D, gaze=-.6, mid=lambda c: cat(c, f, D(1.8), x=600, gx=key(g, [(0, .1), (14, -1), (24, .2), (31, -1)]), gy=key(g, [(0, 0), (14, .9), (24, 0), (31, .9)]), lid=blink(g, (12, 28)), big=1 + .15 * ez(g, 30, 40), sad=.3, drool=g > 30)); lab(c, f, S['clean'] + 7, 'mới đăng story\n"eat clean ngày 1"', 730, 1560, 3); lab(c, f, S['clean'] + 16, 'mì gói lúc nửa đêm', 230, 1130, -4, YEL, 46); card(c, f, S['clean'] + 1, 'Sống healthy', 'giữ được từ sáng tới… trưa', '4'); return c
    if f < S['ta']:                                                            # POV của tô mì
        g = f - S['to']; z = 1.75 + .65 * ez(g, 4, 58); C = cam(540, 1020, z, 2 * np.sin(g / 14.), 1030); c = room(f, flat(C), blur=6, front=False, mid=lambda c: cat(c, f, C, x=540, gx=.1 * np.sin(g / 5.), gy=1., lid=blink(g, (20, 38)), big=1.15, sad=.25, drool=1, mouth=.75 * (g > 44), shade=0)); put(c, 'soup', mv(0, 60 + 8 * np.sin(g / 8.)), (f // 6) % 2); put(c, 'rim', I, (f // 6) % 2)
        for i in range(3):                                                     # khói bốc trước mặt
            q = [(250 + i * 290 + 34 * np.sin(g / 7. + i * 2 + j * 1.2), 1560 - j * 130) for j in range(6)]; o = np.zeros((H, W, 4), 'uint8'); stroke(o, q, 30, WHITE, .2); blit(c, (o * .5).astype('uint8'), I, I)
        card(c, f, 0, 'Sống healthy', 'POV: bạn là tô mì', '4', S['to'] + 44); return c
    if f < S['ket']:                                                           # tập tạ
        g = f - S['ta']; st = ez(g, 16, 22) * (1 - ez(g, 58, 62)); up = ez(g, 62, 72); sh = st * 7 * np.sin(g * 2.9); xf = lambda q: key(q - S['ta'], [(0, 1500), (74, 700)], 20) if q - S['ta'] < 104 else 700 - 1300 * ez(q - S['ta'], 104, 136); D = dolly(.1 * ez(g, 0, 60) + .02 * st * np.sin(g * 2.3), 540, 1030, 1030); take = 97
        def mid(c):
            C = D(1.8); cat(c, f, C, x=430, gx=key(g, [(0, 0), (78, .9), (106, -.9)]), gy=key(g, [(0, .9), (60, .1)]), lid=max(.55 * st, .25 * up, blink(g, (8, 70, 100))), sad=max(.2 * st, up), big=1 - .3 * st, mouth=.9 * bump(g, 66, 5), sl=up, sig=bump(g, 65, 5), shake=sh, arm=-5 * st, sweat=st > .5); guy(c, f, C, xf, gx=-1 if g < 104 else -.4, gy=.8 if g < 104 else .1, lid=blink(g, (92,), 2.6))
            u = float(np.clip((g - take) / 6., 0, 1)); t = p.HAT_TOP(f + 3000); M = mv(430 + sh * .4 + (t[0] - 430) * u, 1795 + (t[1] - 1795) * u - 160 * np.sin(np.pi * u)) @ rs(sh * .12 + 3 * u * np.sin(f * .7), .82) @ mv(-540, -1740); im, x, y = prop('bar', (f // 6) % 2); blit(c, im, M @ mv(x, y) @ rs(0, .5), C)
        c = room(f, D, full=False, front=False, gaze=np.clip((xf(f) - 600) / 400, -1, 1) if g > 74 else -.2, mid=mid); lab(c, f, S['ta'] + 8, 'đồ tập: 2 triệu\nsố buổi tập: 0', 830, 1000, 4, WHITE, 50, S['ta'] + 74); lab(c, f, S['ta'] + 28, 'tạ 5kg', 430, 1700, -2, YEL, 50, S['ta'] + 96); card(c, f, S['ta'] + 1, 'Tập gym', 'tạ không nhúc nhích, mình thì có', '5', S['ta'] + 64); return c
    g = f - S['ket']; c = np.zeros((H, W, 3), np.float32); c[:] = p.PAPER; z = 1.0 + .22 * ez(g, 0, 90); C = cam(540 + 40 * ez(g, 0, 90), 1240, z, 0, 1230)     # kết
    cat(c, f, C, x=412, gx=key(g, [(0, 0), (20, 1), (62, 0)]), gy=.1, lid=max(.42, blink(g, (16, 60, 88))), sad=1, bowl=1, sl=.6); card(c, f, S['ket'] + 2, 'Thôi, hẹn năm sau', 'bạn rớt mục tiêu nào trước?')
    for i, s in enumerate(('1  tiết kiệm', '2  ngủ sớm', '3  bớt nghĩ', '4  healthy', '5  tập gym')): lab(c, f, S['ket'] + 14 + i * 7, s, 820, 560 + i * 138, (-2, 2)[i % 2], YEL, 56)
    lab(c, f, S['ket'] + 56, 'comment số, mình khóc chung', 520, 1500, -2, WHITE, 58); return c


if __name__ == '__main__':
    load(); os.makedirs(HERE + '/tmp', exist_ok=True); out = lambda f: cv2.convertScaleAbs(np.clip(frame(f), 0, 255))
    if sys.argv[1] == 'still':
        fs = list(map(int, sys.argv[2:])); t = [cv2.resize(out(f), (270, 480), interpolation=cv2.INTER_AREA) for f in fs]; n = 8; t += [np.zeros_like(t[0])] * (-len(t) % n); cv2.imwrite(HERE + '/tmp/bang-clip.png', np.vstack([np.hstack(t[i:i + n]) for i in range(0, len(t), n)])[..., ::-1])
    else:
        i, n = int(sys.argv[2]), int(sys.argv[3]); a, b = END * i // n, END * (i + 1) // n
        q = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', f'{HERE}/tmp/c{i}.mp4'], stdin=subprocess.PIPE)
        for f in range(a, b): q.stdin.write(out(f).tobytes())
        q.stdin.close(); q.wait()

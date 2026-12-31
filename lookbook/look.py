"""Fashion film 'Bất lực': phông trống, trọn phom dáng, cắt theo nhịp, speed ramp, màu trầm, film grain.
100% khung cắt nằm trên nhịp: 96 nhịp/phút, 1 nhịp = 15 khung.
python3 look.py still 0 30 ... -> tmp/bang.png | python3 look.py part i n -> tmp/k<i>.mp4"""
import os, sys, subprocess
from functools import lru_cache
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../content-genz')
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import clip as k
from clip import W, H, FPS, INK, p, rig, nen, blit, mv, rs, about, key, ez, bump, sm, blink, stroke, I
B = 15; END = 44 * B; hatch = p.shadow
def soft(c, x, C, y=1720, w=150):                                              # bóng đổ mềm + chút gạch mực cho khớp nét
    q = C @ [x, y, 1]; z = abs(C[1, 1]); m = np.zeros((H // 4, W // 4), np.float32); cv2.ellipse(m, (int(q[0] / 4 + 16 * z), int(q[1] / 4)), (int(w * z / 2.7), max(1, int(9 * z))), 0, 0, 360, 1., -1); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 7 * z), (W, H))[..., None]; c *= 1 - .55 * m; hatch(c, 0, mv(q[0], q[1]) @ rs(0, z), 0, w * .72)
p.shadow = soft


# ---- phông studio: tường liền sàn, một vệt nắng xiên
TONE = dict(cat=(176, 166, 150), dat=(168, 120, 98), reu=(122, 128, 104), xanh=(98, 124, 130), than=(56, 58, 68))
yy, xx = np.mgrid[:H, :W].astype(np.float32)
def studio(tone, C, sun=1., slide=0.):
    z = C[1, 1]; Y = (yy - C[1, 2]) / z; X = (xx - C[0, 2]) / z; v = np.array(TONE[tone], np.float32); fl = 1 / (1 + np.exp(-(Y - 1590) / 46)); g = .80 + .16 * np.exp(-(((X - 430) / 620) ** 2 + ((Y - 1050) / 800) ** 2)) + .10 * fl - .10 * np.clip((Y - 1800) / 500, 0, 1)
    u = X + .42 * (Y - 900) + slide; s = 1 / (1 + np.exp(-(u - 210) / 26)) * (1 / (1 + np.exp((u - 640) / 26))) * (1 - fl) / (1 + np.exp(-(Y - 480) / 60)); bar = 1 - .55 * np.exp(-((u - 425) / 15) ** 2); g = g + .15 * sun * s * bar; return (v * g[..., None]).astype(np.float32)


# ---- máy quay chậm, luôn thấy trọn từ tai tới chân
cam = lambda x, z, r=0., sy=1010: mv(540, sy) @ rs(r, z) @ mv(-x, -1262)
def ramp(ks, n):                                                               # [(khung, tốc độ)...] -> thời gian trong cảnh
    f = np.arange(n * 8 + 1) / 8; v = np.interp(f, [a for a, _ in ks], [b for _, b in ks]); v = np.convolve(np.pad(v, 12, 'edge'), np.ones(25) / 25, 'valid'); T = np.r_[0, np.cumsum((v[1:] + v[:-1]) / 16)]; return lambda q: float(np.interp(q, f, T))
def bowl_on(c, M, t, C, u=0., name='bowl'): a = (M @ [650, 262, 1])[:2]; p.obj(c, name, t, C, mv(*a) @ rs(4 + 3 * np.sin(t / 14.), 1.12) @ mv(-151, -1592)); C[0, 0] == C[1, 1] and p.steam(c, (a[0], a[1] - 190), t, C)
def bowl_guy(c, t, C): return lambda a: (p.obj(c, 'bowl', t, C, mv(*a) @ rs(-5 + 3 * np.sin(t * .75), 1.12) @ mv(-151, -1592)), p.steam(c, (a[0], a[1] - 190), t, C))
def barbell(c, t, C, M): im, x, y = k.prop('bar', int(t // 6) % 2); blit(c, im, M @ mv(x, y) @ rs(0, .5), C)
def phone(c, C, x, r=0.):
    o = np.zeros((300, 200, 4), 'uint8'); cv2.rectangle(o, (30, 30), (170, 270), (*INK, 255), 26, cv2.LINE_AA); cv2.rectangle(o, (30, 30), (170, 270), (60, 62, 80, 255), -1); cv2.circle(o, (62, 62), 15, (*INK, 255), -1, cv2.LINE_AA); blit(c, o, mv(x - 92, 1345) @ rs(-6 + r, .86), C)
def dim(c, tone, C, a, fn):                                                    # nhân vật lùi vào nền
    q = c.copy(); fn(q); c[:] = c * (1 - a) + q * a
turn = lambda C, x, th: C @ about(x, 0, 0, (1 if np.cos(th) >= 0 else -1) * max(.06, abs(np.cos(th))), 1)      # xoay người kiểu bàn quay


# ================= các cảnh, t là thời gian đã qua speed ramp
def runway(t): u = sm(t / 42.); C = cam(540, .52 + .66 * u, 0, 1010); c = studio('cat', C, slide=60 - 2 * t); k.cat(c, t, C, x=540 + 9 * np.sin(t * np.pi / 7.5) * (1 - u), hop=18 * abs(np.sin(t * np.pi / 7.5)) * (1 - u), gx=0, gy=0, lid=.3, sad=.1, arm=9 * np.sin(t * np.pi / 7.5) * (1 - u)); return c
def front(t): C = cam(540, 1.22 + .0016 * t); c = studio('cat', C, slide=-60); k.cat(c, t, C, gx=0, lid=max(.38, blink(t, (14,), 3)), sad=.4); return c
def pose(tone, z, x, cx, th=0, **s):
    def fn(t): C = cam(cx + .5 * t, z, 0); c = studio(tone, C, slide=x - 540); k.cat(c, t, turn(C, x, th), x=x, **s); return c
    return fn
def duo(t): C = cam(556 - .2 * t, .97); c = studio('reu', C); k.cat(c, t, C, x=330, gx=.9, lid=.35, sad=.5); k.guy(c, t, C, lambda q: 770, gx=-1, gy=.2, lid=.0); return c
def look1(t):                                                                  # 01: tô mì như cái nón, bị cuỗm mất
    xf = lambda q: 1480 - 16 * (q - 12); C = cam(540 - .22 * t, 1.12); c = studio('dat', C, slide=-.6 * t); u = np.clip((t - 58) / 8., 0, 1); g = key(t, [(0, 0), (14, .9), (74, 0), (78, -.9), (124, 0)], 6)
    M = k.cat(c, t, C, x=385, gx=g, gy=key(t, [(0, 0), (60, -.9), (70, 0)], 4), lid=max(.3 - .3 * bump(t, 60, 9), blink(t, (134,), 3)), sad=ez(t, 58, 74), big=1 - .35 * bump(t, 61, 10))
    if u <= 0: bowl_on(c, M, t, C)
    a = (M @ [650, 262, 1])[:2]
    def ld(b): q = a * (1 - u) + np.array(b) * u - [0, 150 * np.sin(np.pi * u)]; p.obj(c, 'bowl', t, C, mv(*q) @ rs(-5 + 3 * np.sin(t * .75), 1.12) @ mv(-151, -1592)); p.steam(c, (q[0], q[1] - 190), t, C)
    if xf(t) < 1450 and xf(t) > -480: k.guy(c, t, C, xf, gx=-1 if u < 1 else -.4, gy=.1, lid=blink(t, (60,), 3), load=ld if u > 0 else None)
    return c
def look2(z):                                                                  # 02: ánh điện thoại
    def fn(t):
        C = cam(540, z + .0014 * t); c = studio('than', C, .2); s = dict(x=540, gx=.1 * np.sin(t / 5.), gy=.8, lid=max(.34 + .1 * np.sin(t / 9.), blink(t, (20,), 3)), sad=.7); k.cat(c, t, C, **s); q = C @ [540, 1340, 1]; g = np.exp(-(((xx - q[0]) / (330 * z)) ** 2 + ((yy - q[1]) / (430 * z)) ** 2))[..., None]; c = (c * (np.array([.30, .30, .40]) + g * np.array([.55, .66, .74]))).astype(np.float32); s['lid'] < .75 and k.cat(c, t, C, eyes=1, **s); phone(c, C, 540, np.sin(t / 5.)); return c
    return fn
def look3(n):                                                                  # 03: mỗi nhịp thêm vài bản sao đứng nhìn
    def fn(t):
        C = cam(540, 1.10 + .001 * (t + 15 * n)); c = studio('reu', C); snap = n >= 3
        for i in (2, 1):
            if n >= i:
                for sg in (-1, 1): x = 540 + sg * (205 + 150 * (i - 1)); dim(c, 'reu', C, .72 - .26 * (i - 1), lambda q: k.cat(q, t + 9 * i, C @ about(x, 1716 - 46 * i, 0, 1 - .15 * i, 1 - .15 * i, dy=0), x=x, gx=-sg * (.95 if snap else 0), gy=0, lid=0 if snap else .35, big=.8, sad=0))
        k.cat(c, t, C, x=540, gx=0, gy=.1, lid=max(.1 if snap else .32, blink(t, (9,), 2) * snap), sad=.4 + .2 * n, big=1 - .14 * n, sweat=snap); return c
    return fn
def look4(done):                                                               # 04: cắt nhảy, tô đã sạch
    def fn(t):
        C = cam(478 + .3 * t, 1.08); c = studio('xanh', C); D = C @ mv(20, -110); soft(c, 170, C, 1742, 150); k.cat(c, t, C, x=640, gx=0 if done else -1, gy=.05 if done else .85, lid=max(.4, blink(t, (17,), 3)) if done else 0, sad=.6 * done, big=1 if done else 1.15, drool=not done); p.obj(c, 'stool', t, D); p.obj(c, 'empty' if done else 'bowl', t, D); done or p.steam(c, (150, 1420), t, D)
        if done:                                                               # còn dính một sợi
            o = np.zeros((300, 140, 4), 'uint8'); n = [(70 + 12 * np.sin(j + t / 7.), 10 + j * 32) for j in range(7)]; stroke(o, n, 24, INK, .8); stroke(o, n, 13, nen.YEL, .8); q = mv(640, 1716) @ rs(0, .53) @ mv(-639, -1814); a = (q @ [*rig.P(398, 672), 1])[:2]; blit(c, o, mv(*a) @ rs(0, .5) @ mv(-70, -10), C)
        return c
    return fn
def look5(t):                                                                  # 05: tạ 5kg
    xf = lambda q: 1480 - 16 * (q - 34); C = cam(540 - .16 * t, 1.12); c = studio('cat', C, slide=.5 * t); st = ez(t, 2, 8) * (1 - ez(t, 26, 32)); u = np.clip((t - 76) / 8., 0, 1); sh = 5 * st * np.sin(t * 2.7); up = ez(t, 28, 36)
    k.cat(c, t, C, x=385, gx=key(t, [(0, 0), (40, .9), (96, 0), (98, -.9), (150, 0)], 6), gy=key(t, [(0, .9), (30, .1), (76, .8), (84, -.2), (92, .1)], 4), lid=max(.5 * st, .3 * up - .3 * bump(t, 80, 9), blink(t, (158,), 3)), sad=max(.2 * st, up), big=1 - .3 * st, shake=sh, sl=.7 * up, sweat=st > .5, mouth=.8 * bump(t, 30, 4)); x = xf(t)
    if -480 < x < 1450: k.guy(c, t, C, xf, gx=-1, gy=.7 if u < 1 else .1, lid=blink(t, (80,), 3))
    a = p.HAT_TOP(t + 3000) if u > 0 else (0, 0)
    if x > -640: barbell(c, t, C, mv(385 + .4 * sh + (a[0] - 385) * u, 1795 + (a[1] - 1795) * u - 190 * np.sin(np.pi * u)) @ rs(.1 * sh + 3 * u * np.sin(t * .75), .7) @ mv(-540, -1740))
    return c
def spin(t):                                                                   # xoay một vòng đổi một món
    th = t * np.pi / 15; n = int(t // 15); C = cam(540, 1.12); c = studio(('dat', 'xanh', 'reu', 'than', 'cat')[n % 5], C); Q = turn(C, 540, th + np.pi / 2 * 0); M = k.cat(c, t, Q, x=540, lid=.35, sad=.6, bowl=n % 4 == 3, arm=14)
    if n % 4 == 0: bowl_on(c, M, t, Q)
    if n % 4 == 1: phone(c, Q, 540)
    if n % 4 == 2: barbell(c, t, Q, mv(540, 1420) @ rs(-4, .72) @ mv(-540, -1650))
    return c
def last(t): C = cam(562, .92 + .0008 * t); c = studio('cat', C, slide=-.5 * t); k.cat(c, t, C, x=318, gx=key(t, [(0, 0), (28, 1), (56, 0)], 4), lid=max(.4, blink(t, (12, 70), 3)), sad=1, bowl=1, sl=.7 * ez(t, 40, 60), sig=ez(t, 58, 64) - ez(t, 72, 78), mouth=.8 * (ez(t, 58, 64) - ez(t, 72, 78))); k.guy(c, t, C, lambda q: 780, gx=key(t, [(0, -.3), (30, -1), (45, -.3)], 4), gy=.1, lid=blink(t, (44, 74), 3)); return c


# (nhịp đầu, nhịp cuối, cảnh, đường tốc độ, chữ)
SHOT = [(0, 2, runway, [(0, 3.2), (12, 1.6), (22, .35), (30, .3)], ''), (2, 4, front, None, 'bất lực, bst năm mới'), (4, 5, pose('dat', 1.2, 540, 520, gx=.9, lid=.3, sad=.2), None, ''), (5, 6, pose('xanh', .78, 640, 540, np.pi, gx=.6, lid=.35, sad=.5), None, ''), (6, 7, duo, None, ''), (7, 8, pose('than', 1.24, 540, 550, gx=0, gy=-.2, lid=.45, sad=1, sl=.7), None, ''),
        (8, 16, look1, [(0, .45), (28, .45), (31, 3.3), (43, 3.3), (47, .17), (76, .17), (81, 3.6), (100, 3.4), (105, .8), (120, .6)], '01  tiết kiệm'), (16, 18, look2(1.04), None, '02  ngủ sớm'), (18, 20, look2(1.24), None, '02  ngủ sớm'), (20, 21, look3(0), None, '03  bớt nghĩ'), (21, 22, look3(1), None, '03  bớt nghĩ'), (22, 23, look3(2), None, '03  bớt nghĩ'), (23, 24, look3(3), None, '03  bớt nghĩ'),
        (24, 26, look4(0), None, '04  healthy'), (26, 28, look4(1), None, '04  healthy'), (28, 36, look5, [(0, 1.), (30, 1.), (33, 3.3), (43, 3.3), (47, .22), (77, .22), (81, 3.6), (100, 3.4), (105, .8), (120, .6)], '05  tập gym'), (36, 38, spin, [(0, 1.2), (8, 3.6), (22, 3.6), (30, .6)], ''), (38, 44, last, None, 'bất lực.')]
SHOT = [(a * B, b * B, fn, ramp(r, (b - a) * B) if r else float, s) for a, b, fn, r, s in SHOT]


# ================= màu trầm, giảm bão hòa, hạt phim
yv = np.exp(-(((xx - 540) / 900) ** 2 + ((yy - 980) / 1500) ** 2) * .9)[..., None]
def grade(c, f):
    c = np.clip(c, 0, 255) / 255.; y = c @ np.array([.3, .59, .11], np.float32); y = y[..., None]; c = y + (c - y) * .58; c = c * (.62 + .38 * yv); c = .045 + .87 * np.clip(c, 0, 1) ** 1.10; w = np.clip(y, 0, 1); c = c * (1 + (w - .45) * np.array([.07, .02, -.07], np.float32))
    b = cv2.GaussianBlur(cv2.resize(np.clip(c - .72, 0, 1), (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 9); c = c + cv2.resize(b, (W, H)) * np.array([.22, .15, .10], np.float32)                                       # vầng sáng nhẹ quanh vùng trắng
    r = np.random.default_rng(f); n = r.normal(0, 1, (H * 2 // 3, W * 2 // 3)).astype(np.float32); n = cv2.resize(n, (W, H), interpolation=cv2.INTER_LINEAR) * 1.45; m = .5 + .5 * np.exp(-((w - .45) / .33) ** 2); return ((c + n[..., None] * .030 * m) * 255).astype(np.float32)
@lru_cache(None)
def words(s, end): f = ImageFont.truetype(HERE + '/font/BeVietnamPro_400Regular.ttf', 58 if end else 42); im = Image.new('L', (900, 110)); ImageDraw.Draw(im).text((450 if end else 4, 55), s, font=f, fill=255, anchor='mm' if end else 'lm'); return np.array(im, np.float32)[..., None] / 255.
def frame(f):
    a, b, fn, r, s = next(q for q in SHOT if q[0] <= f < q[1]); g = f - a; t, v = r(g), r(min(b - a, g + 1)) - r(g)
    c = fn(t) if v < 1.5 else np.mean([fn(t + v * .8 * i / 11) for i in range(12)], 0).astype(np.float32)          # đoạn tua nhanh có nhòe chuyển động
    c = grade(c, f)
    if s and (b < END or f >= 40 * B): q = words(s, b == END); x, y = (90, 170) if b == END else (92, 150); d = np.array([236, 230, 218]); c[y:y + 110, x:x + 900] = c[y:y + 110, x:x + 900] * (1 - .92 * q) + d * .92 * q
    if f >= END - 6: c *= (END - f) / 7.
    return c


def small(f): return cv2.resize(cv2.convertScaleAbs(np.clip(frame(f), 0, 255)), (270, 480), interpolation=cv2.INTER_AREA)


if __name__ == '__main__':
    k.load(); os.makedirs(HERE + '/tmp', exist_ok=True); out = lambda f: cv2.convertScaleAbs(np.clip(frame(f), 0, 255))
    if sys.argv[1] == 'still':
        fs = list(map(int, sys.argv[2:])); t = __import__('multiprocessing').get_context('fork').Pool(4).map(small, fs, 1); n = 8; t += [np.zeros_like(t[0])] * (-len(t) % n); cv2.imwrite(HERE + '/tmp/bang.png', np.vstack([np.hstack(t[i:i + n]) for i in range(0, len(t), n)])[..., ::-1])
    else:
        i, n = int(sys.argv[2]), int(sys.argv[3]); a, b = END * i // n, END * (i + 1) // n
        q = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '15', '-pix_fmt', 'yuv420p', f'{HERE}/tmp/k{i}.mp4'], stdin=subprocess.PIPE)
        for f in range(a, b): q.stdin.write(out(f).tobytes())
        q.stdin.close(); q.wait()

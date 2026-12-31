"""Tô mì cuối: phim câm, chỉ đối thoại bằng mắt.
python3 phim.py still 0 90 ...  -> tmp/bang.png | python3 phim.py part i n -> tmp/p<i>.mp4"""
import sys, subprocess
import numpy as np, cv2
import rig
from rig import INK, stroke, poly
W, H, FPS = 1080, 1920, 24
T = dict(them=0, phong=30, vao=84, lom=168, xin=212, hoang=262, dau=300, lay=372, nhin=444, di=492, buong=570, tat=660); END = 768
L = None
sm = lambda x: (lambda u: u * u * (3 - 2 * u))(np.clip(x, 0, 1)); ez = lambda f, a, b: float(sm((f - a) / (b - a)))
bump = lambda f, a, w: float(np.exp(-((f - a) / w) ** 2))


def key(f, ks, d=3):
    """Giá trị nhảy nhanh kiểu liếc mắt: [(khung, giá trị)...], mỗi lần đổi mất d khung."""
    v = ks[0][1]
    for t, x in ks[1:]: v = v + (x - v) * ez(f, t, t + d)
    return v


BLINK_C = (22, 62, 118, 196, 290, 338, 398, 552); BLINK_H = (150, 236, 320, 356, 470)
blink = lambda f, l, w=1.6: max(bump(f, b, w) for b in l)

# ---- mắt mèo và mắt con đội nón theo thời gian: đây chính là "lời thoại"
def cat_state(f):
    s = dict(gx=key(f, [(0, -1), (48, .1), (70, -1), (104, 1), (140, -1), (152, 1), (252, 1), (268, -1), (278, 1), (306, 1), (322, -1), (330, 1), (380, .6), (392, .1), (404, -.5), (418, -1), (560, -.9), (584, 0), (690, -.75), (728, 0)]),
             gy=key(f, [(0, .9), (48, 0), (70, .9), (104, .3), (140, .9), (152, .3), (268, .8), (278, .3), (322, .8), (330, .2), (404, .3), (418, .7), (456, .1), (466, -.6), (492, -.2), (584, .1), (690, -.8), (728, .1)]),
             lid=key(f, [(0, 0), (168, .42), (262, 0), (300, .34), (372, .1), (444, 0), (500, .2), (588, .3), (612, .5), (690, .15), (734, .5)], 6),
             sad=key(f, [(0, 0), (456, .6), (492, .75), (588, 1)], 12), big=key(f, [(0, 1.12), (48, 1), (70, 1.1), (104, 1), (168, .92), (262, .6), (300, .85), (372, .9), (444, .7), (480, 1)], 4))
    s['lid'] = max(s['lid'], blink(f, BLINK_C)); s['mouth'] = ez(f, 618, 626) * (1 - ez(f, 644, 652))
    if 616 < f < 650: s['lid'] = max(s['lid'], ez(f, 616, 622) * (1 - ez(f, 644, 650)))
    return s


def hat_state(f):
    g = key(f, [(0, -.3), (136, -1), (154, -.5), (212, -.3), (224, -1), (232, -.3), (246, -1), (256, -.2), (312, -.9), (326, -.1), (344, -.9), (352, -.1), (372, -1), (470, -.2), (500, -1)])
    return dict(gx=g, gy=1. if g < -.8 else .2, lid=max(blink(f, BLINK_H, 2.6), .0))


# ---- dán lớp qua máy quay
def blit(c, im, A, C):
    M = (C @ A)[:2]; h, w = im.shape[:2]; q = (np.array([[0, 0, 1], [w, 0, 1], [0, h, 1], [w, h, 1.]]) @ M.T); x0, y0 = np.maximum(0, np.floor(q.min(0))).astype(int); x1, y1 = np.minimum([c.shape[1], c.shape[0]], np.ceil(q.max(0))).astype(int)
    if x1 <= x0 or y1 <= y0: return
    N = M.copy(); N[:, 2] -= (x0, y0); o = cv2.warpAffine(im, N, (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_AREA if M[0, 0] < .6 else cv2.INTER_LINEAR).astype(np.float32)
    c[y0:y1, x0:x1] = c[y0:y1, x0:x1] * (1 - o[..., 3:] / 255) + o[..., :3]


mv = lambda x, y: np.array([[1, 0, x], [0, 1, y], [0, 0, 1.]])
def rs(a, sx, sy=None): a = np.radians(a); return np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1.]]) @ np.diag([sx, sy or sx, 1])
def about(x, y, a=0, sx=1, sy=1, dx=0, dy=0): return mv(x + dx, y + dy) @ rs(a, sx, sy) @ mv(-x, -y)
def cam(x, y, z, r=0, sy=960): return mv(540, sy) @ rs(r, z) @ mv(-x, -y)


CX, CY, CS = 412, 1716, .53; HS = .56
def shadow(c, x, y, w, C):
    p = C @ [x, y, 1]; m = np.zeros(c.shape[:2], 'uint8'); cv2.ellipse(m, (int(p[0]), int(p[1])), (int(w * C[0, 0]), int(24 * C[0, 0])), 0, 0, 360, 95, -1, cv2.LINE_AA); c *= 1 - (m[..., None] / 255.).astype(np.float32)


def draw_cat(c, f, C, dark=False, over=None):
    s = {**cat_state(f), **(over or {})}; k = (f // 4) % 3; sl = ez(f, 588, 612); sig = ez(f, 612, 622) - ez(f, 626, 646); br = np.sin(f / 9.) * .006 + .02 * sig
    B = mv(CX, CY) @ rs(0, CS) @ mv(-639, -1814); hip = (639, 1600); drop = 34 * sl
    if not dark:
        shadow(c, CX, CY, 150, C); X = lambda q: B @ q; T_ = about(*hip, 0, 1 + .03 * sl, 1 + br - .045 * sl)
        blit(c, L[f'tail{k}'], X(about(830, 1500, 5 * np.sin(f / 11.) + 16 * sl)), C); blit(c, L[f'legs{k}'], X(np.eye(3)), C); blit(c, L[f'torso{k}'], X(T_), C)
        for n, x, sg in (('armL', 540, 1), ('armR', 738, -1)): blit(c, L[f'{n}{k}'], X(about(x, 1030, sg * (2.5 * np.sin(f / 10. + sg) - 4 * sl), dy=drop - 14 * sig)), C)
    h = L[f'head{k}'][:1010].copy() if not dark else np.zeros((1010, 1340, 4), 'uint8')
    rig.cat_face(h, s['gx'], s['gy'], s['lid'], s['sad'], s['big'], s['mouth'], k, dark)
    turn = 3.2 * s['gx'] * (0 if dark else 1) + 5 * sl + 1.2 * np.sin(f / 13.)
    blit(c, h, B @ about(640, 940, turn, dx=5 * s['gx'], dy=drop * 1.5 - 12 * sig + 3 * np.sin(f / 9.) + 14 * blink(f, BLINK_C)), C)


def hat_x(f): return 1500 + (908 - 1500) * ez(f, 84, 128) + (330 - 908) * ez(f, 376, 424) + (-560 - 330) * ez(f, 492, 562)
def draw_hat(c, f, C, bowl):
    x = hat_x(f); v = abs(hat_x(f + 1) - hat_x(f - 1)); g = min(1, v / 8); w = np.sin(f / 6. * np.pi / 1.0); k = (f // 4) % 3; s = hat_state(f); h = L['hat'].copy(); rig.hat_face(h, seed=k, **s)
    y = 1738 - 20 * g * abs(w); A = mv(x, y) @ rs(5 * g * w + .8 * np.sin(f / 12.), HS, HS * (1 + .008 * np.sin(f / 10.))) @ mv(-592, -1545); shadow(c, x, 1738, 150, C); blit(c, h, A, C)
    if bowl: blit(c, L[f'bowl{k}'], A @ mv(500, 74) @ rs(-7 - 3 * g * w, 1.85) @ mv(-130, -232), C); steam(c, A @ [490, -190, 1], f, C)


def steam(c, p, f, C):
    q = C @ [p[0], p[1], 1]; z = C[0, 0]; o = np.zeros((int(210 * z) + 2, int(170 * z) + 2, 4), 'uint8')
    for i, dx in enumerate((50, 108)):
        ph = f / 7. + i * 2; stroke(o, [((dx + 13 * np.sin(ph + j * 1.5)) * z, (200 - j * 42) * z) for j in range(5)], 9 * z, (236, 228, 180), .1)
    o = (o * .85).astype('uint8'); blit(c, o, mv(q[0] - 80 * z, q[1] - 200 * z), np.eye(3))


def stool(c, f, C, bowl):
    k = (f // 4) % 3; A = mv(148, 1846) @ rs(0, 1.22) @ mv(-130, -448); shadow(c, 150, 1838, 150, C); blit(c, L[f'stool{k}'], A, C)
    if bowl: blit(c, L[f'bowl{k}'], A, C); steam(c, (148, 1560), f, C)


def works(c, f, C):
    """Pháo hoa ngoài cửa sổ."""
    o = np.zeros((1920, 1080, 4), 'uint8')
    for t, x, y, col in ((676, 200, 380, (255, 214, 90)), (694, 320, 400, (255, 110, 120)), (714, 236, 430, (130, 220, 255)), (738, 300, 370, (255, 214, 90)), (756, 190, 410, (255, 130, 200))):
        u = (f - t) / 26.
        if 0 <= u < 1:
            r = 118 * (1 - (1 - u) ** 3)
            for i in range(14):
                a = i * 6.283 / 14 + t; p, q = [np.array([x + z * r * np.cos(a), y + z * r * np.sin(a) + 26 * u * u]) for z in (.35 + .5 * u, 1)]; cv2.line(o, tuple(np.int32(p)), tuple(np.int32(q)), (*[int(v * (1 - u * u)) for v in col], int(255 * (1 - u * u))), 6, cv2.LINE_AA)
    m = np.zeros((1920, 1080), 'uint8'); cv2.fillPoly(m, [np.int32([(108, 288), (408, 278), (416, 456), (376, 456), (372, 458), (302, 462), (300, 506), (236, 510), (232, 436), (160, 440), (108, 484)])], 255); o[m == 0] = 0
    for a in (164, 226, 290, 354): cv2.line(o, (a, 270), (a + 4, 590), (0, 0, 0, 0), 11)
    blit(c, o, np.eye(3), C)


def world(f, C, bowl='stool', hat=True, cat=True, blur=0):
    c = cv2.warpAffine(L[f'room{(f // 6) % 3}'], C[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    if blur: c = cv2.GaussianBlur(c, (0, 0), blur)
    if cat: draw_cat(c, f, C)
    if hat: draw_hat(c, f, C, bowl == 'hat')
    stool(c, f, C, bowl == 'stool'); return c


def puff(c, f):                                                                # hơi thở dài
    u = (f - 624) / 34.
    if 0 < u < 1:
        o = np.zeros((H, W, 4), 'uint8'); x, y = 470 - 210 * sm(u), 1325 + 50 * u; r = 26 + 66 * u
        for dx, dy, k in ((0, 0, 1), (-.9, .25, .75), (.85, .3, .7)): cv2.circle(o, (int(x + dx * r), int(y + dy * r)), int(r * k) + 9, (*INK, 255), -1, cv2.LINE_AA)
        for dx, dy, k in ((0, 0, 1), (-.9, .25, .75), (.85, .3, .7)): cv2.circle(o, (int(x + dx * r), int(y + dy * r)), int(r * k), (255, 255, 255, 255), -1, cv2.LINE_AA)
        a = 1 - sm((u - .55) / .45); blit(c, (o * a).astype('uint8'), np.eye(3), np.eye(3))


CAT = lambda f, z, r=0, sy=930, dx=0: cam(CX - 4 + dx, 1040, z, r, sy)
def frame(f):
    if f < T['phong']: c = world(f, CAT(f, 2.15 + .1 * f / 30), hat=False, blur=5)
    elif f < T['vao']: c = world(f, cam(540, 1010, 1.03 + .05 * ez(f, 30, 84), 0, 1010), hat=False)
    elif f < T['lom']: c = world(f, cam(540 + 6 * np.sin(f / 20.), 1010, 1.05, .4 * np.sin(f / 24.), 1010))
    elif f < T['xin']: c = world(f, CAT(f, 2.1 + .35 * ez(f, 168, 212), -2), hat=False, blur=6)
    elif f < T['hoang']: c = world(f, cam(hat_x(f) - 66, 1190, 1.72 + .12 * ez(f, 212, 262), 1.5, 930), cat=False, blur=5)
    elif f < T['dau']: c = world(f, CAT(f, 2.5 + .3 * np.exp(-(f - 262) / 5.) * (f >= 262), 1.5 * np.sin(f * 1.9) * bump(f, 264, 6)), hat=False, blur=6)
    elif f < T['lay']:                                                          # đấu mắt kiểu cao bồi
        z = ez(f, 300, 372); a = world(f, CAT(f, 3.3 + .7 * z, -4, 480, 24), hat=False, blur=7)[:930]; b = world(f, cam(hat_x(f) - 62, 1186, 3.0 + .7 * z, 0, 1450), cat=False, blur=7)[990:]
        c = np.full((H, W, 3), 13, np.float32); u, v = int(1080 * (1 - ez(f, 300, 308))), int(1080 * (1 - ez(f, 304, 312))); c[:930, u:] = a[:, :W - u]; c[990:, :W - v] = b[:, v:]
    elif f < T['nhin']: c = world(f, cam(540, 1010, 1.05 + .03 * ez(f, 372, 444), 0, 1010))
    elif f < T['di']: c = world(f, CAT(f, 2.2 + .15 * ez(f, 444, 492)), hat=False, blur=5); c *= 1 - .35 * bump(f, 466, 9)
    elif f < T['buong']: c = world(f, cam(540, 1010, 1.05, 0, 1010), bowl='hat')
    elif f < T['tat']:
        z = ez(f, 572, 616); c = world(f, cam(540 - 126 * z, 1010 + 50 * z, 1.05 + .85 * z, -1.5 * z, 1010 - 70 * z), bowl='', hat=False, blur=4 * z); puff(c, f)
    else:
        C = cam(540, 1010, 1.05 + .06 * ez(f, 660, 768), 0, 1010); c = world(f, C, bowl='', hat=False); works(c, f, C); g = f - T['tat']
        on = 1. if g in (0, 1, 4, 5, 9) else 0.; fl = sum(np.exp(-(f - t) / 7.) * (f >= t) for t in (676, 694, 714, 738, 756)) if g > 9 else 0; col = np.array([1, .86, .8]) if (f // 20) % 2 else np.array([.78, .9, 1.1])
        if not on:
            r = c.copy(); c = c * (np.array([.10, .10, .17]) + .3 * min(1.2, fl) * col).astype(np.float32); m = np.zeros((H, W), np.float32); q = [C @ [x, y, 1] for x, y in ((104, 284), (412, 274), (420, 580), (106, 588))]; cv2.fillPoly(m, [np.int32([p[:2] for p in q])], 1.); m = m[..., None]; c = c * (1 - m) + r * m
            draw_cat_eyes(c, f, C)
    return cv2.convertScaleAbs(c)


def draw_cat_eyes(c, f, C): draw_cat(c, f, C, True)


if __name__ == '__main__':
    L = rig.load(); cv2.setNumThreads(1)
    if sys.argv[1] == 'still':
        fs = list(map(int, sys.argv[2:])); t = [cv2.resize(frame(f), (270, 480), interpolation=cv2.INTER_AREA) for f in fs]; n = 8; t += [np.zeros_like(t[0])] * (-len(t) % n); cv2.imwrite('tmp/bang.png', np.vstack([np.hstack(t[i:i + n]) for i in range(0, len(t), n)])[..., ::-1])
    else:
        i, n = int(sys.argv[2]), int(sys.argv[3]); a, b = END * i // n, END * (i + 1) // n
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', f'tmp/p{i}.mp4'], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); p.wait()

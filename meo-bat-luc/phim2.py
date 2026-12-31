"""Tô mì cuối, bản bựa: con đội nón lấy tô mì rồi khuân sạch căn phòng. Không chữ, không giọng.
python3 phim2.py still 0 90 ... | python3 phim2.py part i n"""
import sys, subprocess
import numpy as np, cv2
import rig, nen
from rig import INK, stroke, poly
from phim import blit, mv, rs, about, cam, key, ez, bump, sm
W, H, FPS = 1080, 1920, 24; END = 912
T = dict(them=0, phong=32, vao=84, lom=150, xin=192, hoang=238, dau=268, lay=372, nhin=440, khuon=466, giat=632, trong=676, tra=778)
CUT4 = 304                                                                     # từ đây màn hình chia bốn
L = N = None; CX, CY, CS, HS = 412, 1716, .53, .56; PAPER = np.array([252, 250, 244], np.float32)
# ---- đường chạy của con đội nón: (từ, tới, x đầu, x cuối)
RUN = [(84, 112, 1500, 676), (120, 138, 676, 908), (376, 404, 908, 262), (416, 438, 262, -480), (470, 500, -480, 1560), (508, 538, 1560, -480), (546, 572, -480, 1560), (578, 602, 1560, -480), (607, 628, -480, 1560), (634, 674, 1560, -480), (780, 802, 1560, 846), (850, 876, 846, 1560)]
def hat_x(f):
    x = 1500.
    for a, b, p, q in RUN:
        if f >= a: x = p + (q - p) * (ez(f, a, b) if f < 460 or f > 700 else np.clip((f - a) / (b - a), 0, 1))
    return x
def flip(f): return any(a <= f < b and q > p for a, b, p, q in RUN[4:]) or f >= 850
# ---- món đồ nào bị đội đi lúc nào: tên -> (lượt chạy, điểm đáy giữa)
HOME = dict(bowl=(3, (151, 1592)), fan=(4, (948, 1424)), sofa=(5, (420, 1360)), window=(6, (264, 650)), cactus=(6, (380, 610)), undies=(6, (770, 800)), frame=(7, (880, 572)), gecko=(7, (620, 690)), bulb=(8, (556, 258)), stool=(8, (150, 1854)))
def grab(n):
    r, (x, _) = HOME[n]; a, b = RUN[r][:2]; return a - 5 if n == 'bowl' else next(f for f in range(a, b) if (hat_x(f) - x) * np.sign(RUN[r][3] - RUN[r][2]) >= 0)
GRAB = {n: grab(n) for n in HOME}

BL = (24, 66, 132, 180, 292, 330, 700, 728, 830, 884); BH = (128, 206, 288, 330, 822); blink = lambda f, l, w=1.6: max(bump(f, b, w) for b in l)
def cat_state(f):
    follow = 380 <= f < 676
    s = dict(gx=key(f, [(0, -1), (50, .1), (70, -1), (92, 1), (122, 1), (142, -1), (148, 1), (238, 1), (246, -1), (254, 1), (276, 1), (296, -1), (302, 1), (336, -.2), (344, 1), (692, 1), (708, -1), (722, 0), (782, 1), (818, 0), (826, -.2), (838, 1), (870, 0)]),
             gy=key(f, [(0, .9), (50, 0), (70, .9), (92, .2), (142, .9), (148, .2), (246, .9), (254, .2), (296, .8), (302, .2), (692, .2), (722, .05), (782, .3), (806, -.4), (818, -1), (832, .1)]),
             lid=key(f, [(0, 0), (150, .42), (238, 0), (268, .36), (372, 0), (440, 0), (676, .05), (724, .34), (744, .5), (782, .1), (812, 0), (832, .5), (872, .4)], 5),
             sad=key(f, [(0, 0), (446, .7), (480, .85), (676, 1), (780, .7), (832, 1)], 10), big=key(f, [(0, 1.14), (50, 1), (70, 1.12), (92, .95), (150, .92), (238, .34), (268, .85), (376, .8), (440, .36), (466, .75), (676, .6), (724, 1), (782, 1.1), (832, 1)], 3))
    if follow: s['gx'] = float(np.clip((hat_x(f) - CX) / 280, -1, 1)); s['gy'] = .1
    s['lid'] = max(s['lid'], blink(f, BL)); s['mouth'] = max(ez(f, 744, 750) * (1 - ez(f, 768, 776)), .7 * bump(f, 446, 5), .8 * bump(f, 242, 5)); 
    if 742 < f < 776: s['lid'] = max(s['lid'], ez(f, 742, 748) * (1 - ez(f, 768, 774)))
    return s
def hat_state(f):
    g = key(f, [(0, -.5), (112, -.3), (124, -1), (140, -1), (146, -.3), (192, -.3), (202, -1), (212, -.2), (228, -1), (234, -.2), (278, -1), (286, -.1), (312, -.3), (344, -1), (780, -1), (802, -.5), (830, -.9)]); return dict(gx=g, gy=1. if g < -.8 and f < 760 else .1, lid=blink(f, BH, 2.8))


def obj(c, n, f, C, M=np.eye(3), k=None, im=None):
    a, x, y = N[f'{n}{int(f // 4) % 3 if k is None else k}']; blit(c, a if im is None else im, M @ mv(x, y) @ rs(0, 1 / nen.K), C)
def eyes(im, x0, y0, pts, r, gx, gy=0, lid=0, col=INK):                        # mắt cho đám đông đứng xem
    for x, y in pts:
        p = np.array([(x - x0) * 2, (y - y0) * 2]); R = r * 2; t = lambda q: tuple(np.int32(np.array(q) * 16)); cv2.circle(im, t(p), int(R * 16), (255, 255, 255, 255), -1, cv2.LINE_AA, 4); cv2.circle(im, t(p + [gx * R * .42, gy * R * .4]), int(R * .52 * 16), (*INK, 255), -1, cv2.LINE_AA, 4)
        if lid > .05: an = np.linspace(-np.pi, 0, 24); e = np.c_[p[0] + R * np.cos(an), p[1] + R * np.sin(an)]; yb = p[1] - R + 2 * R * lid; e[:, 1] = np.minimum(e[:, 1], yb); hw = R * np.sqrt(max(0, 1 - (2 * lid - 1) ** 2)); poly(im, np.vstack([e, [[p[0] + hw, yb], [p[0] - hw, yb]]]), col); cv2.line(im, t((p[0] - hw, yb)), t((p[0] + hw, yb)), (*INK, 255), 8, cv2.LINE_AA, 4)
        cv2.circle(im, t(p), int(R * 16), (*INK, 255), 7, cv2.LINE_AA, 4)
def crowd_gaze(f):
    if f < 92: return -.2
    if 300 <= f < 372: return key(f, [(300, -.9), (316, .9), (328, -.9), (338, .9), (346, 0)])
    return float(np.clip((hat_x(f) - 600) / 400, -1, 1))
def thing(c, n, f, C, M=np.eye(3)):
    k = (f // 4) % 3; im = None; g = crowd_gaze(f); a, x, y = N[f'{n}{k}']; sq = .42 if 300 <= f < 372 else .12; sq = max(sq, blink(f, (60, 324, 356), 2))
    if n == 'cactus': im = a.copy(); eyes(im, x, y, ((362, 482), (394, 480)), 15, g, .1, sq, (86, 178, 74))
    if n == 'gecko': im = a.copy(); eyes(im, x, y, ((640, 452), (674, 458)), 17, g, .1, 0 if f >= GRAB['gecko'] else sq, (255, 176, 60))
    obj(c, n, f, C, M, k, im)
    if n == 'frame':                                                           # chân dung chính con đội nón, mắt cũng biết liếc
        h = L['hat'][30:840, 100:1030].copy(); full = L['hat'].copy(); rig.hat_face(full, -g if f < 300 else g, .1, blink(f, (62, 340), 2.4), k); blit(c, full[30:840, 100:1030], M @ mv(787, 366) @ rs(-1.5, .2), C)
def carried(f):                                                                # vị trí từng món: tại chỗ, bay lên, hoặc nằm trên đầu
    r = {}
    for n, (run, home) in HOME.items():
        g = GRAB[n]
        if f < g: r[n] = np.eye(3); continue
        if f > RUN[run][1] + 1: r[n] = None; continue
        u = min(1, (f - g) / (7. if n == 'bowl' else 4.)); v = np.sin(f * .9); top = HAT_TOP(f); up = dict(cactus=(0, -60 if n != 'cactus' else -330), undies=(0, -20), gecko=(40, -250), stool=(0, 0), bulb=(0, -230)).get(n, (0, 0)); s = .8 if n in ('window', 'sofa') else 1.
        if n == 'bulb': s = 1.
        x = home[0] + (top[0] + up[0] - home[0]) * sm(u); y = home[1] + (top[1] + up[1] - home[1]) * u - 170 * np.sin(np.pi * u) * (n == 'bowl'); r[n] = mv(x, y) @ rs((5 * v if u >= 1 else 14 * u) * (-1 if flip(f) else 1), 1 - (1 - s) * u) @ mv(-home[0], -home[1])
    return r


def HAT_M(f):
    x = hat_x(f); v = abs(hat_x(f + 1) - hat_x(f - 1)) / 2; g = min(1, v / 8); w = np.sin(f * .75); lean = np.clip((hat_x(f + 1) - hat_x(f - 1)) / 8, -9, 9)
    if f < 145: lean *= -1.4; w = 0                                            # lướt vào như có bánh xe
    return mv(x, 1740 - 34 * g * abs(w)) @ rs(lean + 5 * g * w + .8 * np.sin(f / 12.), HS * (-1 if flip(f) else 1) * (1 + .05 * bump(f, 116, 3)), HS * (1 + .008 * np.sin(f / 10.))) @ mv(-592, -1545)
def rs2(a, sx, sy): return rs(a, sx, sy)
def HAT_TOP(f): return (HAT_M(f) @ [505, 78, 1])[:2]


def shadow(c, x, C, y=1720, w=150):
    p = C @ [x, y, 1]; m = np.zeros(c.shape[:2], 'uint8'); z = C[0, 0]; cv2.ellipse(m, (int(p[0]), int(p[1])), (int(w * z), int(22 * z)), 0, 0, 360, 255, -1, cv2.LINE_AA); q = np.zeros_like(m)
    for a in range(int(p[0] - w * z - 60), int(p[0] + w * z + 60), max(5, int(9 * z))): cv2.line(q, (a, int(p[1] - 30 * z)), (a + int(60 * z), int(p[1] + 30 * z)), 255, max(2, int(3.4 * z)), cv2.LINE_AA)
    a = (m / 255. * q / 255.)[..., None].astype(np.float32); c[:] = c * (1 - a) + np.array(INK, np.float32) * a


def draw_hat(c, f, C):
    if not -470 < hat_x(f) < 1550: return
    h = L['hat'].copy(); rig.hat_face(h, seed=int(f // 4) % 3, **hat_state(f)); shadow(c, hat_x(f), C, 1742); blit(c, h, HAT_M(f), C)


def head_M(f, s):
    sl = ez(f, 726, 746); sig = ez(f, 742, 748) - ez(f, 768, 776); hop = -40 * bump(f, 241, 3.5) - 40 * bump(f, 444, 3.5); wh = sum(bump(f, (a + b) / 2 + 3, 5) * np.sign(q - p) for a, b, p, q in RUN[4:10]); plop = bump(f, 822, 3)
    st = 1 + .16 * (bump(f, 241, 4) + bump(f, 444, 4)) - .12 * plop
    return about(640, 940, 3.4 * s['gx'] + 5 * sl + 8 * wh + 1.2 * np.sin(f / 13.), 1 / st ** .5, st, 6 * s['gx'], 48 * sl - 12 * sig + 3 * np.sin(f / 9.) + 14 * blink(f, BL) + 40 * plop + hop), sl, sig, wh, plop
def draw_cat(c, f, C):
    s = cat_state(f); k = (f // 4) % 3; Hm, sl, sig, wh, plop = head_M(f, s); hop = 70 * bump(f, 241, 3) + 70 * bump(f, 444, 3); B = mv(CX, CY - hop * CS) @ rs(0, CS) @ mv(-639, -1814); drop = 34 * sl; shadow(c, CX, C); X = lambda q: B @ q
    blit(c, L[f'tail{k}'], X(about(830, 1500, 5 * np.sin(f / 11.) + 16 * sl - 14 * wh)), C); blit(c, L[f'legs{k}'], B, C); blit(c, L[f'torso{k}'], X(about(639, 1600, 2 * wh, 1 + .03 * sl + .05 * plop, 1 + np.sin(f / 9.) * .006 + .02 * sig - .045 * sl - .05 * plop)), C)
    for n, x, sg in (('armL', 540, 1), ('armR', 738, -1)): blit(c, L[f'{n}{k}'], X(about(x, 1030, sg * (2.5 * np.sin(f / 10. + sg) - 4 * sl) + 16 * wh + sg * 26 * (bump(f, 241, 4) + bump(f, 444, 4)), dy=drop - 14 * sig)), C)
    h = L[f'head{k}'][:1010].copy(); rig.cat_face(h, s['gx'], s['gy'], s['lid'], s['sad'], s['big'], s['mouth'], k)
    if f < 84 and s['gx'] < 0 or 32 > f or 70 < f < 92 or 142 <= f < 148:      # nước miếng thèm mì
        ln = 40 + 46 * (f % 40) / 40.; p = rig.P(322, 662); q = [p + [2 * np.sin(j + f / 5.), j * ln / 4] for j in range(5)]; stroke(h, q, 25, INK, .75); cv2.circle(h, tuple(np.int32(q[-1])), 18, (*INK, 255), -1, cv2.LINE_AA); stroke(h, q, 13, (150, 225, 250), .75); cv2.circle(h, tuple(np.int32(q[-1])), 12, (150, 225, 250, 255), -1, cv2.LINE_AA)
    if CUT4 - 36 <= f < 372:                                                    # mồ hôi hột
        u = (f % 26) / 26.; p = rig.P(214, 300 + 210 * u); poly(h, [p + 1.35 * np.array(q) for q in ((0, -26), (13, 2), (9, 15), (0, 19), (-9, 15), (-13, 2))], INK); poly(h, [p + .85 * np.array(q) for q in ((0, -26), (13, 2), (9, 15), (0, 19), (-9, 15), (-13, 2))], (150, 225, 250))
    blit(c, h, B @ Hm, C)
    if f >= 806:                                                               # úp tô rỗng lên đầu mèo
        u = min(1, (f - 806) / 14.); a = HAT_TOP(f)[:2]; t = (B @ Hm @ [650, 250, 1])[:2]; w = 1 if u >= 1 else sm(u); x, y = a * (1 - w) + t * w; y -= 200 * np.sin(np.pi * u); q = mv(x, y) @ rs(180 * w - 8 + (3.4 * s['gx'] if u >= 1 else 0) + 4 * plop, 1.3) @ mv(-151, -1488 if w > .5 else -1592); obj(c, 'empty', f, C, q)
        if u >= 1:
            p = B @ Hm; o = np.zeros((420, 200, 4), 'uint8'); n = [(100 + 13 * np.sin(j * 1.1 + f / 9.), 10 + j * 46) for j in range(7)]; stroke(o, n, 30, INK, .8); stroke(o, n, 17, nen.YEL, .8); blit(c, o, p @ mv(396, 226), C)
    elif f >= 780: obj(c, 'empty', f, C, mv(*HAT_TOP(f)) @ rs(-6) @ mv(-151, -1592)) if False else None


def steam(c, p, f, C):
    q = C @ [p[0], p[1], 1]; z = C[0, 0]; o = np.zeros((int(230 * z) + 2, int(190 * z) + 2, 4), 'uint8')
    for i, dx in enumerate((50, 118)): pts = [((dx + 15 * np.sin(f / 7. + i * 2 + j * 1.5)) * z, (215 - j * 46) * z) for j in range(5)]; stroke(o, pts, 15 * z, INK, .1); stroke(o, pts, 8 * z, (255, 255, 255), .1)
    blit(c, o, mv(q[0] - 85 * z, q[1] - 215 * z), np.eye(3))


def world(f, C, hat=True, cat=True, blur=0, front=False):
    pos = carried(f); c = np.zeros((H, W, 3), np.float32); c[:] = PAPER
    if f < T['trong']:
        k = (f // 6) % 3; a, x, y = N[f'bg{k}']; c = cv2.warpAffine(a[..., :3], (C @ rs(0, .5))[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    for n in ('window', 'cactus', 'frame', 'gecko', 'bulb', 'undies', 'sofa', 'fan'):
        if pos[n] is not None and f < GRAB[n]: thing(c, n, f, C)
    if blur: c = cv2.GaussianBlur(c, (0, 0), blur)
    if T['giat'] <= f < T['trong']:                                            # giật phăng luôn cái nền
        e = int((C @ [hat_x(f) + 90, 0, 1])[0]); yy = np.arange(H); xe = e + 34 * np.sin(yy / 90. + f * .8) + 16 * np.sin(yy / 31. - f); m = (np.arange(W)[None] > xe[:, None]); c[m] = PAPER
        pts = np.c_[xe, yy][::12]
        for d, w, col in ((0, 46, INK), (0, 32, (236, 226, 200)), (12, 4, INK)): cv2.polylines(c, [np.int32(pts + [d, 0])], False, [float(v) for v in col], w, cv2.LINE_AA)
    run = T['khuon'] <= f < T['trong']                                         # lúc khuân đồ thì chạy sau lưng mèo
    def guy():
        if hat: draw_hat(c, f, C)
        for n in ('sofa', 'window', 'cactus', 'undies', 'fan', 'frame', 'gecko', 'stool', 'bulb'):
            if pos[n] is not None and f >= GRAB[n]: thing(c, n, f, C, pos[n])
        if 780 <= f < 806: obj(c, 'empty', f, C, mv(*HAT_TOP(f)) @ rs(-6, 1.3) @ mv(-151, -1592))
    if run: guy()
    if f >= 780 and cat: guy(); draw_cat(c, f, C)
    elif cat: draw_cat(c, f, C)
    if not run and f < 780: guy()
    if pos['stool'] is not None and f < GRAB['stool']: obj(c, 'stool', f, C)
    if pos['bowl'] is not None: obj(c, 'bowl', f, C, pos['bowl']); steam(c, (pos['bowl'] @ [150, 1420, 1])[:2], f, C)
    return c


CAT = lambda z, r=0, sy=930, dx=0: cam(CX - 4 + dx, 1040, z, r, sy)
def strip(f, C, h, **k): return world(f, C, **k)[960 - h // 2:960 + h // 2]
def puff(c, f):
    u = (f - 750) / 32.
    if 0 < u < 1:
        o = np.zeros((H, W, 4), 'uint8'); x, y = 455 - 210 * sm(u), 1345 + 50 * u; r = 26 + 66 * u; B = ((0, 0, 1), (-.9, .25, .75), (.85, .3, .7))
        for e, col in ((9, INK), (0, (255, 255, 255))): [cv2.circle(o, (int(x + dx * r), int(y + dy * r)), int(r * k) + e, (*col, 255), -1, cv2.LINE_AA) for dx, dy, k in B]
        blit(c, (o * (1 - sm((u - .55) / .45))).astype('uint8'), np.eye(3), np.eye(3))
def tumble(c, f):                                                              # vắt mì khô lăn qua như phim cao bồi
    u = (f - 312) / 56.
    if 0 < u < 1:
        o = np.zeros((300, 300, 4), 'uint8'); a = f * .32; cv2.circle(o, (150, 150), 104, (*INK, 255), -1, cv2.LINE_AA); cv2.circle(o, (150, 150), 95, (*nen.YEL, 255), -1, cv2.LINE_AA)
        for i in range(9): r = 22 + i * 8; stroke(o, [(150 + r * np.cos(a + i * 2.1 + j * .5) * (1 + .12 * np.sin(j * 2 + i)), 150 + r * np.sin(a + i * 2.1 + j * .5)) for j in range(8)], 7, INK, .5)
        blit(c, o, mv(-300 + 1500 * u - 0, 1500 - 190 * abs(np.sin(u * 11))), np.eye(3))


def frame(f):
    wide = lambda z=1.04, sx=0, sy=0: cam(540 + sx, 1010 + sy, z, 0, 1010)
    if f < T['phong']: c = world(f, CAT(2.15 + .12 * f / 32), hat=False, blur=4)
    elif f < T['vao']: c = world(f, wide(1.02 + .05 * ez(f, 32, 84)), hat=False)
    elif f < T['lom']: q = 9 * bump(f, 113, 3) * np.sin(f * 2.6); c = world(f, wide(1.04, q, -q))
    elif f < T['xin']: c = world(f, CAT(2.1 + .4 * ez(f, 150, 192), -2), hat=False, blur=5)
    elif f < T['hoang']: c = world(f, cam(hat_x(f) - 66, 1190, 1.72 + .14 * ez(f, 192, 238), 1.5, 930), cat=False, blur=4)
    elif f < T['dau']: c = world(f, CAT(2.1 + .35 * np.exp(-(f - 238) / 5.), 3 * np.sin(f * 1.9) * bump(f, 242, 6), 1000), hat=False, blur=4)
    elif f < CUT4:
        z = ez(f, 268, 304); c = np.full((H, W, 3), 13, np.float32); a = world(f, CAT(3.3 + .4 * z, -4, 480, 24), hat=False, blur=6)[:930]; b = world(f, cam(hat_x(f) - 62, 1186, 3. + .4 * z, 0, 1450), cat=False, blur=6)[990:]; u, v = int(W * (1 - ez(f, 268, 275))), int(W * (1 - ez(f, 272, 279))); c[:930, u:] = a[:, :W - u]; c[990:, :W - v] = b[:, v:]
    elif f < T['lay']:                                                          # đấu mắt tám con mắt: mèo, nón, thằn lằn, xương rồng
        z = ez(f, 304, 372); c = np.full((H, W, 3), 13, np.float32); h = 462
        S = [strip(f, CAT(2.9 + .5 * z, -4, 930, 24), h, hat=False), strip(f, cam(hat_x(f) - 62, 1160, 2.7 + .5 * z, 0, 960), h, cat=False), strip(f, cam(657, 458, 5.2 + 1.2 * z, 3), h, hat=False, cat=False), strip(f, cam(378, 480, 5.6 + 1.2 * z, -3), h, hat=False, cat=False)]
        for i, s in enumerate(S): y = 9 + i * 480; d = 0 if i < 2 else int(W * (1 - ez(f, 304 + (i - 2) * 8, 311 + (i - 2) * 8))); q = s if not d else np.roll(s, d if i % 2 else -d, 1); s2 = np.full_like(s, 13); (s2.__setitem__((slice(None), slice(d, None)), s[:, :W - d]) if d else s2.__setitem__(slice(None), s)); c[y:y + h] = s2
        tumble(c, f)
    elif f < T['nhin']: c = world(f, wide(1.04 + .03 * ez(f, 372, 440)))
    elif f < T['khuon']: c = world(f, CAT(2.0 + .4 * np.exp(-(f - 440) / 5.), 3 * np.sin(f * 1.9) * bump(f, 444, 6), 1000), hat=False, blur=4)
    elif f < T['trong']: q = 12 * sum(bump(f, GRAB[n], 2) for n in ('fan', 'sofa', 'window', 'frame', 'stool')); c = world(f, wide(1.04, q * np.sin(f * 2.6), q * np.cos(f * 3.1)))
    elif f < T['tra']: z = ez(f, 712, 746); c = world(f, cam(540 - 126 * z, 1010 + 50 * z, 1.04 + .86 * z, -1.5 * z, 1010 - 70 * z), hat=False); puff(c, f)
    else: z = ez(f, 868, 906); q = 10 * bump(f, 821, 2.5); c = world(f, cam(540 - 126 * z, 990 + 20 * z, 1.04 + .8 * z, 0, 1010 - 10 * z) @ mv(0, q * np.sin(f * 2.5)))
    return cv2.convertScaleAbs(np.clip(c, 0, 255))


def load_rig():
    d = rig.load()                                                             # bỏ mảng gạch bóng lơ lửng bên phải đầu mèo, giữ râu bên trái
    for k in range(3):
        h = d[f'head{k}'].copy(); a = (h[..., 3] > 90).astype('uint8'); e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)); o = cv2.dilate(cv2.morphologyEx(a, cv2.MORPH_OPEN, e), np.ones((7, 7), 'uint8')); o[:, :760] = 1; h[o == 0] = 0; d[f'head{k}'] = h
    return d


if __name__ == '__main__':
    L = load_rig(); N = nen.load(); cv2.setNumThreads(1)
    if sys.argv[1] == 'still':
        fs = list(map(int, sys.argv[2:])); t = [cv2.resize(frame(f), (270, 480), interpolation=cv2.INTER_AREA) for f in fs]; n = 8; t += [np.zeros_like(t[0])] * (-len(t) % n); cv2.imwrite('tmp/bang.png', np.vstack([np.hstack(t[i:i + n]) for i in range(0, len(t), n)])[..., ::-1])
    else:
        i, n = int(sys.argv[2]), int(sys.argv[3]); a, b = END * i // n, END * (i + 1) // n
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', f'tmp/q{i}.mp4'], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); p.wait()

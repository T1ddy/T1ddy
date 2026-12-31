"""Clip 2 giây "Hết trà": hai góc cố định, nền đứng im, chỉ mắt và miệng động. python3 tra_da.py"""
import sys, os, glob, wave, subprocess, functools
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import cho_net_heo as C
from cho_net_heo import Cho, anh, mat
from cho_non import Ve
W, H, TOTAL, CAT, SR = 1080, 1920, 60, 24, 48000
FT = [p for p in glob.glob('/usr/share/fonts/**/*.ttf', recursive=True) if p.endswith('DejaVuSans-Bold.ttf')][0]
KEM, XANH, BE, BAN, BAN2, TRA, DO, LA = (240, 234, 216), (196, 216, 208), (222, 208, 180), (150, 196, 214), (110, 158, 180), (196, 122, 50), (204, 62, 48), (128, 164, 110)
def coc(mieng=0, nham=False):                                    # cóc bán trà: đầu bè, ria quẹt, mắt xa nhau
    s = Cho(12); den = lambda p: s.den(p, 1., 1.)
    s.h([(60, 520), (84, 420), (140, 340), (168, 258), (226, 188), (304, 160), (376, 182), (470, 196), (560, 194), (640, 164), (720, 158), (806, 188), (864, 254), (890, 330), (938, 420), (956, 520), (960, 760), (930, 990), (90, 990), (50, 760)], 3.9, 2.)
    mo = .02 if nham else 1; mat(s, 284, 262, 54, .52 * mo, .05); mat(s, 744, 254, 54, .44 * mo, -.05); [cv2.circle(s.d, p, 7, 1., -1, cv2.LINE_AA) for p in ((484, 318), (548, 316))]
    s.quet([(370, 398), (440, 366), (506, 352)], 44, 30); s.quet([(526, 352), (596, 364), (668, 396)], 44, 30)
    if mieng: s.den(s.tron(516, 436 if mieng > 1 else 420, 62, 44 if mieng > 1 else 16)); mieng > 1 and s.h([(486, 402), (514, 398), (513, 424), (489, 425)], 3, .4)
    else: den([(470, 414), (500, 404), (518, 409), (540, 403), (566, 412), (542, 424), (496, 426)])
    [s.n(p, 3, .8) for p in ([(150, 420), (166, 412), (172, 428)], [(200, 470), (216, 464), (218, 480)], [(846, 400), (862, 408), (850, 422)], [(806, 470), (822, 466), (826, 482)], [(150, 520), (164, 516)])]
    s.n([(330, 520), (420, 548), (516, 556), (620, 548), (700, 518)], 3.2, 1.2); return s
def heo():                                                       # heo ngồi nền, nhìn về phía mình
    s = Cho(8); den = lambda p: s.den(p, 1., 1.); w = 7
    s.h([(300, 560), (220, 660), (200, 800), (260, 880), (700, 880), (760, 800), (730, 650), (650, 550)], w); s.h([(300, 860), (290, 950), (380, 952), (390, 860)], w); s.h([(570, 860), (566, 950), (660, 954), (666, 860)], w)
    s.h([(270, 250), (190, 210), (110, 270), (90, 330), (150, 400), (240, 350)], w); s.h([(610, 200), (690, 120), (790, 90), (800, 160), (760, 270), (680, 300)], w); s.h([(240, 330), (300, 220), (440, 170), (580, 180), (690, 260), (730, 390), (690, 520), (580, 600), (420, 610), (290, 550), (230, 440)], w)
    mat(s, 370, 390, 52, .6, .1); mat(s, 610, 350, 48, .6, -.1); s.h(s.tron(490, 430, 78, 54), w); [cv2.circle(s.d, p, 15, 1., -1, cv2.LINE_AA) for p in ((462, 432), (520, 426))]; den([(440, 516), (480, 504), (540, 508), (500, 530)]); s.quet([(400, 580), (480, 592), (570, 574)], 60, 24)
    s.h([(690, 600), (790, 680), (830, 800), (800, 850), (750, 830), (720, 740), (660, 680)], w); return s
def dan(nen, a, x, y, cao):                                      # dán lớp RGBA, tâm x, đỉnh y, cao px
    ys, xs = np.nonzero(a[..., 3] > 8); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; k = cao / a.shape[0]; im = Image.fromarray(a).resize((round(a.shape[1] * k), cao), Image.LANCZOS); nen.paste(im, (round(x - im.width / 2), y), im)
def chu(im, t, x, y, z, m=(16, 16, 18), rot=0, vien=0):
    f = ImageFont.truetype(FT, z); b = f.getbbox(t, stroke_width=vien); L = Image.new('RGBA', (b[2] - b[0] + 20, b[3] - b[1] + 20)); ImageDraw.Draw(L).text((10 - b[0], 10 - b[1]), t, m, f, stroke_width=vien, stroke_fill='white'); L = L.rotate(rot, Image.BICUBIC, True); im.paste(L, (round(x - L.width / 2), round(y - L.height / 2)), L)
def nen(ve): s = Ve(3, W, H); s.a[:] = (*KEM, 255); ve(s); return Image.fromarray(s.a[..., :3])
def hop(s, p, m, w=4., soft=False): s.f(p, m, 0, soft); s.l(list(p) + [p[0]], w, j=.7, soft=soft)
def ly(s, x, y, k=1.): hop(s, [(x - 17 * k, y - 52 * k), (x + 17 * k, y - 52 * k), (x + 13 * k, y), (x - 13 * k, y)], (236, 244, 246), 3); hop(s, [(x - 15 * k, y - 36 * k), (x + 15 * k, y - 36 * k), (x + 12 * k, y - 2), (x - 12 * k, y - 2)], TRA, 2)
def pho(s):                                                      # góc A: phố nhìn từ trong quầy
    s.f([(-9, -9), (549, -9), (549, 520), (-9, 540)], XANH, 0, False); hop(s, [(-20, 60), (190, 100), (190, 520), (-20, 540)], BE); [hop(s, [(x, y), (x + 46, y + 6), (x + 46, y + 74), (x, y + 72)], KEM, 3) for x in (22, 108) for y in (140, 260)]; hop(s, [(40, 392), (110, 394), (110, 530), (40, 534)], (176, 150, 118), 3); s.l([(96, 460), (98, 470)], 4)
    hop(s, [(190, 210), (400, 196), (400, 512), (190, 520)], (232, 214, 188)); [s.l([(x, 214), (x - 8, 262)], 3) for x in range(214, 400, 26)]; s.l([(182, 262), (404, 250)], 4); hop(s, [(236, 300), (350, 296), (350, 510), (236, 514)], (150, 128, 108), 3); [s.l([(238, y), (348, y - 2)], 2, (110, 92, 76)) for y in range(320, 505, 18)]
    hop(s, [(438, -20), (458, -20), (464, 540), (440, 540)], (178, 176, 168)); [s.l([(-10, a), (220, a + b), (448, 60 + i * 9)], 2.6, j=1.2) for i, (a, b) in enumerate(((30, 44), (52, 38), (18, 70), (74, 30), (40, 60)))]; [s.l([(450, 60 + i * 9), (550, 34 + 14 * i)], 2.6) for i in range(5)]; hop(s, [(424, 92), (476, 90), (476, 130), (426, 132)], (150, 150, 146), 3); [s.l([(436 + 8 * i, 132), (430 + 12 * i, 152), (444 + 6 * i, 160)], 2.4) for i in range(4)]
    s.f([(-9, 536), (250, 516), (549, 526), (549, 980), (-9, 980)], (214, 208, 196), 0, False); s.l([(-9, 536), (250, 516), (549, 526)], 4); [s.l(p, 2.4, (170, 164, 152)) for p in ([(-9, 610), (549, 590)], [(120, 526), (60, 760)], [(330, 520), (380, 760)])]
def quay_a(s): s.a[:] = 0; hop(s, [(-20, 742), (150, 726), (390, 726), (560, 742), (560, 990), (-20, 990)], BAN, 6); s.l([(-10, 772), (150, 757), (390, 757), (550, 772)], 4); s.f([(-20, 850), (560, 850), (560, 990), (-20, 990)], BAN2, 0, False); s.l([(-10, 850), (550, 850)], 5); ly(s, 66, 838, 1.25); ly(s, 122, 846, 1.25); hop(s, [(398, 760), (478, 760), (486, 842), (392, 842)], (236, 244, 246), 4); hop(s, [(406, 742), (470, 742), (472, 760), (404, 760)], DO, 4); [hop(s, [(x, y), (x + 17, y - 5), (x + 20, y + 9), (x + 3, y + 13)], m, 2.4) for x, y, m in ((402, 822, DO), (428, 824, LA), (454, 820, (238, 190, 70)), (412, 800, (238, 190, 70)), (440, 800, DO))]
def tuong(s):                                                    # góc B: tường sau lưng cóc
    [s.l([(-9, y), (549, y - 8)], 1.6, (214, 206, 186)) for y in range(20, 760, 34)]; [s.l([(x, -9), (x + 4, 760)], 1.6, (214, 206, 186)) for x in range(12, 545, 34)]
    hop(s, [(30, 70), (250, 56), (254, 170), (34, 180)], (72, 116, 88), 6); s.l([(90, 66), (140, 20), (196, 60)], 3); hop(s, [(330, 40), (500, 48), (496, 180), (326, 170)], (250, 248, 240), 4); 
    c = [(110 + 46 * np.cos(t), 262 + 46 * np.sin(t)) for t in np.linspace(0, 6.283, 14)[:-1]]; hop(s, c, (238, 190, 70), 5, True); s.l([(110, 262), (110, 232)], 4); s.l([(110, 262), (130, 274)], 4); [s.l([(110 + 38 * np.cos(t), 262 + 38 * np.sin(t)), (110 + 43 * np.cos(t), 262 + 43 * np.sin(t))], 3) for t in np.linspace(0, 6.283, 13)[:-1]]
    hop(s, [(410, 214), (512, 220), (508, 330), (406, 324)], (120, 150, 170), 5); hop(s, [(438, 262), (478, 262), (474, 300), (442, 300)], (246, 246, 240), 3, True); [cv2.circle(s.a, (x * 2, 278 * 2), 4, (12, 12, 12, 255), -1) for x in (451, 466)]; s.l([(452, 290), (466, 288)], 3)
def quay_b(s):
    s.a[:] = 0; hop(s, [(-20, 640), (160, 662), (380, 662), (560, 640), (560, 760), (-20, 760)], BAN, 6); hop(s, [(-20, 748), (160, 768), (380, 768), (560, 748), (560, 990), (-20, 990)], (244, 240, 228), 6); ly(s, 60, 730, 1.3); ly(s, 116, 738, 1.3)
    hop(s, [(396, 640), (476, 640), (494, 690), (486, 736), (388, 736), (380, 690)], (190, 194, 196), 5, True); s.l([(402, 640), (412, 604), (460, 604), (472, 640)], 5); s.l([(384, 690), (352, 668), (346, 654)], 8); s.l([(384, 690), (352, 668), (346, 654)], 4, (190, 194, 196))
@functools.lru_cache(None)
def lop(ten, *a): return anh({'cho': C.ve, 'coc': coc, 'heo': heo}[ten](*a))
@functools.lru_cache(None)
def quay(ten): s = Ve(5, W, H); {'a': quay_a, 'b': quay_b}[ten](s); return Image.fromarray(s.a)
@functools.lru_cache(None)
def nen_a(): im = nen(pho); dan(im, lop('heo'), 925, 990, 400); return im
@functools.lru_cache(None)
def nen_b(): im = nen(tuong); chu(im, 'TRÀ ĐÁ', 284, 206, 78, (250, 246, 232), 3); chu(im, '5K', 284, 294, 72, (238, 190, 70), 3); chu(im, 'KHÔNG BÁN', 826, 180, 40, DO, -3); chu(im, 'CHỊU', 826, 250, 62, DO, -3); chu(im, 'KHÁCH QUEN', 918, 690, 28, rot=-3); return im
@functools.lru_cache(None)
def canh(k, mieng, nham, nhun):
    if k == 'a': im = nen_a().copy(); dan(im, lop('cho', mieng, nham), 455, 560 + nhun, 1190); q = quay('a'); im.paste(q, (0, 0), q); chu(im, 'Cho ly trà đá.', 540, 400, 68, vien=9)
    else:
        im = nen_b().copy(); dan(im, lop('coc', mieng, nham), 540, 700 + nhun, 830); q = quay('b'); im.paste(q, (0, 0), q); chu(im, 'QUÁN CÓC', 540, 1690, 128, (70, 120, 84), 0); chu(im, 'mở 24/24', 540, 1800, 56, DO)
    return im
def frame(F):                                                    # đổi hình mỗi 3 khung (10 hình/giây)
    f = F // 3
    if F < CAT: m = (0, 2, 1, 2, 0, 2, 1, 0)[f]; return canh('a', m, False, 4 * (m == 2))
    g = f - CAT // 3; m = (0, 0, 0, 0, 0, 0, 1, 2, 1, 2, 0, 0)[g]; im = canh('b', m, g == 3, 5 * (m == 2))
    if g >= 6: im = im.copy(); chu(im, 'Hết trà.', 540, 610, 78, vien=10)
    return im
def tieng(ra):
    n = TOTAL * SR // 30; r = np.random.default_rng(3); T = lambda s: np.arange(int(s * SR)) / SR; mix = np.zeros((n, 2))
    def put(F, y, vol, pan=0.): i = F * SR // 30; y = y[:n - i] * vol; mix[i:i + len(y)] += np.stack([y * (1 - max(0, pan)), y * (1 + min(0, pan))], 1)
    def lp(y, c): F = np.fft.rfft(y); return np.fft.irfft(F / (1 + (np.fft.rfftfreq(len(y), 1 / SR) / c) ** 4), len(y))
    def noi(f, s, am, gian=0.):                                  # tiếng lầm bầm: dây thanh + 2 cộng hưởng nguyên âm
        t = T(s); ph = 2 * np.pi * np.cumsum(f * (1 + gian * t / s) * (1 + .02 * np.sin(2 * np.pi * 7 * t))) / SR; y = sum(np.sin(k * ph) / k ** .7 * sum(np.exp(-((k * f - c) / (b * 1.)) ** 2) for c, b in am) for k in range(1, 26)); y = y / abs(y).max(); return np.tanh(1.6 * y) * np.minimum(1, t * 60) * np.minimum(1, (s - t) * 25)
    for F, f, am, g in ((3, 210, ((700, 160), (1150, 220)), -.05), (9, 196, ((330, 120), (2100, 300)), -.12), (15, 176, ((800, 180), (1250, 220)), -.16), (18, 232, ((820, 180), (1300, 240)), .16)): put(F, noi(f, .15, am, g), .5, -.15)
    for F, f, am, g in ((42, 92, ((560, 150), (1750, 300)), .1), (51, 80, ((800, 180), (1200, 220)), -.22)): t = T(.26); put(F, noi(f, .26, am, g) * (.62 + .38 * np.sign(np.sin(2 * np.pi * 34 * t))), .75, .1)
    t = T(.25); put(CAT, np.sin(2 * np.pi * (48 * t + 9 * (1 - np.exp(-t * 34)))) * np.exp(-t * 13), .3); t = T(.13); put(33, np.sin(2 * np.pi * (165 * t + 320 * t * t)) * np.exp(-t * 26), .12)     # cắt cảnh, chớp mắt
    t = T(.2); put(56, (np.sin(2 * np.pi * 1760 * t) + .6 * np.sin(2 * np.pi * 4858 * t)) * np.exp(-t * 30), .1); mix += (lp(r.normal(size=n), 500) * .02)[:, None]                                    # đá lanh canh, tiếng phố
    y = (np.tanh(mix * 1.2) * .8 * 32767).astype('<i2')
    with wave.open(ra, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())
if __name__ == '__main__':
    if sys.argv[1:]: L = [frame(int(i)).resize((540, 960)) for i in sys.argv[2:]]; A = Image.new('RGB', (540 * len(L), 960)); [A.paste(q, (540 * i, 0)) for i, q in enumerate(L)]; A.save(sys.argv[1]); sys.exit()
    import tempfile; am = os.path.join(tempfile.mkdtemp(), 'am.wav'); tieng(am)
    p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i {am} -af loudnorm=I=-16:TP=-1.5 -ar 48000 -c:v libx264 -crf 15 -pix_fmt yuv420p -c:a aac -b:a 192k -t 2 -movflags +faststart tra-da.mp4'.split(), stdin=subprocess.PIPE); [p.stdin.write(np.array(frame(F)).tobytes()) for F in range(TOTAL)]; p.stdin.close(); p.wait()

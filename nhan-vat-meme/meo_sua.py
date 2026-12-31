"""Mèo con dính sữa đầy mặt, đội nón ngược: đầu mèo gắn lên thân cũ. python3 meo_sua.py"""
import cv2, numpy as np
from PIL import Image
from cho_net_heo import Cho, anh, than, non
X = lambda p: [(392 + (x - 315) * .6, 334 + (y - 435) * .6) for x, y in p]       # toạ độ đo trên ảnh chụp -> đầu nhân vật
def long(s, p, n, le, goc=None, w=3.2):                          # lông đen: vạch ngắn toả ra từ giữa mặt
    p = s.xoay(p); M = np.zeros(s.d.shape, 'uint8'); cv2.fillPoly(M, [np.round(p).astype(np.int32)], 1); ys, xs = np.nonzero(M); c = s.xoay([(486, 380)])[0]
    for i in s.r.integers(0, len(xs), n):
        a = np.array([xs[i], ys[i]], float); g = (np.arctan2(*(a - c)[::-1]) if goc is None else goc) + s.r.normal(0, .28); e = np.array([np.cos(g), np.sin(g)]) * le * s.r.uniform(.6, 1.3); s.l([a - e * .5, a + s.r.normal(0, 3, 2), a + e * .6], w, 1., .7, vot=.7)
def mat(s, q, bong, nham):                                       # mắt đen lờ đờ, bọng mắt to
    q = X(q); t, p = np.array(q[0]), np.array(q[2]); s.xoa(s.xoay(q))
    if not nham: s.den(s.xoay(q), 1., .8); k = s.xoay([tuple((t + p) / 2 + (8, -4))])[0]; cv2.circle(s.d, (round(k[0]), round(k[1])), 4, 0., -1, cv2.LINE_AA)
    s.l(s.xoay([tuple(t + (-9, 6)), q[1], tuple(p + (10, 5))] if not nham else [tuple(t + (-6, 4)), tuple((t + p) / 2 + (0, 9)), tuple(p + (8, 4))]), 6, 1., .8); [s.m1(X(b), w) for b, w in bong]
def ve(mieng=0, nham=False):
    s = Cho(31); than(s); s.do = .06
    tai = [[(300, 246), (206, 226), (112, 234), (150, 316), (216, 372), (290, 384)], [(650, 250), (780, 232), (872, 200), (836, 300), (776, 362), (696, 386)]]
    for t, g in zip(tai, (3.3, -.35)): s.h(t, 3.4); long(s, t, 150, 34, g)
    dau = [(284, 220), (268, 320), (282, 420), (326, 500), (392, 548), (490, 566), (590, 546), (656, 490), (698, 410), (712, 310), (704, 220)]
    s.h(dau, 3.2); long(s, dau, 760, 40); q = s.xoay(dau); s.long(q[:6], 30, 4, day=15, goc=.75, lech=1); s.long(q[5:], 30, 4, day=15, goc=.75, lech=1)
    s.h(X([(158, 505), (176, 452), (222, 410), (290, 372), (372, 384), (424, 352), (470, 318), (520, 326), (562, 372), (612, 340), (690, 352), (728, 402), (756, 452), (738, 512), (712, 548), (726, 612), (690, 640), (640, 664), (634, 716), (584, 784), (562, 846), (532, 884), (504, 846), (478, 792), (420, 752), (384, 690), (338, 664), (306, 580), (252, 536), (204, 540)]), 3.6, 2.2)      # mảng sữa, giọt dưới cằm
    [s.h(X([(x + a * np.cos(t), y + b * np.sin(t)) for t in np.linspace(0, 6.283, 8)[:-1]]), 2.8, .8) for x, y, a, b in ((150, 556, 17, 24), (372, 770, 13, 22), (742, 604, 12, 15))]
    mat(s, [(254, 440), (300, 402), (376, 430), (350, 462), (296, 464)], [([(232, 424), (296, 376), (384, 402)], 3), ([(244, 474), (306, 500), (384, 474)], 3.2), ([(262, 504), (318, 526), (372, 506)], 2.6)], nham)
    mat(s, [(592, 416), (640, 394), (692, 414), (668, 436), (618, 438)], [([(576, 398), (636, 368), (704, 390)], 3), ([(586, 452), (644, 480), (706, 450)], 3.2), ([(604, 484), (650, 504), (694, 484)], 2.6)], nham)
    s.m1(X([(436, 452), (424, 510), (404, 566), (424, 600)]), 3.4); s.m1(X([(558, 456), (568, 516), (590, 562), (566, 600)]), 3.4); s.den(s.xoay(X([(424, 582), (456, 596), (492, 610), (534, 596), (572, 580), (552, 612), (494, 630), (444, 614)])), 1., 1.); s.m1(X([(468, 540), (494, 552), (520, 540)]), 2.6); s.m1(X([(404, 624), (386, 660), (392, 700)]), 2.8); s.m1(X([(592, 622), (612, 656), (604, 694)]), 2.8)     # mũi to, nếp má
    h = (0, 16, 46)[mieng]; s.den(s.xoay(X([(436, 706), (466, 676), (498, 670), (510, 676), (528, 668), (556, 682), (582, 710), (552, 712 + h), (506, 718 + h), (462, 714 + h)])), 1., 1.); s.m1(X([(452, 736 + h), (508, 746 + h), (560, 734 + h)]), 3); h > 30 and s.h(X([(492, 682), (524, 682), (520, 702), (496, 702)]), 2.4, .5)
    for x in np.linspace(330, 664, 17): x += s.r.normal(0, 7); s.m1([(x, 216), (x + s.r.normal(0, 9), 248), (x + s.r.normal(0, 16), 262 + s.r.uniform(-6, 30))], 3.6)    # tóc rối thò dưới nón
    non(s); return s
if __name__ == '__main__':
    t = anh(ve()); y, x = np.nonzero(t[..., 3] > 20); t = np.pad(t[y.min():y.max() + 1, x.min():x.max() + 1], ((60, 60), (60, 60), (0, 0))); im = Image.fromarray(t); im.save('meo-sua-trong-suot.png'); n = Image.new('RGB', im.size, 'white'); n.paste(im, (0, 0), im); n.save('meo-sua.png')

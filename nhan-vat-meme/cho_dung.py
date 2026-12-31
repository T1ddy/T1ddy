"""Chó nón ngược bản có thân, đứng hai chân; đầu và nón lấy từ cho_non.py. python3 cho_dung.py"""
from cho_non import *
DAU = [(150, 500), (145, 530), (152, 558), (168, 573), (179, 590), (188, 607), (206, 617), (224, 621), (234, 625), (246, 638), (264, 647), (284, 648), (300, 640)]; CAM = [(300, 640), (320, 646), (350, 641), (380, 629), (400, 617), (413, 611)]
def kin(s, p, w=6, j=.7, c=TR):                                      # tô và viền cùng một đường, không hở
    q = s.q(p, j); cv2.fillPoly(s.a, [np.round(q).astype(np.int32)], (*c, 255), cv2.LINE_AA); s.l((q / Z - s.T) @ np.linalg.inv(s.R).T, w, j=0, soft=False)
def tay(s, vai, khuyu, ban, w=27):                               # ống tay mềm, bàn tay tròn
    a, m, b = (np.array(p, float) for p in (vai, khuyu, ban)); n = lambda u: np.array([-u[1], u[0]]) / np.hypot(*u); n1, n2, n3 = n(m - a), n(b - a), n(b - m); e = (b - m) / np.hypot(*(b - m)); p = [a + n1 * w * .9, m + n2 * w * .85, b + n3 * w * .8, b + n3 * w * 1.02 + e * 20, b + e * 42 + n3 * w * .5, b + e * 42 - n3 * w * .5, b - n3 * w * 1.02 + e * 20, b - n3 * w * .8, m - n2 * w * .85, a - n1 * w * .9]
    kin(s, p); [s.l([b + e * 40 + n3 * t, b + e * 24 + n3 * t], 3, j=.2) for t in (-9, 8)]
def than(s, L=((334, 744), (282, 806), (272, 880)), R=((474, 740), (530, 800), (538, 880)), dom=None):
    d = [(508, 930), (566, 940), (622, 900), (640, 836), (622, 806), (602, 826), (598, 868), (556, 894), (510, 880)]; kin(s, d); s.long([(566, 942), (622, 902), (642, 838)], 10, 2.6, 9, -1)
    for x in (338, 462):                                         # chân ngắn, bàn chân chó
        c = [(x - 36, 940), (x - 34, 1030), (x - 44, 1058), (x - 72, 1074), (x - 74, 1098), (x - 40, 1108), (x + 20, 1108), (x + 38, 1092), (x + 34, 1040), (x + 40, 940)]; kin(s, c); [s.l([(x + u, 1106), (x + u - 2, 1086)], 3.2, j=.3) for u in (-46, -22)]
    t = [(330, 640), (308, 706), (290, 780), (280, 860), (288, 940), (324, 984), (400, 996), (476, 984), (516, 938), (524, 856), (514, 776), (496, 704), (476, 640)]; kin(s, t, 6.2); s.long([(519, 800), (524, 860), (514, 936)], 10, 2.6, 10, -1)
    s.l([(352, 742), (366, 752), (376, 742)], 2.8, j=.4, vot=.4); s.l([(392, 744), (402, 754)], 2.8, j=.3, vot=.4); s.l([(388, 926), (394, 934), (402, 926)], 3.4, j=.3); s.l([(326, 930), (352, 956), (384, 966)], 2.6, j=.6, vot=.7); dom and dom(s); tay(s, *R); tay(s, *L)
def dau(s, do=24, dich=(22, 44)):
    s.xoay(do, dich=dich); m = lambda l: [tuple(s.R @ np.array(p, float) + s.T) for p in l]; d, c, tai, dinh = m(DAU), m(CAM), m([(506, 402)])[0], m([(460, 330), (300, 330), (150, 420)]); s.xoay()
    ma = [tai, (540, 582), (526, 642), (480, 682), (424, 700), c[-1]]; s.f([dinh[2]] + d + c + ma[::-1] + dinh[:2], TR, 0, False); s.l(d, 6, j=.7); s.l(c, 5.5, j=.6); s.xoay(do, dich=dich); mat(s); s.xoay(); s.l(ma, 6, j=.7); s.long(ma[:4], 11, 2.8, 11, 1); s.xoay(do, dich=dich); non(s); s.xoay()
def xuat(s, ten):
    a = s.a; ys, xs = np.nonzero(a[..., 3]); a = np.pad(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], ((50, 50), (50, 50), (0, 0))); Image.fromarray(a).save(ten + '-trong-suot.png')
    m = cv2.GaussianBlur(cv2.dilate(a[..., 3], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41))), (0, 0), 1.5); v = np.dstack([np.full_like(m, 255)] * 3 + [m]); Image.alpha_composite(Image.fromarray(v), Image.fromarray(a)).save(ten + '-sticker.png')
if __name__ == '__main__': s = Ve(7, 800 * Z, 1200 * Z); than(s); dau(s); xuat(s, 'cho-dung')

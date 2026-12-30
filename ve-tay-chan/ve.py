"""Vẽ thêm tay chân cho hai hình, cùng kiểu nét răng cưa của bản gốc. python3 ve.py <cười.png> <khóc.png>"""
import sys
import numpy as np, cv2
from PIL import Image, ImageDraw
OX, OY, W, H = 200, -300, 1600, 1440
def curve(p, n=26):  # Catmull-Rom
    p = np.array(p, float); q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); t = np.linspace(0, 1, n, endpoint=False)[:, None]; o = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]): o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(o + [p[-1:]])
def pen(size, lines, k, tone, seed):  # nét 1 điểm ảnh ở cỡ nhỏ rồi phóng to, giống hình gốc
    rng = np.random.default_rng(seed); w, h = size; im = Image.new('L', (w // k + 1, h // k + 1), 255); d = ImageDraw.Draw(im)
    for l in lines:
        c = curve(l) / k; j = np.convolve(rng.normal(0, .5, len(c) + 24), np.ones(25) / 25, 'valid')[:, None] * 1.6; c = np.round(c + j * (np.arange(len(c))[:, None] > 4) * (np.arange(len(c))[::-1, None] > 4)).astype(int); g = int(rng.uniform(*tone))
        for a, b in zip(c, c[1:]):
            if rng.random() < .18: g = int(rng.uniform(*tone))
            d.line([tuple(a), tuple(b)], fill=g)
    return np.asarray(im.resize(((w // k + 1) * k, (h // k + 1) * k), Image.BICUBIC).crop((0, 0, w, h)), float)
def make(path, out, box, bg, joints, limbs, k, tone, tears=()):
    a = np.asarray(Image.open(path).convert('RGB')).astype(int); x0, y0, x1, y1 = box
    navy = (a[..., 2] - a[..., 0] > 14) & (a[..., 0] < 150) & (a[..., 1] < a[..., 0] + 14); n, lab, st, _ = cv2.connectedComponentsWithStats(navy.astype('uint8'), connectivity=8)
    navy = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 700]).astype('uint8')
    img = cv2.inpaint(a.astype('uint8'), cv2.dilate(navy, np.ones((7, 7))), 5, cv2.INPAINT_TELEA).astype(float)
    img = np.clip(img / np.array(bg) * 255, 0, 255); img[img.min(2) > 246] = 255
    out_ = np.full((H, W, 3), 255.); out_[y0 + OY:y1 + OY, x0 + OX:x1 + OX] = img[y0:y1, x0:x1]
    pale = (out_.min(2) < 254) ; n2, l2, s2, _ = cv2.connectedComponentsWithStats(pale.astype('uint8'), connectivity=8); mn = np.full(n2, 255.); np.minimum.at(mn, l2.ravel(), out_.min(2).ravel())
    weak = (mn > 205); weak[0] = False; out_[weak[l2]] = 255
    ends = []
    for (ya, xa), (yb, xb) in joints:  # mở viền thân ở chỗ tay nối vào
        xs = []
        for y in range(ya, yb + 1):
            g = out_[y + OY].min(1); e = xa + (xb - xa) * (y - ya) / (yb - ya) if not xs else xs[-1] + (xb - xa) / (yb - ya); lo = int(e + OX - 16); xs.append(lo + int(np.argmin(g[lo:lo + 33])) - OX if g[lo:lo + 33].min() < 190 else int(e))
        for y, x in zip(range(ya, yb + 1), xs):
            if ya + 3 < y < yb - 3: out_[y + OY, x + OX - 15:x + OX + 16] = 255
        ends += [(xs[0], ya), (xs[-1], yb)]
    print(out, 'joints', ends)
    for l, wd in tears:
        t = Image.new('L', (W, H), 0); c = [(x + OX, y + OY) for x, y in curve(l)]; dr = ImageDraw.Draw(t); dr.line(c, fill=255, width=wd, joint='curve'); x, y = c[-1]; dr.ellipse((x - wd / 2, y - wd / 2, x + wd / 2, y + wd / 2), fill=255)
        m = cv2.GaussianBlur(np.asarray(t, float), (7, 7), 0)[..., None] / 255; out_ = out_ * (1 - m) + np.array([182, 222, 231.]) * m
    ys, xs_ = np.mgrid[0:H, 0:W]  # dọn đốm lẻ quanh tay
    for bx in ((60, 690, 300, 1060), (1000, 740, 1300, 1060)) if out == 'khoc' else ((60, 760, 325, 1070), (1010, 800, 1300, 1050)):
        m = (xs_ >= bx[0] + OX) & (xs_ < bx[2] + OX) & (ys >= bx[1] + OY) & (ys < bx[3] + OY); d = out_.min(2); sat = out_.max(2) - d; g = (d < 253) & m; n3, l3, s3, _ = cv2.connectedComponentsWithStats(g.astype('uint8'), connectivity=8)
        for i in range(1, n3):
            q = l3 == i
            if s3[i, 4] < 260 and sat[q].max() < 25: out_[q] = 255
    ls = []
    for l in limbs: ls.append([(ends[p] if isinstance(p, int) else p) for p in l])
    out_ = np.minimum(out_, pen((W, H), [[(x + OX, y + OY) for x, y in l] for l in ls], k, tone, 4)[..., None])
    Image.fromarray(out_.astype('uint8')).save(out + '.png')
    # bản trong suốt: chỉ xóa phần trắng bên ngoài nhân vật
    g = (out_.min(2) < 215).astype('uint8'); f = cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((9, 9))); z = np.zeros((H + 2, W + 2), 'uint8'); cv2.floodFill(f, z, (0, 0), 2); al = np.where(f == 2, 0, 255).astype('uint8'); print('inside', (al > 0).mean().round(3))
    Image.fromarray(np.dstack([out_.astype('uint8'), al])).save(out + '-trong-suot.png')
smile = [
    [0, (330, 818), (302, 786), (262, 772), (208, 772), (160, 795), (124, 834), (98, 882), (86, 935), (88, 988), (112, 1026), (150, 1052), 1],
    [2, (1000, 864), (1070, 842), (1150, 822), (1210, 820), (1252, 838), (1272, 878), (1268, 930), (1238, 984), (1190, 1026), (1130, 1046), 3],
    [(92, 900), (120, 908), (142, 922)], [(88, 958), (116, 958), (138, 964)], [(1270, 890), (1242, 892), (1220, 900)], [(1258, 948), (1232, 942), (1210, 944)],
    [(139, 1376), (146, 1430), (140, 1485), (122, 1540), (110, 1592), (122, 1634), (168, 1654), (250, 1650), (335, 1628), (398, 1586), (424, 1540), (430, 1496), (500, 1474), (560, 1428), (605, 1366)],
    [(605, 1366), (680, 1402), (770, 1450), (856, 1496), (866, 1544), (896, 1592), (955, 1632), (1035, 1652), (1112, 1646), (1156, 1606), (1172, 1540), (1166, 1470), (1154, 1420), (1141, 1376)],
    [(172, 1653), (166, 1630), (168, 1610)], [(236, 1650), (230, 1628), (232, 1608)], [(1040, 1651), (1044, 1628), (1040, 1608)], [(1104, 1646), (1108, 1624), (1104, 1604)]]
cry = [
    [0, (292, 756), (262, 726), (226, 706), (190, 697), (155, 700), (124, 722), (104, 760), (97, 820), (95, 900), (104, 942), (132, 974), 1],
    [2, (1112, 818), (1190, 782), (1244, 768), (1280, 788), (1290, 832), (1270, 880), (1232, 928), (1190, 978), (1152, 1008), 3],
    [(98, 806), (124, 810), (146, 820)], [(95, 866), (122, 864), (144, 868)], [(1284, 806), (1258, 814), (1238, 826)], [(1276, 868), (1250, 864), (1230, 868)],
    [(140, 1284), (160, 1330), (172, 1400), (178, 1480), (174, 1530), (148, 1562), (146, 1592), (182, 1606), (250, 1608), (306, 1602), (322, 1574), (316, 1530), (328, 1460), (346, 1396), (400, 1370), (466, 1342), (545, 1325), (650, 1330), (700, 1344), (770, 1364), (850, 1376), (930, 1382), (998, 1400), (1000, 1470), (1004, 1532), (990, 1568), (998, 1598), (1050, 1610), (1120, 1608), (1170, 1598), (1182, 1568), (1160, 1536), (1168, 1480), (1190, 1420), (1201, 1350), (1194, 1284)],
    [(190, 1606), (188, 1588), (192, 1574)], [(236, 1608), (234, 1590), (238, 1576)], [(1090, 1610), (1092, 1592), (1088, 1578)], [(1136, 1606), (1138, 1588), (1134, 1574)]]
if __name__ == "__main__": make(sys.argv[1], 'cuoi', (12, 300, 1194, 1377), (247, 247, 249), [((862, 338), (1068, 192)), ((886, 942), (1053, 1040))], smile, 5, (50, 95))
if __name__ == "__main__": make(sys.argv[2], 'khoc', (0, 330, 1200, 1284), (254, 254, 254), [((792, 303), (1000, 180)), ((860, 1040), (1022, 1112))], cry, 5, (30, 110), [([(325, 1278), (320, 1330), (308, 1390), (304, 1450)], 17), ([(926, 1278), (934, 1310), (932, 1345)], 17)])

"""Bản bựa của hai nhân vật. python3 bua.py"""
import numpy as np, cv2
from PIL import Image, ImageDraw
from ve import curve
K, W, H, TOP = 5, 1800, 1560, 120          # nới khung: thêm 200 bên phải, 120 phía trên
INK = (28, 26, 30)
def load(p):
    c = Image.new('RGBA', (W, H), (255, 255, 255, 0)); c.paste(Image.open(p), (0, TOP)); return c
def bulge(im, cx, cy, rx, ry, k):           # phóng to một vùng như soi kính lúp
    a = np.asarray(im); y, x = np.mgrid[0:H, 0:W].astype('float32'); dx, dy = x - cx, y - cy - TOP; r = np.clip((dx / rx) ** 2 + (dy / ry) ** 2, 0, 1); m = 1 - k * (1 - r) ** 2
    return Image.fromarray(cv2.remap(a, (cx + dx * m).astype('float32'), (cy + TOP + dy * m).astype('float32'), cv2.INTER_CUBIC))
class Paint:                                 # vẽ ở cỡ nhỏ rồi phóng to để ra nét Paint
    def __init__(s): s.im = Image.new('RGBA', (W // K, H // K), (255, 255, 255, 0)); s.d = ImageDraw.Draw(s.im)
    def p(s, pts, smooth=True): c = curve(pts, 14) if smooth else np.array(pts, float); return [tuple(q) for q in np.round((c + [0, TOP]) / K).astype(int)]
    def line(s, pts, w=1, c=INK, smooth=True): s.d.line(s.p(pts, smooth), fill=c, width=w)
    def fill(s, pts, c, smooth=True, edge=INK, w=1):
        q = s.p(pts + [pts[0]], smooth); s.d.polygon(q, fill=c); edge and s.d.line(q, fill=edge, width=w)
    def dot(s, x, y, r, c, edge=None): x, y, r = x / K, (y + TOP) / K, r / K; s.d.ellipse((x - r, y - r, x + r, y + r), fill=c, outline=edge)
    def up(s): a = s.im.resize((W, H), Image.BICUBIC); return a
def stack(*l):
    o = Image.new('RGBA', (W, H), (255, 255, 255, 0))
    for i in l: o.alpha_composite(i)
    return o
def shorts(p, shape, base, deco):
    q = Paint(); q.fill(shape, (255, 255, 255), False); m = q.im.split()[3]; t = Paint(); t.d.rectangle((0, 0, W, H), fill=base); deco(t); p.im.paste(t.im, (0, 0), m); p.d.line(p.p(shape + [shape[0]], False), fill=INK)
def save(im, n): im.save(n + '-trong-suot.png'); b = Image.new('RGBA', (W, H), 'white'); b.alpha_composite(im); b.convert('RGB').save(n + '.png')

# ---- quạu: cầm dép tổ ong
b = bulge(load('khoc-khong-nuoc-mat-trong-suot.png'), 835, 650, 350, 215, .42)
s = Paint(); R = np.radians(24); rot = lambda x, y: (1500 + x * np.cos(R) - y * np.sin(R), 330 + x * np.sin(R) + y * np.cos(R))
s.fill([rot(*q) for q in [(-58, 170), (-72, 90), (-74, 0), (-92, -90), (-78, -176), (-20, -216), (44, -204), (88, -140), (92, -50), (76, 40), (74, 110), (54, 180), (0, 206)]], (246, 226, 150), w=2)
for u, v in [(x + (n % 2) * 17, y) for n, y in enumerate((-186, -156, 40, 70, 100)) for x in (-50, -16, 18, 50)]:
    if abs(u) < 60: s.dot(*rot(u, v), 9, (166, 134, 60))
s.fill([rot(*q) for q in [(-104, -20), (-100, -84), (-60, -128), (0, -138), (58, -126), (102, -76), (104, -8), (60, 6), (0, -34), (-58, 2)]], (255, 246, 196), w=2)
for x, y in ((-70, -52), (-40, -88), (0, -102), (40, -86), (72, -46), (-20, -62), (22, -62)): s.dot(*rot(x, y), 10, (166, 134, 60))
p = Paint()
def flowers(t):
    for i in range(7):
        for j in range(4):
            x, y = 330 + i * 185 + (j % 2) * 90, 985 + j * 72; c = ((255, 111, 145), (255, 255, 255))[(i + j) % 2]
            for a in range(5): t.dot(x + 17 * np.cos(a * 1.257), y + 17 * np.sin(a * 1.257), 12, c)
            t.dot(x, y, 9, (255, 205, 60))
shorts(p, [(330, 950), (440, 978), (640, 996), (860, 1000), (1100, 990), (1290, 968), (1386, 944), (1406, 1040), (1394, 1110), (1400, 1192), (1290, 1206), (1184, 1196), (1200, 1112), (1130, 1088), (960, 1072), (800, 1048), (660, 1066), (556, 1104), (552, 1194), (460, 1208), (352, 1192), (366, 1090), (344, 1010)], (88, 178, 226), flowers)
p.line([(334, 976), (640, 1022), (860, 1026), (1100, 1016), (1394, 970)]); p.line([(800, 1026), (790, 1048)])
for x, y in ((398, 1218), (430, 1232), (468, 1216), (500, 1234), (416, 1256), (486, 1262), (1224, 1218), (1262, 1234), (1300, 1218), (1338, 1234), (1244, 1262), (1322, 1262)): p.line([(x, y), (x + 9, y + 12), (x + 2, y + 26)])
for x, y, d in ((392, 716, 1), (404, 704, 1), (416, 722, 1), (1300, 724, -1), (1288, 712, -1), (1276, 730, -1)): p.line([(x, y), (x + 10 * d, y + 18), (x - 2 * d, y + 38)])
for x, k in ((790, -1), (838, .2), (890, 1)): p.line([(x, 100), (x + 14 * k, 62), (x + 52 * k, 40), (x + 58 * k, 8), (x + 30 * k, 10), (x + 40 * k, 34)])
for q in ([(1622, 118), (1676, 150), (1712, 206)], [(1660, 90), (1716, 124), (1752, 184)], [(1376, 150), (1350, 210), (1350, 268)]): p.line(q, 2)
for l in ([(1096, 40), (1104, 78), (1066, 86)], [(1132, 40), (1130, 78), (1168, 82)], [(1066, 112), (1104, 114), (1098, 152)], [(1168, 108), (1132, 114), (1136, 150)]): p.line(l, 2, (224, 52, 27))
p.fill([(772, 548), (846, 543), (852, 622), (768, 626)], (250, 200, 40), False, None); p.line([(786, 562), (782, 596)], 1, (255, 255, 255)); p.fill([(888, 638), (970, 642), (958, 726), (886, 730)], INK, False, None)
quau = (s, b, p)
# ---- cười: mắt lé, trà đá
c = bulge(load('cuoi-trong-suot.png'), 845, 590, 250, 130, .3)
q = Paint()
for cx, cy, px, py in ((748, 420, -24, 18), (938, 406, 26, -20)): q.dot(cx, cy, 50, (255, 255, 255), INK); q.dot(cx + px, cy + py, 21, INK); q.dot(cx + px - 6, cy + py - 7, 6, (255, 255, 255))
for l in ([(676, 330), (720, 306), (790, 322)], [(890, 296), (950, 262), (1000, 290)]): q.line(l, 3)
q.fill([(892, 628), (884, 720), (896, 800), (934, 822), (972, 796), (984, 700), (974, 600), (934, 616)], (255, 142, 170)); q.line([(930, 650), (930, 730), (930, 782)], c=(214, 84, 118))
q.fill([(940, 850), (922, 890), (940, 914), (960, 890)], (182, 226, 240))
def hearts(t):
    for i in range(8):
        for j in range(4):
            x, y = 320 + i * 160 + (j % 2) * 80, 975 + j * 76; r = (226, 40, 70); t.dot(x - 11, y, 14, r); t.dot(x + 11, y, 14, r); t.d.polygon(t.p([(x - 24, y + 5), (x + 24, y + 5), (x, y + 32)], False), fill=r)
shorts(q, [(322, 924), (460, 958), (660, 978), (860, 980), (1080, 966), (1240, 942), (1318, 920), (1346, 1020), (1376, 1120), (1392, 1206), (1230, 1240), (1046, 1218), (1060, 1190), (960, 1146), (880, 1104), (805, 1072), (760, 1130), (700, 1176), (646, 1196), (654, 1222), (480, 1238), (306, 1204), (328, 1120), (330, 1030)], (255, 205, 218), hearts)
q.line([(338, 954), (660, 1004), (860, 1006), (1080, 992), (1326, 948)]); q.line([(824, 1006), (806, 1070)])
q.line([(836, 236), (832, 190), (842, 150)], 2, (72, 150, 60)); q.fill([(842, 150), (800, 128), (752, 140), (780, 172)], (126, 200, 80)); q.fill([(842, 150), (880, 108), (936, 112), (906, 156)], (126, 200, 80))
g = Paint()  # bịch trà đá
g.fill([(1452, 742), (1410, 790), (1384, 880), (1396, 960), (1450, 996), (1530, 994), (1582, 954), (1590, 870), (1560, 786), (1520, 742), (1534, 712), (1486, 726), (1440, 712)], (236, 246, 250), w=2)
g.fill([(1398, 832), (1386, 890), (1400, 956), (1452, 988), (1528, 986), (1576, 950), (1584, 880), (1574, 830), (1480, 842)], (205, 126, 44))
for x, y, r in ((1440, 862, 12), (1504, 878, -10), (1548, 852, 20), (1470, 926, 8), (1532, 930, -14)):
    a = np.radians(r); g.fill([(x + u * np.cos(a) - v * np.sin(a), y + u * np.sin(a) + v * np.cos(a)) for u, v in ((-19, -19), (19, -19), (19, 19), (-19, 19))], (250, 226, 186), False)
g.line([(1500, 900), (1528, 700), (1560, 604)], 4, (224, 52, 27), False); g.line([(1444, 738), (1486, 752), (1530, 738)], 3, (224, 52, 27)); g.line([(1470, 742), (1424, 670), (1440, 600), (1476, 640), (1498, 742)], 1, (224, 52, 27))
for l in ([(182, 560), (150, 610), (150, 670)], [(214, 520), (112, 590), (112, 700)]): q.line(l, 2)
for u, n in ((quau, 'bua-quau'), ((c, q, g), 'bua-cuoi')): save(stack(*[z.up() if isinstance(z, Paint) else z for z in u]), n)

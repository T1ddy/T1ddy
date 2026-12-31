"""Bộ ảnh lướt 'Mục tiêu năm mới' 1080x1350, dùng nhân vật và phòng trọ của meo-bat-luc.
python3 muc_tieu.py -> muc-tieu-1.png ... muc-tieu-6.png"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../meo-bat-luc')
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import phim2 as p, phim, rig, nen
from phim import cam, mv, rs, blit
W, H, TOP = 1080, 1350, 300; SC = H - TOP
F = lambda n, s: ImageFont.truetype(f'{HERE}/font/{n}_400Regular.ttf', s); INK = rig.INK; YEL = (255, 214, 70); CREAM = (255, 247, 228); base = p.cat_state
p.L = phim.L = p.load_rig(); p.N = nen.load(); hx, hs = p.hat_x, p.hat_state


def scene(f, y, C=None, cat=None, hat=None, hatx=None, cx=412, **k):
    p.cat_state = lambda q: {**base(q), **(cat or {})}; p.hat_state = lambda q: {**hs(q), **(hat or {})}; p.hat_x = (lambda q: hatx) if hatx is not None else hx; p.CX = cx
    im = p.world(f, np.eye(3) if C is None else C, **k); p.cat_state, p.hat_state, p.hat_x, p.CX = base, hs, hx, 412
    return im[y:y + SC]


def text(im, s, xy, size, font='Itim', col=INK, anchor='mm', stroke=0, sc=INK): ImageDraw.Draw(im).text(xy, s, font=F(font, size), fill=col, anchor=anchor, stroke_width=stroke, stroke_fill=sc, align='center')
def label(im, s, x, y, size=46, rot=-3, bg=(255, 255, 255)):                   # nhãn dán kiểu meme
    f = F('Itim', size); b = ImageDraw.Draw(im).multiline_textbbox((0, 0), s, font=f, align='center', spacing=4); w, h = int(b[2] - b[0]) + 44, int(b[3] - b[1]) + 34; t = Image.new('RGBA', (w * 2, h * 2)); d = ImageDraw.Draw(t); d.rounded_rectangle((3, 3, w * 2 - 4, h * 2 - 4), 26, fill=bg, outline=INK, width=11)
    d.multiline_text((w - (b[0] + b[2]), h - (b[1] + b[3])), s, font=F('Itim', size * 2), fill=INK, align='center', spacing=8); t = t.rotate(rot, expand=True, resample=Image.BICUBIC); t = t.resize((t.width // 2, t.height // 2), Image.LANCZOS)
    X, Y = int(np.clip(x - t.width / 2, 14, W - 14 - t.width)), int(y - t.height / 2); im.paste(t, (X, Y), t)
def slide(n, sc, title, sub, num=None):
    im = Image.new('RGB', (W, H), CREAM); im.paste(Image.fromarray(np.clip(sc, 0, 255).astype('uint8')), (0, TOP)); d = ImageDraw.Draw(im); d.rectangle((0, TOP - 5, W, TOP + 5), fill=INK); x = W // 2
    s = 108
    while F('Bangers', s).getlength(title) > (820 if num else 980): s -= 2
    if num:
        d.ellipse((46, 62, 186, 202), fill=YEL, outline=INK, width=8); text(im, num, (114, 134), 100, 'Bangers'); text(im, title, (218, 134), s, 'Bangers', anchor='lm'); w = F('Bangers', s).getlength(title)
        rng = np.random.default_rng(n); q = [(212 + (w + 14) * t, 140 + 7 * np.sin(t * 9) + rng.normal(0, 2)) for t in np.linspace(0, 1, 26)]; d.line(q, fill=(232, 66, 60), width=13, joint='curve')      # gạch bỏ mục tiêu
        text(im, sub, (222, 236), 48, anchor='lm')
    else: text(im, title, (x, 134), s, 'Bangers'); text(im, sub, (x, 236), 50)
    return im


L = {}
# 1. bìa
L[1] = slide(1, scene(140, 740, cat=dict(gx=0, gy=0, lid=.12, sad=0, big=1), hat=dict(gx=-1, gy=.2, lid=0), hatx=815, cx=330), 'Mục tiêu năm mới', 'năm nay mình khác rồi nha')
label(L[1], 'mình', 372, 1040, 54); label(L[1], 'cuộc đời', 835, 1130, 54, 4, YEL)
# 2. tiền
L[2] = slide(2, scene(432, 690, cat=dict(gx=-1, gy=0, lid=0, sad=1, big=.6, mouth=.8), hat=dict(gx=.6, gy=.1, lid=0), hatx=300, cx=770), 'Tiết kiệm tiền', 'lương về được đúng 4 phút', '1')
label(L[2], 'lương tháng này', 575, 362, 50, 3, YEL); label(L[2], 'sale 1.1', 300, 1130, 54, 3); label(L[2], 'mình', 780, 1130, 54, -3)
# 3. ngủ sớm
C = np.eye(3); cat = dict(gx=-.15, gy=.75, lid=.3, sad=.7, big=1.05, mouth=0)
bgd = p.world(60, C, hat=False, cat=False); phim.CX = 470; phim.draw_cat(bgd, 60, C, over=cat); yy, xx = np.mgrid[:1920, :1080]; g = np.exp(-(((xx - 452) / 300.) ** 2 + ((yy - 1330) / 380.) ** 2))[..., None]
c = (bgd * (np.array([.12, .12, .22]) + g * np.array([.42, .62, .85]))).astype(np.float32); phim.draw_cat(c, 60, C, dark=True, over=cat)
d = np.zeros((300, 200, 4), 'uint8'); cv2.rectangle(d, (30, 30), (170, 270), (*INK, 255), 26, cv2.LINE_AA); cv2.rectangle(d, (30, 30), (170, 270), (60, 62, 80, 255), -1); cv2.circle(d, (62, 62), 15, (*INK, 255), -1, cv2.LINE_AA); blit(c, d, mv(372, 1335) @ rs(-6, .86), np.eye(3))
L[3] = slide(3, c[740:740 + SC], 'Ngủ trước 11 giờ', '"thêm 1 clip nữa thôi"', '2'); label(L[3], '3 giờ 47 sáng', 790, 400, 54, 4, YEL); label(L[3], 'mình, sáng 7 giờ học', 760, 1235, 48, -3)
# 4. overthinking: bốn đôi mắt
h = (SC - 30) // 4; st = lambda f, C, **k: p.strip(f, C, 254, **k); p.cat_state = lambda q: {**base(q), 'gx': 0, 'gy': .5, 'lid': .1, 'sad': 1, 'big': .7, 'mouth': 0}; p.hat_state = lambda q: dict(gx=-.4, gy=.2, lid=0); p.crowd_gaze = lambda f: -.1
S = [st(335, cam(418, 1000, 2.05), hat=False), st(335, cam(p.hat_x(335) - 40, 1150, 2.0), cat=False), st(335, cam(657, 452, 3.4, 3), hat=False, cat=False), st(335, cam(378, 480, 3.7, -3), hat=False, cat=False)]; p.cat_state, p.hat_state = base, hs
c = np.full((SC, W, 3), 13, np.float32)
for i, s in enumerate(S): c[10 + i * 261:10 + i * 261 + 254] = s
L[4] = slide(4, c, 'Bớt overthinking', '2 giờ sáng, họp khẩn trong đầu:', '3')
for i, (s, x) in enumerate((('mình', 905), ('câu mình lỡ nói\nhồi lớp 8', 170), ('tin nhắn "ừ."\nkhông icon', 850), ('"tương lai em\ntính sao?"', 185))): label(L[4], s, x, TOP + 137 + i * 261, 46, 3 if i % 2 else -3, YEL if i else (255, 255, 255))
# 5. healthy
L[5] = slide(5, scene(20, 760, cat=dict(gx=-1, gy=.9, lid=0, sad=.5, big=1.15), hat=False, cx=560), 'Sống healthy', 'giữ được từ sáng tới… trưa', '4')
label(L[5], 'mì gói lúc\nnửa đêm', 170, 790, 48, -4, YEL); label(L[5], 'mình (đã đăng story\n"eat clean ngày 1")', 780, 1235, 46, 3)
# 6. kết
L[6] = slide(6, scene(905, 760, cam(570, 1190, 1.12, 0, 1290), hat=False, cat=dict(gx=0, gy=.1, lid=.45, sad=1, big=1)), 'Thôi, hẹn năm sau', 'bạn rớt mục tiêu nào trước?')
for i, s in enumerate(('1  tiết kiệm', '2  ngủ sớm', '3  bớt nghĩ', '4  healthy')): label(L[6], s, 850, 440 + i * 125, 50, (-2, 2)[i % 2], YEL)
label(L[6], 'comment số, mình khóc chung', 540, 1285, 52, -2)
for i, im in L.items(): im.save(f'{HERE}/muc-tieu-{i}.png')
os.makedirs(HERE + '/tmp', exist_ok=True); s = Image.new('RGB', (2160, 1800))
for i, im in L.items(): s.paste(im.resize((720, 900), Image.LANCZOS), ((i - 1) % 3 * 720, (i - 1) // 3 * 900))
s.save(HERE + '/tmp/bang.png')

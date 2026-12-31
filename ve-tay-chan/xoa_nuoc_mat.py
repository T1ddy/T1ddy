"""Xóa nước mắt xanh, giữ lại nét đen nằm dưới. python3 xoa_nuoc_mat.py"""
import numpy as np, cv2
from PIL import Image
a = np.asarray(Image.open('khoc.png').convert('RGB')).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]
core = ((b - r > 22) & (g - r > 14)).astype('uint8'); near = cv2.dilate(core, np.ones((41, 41))) > 0
tint = near & (b - r > 1) & (g - r > -2)                       # xanh đậm lẫn quầng xanh nhạt; mũi hồng có r lớn nhất nên không dính
v = np.clip(r / 176 * 255, 0, 255); v[v > 205] = 255           # nền dưới nước mắt là trắng, nét đen vẫn còn
o = a.copy(); o[tint] = v[tint][:, None]
near2 = cv2.dilate(core, np.ones((25, 25))) > 0; o[near2 & (o.min(2) > 225) & (o[..., 0] - o[..., 1] < 6)] = 255
for x0, y0, x1, y1 in ((672, 268, 742, 312), (672, 350, 775, 480), (985, 285, 1040, 325)):   # đốm lẻ còn lại dưới mắt
    _, l, st, _ = cv2.connectedComponentsWithStats((o.min(2) < 250).astype('uint8'), connectivity=8)
    for i in np.unique(l[y0:y1, x0:x1]):
        X, Y, w, h, n = st[i]
        if i and n < 700 and X >= x0 - 12 and Y >= y0 - 12 and X + w <= x1 + 12 and Y + h <= y1 + 12: o[l == i] = 255
# vệt xanh lá nhạt giữa mũi và miệng: xóa phần nhạt không hồng, giữ nét đen và mũi
z = o[455:556, 770:838]; z[(z.min(2) > 200) & (z[..., 0] - z[..., 1] < 4)] = 255
al = np.asarray(Image.open('khoc-trong-suot.png'))[..., 3]
Image.fromarray(o.astype('uint8')).save('khoc-khong-nuoc-mat.png'); Image.fromarray(np.dstack([o.astype('uint8'), al])).save('khoc-khong-nuoc-mat-trong-suot.png')
print('con xanh:', int(((o[..., 2] - o[..., 0]) > 8).sum()))

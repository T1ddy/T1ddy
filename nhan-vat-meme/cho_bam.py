"""Nhân vật mắt bầm do chủ kênh vẽ thêm (cho-bam-goc.png): cắt nền, đổi trắng đen, cho mắt liếc và chớp."""
import os, cv2, numpy as np
G = cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cho-bam-goc.png'), -1); A = G[..., 3]; G = (G[..., :3] * (A[..., None] / 255.) + 255 * (1 - A[..., None] / 255.)).astype('uint8')
MAU = False                                                      # True = giữ màu nón như hình gốc
X = G[..., ::-1].copy() if MAU else np.dstack([np.clip((G @ np.array([.114, .587, .299]) - 14) * 1.06, 0, 255).astype('uint8')] * 3)
MAT = [([(488, 554), (540, 541), (600, 538), (664, 544), (650, 574), (614, 592), (570, 597), (524, 580)], (574, 562), 36, (42, 14)), ([(220, 597), (240, 586), (284, 580), (320, 579), (302, 600), (276, 613), (240, 612)], (264, 594), 22, (24, 8))]
def ve(nhin=(0, 0), mo=1.):                                      # nhin -1..1; mo 0 nhắm .. 1 mở
    a = X.copy()
    for p, c, r, (u, v) in MAT:
        p = np.array(p, np.int32); L = np.zeros(a.shape[:2], 'uint8'); cv2.fillPoly(L, [p], 255, cv2.LINE_AA); k = np.full_like(a, 238); q = (round(c[0] + nhin[0] * u), round(c[1] + nhin[1] * v)); cv2.circle(k, q, r, (12,) * 3, -1, cv2.LINE_AA); cv2.circle(k, (q[0] + r // 5, q[1] - r // 3), max(3, r // 5), (255,) * 3, -1, cv2.LINE_AA)
        if mo < 1: y0, y1 = p[:, 1].min(), p[:, 1].max(); t = round(y0 + (y1 - y0) * (1 - mo)); k[:t] = 255; cv2.line(k, (0, t), (a.shape[1], t), (12,) * 3, 7 if r > 30 else 5)
        if mo < .15: cv2.polylines(k, [np.array([p[0], *p[:3:-1], p[3]], np.int32)], False, (12,) * 3, 20 if r > 30 else 11, cv2.LINE_AA)
        w = (L / 255.)[..., None]; a = (a * (1 - w) + k * w).astype('uint8')
    return np.dstack([a, A])

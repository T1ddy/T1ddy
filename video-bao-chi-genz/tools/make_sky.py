"""Original retro skies for the poster scenes: public/sky{1..5}.jpg + public/cloud{1..5}.png. Nothing is taken from a photo."""
import sys
import numpy as np
from multiprocessing import Pool
from PIL import Image
W, H = 1160, 1500; S = 2; w, h = W // S, H // S
#        sky top, sky bottom, cloud shadow, cloud mid, cloud light, light dir, seed
SK = [((12, 74, 116), (70, 132, 150), (74, 98, 132), (214, 150, 118), (255, 203, 150), (-.75, -.55), 3),
      ((10, 84, 140), (108, 170, 188), (92, 128, 160), (226, 196, 172), (255, 236, 205), (-.4, -.85), 11),
      ((18, 92, 128), (232, 160, 116), (120, 92, 116), (232, 136, 98), (255, 206, 140), (.7, -.5), 23),
      ((44, 62, 120), (226, 128, 112), (84, 72, 124), (214, 112, 112), (255, 186, 146), (.8, -.35), 31),
      ((12, 30, 74), (74, 72, 128), (34, 46, 96), (120, 96, 146), (246, 164, 140), (-.8, -.4), 47)]
def blur(a, r):
    p = int(r * 3) + 1; b = np.pad(a.astype('f4'), p, mode='edge'); fy, fx = np.fft.fftfreq(b.shape[0])[:, None], np.fft.rfftfreq(b.shape[1])
    return np.fft.irfft2(np.fft.rfft2(b) * np.exp(-2 * (np.pi * r) ** 2 * (fx * fx + fy * fy)), b.shape)[p:-p, p:-p]
def fbm(rng, base, o=6):
    out = np.zeros((h, w)); amp = 1
    for k in range(o):
        n = base * 2 ** k; g = rng.random((int(n * h / w) + 3, n + 3)).astype('f4')
        out += amp * (1 - abs(2 * np.asarray(Image.fromarray(g).resize((w, h), Image.BICUBIC)) - 1)); amp *= .52
    return (out - out.min()) / (out.max() - out.min())
def noise3(rng, shape, c):
    """smooth, grid-free 3D noise with features about c voxels wide (band-passed white noise)"""
    F = np.fft.rfftn(rng.normal(size=shape).astype('f4')); q = [np.fft.fftfreq(shape[0]), np.fft.fftfreq(shape[1]), np.fft.rfftfreq(shape[2])]
    r2 = (q[0][:, None, None] ** 2 + q[1][None, :, None] ** 2 + q[2][None, None, :] ** 2) * c * c * 2.2; v = np.fft.irfftn(F * (r2 * np.exp(-r2)), shape, axes=(0, 1, 2)).astype('f4')
    return v / v.std()
def one(i):
    """a small volume of cloud: puffs, eaten away by billowy noise, lit by one low sun (light is carried down layer by layer)"""
    top, bot, sh, mid, li, L, seed = SK[i]; rng = np.random.default_rng(seed); vh, vw, vd = 500, 387, 110
    Y, X, Z = np.ogrid[0:vh, 0:vw, 0:vd]; X, Y, Z = X.astype('f4'), Y.astype('f4'), Z.astype('f4'); m = np.full((vh, vw, vd), -1, 'f4')
    def puff(cx, cy, cz, r, k=0):
        R = r * 1.5; b = [slice(int(max(0, c - R)), int(max(0, min(n, c + R + 1)))) for c, n in ((cy, vh), (cx, vw), (cz, vd))]
        if all(q.stop > q.start for q in b):
            d = 1 - np.sqrt((X[:, b[1]] - cx) ** 2 + ((Y[b[0]] - cy) * 1.08) ** 2 + ((Z[:, :, b[2]] - cz) * max(1, r * 1.55 / (vd * .5))) ** 2) / r
            m[tuple(b)] = np.maximum(m[tuple(b)], d * min(1, r / 34))
        if k < 2:
            for _ in range(11 if k == 0 else 7):
                a, e = rng.uniform(-np.pi, 0), rng.uniform(-.9, .9)
                puff(cx + np.cos(a) * np.cos(e) * r * .85, cy + np.sin(a) * np.cos(e) * r * .8, cz - abs(np.sin(e)) * r * .6, r * rng.uniform(.34, .58), k + 1)
    side = 1 if i % 2 else -1
    for cx, cy, r in ((.5 + side * .2, .46, .2), (.5 + side * .42, .56, .19), (.5, .66, .2), (.5 - side * .3, .74, .17), (.5 + side * .25, .86, .27), (.5 - side * .15, 1.0, .27), (.5 - side * .45, .98, .2), (.5 - side * .42, .34, .06)):
        puff((cx + rng.uniform(-.05, .05)) * vw, (cy + rng.uniform(-.03, .03)) * vh, vd * rng.uniform(.5, .62), r * vw * rng.uniform(.9, 1.1))
    n3 = np.zeros((vh, vw, vd), 'f4'); amp = 1; tot = 0
    for o, c in enumerate((44, 21, 10, 5)):
        n3 += amp * np.minimum(1.4, abs(noise3(rng, (vh, vw, vd), c)) * .8); tot += amp; amp *= .56
    n3 /= tot; dens = np.clip((m + .14 - n3 * .62) * 6, 0, 1) * .13; del m, n3
    lit = np.empty_like(dens); T = np.ones((vw, vd), 'f4'); dx, dz = -L[0] * 1.0, .12
    def shift(a, s, ax): k = int(np.floor(s)); f = s - k; r = lambda q: np.roll(a, q, ax); return r(k) * (1 - f) + r(k + 1) * f
    for y in range(vh): T = shift(shift(T, dx, 0), dz, 1); T[:, 0] = 1; T[0 if dx > 0 else -1] = 1; lit[y] = T; T = T * np.exp(-dens[y] * .5); T += (1 - T) * .012
    a3 = 1 - np.exp(-dens * 1.5); tr = np.cumprod(1 - a3, 2); front = np.concatenate([np.ones((vh, vw, 1), 'f4'), tr[:, :, :-1]], 2); wgt = front * a3
    a = 1 - tr[:, :, -1]; t = (wgt * lit).sum(2) / np.maximum(a, 1e-3); lo, hi = np.percentile(t[a > .6], (5, 95)); t = np.clip((t - lo) / (hi - lo), 0, 1) ** .85
    big = lambda q: np.asarray(Image.fromarray((np.clip(q, 0, 1) * 255).astype('u1')).resize((w, h), Image.BICUBIC), 'f4') / 255
    a, t = big(a), big(t); a = np.clip(a * 1.05, 0, 1); n = fbm(rng, 3)
    sh, mid, li = (np.array(c, 'f4') for c in (sh, mid, li)); q = t[..., None]
    col = np.where(q < .5, sh + (mid - sh) * q * 2, mid + (li - mid) * (q * 2 - 1))
    up = lambda m, mode: Image.fromarray(np.clip(m, 0, 255).astype('u1'), mode).resize((W, H), Image.BICUBIC)
    g = rng.normal(0, 13, (H, W, 1)); g = g * .7
    rgb = np.clip(np.asarray(up(col, 'RGB'), 'f4') + g, 0, 255).astype('u1')
    Image.fromarray(np.dstack([rgb, np.asarray(up(a * 255, 'L'))])).quantize(256, dither=Image.Dither.FLOYDSTEINBERG, method=Image.Quantize.FASTOCTREE).save(f'public/cloud{i+1}.png', optimize=False)
    v = np.linspace(0, 1, H)[:, None, None] ** 1.2; wisps = np.asarray(up(255 * np.clip(blur(n, 9) - .62, 0, 1) * .6, 'L'), 'f4')[..., None] / 255
    sky = np.array(top, 'f4') + (np.array(bot, 'f4') - np.array(top, 'f4')) * v; sky = np.broadcast_to(sky, (H, W, 3)) * (1 - wisps) + mid * wisps
    Image.fromarray(np.clip(sky + rng.normal(0, 9, (H, W, 1)), 0, 255).astype('u1')).save(f'public/sky{i+1}.jpg', quality=88)
if __name__ == '__main__':
    with Pool(3) as p: p.map(one, range(5))

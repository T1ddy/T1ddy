"""Grain, halftone picture and soundtrack, all computed (numpy + Pillow). Run from the project folder."""
import json, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
T = json.load(open('src/timeline.json')); rng = np.random.default_rng(7)
EP = 2 if '2' in sys.argv[1:] else 1                                # 'python3 tools/make_assets.py 2' scores the episode 2 hook
h = json.load(open('src/hook2.json')) if EP == 2 else None
# grain
g = np.clip(238 + rng.normal(0, 13, (960, 540)), 0, 255).astype(np.uint8)
Image.fromarray(g).resize((1080, 1920), Image.BICUBIC).save('public/grain.png')
# picture: a hand holding a phone that is talking, printed as a 45-degree halftone
S = (590, 700); im = Image.new('L', S, 205); d = ImageDraw.Draw(im)
for i in range(700): d.line([(0, i), (590, i)], fill=int(222 - i * .09))
d.rounded_rectangle([150, 430, 470, 900], 90, fill=105)
d.rounded_rectangle([190, 90, 420, 560], 34, fill=18); d.rounded_rectangle([204, 112, 406, 538], 20, fill=238)
for y, a, b in [(140, 220, 350), (222, 262, 392), (304, 220, 372), (386, 282, 392)]:
    d.rounded_rectangle([a, y, b, y + 58], 24, fill=70 if a < 230 else 150)
for k in range(4): d.rounded_rectangle([372, 330 + k * 62, 480, 382 + k * 62], 26, fill=92 + k * 8)
d.rounded_rectangle([132, 330, 226, 560], 44, fill=98)
im = im.filter(ImageFilter.GaussianBlur(2.5)); K = 3
a = np.asarray(im.resize((590 * K, 700 * K)), float) / 255; yy, xx = np.mgrid[0:700 * K, 0:590 * K]
c = 11 * K; u = (xx + yy) / 2 ** .5 * np.pi * 2 / c; v = (xx - yy) / 2 ** .5 * np.pi * 2 / c
dots = (np.cos(u) + np.cos(v)) / 4 + .5
ink = (dots > a * .96 + .02).astype(float)
ink = np.asarray(Image.fromarray((ink * 255).astype(np.uint8)).resize(S, Image.LANCZOS))
out = np.zeros((700, 590, 4), np.uint8); out[..., :3] = (23, 21, 15); out[..., 3] = ink
Image.fromarray(out).save('public/halftone.png')
# sound: 120 bpm, so a beat is 15 frames and every cut sits on the grid
SR = 48000; N = int(T['total'] / 30 * SR); mixb = np.zeros((N, 2))
def put(fr, s, vol=1., pan=0.):
    i = int(fr / 30 * SR); s = s[:max(0, N - i)] * vol
    mixb[i:i + len(s), 0] += s * (1 - max(0, pan)); mixb[i:i + len(s), 1] += s * (1 + min(0, pan))
t = lambda s: np.arange(int(s * SR)) / SR
def noise(s, lo, hi):
    n = int(s * SR); F = np.fft.rfft(rng.normal(size=n)); q = np.fft.rfftfreq(n, 1 / SR)
    F[(q < lo) | (q > hi)] = 0; x = np.fft.irfft(F, n); return x / (abs(x).max() + 1e-9)
def kick(): x = t(.28); return np.sin(2 * np.pi * (48 * x + 9 * (1 - np.exp(-x * 34)))) * np.exp(-x * 13)
def hat(): x = t(.05); return noise(.05, 7000, 15000) * np.exp(-x * 80)
def clap(): x = t(.18); return noise(.18, 900, 5200) * np.exp(-x * 26)
def bass(m): x = t(.23); w = 2 * np.pi * 440 * 2 ** ((m - 69) / 12) * x; return (np.sin(w) + .35 * np.sin(2 * w)) * np.exp(-x * 7) * np.minimum(1, x * 200)
def key(m): x = t(.6); w = 2 * np.pi * 440 * 2 ** ((m - 69) / 12) * x; return (np.sin(w) + .4 * np.sin(2 * w) * np.exp(-x * 9)) * np.exp(-x * 6) * np.minimum(1, x * 300)
def blip(m): x = t(.13); return np.sin(2 * np.pi * (440 * 2 ** ((m - 69) / 12) * x + 40 * x * x * 8)) * np.exp(-x * 26)
def swish(s=.4): x = t(s); return noise(s, 500, 6500) * np.sin(np.pi * x / s) ** 2
def thud(): x = t(.25); return kick()[:len(x)] * .9 + noise(.25, 200, 2600) * np.exp(-x * 40) * .5
def snip(): x = t(.09); return noise(.09, 3000, 12000) * (np.exp(-x * 90) + .8 * np.exp(-abs(x - .045) * 160))
groove0, pay, loop = T['focus'][0], T['payoff'], T['loop']
roots = [45, 45, 41, 43]                                             # Am, Am, F, G per 2 seconds
for b in range(T['total'] // 15):
    f = b * 15; root = roots[(b // 4) % 4]; full = groove0 <= f < pay or pay + 15 <= f < loop
    if h and h['strike'] - 4 < f < h['wrong']: continue             # the beat drops out while the pen works
    if f < T['cuts'][0] or full: put(f, kick(), .62)
    put(f + 7.5, hat(), .16, .3)
    if full:
        if b % 2: put(f, clap(), .24)
        put(f, hat(), .09, -.3); put(f, bass(root), .34); put(f + 11.25, bass(root + 12), .2)
        if b % 2 == 0: [put(f + 7.5, key(root + 12 + k), .075, p) for k, p in ((0, -.4), (3 if root == 45 else 4, 0), (7, .4))]
    elif f < T['cuts'][0]: put(f, bass(45), .26)
if h:
    for i, p in enumerate(h['pops']): put(p, blip(70 + i), .2 + .012 * i, (-.5, .5)[i % 2]); put(p, hat(), .1)
    squeak = lambda s, a, b: noise(s, a, b) * np.sin(np.pi * t(s) / s) ** .5
    put(h['strike'] - 7, swish(.28), .4)
    for k in (0, 5, 9): put(h['strike'] + k, squeak(.12, 1500, 4200), .42, (-.3, .3, 0)[k // 4])
    put(h['wrong'] - 5, swish(.2), .4); put(h['wrong'], thud(), 1.15); put(h['wrong'], noise(.35, 60, 420) * np.exp(-t(.35) * 12), .6)
    put(h['flip'] - 4, swish(.2), .4); put(h['flip'], clap(), .4); put(h['flip'] + 3, blip(81), .3); put(h['flip'] + 6, blip(88), .3)
else: put(T['strike'], swish(.38), .34); put(T['wrong'], thud(), .75); put(T['different'], thud(), .6)
for c in T['cuts']: put(c - 1, snip(), .5)
put(T['split'], swish(.6), .4)
for i, a in enumerate(T['focus']):
    if i: put(a - 11, swish(.4), .2)
    put(a + 6, swish(.2), .16); [put(a + 9 + k * 2, blip(76 + (k % 3)), .05) for k in range(6)]
    put(a + T['reply'], blip(81), .26); put(a + T['reply'] + 3, blip(88), .24)
put(pay - 9, swish(.35), .4); put(pay, thud(), .8)
[put(pay, key(m), .12) for m in (57, 64, 69, 72)]; [put(T['payoff2'], key(m), .11) for m in (60, 64, 67, 72)]
put(loop, swish(.5), .42); put(loop + 14, thud(), .55)
mixb = np.tanh(mixb * 1.15); mixb *= .84 / abs(mixb).max()
e = int(.02 * SR); mixb[-e:] *= np.linspace(1, 0, e)[:, None]
w = wave.open('public/sound2.wav' if EP == 2 else 'public/sound.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mixb * 32767).astype('<i2').tobytes()); w.close()

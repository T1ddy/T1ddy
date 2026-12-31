"""Nhạc lofi và tiếng động, không giọng nói. python3 am.py -> tmp/am.wav"""
import wave
import numpy as np
from phim import T, END, FPS, BLINK_C, BLINK_H
SR = 48000; N = int(END / FPS * SR); m = np.zeros((N, 2)); wet = np.zeros((N, 2)); rng = np.random.default_rng(3); t = lambda s: np.arange(int(s * SR)) / SR; hz = lambda n: 440 * 2 ** ((n - 69) / 12)
def put(f, s, v=1., pan=0., w=.15):
    i = int(f / FPS * SR); s = s[:max(0, N - i)] * v; st = np.c_[s * (1 - max(0, pan)), s * (1 + min(0, pan))]; m[i:i + len(s)] += st; wet[i:i + len(s)] += st * w
def noise(s, lo, hi):
    n = int(s * SR); F = np.fft.rfft(rng.normal(size=n)); q = np.fft.rfftfreq(n, 1 / SR); F[(q < lo) | (q > hi)] = 0; x = np.fft.irfft(F, n); return x / abs(x).max()
def ep(n, s=2.2): x = t(s); w = 2 * np.pi * hz(n) * x; return np.sin(w + 1.0 * np.exp(-x * 5) * np.sin(w)) * np.exp(-x * 1.6) * np.minimum(1, x * 90) * np.minimum(1, (s - x) * 10) * (1 + .12 * np.sin(26 * x))
def mar(n, s=.45): x = t(s); w = 2 * np.pi * hz(n) * x; return (np.sin(w) * np.exp(-x * 10) + .35 * np.sin(3.93 * w) * np.exp(-x * 32)) * np.minimum(1, x * 900)
def wood(n): x = t(.2); w = 2 * np.pi * hz(n) * x; return (np.sin(w) + .5 * np.sin(2.7 * w)) * np.exp(-x * 34) + .3 * noise(.2, 400, 3000) * np.exp(-x * 90)
def sub(n, s=.8): x = t(s); return np.tanh(1.5 * np.sin(2 * np.pi * hz(n) * x)) * np.exp(-x * 2.4) * np.minimum(1, x * 90) * np.minimum(1, (s - x) * 25)
def kick(): x = t(.28); return np.sin(2 * np.pi * (48 * x + 8 * (1 - np.exp(-x * 34)))) * np.exp(-x * 13)
def hat(): x = t(.05); return noise(.05, 7000, 15000) * np.exp(-x * 80)
def rim(): x = t(.18); return noise(.18, 600, 3600) * np.exp(-x * 28)
def whis(n, s, g=0): x = t(s); return np.sin(2 * np.pi * (hz(n) * x + g * x * x) + .9 * np.sin(2 * np.pi * 5.4 * x) * np.minimum(1, x * 3)) * np.minimum(1, x * 18) * np.minimum(1, (s - x) * 9)
def swish(s, lo=400, hi=5000): x = t(s); return noise(s, lo, hi) * np.sin(np.pi * x / s) ** 2
def clink(): x = t(.7); return sum(a * np.sin(2 * np.pi * h * x) * np.exp(-x * d) for a, h, d in ((1, 1480, 9), (.6, 2730, 14), (.4, 4120, 22)))
def step(): x = t(.13); return noise(.13, 90, 900) * np.exp(-x * 38) + .8 * np.sin(2 * np.pi * 95 * x) * np.exp(-x * 40)
# ---- nhạc: đang yên thì có khách, tới lúc đấu mắt thì im, mất mì thì chỉ còn tiếng đàn lẻ
ch = [(41, 57, 60, 64), (43, 59, 62, 65), (40, 55, 59, 62), (45, 60, 64, 67)]; bar = 72
for b in range(4):
    f = b * bar + 6; c = ch[b]
    for k, n in enumerate(c[1:]): put(f + k * 1.2, ep(n), .10, -.3 + .3 * k, .4); put(f + 41, ep(n, 1.1), .05, .3 - .3 * k, .4)
    put(f, sub(c[0]), .3); put(f + 27, sub(c[0], .4), .2); put(f + 45, sub(c[0] + 7, .5), .18)
    for q, x, v in ((0, kick(), .55), (27, kick(), .35), (18, rim(), .16), (54, rim(), .18)): put(f + q, x, v)
    for q in range(8): put(f + q * 9 + (1.5 if q % 2 else 0), hat(), .035 if q % 2 else .05, .2)
for i, (n, d) in enumerate(((76, 9), (74, 9), (71, 18), (72, 9), (69, 27))): put(36 + [0, 9, 18, 36, 45][i], mar(n), .13, .2, .5)
# đấu mắt: ù trầm, sáo gió, tim đập
x = t(3.1); put(300, (np.sin(2 * np.pi * 55 * x) + .5 * np.sin(2 * np.pi * 82.4 * x)) * np.minimum(1, x * 2) * np.minimum(1, (3.1 - x) * 3), .13); put(302, swish(2.8, 300, 1200), .06)
for f, n, s in ((308, 81, .22), (314, 86, .22), (320, 81, .22), (326, 86, .22), (332, 81, .95)): put(f, whis(n, s), .10, -.1, .8)
for f in (340, 345, 354, 359, 367): put(f, kick(), .5)
# hết mì
for f, n in ((458, 72), (468, 71), (478, 69), (490, 64), (576, 69), (590, 67), (604, 64), (648, 62), (694, 69), (712, 72), (732, 67), (750, 64)): put(f, ep(n, 2.6), .15, -.1, .8)
for f, n in ((490, 45), (576, 41), (648, 40), (732, 45)): put(f, sub(n, 1.6), .2); put(f, ep(n + 12, 2.6), .09, .1, .6)
# ---- "lời thoại": mỗi cú liếc một tiếng. Mèo là mộc cầm, con đội nón là gỗ trầm
for f, n in ((48, 76), (70, 72), (104, 79), (140, 72), (152, 79), (262, 84), (268, 72), (278, 81), (306, 79), (322, 72), (330, 79), (380, 77), (392, 76), (404, 74), (418, 72), (456, 69), (466, 71), (584, 67), (690, 72), (728, 67)): put(f, mar(n), .24, -.25, .35); put(f + 1.3, mar(n + (3 if n > 76 else -2)), .13, -.25, .35)
for f, n in ((136, 50), (154, 53), (224, 48), (232, 53), (246, 47), (256, 53), (312, 48), (326, 53), (344, 48), (352, 53), (372, 45)): put(f, wood(n), .5, .3, .3); put(f + 2, wood(n - 3), .3, .3, .3)
for f in BLINK_C: put(f, mar(88, .12), .06, -.2)
for f in BLINK_H: put(f, wood(60), .13, .3)
put(168, swish(.35), .10); put(262, whis(84, .25, 500), .06, 0, .5); put(300, swish(.4), .16)
for a, b, p0, p1 in ((86, 128, .8, .4), (378, 424, .4, -.4), (493, 556, -.4, -.9)):
    for i, f in enumerate(range(a, b, 6)): put(f, step(), .38, p0 + (p1 - p0) * i / 8, .1)
put(462, clink(), .10, -.4, .4); put(467, clink(), .05, -.4, .4); put(456, swish(.45), .10, -.4)
x = t(.42)
for f, v in ((532, .10), (546, .075), (560, .05)): put(f, noise(.42, 700, 3800) * (x / .42) ** 1.5 * (.6 + .4 * np.sin(2 * np.pi * 27 * x)) * np.minimum(1, (.42 - x) * 60), v, -.8, .3)     # húp mì ngoài cửa
x = t(1.25); put(622, noise(1.25, 250, 2300) * np.minimum(1, x * 7) * np.exp(-x * 2.4), .15, 0, .3); put(624, whis(64, .8, -60), .025, 0, .5)
for f in (660, 662, 664, 666, 669): x = t(.06); put(f, np.tanh(3 * np.sin(2 * np.pi * 120 * x)) * np.exp(-x * 20), .10)
put(670, wood(40), .5)
for i, f in enumerate((676, 694, 714, 738, 756)):
    x = t(1.3); F = np.fft.rfft(noise(1.3, 35, 420) * np.exp(-x * 4.5)); put(f + 4, np.fft.irfft(F, len(x)), .42, -.4, .7); x = t(.9); put(f + 8, noise(.9, 2500, 8000) * (rng.random(len(x)) < .012) * np.exp(-x * 4), .12, -.4, .5)
x = t(4.4); put(662, np.sin(2 * np.pi * 4300 * x) * (np.sin(2 * np.pi * 15 * x) > 0) * (np.sin(2 * np.pi * .9 * x) > .1), .010, .5, .3)
# ---- vang phòng, nhiễu băng, hòa
ir = np.random.default_rng(1).normal(size=(int(1.1 * SR), 2)) * np.exp(-t(1.1) * 5.5)[:, None]; n = N + len(ir); w = np.fft.irfft(np.fft.rfft(wet, n, axis=0) * np.fft.rfft(ir, n, axis=0), n, axis=0)[:N]; m += w * .035
m += noise(N / SR, 900, 7000)[:, None] * .006; m[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]
m = np.tanh(m * 1.3 / np.percentile(abs(m), 99.9) * .75); o = wave.open('tmp/am.wav', 'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((m * 32000).astype('<i2').tobytes()); o.close()

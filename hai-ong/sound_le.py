"""Nhạc lofi + tiếng động cho le.py. python3 sound_le.py"""
import wave, os
import numpy as np
from le import T, TOTAL, HERE, BUR, KEYS
rng = np.random.default_rng(7); SR = 48000; N = int(TOTAL / 30 * SR); m = np.zeros((N, 2)); t = lambda s: np.arange(int(s * SR)) / SR
def put(fr, s, vol=1., pan=0.):
    i = int(fr / 30 * SR); s = s[:max(0, N - i)] * vol; m[i:i + len(s), 0] += s * (1 - max(0, pan)); m[i:i + len(s), 1] += s * (1 + min(0, pan))
def noise(s, lo, hi):
    n = int(s * SR); F = np.fft.rfft(rng.normal(size=n)); q = np.fft.rfftfreq(n, 1 / SR); F[(q < lo) | (q > hi)] = 0; x = np.fft.irfft(F, n); return x / (abs(x).max() + 1e-9)
hz = lambda n: 440 * 2 ** ((n - 69) / 12)
def kick(): x = t(.28); return np.sin(2 * np.pi * (48 * x + 9 * (1 - np.exp(-x * 34)))) * np.exp(-x * 13)
def hat(): x = t(.05); return noise(.05, 7000, 15000) * np.exp(-x * 80)
def clap(): x = t(.18); return noise(.18, 900, 5200) * np.exp(-x * 26)
def bass(n): x = t(.23); w = 2 * np.pi * hz(n) * x; return (np.sin(w) + .35 * np.sin(2 * w)) * np.exp(-x * 7) * np.minimum(1, x * 200)
def key(n): x = t(.6); w = 2 * np.pi * hz(n) * x; return (np.sin(w) + .4 * np.sin(2 * w) * np.exp(-x * 9)) * np.exp(-x * 6) * np.minimum(1, x * 300)
def blip(n): x = t(.13); return np.sin(2 * np.pi * (hz(n) * x + 320 * x * x)) * np.exp(-x * 26)
def coin(n): x = t(.16); return (np.sin(2 * np.pi * hz(n) * x) + .6 * np.sin(2 * np.pi * hz(n) * 2.76 * x)) * np.exp(-x * 30)
def swish(s=.3): x = t(s); return noise(s, 500, 6500) * np.sin(np.pi * x / s) ** 2
def slap(): x = t(.3); return np.pad(kick(), (0, len(x) - len(kick()))) + noise(.3, 200, 3000) * np.exp(-x * 38) * .6
def lp(x, c): F = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F / (1 + (q / c) ** 4), len(x))
def ep(n, s=1.9):  # soft electric piano
    x = t(s); w = 2 * np.pi * hz(n) * x; return np.sin(w + 1.1 * np.exp(-x * 5) * np.sin(w) + .25 * np.exp(-x * 14) * np.sin(7 * w)) * np.exp(-x * 1.7) * np.minimum(1, x * 120) * (1 + .13 * np.sin(2 * np.pi * 4.2 * x)) * np.minimum(1, (s - x) * 12)
def sub(n, s=.85): x = t(s); w = 2 * np.pi * hz(n) * x; return np.tanh(1.5 * np.sin(w) + .25 * np.sin(2 * w)) * np.exp(-x * 2.2) * np.minimum(1, x * 90) * np.minimum(1, (s - x) * 25)
def rim(): x = t(.2); return noise(.2, 500, 3800) * np.exp(-x * 24) + .5 * np.sin(2 * np.pi * 190 * x) * np.exp(-x * 30)
def mar(n): x = t(.5); w = 2 * np.pi * hz(n) * x; return (np.sin(w) * np.exp(-x * 9) + .35 * np.sin(3.93 * w) * np.exp(-x * 30) + .1 * np.sin(9.2 * w) * np.exp(-x * 70)) * np.minimum(1, x * 900)
def whis(n, s): x = t(s); return np.sin(2 * np.pi * hz(n) * x + .9 * np.sin(2 * np.pi * 5.4 * x) * np.minimum(1, x * 4)) * np.minimum(1, x * 25) * np.minimum(1, (s - x) * 18)
def snap(): x = t(.1); return noise(.1, 1700, 4200) * np.exp(-x * 60)
def boing(): x = t(.45); return np.sin(2 * np.pi * (170 * x + 26 * np.sin(2 * np.pi * 9 * x) / 9 + 150 * x * x)) * np.exp(-x * 8)
def buzz(): x = t(.32); return np.tanh(3 * np.sin(2 * np.pi * 150 * x)) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 14 * x))) * np.minimum(1, x * 80) * np.minimum(1, (.32 - x) * 40)
def growl(s=.7): x = t(s); return lp(np.tanh(4 * np.sin(2 * np.pi * (85 * x + 14 * np.sin(2 * np.pi * 23 * x) / 23))) * (.7 + .3 * noise(s, 60, 900)), 1500) * np.minimum(1, x * 30) * np.minimum(1, (s - x) * 8)
def step(): x = t(.1); return noise(.1, 120, 1100) * np.exp(-x * 45)
def boom(): x = t(.7); return lp(noise(.7, 40, 900) * np.exp(-x * 7), 700) * 1.6 + np.pad(kick(), (0, len(x) - len(kick()))) * .4
def crackle(): x = t(.6); return noise(.6, 3000, 11000) * (rng.random(len(x)) < .02) * np.exp(-x * 4)
def knock(): x = t(.12); return np.sin(2 * np.pi * 210 * x) * np.exp(-x * 45) + noise(.12, 300, 2200) * np.exp(-x * 70) * .6
def ring(): x = t(.4); return (np.sin(2 * np.pi * 523 * x) + np.sin(2 * np.pi * 659 * x)) * .5 * np.sin(np.pi * x / .4)
ch = [(41, 57, 60, 64, 67), (43, 59, 62, 65, 69), (40, 55, 59, 62, 67), (45, 60, 64, 67, 71)]; mel = {0: (79, 76), 1: (77, 74), 2: (76, 79), 3: (81, 79), 5: (84, 81), 6: (79, 76), 8: (83, 84)}
stop = [(T['cua'] - 3, T['cua'] + 34), (T['goi'] - 3, T['goi'] + 14), (T['goi'] + 38, T['goi'] + 58)]
for bar in range(TOTAL // 60 + 1):
    f = bar * 60; c = ch[bar % 4]
    ev = [(0, ep(n), .1, -.35 + .23 * k) for k, n in enumerate(c[1:])] + [(33, ep(n, .9), .055, .3 - .2 * k) for k, n in enumerate(c[1:4])] + [(0, sub(c[0]), .34, 0), (22.5, sub(c[0], .4), .22, 0), (37, sub(c[0] + 7, .5), .22, 0), (0, kick(), .6, 0), (22.5, kick(), .4, 0), (15, rim(), .28, 0), (45, rim(), .3, 0)] + [(k * 7.5 + (1.6 if k % 2 else 0), lp(hat(), 9000), (.13, .07)[k % 2], .25) for k in range(8)] + [(15 * a, mar(n), .15, .2) for a, n in zip((1, 2.6), mel.get(bar, ()))]
    for a, x, v, p in ev:
        if not any(lo <= f + a < hi for lo, hi in stop): put(f + a, x, v, p)
for s0, off, end in ((0, 24, T['cua'] - 6), (T['vui'], 110, T['het'] - 6)):
    for x, y, t0, _ in BUR:
        for q in (0, 88, 176):
            f = t0 + q - off + 5
            if 0 <= f < end - s0: put(s0 + f, boom(), .3, (x - 540) / 900); put(s0 + f + 9, crackle(), .3, (x - 540) / 900)
put(1, buzz(), .16); put(2, blip(81), .3); put(41, blip(86), .28)
[put(T['cua'] + k, knock(), .8) for k in (2, 8, 14)]; put(T['cua'] + 28, swish(.25), .4); put(T['cua'] + 34, slap(), .75); put(T['cua'] + 36, boing(), .35)
put(T['lich'] + 15, noise(.4, 1200, 9000) * np.exp(-t(.4) * 6), .5); put(T['lich'] + 18, swish(.35), .4); put(T['lich'] + 34, blip(79), .3); put(T['lich'] + 46, slap(), .6); put(T['lich'] + 48, coin(88), .3); put(T['lich'] + 51, coin(93), .3)
put(T['tu'] - 2, lp(kick(), 700), .7); put(T['tu'], swish(.4), .5); put(T['tu'] + 12, lp(np.sin(2 * np.pi * 100 * t(1.8)) * .5 + noise(1.8, 60, 400) * .3, 600) * np.minimum(1, (1.8 - t(1.8)) * 6), .12); put(T['tu'] + 10, blip(76), .28)
[(put(T['tinh'] + k, blip(84 + i), .22), put(T['tinh'] + k, knock(), .3)) for i, k in enumerate(KEYS)]; put(T['tinh'] + 16, blip(72), .15); put(T['tinh'] + 40, blip(77), .2); put(T['tinh'] + 76, slap(), .7); [put(T['tinh'] + 78 + k * 2.4, coin(76 + 2 * k), .16, (-.3, .3)[k % 2]) for k in range(11)]
put(T['goi'] - 1, ring(), .22); put(T['goi'] + 9, blip(88), .2); put(T['goi'] + 38, swish(.2), .4); put(T['goi'] + 42, slap(), .95); put(T['goi'] + 44, boing(), .4); [put(T['goi'] + 48 + k * 5, blip(88 - k), .07) for k in range(7)]
put(T['vui'], swish(.35), .35); put(T['vui'] + 6, blip(79), .28); put(T['vui'] + 28, blip(83), .24); put(T['vui'] + 74, swish(.35), .4)
m = np.tanh(m * 1.15); m *= .84 / abs(m).max(); e = int(.02 * SR); m[-e:] *= np.linspace(1, 0, e)[:, None]; os.makedirs(HERE + '/tmp', exist_ok=True)
w = wave.open(HERE + '/tmp/am.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype('<i2').tobytes()); w.close()

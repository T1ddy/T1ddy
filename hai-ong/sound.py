"""Nhạc lofi + tiếng động cho pov.py. python3 sound.py"""
import wave, os
import numpy as np
from pov import T, TOTAL, HERE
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
angry, dep, chay, quan = T['guong'] + 45, T['dep'], T['chay'], T['quan']
ch = [(41, 57, 60, 64, 67), (40, 55, 59, 62, 67), (38, 57, 60, 65, 69), (43, 53, 59, 62, 69)]; mel = {0: (76, 79), 2: (74, 72), 3: (72, 69), 5: (79, 76), 6: (81, 79), 7: (74, 71)}
for bar in range(TOTAL // 60 + 1):                               # lofi; tắt lúc nổi quạu, dồn trống lúc chạy
    f = bar * 60; c = ch[bar % 4]
    ev = [(0, ep(n), .1, -.35 + .23 * k) for k, n in enumerate(c[1:])] + [(33, ep(n, .9), .055, .3 - .2 * k) for k, n in enumerate(c[1:4])] + [(0, sub(c[0]), .34, 0), (37, sub(c[0], .5), .24, 0), (0, kick(), .6, 0), (37.5, kick(), .42, 0), (30, rim(), .3, 0)] + [(k * 7.5 + (1.6 if k % 2 else 0), lp(hat(), 9000), (.13, .07)[k % 2], .25) for k in range(8)] + [(15 * a, ep(n, 1.1), .1, .2) for a, n in zip((1, 2.61), mel.get(bar % 8, ()))]
    for a, x, v, p in ev:
        if not angry - 4 <= f + a < quan + 30 and not T['sep'] + 34 <= f + a < T['tien']: put(f + a, x, v, p)
for i in range((quan - dep) // 15 + 1): put(dep + i * 15, kick(), .6); put(dep + i * 15 + 7.5, clap(), .25 if dep + i * 15 >= chay else .08); put(dep + i * 15, sub((38, 38, 41, 36)[i % 4], .4), .36); [put(dep + i * 15 + k * 3.75, hat(), .11, .25) for k in range(4) if dep + i * 15 >= chay]
for i in range((quan - chay) // 8 + 1): put(chay + i * 8.73, step(), .5, (-.4, .4)[i % 2])
for i, n in enumerate((62, 65, 69, 74, 69, 65)): put(chay + i * 15, mar(n), .3); put(chay + i * 15 + 7.5, mar(n + 12), .16)
[put(k, buzz(), .16) for k in (35, T['lai'] + 27, T['lai'] + 49)]; [put(k, blip(81), .28) for k in (1, 37, T['lai'] + 1, T['lai'] + 29, T['lai'] + 51)]
put(T['tin'], swish(), .4); put(T['tin'] + 5, swish(.25), .3)
for i in range(4): put(T['tin'] + 16 + i * 9, swish(.18), .25); put(T['tin'] + 20 + i * 9, blip(79 - 3 * i), .24)
put(T['tin'] + 72, slap(), .6); [put(T['guong'] + k * 10, noise(.13, 1800, 4200) * np.sin(np.pi * t(.13) / .13), .16, (-.3, .3)[k % 2]) for k in range(4)]; put(T['guong'] + 6, boing(), .2)
put(angry, slap(), .9); put(angry + 2, growl(1.3), .32); put(dep - 3, swish(), .4); put(dep + 4, blip(72), .25); put(dep + 30, slap(), .6); put(dep + 33, boing(), .3); put(dep + 35, swish(.35), .5)
put(chay - 3, swish(.35), .5); put(quan - 3, swish(.3), .4); put(quan + 1, coin(88), .3); put(quan + 5, coin(84), .3); put(quan + 26, swish(.25), .5); put(quan + 34, slap(), .7); put(quan + 36, boing(), .35)
[put(quan + 40 + k * 5, blip(86 + (k % 2) * 3), .07) for k in range(9)]; put(T['sep'] - 4, swish(.4), .5); put(T['sep'], growl(1.2), .22); put(T['sep'] + 36, swish(.3), .7); put(T['sep'] + 43, slap(), .95); put(T['sep'] + 45, lp(kick(), 900), .7)
put(T['tien'], swish(), .35); put(T['tien'] + 12, noise(.2, 1500, 4000) * np.sin(np.pi * t(.2) / .2), .3); [put(T['tien'] + 24 + i * 14, blip(76 + 5 * i), .28) for i in (0, 1)]; put(T['tien'] + 60, clap(), .3); [put(T['tien'] + 64 + k * 3, coin(78 + 2 * k), .16, (-.3, .3)[k % 2]) for k in range(8)]
put(T['lai'] + 62, swish(.3), .35)
m = np.tanh(m * 1.15); m *= .84 / abs(m).max(); e = int(.02 * SR); m[-e:] *= np.linspace(1, 0, e)[:, None]; os.makedirs(HERE + '/tmp', exist_ok=True)
w = wave.open(HERE + '/tmp/am.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype('<i2').tobytes()); w.close()

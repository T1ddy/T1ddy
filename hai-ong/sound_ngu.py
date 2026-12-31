"""Tiếng động cho ngu.py (vo ve, im lặng, bốp, kèn xịt). python3 sound_ngu.py"""
import wave, os
import numpy as np
from ngu import TOTAL, HERE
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
def vove(s, a, b): x = t(s); u = x / s; f = 560 + 70 * np.sin(2 * np.pi * 3.1 * x) + 90 * u; ph = 2 * np.pi * np.cumsum(f) / SR; return lp(sum(np.sin(k * ph) / k for k in (1, 2, 3, 4)), 4500) * (a + (b - a) * u) * (.8 + .2 * np.sin(2 * np.pi * 27 * x)) * np.minimum(1, x * 40) * np.minimum(1, (s - x) * 40)
def ken(n, s, tut=0.): x = t(s); ph = 2 * np.pi * np.cumsum(hz(n) * 2 ** (-tut * (x / s) ** 2 / 12) * (1 + .012 * np.sin(2 * np.pi * 6 * x))) / SR; return lp(np.tanh(2.2 * np.sin(ph) + 1.1 * np.sin(2 * ph)), 1900) * np.minimum(1, x * 30) * np.minimum(1, (s - x) * 14)
put(0, vove(.5, .4, 1.), .34, .5)                                # rồi im, chỉ còn tiếng nuốt với tiếng dãi
put(27, lp(kick(), 700), .5); put(36, blip(48), .35); put(41, blip(43), .3)
put(45, slap(), 1.); put(45, lp(kick(), 900), .9); put(46, noise(.09, 1500, 7000) * np.exp(-t(.09) * 40), .8)
put(52, coin(96), .1); put(57, coin(91), .06); put(64, ken(55, .24), .3); put(72, ken(50, .55, 3), .34); put(75, blip(81), .22)
m = np.tanh(m * 1.15); m *= .84 / abs(m).max(); e = int(.02 * SR); m[-e:] *= np.linspace(1, 0, e)[:, None]; os.makedirs(HERE + '/tmp', exist_ok=True)
w = wave.open(HERE + '/tmp/am.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype('<i2').tobytes()); w.close()

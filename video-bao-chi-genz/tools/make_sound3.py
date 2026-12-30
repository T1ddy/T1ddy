"""Soundtrack for the 'Luong' video (120 bpm, 15 frames a beat). Run from the project folder."""
import json, wave
import numpy as np
T = json.load(open('src/luong.json')); h = json.load(open('src/hook2.json')); rng = np.random.default_rng(7)
SR = 48000; N = int(T['total'] / 30 * SR); m = np.zeros((N, 2)); t = lambda s: np.arange(int(s * SR)) / SR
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
roots = [45, 41, 48, 43]
for b in range(T['total'] // 15):
    f = b * 15; full = T['a'] <= f < T['loop']
    if not full and h['strike'] - 4 < f < h['wrong']: continue
    r = roots[(b // 4) % 4] if full else 45; put(f, kick(), .6); put(f + 7.5, hat(), .15, .3); put(f, bass(r), .3)
    if full:
        put(f + 11.25, bass(r + 12), .18); put(f + 3.75, hat(), .06, -.3)
        if b % 2: put(f, clap(), .24)
        else: [put(f + 7.5, key(r + 12 + k), .07, p) for k, p in ((0, -.4), (3 if r == 45 else 4, 0), (7, .4))]
for i, p in enumerate(h['pops']): i in T['quiet'] or put(p, blip(70 + i), .2 + .012 * i, (-.5, .5)[i % 2])
put(h['strike'] - 7, swish(), .4)
for k in (0, 5, 9): put(h['strike'] + k, noise(.12, 1500, 4200) * np.sin(np.pi * t(.12) / .12) ** .5, .4)
put(h['wrong'] - 5, swish(.2), .4); put(h['wrong'], slap(), 1.0); put(h['flip'] - 4, swish(.2), .4); put(h['flip'], clap(), .4); put(h['flip'] + 3, blip(81), .28)
for k in 'abcde': put(T[k] - 8, swish(.3), .45); put(T[k], slap(), .7)
put(T['tear'] - 3, noise(.32, 1200, 9000) * np.exp(-t(.32) * 7), .45)
for k in range(12): put(T['roll'] + k * 3, blip(74 + k), .1)
put(T['roll'] + 38, coin(88), .3); put(T['roll'] + 41, coin(93), .3)
for s, n in zip(T['stacks'], (11, 10, 9, 8)):
    for k in range(n): put(s + k * 1.4 + 6, coin(80 + k), .1, (-.3, .3)[k % 2])
[put(T['line'] - 12 + k * 3, blip(86 - k), .09) for k in range(10)]; put(T['line'], swish(.3), .35); put(T['line'] + 8, clap(), .3)
put(T['c'] + 14, kick(), .5); put(T['hop'] - 1, blip(72), .3); put(T['hop'] + 13, kick(), .7)
put(T['sign'], noise(.8, 1500, 4000) * (.5 + .5 * np.sin(2 * np.pi * 7 * t(.8))), .2)
for k in (T['hop'] + 24, T['sign'] + 34): put(k, blip(81), .28); put(k + 3, blip(88), .24)
put(T['alo'], slap(), .7); [put(T['alo'] + 4 + k * 3, blip(84 + 3 * k), .25) for k in range(3)]
put(T['loop'], swish(.4), .4); put(T['loop'] + 11, slap(), .5)
m = np.tanh(m * 1.15); m *= .84 / abs(m).max(); e = int(.02 * SR); m[-e:] *= np.linspace(1, 0, e)[:, None]
w = wave.open('public/sound3.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype('<i2').tobytes()); w.close()

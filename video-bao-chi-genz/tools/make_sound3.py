"""Soundtrack for the 'Luong' video (120 bpm, 15 frames a beat). Run from the project folder: make_sound3.py [lofi|vui]"""
import json, sys, wave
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
def lp(x, c): F = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F / (1 + (q / c) ** 4), len(x))
def ep(n, s=1.9):  # soft electric piano
    x = t(s); w = 2 * np.pi * hz(n) * x; return np.sin(w + 1.1 * np.exp(-x * 5) * np.sin(w) + .25 * np.exp(-x * 14) * np.sin(7 * w)) * np.exp(-x * 1.7) * np.minimum(1, x * 120) * (1 + .13 * np.sin(2 * np.pi * 4.2 * x)) * np.minimum(1, (s - x) * 12)
def sub(n, s=.85): x = t(s); w = 2 * np.pi * hz(n) * x; return np.tanh(1.5 * np.sin(w) + .25 * np.sin(2 * w)) * np.exp(-x * 2.2) * np.minimum(1, x * 90) * np.minimum(1, (s - x) * 25)
def rim(): x = t(.2); return noise(.2, 500, 3800) * np.exp(-x * 24) + .5 * np.sin(2 * np.pi * 190 * x) * np.exp(-x * 30)
def mar(n): x = t(.5); w = 2 * np.pi * hz(n) * x; return (np.sin(w) * np.exp(-x * 9) + .35 * np.sin(3.93 * w) * np.exp(-x * 30) + .1 * np.sin(9.2 * w) * np.exp(-x * 70)) * np.minimum(1, x * 900)
def whis(n, s): x = t(s); return np.sin(2 * np.pi * hz(n) * x + .9 * np.sin(2 * np.pi * 5.4 * x) * np.minimum(1, x * 4)) * np.minimum(1, x * 25) * np.minimum(1, (s - x) * 18)
def snap(): x = t(.1); return noise(.1, 1700, 4200) * np.exp(-x * 60)
STYLE = sys.argv[1] if len(sys.argv) > 1 else 'lofi'; hush = (h['strike'] - 4, h['wrong'])
def lofi():
    ch = [(41, 57, 60, 64, 67), (40, 55, 59, 62, 67), (38, 57, 60, 65, 69), (43, 53, 59, 62, 69)]; mel = {0: (76, 79), 2: (74, 72), 3: (72, 69), 5: (79, 76), 6: (81, 79), 7: (74, 71)}
    for bar in range(T['total'] // 60 + 1):
        f = bar * 60; c = ch[bar % 4]; full = T['a'] - 1 <= f < T['loop']
        ev = [(0, ep(n), .1, -.35 + .23 * k) for k, n in enumerate(c[1:])] + [(33, ep(n, .9), .055, .3 - .2 * k) for k, n in enumerate(c[1:4])] + [(0, sub(c[0]), .34, 0), (37, sub(c[0], .5), .24, 0), (0, kick(), .62, 0), (37.5, kick(), .45, 0), (30, rim(), .3, 0)]
        ev += [(k * 7.5 + (1.6 if k % 2 else 0), lp(hat(), 9000), (.13, .07)[k % 2], .25) for k in range(8)]
        if full: ev += [(15 * a, ep(n, 1.1), .1, .2) for a, n in zip((1, 2.61), mel.get(bar % 8, ()))]
        for a, x, v, p in ev:
            if not hush[0] <= f + a < hush[1]: put(f + a, x, v, p)
    cr = np.zeros(N); k = rng.integers(0, N, 420); cr[k] = rng.uniform(-1, 1, 420); cr = lp(cr, 6500) * .5 + rng.normal(0, .0016, N); m[:] = np.stack([lp(m[:, 0], 7500), lp(m[:, 1], 7500)], 1) + cr[:, None]
def vui():
    ch = [(48, 60, 64, 67), (45, 57, 60, 64), (41, 57, 60, 65), (43, 59, 62, 67)]; pat = (1, 3, 2, 3, 1, 3, 2, 1); tune = [(0, 84, .4), (15, 83, .2), (22.5, 79, .55), (60, 81, .4), (75, 79, .2), (82.5, 76, .55), (120, 77, .22), (127.5, 79, .22), (135, 81, .45), (180, 79, .22), (187.5, 81, .22), (195, 83, .7)]
    for bar in range(T['total'] // 60 + 1):
        f = bar * 60; c = ch[bar % 4]; ev = []
        for b in range(4): ev += [(b * 15, kick(), .5, 0), (b * 15, bass(c[0]), .3, 0), (b * 15 + 7.5, bass(c[0] + 12), .2, 0), (b * 15 + 7.5, hat(), .12, .3)] + ([(b * 15, snap(), .5, -.1), (b * 15, clap(), .12, 0)] if b % 2 else [])
        ev += [(k * 7.5, mar(c[q] + 12), .2, (-.3, .3)[k % 2]) for k, q in enumerate(pat)]
        for a, x, v, p in ev:
            if not hush[0] <= f + a < hush[1]: put(f + a, x, v, p)
    for s0 in (T['b'] + 15, T['c'], T['e'] - 0):
        for a, n, d in tune:
            if s0 + a < T['loop']: put(s0 + a, whis(n, d), .07, .15)
{'lofi': lofi, 'vui': vui}[STYLE](); hit, slam = {'lofi': (.42, .62), 'vui': (.65, .8)}[STYLE]
for i, p in enumerate(h['pops']): i in T['quiet'] or put(p, blip(70 + i), .2 + .012 * i, (-.5, .5)[i % 2])
put(h['strike'] - 7, swish(), .4)
for k in (0, 5, 9): put(h['strike'] + k, noise(.12, 1500, 4200) * np.sin(np.pi * t(.12) / .12) ** .5, .4)
put(h['wrong'] - 5, swish(.2), .4); put(h['wrong'], slap(), slam); put(h['flip'] - 4, swish(.2), .4); put(h['flip'], clap(), .4); put(h['flip'] + 3, blip(81), .28)
[put(T['m'] - 13 + k * 7, swish(.24), .42) for k in range(3)]; put(T['m'] + 8, lp(kick(), 1500), .45)
[put(T[k] + 9, blip(66), .07) for k in 'ac']
for k in 'abcdenr': put(T[k] - 8, swish(.3), .45); put(T[k], slap(), hit)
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
for t0 in (T['m'] + 10, T['m'] + 18): [put(t0 + k * 2, noise(.04, 1800, 5000) * np.exp(-t(.04) * 60), .13, (-.3, .3)[t0 > T['m'] + 10]) for k in range(13)]
put(T['m'] + 38, coin(84), .14); put(T['m'] + 46, coin(91), .2); put(T['miss'], slap(), hit)
[put(T['twenty'] + k * 2.6, coin(76 + k), .09) for k in range(10)]; put(T['twenty'] + 26, slap(), hit * .8)
put(T['miss'] + 6, swish(.25), .5); put(T['miss'] + 14, rim(), .4); put(T['twenty'] - 5, swish(.2), .3)
[put(T['line'] - 14 + k * 9, blip(79 - 2 * k), .17) for k in range(3)]
[put(T['hop'] + 6 + k * 5, lp(kick(), 900), .22) for k in range(7)]
[put(k, noise(.09, 1500, 4800) * np.exp(-t(.09) * 30), .3) for k in T['ticks']]
# ca đêm: đồng hồ tích tắc, rồi +30%; trả bù: ngăn kéo bật ra, tiền bay về
[put(T['n'] + 14 + k * 7.5, lp(rim(), 2600), (.2, .13)[k % 2], (-.2, .2)[k % 2]) for k in range(9)]; put(T['plus'], swish(.3), .35); put(T['plus'] + 22, coin(88), .28); put(T['plus'] + 25, coin(95), .26)
put(T['till'], coin(84), .3); put(T['till'] + 3, coin(91), .3); put(T['till'] + 1, clap(), .3); [put(T['till'] + 10 + k * 4, coin(76 + k), .08, (-.4, .4)[k % 2]) for k in range(9)]
[put(k, blip(74 + 3 * i), .2) for i, k in enumerate(T['keep'])]
put(h['strike'] - 10, blip(69), .25); put(h['strike'] + 21, lp(kick(), 1500), .4)
m = np.tanh(m * 1.15); m *= .84 / abs(m).max(); e = int(.02 * SR); m[-e:] *= np.linspace(1, 0, e)[:, None]
w = wave.open('public/sound3.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype('<i2').tobytes()); w.close()

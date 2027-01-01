"""Nhạc nền tự viết + tiếng động khớp hình. python3 music.py videos/01-..."""
import json, sys, wave
from multiprocessing import Pool
from pathlib import Path
import numpy as np
import stage
SR = 48000; rng = np.random.default_rng(7); BEAT = 60 / 88
t = lambda s: np.arange(int(s * SR)) / SR
hz = lambda n: 440 * 2 ** ((n - 69) / 12)
def noise(s, lo, hi): n = int(s * SR); F = np.fft.rfft(rng.normal(size=n)); q = np.fft.rfftfreq(n, 1 / SR); F[(q < lo) | (q > hi)] = 0; x = np.fft.irfft(F, n); return x / abs(x).max()
def kick(): x = t(.26); return np.sin(2 * np.pi * (50 * x + 8 * (1 - np.exp(-x * 34)))) * np.exp(-x * 14)
def hat(): return noise(.05, 6500, 13000) * np.exp(-t(.05) * 85)
def rim(): x = t(.18); return (noise(.18, 500, 3600) + .5 * np.sin(2 * np.pi * 190 * x)) * np.exp(-x * 26) * .7
def bass(n, s=.5): x = t(s); w = 2 * np.pi * hz(n) * x; return np.tanh(1.4 * np.sin(w) + .3 * np.sin(2 * w)) * np.exp(-x * 3.4) * np.minimum(1, x * 90) * np.minimum(1, (s - x) * 30)
def piano(n, s=1.6): x = t(s); w = 2 * np.pi * hz(n) * x; return np.sin(w + 1. * np.exp(-x * 6) * np.sin(w)) * np.exp(-x * 2.1) * np.minimum(1, x * 140) * np.minimum(1, (s - x) * 12)
def pluck(n): x = t(.45); w = 2 * np.pi * hz(n) * x; return (np.sin(w) * np.exp(-x * 9) + .3 * np.sin(3.93 * w) * np.exp(-x * 30)) * np.minimum(1, x * 800)
def tok(): x = t(.09); return np.sin(2 * np.pi * (420 * x + 900 * x * x)) * np.exp(-x * 42)                   # nhãn bật ra
def whoosh(s=.32): return noise(s, 400, 5200) * np.sin(np.pi * t(s) / s) ** 2
def coin(n=88): x = t(.22); return (np.sin(2 * np.pi * hz(n) * x) + .5 * np.sin(2 * np.pi * hz(n) * 2.76 * x)) * np.exp(-x * 22)
def slap(): x = t(.26); return kick() + noise(.26, 200, 3000) * np.exp(-x * 40) * .6

def hits(job):                                          # hỏi chính cảnh vẽ xem lúc nào nhãn bật, lúc nào tay chụp tiền
    folder, line = job; m = stage.scenes(folder); a, g = set(), set(); pop, take = m.pop, m.take
    m.pop = lambda t, x, s=.32: (a.add(round(x, 2)), pop(t, x, s))[1]; m.take = lambda f, who, c, n0, n1, s0, s1, x, *k, **q: (g.add(x), take(f, who, c, n0, n1, s0, s1, x, *k, **q))[1]
    try: [m.draw(line, m.DAI[line] * q, (192, 108)) for q in (.45, .98)]
    finally: m.pop, m.take = pop, take
    out = []; [out.append(x) for x in sorted(a) if x >= .05 and x < m.DAI[line] and (not out or x - out[-1] > .3)]; return out, sorted(g)

CHORDS = {'A': [(38, 57, 60, 65, 69), (43, 59, 62, 65, 69), (36, 55, 59, 64, 67), (33, 55, 60, 64, 67)], 'B': [(41, 57, 60, 64, 67), (40, 55, 59, 62, 67), (38, 53, 57, 60, 65), (43, 53, 59, 62, 65)], 'C': [(33, 55, 60, 64, 67), (41, 57, 60, 64, 69), (38, 53, 57, 60, 65), (40, 56, 59, 62, 67)]}
TUNE = {'A': (74, 72, 69, None, 67, 69, 72, None), 'B': (76, None, 74, 72, None, 71, 67, None), 'C': (72, None, 69, None, 67, 64, None, 69)}
KIND = dict(o='A', r='B', m='A', t='B', c='C', b='A', k='B', h='C', x='C', w='A', v='B', z='C', l='B', p='A', q='B', e='A')
def track(folder, still=('w3', 'z6', 'h1')):                     # still: câu nhạc lặng đi cho lời đọc
    folder = Path(folder); T = json.loads((folder / 'timing.json').read_text()); N = int((T[-1]['end'] + 2) * SR); mu, fx = np.zeros((N, 2)), np.zeros((N, 2))
    def put(z, at, s, v, pan=0.): i = max(0, int(at * SR)); s = s[:max(0, N - i)] * v; z[i:i + len(s), 0] += s * (1 - max(0, pan)); z[i:i + len(s), 1] += s * (1 + min(0, pan))
    B = [(kick(), hat(), rim())] + [None]; K, H, R = B[0]; bar = 0; at = 0.
    while at < T[-1]['end']:
        kd = KIND[next(x for x in reversed(T) if x['start'] <= at + .1 or x is T[0])['id'][0]]; c = CHORDS[kd][bar % 4]; thin = bar % 8 == 7
        for i, n in enumerate(c[1:]): put(mu, at + i * .012, piano(n), .1, -.35 + .22 * i); thin or put(mu, at + BEAT * 2.62, piano(n, .8), .06, .3 - .2 * i)
        put(mu, at, bass(c[0] + (12 if c[0] < 36 else 0)), .3); put(mu, at + BEAT * 2.5, bass(c[0] + 7 + (12 if c[0] < 36 else 0), .35), .2)
        if not thin: put(mu, at, K, .5); put(mu, at + BEAT * 2.5, K, .34); [put(mu, at + BEAT * i, R, .2) for i in (1, 3)]; [put(mu, at + BEAT * (i / 2 + (.1 if i % 2 else 0)), H, .1 if i % 2 else .06, .2) for i in range(8)]
        if bar % 4 in ((1, 2) if kd != 'C' else (3,)): [n and put(mu, at + BEAT * (i / 2 + (.1 if i % 2 else 0)), pluck(n), .1, .25) for i, n in enumerate(TUNE[kd])]
        at += BEAT * 4; bar += 1
    g = np.ones(N)
    with Pool(4) as p: H4 = p.map(hits, [(str(folder), x['id']) for x in T], 2)
    for x, (pops, grab) in zip(T, H4):
        a, b = int(x['start'] * SR), int(x['end'] * SR)
        if x['id'] in still: g[a:b] = .12
        [put(fx, x['start'] + p, tok(), .3, (-.2, .2)[i % 2]) for i, p in enumerate(pops)]
        for p in grab: put(fx, x['start'] + p - .3, whoosh(), .3, .4); put(fx, x['start'] + p + .08, slap(), .34); [put(fx, x['start'] + p + .16 + i * .07, coin(86 + 2 * i), .07, .2) for i in range(3)]
    w = np.ones(SR // 5) / (SR // 5); mu *= np.convolve(g, w, 'same')[:, None]; f = int(2 * SR); mu[-f:] *= np.linspace(1, 0, f)[:, None]
    z = np.tanh(mu * .3 + fx * .5) * .5; out = folder / 'tmp' / 'music.wav'; out.parent.mkdir(exist_ok=True)
    with wave.open(str(out), 'wb') as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((z.clip(-1, 1) * 32767).astype('<i2').tobytes())
    return out
if __name__ == '__main__': print(track(sys.argv[1]))

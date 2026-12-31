"""Bộ nhạc cụ và tiếng động tổng hợp dùng chung cho am.py và am2.py."""
import wave
import numpy as np
FPS = 24; SR = 48000; rng = np.random.default_rng(3); t = lambda s: np.arange(int(s * SR)) / SR; hz = lambda n: 440 * 2 ** ((n - 69) / 12)
def start(end):
    global N, m, wet
    N = int(end / FPS * SR); m = np.zeros((N, 2)); wet = np.zeros((N, 2))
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
def finish(out):
    global m
    ir = np.random.default_rng(1).normal(size=(int(1.1 * SR), 2)) * np.exp(-t(1.1) * 5.5)[:, None]; n = N + len(ir); w = np.fft.irfft(np.fft.rfft(wet, n, axis=0) * np.fft.rfft(ir, n, axis=0), n, axis=0)[:N]; m += w * .035
    m += noise(N / SR, 900, 7000)[:, None] * .006; m[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]
    m = np.tanh(m * 1.3 / np.percentile(abs(m), 99.9) * .75); o = wave.open(out, 'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((m * 32000).astype('<i2').tobytes()); o.close()

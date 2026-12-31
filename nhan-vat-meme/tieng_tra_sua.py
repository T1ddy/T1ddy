"""Tiếng cho tra_sua.py: lofi, bước chân, hút rột rột, tiếng gào. Tự tổng hợp hết."""
import wave
import numpy as np
SR = 48000
def tieng(ra, MOC):
    TOTAL = MOC[-1]; n = TOTAL * SR // 30; r = np.random.default_rng(5); T = lambda s: np.arange(int(s * SR)) / SR; mix = np.zeros((n, 2)); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    def put(F, y, v, pan=0.): i = int(F * SR / 30); y = y[:max(0, n - i)] * v; mix[i:i + len(y)] += np.stack([y * (1 - max(0, pan)), y * (1 + min(0, pan))], 1)
    def on(s, lo, hi): k = int(s * SR); F = np.fft.rfft(r.normal(size=k)); q = np.fft.rfftfreq(k, 1 / SR); F[(q < lo) | (q > hi)] = 0; y = np.fft.irfft(F, k); return y / abs(y).max()
    def ep(m, s): t = T(s); w = 2 * np.pi * hz(m) * t; return np.sin(w + 1.1 * np.exp(-t * 5) * np.sin(w)) * np.exp(-t * 1.9) * np.minimum(1, t * 120) * np.minimum(1, (s - t) * 14)
    def rot(s): t = T(s); return on(s, 250, 1600) * (.35 + .65 * (np.sin(2 * np.pi * (19 + 7 * np.sin(9 * t)) * t) > 0)) * np.minimum(1, t * 30) * np.minimum(1, (s - t) * 20)      # hút rột rột
    kick = lambda: np.sin(2 * np.pi * (48 * T(.26) + 9 * (1 - np.exp(-T(.26) * 34)))) * np.exp(-T(.26) * 13); snare = lambda: on(.16, 700, 4200) * np.exp(-T(.16) * 26); bell = lambda m: np.sin(2 * np.pi * hz(m) * T(.4)) * np.exp(-T(.4) * 10); bup = lambda f: np.sin(2 * np.pi * (f * T(.12) + 3200 * T(.12) ** 2)) * np.exp(-T(.12) * 24)
    M = MOC; khoa = lambda m: bell(m)[:int(.13 * SR)] * np.linspace(1, 0, int(.13 * SR)); buoc = lambda: on(.07, 200, 1500) * np.exp(-T(.07) * 60)
    for i, ch in enumerate(((65, 69, 72, 76), (64, 67, 71, 74), (62, 65, 69, 72), (60, 64, 67, 71), (58, 62, 65, 69), (57, 60, 64, 67), (55, 58, 62, 65))):      # lofi, tắt lúc mèo gào
        for m in ch: put(i * 40, ep(m, 1.3), .085, .2 * (m % 3 - 1))
        put(i * 40, ep(ch[0] - 24, 1.2), .22); put(i * 40, kick(), .45); put(i * 40 + 20, snare(), .16); put(i * 40 + 30, kick(), .25)
    mix[int((M[9] - 6) * SR / 30):] = 0
    for F in (*range(0, M[1], 12), M[1] + 2, M[1] + 14): put(F, buoc(), .3); put(F, bup(150), .22)                                   # bước chân
    put(M[2] + 18, kick(), .5); put(M[2] + 18, on(.12, 300, 1200) * np.exp(-T(.12) * 30), .3); put(M[2] + 21, rot(.35), .11, -.2)          # ngồi phịch
    put(M[2] + 27, on(.3, 500, 3000) * np.sin(np.pi * T(.3) / .3) ** 2, .1, .3)
    for i, h in enumerate((5, 16, 26)): put(M[3] + h - 3, rot(.2), .14, .4); put(M[3] + h + 2, bup(300 + 90 * i), .4, .3)
    put(M[4], bell(64), .14); put(M[4] + 3, bell(63), .14); put(M[5] + 2, on(.5, 300, 2600) * np.sin(np.pi * T(.5) / .5) ** 2, .12, .2); [put(M[5] + 17 + 3 * i, bup(420), .2, .4) for i in range(3)]
    for F, m in ((6, 72), (21, 72)): put(M[6] + F, khoa(m), .14, .3)
    t = T(.18); put(M[6] + 11, np.sin(2 * np.pi * (1500 * t - 2600 * t * t)) * np.minimum(1, (.18 - t) * 30), .13, .3); put(M[6] + 18, on(.06, 600, 3000) * np.exp(-T(.06) * 60), .4, .3); put(M[6] + 18, kick(), .5)      # ria mép dính
    t = T(.4); put(M[7] + 5, np.sin(2 * np.pi * (220 * t + 260 * t * t)) * np.sin(np.pi * t / .4), .14, -.2)                         # đứng lên
    for F in (0, 6, 12, 18): put(M[8] + F, buoc(), .24); put(M[8] + F, bup(190), .16)
    put(M[8] + 24, khoa(79), .13)
    s = .8; t = T(s); f = 560 + 260 * np.minimum(1, t / .14) - 330 * np.clip((t - .5) / .48, 0, 1) + 22 * np.sin(2 * np.pi * 7 * t) + 9 * np.cumsum(r.normal(size=len(t))) / 60; p = 2 * np.pi * np.cumsum(f) / SR; y = sum(np.sin(k * p) * (np.exp(-((k * f - 1150) / 420) ** 2) + .6 * np.exp(-((k * f - 2700) / 600) ** 2) + .25 / k) for k in range(1, 9)); put(M[9], np.tanh(1.6 * y) * np.minimum(1, t * 40) * np.minimum(1, (s - t) * 7), .3, -.15); put(M[9], kick(), .7)      # tiếng gào
    mix += (on(TOTAL / 30, 60, 500)[:n] * .012)[:, None]; y = (np.tanh(mix * 1.3) * .8 * 32767).astype('<i2')
    with wave.open(ra, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())

"""Nhạc cho look.py: 96 nhịp/phút, mỗi nhịp đúng 15 khung hình. Không giọng nói. python3 am_look.py -> tmp/am.wav"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../meo-bat-luc')
from tieng import *
import tieng
B = 15; NB = 44; END = NB * B; tieng.start(END); os.makedirs(HERE + '/tmp', exist_ok=True); at = lambda b: b * B
def pad(ns, s): x = t(s); return sum(np.sin(2 * np.pi * hz(n) * x + .6 * np.sin(2 * np.pi * hz(n) * 1.004 * x)) + .35 * np.sin(4 * np.pi * hz(n) * .998 * x) for n in ns) / len(ns) * np.minimum(1, x * 2.5) * np.minimum(1, (s - x) * 4) * (1 + .15 * np.sin(2 * np.pi * .4 * x))
def snap(): x = t(.16); return noise(.16, 1100, 6500) * np.exp(-x * 42) + .5 * noise(.16, 1800, 3000) * np.exp(-abs(x - .011) * 420)
def pluck(n, s=.5): x = t(s); w = 2 * np.pi * hz(n) * x; return (np.sin(w + 1.6 * np.exp(-x * 14) * np.sin(2 * w))) * np.exp(-x * 7) * np.minimum(1, x * 400)
def bass(n, s): x = t(s); w = 2 * np.pi * hz(n) * x; return np.tanh(1.8 * np.sin(w) + .5 * np.sin(2 * w)) * np.exp(-x * 2.2) * np.minimum(1, x * 120) * np.minimum(1, (s - x) * 30)
def ramp(s, up=1): x = t(s); f = np.linspace(240, 2100, len(x)) if up else np.linspace(2100, 160, len(x)); z = noise(s, 200, 7000); return (z * .6 + .4 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * ((x / s) ** 2.2 if up else (1 - x / s) ** 1.8) * np.minimum(1, (s - x) * 60) * np.minimum(1, x * 200)
def shutter(): x = t(.12); return noise(.12, 2200, 9000) * (np.exp(-x * 90) + .7 * np.exp(-abs(x - .055) * 150) * (x > .05))
def boom(): x = t(.9); return np.sin(2 * np.pi * (40 * x + 7 * (1 - np.exp(-x * 22)))) * np.exp(-x * 4.4)
SLOW = [(8 + 2.9, 8 + 5.3), (28 + 2.9, 28 + 5.3)]; quiet = lambda b: any(a <= b < c for a, c in SLOW)                # đoạn quay chậm: rút hết trống
CH = ((45, (57, 60, 64, 71)), (41, (57, 60, 65, 67)), (38, (57, 62, 65, 69)), (40, (56, 59, 64, 67)))
for bar in range(11):
    r_, c = CH[bar % 4]; b0 = bar * 4; put(at(b0), pad(c, 2.6), .085, -.15, .5)
    for i, v in ((0, .55), (1.5, .32), (2.5, .5)): b = b0 + i; b < 40.5 and not quiet(b) and put(at(b), kick(), v)
    for i in (1, 3): b0 + i < 40.5 and not quiet(b0 + i) and put(at(b0 + i), snap(), .24, .05, .3)
    for i in range(16):
        b = b0 + i / 4
        if b >= 2 and b < 40 and not quiet(b): put(at(b) + (1. if i % 2 else 0), hat(), (.075, .025, .05, .03)[i % 4], .25)
    for i, n, s in ((0, r_ - 12, .75), (1.5, r_ - 12, .3), (2.5, r_ - 5, .3), (3.25, r_, .25)): b0 + i < 40.5 and not quiet(b0 + i) and put(at(b0 + i), bass(n, s), .27)
    if bar >= 1 and bar < 10: [quiet(b0 + i) or put(at(b0 + i), pluck(c[j] + 12), .085, (-.4, .4)[j % 2], .6) for i, j in ((.5, 0), (1.25, 2), (2, 3), (3.5, 1))]
# nhát cắt nào cũng có tiếng màn trập, cảnh mới có tiếng trầm
for b in (2, 4, 5, 6, 7, 8, 16, 18, 20, 21, 22, 23, 24, 26, 28, 36, 36.5, 37, 37.5, 38): put(at(b), shutter(), .15, 0, .25)
for b in (0, 8, 28, 38): put(at(b), boom(), .38, 0, .3)
# speed ramp: hút vào, khựng, bung ra
for s in (8, 28):
    put(at(s) + 27, ramp(.72), .24, .5, .2); put(at(s) + 45, boom(), .5, 0, .4); x = t(1.4); put(at(s) + 46, np.sin(2 * np.pi * np.cumsum(np.linspace(210, 120, len(x))) / SR) * np.exp(-x * 1.4) * np.minimum(1, x * 6), .07, 0, .7)
    for q in (50, 57, 65, 72): put(at(s) + q, kick(), .3)
    put(at(s) + 76, ramp(.9, 0), .24, -.5, .2)
put(0, ramp(.55), .16); put(at(36) + 4, ramp(.75), .2)
put(at(8) + 62, clink(), .10, -.2, .5); put(at(28) + 64, clink(), .13, -.2, .5)
for q in range(6): put(at(28) + 3 + q * 4, rim(), .05 + .008 * q)
for i, b in enumerate((21, 22, 23)): put(at(b), pluck(64 + 3 * i, .7), .16, (-.5, .5, 0)[i], .7)
put(at(26), clink(), .12, -.5, .4); put(at(26) + 8, wood(52), .3)
x = t(1.2); put(at(42) - 1, noise(1.2, 250, 2300) * np.minimum(1, x * 7) * np.exp(-x * 2.6), .15, -.2, .5)
put(at(40), pluck(69, 1.), .16, 0, .8); put(at(42), pluck(64, 1.4), .14, 0, .8)
tieng.finish(HERE + '/tmp/am.wav')

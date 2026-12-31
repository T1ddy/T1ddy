"""Nhạc và tiếng động cho clip.py, không giọng nói. python3 am_clip.py -> tmp/am.wav"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../meo-bat-luc')
from tieng import *
import tieng
from clip import S, END, STEP, FEED, BILL
tieng.start(END); os.makedirs(HERE + '/tmp', exist_ok=True)
def boing(n=57, s=.5, up=9): x = t(s); return np.sin(2 * np.pi * np.cumsum(hz(n + up * np.exp(-x * 6) * np.sin(2 * np.pi * 11 * x) + up * x / s * .5)) / SR) * np.exp(-x * 6)
def wah(n, s, dn=1.): x = t(s); q = 2 * np.pi * np.cumsum(hz(n - dn * x / s + .25 * np.sin(2 * np.pi * 6 * x) * np.minimum(1, x * 3))) / SR; b = .5 + .5 * np.sin(2 * np.pi * 3.2 * x - 1.2); return sum(np.sin(k * q) / k ** (2.2 - 1.2 * b) for k in range(1, 9)) * np.minimum(1, x * 25) * np.minimum(1, (s - x) * 9)
def thud(): x = t(.4); return np.sin(2 * np.pi * (58 * x + 5 * (1 - np.exp(-x * 30)))) * np.exp(-x * 11) + .35 * noise(.4, 80, 1400) * np.exp(-x * 26)
def clap(): x = t(.2); return noise(.2, 900, 5200) * (np.exp(-x * 30) + .6 * np.exp(-abs(x - .012) * 260))
def ding(n=88): x = t(.6); return (np.sin(2 * np.pi * hz(n) * x) + .4 * np.sin(2 * np.pi * hz(n) * 2.76 * x) * np.exp(-x * 12)) * np.exp(-x * 7) * np.minimum(1, x * 500)
def blip(a, b, s=.16): x = t(s); return np.sin(2 * np.pi * np.cumsum(hz(a + (b - a) * x / s)) / SR) * np.exp(-x * 9) * np.minimum(1, x * 200) * np.minimum(1, (s - x) * 60)
def poof(): return blip(70, 86, .09)
def mark(s=.26): x = t(s); return noise(s, 1500, 7000) * (.6 + .4 * np.sin(2 * np.pi * 44 * x)) * np.sin(np.pi * x / s)      # bút gạch
def grunt(s): x = t(s); return np.sign(np.sin(2 * np.pi * (70 + 26 * x) * x)) * noise(s, 80, 700) * np.minimum(1, x * 6) * np.minimum(1, (s - x) * 9)
BT = 14.4                                                                      # 100 nhịp/phút ở 24 hình/giây
CH = ((41, 60, 64, 67, 69), (40, 59, 62, 67, 71), (45, 60, 64, 67, 72), (43, 59, 62, 65, 69))
def groove(a, b, drums=1., keys=1., v=1.):
    q = np.ceil(a / BT - 1e-6)
    while q * BT < b - 2:
        f = q * BT; i = int(q) % 4; c = CH[int(q // 4) % 4]
        if i == 0: [put(f + .5 * j, ep(n, 1.3), .10 * keys * v, -.3 + .2 * j, .3) for j, n in enumerate(c[1:])]
        if i == 2 and f + BT * .5 < b: [put(f + BT * .5, ep(n, .6), .07 * keys * v, .3 - .2 * j, .3) for j, n in enumerate(c[1:])]
        put(f, sub(c[0] + (0, 0, 7, 0)[i], .45), .30 * v)
        if i == 3: put(f + BT * .5, sub(c[0] + 12, .25), .22 * v)
        if drums:
            if i in (0, 2): put(f, kick(), .55 * drums)
            if i == 2: put(f - BT * .25, kick(), .3 * drums)
            if i in (1, 3): put(f, clap(), .17 * drums)
            for j in range(2): put(f + j * BT / 2 + (1 if j else 0), hat(), .055 * drums, .2)
        q += 1
groove(0, S['dem'] - 6)
for f, n in ((7, 76), (14, 79), (22, 81), (36, 79), (43, 76), (50, 74), (65, 76)): put(f, mar(n), .15, .2, .5)
groove(S['dem'], S['guong'] - 3, 0, .8, .6)
groove(S['clean'], S['ket'] - 4, .95)
for f, n in ((522, 76), (529, 79), (536, 81), (543, 83)): put(f, mar(n), .14, .2, .5)
# mở đầu: dolly in + pháo hoa xa
put(4, swish(3., 200, 1800), .10); put(76, thud(), .35)
for f in (2, 20, 40, 62):
    x = t(1.2); F_ = np.fft.rfft(noise(1.2, 40, 420) * np.exp(-x * 5)); put(f, np.fft.irfft(F_, len(x)), .28, -.5, .6); x = t(.8); put(f + 4, noise(.8, 2500, 8000) * (rng.random(len(x)) < .012) * np.exp(-x * 4), .10, -.5, .4)
# thẻ tiêu đề trượt xuống, nhãn nảy ra, bút gạch
for f in (S['vi'] + 4, S['dem'] + 2, S['nghi'] + 2, S['clean'] + 1, S['ta'] + 1, S['ket'] + 2): put(f, swish(.3, 400, 4500), .15); put(f + 5, wood(55), .3)
for f in (14, 24, S['luong'] + 4, S['luong'] + 10, S['luong'] + 16, S['guong'] + 9, S['hop'] + 4, S['hop'] + 11, S['hop'] + 18, S['hop'] + 25, S['clean'] + 7, S['clean'] + 16, S['ta'] + 8, S['ta'] + 28, S['ket'] + 56): put(f, poof(), .16, 0, .2)
for f in (S['vi'] + 74, S['guong'] + 4, S['hop'] + 50, S['to'] + 44, S['ta'] + 64): put(f, mark(), .20); put(f + 5, thud(), .3)
# ví: ting một cái rồi tụt
for i, (g, _, v) in enumerate(BILL):
    f = S['vi'] + g
    if v > 0: put(f, ding(88), .20, 0, .4); put(f + 3, ding(93), .20, 0, .4)
    else: put(f, blip(82 - i * 3, 66 - i * 3, .22), .20); put(f, wood(60 - i * 3), .4)
put(S['luong'] + 3, boing(69, .4, 12), .14)
for a, b, l in ((S['luong'] + 22, S['luong'] + 62, -.7), (S['ta'] + 74, S['ta'] + 94, .5), (S['ta'] + 104, S['ta'] + 136, -.6)): [put(f, step(), .4, l * (f - a) / (b - a), .1) for f in range(a, b, 5)]
# đêm: dế, vuốt màn hình, nhạc từng clip
x = t(7.); put(S['dem'], np.sin(2 * np.pi * 4300 * x) * (np.sin(2 * np.pi * 15 * x) > 0) * (np.sin(2 * np.pi * .9 * x) > .1), .010, .5, .3)
for i in range(len(FEED)):
    f = S['luot'] + i * STEP
    if i: put(f, swish(.16, 900, 6000), .16)
    for j, n in enumerate(((72, 76, 79), (79, 83, 79), (69, 72, 76), (62, 62, 62), (76, 81, 84))[i]): put(f + 3 + j * 3, blip(n, n, .12), .08, .1, .1)
put(S['guong'], wood(72), .4); put(S['guong'] + 1, blip(70, 40, .3), .12); put(S['guong'] + 12, wah(60, .9, 2), .06, 0, .6)
# overthinking: ù dâng lên, tim đập
x = t(4.7); put(S['nghi'], (np.sin(2 * np.pi * 49 * x) + .5 * np.sin(2 * np.pi * (73.4 + 1.2 * x) * x)) * np.minimum(1, x * .7) * np.minimum(1, (4.7 - x) * 5), .16); put(S['nghi'] + 6, whis(76, 1.7, 130), .05, 0, .6); put(S['nghi'], swish(2., 250, 2600), .12)
for f in (6, 10, 20, 24, 33, 37, 45, 48, 55, 58, 64, 67, 73, 76, 82, 85, 90, 93): put(S['nghi'] + f, kick(), .5 if f % 2 else .38)
for i in range(4): put(S['hop'] + i * 7, swish(.22, 500, 6000), .16, -.5 + .33 * i); put(S['hop'] + i * 7 + 4, wood(50 - 3 * i), .5)
# mì: sôi, nuốt nước miếng, húp
x = t(2.7); put(S['to'], noise(2.7, 200, 900) * (.5 + .5 * np.sin(2 * np.pi * 7 * x) * np.sin(2 * np.pi * 3.1 * x)) * np.minimum(1, x * 5), .06); put(S['clean'] + 31, boing(64, .4, 7), .12); put(S['to'] + 20, blip(50, 38, .2), .3)
x = t(.7); put(S['to'] + 47, noise(.7, 700, 3800) * (x / .7) ** 1.5 * (.6 + .4 * np.sin(2 * np.pi * 27 * x)) * np.minimum(1, (.7 - x) * 40), .16)
# gym
put(S['ta'] + 16, grunt(1.7), .16); [put(S['ta'] + 16 + i * 2, rim(), .05 + .004 * i) for i in range(21)]; put(S['ta'] + 61, boing(48, .5, -8), .2)
x = t(1.); put(S['ta'] + 66, noise(1., 250, 2300) * np.minimum(1, x * 7) * np.exp(-x * 2.6), .14); put(S['ta'] + 97, boing(74, .3, 9), .12); put(S['ta'] + 103, clink(), .14); put(S['ta'] + 103, thud(), .4)
# kết: kèn thở dài, đếm mục tiêu rớt
for f, n, s in ((0, 65, .4), (10, 64, .4), (20, 63, .4), (30, 62, 1.5)): put(S['ket'] + 2 + f, wah(n, s, .3 if s < 1 else 1.2), .06, -.1, .7)
for i in range(5): put(S['ket'] + 14 + i * 7, wood(62 - 2 * i), .4, .3)
for f, n in ((66, 41), (78, 45), (90, 41)): put(S['ket'] + f, ep(n + 24, 1.6), .12, 0, .6); put(S['ket'] + f, ep(n + 31, 1.6), .08, 0, .6); put(S['ket'] + f, sub(n, .8), .2)
tieng.finish(HERE + '/tmp/am.wav')

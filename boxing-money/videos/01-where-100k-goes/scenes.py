"""Hình của video 1: mỗi câu một cảnh. t là giây tính từ đầu câu, d là độ dài câu (kể cả nghỉ)."""
import json
from pathlib import Path
from art import *
D = Path(__file__).parent; LINE = {l['id']: l['en'] for l in json.loads((D / 'script.json').read_text())}; T = json.loads((D / 'timing.json').read_text()); NOI = {a['id']: a['end'] - a['start'] for a in T}; DAI = {a['id']: (b['start'] if b else a['end'] + 1.2) - a['start'] for a, b in zip(T, T[1:] + [None])}
S = {}
def on(*ids):
    def deco(f): S.update({i: f for i in ids}); return f
    return deco
def cue(l, w, lead=.12): assert w in LINE[l], (l, w); return max(0., NOI[l] * LINE[l].index(w) / len(LINE[l]) - lead)        # lúc giọng đọc tới chữ w
def chop(t, n=2.9): return .04 if t % n < .13 and t > .3 else 1.
def me(f, x=590, top=180, h=1180, nhin=(.55, 0), may=0., mo=1., **k): f.who(cat(nhin, round(mo * chop(f.t), 2), may, **k), x, top + 3 * np.sin(f.t * 2.2), h)
def push(f, z0=1., z1=1.06, x=960, y=500): f.cam = (z0 + (z1 - z0) * min(1., f.t / f.d), x, y)
def gloves(f, x=420, y=760): f.put('gloveL', x, y, still=True); f.put('gloveR', x + 150, y + 36, still=True)
def rows(f, *a): return tuple(('' if f.t >= c else '^') + r for c, r in a)
def front(f, x, y, k, rot=-3, **m): f.put('news', x, y, 'CAT WINS!', 'EARNS $100,000', k=k, rot=rot, still=True); f.who(cat((.1, 0), 1, .5, **m), x - 4, y - 88 * k, 520 * k, day=y + 232 * k)
def sign(f, s, x, y, z=60, c=KEM, a=0., rot=0): f.put('tag', x, y, s, z, c, k=pop(f.t, a) if a >= 0 else 1, rot=rot)
def plate(f, n, s): f.put('burst', 960, 420, DO if n % 2 else VANG, k=1.1 * pop(f.t, 0)); sign(f, str(n), 960, 300, 150, a=.08); sign(f, s, 960, 520, 96, a=.16)
def chair(f, who, x=1540, top=200, h=1100): {'dog': lambda: boss(f, x, top, 1000), 'coach': lambda: f.who(coach((-.6, .3), .8 * chop(f.t, 3.7)), x, top, h), 'medic': lambda: f.who(medic(nhin=(-.6, .4), mo=(chop(f.t, 3.7),) * 2), x, top + 20, h, True), 'pig': lambda: f.who(pig(), x, top + 60, 860, True), 'toad': lambda: f.who(toad(0, chop(f.t, 3.7) < 1), x, top + 40, 860)}[who]()
def desk(f, n, s, who=None, look=(.5, .6), may=0., mo=1., bg=('gym',), **k):     # cái bàn: mèo, tiền còn lại, khách
    f.bg(*bg); who and chair(f, who); me(f, 600, nhin=look, may=may, mo=mo); f.put('table', 960, 540, still=True); gloves(f, 330, 770); stack(f, 960, 850, n, **k); s and f.put('tag', 960, 796, s, 58, KEM)
def take(f, who, c, n0, n1, s0, s1, a, goc=-8, b=None, bg=('gym',)):                      # tay thò ra chụp tiền rồi kéo đi, nhãn đổi số
    t = f.t; b = b or a + .5; vao = ease(t, a - .5, a); ra = ease(t, a + .45, a + 1.35); a < t < a + 1.5 and setattr(f, 'cam', (1.09, 960, 560)); got = t >= a + .1; desk(f, n1 if got else n0, s1 if t > b else s0, who, look=(.5, .2 if got else .6), may=.7 if got else 0, mo=1.7 if got and t < a + 1.6 else 1., bg=bg)
    if vao and ra < 1:
        r = np.radians(goc); L = 1150 * (1 - vao) + 1150 * ra; x, y = 1105 + L * np.cos(r), 850 - 34 * n1 - 34 + L * np.sin(r); m = int(np.ceil(n0) - np.ceil(n1)) or 1
        if got: [f.put('bundle', x - 96, y - i * 34 + 16, i % 3, k=1 if n0 - n1 >= 1 else .7, still=True) for i in range(m)]
        reach(f, x, y, goc, c)
def takes(who, c, n0, n1, s0, s1, w, goc=-8, w2=None, bg=('gym',)): return lambda f, l: take(f, who, c, n0, n1, s0, s1, cue(l, w), goc, w2 and cue(l, w2), bg)

# ---------- mở đầu
@on('o1')
def _(f, l):
    f.bg('rays', DO, VANG); q = ease(f.t, 0, .55); f.put('news', 960, 440, 'CAT WINS!', 'EARNS $100,000', k=.2 + .72 * q, rot=round(-200 * (1 - q)) - 3, still=True)
    if q == 1: front(f, 960, 440, .92); f.put('gloveL', 780, 560, k=.6); f.put('gloveR', 1140, 540, k=.6)
    f.t > cue(l, '$100,000') and sign(f, '$100,000', 960, 770, 100, VANG, cue(l, '$100,000')); push(f, 1, 1.05)
@on('o2')
def _(f, l):
    f.bg('gym'); c = cue(l, '$760'); a = f.t > c; me(f, 640, 140, 1240, (.5, .8) if not a else (-.2, 0), 1. if a else 0, 1.5 if a else 1); f.put('table', 960, 540, still=True); gloves(f); stack(f, 1240, 850, 1 if a else 10, fall=None if a else lambda i: 900 * ease(f.t, .3 + (9 - i) * c / 11, .7 + (9 - i) * c / 11) if i else 0); a and sign(f, '$760 A WEEK', 1240, 560, 90, VANG, c, -4); f.cam = (1 + .12 * ease(f.t, c, c + .4), 900, 480)
CAST = (lambda f, x, y: boss(f, x, y - 440, 760, hatdy=0), lambda f, x, y: f.who(coach((0, 0), .8), x, y - 470, 800), lambda f, x, y: f.who(medic(), x, y - 430, 760), lambda f, x, y: f.who(pig(), x, y - 420, 700), lambda f, x, y: f.who(toad(), x, y - 380, 620))
def crowd(f, y=780, a0=0., gap=.18): [c(f, 220 + i * 370, y + 700 * (1 - ease(f.t, a0 + i * gap, a0 + i * gap + .35)) + 6 * np.sin(f.t * 3 + i)) for i, c in enumerate(CAST)]
@on('o3')
def _(f, l): f.bg('plain', NGOC); crowd(f); f.put('table', 960, 640, still=True); f.t > cue(l, 'broke a law') and sign(f, '100% LEGAL', 960, 190, 120, DO, cue(l, 'broke a law'), -5)
def hands(f, a=0., gap=.35, stop=0): [reach(f, x + dx * (1 - q), y + dy * (1 - q), g, c) for i, (x, y, g, c, dx, dy) in enumerate(((1108, 640, 0, DEN, 1000, 0), (1010, 476, -72, NGOCD, 200, -700), (1128, 812, 36, KEM, 900, 600), (812, 830, 128, DO, -500, 700))) for q in [ease(f.t, a + i * gap, a + i * gap + .5)] if q]
@on('o4')
def _(f, l): desk(f, 10, '$100,000', 'dog', (.5, .4), .3); hands(f, cue(l, 'follow'), .4); push(f, 1, 1.05, 980, 560)
@on('r1')
def _(f, l):
    f.bg('gym'); me(f, 960, 130, 1240, (-.2, 0)); gloves(f, 640, 830); f.put('gloveR', 1280, 830, still=True); sign(f, 'MADE UP', 480, 300, 84, KEM, cue(l, 'made up'), -5); f.t > cue(l, 'The cuts') and (f.put('burst', 1440, 330, DO, k=.72 * pop(f.t, cue(l, 'The cuts'))), sign(f, 'REAL CUTS', 1440, 330, 76, KEM, cue(l, 'The cuts'), 4))
@on('r2')
def _(f, l):
    f.bg('plain', VANG); [f.put('paper', 420 + i * 270, 420 + 40 * (i % 2) - 900 * (1 - ease(f.t, i * .3, i * .3 + .45)), ('CONTRACT', 'DEAL', 'TERMS', 'CONTRACT', 'DEAL')[i], 6 + i % 3, rot=(-7, 4, -3, 6, -5)[i], still=True) for i in range(5)]; f.t > cue(l, 'source') and sign(f, 'SOURCES: DESCRIPTION', 960, 740, 84, NGOC, cue(l, 'source'))
@on('r3')
def _(f, l):
    f.bg('vegas'); me(f, 560, 330, 1000, (.5, .2), .3); f.put('table', 960, 560, still=True); gloves(f, 300, 790); stack(f, 960, 870, 10, .84, lambda i: 1000 * (1 - ease(f.t, .15 + i * .09, .4 + i * .09))); f.t > 1.2 and f.put('tag', 960, 822, '$100,000', 56, KEM, k=pop(f.t, 1.2)); f.t > cue(l, 'Title') and f.put('belt', 1450, 690, k=.6 * pop(f.t, cue(l, 'Title'))); f.t > cue(l, 'He won') and sign(f, 'WINNER', 1450, 470, 84, VANG, cue(l, 'He won'), 5); push(f, 1, 1.06)
# ---------- 1 quản lý
def _plate(n, s, who, c): return lambda f, l: (f.bg('plain', c), chair(f, who, 1500, 170), f.put('tag', 700, 330, f'HAND NO. {n}', 74, KEM, k=pop(f.t, .05), rot=-3), f.put('tag', 700, 540, s, 104, VANG if c != VANG else DO, k=pop(f.t, .3)), reach(f, 1180 + 700 * (1 - ease(f.t, .2, .6)), 760, 4, {1: DEN, 2: NGOCD, 3: KEM, 4: DO}[n]))
S['m1'], S['t1'], S['c1'] = _plate(1, 'THE MANAGER', 'dog', LAM), _plate(2, 'THE TRAINER', 'coach', NGOC), _plate(3, 'THE CUTMAN', 'medic', (214, 124, 40))
@on('m2')
def _(f, l):
    f.bg('office'); c = cue(l, 'answers'); a = f.t > c; g = int(f.t * 8) % 2; boss(f, 900, 190, 1080, may=(20 * g, 10) if cue(l, 'argues') < f.t < c else (0, 10), nhin=(.6, 0) if a else (-.5, .3), mo=(.5, .5) if a else (.9, .9)); f.put('table', 960, 560, still=True); f.put('paper', 520, 760, 'FIGHTS', 6, k=.6, rot=-8); stack(f, 1300, 860, 2, .8)
    if a: f.put('clock', 1400, 420, 2, 0, k=.8 * pop(f.t, c)); f.put('phone', 1076 + 4 * g, 470, k=.75, rot=14); reach(f, 1086 + 4 * g, 560, 55, DEN, .8); sign(f, 'RING RING', 560, 330, 72, DO, c, -6 + 4 * g)
@on('m3')
def _(f, l):
    f.bg('plain', LAM); f.put('bar', 960, 470, .1, .3 if f.t > cue(l, '30%') else .12, DO, k=1.25, still=True); boss(f, 1620, 560, 800); a, b = cue(l, '10%'), cue(l, '30%'); sign(f, "MANAGER'S CUT", 960, 220, 90, VANG, .1); f.t > a and sign(f, '10%', 398, 690, 88, KEM, a); f.t > b and sign(f, '30%', 700, 690, 88, KEM, b)
@on('m4')
def _(f, l):
    f.bg('plain', (214, 124, 40)); f.put('board', 560, 420, ('NEVADA', 'RULE BOOK'), KEM, 90, k=pop(f.t, .1), rot=-3); c = cue(l, 'one third'); e = cue(l, "That's the limit"); f.t > c and f.put('pie', 1340, 420, 1 / 3, DO, k=1.1 * pop(f.t, c), still=True); f.t > c + .2 and sign(f, '1 / 3', 1500, 330, 70, KEM, c + .2); f.t > e and sign(f, 'THE LIMIT. NOT A TYPO.', 960, 780, 80, VANG, e)
S['m5'] = takes('dog', DEN, 10, 8, '$100,000', '$80,000', "That's $20,000", 11, 'Now', ('office',))
@on('m6')
def _(f, l):
    desk(f, 8, '$80,000', None, (.8, .1), .2); [f.t > cue(l, w) and sign(f, s, 1500, 220 + i * 170, 84, c, cue(l, w), (-3, 3, -2)[i]) for i, (w, s, c) in enumerate((('Before rent', 'RENT', DO), ('Before tax', 'TAX', LAM), ('Before a single', 'BANDAGE', NGOC)))]; f.t > cue(l, 'Before a single') and f.put('plaster', 1500, 710, k=.6 * pop(f.t, cue(l, 'Before a single')))
# ---------- 2 huấn luyện viên
@on('t2')
def _(f, l):
    f.bg('gym'); g = f.t * 2.2; p = max(0, np.sin(g * np.pi)) ** 6; me(f, 600 + 50 * p, 210, 1080, (.8, 0)); f.who(coach((-.8, 0), .8), 1400 + 26 * p, 170, 1060); f.put('gloveL', 760 + 330 * p, 620); f.put('gloveR', 560, 760); p > .6 and f.put('burst', 1130, 600, VANG, k=.36); f.t > cue(l, '10%') and sign(f, '10%', 1000, 260, 130, VANG, cue(l, '10%'))
S['t3'] = takes('coach', NGOCD, 8, 7, '$80,000', '$70,000', '$10,000', 11, "We're")
@on('t4')
def _(f, l):
    f.bg('rays', NGOC, VANG); f.who(coach((0, 0), .8 * chop(f.t)), 960, 130, 1150); f.t > cue(l, 'best') and sign(f, 'BEST MONEY', 420, 330, 80, KEM, cue(l, 'best'), -6); f.t > cue(l, 'Hold') and sign(f, 'REMEMBER THIS', 1500, 640, 68, DO, cue(l, 'Hold'), 5); push(f, 1, 1.08, 960, 420)
# ---------- 3 cầm máu
@on('c2')
def _(f, l):
    f.bg('arena', NGOC); me(f, 700, 210, 1120, (.4, -.6), .3); f.who(medic(nhin=(-.8, .1)), 1380, 190, 1080); f.put('plaster', 640, 300, k=.4 * pop(f.t, cue(l, 'swab') + .6)) if f.t > cue(l, 'swab') + .6 else None; f.t > cue(l, 'cotton') and f.put('swab', 860 + 8 * np.sin(f.t * 9), 420, k=.9 * pop(f.t, cue(l, 'cotton')), rot=-70); n = max(0, 60 - int(f.t / f.d * 60)); f.put('clock', 1040, 230, 0, n, k=.62); f.put('tag', 1040, 420, f'0:{n:02}' if n < 60 else '1:00', 54, KEM, still=True)
S['c3'] = takes('medic', KEM, 7, 6.8, '$70,000', '$68,000', "that's", 11, "We're", ('arena', NGOC))
# ---------- 4 cái đai
@on('b1')
def _(f, l): f.bg('rays', LAM, VANG); f.put('belt', 960, 440 + 8 * np.sin(f.t * 4), k=1.5 * pop(f.t, .1))
@on('b2')
def _(f, l):
    f.bg('rays', NGOC, KEM); c = cue(l, 'It comes'); a = f.t > c; me(f, 560, 200, 1140, (.7, .4) if a else (.3, -.3), .9 if a else .3, 1.4 if a else 1); f.put('belt', 560, 830, k=.8); a and f.put('receipt', 1360, 560 - 700 * (1 - ease(f.t, c, c + .5)), 'INVOICE', ('CONGRATS', '1 BELT', 'PLEASE PAY', 'THANK YOU'), k=1.35, still=True); a or sign(f, 'CHAMPION!', 1360, 360, 100, VANG, .2, 4)
@on('b3')
def _(f, l):
    f.bg('plain', DO); f.who(pig(), 1240, 170, 900, True); me(f, 440, 230, 1080, (.9, -.1)); f.put('table', 960, 560, still=True); f.put('belt', 1000, 800, k=.62); sign(f, 'BELT OFFICE', 1430, 110, 66, VANG, 0); f.t > cue(l, 'charges') and sign(f, 'SANCTIONING FEE', 560, 130, 62, KEM, cue(l, 'charges'), -3)
S['b4'] = takes('pig', DO, 6.8, 6.5, '$68,000', '$65,000', '$3,000', 11, "We're", ('plain', DO))
@on('b5')
def _(f, l):
    f.bg('rays', DO, VANG); me(f, 960, 90, 1300, (-.2, 0), .4); [f.t > cue(l, 'all 4') + i * .22 and f.put('belt', 960 + (-1) ** i * 10, 560 + i * 86, k=.62 * pop(f.t, cue(l, 'all 4') + i * .22), rot=(-3, 2, -2, 3)[i]) for i in range(4)]; f.t > cue(l, '12%') and sign(f, '12%', 1480, 330, 170, KEM, cue(l, '12%'), 6); f.t > cue(l, 'for being') and sign(f, 'TOO GOOD', 420, 330, 76, KEM, cue(l, 'for being'), -5)
# ---------- 5 trại tập
@on('k1')
def _(f, l): f.bg('plain', VANG); me(f, 960, 260, 1100, (.2, -.8), .6); f.t > cue(l, 'Now come') and [f.put('receipt', 200 + i * 380, 380 - 1000 * (1 - ease(f.t, cue(l, 'Now come') + i * .1, cue(l, 'Now come') + i * .1 + .5)), ('GYM', 'HOTEL', 'FOOD', 'TAXI', 'DOCTOR')[i], ('PAID', 'PAID', 'PAID'), rot=(-6, 4, -2, 5, -4)[i], still=True) for i in range(5) if i != 2]
@on('k2')
def _(f, l): f.bg('plain', NGOC); f.put('calendar', 960, 440, 'TRAINING CAMP', 8, min(8, int(f.t / f.d * 11)), k=1.1, still=True)
@on('k3')
def _(f, l):
    f.bg('arena', NGOC); c = cue(l, 'They would'); a = f.t > c; p = 0 if a else max(0, np.sin(f.t * 7)) ** 4; me(f, 560 - 30 * p, 220, 1080, (.8, 0), .5 * p, 1 - .5 * p); f.who(spar(0, chop(f.t, 2.3) < 1), 1380 - 40 * p, 190, 1100); a or f.put('gloveR', 1120 - 300 * p, 520); p > .6 and f.put('burst', 780, 470, VANG, k=.4)
    if a: reach(f, 1010 - 40 * pop(f.t, c), 830, 3, None); sign(f, 'CASH ONLY', 1380, 130, 74, KEM, c)
@on('k4')
def _(f, l): f.bg('gym'); [(f.who(spar(0, i == int(f.t * 1.3) % 3 and f.t % .77 < .13), 440 + i * 520, 230 + 500 * (1 - ease(f.t, i * .25, i * .25 + .35)), 1020), f.t > cue(l, '$1,000') + i * .25 and sign(f, '$1,000', 440 + i * 520, 815, 74, KEM, cue(l, '$1,000') + i * .25, (-4, 3, -3)[i])) for i in range(3)]
@on('k5')
def _(f, l): f.bg('plain', VANG); [f.t > cue(l, w) and f.put('icon', 420 + i % 3 * 540, 250 + i // 3 * 390, k, k=.95 * pop(f.t, cue(l, w))) for i, (w, k) in enumerate((('flights', 'plane'), ('Beds', 'bed'), ('Food', 'food'), ('A gym', 'gym'), ('A strength', 'coach'), ('Medical', 'test')))]
@on('k6')
def _(f, l):
    c = cue(l, '$15,000'); take(f, None, NAUD, 6.5, 5, '$65,000', '$50,000', c, 11, c + .5); f.put('receipt', 1500, 470, 'CAMP', ('SPARRING', 'FLIGHTS', 'FOOD & BEDS', 'GYM', 'TESTS'), k=.95, rot=4, still=True); f.t > c and sign(f, '$15,000', 1500, 780, 74, VANG, c); f.t > cue(l, 'this number') and f.t < c and sign(f, 'MY ESTIMATE', 960, 240, 76, DO, cue(l, 'this number'), -4)
@on('k7')
def _(f, l):
    c, e = cue(l, 'If he gets'), cue(l, 'The purse does'); hurt = f.t > c; gone = f.t > e; f.bg('plain', LAM if hurt else NGOC); me(f, 520, 210, 1120, (.7, .5) if hurt else (.4, 0), .8 if hurt else 0, 1.2 if gone else .8 if hurt else 1); hurt and (f.put('plaster', 440, 330, k=.6 * pop(f.t, c), rot=10), f.put('plaster', 640, 640, k=.5 * pop(f.t, c + .15), rot=-50)); f.put('receipt', 1080, 480, 'CAMP', ('FLIGHTS', 'FOOD', 'GYM', '$15,000'), k=1.05, rot=-3, still=True)
    if not gone: stack(f, 1540, 760, 10, .9); f.put('tag', 1540, 700, '$100,000', 50, KEM)
    else: f.put('burst', 1540, 540, KEM, k=.8 * pop(f.t, e)); sign(f, 'GONE', 1540, 540, 100, KEM, e + .1, -5)
@on('h1')
def _(f, l):
    desk(f, 5, '$50,000', None, (.6, .3), .3); f.put('bar', 1440, 380, 0, .5, TIEN, k=.66, still=True); f.t > cue(l, 'Exactly') and sign(f, 'HALF', 1440, 220, 110, VANG, cue(l, 'Exactly'), 4)
@on('h2')
def _(f, l): desk(f, 5, '$50,000', None, (1., -.2), .8, 1.4); q = ease(f.t, .5, f.d * .75); f.who(toad(0, chop(f.t, 2.1) < 1), 2350 - 850 * q, 250, 860); f.put('table', 960, 540, still=True); gloves(f, 330, 770); stack(f, 960, 850, 5); f.put('tag', 960, 796, '$50,000', 58, KEM)
# ---------- 6 thuế
@on('x1')
def _(f, l):
    f.bg('office'); me(f, 560, 200, 1130, (.8, .2)); f.put('table', 960, 600, still=True); f.put('check', 1280, 560, '$50,000', 110, k=.95, rot=-2); f.t > cue(l, "isn't") and sign(f, 'NOT AN EMPLOYEE', 1240, 180, 74, DO, cue(l, "isn't"), 3); f.t > cue(l, 'takes tax') and sign(f, 'TAX TAKEN: 0', 940, 820, 58, KEM, cue(l, 'takes tax')); f.t > cue(l, 'adds') and sign(f, 'HELP ADDED: 0', 1560, 820, 58, KEM, cue(l, 'adds'))
@on('x2')
def _(f, l):
    f.bg('plain', (214, 124, 40)); f.who(toad(0, chop(f.t) < 1), 960, 250, 900); a, b, c = cue(l, 'both halves'), cue(l, 'Social'), cue(l, '15.3%'); f.t > a and sign(f, 'YOUR HALF', 380, 170, 80, KEM, a, -5); f.t > b and sign(f, 'ALSO YOUR HALF', 1440, 170, 72, KEM, b, 5); f.t > c and sign(f, '15.3%', 960, 740, 170, VANG, c)
@on('x3')
def _(f, l): f.bg('plain', (214, 124, 40)); f.who(toad(1 if int(f.t * 6) % 2 else 0), 560, 230, 900); f.put('paper', 1330, 470, 'INCOME TAX', 7, k=1.25 * pop(f.t, .1), rot=3); f.t > .7 and sign(f, 'ALSO THIS', 1330, 640, 80, DO, .7, -8)
@on('x4')
def _(f, l):
    f.bg('plain', NGOC); a, b, c = cue(l, 'single'), cue(l, 'Roughly'), cue(l, 'Zero'); R = rows(f, (0, 'PROFIT  $50,000'), (a, 'SELF-EMPLOYED  $7,100'), (a + .8, 'INCOME TAX  $3,400'), (b, 'TOTAL  $10,500')); f.put('board', 700, 420, R, KEM, 66, k=1.05, still=True); f.t > c and sign(f, 'NEVADA: $0', 1530, 640, 80, VANG, c, 5); f.who(toad(0, chop(f.t) < 1), 1600, 130, 420)
@on('x5')
def _(f, l):
    c = cue(l, 'A bad one')
    if f.t < c: f.bg('office'); f.who(medic(nhin=(.4, .3)), 700, 200, 1080); f.put('table', 960, 580, still=True); f.put('paper', 1240, 640, 'TAXES', 7, k=.9, rot=-4); sign(f, 'GOOD ACCOUNTANT', 1240, 240, 76, KEM, .2)
    else: f.bg('rays', DO, VANG); f.put('clapper', 960, 430, 'TAX CAT', 'DOCUMENTARY', k=1.05 * pop(f.t, c), rot=-3)
S['x6'] = lambda f, l: take(f, 'toad', (214, 124, 40), 5, 3.95, '$50,000', '$39,500', .75, 11, 1.35, ('plain', (214, 124, 40)))
# ---------- 7 còn lại bao nhiêu
@on('w1')
def _(f, l):
    f.bg('plain', LAM); a, b, c = cue(l, '35%'), cue(l, '50%'), cue(l, 'Our guy'); f.put('bar', 960, 430, .35, .5 if f.t > b else .36, TIEN, k=1.25, still=True); sign(f, 'WHAT FIGHTERS KEEP', 960, 190, 84, KEM, .1); f.t > a and sign(f, '35%', 640, 650, 84, VANG, a); f.t > b and sign(f, '50%', 1010, 650, 84, VANG, b); f.t > c and (f.who(cat((.2, .6)), 802, 240 + 20 * (1 - pop(f.t, c)), 330), sign(f, 'NORMAL', 1480, 650, 84, DO, c, 5))
@on('w2')
def _(f, l): f.bg('plain', NGOC); f.put('calendar', 640, 440, 'ONE YEAR', 52, min(52, int(f.t / f.d * 60)), k=1.02, still=True); c = cue(l, '$39,500'); f.t > c and f.put('board', 1500, 420, rows(f, (0, '$39,500'), (cue(l, 'by 52'), '/ 52')), KEM, 100, k=pop(f.t, c))
@on('w3')
def _(f, l): f.bg('rays', VANG, KEM); f.put('burst', 1200, 440, DO, k=1.25 * pop(f.t, 0)); sign(f, '$760', 1200, 400, 230, KEM, .05, -3); f.t > .8 and sign(f, 'A WEEK', 1200, 680, 90, KEM, .8); f.who(cat((-.2, 0), chop(f.t, 1.6)), 400, 260, 1060)
@on('w4')
def _(f, l):
    f.bg('arena', NGOC); h = cue(l, 'by somebody'); p = ease(f.t, h, h + .16); b = ease(f.t, h + .16, h + 1); me(f, 640 - 90 * p + 60 * b, 200, 1130, (.8, 0) if p < 1 else (-.2, -.8), .8 * p, 1.4 if p < 1 else .6); f.who(spar(), 1500, 200, 1080); f.put('gloveR', 1230 - 420 * p + 380 * b, 480, k=1.3); 0 < p and b < .5 and f.put('burst', 800, 440, VANG, k=.55); f.t > cue(l, 'two months') and sign(f, '2 MONTHS OF PRACTICE', 1240, 130, 62, KEM, cue(l, 'two months'))
# ---------- 8 các bản khác
@on('v1')
def _(f, l): f.bg('plain', DO); boss(f, 960, 190, 1100, nhin=(0, 0), may=(-22, -22), xoay=(30, 30), mo=(.6, .6), le=0); sign(f, 'WORSE', 440, 330, 120, KEM, .4, -6); push(f, 1, 1.15, 960, 420)
@on('v2')
def _(f, l):
    a, b, c = cue(l, 'one third'), cue(l, 'About'), cue(l, "And that's"); take(f, 'dog', DEN, 10, 6.7, '$100,000', '$66,700', a, 11, a + .5, ('office',)) if f.t < b - .9 else desk(f, 3.7, '$36,700', 'dog', (.4, .6), .8, 1.3, ('office',)); f.t > c and sign(f, 'BEFORE TAX', 960, 230, 100, DO, c, -4)
@on('v3')
def _(f, l): f.bg('plain', VANG); [f.t > a and front(f, x, 450, .8, r) for a, x, r in ((0.01, 420, -4), (cue(l, 'Same win'), 960, 2), (cue(l, 'Same headline'), 1500, -2))]
@on('v4')
def _(f, l):
    c, e = cue(l, '$390,000'), cue(l, '39%'); f.bg('gym'); [stack(f, 330 + i * 250, 800, 10, .8, lambda j, i=i: 900 * (1 - ease(f.t, .1 * i + j * .04, .1 * i + j * .04 + .3)) + (1200 * ease(f.t, c + .06 * i, c + .06 * i + .5) if i > 1 else 0)) for i in range(5)]; f.t < c and f.t > .8 and sign(f, '$1 MILLION', 830, 620, 90, KEM, .8); f.t > c and sign(f, '$390,000', 460, 850, 64, KEM, c); f.t > e and sign(f, '39%', 1280, 420, 220, DO, e, -4)
@on('v5')
def _(f, l): f.bg('plain', NGOC); crowd(f, 700, .1, .1); f.put('table', 960, 470, still=True); f.im[1000:] = f.im[960:961]; [stack(f, 260 + i * 350, 860, 3, .8) for i in range(5)]; sign(f, 'BIGGER TABLE. SAME GUESTS.', 960, 120, 72, VANG, cue(l, 'bigger table'))
@on('v6')
def _(f, l):
    f.bg('gym'); c = cue(l, 'The promoter'); q = pop(f.t, c, .5); f.who(promo(1 if q and int(f.t * 7) % 2 else 0), 1200, 1000 - 800 * q, 1080); f.put('table', 960, 560, still=True); me(f, 480, 250, 1050, (.9, 0), .8 if q else 0, 1.4 if q else 1); f.put('table', 960, 600, still=True); gloves(f, 330, 840); q and sign(f, 'THE PROMOTER', 1200, 130, 78, DO, c + .1); f.t > cue(l, 'another 10%') and sign(f, 'ANOTHER 10% TO 25%', 1200, 800, 78, VANG, cue(l, 'another 10%'))
@on('v7')
def _(f, l): desk(f, 4, None, None, (.3, .2), 1., 1.5); hands(f, .2, .3); [reach(f, x, y + 600 * (1 - ease(f.t, a, a + .4)) * s, g, c) for x, y, g, c, a, s in ((700, 330, -120, KEM, 1.2, -1), (1260, 420, -40, DO, 1.5, -1), (620, 700, 160, DEN, 1.8, 1))]
# ---------- 9 Victor Ortiz (chỉ dùng chữ, không vẽ người thật)
@on('z1')
def _(f, l): f.bg('arena', NGOC); f.put('board', 960, 420, ('A REAL', 'FIGHTER'), KEM, 120, k=pop(f.t, .1)); f.t > cue(l, 'says') and sign(f, 'IN HIS WORDS', 960, 740, 80, VANG, cue(l, 'says'), -3)
@on('z2')
def _(f, l): f.bg('arena', DO); f.put('board', 760, 400, ('LAS VEGAS 2011', 'ORTIZ', 'VS', 'MAYWEATHER'), KEM, 84, k=pop(f.t, .1), still=True); f.t > cue(l, '$2 million') and sign(f, '$2 MILLION', 1460, 420, 96, VANG, cue(l, '$2 million'), 5); f.t > cue(l, 'on file') and sign(f, 'ON FILE', 1460, 600, 64, KEM, cue(l, 'on file'), -3); p = abs(np.sin(f.t * 3)) ** 5 * 50; f.put('gloveL', 1330 + p, 760, k=.7); f.put('gloveR', 1600 - p, 760, k=.7)
@on('z3')
def _(f, l): f.bg('plain', LAM); c = cue(l, '$200,000'); stack(f, 620, 800, 20, .84); f.put('tag', 620, 850, '$2 MILLION', 60, KEM); f.t > c and (stack(f, 1300, 800, 2, .84), sign(f, '$200,000', 1300, 850, 60, VANG, c), sign(f, 'WHAT HE SAYS HE KEPT', 1300, 560, 58, KEM, c + .3))
@on('z4')
def _(f, l): f.bg('office'); f.put('board', 700, 400, rows(f, (0, 'HIS ACCOUNT'), (cue(l, "I haven't"), 'NO PAPERWORK')), KEM, 90, k=1.1 * pop(f.t, .05)); f.who(cat((-.8, 0), chop(f.t), .3), 1480, 260, 1060); f.t > cue(l, 'his side') and sign(f, 'ONE SIDE OF THE STORY', 700, 740, 72, DO, cue(l, 'his side'), -3)
@on('z5')
def _(f, l):
    f.bg('plain', NGOC); c = cue(l, 'a check'); me(f, 500, 230, 1080, (.9, .3), .9 if f.t > c else 0, 1.4 if f.t > c else 1); n = int(7 * ease(f.t, cue(l, 'Just a lot'), c)); [f.put('receipt', 1000 + i * 120, 330, 'MINUS', ('$', '$'), k=.7, rot=(-5, 3, -2, 5, -4, 2, -3)[i], still=True) for i in range(n)]; f.t > c and f.put('check', 1380, 640, 'SMALLER', 100, k=1.05 - .6 * ease(f.t, c + .3, c + 1.8))
@on('z6')
def _(f, l):
    c = cue(l, 'The surprise'); a = f.t > c; f.bg('rays', *((DO, VANG) if a else (LAM, NGOC))); f.who(cat((-.1, .1) if a else (.4, 0), 2.1 if a else 1, 1.3 if a else 0), 960, 90, 1300); a and sign(f, 'SURPRISE', 960, 640, 100, KEM, c); f.cam = (1 + .3 * ease(f.t, c, c + .2), 960, 420)
@on('l1')
def _(f, l):
    f.bg('office'); R = rows(f, (0, 'THE LAW, 2000'), (0, 'PROMOTERS MUST SHOW:'), (cue(l, 'what they'), '1. WHAT THEY MAKE'), (cue(l, "what they're charging"), '2. WHAT THEY CHARGE')); f.put('board', 730, 420, R, KEM, 64, k=1.1, still=True); f.who(promo(0, chop(f.t) < 1), 1620, 300, 900)
@on('l2')
def _(f, l): f.bg('rays', NGOC, KEM); f.t > cue(l, '$200') and (f.put('burst', 960, 520, VANG, k=pop(f.t, cue(l, '$200'))), sign(f, '$200 A ROUND', 960, 510, 120, KEM, cue(l, '$200') + .05)); f.t > cue(l, 'once') and sign(f, 'NOT YET IN EFFECT', 960, 780, 60, KEM, cue(l, 'once')); sign(f, 'NEW LAW: DECEMBER 2026', 960, 160, 80, DO, .1)
@on('l3')
def _(f, l):
    f.bg('gym'); f.who(medic(nhin=(.6, .4), mo=(chop(f.t),) * 2), 620, 260, 1060, True); f.put('table', 960, 560, still=True); [f.t > .3 + i * .3 and f.put('tag', 1130 + i * 210, 400, f'R{i + 1}', 60, NGOC, k=pop(f.t, .3 + i * .3)) for i in range(4)]; f.t > cue(l, '$800') and (f.put('bundle', 1100, 800, 0, k=.6, still=True), sign(f, '$800', 1440, 590, 130, VANG, cue(l, '$800'))); q = ease(f.t, cue(l, 'Before'), f.d); q and [reach(f, x + (1 - q) * 900, y, g, c) for x, y, g, c in ((1230, 760, -8, DEN), (1300, 850, 12, DO))]
# ---------- 10 góc nhìn của kênh
@on('p1')
def _(f, l): f.bg('office'); me(f, 900, 170, 1180, (.6, -.7), .2); push(f, 1, 1.08, 1000, 420)
@on('p2')
def _(f, l): f.bg('rays', NGOC, VANG); c = cue(l, 'A purse is'); f.put('board', 960, 420, ('A PURSE IS', '~SALARY' if f.t > cue(l, 'not') + .3 else 'SALARY', 'REVENUE' if f.t > c else '^REVENUE'), KEM, 110, k=1.05, still=True)
@on('p3')
def _(f, l):
    f.bg('plain', VANG); f.put('shop', 640, 480, 'CAT INC.', DO, k=1.1); f.who(cat((.6, 0), chop(f.t)), 520, 400, 330); R = [s for w, s in (('payroll', 'PAYROLL'), ('travel', 'TRAVEL'), ('tax bill', 'TAX BILL'), ('one product', '1 PRODUCT')) if f.t > cue(l, w)]; [f.put('tag', 1480, 180 + i * 160, s, 74, (KEM, NGOC, DO, KEM)[i], rot=(-2, 2, -2, 2)[i]) for i, s in enumerate(R)]; f.t > cue(l, 'bruises') and f.put('plaster', 1760, 660, k=.5 * pop(f.t, cue(l, 'bruises')))
@on('p4')
def _(f, l):
    c = cue(l, 'The ones who don'); f.bg('plain', LAM); q = ease(f.t, .5, c); f.put('jar', 620, 440, 'REVENUE', round(.95 - .9 * q, 1), TIEN, k=1.2, still=True); f.t > c and f.put('jar', 1300, 440, 'PROFIT', .4, VANG, k=1.2 * pop(f.t, c), still=True); 0 < q < 1 and [f.put('bundle', 620 + 90 * np.sin(i * 2 + f.t), 160 - 260 * ((f.t * .9 + i * .33) % 1) + 60, i, k=.6, still=True) for i in range(3)]; f.t > cue(l, 'go broke') and sign(f, 'SPENT THIS', 620, 800, 66, DO, cue(l, 'go broke')); f.t > cue(l, 'spend the profit') and sign(f, 'SPENT THIS', 1300, 800, 66, NGOC, cue(l, 'spend the profit'))
@on('p5')
def _(f, l):
    f.bg('gym'); f.who(coach((.3, 0), .8 * chop(f.t)), 620, 170, 1080); c, e = cue(l, 'because'), cue(l, 'A gold'); f.t > c and stack(f, 1080, 800, 1 + int(5 * ease(f.t, c, c + 1.4)), .8); f.t > c and sign(f, 'NEXT PURSE', 1080, 850, 50, KEM, c); f.t > e and (f.put('chain', 1540, 390, k=1.05 * pop(f.t, e)), sign(f, 'JUST SHINY', 1540, 740, 66, DO, e + .2, 4))
# ---------- 11 làm gì
@on('q1')
def _(f, l): f.bg('rays', VANG, KEM); f.who(cat((-.25, 0), chop(f.t, 1.9), .4), 960, 110, 1250); push(f, 1, 1.18, 960, 400)
@on('q2')
def _(f, l):
    f.bg('plain', NGOC); R = rows(f, (0, 'ONE PAGE'), *((cue(l, w), s) for w, s in (('every cut', '1. EVERY CUT'), ('who gets', '2. WHO GETS IT'), ('whether', '3. BEFORE OR AFTER COSTS')))); e = cue(l, 'Ask for')
    if f.t < e: me(f, 560, 210, 1120, (.8, .4)); f.put('paper', 1300, 450, 'CONTRACT', 8, k=1.25, rot=3); f.t > cue(l, 'before you sign') and sign(f, 'READ FIRST', 1300, 560, 90, DO, cue(l, 'before you sign'), -6)
    else: f.put('board', 960, 440, R, KEM, 74, k=1.1, still=True)
@on('q3')
def _(f, l):
    f.bg('plain', (214, 124, 40)); a, b, e, c = cue(l, '$20,000'), cue(l, 'Pay the'), cue(l, '$17,000'), cue(l, 'One line')
    for x, t0, t1, n0, n1, R in ((480, 0, a, 10, 8, ('OFF THE TOP', '20% OF $100,000', '= $20,000')), (1440, b, e, 8.5, 6.8, ('AFTER CAMP', '20% OF $85,000', '= $17,000'))):
        if f.t < t0: continue
        f.put('board', x, 260, rows(f, (0, R[0]), (0, R[1]), (t1, R[2])), KEM, 60, k=pop(f.t, t0 - .4), still=True); q, u = ease(f.t, t1 - .4, t1), ease(f.t, t1 + .4, t1 + 1.3); stack(f, x, 850, n1 if q == 1 else n0, .8)
        if q and u < 1: X = x + 120 + 1300 * (1 - q + u); q == 1 and [f.put('bundle', X - 80, 850 - 27 * n1 - 27 * i, i, k=.8, still=True) for i in range(2)]; reach(f, X, 850 - 27 * n1 - 20, 40, DEN, .9)
    f.t > c and sign(f, 'ONE LINE', 960, 590, 80, KEM, c); f.t > cue(l, 'worth') and sign(f, '$3,000', 960, 740, 110, VANG, cue(l, 'worth'))
@on('q4')
def _(f, l):
    f.bg('office'); c = cue(l, 'move'); q = ease(f.t, c, c + 1.3); me(f, 480, 230, 1100, (.9, .3)); f.put('jar', 1000 + 480 * q, 520, 'TAX', .7, (214, 124, 40), k=1.1, still=True); f.t > cue(l, 'It was never') and sign(f, 'NOT YOURS', 1480, 850, 76, DO, cue(l, 'It was never')); f.t > cue(l, 'It was just') and sign(f, 'JUST VISITING', 1000, 170, 76, KEM, cue(l, 'It was just'), -4)
@on('q5')
def _(f, l): f.bg('plain', VANG); me(f, 520, 200, 1130, (.6, .2)); f.put('table', 960, 600, still=True); f.t > cue(l, 'wage') and f.put('check', 1320, 420, '$760', 150, k=1.02 * pop(f.t, cue(l, 'wage')), rot=-2); f.t > cue(l, 'wage') and sign(f, 'EVERY WEEK', 1320, 760, 84, DO, cue(l, 'wage') + .3); f.t > cue(l, 'Because') and sign(f, 'THIS IS YOU', 520, 780, 70, KEM, cue(l, 'Because'))
@on('q6')
def _(f, l): f.bg('plain', NGOC); c = cue(l, 'jewelry'); f.put('chain', 960, 380, k=1.4 * pop(f.t, .4)) if f.t < c else (f.put('shop', 480, 440, 'JEWELRY', VANG, k=pop(f.t, c)), [(g(f, 1080 + j * 330, 860)) for j, g in enumerate((CAST[0], CAST[3], CAST[1]))], f.put('table', 960, 620, still=True), sign(f, 'LINE STARTS HERE', 1280, 180, 66, KEM, c + .3))
@on('q7')
def _(f, l): f.bg('rays', LAM, NGOC); f.put('board', 960, 360, ('THIS IS A CARTOON', 'NOT TAX ADVICE'), KEM, 100, k=1.05 * pop(f.t, .1)); f.who(cat((-.25, 0), chop(f.t, 1.4)), 960, 560, 760)
@on('p6')
def _(f, l): f.bg('rays', DO, VANG); front(f, 700, 450, .93); f.t > cue(l, 'ask') and f.put('comment', 1420, 420, k=2.1 * pop(f.t, cue(l, 'ask')))
@on('p7')
def _(f, l): f.bg('gym'); me(f, 560, 200, 1140, (.9, .2), .6); f.put('table', 960, 540, still=True); gloves(f, 300, 790); stack(f, 900, 850, 4); [f.put('bundle', 1050 + i * 60 + 520 * ((f.t * .5 + i * .16) % 1) * 1.8, 740 - 160 * abs(np.sin(f.t * 6 + i)), i % 3, k=.9, still=True, rot=0) for i in range(6)]; sign(f, 'BYE!', 1450, 330, 100, KEM, .3, 6)
@on('e1')
def _(f, l): f.bg('plain', DO); me(f, 540, 190, 1150, (-.25, 0), .4); f.put('board', 1320, 370, ('WHAT WOULD', 'YOU CUT FIRST?'), KEM, 90, k=1.05 * pop(f.t, .2)); f.t > cue(l, 'Tell me') and f.put('comment', 1320, 720, k=1.2 * pop(f.t, cue(l, 'Tell me')))
@on('e2')
def _(f, l): f.bg('rays', NGOC, KEM); f.put('board', 960, 500, rows(f, (0, 'THE $200 LAW'), (cue(l, 'who wins'), 'WHO WINS?'), (cue(l, 'who should'), "WHO'S NERVOUS?")), KEM, 90, k=pop(f.t, .3), still=True); sign(f, 'NEXT TIME', 960, 130, 84, DO, .1)
assert set(S) == set(LINE), set(LINE) ^ set(S)
def draw(line, t, size):
    f = Frame(t, DAI[line]); S[line](f, line); im = f.out(); return im if tuple(size) == (f.W, f.H) else cv2.resize(im, tuple(size), interpolation=cv2.INTER_AREA)

"""3 thumbnail 1280x720. python3 thumbs.py"""
import sys; from pathlib import Path
D = Path(__file__).resolve().parent; sys.path.insert(0, str(D.parents[1])); import stage; from art import *; from PIL import Image
def big(f, s, x, y, z, c, rot=0): f.put('tag', x, y, s, z, c, still=True, rot=rot)
def a():
    f = Frame(0, 1); f.bg('rays', DO, VANG); f.who(cat((.6, .1), 1.7, .9), 560, 130, 1500); stack(f, 1330, 1010, 1, 1.7); big(f, '$100,000', 1330, 190, 150, KEM, -4); big(f, '$760', 1350, 610, 230, VANG, 4); return f
def b():
    f = Frame(0, 1); f.bg('plain', VANG); f.who(cat((.1, .5), 1.6, 1.), 960, 40, 1300); stack(f, 960, 1040, 5, 1.5); [reach(f, x, y, g, c, 1.5) for x, y, g, c in ((1210, 800, 8, DEN), (1180, 640, -32, NGOCD), (700, 800, 172, DO), (740, 640, 212, LAM))]; big(f, 'WHO GETS PAID?', 960, 110, 130, DO, -2); return f
def c():
    f = Frame(0, 1); f.bg('plain', NGOC); f.who(cat((.8, .2), 1.6, .9), 470, 170, 1500); f.put('belt', 470, 960, k=1.1, still=True); f.put('receipt', 1400, 640, 'INVOICE', ('MANAGER', 'TRAINER', 'BELT FEE', 'CAMP', 'TAX'), k=1.45, rot=5, still=True); big(f, 'HE WON', 1300, 120, 150, DO, -4); return f
for n, g in zip('ABC', (a, b, c)): Image.fromarray(cv2.resize(g().out(), (1280, 720), interpolation=cv2.INTER_AREA)).save(D / f'thumb-{n}.png')

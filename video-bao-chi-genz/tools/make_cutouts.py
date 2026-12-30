"""Cut-out halftone sprites for the episode 2 hook: a phone in a hand, and a hand with a marker."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
K = 2
def shade(size, draw):
    """draw(d, s) paints grey shapes on L + mask; returns (grey, mask) at K x"""
    g = Image.new('L', (size[0] * K, size[1] * K), 255); m = Image.new('L', g.size, 0); draw(g, m); return g, m
def cap(g, m, a, b, r, tone):
    """a lit capsule: dark rim, lighter core, so fingers read as round"""
    for im, k, v in ((m, 1, 255), (g, 1, max(0, tone - 75)), (g, .8, tone), (g, .42, min(255, tone + 48))):
        d = ImageDraw.Draw(im); rr = r * k * K; off = (1 - k) * r * K * .35
        p = [(a[0] * K - off, a[1] * K - off), (b[0] * K - off, b[1] * K - off)]
        d.line(p, fill=v, width=int(rr * 2)); [d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=v) for x, y in p]
def finish(g, m, name, size, colour=None, hole=None):
    g = g.filter(ImageFilter.GaussianBlur(3 * K)); a = np.asarray(g, float) / 255
    yy, xx = np.mgrid[0:g.size[1], 0:g.size[0]]; c = 9 * K
    u, v = (xx + yy) / 2 ** .5 * 2 * np.pi / c, (xx - yy) / 2 ** .5 * 2 * np.pi / c
    ink = Image.fromarray((((np.cos(u) + np.cos(v)) / 4 + .5 > a * .96 + .02) * 255).astype(np.uint8))
    border = m.filter(ImageFilter.MaxFilter(17 * K + 1)).filter(ImageFilter.GaussianBlur(2))
    out = Image.new('RGBA', g.size, (250, 247, 238, 255)); out.paste((23, 21, 15), mask=Image.composite(ink, Image.new('L', g.size, 0), m))
    if colour is not None: out.paste((224, 52, 27), mask=colour)
    if hole is not None: border = Image.composite(Image.new('L', g.size, 0), border, hole)
    out.putalpha(border); out.resize(size, Image.LANCZOS).save(f'public/{name}.png')
hole = Image.new('L', (560 * K, 900 * K), 0)                          # the screen, minus the fingers in front of it
def over(a, b, r):
    d = ImageDraw.Draw(hole); r *= K; p = [(x * K, y * K) for x, y in (a, b)]
    d.line(p, fill=0, width=int(2 * r)); [d.ellipse([x - r, y - r, x + r, y + r], fill=0) for x, y in p]
# phone in a hand, 560 x 860; the screen is x 150..410, y 60..560 (live chat is drawn there by the page)
def phone(g, m):
    cap(g, m, (300, 640), (330, 980), 150, 150)                       # palm and wrist
    cap(g, m, (150, 640), (118, 430), 48, 165)                        # thumb side
    for im, v in ((m, 255), (g, 20)): ImageDraw.Draw(im).rounded_rectangle([130 * K, 30 * K, 430 * K, 640 * K], 46 * K, fill=v)
    ImageDraw.Draw(g).rounded_rectangle([150 * K, 60 * K, 410 * K, 610 * K], 26 * K, fill=255)
    ImageDraw.Draw(hole).rounded_rectangle([150 * K, 60 * K, 410 * K, 610 * K], 26 * K, fill=255)
    for i in range(4): cap(g, m, (462, 330 + i * 84), (404, 344 + i * 84), 38, 160); over((462, 330 + i * 84), (404, 344 + i * 84), 41)
    cap(g, m, (120, 520), (196, 420), 40, 175); over((120, 520), (196, 420), 43)
finish(*shade((560, 900), phone), 'phone', (560, 900), hole=hole)
# hand with a marker, 900 x 1000; the pen tip is at (40, 40)
col = Image.new('L', (900 * K, 1000 * K), 0)
def pen(g, m):
    cap(g, m, (520, 560), (1000, 1120), 150, 150)                     # forearm
    cap(g, m, (430, 440), (560, 610), 128, 158)                       # back of the hand
    cap(g, m, (380, 470), (430, 520), 90, 135)                        # heel of the hand, behind the pen
    D = [ImageDraw.Draw(x) for x in (m, g, col)]
    q = lambda *p: [(x * K, y * K) for x, y in p]
    for d, v in ((D[0], 255), (D[1], 255), (D[2], 255)): d.polygon(q((150, 96), (96, 150), (470, 540), (540, 470)), fill=v)
    for d, v in ((D[0], 255), (D[1], 10)): d.polygon(q((64, 34), (34, 64), (96, 150), (150, 96)), fill=v)
    for d, v in ((D[0], 255), (D[2], 255)): d.polygon(q((28, 28), (66, 36), (36, 66)), fill=v)
    cap(g, m, (440, 470), (570, 620), 112, 158); d = D[2]            # the hand closes over the end of the pen
    d.line(q((440, 470), (570, 620)), fill=0, width=224 * K); d.ellipse([328 * K, 358 * K, 552 * K, 582 * K], fill=0)
    for i, (a, b) in enumerate((((400, 250), (270, 300)), ((470, 330), (322, 372)), ((520, 420), (380, 452)), ((250, 420), (330, 520)))):
        cap(g, m, a, b, 46, 172); d = D[2]; r = 46 * K
        d.line(q(a, b), fill=0, width=2 * r); [d.ellipse([x * K - r, y * K - r, x * K + r, y * K + r], fill=0) for x, y in (a, b)]
finish(*shade((900, 1000), pen), 'pen', (900, 1000), col)

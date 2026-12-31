"""Hình của video 1. Mới có cảnh cái bàn, chờ duyệt nét vẽ rồi vẽ tiếp."""
from art import *
W, H = 1920, 1080
def gym(s):
    s.to([(-40, -40), (1960, -40), (1960, 900), (-40, 900)], VANG); s.gach([(-10, 0), (170, 0), (120, 760), (-10, 760)], 2.1, 26, 3)
    for a, b in ((300, 90), (1180, 80), (1130, 520), (520, 300), (1830, 560)): s.l([(a, b), (a + 76, b - 5)], 2.6)
    s.h([(250, 130), (520, 118), (530, 470), (258, 482)], 5, mau=KEM); s.chu('FIGHT', 388, 156, 52, 6.4); s.chu('NIGHT', 388, 232, 52, 6.4); s.h([(280, 312), (500, 304), (504, 380), (284, 388)], 4, mau=DO); s.chu('TONIGHT', 392, 328, 30, 4); s.chu('NO REFUNDS', 392, 420, 22, 3)
    s.n([(1822, -10), (1820, 60)], 6); s.h([(1742, 60), (1900, 54), (1912, 420), (1882, 470), (1762, 474), (1734, 424)], 6, mau=DO); s.h([(1740, 180), (1906, 174), (1908, 226), (1738, 232)], 4, mau=DEN); s.gach([(1746, 330), (1904, 324), (1892, 462), (1758, 466)], 2.2, 18, 3)
def table(s):
    s.h([(-30, 800), (900, 786), (1950, 802), (1950, 1120), (-30, 1120)], 6, mau=NGOC); s.n([(-20, 846), (900, 832), (1940, 848)], 4); s.gach([(-10, 1010), (1930, 1010), (1930, 1090), (-10, 1090)], 2., 26, 3)
def pile(s): cash(s, 960, 850, 9, 270); tag(s, '$100,000', 960, 752, 58)
def gloves(s): glove(s, 420, 730, 1.05); glove(s, 570, 770, 1.05, -1)
def hands(s):
    arm(s, (1108, 640), (1470, 640), 46, DEN); arm(s, (1136, 856), (1580, 1130), 50, KEM); arm(s, (812, 836), (560, 1130), 50, DO); arm(s, (1010, 486), (1210, -60), 46, NGOCD)
def tie(s): s.h([(200, 10), (250, 6), (240, 44), (212, 46)], 4, mau=DEN); s.h([(212, 46), (240, 44), (262, 190), (228, 226), (194, 192)], 4, mau=DO)
def cap(s): s.h([(20, 90), (330, 70), (400, 92), (396, 112), (24, 122)], 5, mau=DEN); s.h([(70, 92), (84, 14), (290, 0), (312, 76)], 5, mau=DEN); s.h([(76, 66), (306, 48), (311, 76), (72, 94)], 4, mau=DO)
@nho
def L(name, w=W, h=H, solid=False): return layer(globals()[name], 6, w, h, solid)
def draw(line, t, size):
    im = np.zeros((H, W, 3), np.float32); im = paste(im, L('gym', solid=True), 0, 0)
    im = paste(im, dog(nhin=(-.8, .3), to=.6, lac=.1, mo=(.9, .9), may=(0, 10)), 1190, 190, .4, flip=False); im = paste(im, L('cap', 420, 140), 1366, 122, 1.0); im = paste(im, L('tie', 460, 240), 1390, 590, 1.0)
    im = paste(im, cat((.5, .9), 1.05, .4), 300, 170, .42); im = paste(im, L('table'), 0, 0); im = paste(im, L('gloves'), 0, 0); im = paste(im, L('pile'), 0, 0); im = paste(im, L('hands'), 0, 0)
    im = im.clip(0, 255).astype('uint8'); return im if tuple(size) == (W, H) else cv2.resize(im, tuple(size), interpolation=cv2.INTER_AREA)

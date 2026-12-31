"""Giọng đọc Kokoro (chạy trên máy). python3 voice.py videos/01-... [am_michael]"""
import functools, hashlib, json, re, sys
from pathlib import Path
import numpy as np, soundfile as sf
SR, GAP, CACHE = 48000, .35, Path.home() / '.cache/boxing-money'
ONE = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TEN = '_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()

def words(n):
    if n < 20: return ONE[n]
    if n < 100: return TEN[n // 10] + ('-' + ONE[n % 10] if n % 10 else '')
    for v, name in ((10 ** 9, 'billion'), (10 ** 6, 'million'), (1000, 'thousand'), (100, 'hundred')):
        if n >= v: return f'{words(n // v)} {name}' + (f' {words(n % v)}' if n % v else '')

def number(s):
    a, _, b = s.replace(',', '').partition('.'); return words(int(a)) + (' point ' + ' '.join(ONE[int(c)] for c in b) if b else '')

def year(s):
    n = int(s); a, b = divmod(n, 100)
    if 2000 <= n < 2010: return words(n)
    return words(a) + (' hundred' if not b else f' oh {ONE[b]}' if b < 10 else ' ' + words(b))

def spoken(text):
    N = r'(\d[\d,]*(?:\.\d+)?)(?<!,)'
    def money(m):
        n, big, adj = m[1], m[2], m[3]; w = number(n) + (f' {big}' if big else '')
        return f'{w} dollar{adj}' if adj else f"{w} dollar{'' if n == '1' and not big else 's'}"
    text = re.sub(r'\$' + N + r'(?: (thousand|million|billion))?( (?:purse|check|fight|bill)\b)?', money, text)
    text = re.sub(N + '%', lambda m: number(m[1]) + ' percent', text)
    text = re.sub(r'(?<![\d,.])(?:19|20)\d\d(?![\d,%])', lambda m: year(m[0]), text)
    return re.sub(N, lambda m: number(m[1]), text)

@functools.lru_cache(None)
def engine():
    from kokoro_onnx import Kokoro
    return Kokoro(str(CACHE / 'kokoro.onnx'), str(CACHE / 'voices.bin'))

def kokoro(text, voice):
    a, sr = engine().create(text, voice=voice, speed=.97, lang='en-us'); a = np.asarray(a, np.float64)
    loud = np.nonzero(abs(a) > .01)[0]; a = a[max(0, loud[0] - 400):loud[-1] + 1600] if len(loud) else a
    n = len(a) * SR // sr; f = np.fft.rfft(a); g = np.zeros(n // 2 + 1, complex); g[:len(f)] = f[:len(g)]; return np.fft.irfft(g, n) * n / len(a)

def saved(folder, text, voice):                                  # câu không đổi thì dùng lại, khỏi đọc lại
    f = folder / 'tmp' / f"{hashlib.sha1(f'{voice}|{text}'.encode()).hexdigest()}.npy"
    if not f.exists(): f.parent.mkdir(exist_ok=True); np.save(f, kokoro(text, voice))
    return np.load(f)

def narrate(folder, voice='am_michael', say=None):
    folder = Path(folder); say = say or (lambda text, v: saved(folder, text, v)); out, t, timing = [], 0., []
    for l in json.loads((folder / 'script.json').read_text()):
        a = say(spoken(l['en']), voice); d = len(a) / SR; timing.append({'id': l['id'], 'start': round(t, 4), 'end': round(t + d, 4)})
        gap = np.zeros(int((GAP + l.get('pause', 0)) * SR)); out += [a, gap]; t += d + len(gap) / SR
    x = np.concatenate(out); x = x / max(1., abs(x).max() / .97); sf.write(folder / 'voice.wav', x, SR); (folder / 'timing.json').write_text(json.dumps(timing, indent=1)); return timing

if __name__ == '__main__': t = narrate(*sys.argv[1:]); print(f"{len(t)} câu, {t[-1]['end'] / 60:.2f} phút")

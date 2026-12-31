"""Ghép hình, phụ đề và giọng thành video. python3 stage.py videos/01-... 1920 1080"""
import functools, importlib.util, json, subprocess, sys, tempfile
from multiprocessing import Pool
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE / 'ink')]
FPS, POSE = 24, 12                                               # 24 hình/giây, nét vẽ đổi 12 lần/giây

@functools.lru_cache(None)
def font(z): return ImageFont.truetype(str(HERE / 'fonts/BeVietnamPro-ExtraBold.ttf'), z)

def wrap(text, z, width):
    rows = ['']
    for w in text.split(' '):
        if rows[-1] and font(z).getlength(rows[-1] + ' ' + w) > width: rows.append(w)
        else: rows[-1] = (rows[-1] + ' ' + w).strip()
    return rows

def captions(script, timing, size):
    W, H = size; z = round(min(W, H) * (.044 if W > H else .055)); room = W * .86; out = []; text = {l['id']: l['en'] for l in script}
    for t in timing:
        rows = wrap(text[t['id']], z, room); parts = ['\n'.join(rows[i:i + 2]) for i in range(0, len(rows), 2)]; n = sum(map(len, parts)); at = t['start']
        for i, p in enumerate(parts):
            end = t['end'] if i == len(parts) - 1 else at + (t['end'] - t['start']) * len(p) / n; w = max(font(z).getlength(r) for r in p.split('\n')); h = z * 1.25 * (p.count('\n') + 1); b = H * (.94 if W > H else .8)
            out.append({'start': at, 'end': end, 'text': p, 'size': z, 'box': [W / 2 - w / 2, b - h, W / 2 + w / 2, b]}); at = end
    return out

def stamp(im, c):                                                # chữ trắng viền đen
    p = Image.fromarray(im); d = ImageDraw.Draw(p); z = c['size']
    for i, r in enumerate(c['text'].split('\n')): d.text((im.shape[1] / 2, c['box'][1] + i * z * 1.25), r, font=font(z), fill='white', anchor='ma', stroke_width=max(2, z // 9), stroke_fill=(12, 12, 12))
    return np.asarray(p)

@functools.lru_cache(None)
def scenes(folder):
    s = importlib.util.spec_from_file_location('scenes', Path(folder) / 'scenes.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

def still(folder, line, t, size): return np.asarray(scenes(str(folder)).draw(line, t, size))

def part(job):
    folder, size, a, b, timing, caps, out = job; cv2.setNumThreads(1); W, H = size
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-threads', '1', out], stdin=subprocess.PIPE); key = im = None
    for f in range(a, b):
        t = f / FPS; l = next((x for x in reversed(timing) if x['start'] <= t), timing[0]); c = next((x for x in caps if x['start'] <= t < x['end']), None); k = (l['id'], int((t - l['start']) * POSE), c and c['start'])
        if k != key: key = k; im = still(folder, l['id'], k[1] / POSE, size); im = stamp(im, c) if c else im
        p.stdin.write(im.tobytes())
    p.stdin.close()
    if p.wait(): raise RuntimeError(out)
    return out

def render(folder, size, music=None, workers=4):
    folder = Path(folder); script, timing = (json.loads((folder / n).read_text()) for n in ('script.json', 'timing.json')); size = tuple(size); caps = captions(script, timing, size)
    sec = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(folder / 'voice.wav')])); n = round(sec * FPS); out = folder / 'final.mp4'
    with tempfile.TemporaryDirectory() as d:
        step = max(1, min(FPS * 12, -(-n // workers))); jobs = [(str(folder), size, a, min(a + step, n), timing, caps, f'{d}/{i:04}.mp4') for i, a in enumerate(range(0, n, step))]
        with Pool(workers) as p: files = p.map(part, jobs, 1)
        (Path(d) / 'l.txt').write_text(''.join(f"file '{f}'\n" for f in files))
        snd = ['-i', str(folder / 'voice.wav')] + (['-stream_loop', '-1', '-i', str(music)] if music else []); mix = ('[1:a][2:a]amix=inputs=2:duration=first:normalize=0,' if music else '[1:a]') + 'loudnorm=I=-14:TP=-1.5:LRA=11[a]'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{d}/l.txt', *snd, '-filter_complex', mix, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(n / FPS), '-movflags', '+faststart', str(out)], check=True)
    return out

if __name__ == '__main__': print(render(sys.argv[1], (int(sys.argv[2]), int(sys.argv[3])), *sys.argv[4:]))

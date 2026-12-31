"""Ghép hình, phụ đề và giọng thành video. python3 stage.py videos/01-... 1920 1080"""
import functools, importlib.util, json, re, subprocess, sys, tempfile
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

def captions(script, timing, size):                             # mỗi lần một dòng, không lộ câu sau
    W, H = size; z = round(min(W, H) * (.056 if W > H else .055)); room = W * (.62 if W > H else .86); out = []; text = {l['id']: l['en'] for l in script}
    for t in timing:
        parts = []
        for q in re.split(r'(?<=[.?!:]) ', text[t['id']]):
            w = font(z).getlength(q); rows = wrap(q, z, room if w <= room else max(room * .5, w / -(-w // room) * 1.12)); parts += rows
        n = sum(map(len, parts)); at = t['start']
        for i, p in enumerate(parts):
            end = t['end'] if i == len(parts) - 1 else at + (t['end'] - t['start']) * len(p) / n; w = font(z).getlength(p); b = H * (.94 if W > H else .8)
            out.append({'start': at, 'end': end, 'text': p, 'size': z, 'box': [W / 2 - w / 2, b - z * 1.25, W / 2 + w / 2, b]}); at = end
    return out

def loud(p): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-hide_banner', '-i', str(p), '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
def level(a, b, to=-14.):                                        # đưa tiếng về -14 LUFS, đỉnh không quá -1.5 dB
    g = to - loud(a)
    for _ in range(3):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(a), '-af', f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.84:level=false:attack=3:release=60,aresample=48000', str(b)], check=True); d = to - loud(b)
        if abs(d) < .3: break
        g += d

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
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', '-threads', '1', out], stdin=subprocess.PIPE); key = im = None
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
        mix = ['-i', str(folder / 'voice.wav')] + (['-stream_loop', '-1', '-i', str(music), '-filter_complex', '[0:a][1:a]amix=inputs=2:duration=first:normalize=0'] if music else [])
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *mix, '-ar', '48000', '-ac', '2', f'{d}/a.wav'], check=True); level(f'{d}/a.wav', f'{d}/b.wav')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{d}/l.txt', '-i', f'{d}/b.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(n / FPS), '-movflags', '+faststart', str(out)], check=True)
    return out

if __name__ == '__main__': print(render(sys.argv[1], (int(sys.argv[2]), int(sys.argv[3])), *sys.argv[4:]))

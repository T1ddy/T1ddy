import json, subprocess
import numpy as np, soundfile as sf, pytest
from stage import captions, render
SCENE = 'import numpy as np\ndef draw(line, t, size): return np.full((size[1], size[0], 3), 200, "uint8")\n'
LONG = 'Then the sanctioning body, for the honor of holding an extraordinarily uncharacteristically heavy championship belt, takes another three percent of everything he made.'

def probe(p, sel, key): return subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', sel, '-show_entries', f'stream={key}', '-of', 'csv=p=0', str(p)], text=True).strip().strip(',')

@pytest.mark.parametrize('size', [(640, 360), (360, 640)])
def test_render(video, size):
    s = [{'id': 'a', 'en': 'Hello there.', 'vi': 'x', 'facts': []}, {'id': 'b', 'en': LONG, 'vi': 'x', 'facts': []}]; d = video(s)
    (d / 'scenes.py').write_text(SCENE); (d / 'timing.json').write_text(json.dumps([{'id': 'a', 'start': 0, 'end': 1}, {'id': 'b', 'start': 1.35, 'end': 3}])); sf.write(d / 'voice.wav', np.zeros(int(3.4 * 48000)) + .01, 48000)
    p = render(d, size)
    assert probe(p, 'v', 'width,height') == f'{size[0]},{size[1]}' and probe(p, 'v', 'r_frame_rate') == '24/1' and probe(p, 'v', 'codec_name') == 'h264' and probe(p, 'a', 'codec_name') == 'aac'
    assert abs(float(probe(p, 'v', 'duration')) - float(probe(p, 'a', 'duration'))) < .1

@pytest.mark.parametrize('size', [(1920, 1080), (1080, 1920)])
def test_captions_stay_inside(size):
    c = captions([{'id': 'a', 'en': LONG}], [{'id': 'a', 'start': 0, 'end': 8}], size); W, H = size
    assert ' '.join(x['text'].replace('\n', ' ') for x in c) == LONG
    for x in c: l, t, r, b = x['box']; assert l >= .05 * W and r <= .95 * W and t >= .05 * H and b <= .95 * H
    assert all(abs(a['end'] - b['start']) < 1e-6 for a, b in zip(c, c[1:])) and c[-1]['end'] == 8

def test_captions_do_not_spoil_the_next_sentence():
    c = captions([{'id': 'a', 'en': 'A good accountant could shave that down. A bad one could make it a documentary.'}], [{'id': 'a', 'start': 0, 'end': 5}], (1920, 1080))
    assert all(not ('down.' in x['text'] and 'documentary' in x['text']) for x in c) and all('\n' not in x['text'] for x in c)

def test_captions_keep_numbers_whole():
    c = captions([{'id': 'a', 'en': "That's 15.3% of $39,500. Yes."}], [{'id': 'a', 'start': 0, 'end': 5}], (1920, 1080)); assert [x['text'] for x in c] == ["That's 15.3% of $39,500.", 'Yes.']

def test_loudness_hits_youtube_level(tmp_path):
    import re
    from stage import level
    t = np.arange(12 * 48000) / 48000; x = np.sin(2 * np.pi * 220 * t) * .05 * (np.sin(2 * np.pi * 3 * t) > 0); x[::24000] = .8; sf.write(tmp_path / 'a.wav', x, 48000); level(tmp_path / 'a.wav', tmp_path / 'b.wav')
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(tmp_path / 'b.wav'), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; assert abs(float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]) + 14) < .6 and float(re.findall(r'Peak:\s+(-?[\d.]+)', e)[-1]) <= -.9

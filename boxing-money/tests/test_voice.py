import json
import numpy as np, soundfile as sf, pytest
from voice import spoken, narrate, SR

@pytest.mark.parametrize('a,b', [('$1.1 million', 'one point one million dollars'), ('35%', 'thirty-five percent'), ('$50,000', 'fifty thousand dollars'),
    ('$100,000 purse', 'one hundred thousand dollar purse'), ('$760', 'seven hundred sixty dollars'), ('in 2026.', 'in twenty twenty-six.'), ('15.3%', 'fifteen point three percent'), ('$2 million', 'two million dollars'), ('$1', 'one dollar'), ('8 weeks', 'eight weeks'), ('2005', 'two thousand five')])
def test_spoken(a, b): assert spoken(a) == b

def test_lines_do_not_overlap_or_clip(video):
    d = video([{'id': i, 'en': 'x' * 9, 'vi': 'x', 'facts': []} for i in 'abc'])
    t = narrate(d, 'am_michael', say=lambda text, voice: np.sin(np.arange(SR) / 9) * 1.6)
    assert [x['id'] for x in t] == ['a', 'b', 'c'] and t == json.loads((d / 'timing.json').read_text())
    assert all(b['start'] >= a['end'] + .3 for a, b in zip(t, t[1:]))
    a, sr = sf.read(d / 'voice.wav')
    assert sr == SR and abs(a).max() <= 1 and len(a) / sr >= t[-1]['end']
def test_unchanged_line_is_not_spoken_again(video, monkeypatch, tmp_path):
    import voice
    n = []; monkeypatch.setattr(voice, 'kokoro', lambda text, v: n.append(text) or np.ones(SR // 10) * .5); d = video([{'id': 'a', 'en': 'One.', 'vi': 'x', 'facts': []}])
    voice.narrate(d); voice.narrate(d); assert n == ['One.']
    voice.narrate(d, 'bm_george'); assert len(n) == 2

import json
from publish import approve, is_approved, description

def test_approval_is_for_one_exact_file(tmp_path):
    (tmp_path / 'final.mp4').write_bytes(b'abc'); assert not is_approved(tmp_path)
    approve(tmp_path); assert is_approved(tmp_path)
    (tmp_path / 'final.mp4').write_bytes(b'abd'); assert not is_approved(tmp_path)
def test_no_video_is_not_approved(tmp_path): assert not is_approved(tmp_path)
def test_description_lists_each_source_once(video):
    u, v = 'https://a.com/x', 'https://b.com/y'
    d = video([], {'f': {'value': '1', 'sources': [u, v]}, 'g': {'value': '2', 'sources': [u]}, 'h': {'value': '3', 'sources': [], 'example': True, 'note': 'n'}}); (d / 'meta.json').write_text(json.dumps({'description': 'Hi.'}))
    t = description(d); assert t.startswith('Hi.') and t.count(u) == 1 and t.count(v) == 1

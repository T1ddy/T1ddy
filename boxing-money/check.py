"""Soát kịch bản: mỗi con số phải có nguồn. python3 check.py videos/01-..."""
import json, re, sys
from pathlib import Path
from urllib.parse import urlparse
NUM = re.compile(r'\$?\d+(?:,\d{3})*(?:\.\d+)?%?')

def domain(url):
    p = (urlparse(url).hostname or '').split('.')
    return '.'.join(p[-3:] if len(p) > 2 and len(p[-1]) == 2 and p[-2] in ('co', 'com', 'org', 'gov', 'net') else p[-2:])

def check(folder):
    folder = Path(folder); script = json.loads((folder / 'script.json').read_text()); facts = json.loads((folder / 'facts.json').read_text()); err = []
    for l in script:
        if not l.get('vi', '').strip(): err.append(f"{l['id']}: thiếu bản dịch")
        miss = [f for f in l.get('facts', []) if f not in facts]
        if miss: err.append(f"{l['id']}: không có mục {miss} trong facts.json")
        have = {n for f in l.get('facts', []) if f in facts for n in NUM.findall(facts[f]['value'])}
        lost = [n for n in NUM.findall(l['en']) if n not in have]
        if lost: err.append(f"{l['id']}: số chưa có nguồn: {', '.join(lost)}")
    for k, f in facts.items():
        if f.get('example'):
            if not f.get('note'): err.append(f'{k}: số ví dụ phải ghi cách tính')
        elif not f['sources'] or (not f.get('primary') and len({domain(u) for u in f['sources']}) < 2): err.append(f'{k}: cần 2 trang khác nhau hoặc 1 tài liệu gốc')
    return err

if __name__ == '__main__':
    e = check(sys.argv[1]); print('\n'.join(e) or 'OK'); sys.exit(bool(e))

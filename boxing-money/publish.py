"""Khóa duyệt: chỉ đúng file đã duyệt mới được đăng. Bản thân file này không đăng gì."""
import hashlib, json
from pathlib import Path

def digest(folder): return hashlib.sha256((Path(folder) / 'final.mp4').read_bytes()).hexdigest()
def approve(folder): (Path(folder) / 'approved.json').write_text(json.dumps({'sha256': digest(folder)}))
def is_approved(folder):
    f = Path(folder); return (f / 'final.mp4').exists() and (f / 'approved.json').exists() and json.loads((f / 'approved.json').read_text())['sha256'] == digest(f)
def description(folder):
    f = Path(folder); urls = dict.fromkeys(u for x in json.loads((f / 'facts.json').read_text()).values() for u in x['sources'])
    return json.loads((f / 'meta.json').read_text())['description'] + '\n\nSources:\n' + '\n'.join(urls)

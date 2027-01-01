import json, pathlib, sys
import pytest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

@pytest.fixture
def video(tmp_path):
    def make(script, facts=None):
        (tmp_path / 'script.json').write_text(json.dumps(script))
        (tmp_path / 'facts.json').write_text(json.dumps(facts or {}))
        return tmp_path
    return make

import json
import subprocess
import sys
from pathlib import Path
import pytest
from tools import drift_check
ROOT = Path(__file__).resolve().parents[2]
def call(*args):
    return subprocess.run(['git', *args], check=True, capture_output=True, text=True).stdout.strip()
def write(path, text):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding='utf-8', newline='\n')
def commit():
    call('add', '-A')
    call('commit', '-qm', 'fixture')
    return call('rev-parse', 'HEAD')
def init_repo(path, monkeypatch):
    path.mkdir()
    monkeypatch.chdir(path)
    call('init', '-q')
    call('config', 'user.name', 'fixture')
    call('config', 'user.email', 'fixture@localhost')
    write('00_brief/BRIEF.md', '## Không làm\n- Never one\n- Never two\n')
    write('01_plan/PLAN.md', '## CYC-01\n- TK-0001 | example\n')
    write('04_control/gates/PLAN_GO.md', 'go\n')
    write('02_work/cycles/CYC-01.md', '- TK-0001 | run: none | outcome: BLOCKED\n')
    write('harness/VERSION', '1.0.0\n')
    write('04_control/risks/RSK-0001_a.md', '---\nid: RSK-0001\ntitle: Risk title\n---\n## Status (newest first)\n- 2026-01-01 | OPEN | level: HIGH | owner: OWNER\n')
    for n in (1, 3):
        write(f'04_control/decisions/DEC-{n:04d}_a.md', f'---\nid: DEC-{n:04d}\ntitle: Decision {n}\n---\n## Status (newest first)\n- 2026-01-01 | ACTIVE\n')
    write('04_control/STATE.md', 'PHASE: EXECUTE\nCYCLE: CYC-01\n### 2. Open risks\n- RSK-0001 | OPEN | HIGH | owner: OWNER | Risk title\n### 3. Recent decisions\n- DEC-0003 | ACTIVE | Decision 3\n- DEC-0001 | ACTIVE | Decision 1\n### 5. Never do\n- Never one\n- Never two\n')
    return commit()
def finding(items, code, path=None):
    return any(x['code'] == code and (path is None or x['path'] == path) for x in items)
def changed(path, old, new):
    p = Path(path)
    text = p.read_text(encoding='utf-8')
    assert old in text
    p.write_text(text.replace(old, new), encoding='utf-8', newline='\n')
    commit()
def test_drift_matrix(tmp_path, monkeypatch):
    base = init_repo(tmp_path / 'repo', monkeypatch)
    assert drift_check.check(base, open_lead=0) == []
    assert drift_check.check(base, open_lead=1) == []
    assert finding(drift_check.check(base, open_lead=2), 'OPEN_LEAD')
    assert drift_check.check(base)[0]['level'] == 'WARN'
    state = '04_control/STATE.md'
    variants = [('PHASE: EXECUTE', 'PHASE: PLAN', 'PHASE'), ('CYCLE: CYC-01', 'CYCLE: CYC-02', 'CYCLE'), ('RSK-0001 | OPEN', 'RSK-9999 | OPEN', 'RSK-0001'), ('RSK-0001 | OPEN', 'RSK-0001 | MITIGATING', 'RSK-0001'), ('OPEN | HIGH', 'OPEN | LOW', 'RSK-0001'), ('owner: OWNER', 'owner: LEAD', 'RSK-0001'), ('Risk title', 'Wrong title', 'RSK-0001'), ('- RSK-0001 | OPEN | HIGH | owner: OWNER | Risk title\n', '', 'RSK-0001'), ('DEC-0003 | ACTIVE', 'DEC-9999 | ACTIVE', 'DEC-0003'), ('DEC-0003 | ACTIVE', 'DEC-0003 | RETIRED', 'DEC-0003'), ('Decision 3', 'Wrong title', 'DEC-0003'), ('- DEC-0003 | ACTIVE | Decision 3\n', '', 'DEC-0003'), ('- DEC-0003 | ACTIVE | Decision 3\n- DEC-0001 | ACTIVE | Decision 1', '- DEC-0001 | ACTIVE | Decision 1\n- DEC-0003 | ACTIVE | Decision 3', 'section 3'), ('- Never two\n', '', 'section 5'), ('- Never two\n', '- Never two\n- Extra\n', 'section 5')]
    original = Path(state).read_text(encoding='utf-8')
    for old, new, obj in variants:
        write(state, original.replace(old, new))
        commit()
        assert finding(drift_check.check(base, open_lead=0), 'C6', obj)
    write(state, original)
    commit()
    assert not finding(drift_check.check(base, open_lead=0), 'C6')
    write('02_work/cycles/CYC-01.md', '- TK-0001 | run: R1 | outcome: DONE\n')
    write('04_control/MODEL_MATRIX.md', 'CYC-01 | REVIEWER | assigned\n')
    write(state, original.replace('PHASE: EXECUTE', 'PHASE: VERIFY'))
    commit()
    assert not finding(drift_check.check(base, open_lead=0), 'C6', 'PHASE')
    Path('04_control/MODEL_MATRIX.md').unlink()
    commit()
    assert finding(drift_check.check(base, open_lead=0), 'C6_UNKNOWN', 'PHASE')
    write('02_work/cycles/CYC-01.md', '- TK-0001 | run: none | outcome: BLOCKED\n')
    write(state, original)
    commit()
    write('04_control/decisions/DEC-0004_a.md', '---\nid: DEC-0004\ntitle: New\n---\n## Status (newest first)\n- 2026-01-01 | RETIRED\n')
    commit()
    assert not finding(drift_check.check(base, open_lead=0), 'DEC')
    write('04_control/decisions/DEC-0006_a.md', '---\nid: DEC-0006\ntitle: New\n---\n## Status (newest first)\n- 2026-01-01 | RETIRED\n')
    commit()
    assert finding(drift_check.check(base, open_lead=0), 'DEC')
    for value, branch, expected in [('1.0.1', '', False), ('bad', '', True), ('0.9.9', '', True), ('1.0.1', 'upgrade/1.0.1', False), ('1.0.2', 'upgrade/1.0.2', True)]:
        write('harness/VERSION', value + '\n')
        commit()
        assert finding(drift_check.check(base, branch=branch, open_lead=0), 'VERSION') == expected
    risk = '04_control/risks/RSK-0001_a.md'
    original_risk = Path(risk).read_text(encoding='utf-8')
    write(risk, original_risk + 'extra\n')
    commit()
    assert not finding(drift_check.check(base, open_lead=0), 'APPEND_ONLY', risk)
    write(risk, original_risk.replace('Risk title', 'Changed'))
    commit()
    assert finding(drift_check.check(base, open_lead=0), 'APPEND_ONLY', risk)
    Path(risk).unlink()
    commit()
    assert finding(drift_check.check(base, open_lead=0), 'APPEND_ONLY', risk)
def test_clean_cli(tmp_path, monkeypatch):
    base = init_repo(tmp_path / 'repo', monkeypatch)
    p = subprocess.run([sys.executable, str(ROOT / 'tools/drift_check.py'), '--base', base, '--open-lead', '0', '--json'], capture_output=True, text=True)
    assert p.returncode == 0 and json.loads(p.stdout) == {'status': 'PASS', 'findings': []}
def test_validate_drift_and_readme(tmp_path, monkeypatch):
    base = init_repo(tmp_path / 'repo', monkeypatch)
    changed('04_control/STATE.md', 'Risk title', 'Wrong title')
    p = subprocess.run([sys.executable, str(ROOT / 'tools/validate.py'), '--base', base, '--drift', '--open-lead', '0', '--json'], capture_output=True, text=True)
    issues = json.loads(p.stdout)['issues']
    assert p.returncode == 0 and finding(issues, 'C6', 'RSK-0001')
    assert '### `tools/drift_check.py`' in (ROOT / 'tools/README.md').read_text(encoding='utf-8')

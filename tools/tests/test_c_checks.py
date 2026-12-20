import importlib.util
import os
import subprocess
from pathlib import Path
import pytest
from ruamel.yaml import YAML
ROOT = Path(__file__).resolve().parents[2]
def load_module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'tools' / f'{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
c = load_module('c_checks')
validate = load_module('validate')
LEDGER = '---\nschema: 1\nid: DEC-0999\n---\n## Status (newest first)\n- 2026-12-01 | ACTIVE\n## Context\nA\nB\n'
def run(diff, old, new):
    return [i[0] for i in c.check(diff, old.get, new.get, YAML(typ='safe').load)]
def harness(version='1.1.4'):
    return {'harness/VERSION': version + '\n', 'harness/HARNESS.md': '| Phiên bản | 1.1.4 (x) |\n'}
def test_measure_uses_split():
    assert c.measure('a  b\nc\n') == {'lines': 2, 'words': 3}
def test_limits_match_harness_tree():
    text = (ROOT / 'harness/HARNESS.md').read_text(encoding='utf-8')
    missing = [label for _, _, _, label in c.LIMITS if label not in text]
    assert not missing, missing
def test_c7_new_file_over_limit_fails():
    path = '02_work/runs/TK-0999_R1_DONE.md'
    new = dict(harness(), **{path: 'x\n' * 46})
    assert run([('A', path)], {}, new) == ['C7']
def test_c7_old_file_outside_diff_passes():
    assert run([], {}, harness()) == []
def test_c7_lead_words():
    path = 'harness/rules/LEAD.md'
    assert run([('M', path)], {path: 'x'}, dict(harness(), **{path: 'w ' * 1300})) == []
    assert run([('M', path)], {path: 'x'}, dict(harness(), **{path: 'w ' * 1301})) == ['C7']
def test_c12_mismatch_fails():
    assert run([('M', 'harness/VERSION')], {}, harness('1.1.5')) == ['C12']
    assert run([], {}, harness('1.1.5')) == []
def test_c5_status_append_passes():
    path = '04_control/decisions/DEC-0999_x.md'
    new = LEDGER.replace('## Status (newest first)\n', '## Status (newest first)\n- 2026-12-02 | RETIRED\n')
    assert run([('M', path)], {path: LEDGER}, dict(harness(), **{path: new})) == []
def test_c5_edited_line_fails():
    path = '04_control/decisions/DEC-0999_x.md'
    assert run([('M', path)], {path: LEDGER}, dict(harness(), **{path: LEDGER.replace('A\n', 'A2\n')})) == ['C5']
def test_c5_deleted_line_fails():
    path = '04_control/decisions/DEC-0999_x.md'
    assert run([('M', path)], {path: LEDGER}, dict(harness(), **{path: LEDGER.replace('B\n', '')})) == ['C5']
def test_c5_status_line_not_under_heading_fails():
    path = '04_control/decisions/DEC-0999_x.md'
    assert run([('M', path)], {path: LEDGER}, dict(harness(), **{path: LEDGER + '- 2026-12-02 | RETIRED\n'})) == ['C5']
def test_c5_cold_move_requires_closing_state():
    path = '04_control/decisions/DEC-0999_x.md'
    cold = '04_control/decisions/superseded/DEC-0999_x.md'
    closed = LEDGER.replace('## Status (newest first)\n', '## Status (newest first)\n- 2026-12-02 | RETIRED\n')
    assert run([('D', path), ('A', cold)], {path: LEDGER}, dict(harness(), **{cold: closed})) == []
    assert run([('D', path), ('A', cold)], {path: LEDGER}, dict(harness(), **{cold: LEDGER})) == ['C5']
    assert run([('D', path)], {path: LEDGER}, harness()) == ['C5']
def test_c13_yaml_comment_and_unknown_key_fail():
    path = '04_control/decisions/DEC-0999_x.md'
    schema = '{"properties": {"schema": {}, "id": {}}}'
    base = dict(harness(), **{'harness/schemas/decision.schema.json': schema})
    assert run([('A', path)], {}, dict(base, **{path: LEDGER})) == []
    assert run([('A', path)], {}, dict(base, **{path: LEDGER.replace('id: DEC-0999', 'id: DEC-0999 # x')})) == ['C13']
    assert run([('A', path)], {}, dict(base, **{path: LEDGER.replace('id: DEC-0999', 'id: DEC-0999\nnote: x')})) == ['C13']
    assert run([('A', path)], {}, dict(base, **{path: LEDGER.replace('id: DEC-0999', 'id: "DEC-0999 #1"') + '<!-- ANCHOR: CONTEXT -->\n'})) == []
    other = dict(harness(), **{'harness/schemas/run.schema.json': schema})
    assert run([('A', path)], {}, dict(other, **{path: LEDGER})) == ['C13']
def test_c7_grandfather_only_status_lines():
    path = '05_memory/discussions/2026/DSC-20260101-x.md'
    old = LEDGER + 'x\n' * 40
    status = old.replace('## Status (newest first)\n', '## Status (newest first)\n- 2026-12-02 | E1 REJECTED\n')
    assert run([('M', path)], {path: old}, dict(harness(), **{path: status})) == []
    assert run([('M', path)], {path: old}, dict(harness(), **{path: old + 'y\n'})) == ['C7']
def test_c5_dsc_delete_fails():
    path = '05_memory/discussions/2026/DSC-20260101-x.md'
    assert run([('D', path)], {path: LEDGER}, harness()) == ['C5']
@pytest.fixture
def repo(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    def git(*args):
        return subprocess.run(['git', *args], check=True, capture_output=True, text=True).stdout.strip()
    git('init', '-q')
    git('config', 'user.email', 'tester@localhost')
    git('config', 'user.name', 'tester')
    (tmp_path / 'harness').mkdir()
    (tmp_path / 'harness/VERSION').write_text('1.1.4\n', encoding='utf-8')
    (tmp_path / 'harness/HARNESS.md').write_text('| Phiên bản | 1.1.4 (x) |\n', encoding='utf-8')
    git('add', '.')
    git('commit', '-qm', 'base')
    return git
def test_validate_reports_c5_and_c7(repo, tmp_path):
    path = tmp_path / '04_control/decisions/DEC-0999_x.md'
    path.parent.mkdir(parents=True)
    path.write_text(LEDGER, encoding='utf-8')
    repo('add', '.')
    repo('commit', '-qm', 'ledger')
    base = repo('rev-parse', 'HEAD')
    path.write_text(LEDGER.replace('A\n', 'A2\n'), encoding='utf-8')
    run_path = tmp_path / '02_work/runs/TK-0999_R1_DONE.md'
    run_path.parent.mkdir(parents=True)
    run_path.write_text('x\n' * 46, encoding='utf-8')
    repo('add', '.')
    repo('commit', '-qm', 'change')
    found = {(i['code'], i['path']) for i in validate.check(base)}
    assert ('C5', '04_control/decisions/DEC-0999_x.md') in found
    assert ('C7', '02_work/runs/TK-0999_R1_DONE.md') in found
def test_validate_reports_c12(repo, tmp_path):
    base = repo('rev-parse', 'HEAD')
    (tmp_path / 'harness/VERSION').write_text('1.1.5\n', encoding='utf-8')
    repo('commit', '-qam', 'bump')
    assert 'C12' in {i['code'] for i in validate.check(base)}

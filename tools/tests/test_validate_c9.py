import json
import os
import subprocess
import pytest
from tools import validate
def git(*args, day='2026-11-10'):
    stamp = f'{day}T12:00:00+00:00'
    env = dict(os.environ, GIT_AUTHOR_DATE=stamp, GIT_COMMITTER_DATE=stamp)
    return subprocess.run(['git', *args], env=env, check=True, capture_output=True, text=True).stdout.strip()
def dec(*lines):
    return '---\nschema: 1\n---\n## Status (newest first)\n' + ''.join(f'- {x}\n' for x in lines) + '<!-- ANCHOR: CONTEXT -->\n## Context\n<!-- END: CONTEXT -->\n'
def task(origin, constraints=(), goal='abc'):
    return f'---\nschema: 1\norigin: {origin}\ngoal: {goal}\nconstraints: {json.dumps(list(constraints))}\n---\n'
def cycle(*rows):
    return '---\nid: CYC-01\n---\n<!-- ANCHOR: TASKS -->\n## Tasks\n' + ''.join(f'- {t} | run: R1 | outcome: {o}\n' for t, o in rows) + '<!-- END: TASKS -->\n'
class Repo:
    def __init__(self, root):
        self.root = root
    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('w', encoding='utf-8', newline='\n') as stream:
            stream.write(text)
    def move(self, old, new):
        (self.root / new).parent.mkdir(parents=True, exist_ok=True)
        git('mv', old, new)
    def commit(self, day='2026-11-30'):
        git('add', '-A')
        git('commit', '-qm', day, day=day)
        return git('rev-parse', 'HEAD')
@pytest.fixture
def repo(tmp_path, monkeypatch):
    root = tmp_path / 'repo'
    root.mkdir()
    monkeypatch.chdir(root)
    git('init', '-q')
    for key, value in (('user.name', 'tester'), ('user.email', 'tester'), ('core.autocrlf', 'false'), ('commit.gpgsign', 'false')):
        git('config', key, value)
    r = Repo(root)
    r.write('04_control/decisions/DEC-0001_a.md', dec('2026-11-01 | ACTIVE'))
    r.write('04_control/decisions/superseded/DEC-0002_b.md', dec('2026-11-15 | RETIRED', '2026-11-01 | ACTIVE'))
    r.write('04_control/decisions/superseded/DEC-0003_c.md', dec('2026-11-05 | SUPERSEDED_BY DEC-0001', '2026-11-01 | ACTIVE'))
    r.write('01_plan/PLAN.md', '---\nschema: 1\nbased_on: [DEC-0001]\n---\n<!-- ANCHOR: CYC_01 -->\n## CYC-01\n<!-- END: CYC_01 -->\n')
    r.write('02_work/cycles/CYC-01.md', cycle(('TK-0001', 'DONE'), ('TK-0002', 'CANCELLED')))
    r.write('02_work/tasks/CYC-01/TK-0001.md', task('DEC-0002'))
    r.write('02_work/tasks/CYC-01/TK-0002.md', task('DEC-0002', ['see DEC-0003']))
    r.write('02_work/tasks/CYC-01/TK-0003.md', task('01_plan/PLAN.md#CYC_01', ['keep DEC-0001']))
    return r
def rules(base):
    return [(i['rule'], i['level'], i['path']) for i in validate.c9(base)]
def run_main(capsys, base, *extra):
    code = validate.main(['--base', base, *extra])
    return code, capsys.readouterr().out
def test_t01_open_task_active_origin_passes(repo, capsys):
    base = repo.commit('2026-11-10')
    repo.write('02_work/tasks/CYC-01/TK-0004.md', task('DEC-0001#CONTEXT', ['follow DEC-0001']))
    repo.commit()
    assert rules(base) == []
    code, out = run_main(capsys, base, '--json')
    assert code == 0 and json.loads(out)['c9'] == 'PASS' and json.loads(out)['status'] == 'PASS'
def test_t02_open_task_retired_origin_fails(repo):
    base = repo.commit('2026-11-10')
    repo.write('02_work/tasks/CYC-01/TK-0004.md', task('DEC-0002'))
    repo.commit()
    assert rules(base) == [('R1', 'FAIL', '02_work/tasks/CYC-01/TK-0004.md')]
@pytest.mark.parametrize(('code', 'rule'), [('DEC-0003', 'R1'), ('DEC-0009', 'R5')])
def test_t03_open_task_superseded_or_missing_constraint_fails(repo, code, rule):
    base = repo.commit('2026-11-10')
    repo.write('02_work/tasks/CYC-01/TK-0004.md', task('DEC-0001', [f'obey {code}']))
    repo.commit()
    assert rules(base) == [(rule, 'FAIL', '02_work/tasks/CYC-01/TK-0004.md')]
@pytest.mark.parametrize(('outcome', 'expected'), [('DONE', []), ('CANCELLED', []), ('BLOCKED', [('R1', 'FAIL', '02_work/tasks/CYC-01/TK-0001.md')])])
def test_t04_t05_closed_untouched_not_graded(repo, outcome, expected):
    repo.write('02_work/cycles/CYC-01.md', cycle(('TK-0001', outcome), ('TK-0002', 'CANCELLED')))
    base = repo.commit('2026-11-10')
    repo.write('notes.txt', 'unrelated\n')
    repo.commit()
    assert rules(base) == expected
@pytest.mark.parametrize(('created', 'expected'), [('2026-11-10', []), ('2026-11-20', [('R3', 'FAIL', '02_work/tasks/CYC-02/TK-0001.md')])])
def test_t06_t07_byte_rename_judged_on_creation_day(repo, created, expected):
    base = repo.commit(created)
    repo.move('02_work/tasks/CYC-01/TK-0001.md', '02_work/tasks/CYC-02/TK-0001.md')
    repo.commit()
    assert rules(base) == expected
def test_a1_dec_absent_on_creation_day_needs_review(repo):
    repo.write('04_control/decisions/DEC-0004_d.md', dec('2026-11-20 | ACTIVE'))
    repo.write('02_work/tasks/CYC-01/TK-0002.md', task('DEC-0002', ['see DEC-0004']))
    base = repo.commit('2026-11-10')
    repo.move('02_work/tasks/CYC-01/TK-0002.md', '02_work/tasks/CYC-02/TK-0002.md')
    repo.commit()
    assert rules(base) == [('R5', validate.REVIEW, '02_work/tasks/CYC-02/TK-0002.md')]
def test_a2_dec_added_after_creation_day_fails(repo, tmp_path, monkeypatch):
    repo.commit('2026-11-10')
    repo.write('04_control/decisions/DEC-0004_d.md', dec('2026-11-20 | ACTIVE'))
    repo.write('02_work/tasks/CYC-01/TK-0002.md', task('DEC-0002', ['see DEC-0004']))
    base = repo.commit('2026-11-20')
    repo.move('02_work/tasks/CYC-01/TK-0002.md', '02_work/tasks/CYC-02/TK-0002.md')
    repo.commit()
    assert rules(base) == [('R3', 'FAIL', '02_work/tasks/CYC-02/TK-0002.md')]
    clone = tmp_path / 'shallow'
    git('clone', '-q', '--depth', '2', repo.root.as_uri(), str(clone))
    monkeypatch.chdir(clone)
    assert rules(base) == [('R5', validate.REVIEW, '02_work/tasks/CYC-02/TK-0002.md')]
def test_a3_shallow_clone_still_grades_open_tasks(repo, tmp_path, monkeypatch):
    base = repo.commit('2026-11-10')
    repo.write('02_work/tasks/CYC-01/TK-0004.md', task('DEC-0002'))
    repo.write('02_work/tasks/CYC-01/TK-0005.md', task('DEC-0001', ['keep DEC-0001']))
    repo.commit()
    clone = tmp_path / 'shallow'
    git('clone', '-q', '--depth', '2', repo.root.as_uri(), str(clone))
    monkeypatch.chdir(clone)
    assert git('rev-parse', '--is-shallow-repository') == 'true'
    assert rules(base) == [('R1', 'FAIL', '02_work/tasks/CYC-01/TK-0004.md')]
def test_t08_one_character_edit_needs_review(repo):
    base = repo.commit('2026-11-10')
    repo.write('02_work/tasks/CYC-01/TK-0001.md', task('DEC-0002', goal='abd'))
    repo.commit()
    items = validate.c9(base)
    assert [(i['rule'], i['level']) for i in items] == [('R4', validate.REVIEW)] and items[0]['detail'].endswith('changed: goal')
def test_t09_rename_with_edit_needs_review(repo):
    base = repo.commit('2026-11-10')
    repo.move('02_work/tasks/CYC-01/TK-0002.md', '02_work/tasks/CYC-02/TK-0002.md')
    repo.write('02_work/tasks/CYC-02/TK-0002.md', task('DEC-0002', ['see DEC-0003'], goal='abd'))
    repo.commit()
    items = validate.c9(base)
    assert [(i['rule'], i['level']) for i in items] == [('R4', validate.REVIEW)] and items[0]['detail'].endswith('changed: goal, path')
def test_t10_same_day_status_needs_review(repo):
    base = repo.commit('2026-11-15')
    repo.move('02_work/tasks/CYC-01/TK-0001.md', '02_work/tasks/CYC-02/TK-0001.md')
    repo.commit()
    assert rules(base) == [('R5', validate.REVIEW, '02_work/tasks/CYC-02/TK-0001.md')]
def test_t11_missing_git_history_needs_review(repo, tmp_path, monkeypatch):
    base = repo.commit('2026-11-10')
    repo.move('02_work/tasks/CYC-01/TK-0001.md', '02_work/tasks/CYC-02/TK-0001.md')
    repo.commit()
    assert rules(base) == []
    clone = tmp_path / 'shallow'
    git('clone', '-q', '--depth', '2', repo.root.as_uri(), str(clone))
    monkeypatch.chdir(clone)
    assert rules(base) == [('R5', validate.REVIEW, '02_work/tasks/CYC-02/TK-0001.md')]
@pytest.mark.parametrize(('based', 'expected'), [('based_on: [DEC-0002]\n', [('R6', 'FAIL', '01_plan/PLAN.md')]), ('based_on: [DEC-0001]\n', []), ('based_on: []\n', [('R6', 'FAIL', '01_plan/PLAN.md')]), ('', [('R6', 'FAIL', '01_plan/PLAN.md')])])
def test_t12_plan_based_on_must_be_active(repo, based, expected):
    repo.write('01_plan/PLAN.md', f'---\nschema: 1\n{based}---\n<!-- ANCHOR: CYC_01 -->\n<!-- END: CYC_01 -->\n')
    base = repo.commit('2026-11-10')
    assert rules(base) == expected
def test_t13_review_item_is_not_pass(repo, capsys):
    base = repo.commit('2026-11-10')
    repo.write('02_work/tasks/CYC-01/TK-0001.md', task('DEC-0002', goal='abd'))
    repo.commit()
    code, out = run_main(capsys, base, '--json')
    data = json.loads(out)
    assert code == 1 and data['status'] == data['c9'] == validate.REVIEW
    code, out = run_main(capsys, base)
    assert code == 1 and out.splitlines()[:2] == [validate.REVIEW, f'C9 {validate.REVIEW}']

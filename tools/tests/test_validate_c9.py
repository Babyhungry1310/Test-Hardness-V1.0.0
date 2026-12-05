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

A, E = '<!-- ANCHOR: TASKS -->', '<!-- END: TASKS -->'
ROWS = '- TK-0001 | run: R1 | outcome: DONE\n- TK-0002 | run: R1 | outcome: CANCELLED\n'
BAD = {'thieu_end': A + '\n' + ROWS, 'lap_mo': A + '\n' + A + '\n' + ROWS + E + '\n', 'dao': E + '\n' + ROWS + A + '\n'}
@pytest.mark.parametrize('kind', BAD)
def test_n1_own_cycle_bad_markers_needs_review(repo, kind):
    repo.write('02_work/cycles/CYC-01.md', '---\nid: CYC-01\n---\n' + BAD[kind])
    base = repo.commit('2026-11-10')
    repo.write('notes.txt', 'x\n'); repo.commit()
    got = rules(base)
    assert sorted(got) == sorted([('R5', validate.REVIEW, f'02_work/tasks/CYC-01/TK-000{i}.md') for i in (1, 2, 3)])
def test_n2_own_cycle_missing_needs_review(repo):
    repo.write('02_work/tasks/CYC-02/TK-0005.md', task('DEC-0001'))
    base = repo.commit('2026-11-10')
    repo.write('notes.txt', 'x\n'); repo.commit()
    assert rules(base) == [('R5', validate.REVIEW, '02_work/tasks/CYC-02/TK-0005.md')]
def test_n3_renamed_from_bad_cycle_needs_review(repo):
    repo.write('02_work/cycles/CYC-01.md', '---\nid: CYC-01\n---\n' + BAD['dao'])
    base = repo.commit('2026-11-10')
    repo.move('02_work/tasks/CYC-01/TK-0001.md', '02_work/tasks/CYC-02/TK-0001.md'); repo.commit()
    assert ('R5', validate.REVIEW, '02_work/tasks/CYC-02/TK-0001.md') in rules(base)
def test_n4_other_bad_cycle_with_closed_row_needs_review(repo):
    repo.write('02_work/cycles/CYC-02.md', '---\nid: CYC-02\n---\n- TK-0003 | run: R1 | outcome: DONE\n')
    base = repo.commit('2026-11-10')
    repo.write('notes.txt', 'x\n'); repo.commit()
    assert rules(base) == [('R5', validate.REVIEW, '02_work/tasks/CYC-01/TK-0003.md')]
def test_n4b_id_only_in_notes_of_bad_cycle_is_silent(repo):
    repo.write('02_work/cycles/CYC-02.md', '---\nid: CYC-02\n---\nghi chu: xem TK-0003 | outcome: DONE sau\n')
    base = repo.commit('2026-11-10')
    repo.write('notes.txt', 'x\n'); repo.commit()
    assert rules(base) == []
INLINE = {'chu_truoc': 'x ' + A + '\n' + ROWS + E + '\n', 'chu_sau': A + '\n' + ROWS + E + ' x\n', 'cung_dong': A + E + '\n' + ROWS}
@pytest.mark.parametrize('kind', INLINE)
def test_n6_marker_sharing_a_line_is_invalid(repo, kind):
    repo.write('02_work/cycles/CYC-01.md', '---\nid: CYC-01\n---\n' + INLINE[kind])
    base = repo.commit('2026-11-10')
    repo.write('notes.txt', 'x\n'); repo.commit()
    assert sorted(rules(base)) == sorted([('R5', validate.REVIEW, f'02_work/tasks/CYC-01/TK-000{i}.md') for i in (1, 2, 3)])
def test_n5_reversed_markers_do_not_close_open_task(repo):
    repo.write('02_work/cycles/CYC-01.md', '---\nid: CYC-01\n---\n' + E + '\n- TK-0004 | run: R1 | outcome: DONE\n' + A + '\n' + ROWS + E + '\n')
    repo.write('02_work/tasks/CYC-01/TK-0004.md', task('DEC-0002'))
    base = repo.commit('2026-11-10')
    repo.write('notes.txt', 'x\n'); repo.commit()
    assert ('R5', validate.REVIEW, '02_work/tasks/CYC-01/TK-0004.md') in rules(base)
def test_p1_bad_cycle_without_related_task_is_silent(repo, capsys):
    repo.write('02_work/cycles/CYC-05.md', '---\nid: CYC-05\n---\n- TK-0099 | run: none | outcome: BLOCKED\n')
    base = repo.commit('2026-11-10')
    repo.write('notes.txt', 'x\n'); repo.commit()
    assert rules(base) == []
    assert validate.main(['--base', base, '--json']) == 0
def test_p2_new_task_in_new_cycle_is_graded_open(repo):
    base = repo.commit('2026-11-10')
    repo.write('02_work/tasks/CYC-09/TK-0007.md', task('DEC-0002')); repo.commit()
    assert rules(base) == [('R1', 'FAIL', '02_work/tasks/CYC-09/TK-0007.md')]
def test_p4_other_bad_cycle_not_mentioning_id_does_not_affect(repo):
    repo.write('02_work/cycles/CYC-02.md', '---\nid: CYC-02\n---\nkhong co ma task\n')
    base = repo.commit('2026-11-10')
    repo.move('02_work/tasks/CYC-01/TK-0001.md', '02_work/tasks/CYC-02/TK-0001.md'); repo.commit()
    assert rules(base) == []
def _rename_closed(repo, base):
    repo.move('02_work/tasks/CYC-01/TK-0001.md', '02_work/tasks/CYC-02/TK-0001.md'); repo.commit()
    return rules(base)
def test_c1_delete_and_readd_keeps_first_creation(repo):
    repo.commit('2026-11-10')
    repo.write('notes.txt', 'x\n'); repo.commit('2026-11-01')
    git('rm', '-q', '02_work/tasks/CYC-01/TK-0001.md'); repo.commit('2026-11-02')
    repo.write('02_work/tasks/CYC-01/TK-0001.md', task('DEC-0002')); base = repo.commit('2026-11-20')
    assert _rename_closed(repo, base) == []
def test_c2_two_branches_add_same_id_needs_review(repo):
    import os; os.remove('02_work/tasks/CYC-01/TK-0001.md'); repo.commit('2026-11-01')
    git('checkout', '-q', '-b', 'b1'); repo.write('02_work/tasks/CYC-01/TK-0001.md', task('DEC-0002')); repo.commit('2026-11-20')
    git('checkout', '-q', '-'); git('checkout', '-q', '-b', 'b2'); repo.write('02_work/tasks/CYC-01/TK-0001.md', task('DEC-0002')); repo.commit('2026-11-10')
    git('checkout', '-q', 'b1'); git('merge', '-q', '--no-ff', '--no-edit', 'b2', day='2026-11-21'); base = git('rev-parse', 'HEAD')
    assert _rename_closed(repo, base) == [('R5', validate.REVIEW, '02_work/tasks/CYC-02/TK-0001.md')]
def test_c3_non_monotonic_dates_use_ancestry_not_min_date(repo):
    repo.commit('2026-11-20')
    git('rm', '-q', '02_work/tasks/CYC-01/TK-0001.md'); repo.commit('2026-11-05')
    repo.write('02_work/tasks/CYC-01/TK-0001.md', task('DEC-0002')); base = repo.commit('2026-11-12')
    assert _rename_closed(repo, base) == [('R3', 'FAIL', '02_work/tasks/CYC-02/TK-0001.md')]
def _dec_added(repo, branches, status='2026-11-25'):
    repo.write('02_work/cycles/CYC-01.md', cycle(('TK-0001', 'DONE'), ('TK-0002', 'CANCELLED'), ('TK-0005', 'DONE')))
    repo.write('02_work/tasks/CYC-01/TK-0005.md', task('DEC-0004'))
    repo.commit('2026-11-10')
    body = f'---\nschema: 1\n---\n## Status (newest first)\n- {status} | ACTIVE\n'
    if branches:
        git('checkout', '-q', '-b', 'b1'); repo.write('04_control/decisions/DEC-0004_d.md', body); repo.commit('2026-11-21')
        git('checkout', '-q', '-'); git('checkout', '-q', '-b', 'b2'); repo.write('04_control/decisions/DEC-0004_d.md', body); repo.commit('2026-11-22')
        git('checkout', '-q', 'b1'); git('merge', '-q', '--no-ff', '--no-edit', 'b2', day='2026-11-23')
    else:
        repo.write('04_control/decisions/DEC-0004_d.md', body); repo.commit('2026-11-21')
    base = git('rev-parse', 'HEAD')
    repo.move('02_work/tasks/CYC-01/TK-0005.md', '02_work/tasks/CYC-02/TK-0005.md'); repo.commit()
    return rules(base)
@pytest.mark.parametrize('status', ['2026-11-25', '2026-11-01'])
def test_c4_dec_added_after_creation_day_fails(repo, status):
    assert _dec_added(repo, False, status) == [('R3', 'FAIL', '02_work/tasks/CYC-02/TK-0005.md')]
@pytest.mark.parametrize('status', ['2026-11-25', '2026-11-01'])
def test_c5_dec_added_on_two_independent_branches_needs_review(repo, status):
    assert _dec_added(repo, True, status) == [('R5', validate.REVIEW, '02_work/tasks/CYC-02/TK-0005.md')]

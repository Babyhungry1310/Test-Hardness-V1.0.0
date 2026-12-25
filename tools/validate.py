import argparse
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
import unicodedata
from pathlib import Path
import importlib.util
from ruamel.yaml import YAML
RUN = re.compile(r'^02_work/runs/(TK-\d{4})_R([1-9]\d*)_(DONE|BLOCKED|CANCELLED)\.md$')
RVW = re.compile(r'^03_output/(CYC-\d{2})/checks/RVW-CYC-\d{2}(?:[-_].*)?\.md$')
MODEL = re.compile(r'^([a-z0-9][a-z0-9._-]*)(?:\[[^\[\]/]+\])?$')
SOURCE = '06_sources/SRC-0003_kaizen-chi-tiet-dot1.md'
TASK = re.compile(r'^02_work/tasks/CYC-\d{2}/(TK-\d{4})\.md$')
DEC_FILE = re.compile(r'^04_control/decisions/(superseded/)?(DEC-\d{4})(?:_[^/]*)?\.md$')
CLOSED = re.compile(r'^- (TK-\d{4}) \|.*\|\s*outcome:\s*(?:DONE|CANCELLED)\s*(?:\|.*)?$', re.M)
STATUS = re.compile(r'^- (\d{4}-\d{2}-\d{2}) \| ([^|]*?)\s*(?:\|.*)?$')
PLAN = '01_plan/PLAN.md'
REVIEW = 'CAN_KIEM_TRA'
RECORD_ONLY = {'MODEL_UNKNOWN', 'SAME_MODEL'}
_SPEC = importlib.util.spec_from_file_location('c_checks', Path(__file__).with_name('c_checks.py'))
c_checks = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(c_checks)
_SPEC = importlib.util.spec_from_file_location('batch_check', Path(__file__).with_name('batch_check.py'))
batch_check = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(batch_check)
yaml = YAML(typ='safe')
def git(*args, allow_missing=False):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS='0')
    p = subprocess.run(['git', *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    if p.returncode and not allow_missing:
        raise ValueError(p.stderr.decode('utf-8', 'replace').strip() or 'git failed')
    return p.stdout.decode('utf-8', 'strict') if not p.returncode else None
def blob(ref, path):
    return git('show', f'{ref}:{path}', allow_missing=True)
def record(text):
    if not text:
        return None
    parts = text.split('---', 2)
    try:
        value = yaml.load(parts[1] if len(parts) >= 3 and not parts[0].strip() else text)
    except Exception as exc:
        raise ValueError(f'invalid YAML: {exc}') from exc
    return value if isinstance(value, dict) else None
def cards(text):
    found = {}
    for block in re.findall(r'```yaml\s*\n(.*?)\n```', text or '', re.S):
        try:
            item = yaml.load(block)
        except Exception:
            continue
        if isinstance(item, dict) and re.fullmatch(r'TK-\d{4}', str(item.get('id', ''))):
            found[item['id']] = item
    return found
def changes(base):
    raw = git('diff', '--name-status', '-z', '--no-renames', base, 'HEAD', '--')
    parts = raw.split('\0')
    return [(parts[i], parts[i + 1]) for i in range(0, len(parts) - 1, 2)]
def current(path):
    return blob('HEAD', path) if exists(path) else None
def exists(path):
    p = Path(path)
    if p.is_absolute() or '..' in p.parts or '\\' in path:
        return False
    item = git('ls-tree', '-z', 'HEAD', '--', path)
    return any(row.split('\t', 1) == [row.split('\t', 1)[0], path] and row.startswith(('100644 blob ', '100755 blob ')) for row in item.split('\0') if '\t' in row)
def model_codes(value):
    if not isinstance(value, str):
        return None
    values = [v.strip() for v in value.split(',')]
    matches = [MODEL.fullmatch(v) for v in values]
    if not values or not all(matches) or any(v.lower() == 'unknown' for v in values):
        return None
    return {m.group(1) for m in matches}
def declared_test(path, constraints):
    for text in constraints or []:
        if not isinstance(text, str):
            continue
        for raw in re.split(r'[;\n]', text):
            paths = re.findall(r'[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+', raw)
            clause = ''.join(c for c in unicodedata.normalize('NFD', raw.lower().replace('đ', 'd')) if unicodedata.category(c) != 'Mn')
            if path in paths and re.search(r'\b(?:allow|allowed|permit|permitted|may|duoc|cho phep)\b', clause) and re.search(r'\b(?:edit|modify|change|update|sua|thay doi)\b', clause) and not re.search(r'\b(?:not|no|never|forbid|khong|cam)\b', clause):
                return True
    return False
def check(base):
    git('rev-parse', '--verify', base + '^{commit}')
    diff = changes(base)
    all_cards = cards(blob(base, SOURCE))
    for path in git('ls-tree', '-r', '--name-only', base, '02_work/tasks').splitlines():
        if re.fullmatch(r'02_work/tasks/CYC-\d{2}/TK-\d{4}\.md', path):
            task_data = record(blob(base, path))
            if task_data and isinstance(task_data.get('id'), str):
                all_cards[task_data['id']] = task_data
    files = git('ls-tree', '-r', '--name-only', base, '02_work/runs', '03_output').splitlines()
    runs = []
    issues = []
    def add(code, path, detail):
        issues.append({'code': code, 'path': path, 'detail': detail})
    for status, path in diff:
        match = RUN.fullmatch(path)
        if path.startswith('02_work/runs/') and (not match or status != 'A'):
            add('C1', path, 'run must be a new correctly named file')
        if match and status == 'A':
            data = record(current(path))
            if not data:
                add('C1', path, 'invalid run record')
                continue
            runs.append((path, match, data))
    for path, match, data in runs:
        task, number, outcome = match.group(1), int(match.group(2)), match.group(3)
        previous = [(RUN.fullmatch(p), p) for p in files if RUN.fullmatch(p) and RUN.fullmatch(p).group(1) == task]
        max_run = max((int(m.group(2)) for m, _ in previous), default=0)
        if number != max_run + 1 or any(m.group(3) in ('DONE', 'CANCELLED') for m, _ in previous):
            add('C1', path, 'run number or closed task')
        if data.get('task') != task or data.get('run') != number or data.get('outcome') != outcome:
            add('C1', path, 'filename and record disagree')
        card = all_cards.get(task)
        if not card:
            add('C1', path, 'task not found in base')
            continue
        loops = data.get('loops') if isinstance(data.get('loops'), list) else []
        limit = card.get('max_loops', 3)
        old_numbers = []
        for _, old_path in previous:
            old = record(blob(base, old_path)) or {}
            for loop in old.get('loops', []):
                m = re.match(r'^L(\d{2})\s*\|', str(loop))
                if m:
                    old_numbers.append(int(m.group(1)))
        expected = max(old_numbers, default=0) + 1
        for loop in loops:
            m = re.match(r'^L(\d{2})\s*\|', str(loop))
            if not m or int(m.group(1)) != expected:
                add('C1', path, 'loop sequence is not continuous')
            expected += 1
        if not isinstance(limit, int) or len(loops) > limit:
            add('C1', path, 'loop limit exceeded')
        if len(loops) == limit and loops and all(len(str(x).split('|')) > 1 and str(x).split('|')[1].strip() == 'FAIL' for x in loops):
            if outcome != 'BLOCKED' or str(data.get('escalate')).lower() != 'yes':
                add('C2', path, 'exhausted loops must be BLOCKED and escalated')
        checks = data.get('done_check') if isinstance(data.get('done_check'), list) else []
        goals = card.get('done_when') if isinstance(card.get('done_when'), list) else []
        if outcome == 'DONE':
            if not loops or len(str(loops[-1]).split('|')) < 2 or str(loops[-1]).split('|')[1].strip() != 'PASS' or (data.get('deviations') or {}).get('unverified'):
                add('C2', path, 'DONE requires final PASS and no unverified')
            evidence_list = data.get('evidence') if isinstance(data.get('evidence'), list) else []
            for n in range(1, len(goals) + 1):
                rows = [str(x) for x in checks if re.match(rf'^\s*{n}\s*→\s*\S', str(x))]
                if not any(any(isinstance(e, str) and e in re.findall(r'(?<![A-Za-z0-9_./-])[A-Za-z0-9_][A-Za-z0-9_./-]*', row.split('→', 1)[1]) and exists(e) for e in evidence_list) for row in rows):
                    add('C2', path, f'done_when {n} lacks evidence')
            for evidence in evidence_list:
                if isinstance(evidence, str) and not exists(evidence):
                    add('C2', path, f'missing evidence {evidence}')
        for entry in data.get('self_check', []):
            if not isinstance(entry, dict):
                continue
            n, claim, evidence = entry.get('done_when'), entry.get('claim'), entry.get('evidence')
            if not isinstance(n, int) or not 1 <= n <= len(goals) or not isinstance(evidence, str):
                continue
            goal_file = str(goals[n - 1]).strip() == 'file exists: ' + evidence
            referenced = evidence in (data.get('evidence') or []) or goal_file
            if not referenced or '..' in Path(evidence).parts or Path(evidence).is_absolute() or '\\' in evidence:
                continue
            present = exists(evidence)
            if claim == 'PASS' and not present:
                add('CLAIM_MISMATCH', path, f'done_when {n}: missing {evidence}')
            if claim == 'FAIL' and goal_file and present:
                add('CLAIM_MISMATCH', path, f'done_when {n}: file exists {evidence}')
        scope = set(card.get('write_scope') or [])
        cycle = str(card.get('cycle', ''))
        for status, changed in diff:
            extra = changed == path or bool(status == 'A' and re.fullmatch(r'03_output/' + re.escape(cycle) + r'/checks/' + re.escape(task) + r'_R' + str(number) + r'_[^/]+', changed))
            if changed.startswith('04_control/gates/') or (changed not in scope and not extra):
                add('C3', changed, f'outside {task} write_scope')
            if status in ('M', 'D') and (changed.startswith('tests/') or '/tests/' in changed or Path(changed).name.startswith('test_')):
                if not declared_test(changed, card.get('constraints')):
                    add('E20', changed, 'existing test change not declared in constraints')
    reviews = [(p, record(current(p))) for status, p in diff if status != 'D' and RVW.match(p)]
    for path, review in reviews:
        if not review:
            continue
        cycle = RVW.match(path).group(1)
        head_files = git('ls-tree', '-r', '--name-only', 'HEAD', '03_output').splitlines()
        if sum(bool(RVW.match(p) and RVW.match(p).group(1) == cycle) for p in head_files) > 3:
            add('C1', path, 'review limit exceeded')
        reviewer = model_codes(review.get('reviewer_model'))
        workers = [(run_path, run.get('model')) for run_path, _, run in runs]
        listed = review.get('worker_models')
        valid = isinstance(listed, list) and bool(listed) and all(isinstance(v, str) and v.strip() for v in listed) and len(set(listed)) == len(listed)
        if not valid:
            add('C1', path, 'invalid review record')
        workers += [('worker_models', value) for value in listed] if valid else []
        exception = blob(base, '04_control/decisions/DEC-0039_quy-tac-van-hanh.md')
        state = blob(base, '04_control/STATE.md') or ''
        latest = re.search(r'^- \d{4}-\d{2}-\d{2} \| (ACTIVE|RETIRED|SUPERSEDED_BY DEC-\d{4})$', exception or '', re.M)
        exception = bool(latest and latest.group(1) == 'ACTIVE' and re.search(r'^- ' + re.escape(cycle) + r' \|[^\n]*Đợt 1', state, re.M) and not re.search(r'Đ5-C[^\n]*DONE', state))
        if not exception and listed in (None, []):
            add('MODEL_UNKNOWN', path, 'unknown model for worker_models')
        for run_path, value in workers:
            worker = model_codes(value)
            if not exception and reviewer and worker and reviewer & worker:
                add('SAME_MODEL', path, f'matches {run_path}')
            elif not exception and (not reviewer or not worker):
                add('MODEL_UNKNOWN', path, f'unknown model for {run_path}')
    for code, path, detail in c_checks.check(diff, lambda p: blob(base, p), current, yaml.load):
        add(code, path, detail)
    return issues
def tree(ref, prefix):
    rows = {}
    for row in git('ls-tree', '-r', '-z', ref, '--', prefix).split('\0'):
        if '\t' in row:
            rows[row.split('\t', 1)[1]] = row.split('\t', 1)[0].split()[2]
    return rows
def safe_record(text):
    try:
        return record(text) or {}
    except ValueError:
        return {}
def anchored(text, name):
    text, a, e = text or '', f'<!-- ANCHOR: {name} -->', f'<!-- END: {name} -->'
    lines = text.splitlines()
    return text.count(a) == 1 and text.count(e) == 1 and a in lines and e in lines and lines.index(a) < lines.index(e)
def statuses(text):
    m = re.search(r'^## Status[^\n]*\n((?:- [^\n]*(?:\n|$))*)', text, re.M)
    return [(x.group(1), x.group(2)) for x in map(STATUS.match, m.group(1).splitlines() if m else []) if x]
def c9(base):
    git('rev-parse', '--verify', base + '^{commit}')
    items, decs, closed = [], {}, set()
    def add(rule, path, level, detail):
        items.append({'code': 'C9', 'rule': rule, 'level': level, 'path': path, 'detail': f'{rule} {level} {detail}'})
    for path in tree('HEAD', '04_control/decisions'):
        m = DEC_FILE.fullmatch(path)
        if m:
            decs.setdefault(m.group(2), {}).setdefault(bool(m.group(1)), []).append(path)
    broken, closing, cycles = {}, {}, set()
    for path in tree(base, '02_work/cycles'):
        if re.fullmatch(r'02_work/cycles/CYC-\d{2}\.md', path):
            cycles.add(path.split('/')[-1][:-3])
            text = blob(base, path) or ''
            if not anchored(text, 'TASKS'):
                broken[path.split('/')[-1][:-3]] = path
                for m in CLOSED.finditer(text):
                    closing.setdefault(m.group(1), set()).add(path)
                continue
            body = text.split('<!-- ANCHOR: TASKS -->', 1)[1].split('<!-- END: TASKS -->', 1)[0]
            closed |= {m.group(1) for m in CLOSED.finditer(body)}
    plan = current(PLAN)
    shallow = git('rev-parse', '--is-shallow-repository').strip() == 'true'
    def created(*specs):
        if shallow:
            return None
        adds = [r.split() for r in git('log', '--full-history', '--diff-filter=A', '--format=%H %cs', 'HEAD', '--', *(':(glob)' + x for x in specs)).splitlines() if r]
        root = [(h, d) for h, d in adds if all(h == o or subprocess.run(['git', 'merge-base', '--is-ancestor', h, o]).returncode == 0 for o, _ in adds)]
        return root[0][1] if len(root) == 1 else None
    def judge(code, anchor, day):
        tiers = decs.get(code, {})
        found = tiers.get(False) or tiers.get(True) or []
        text = blob('HEAD', found[0]) if len(found) == 1 else None
        if text is None or (anchor and not anchored(text, anchor)):
            return None, f'{code}{"#" + anchor if anchor else ""} not found in decisions/ or superseded/'
        lines = statuses(text)
        if day is None:
            state = lines[0][1] if lines else 'no status'
            return state == 'ACTIVE', f'{code} is {state} now'
        before = next((s for d, s in lines if d < day), 'absent')
        seen = {before} | {s for d, s in lines if d == day}
        added = created(*(f'04_control/decisions/{t}{code}{x}.md' for t in ('', 'superseded/') for x in ('', '_*')))
        if not added:
            return None, f'{code} file add date unknown (independent branches or missing history)'
        if added > day:
            return False, f'{code} file added on {added}, after creation day {day}'
        if seen == {'absent'}:
            return None, f'{code} has no status line on or before creation day {day} (file added: {added})'
        if len(seen) > 1:
            return None, f'{code} status on creation day {day} is undetermined: {sorted(seen)}'
        return before == 'ACTIVE', f'{code} was {before} on {day}'
    def task_checks(data, day):
        origin = str(data.get('origin') or '')
        m = re.fullmatch(r'(DEC-\d{4})(?:#([A-Z][A-Z0-9_]*))?', origin)
        p = re.fullmatch(r'01_plan/PLAN\.md#(CYC_\d{2})', origin)
        result = [judge(m.group(1), m.group(2), day)] if m else [(True if p and anchored(plan, p.group(1)) else None, f'origin {origin or "missing"} not resolvable')]
        constraints = data.get('constraints') if isinstance(data.get('constraints'), list) else [data.get('constraints') or '']
        return result + [judge(c, None, day) for c in sorted({c for t in constraints for c in re.findall(r'\bDEC-\d{4}\b', str(t))})]
    def ids(ref):
        found = {}
        for path, oid in tree(ref, '02_work/tasks').items():
            if TASK.fullmatch(path):
                found.setdefault(TASK.fullmatch(path).group(1), []).append((path, oid))
        return found
    old = ids(base)
    for task, rows in sorted(ids('HEAD').items()):
        home = {p.split('/')[2] for p, _ in old.get(task, [])}
        bad, lost = sorted({broken[c] for c in home if c in broken} | closing.get(task, set())), sorted(home - cycles)
        if bad or lost:
            why = f'invalid TASKS anchors in {", ".join(bad)}' if bad else f'cycle file missing on base: {", ".join(lost)}'
            for path, _ in rows:
                add('R5', path, REVIEW, f'open/closed status undetermined ({why})')
            continue
        for path, oid in rows:
            data = safe_record(blob('HEAD', path))
            if task not in closed:
                for ok, detail in task_checks(data, None):
                    if not ok:
                        add('R5' if ok is None else 'R1', path, 'FAIL', detail)
                continue
            before = old.get(task, [])
            if (path, oid) in before:
                continue
            if not any(o == oid for _, o in before):
                prior = safe_record(blob(base, before[0][0])) if before else {}
                fields = sorted(k for k in set(prior) | set(data) if prior.get(k) != data.get(k))
                fields += ['path'] if before and before[0][0] != path else []
                add('R4', path, REVIEW, 'changed: ' + (', '.join(fields) or 'bytes') if before else 'closed task not on base')
                continue
            day = created(f'02_work/tasks/**/{task}.md')
            if not day:
                add('R5', path, REVIEW, 'creation date unknown (git history missing)')
                continue
            for ok, detail in task_checks(data, day):
                if ok is None:
                    add('R5', path, REVIEW, detail)
                elif not ok:
                    add('R3', path, 'FAIL', detail)
    if plan is not None:
        based = safe_record(plan).get('based_on')
        if plan.startswith('---') and not (isinstance(based, list) and based):
            add('R6', PLAN, 'FAIL', 'based_on missing or empty')
        for code in based if isinstance(based, list) else []:
            ok, detail = judge(str(code), None, None) if re.fullmatch(r'DEC-\d{4}', str(code)) else (False, f'{code} is not a DEC')
            if not ok:
                add('R6', PLAN, 'FAIL', detail)
    return items
def unscheduled():
    if not tree('HEAD', PLAN) or not tree('HEAD', '02_work/tasks'):
        return []
    paths = [PLAN, '02_work/tasks'] + (['04_control/gates'] if tree('HEAD', '04_control/gates') else [])
    with tempfile.TemporaryDirectory() as temp:
        archive = Path(temp) / 'head.tar'
        git('archive', '--format=tar', '-o', str(archive), 'HEAD', '--', *paths)
        with tarfile.open(archive) as stream:
            stream.extractall(temp, filter='data')
        result = batch_check.check_plan(Path(temp) / PLAN, Path(temp) / '02_work/tasks')
    return [{'code': 'WAIT_EXTRA', 'path': row['paths'][0], 'detail': row['message']} for row in result['violations'] if row['rule'] == 'WAIT_EXTRA']
def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument('--base', default='origin/main')
    p.add_argument('--strict', action='store_true')
    p.add_argument('--json', action='store_true')
    p.add_argument('--drift', action='store_true')
    p.add_argument('--open-lead', type=int)
    p.add_argument('--open-prs')
    p.add_argument('--branch')
    args = p.parse_args(argv)
    try:
        issues = check(args.base)
        checks9 = c9(args.base)
        issues.extend(checks9)
        issues.extend(unscheduled())
        if args.drift:
            import importlib.util
            spec = importlib.util.spec_from_file_location('drift_check', Path(__file__).with_name('drift_check.py'))
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            if args.open_lead is not None and (args.open_lead < 0 or args.open_prs):
                raise ValueError('invalid open PR arguments')
            count = args.open_lead
            if args.open_prs:
                rows = json.loads(Path(args.open_prs).read_text(encoding='utf-8'))
                if not isinstance(rows, list) or any(not isinstance(x, dict) or not isinstance(x.get('headRefName'), str) for x in rows):
                    raise ValueError('invalid PR list')
                count = sum(x['headRefName'].startswith('lead/') for x in rows)
            branch = args.branch if args.branch is not None else git('branch', '--show-current').strip()
            issues.extend(module.check(args.base, branch=branch, open_lead=count))
            if not branch:
                issues.append({'code': 'BRANCH_UNKNOWN', 'path': '', 'detail': 'detached HEAD: provide --branch', 'level': 'WARN'})
    except (OSError, UnicodeError, ValueError, TypeError, batch_check.YAMLError) as exc:
        if args.json:
            print(json.dumps({'status': 'ERROR', 'error': str(exc)}, ensure_ascii=False))
        else:
            print(f'ERROR: {exc}', file=sys.stderr)
        return 2
    result9 = 'FAIL' if any(i['level'] == 'FAIL' for i in checks9) else REVIEW if checks9 else 'PASS'
    blocking = [i for i in issues if i['code'] not in RECORD_ONLY]
    status = result9 if checks9 else 'WARN' if blocking else 'PASS'
    if args.json:
        print(json.dumps({'status': status, 'c9': result9, 'issues': issues}, ensure_ascii=False))
    else:
        print(status)
        print(f'C9 {result9}')
        for issue in issues:
            print(f"{issue['code']}: {issue['path']}: {issue['detail']}")
    return 1 if checks9 or (args.strict and blocking) else 0
if __name__ == '__main__':
    sys.exit(main())

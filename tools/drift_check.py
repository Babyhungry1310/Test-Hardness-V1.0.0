import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from ruamel.yaml import YAML
LEDGERS = ('04_control/decisions/', '04_control/risks/', '04_control/requests/', '05_memory/discussions/')
yaml = YAML(typ='safe')
def git(*args, missing=False):
    p = subprocess.run(['git', *args], capture_output=True)
    if p.returncode:
        if missing:
            return None
        raise ValueError(p.stderr.decode('utf-8', 'replace').strip())
    return p.stdout.decode('utf-8')
def blob(ref, path):
    return git('show', f'{ref}:{path}', missing=True)
def paths(ref, *prefix):
    return git('ls-tree', '-r', '--name-only', ref, '--', *prefix).splitlines()
def metadata(text):
    if not text or not text.startswith('---'):
        return {}
    value = yaml.load(text.split('---', 2)[1])
    return value if isinstance(value, dict) else {}
def latest(text):
    m = re.search(r'^- \d{4}-\d{2}-\d{2} \| ([^\n]+)', text or '', re.M)
    return m.group(1) if m else ''
def section(text, heading):
    m = re.search(r'(?m)^#{2,3} ' + heading + r'[^\n]*\n(.*?)(?=^#{2,3} |\Z)', text or '', re.S)
    return m.group(1) if m else ''
def bullets(text):
    return [line[2:].strip() for line in text.splitlines() if line.startswith('- ')]
def state_findings(ref):
    state = blob(ref, '04_control/STATE.md') or ''
    brief = blob(ref, '00_brief/BRIEF.md')
    plan = blob(ref, '01_plan/PLAN.md')
    go = blob(ref, '04_control/gates/PLAN_GO.md')
    all_files = paths(ref, '02_work/cycles/', '04_control/gates/', '04_control/risks/', '04_control/decisions/')
    findings = []
    def add(obj, detail):
        findings.append({'code': 'C6', 'path': obj, 'detail': detail})
    cycle_ids = sorted({m.group(1) for p in all_files if (m := re.fullmatch(r'02_work/cycles/(CYC-\d{2})\.md', p)) and re.search(r'(?m)^##\s+' + m.group(1) + r'\s*$', plan or '')})
    open_cycles = [c for c in cycle_ids if f'04_control/gates/{c}_PASS.md' not in all_files]
    expected_cycle = open_cycles[0] if len(open_cycles) == 1 else None
    phase = re.search(r'(?m)^PHASE:\s*(\S+)', state)
    cycle = re.search(r'(?m)^CYCLE:\s*(\S+)', state)
    allowed = {'BRAINSTORM'} if brief is None else ({'PLAN'} if go is None or plan is None else set())
    if go is not None and plan is not None and expected_cycle:
        cycle_doc = blob(ref, f'02_work/cycles/{expected_cycle}.md') or ''
        tasks = re.findall(r'(?m)^- (TK-\d{4})\s*\|[^\n]*outcome:\s*(\w+)', cycle_doc)
        if tasks and any(outcome not in ('DONE', 'CANCELLED') for _, outcome in tasks):
            allowed = {'EXECUTE'}
        elif tasks:
            matrix = blob(ref, '04_control/MODEL_MATRIX.md') or ''
            if any(expected_cycle in line and 'REVIEWER' in line for line in matrix.splitlines()):
                allowed = {'VERIFY'}
    if not allowed:
        findings.append({'code': 'C6_UNKNOWN', 'path': 'PHASE', 'detail': 'insufficient phase evidence', 'level': 'WARN'})
    elif not phase or phase.group(1) not in allowed:
        add('PHASE', 'phase inconsistent with gates')
    if expected_cycle and (not cycle or cycle.group(1) != expected_cycle):
        add('CYCLE', 'cycle inconsistent with gates')
    expected_risks = {}
    expected_decs = {}
    for p in all_files:
        if not p.endswith('.md'):
            continue
        if re.fullmatch(r'04_control/risks/RSK-\d{4}[^/]*\.md', p):
            text = blob(ref, p)
            data, status = metadata(text), latest(text)
            m = re.match(r'(OPEN|MITIGATING)\s*\|\s*level:\s*(\S+).*?\|\s*owner:\s*(\S+)', status)
            if m:
                expected_risks[str(data.get('id'))] = (m.group(1), m.group(2), m.group(3), str(data.get('title', '')))
        if re.fullmatch(r'04_control/decisions/DEC-\d{4}[^/]*\.md', p):
            text = blob(ref, p)
            data = metadata(text)
            if latest(text).split(' | ')[0] == 'ACTIVE':
                expected_decs[str(data.get('id'))] = str(data.get('title', ''))
    risk_rows = {}
    for row in bullets(section(state, r'2\.')):
        m = re.fullmatch(r'(RSK-\d{4})\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*owner:\s*([^|]+)\|\s*(.*)', row)
        if m:
            risk_rows[m.group(1)] = tuple(x.strip() for x in m.groups()[1:])
    for key in sorted(set(expected_risks) | set(risk_rows)):
        if expected_risks.get(key) != risk_rows.get(key):
            add(key, 'risk projection differs')
    expected = [(key, 'ACTIVE', expected_decs[key]) for key in sorted(expected_decs, reverse=True)[:9]]
    actual = []
    for row in bullets(section(state, r'3\.')):
        m = re.fullmatch(r'(DEC-\d{4})\s*\|\s*([^|]+)\|\s*(.*)', row)
        if m:
            actual.append(tuple(x.strip() for x in m.groups()))
    if actual != expected:
        for key in sorted({x[0] for x in expected + actual}):
            if next((x for x in expected if x[0] == key), None) != next((x for x in actual if x[0] == key), None):
                add(key, 'decision projection differs')
        if sorted(actual) == sorted(expected):
            add('section 3', 'decision order differs')
    wanted = bullets(section(brief, 'Không làm'))
    got = bullets(section(state, r'5\.'))
    if sorted(wanted) != sorted(got):
        add('section 5', 'brief exclusions differ')
    return findings
def is_subsequence(old, new):
    it = iter(new)
    return all(any(line == item for item in it) for line in old)
def check(base, head='HEAD', branch='', open_lead=None):
    git('rev-parse', '--verify', base + '^{commit}')
    git('rev-parse', '--verify', head + '^{commit}')
    result = []
    def add(code, path, detail, level='FAIL'):
        result.append({'code': code, 'path': path, 'detail': detail, 'level': level})
    if open_lead is None:
        add('OPEN_LEAD', '', 'open lead count not supplied', 'WARN')
    elif open_lead > 1:
        add('OPEN_LEAD', '', 'more than one open lead PR')
    dec_pattern = r'04_control/decisions/DEC-(\d{4})[^/]*\.md'
    before = {int(m.group(1)) for p in paths(base, '04_control/decisions/') if (m := re.fullmatch(dec_pattern, p))}
    after = {int(m.group(1)) for p in paths(head, '04_control/decisions/') if (m := re.fullmatch(dec_pattern, p))}
    new = sorted(after - before)
    if new and new != list(range(max(before, default=0) + 1, max(before, default=0) + 1 + len(new))):
        add('DEC', '04_control/decisions/', 'new decision number gap')
    version_path = 'harness/VERSION'
    old, new_version = blob(base, version_path), blob(head, version_path)
    parse = lambda text: tuple(map(int, text.strip().split('.'))) if text and re.fullmatch(r'\d+\.\d+\.\d+', text.strip()) else None
    a, b = parse(old), parse(new_version)
    upgrades = {(a[0] + 1, 0, 0), (a[0], a[1] + 1, 0), (a[0], a[1], a[2] + 1)} if a else set()
    if not a or not b or b < a or (branch.startswith('upgrade/') and b not in upgrades):
        add('VERSION', version_path, 'invalid, decreased or invalid upgrade version')
    for x in state_findings(head):
        add(x['code'], x['path'], x['detail'], x.get('level', 'FAIL'))
    raw = git('diff', '--name-status', '--no-renames', base, head, '--')
    for line in raw.splitlines():
        status, path = line.split('\t', 1)
        if path.startswith(LEDGERS) and status != 'A':
            old, new_text = blob(base, path), blob(head, path)
            if old is None or new_text is None or not is_subsequence(old.splitlines(), new_text.splitlines()):
                add('APPEND_ONLY', path, 'existing ledger lines removed or changed')
    return result
def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('--base', default='origin/main')
    parser.add_argument('--open-lead', type=int)
    parser.add_argument('--open-prs')
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args(argv)
    try:
        if args.open_lead is not None and (args.open_lead < 0 or args.open_prs):
            raise ValueError('invalid open PR arguments')
        count = args.open_lead
        if args.open_prs:
            rows = json.loads(Path(args.open_prs).read_text(encoding='utf-8'))
            if not isinstance(rows, list) or any(not isinstance(x, dict) or not isinstance(x.get('headRefName'), str) for x in rows):
                raise ValueError('invalid PR list')
            count = sum(x['headRefName'].startswith('lead/') for x in rows)
        branch = git('branch', '--show-current').strip()
        issues = check(args.base, branch=branch, open_lead=count)
        status = 'FAIL' if any(x['level'] == 'FAIL' for x in issues) else ('WARN' if issues else 'PASS')
        out = {'status': status, 'findings': issues}
        print(json.dumps(out, ensure_ascii=False) if args.json else f'{status}: {issues}')
        return 1 if status == 'FAIL' else 0
    except (OSError, ValueError, UnicodeError, TypeError) as exc:
        print(json.dumps({'status': 'ERROR', 'error': str(exc)}, ensure_ascii=False) if args.json else f'ERROR: {exc}')
        return 2
if __name__ == '__main__':
    sys.exit(main())

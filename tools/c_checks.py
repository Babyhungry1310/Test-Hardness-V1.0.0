import difflib
import json
import re
LIMITS = [
    (re.compile(r'^harness/rules/LEAD\.md$'), 80, 1300, 'LEAD.md (≤ 80 dòng)'),
    (re.compile(r'^harness/rules/WORKER\.md$'), 50, None, 'WORKER.md (≤ 50)'),
    (re.compile(r'^harness/rules/REVIEWER\.md$'), 40, None, 'REVIEWER.md (≤ 40)'),
    (re.compile(r'^01_plan/PLAN\.md$'), 120, None, 'PLAN.md (≤ 120 dòng)'),
    (re.compile(r'^01_plan/SPEC_[^/]+\.md$'), 80, None, 'SPEC_<MODULE>.md (≤ 80 dòng)'),
    (re.compile(r'^02_work/tasks/CYC-\d{2}/TK-\d{4}\.md$'), 80, None, 'TK-nnnn.md (≤ 80 dòng)'),
    (re.compile(r'^02_work/runs/TK-\d{4}_R\d+_[A-Z]+\.md$'), 45, None, 'TK-nnnn_Rn_<OUTCOME>.md (≤ 45 dòng)'),
    (re.compile(r'^04_control/STATE\.md$'), 40, None, 'Trạng thái dự án (≤ 40 dòng)'),
    (re.compile(r'^05_memory/discussions/\d{4}/DSC-[^/]+\.md$'), 40, None, 'DSC-….md (≤ 40 dòng)'),
    (re.compile(r'^05_memory/digests/CYC-\d{2}\.md$'), 200, None, 'tóm tắt chu kỳ (≤ 200 dòng)'),
    (re.compile(r'^05_memory/CORE\.md$'), 300, None, 'viết khi đóng dự án (≤ 300 dòng)'),
]
LEDGERS = [
    (re.compile(r'^04_control/decisions/(DEC-\d{4}[^/]*\.md)$'), '04_control/decisions/superseded/', 'DEC'),
    (re.compile(r'^04_control/risks/(RSK-\d{4}[^/]*\.md)$'), '04_control/risks/closed/', 'RSK'),
    (re.compile(r'^04_control/requests/(REQ-\d{4}[^/]*\.md)$'), '04_control/requests/resolved/', 'REQ'),
    (re.compile(r'^04_control/decisions/superseded/[^/]+\.md$'), None, 'DEC'),
    (re.compile(r'^04_control/risks/closed/[^/]+\.md$'), None, 'RSK'),
    (re.compile(r'^04_control/requests/resolved/[^/]+\.md$'), None, 'REQ'),
    (re.compile(r'^05_memory/discussions/\d{4}/DSC-[^/]+\.md$'), None, 'DSC'),
]
CLOSING = {
    'DEC': re.compile(r'^(SUPERSEDED_BY DEC-\d{4}|RETIRED)$'),
    'RSK': re.compile(r'^CLOSED$'),
    'REQ': re.compile(r'^RESOLVED_BY DEC-\d{4}$'),
}
RECORDS = [
    (re.compile(r'^02_work/tasks/CYC-\d{2}/TK-\d{4}\.md$'), 'task'),
    (re.compile(r'^02_work/runs/TK-\d{4}_R\d+_[A-Z]+\.md$'), 'run'),
    (re.compile(r'^04_control/decisions/(superseded/)?DEC-\d{4}[^/]*\.md$'), 'decision'),
    (re.compile(r'^04_control/risks/(closed/)?RSK-\d{4}[^/]*\.md$'), 'risk'),
    (re.compile(r'^04_control/requests/(resolved/)?REQ-\d{4}[^/]*\.md$'), 'request'),
    (re.compile(r'^05_memory/discussions/\d{4}/DSC-[^/]+\.md$'), 'discussion'),
    (re.compile(r'^03_output/CYC-\d{2}/checks/RVW-CYC-\d{2}(?:[-_].*)?\.md$'), 'review'),
]
HEADING = '## Status'
STATUS_LINE = re.compile(r'^- \d{4}-\d{2}-\d{2} \| ([^|]*?)\s*(?:\|.*)?$')
QUOTED = re.compile(r'"(?:[^"\\]|\\.)*"|\'(?:[^\']|\'\')*\'')
VERSION_ROW = re.compile(r'^\| Phiên bản \| (\S+) ', re.M)
def measure(text):
    return {'lines': len(text.splitlines()), 'words': len(text.split())}
def limit_for(path):
    for pattern, lines, words, _ in LIMITS:
        if pattern.match(path):
            return lines, words
    return None
def c7(path, text):
    limit = limit_for(path)
    if limit is None:
        return []
    size = measure(text)
    found = []
    if size['lines'] > limit[0]:
        found.append(f"{size['lines']} lines > {limit[0]}")
    if limit[1] is not None and size['words'] > limit[1]:
        found.append(f"{size['words']} words > {limit[1]}")
    return found
def grandfathered(path, old, new):
    if ledger(path) is None or old is None or not c7(path, old):
        return False
    added = appended(old, new)
    return added is not None and len(new.splitlines()) - len(old.splitlines()) == len(added)
def status_index(lines):
    for i, line in enumerate(lines):
        if line.startswith(HEADING):
            return i
    return None
def appended(old, new):
    a = old.splitlines()
    b = new.splitlines()
    i = status_index(a)
    if i is None:
        return None
    added = []
    for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        if op != 'insert':
            return None
        for n in range(b1, b2):
            if STATUS_LINE.match(b[n]):
                if a1 != i + 1:
                    return None
                added.append(b[n])
    return added
def newest_state(text):
    lines = text.splitlines()
    i = status_index(lines)
    if i is None or i + 1 >= len(lines):
        return None
    m = STATUS_LINE.match(lines[i + 1])
    return m.group(1) if m else None
def ledger(path):
    for pattern, cold, kind in LEDGERS:
        m = pattern.match(path)
        if m:
            return pattern, cold, kind, m
    return None
def c5(diff, old_blob, new_blob):
    issues = []
    added = {path for status, path in diff if status == 'A'}
    for status, path in diff:
        info = ledger(path)
        if info is None or status not in ('M', 'D'):
            continue
        _, cold, kind, m = info
        old = old_blob(path)
        if status == 'M':
            if appended(old, new_blob(path)) is None:
                issues.append(('C5', path, 'existing line edited/deleted or new line not directly under ## Status'))
            continue
        target = cold + m.group(1) if cold else None
        if target is None or target not in added:
            issues.append(('C5', path, 'ledger deleted without move to cold storage'))
            continue
        moved = new_blob(target)
        if appended(old, moved) is None:
            issues.append(('C5', target, 'cold copy differs from ledger beyond new status lines'))
            continue
        state = newest_state(moved)
        if state is None or not CLOSING[kind].match(state):
            issues.append(('C5', target, f'moved to cold storage while state is {state!r}'))
    return issues
def frontmatter(text):
    if not text.startswith('---\n'):
        return None
    end = text.find('\n---', 4)
    return text[4:end] if end != -1 else None
def comment_lines(front):
    found = []
    for n, line in enumerate(front.splitlines(), 2):
        bare = QUOTED.sub('', line)
        if re.search(r'(^|\s)#', bare):
            found.append(n)
    return found
def record_kind(path):
    for pattern, kind in RECORDS:
        if pattern.match(path):
            return kind
    return None
def c13(path, text, schemas, load):
    kind = record_kind(path)
    if kind is None:
        return []
    front = frontmatter(text)
    if front is None:
        return []
    found = [f'YAML comment line {n}' for n in comment_lines(front)]
    data = load(front)
    allowed = set(schemas.get(kind, {}).get('properties', {}))
    if schemas and not allowed:
        found.append(f'schema missing: harness/schemas/{kind}.schema.json')
    elif allowed and isinstance(data, dict):
        extra = sorted(set(data) - allowed)
        if extra:
            found.append(f'keys outside schema: {extra}')
    return found
def c12(version_text, harness_text):
    if version_text is None or harness_text is None:
        return ['harness/VERSION or harness/HARNESS.md missing']
    m = VERSION_ROW.search(harness_text)
    if not m:
        return ['version row not found in harness/HARNESS.md']
    if m.group(1) != version_text.strip():
        return [f'VERSION {version_text.strip()} != HARNESS.md {m.group(1)}']
    return []
def check(diff, old_blob, new_blob, load):
    issues = list(c5(diff, old_blob, new_blob))
    schemas = {}
    for _, kind in RECORDS:
        raw = new_blob(f'harness/schemas/{kind}.schema.json')
        if raw:
            schemas[kind] = json.loads(raw)
    for status, path in diff:
        if status not in ('A', 'M'):
            continue
        if limit_for(path) is None and record_kind(path) is None:
            continue
        text = new_blob(path)
        if text is None:
            continue
        if not (status == 'M' and grandfathered(path, old_blob(path), text)):
            issues += [('C7', path, d) for d in c7(path, text)]
        issues += [('C13', path, d) for d in c13(path, text, schemas, load)]
    if {path for _, path in diff} & {'harness/VERSION', 'harness/HARNESS.md'}:
        issues += [('C12', 'harness/VERSION', d) for d in c12(new_blob('harness/VERSION'), new_blob('harness/HARNESS.md'))]
    return issues

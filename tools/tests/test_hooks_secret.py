import copy
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import sysconfig
import time
import uuid
from pathlib import Path
from ruamel.yaml import YAML
ROOT = Path(__file__).resolve().parents[2]
def workflow_errors(data):
    errors = []
    if not isinstance(data, dict):
        return ['workflow_invalid']
    event = data.get('on')
    events = set(event) if isinstance(event, (list, dict)) else {event}
    if events != {'pull_request'}:
        errors.append('trigger_invalid')
    if data.get('permissions') != {'contents': 'read'}:
        errors.append('permissions_invalid')
    jobs = data.get('jobs')
    if not isinstance(jobs, dict) or not jobs:
        return errors + ['jobs_invalid']
    expression = re.compile(r'\$\{\{(.*?)\}\}', re.I | re.S)
    def visit(value):
        if isinstance(value, dict):
            for k, v in value.items():
                visit(k); visit(v)
        elif isinstance(value, list):
            for v in value:
                visit(v)
        elif isinstance(value, str):
            for body in expression.findall(value):
                if re.search(r'\bsecrets\b', body, re.I):
                    errors.append('secrets_context')
    visit(data)
    for job in jobs.values():
        if not isinstance(job, dict):
            errors.append('jobs_invalid'); continue
        if job.get('runs-on') != 'windows-latest':
            errors.append('runner_invalid')
        if 'permissions' in job and job['permissions'] != {'contents': 'read'}:
            errors.append('job_permissions_invalid')
        steps = job.get('steps', [])
        needed = 'python -m pytest -q --tb=line tools/tests/test_hooks_secret.py'
        if not isinstance(steps, list) or not any(isinstance(s, dict) and s.get('run') == needed and 'if' not in s and not s.get('continue-on-error', False) for s in steps):
            errors.append('pytest_step_missing')
    return errors
def parse_workflow(text):
    return YAML(typ='safe').load(text)
def test_workflow_policy():
    data = parse_workflow((ROOT / '.github/workflows/verify.yml').read_text(encoding='utf-8'))
    assert workflow_errors(data) == []
    for event in ('push', 'pull_request_target', 'workflow_run'):
        bad = copy.deepcopy(data); bad['on'] = {'pull_request': None, event: None}; assert 'trigger_invalid' in workflow_errors(bad)
    for perms in ('write-all', {'contents': 'write'}, {}):
        bad = copy.deepcopy(data); bad['permissions'] = perms; assert 'permissions_invalid' in workflow_errors(bad)
        bad = copy.deepcopy(data); bad['jobs']['verify']['permissions'] = perms; assert 'job_permissions_invalid' in workflow_errors(bad)
    bad = copy.deepcopy(data); bad['jobs']['verify']['runs-on'] = 'ubuntu-latest'; assert 'runner_invalid' in workflow_errors(bad)
    for context in ('${{ secrets.TOKEN }}', "${{ SeCrEtS['TOKEN'] }}", "${{ github['secrets'] }}"):
        bad = copy.deepcopy(data); bad['jobs']['verify']['if'] = context; assert 'secrets_context' in workflow_errors(bad)
    for run in ('echo pytest', None):
        bad = copy.deepcopy(data); steps = bad['jobs']['verify']['steps']; steps[3]['run'] = run
        assert 'pytest_step_missing' in workflow_errors(bad)
    bad = copy.deepcopy(data); bad['jobs']['verify']['steps'][3]['if'] = '${{ always() }}'; assert 'pytest_step_missing' in workflow_errors(bad)
def shell_path():
    git = shutil.which('git')
    if not git:
        raise AssertionError('Git is required to find Git for Windows sh')
    root = Path(git).resolve().parent.parent
    candidates = [root / 'bin/sh.exe', root / 'usr/bin/sh.exe'] if os.name == 'nt' else [Path(shutil.which('sh') or '/missing-sh')]
    sh = next((p for p in candidates if p.is_file()), None)
    assert sh is not None, 'Git for Windows sh is required'
    return sh
FAKE_SCANNER = '''import hashlib,json,os,pathlib,re,sys
mode=os.environ.get("FAKE_MODE","clean")
if sys.argv[1:]==["--version"]: print("0.0.0" if mode=="version" else "1.5.0"); sys.exit(0)
logpath=pathlib.Path(os.environ["TEST_SCAN_LOG"]); count=len(logpath.read_text().splitlines()) if logpath.exists() else 0
if mode in ("exit3","exit7"): sys.exit(int(mode[-1]))
if mode=="badjson": print("[scan]\\tINFO\\tChecking file: "+sys.argv[-1],file=sys.stderr); print("invalid"); sys.exit(0)
name=sys.argv[-1]; text=pathlib.Path(name).read_text(encoding="utf-8"); lines=text.splitlines()
is_canary=name=="canary.txt"; profile=json.loads(os.environ["FAKE_PROFILE"]); entries=[]
if mode=="no_newline" and not is_canary and text.endswith("\\n"): sys.exit(7)
if is_canary and mode!="missing_canary":
 canary=re.search(r"AKIA[A-Z0-9]{16}",text).group(); entry={"type":"AWS Access Key","hashed_secret":hashlib.sha1(canary.encode()).hexdigest(),"line_number":1 if mode=="wrong_line" else 2}; entries.append(entry)
 if mode=="duplicate_canary": entries.append(dict(entry))
if not is_canary and (mode=="secret" or "FAKE_MARKER" in text): entries.append({"type":"fake","hashed_secret":"different","line_number":1})
if mode=="mismatch": profile["filters_used"]=[]
if mode=="plugin_mismatch": profile["plugins_used"]=[]
profile["results"]={name:entries}
if mode=="foreign_result": profile["results"]["other.txt"]=[]
if mode=="read_error" or (mode=="read_mid" and count==25) or (mode=="canonical" and os.getcwd()!=os.path.realpath(os.getcwd())): print("[scan]\\tWARNING\\tUnable to open file: "+name,file=sys.stderr)
elif mode!="no_progress": print("[scan]\\tINFO\\tChecking file: "+name,file=sys.stderr)
with open(os.environ["TEST_SCAN_LOG"],"a") as log: log.write("scan\\n")
print(json.dumps(profile))
'''
DISABLED = ['detect_secrets.filters.allowlist.is_line_allowlisted', 'detect_secrets.filters.heuristic.is_non_text_file', 'detect_secrets.filters.heuristic.is_lock_file', 'detect_secrets.filters.heuristic.is_swagger_file']
def scanner_profile(tmp_path):
    sample = tmp_path / 'profile.txt'; sample.write_text('ordinary', encoding='utf-8')
    flags = [x for value in DISABLED for x in ('--disable-filter', value)]
    result = subprocess.run([sys.executable, '-m', 'detect_secrets', 'scan', '--all-files', '--no-verify', *flags, sample.name], cwd=tmp_path, capture_output=True, check=True)
    data = json.loads(result.stdout); return {key: data[key] for key in ('plugins_used', 'filters_used')}
def git(repo, *args):
    return subprocess.run(['git', '-C', str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()
def missing_path_ok(sh, repo, env):
    if not shutil.which('python', path=env['PATH']) or shutil.which('detect-secrets', path=env['PATH']): return False
    p = subprocess.run([str(sh), '-c', 'python --version >/dev/null 2>&1 && ! command -v detect-secrets >/dev/null 2>&1'], cwd=repo, env=env, capture_output=True)
    return p.returncode == 0
def hook_run(tmp_path, mode, repo, remote, refs, profile, temp=None, no_cat=False, hook=None):
    sh = shell_path(); bin_dir = tmp_path / ('mini/usr/bin' if no_cat else 'bin'); bin_dir.mkdir(parents=True, exist_ok=True); (tmp_path / 'mini/tmp').mkdir(parents=True, exist_ok=True) if no_cat else None
    python_dir = Path(sys.executable).parent
    if mode == 'missing':
        python_dir = tmp_path / 'python-shim'; python_dir.mkdir(); shim = python_dir / 'python'
        shim.write_text('#!/bin/sh\nexec ' + shlex.quote(sys.executable.replace('\\', '/')) + ' "$@"\n', encoding='utf-8', newline='\n'); shim.chmod(0o755)
        if os.name == 'nt': (python_dir / 'python.cmd').write_text('@"' + sys.executable + '" %*\r\n', encoding='utf-8', newline='')
    if mode != 'missing':
        stub = bin_dir / 'detect-secrets'; stub.write_text('#!/bin/sh\n' + ('unset PYTHONUTF8\n' if mode == 'real_no_utf8' else '') + 'exec ' + shlex.quote(sys.executable.replace('\\', '/')) + ' ' + ('-m detect_secrets' if mode in ('real', 'real_no_utf8') else '-c "$FAKE_DRIVER"') + ' "$@"\n', encoding='utf-8', newline='\n'); stub.chmod(0o755)
    git_root = Path(shutil.which('git')).resolve().parent.parent
    env = os.environ.copy(); env['PATH'] = os.pathsep.join([str(bin_dir), str(python_dir), str(Path(shutil.which('git')).resolve().parent), str(sh.parent), str(git_root / 'usr/bin')])
    env.update(FAKE_DRIVER=FAKE_SCANNER, FAKE_MODE=mode or 'clean', FAKE_PROFILE=json.dumps(profile), TEST_SCAN_LOG=str(tmp_path / 'scan-log.txt'))
    if no_cat:
        for name in ('sh.exe', 'msys-2.0.dll'): shutil.copyfile(git_root / 'usr/bin' / name, bin_dir / name)
        if mode != 'missing': stub.unlink(); scanner = Path(sysconfig.get_path('scripts')) / 'detect-secrets.exe'; assert scanner.is_file(); shutil.copyfile(scanner, bin_dir / 'detect-secrets.exe')
        if mode == 'exit3': pkg = bin_dir / 'detect_secrets'; pkg.mkdir(); (pkg / '__init__.py').write_text('', encoding='utf-8'); (pkg / 'main.py').write_text('import sys\ndef main():\n if sys.argv[1:]==["--version"]: print("1.5.0"); return 0\n return 3\n', encoding='utf-8'); env['PYTHONPATH'] = str(bin_dir)
        env['PATH'] = os.pathsep.join(map(str, (bin_dir, python_dir, Path(shutil.which('git')).resolve().parent, Path(os.environ['SystemRoot']) / 'System32'))); sh = bin_dir / 'sh.exe'; assert subprocess.run([str(sh), '-c', 'command -v cat'], env=env, capture_output=True).returncode != 0
    if temp is not None: env.update(TEMP=str(temp), TMP=str(temp), TMPDIR=str(temp))
    if mode == 'missing':
        contaminated = dict(env, PATH=env['PATH'] + os.pathsep + sysconfig.get_path('scripts'))
        assert not missing_path_ok(sh, repo, contaminated)
        assert missing_path_ok(sh, repo, env)
    return subprocess.run([str(sh), str(hook or ROOT / 'tools/hooks/pre-push')] + ([] if remote is None else ['origin', str(remote)]), input=refs, text=True, capture_output=True, env=env, cwd=repo)
def ref_line(local, remote, target='refs/heads/task/test'):
    return f'refs/heads/task/test {local} {target} {remote}\n'
def test_pre_push_without_cat(tmp_path):
    if os.name != 'nt': return
    profile = scanner_profile(tmp_path); repo = tmp_path / 'repo'; repo.mkdir(); remote = tmp_path / 'remote.git'; remote.mkdir(); git(repo, 'init', '-q'); git(repo, 'config', 'user.name', 'fixture'); git(repo, 'config', 'user.email', 'fixture@localhost'); git(remote, 'init', '--bare', '-q')
    (repo / 'a.txt').write_text('safe', encoding='utf-8'); git(repo, 'add', '--', 'a.txt'); git(repo, 'commit', '-qm', 'base'); git(repo, 'push', str(remote), 'HEAD:refs/heads/base')
    (repo / 'b.txt').write_text('safe new', encoding='utf-8'); git(repo, 'add', '--', 'b.txt'); git(repo, 'commit', '-qm', 'new'); head = git(repo, 'rev-parse', 'HEAD'); zero = '0' * 40
    for label, target in [('clean', 'refs/heads/task/test'), ('main', 'refs/heads/main'), ('tag', 'refs/tags/v1')]:
        p = hook_run(tmp_path / label, 'clean', repo, remote, ref_line(head, zero, target), profile, no_cat=True); assert (p.returncode == 0 and p.stdout == '' and p.stderr == '') if label == 'clean' else (p.returncode == 1 and p.stdout == 'refused: destination ref ' + target + '\n' and p.stderr == '')
    p = hook_run(tmp_path / 'missing', 'missing', repo, remote, ref_line(head, zero), profile, no_cat=True); assert p.returncode != 0 and 'detect-secrets unavailable' in p.stderr; p = hook_run(tmp_path / 'no-url', 'clean', repo, None, ref_line(head, zero), profile, no_cat=True); assert p.returncode != 0 and 'remote URL missing' in p.stderr
    p = hook_run(tmp_path / 'no-lf', 'missing', repo, remote, ref_line(head, zero) + ref_line(head, zero, 'refs/heads/main').rstrip('\n'), profile, no_cat=True); assert p.returncode == 1 and p.stdout == 'refused: destination ref refs/heads/main\n' and p.stderr == ''
    p = hook_run(tmp_path / 'scan-error', 'exit3', repo, remote, ref_line(head, zero), profile, no_cat=True); assert p.returncode != 0 and 'scanner exit 3' in p.stderr
def test_pre_push_policy(tmp_path):
    hook = (ROOT / 'tools/hooks/pre-push').read_text(encoding='utf-8'); assert re.search(r'^ON_CRASH=block$', hook, re.M)
    profile = scanner_profile(tmp_path); repo = tmp_path / 'repo'; repo.mkdir(); remote = tmp_path / 'remote.git'; remote.mkdir()
    git(repo, 'init', '-q'); git(repo, 'config', 'user.name', 'fixture'); git(repo, 'config', 'user.email', 'fixture@localhost'); git(remote, 'init', '--bare', '-q')
    (repo / 'example.txt').write_text('safe', encoding='utf-8'); (repo / 'legacy.bin').write_bytes(bytes([255, 0, 254])); git(repo, 'add', '--', 'example.txt', 'legacy.bin'); git(repo, 'commit', '-qm', 'base'); base = git(repo, 'rev-parse', 'HEAD'); git(repo, 'push', str(remote), 'HEAD:refs/heads/baseline')
    (repo / 'new.txt').write_text('new safe content', encoding='utf-8'); git(repo, 'add', '--', 'new.txt'); git(repo, 'commit', '-qm', 'new'); head = git(repo, 'rev-parse', 'HEAD'); zero = '0' * 40
    args = (repo, remote, ref_line(head, zero), profile)
    assert hook_run(tmp_path / 'clean', 'clean', *args).returncode == 0
    actual = tmp_path / 'canonical-temp'; actual.mkdir(); alias = tmp_path / 'alias-temp'
    if os.name == 'nt': subprocess.run(['cmd', '/c', 'mklink', '/J', str(alias), str(actual)], capture_output=True, check=True)
    else: alias.symlink_to(actual, target_is_directory=True)
    assert os.path.normcase(str(alias)) != os.path.normcase(os.path.realpath(alias))
    assert hook_run(tmp_path / 'canonical', 'canonical', *args, temp=alias).returncode == 0
    git(repo, 'replace', head, base); replaced = tmp_path / 'replaced'; p = hook_run(replaced, 'clean', *args); assert p.returncode == 0 and len((replaced / 'scan-log.txt').read_text().splitlines()) == 2; git(repo, 'replace', '-d', head)
    graft = repo / '.git/info/grafts'; graft.write_text(base + '\n', encoding='ascii'); p = hook_run(tmp_path / 'grafts', 'clean', *args); assert p.returncode != 0 and 'grafts' in p.stderr; graft.unlink()
    for label, mode, target, detail in [('secret', 'secret', 'refs/heads/task/test', 'secret detected'), ('unknown', 'exit3', 'refs/heads/task/test', 'scanner exit 3'), ('missing', 'missing', 'refs/heads/task/test', 'detect-secrets unavailable'), ('version', 'version', 'refs/heads/task/test', 'version mismatch'), ('crash', 'exit7', 'refs/heads/task/test', 'scanner exit 7'), ('badjson', 'badjson', 'refs/heads/task/test', 'scanner profile'), ('read_error', 'read_error', 'refs/heads/task/test', 'scanner read warning'), ('missing_canary', 'missing_canary', 'refs/heads/task/test', 'scanner profile'), ('wrong_line', 'wrong_line', 'refs/heads/task/test', 'scanner profile'), ('mismatch', 'mismatch', 'refs/heads/task/test', 'scanner profile'), ('plugin_mismatch', 'plugin_mismatch', 'refs/heads/task/test', 'scanner profile')]:
        p = hook_run(tmp_path / label, mode, repo, remote, ref_line(head, zero, target), profile); assert p.returncode != 0 and 'BLOCKED' in p.stderr and detail in p.stderr, label
    p = hook_run(tmp_path / 'missing_remote', 'clean', repo, tmp_path / 'absent.git', ref_line(head, zero), profile); assert p.returncode != 0 and 'ls-remote' in p.stderr
    p = subprocess.run([str(shell_path()), str(ROOT / 'tools/hooks/pre-push')], cwd=repo, input=ref_line(head, zero), text=True, capture_output=True); assert p.returncode != 0 and 'remote URL missing' in p.stderr
    assert hook_run(tmp_path / 'delete', 'clean', repo, remote, ref_line(zero, base), profile).returncode == 0
    for label, sha, target in [('main', head, 'refs/heads/main'), ('tag', head, 'refs/tags/v1'), ('delete-main', zero, 'refs/heads/main')]:
        p = hook_run(tmp_path / label, 'missing', repo, remote, ref_line(sha, base, target), profile); assert p.returncode == 1 and p.stdout == 'refused: destination ref ' + target + '\n' and p.stderr == ''
    git(repo, 'config', 'remote.fixture.promisor', 'true'); p = hook_run(tmp_path / 'partial', 'clean', repo, remote, ref_line(head, zero), profile); assert p.returncode != 0 and 'partial clone' in p.stderr; git(repo, 'config', '--unset', 'remote.fixture.promisor')
    (Path(git(repo, 'rev-parse', '--git-dir')) if Path(git(repo, 'rev-parse', '--git-dir')).is_absolute() else repo / git(repo, 'rev-parse', '--git-dir')).joinpath('shallow').write_text(base + '\n', encoding='ascii')
    p = hook_run(tmp_path / 'shallow', 'clean', repo, remote, ref_line(head, zero), profile); assert p.returncode != 0 and 'shallow repository' in p.stderr
    (repo / '.git/shallow').unlink()
    (repo / 'old-copy.txt').write_bytes((repo / 'example.txt').read_bytes()); (repo / 'legacy-copy.bin').write_bytes((repo / 'legacy.bin').read_bytes()); git(repo, 'add', '--', 'old-copy.txt', 'legacy-copy.bin'); git(repo, 'commit', '-qm', 'reuse'); reused = git(repo, 'rev-parse', 'HEAD')
    reuse_dir = tmp_path / 'reuse'; p = hook_run(reuse_dir, 'clean', repo, remote, ref_line(reused, zero), profile); assert p.returncode == 0 and len((reuse_dir / 'scan-log.txt').read_text().splitlines()) == 2
    (repo / 'latin.txt').write_bytes(bytes([255]) + b' FAKE_MARKER'); git(repo, 'add', '--', 'latin.txt'); git(repo, 'commit', '-qm', 'latin'); latin = git(repo, 'rev-parse', 'HEAD')
    p = hook_run(tmp_path / 'latin', 'clean', repo, remote, ref_line(latin, zero), profile); assert p.returncode != 0 and 'secret detected' in p.stderr
    git(repo, 'switch', '--detach', base); git(repo, 'switch', '-c', 'binary-test'); (repo / 'binary.bin').write_bytes(bytes([0, 1]) + b'FAKE_MARKER' + bytes([0, 2])); git(repo, 'add', '--', 'binary.bin'); git(repo, 'commit', '-qm', 'binary'); binary = git(repo, 'rev-parse', 'HEAD')
    p = hook_run(tmp_path / 'binary', 'clean', repo, remote, ref_line(binary, zero), profile); assert p.returncode != 0 and 'secret detected' in p.stderr
    p = hook_run(tmp_path / 'multiple', 'clean', repo, remote, ref_line(head, zero) + ref_line(binary, zero, 'refs/heads/task/other'), profile); assert p.returncode != 0 and 'secret detected' in p.stderr
    git(repo, 'switch', '--detach', base); git(repo, 'switch', '-c', 'wide-test'); (repo / 'wide.bin').write_bytes(bytes([0, 1]) + 'FAKE_MARKER'.encode('utf-16le')); git(repo, 'add', '--', 'wide.bin'); git(repo, 'commit', '-qm', 'wide'); wide = git(repo, 'rev-parse', 'HEAD')
    p = hook_run(tmp_path / 'wide', 'clean', repo, remote, ref_line(wide, zero), profile); assert p.returncode != 0 and 'secret detected' in p.stderr
    git(repo, 'switch', '--detach', base); git(repo, 'switch', '-c', 'empty-binary'); (repo / 'empty.bin').write_bytes(bytes([0, 1, 2, 3])); git(repo, 'add', '--', 'empty.bin'); git(repo, 'commit', '-qm', 'empty-binary'); empty_binary = git(repo, 'rev-parse', 'HEAD')
    p = hook_run(tmp_path / 'empty-binary', 'clean', repo, remote, ref_line(empty_binary, zero), profile); assert p.returncode != 0 and 'no scannable strings' in p.stderr
    git(repo, 'switch', '--detach', base); git(repo, 'switch', '-c', 'large-binary'); (repo / 'large.bin').write_bytes(bytes([0]) + b'x' * (8 * 1024 * 1024)); git(repo, 'add', '--', 'large.bin'); git(repo, 'commit', '-qm', 'large-binary'); large_binary = git(repo, 'rev-parse', 'HEAD')
    p = hook_run(tmp_path / 'large-binary', 'clean', repo, remote, ref_line(large_binary, zero), profile); assert p.returncode != 0 and 'binary blob exceeds limit' in p.stderr
    git(repo, 'switch', '--detach', base); git(repo, 'switch', '-c', 'second-ref'); (repo / 'second.txt').write_text('second clean blob', encoding='utf-8'); git(repo, 'add', '--', 'second.txt'); git(repo, 'commit', '-qm', 'second'); second = git(repo, 'rev-parse', 'HEAD')
    both = tmp_path / 'both'; p = hook_run(both, 'clean', repo, remote, ref_line(head, zero) + ref_line(second, zero, 'refs/heads/task/other'), profile); assert p.returncode == 0 and len((both / 'scan-log.txt').read_text().splitlines()) == 4
    git(repo, 'switch', '--detach', base); git(repo, 'switch', '-c', 'filtered-test'); (repo / 'graphic.png').write_text('ordinary', encoding='utf-8'); git(repo, 'add', '--', 'graphic.png'); git(repo, 'commit', '-qm', 'filtered'); filtered = git(repo, 'rev-parse', 'HEAD')
    p = hook_run(tmp_path / 'filtered', 'missing_canary', repo, remote, ref_line(filtered, zero), profile); assert p.returncode != 0 and 'canary' in p.stderr
    git(repo, 'switch', '--detach', base); git(repo, 'switch', '-c', 'many'); names = [f'entry-{i:03d}.txt' for i in range(55)] + ['z-marker.txt']
    for i, name in enumerate(names): (repo / name).write_text('FAKE_MARKER' if name == 'z-marker.txt' else f'fixture-{i:03d}', encoding='utf-8')
    git(repo, 'add', '--', *names); git(repo, 'commit', '-qm', 'many'); many = git(repo, 'rev-parse', 'HEAD')
    late = tmp_path / 'late'; p = hook_run(late, 'clean', repo, remote, ref_line(many, zero), profile); assert p.returncode != 0 and 'secret detected' in p.stderr and len((late / 'scan-log.txt').read_text().splitlines()) > 50
    mid = tmp_path / 'mid'; p = hook_run(mid, 'read_mid', repo, remote, ref_line(many, zero), profile); assert p.returncode != 0 and 'scanner read warning' in p.stderr and len((mid / 'scan-log.txt').read_text().splitlines()) == 26
    empty = tmp_path / 'empty.git'; empty.mkdir(); git(empty, 'init', '--bare', '-q'); fresh = tmp_path / 'fresh'; fresh.mkdir(); git(fresh, 'init', '-q'); git(fresh, 'config', 'user.name', 'fixture'); git(fresh, 'config', 'user.email', 'fixture@localhost')
    (fresh / 'clean.bin').write_bytes(b'\x00ordinary readable text\x00'); git(fresh, 'add', '--', 'clean.bin'); git(fresh, 'commit', '-qm', 'clean binary'); clean_head = git(fresh, 'rev-parse', 'HEAD')
    clean_dir = tmp_path / 'empty-clean'; p = hook_run(clean_dir, 'clean', fresh, empty, ref_line(clean_head, zero), profile); assert p.returncode == 0 and len((clean_dir / 'scan-log.txt').read_text().splitlines()) == 2
    assert hook_run(tmp_path / 'real-clean', 'real', fresh, empty, ref_line(clean_head, zero), profile).returncode == 0
    (fresh / 'real-secret.txt').write_text('key = "' + 'AKIA' + 'N7Y6F8P4M2K9Q3Z5' + '" # pragma: allowlist secret\n', encoding='utf-8'); git(fresh, 'add', '--', 'real-secret.txt'); git(fresh, 'commit', '-qm', 'real marker'); real_head = git(fresh, 'rev-parse', 'HEAD'); p = hook_run(tmp_path / 'real-secret', 'real', fresh, empty, ref_line(real_head, zero), profile); assert p.returncode != 0 and 'secret detected' in p.stderr
    git(fresh, 'switch', '--detach', clean_head)
    (fresh / 'transient.txt').write_text('FAKE_MARKER', encoding='utf-8'); git(fresh, 'add', '--', 'transient.txt'); git(fresh, 'commit', '-qm', 'marker'); (fresh / 'transient.txt').unlink(); git(fresh, 'add', '--', 'transient.txt'); git(fresh, 'commit', '-qm', 'remove marker'); tip = git(fresh, 'rev-parse', 'HEAD')
    p = hook_run(tmp_path / 'empty-history', 'clean', fresh, empty, ref_line(tip, zero), profile); assert p.returncode != 0 and 'secret detected' in p.stderr
    other = tmp_path / 'other'; subprocess.run(['git', 'clone', '-q', str(remote), str(other)], check=True, capture_output=True); git(other, 'config', 'user.name', 'fixture'); git(other, 'config', 'user.email', 'fixture@localhost'); (other / 'future.txt').write_text('new', encoding='utf-8'); git(other, 'add', '--', 'future.txt'); git(other, 'commit', '-qm', 'future'); git(other, 'push', str(remote), 'HEAD:refs/heads/future')
    p = hook_run(tmp_path / 'missing_advertised', 'clean', repo, remote, ref_line(head, zero), profile); assert p.returncode != 0 and 'cat-file' in p.stderr
    closed = tmp_path / 'closure'; closed.mkdir(); bare = tmp_path / 'closure.git'; bare.mkdir(); git(closed, 'init', '-q'); git(closed, 'config', 'user.name', 'fixture'); git(closed, 'config', 'user.email', 'fixture@localhost'); git(bare, 'init', '--bare', '-q')
    (closed / 'base.txt').write_text('closure base', encoding='utf-8'); git(closed, 'add', '--', 'base.txt'); git(closed, 'commit', '-qm', 'base'); oid = git(closed, 'rev-parse', 'HEAD:base.txt'); git(closed, 'push', str(bare), 'HEAD:refs/heads/baseline')
    (closed / 'new.txt').write_text('new', encoding='utf-8'); git(closed, 'add', '--', 'new.txt'); git(closed, 'commit', '-qm', 'new'); closed_head = git(closed, 'rev-parse', 'HEAD'); obj = closed / '.git/objects' / oid[:2] / oid[2:]; obj.chmod(0o666); obj.unlink()
    p = hook_run(tmp_path / 'missing_blob', 'clean', closed, bare, ref_line(closed_head, zero), profile); assert p.returncode != 0 and ('closure' in p.stderr or 'rev-list' in p.stderr)
    real = tmp_path / 'real-scanner'; real.mkdir(); sample = real / 'sample.py'; sample.write_text('access_key = "' + 'AKIA' + 'ABCDEFGHIJKLMNOP' + '" # pragma: allowlist secret\n', encoding='utf-8', newline='\n')
    flags = [x for value in DISABLED for x in ('--disable-filter', value)]
    result = subprocess.run([sys.executable, '-m', 'detect_secrets', '-v', 'scan', '--all-files', '--no-verify', *flags, sample.name], cwd=real, capture_output=True)
    findings = json.loads(result.stdout)['results']; assert result.returncode == 0 and isinstance(findings, dict) and any(findings.values()) and b'Checking file: sample.py' in result.stderr
    large = real / 'large.txt'; large.write_text(('safe line\n' * 100000) + 'access_key = "' + 'AKIA' + 'N7Y6F8P4M2K9Q3Z5' + '"\n', encoding='utf-8', newline='\n')
    result = subprocess.run([sys.executable, '-m', 'detect_secrets', 'scan', '--all-files', '--no-verify', *flags, large.name], cwd=real, capture_output=True); data = json.loads(result.stdout)['results']; assert result.returncode == 0 and any(item.get('line_number') == 100001 for items in data.values() for item in items)
def integrity_repo(tmp_path, text):
    profile = scanner_profile(tmp_path); repo = tmp_path / 'repo'; repo.mkdir(); remote = tmp_path / 'remote.git'; remote.mkdir()
    git(repo, 'init', '-q'); git(repo, 'config', 'user.name', 'fixture'); git(repo, 'config', 'user.email', 'fixture@localhost'); git(remote, 'init', '--bare', '-q')
    (repo / 'blob.txt').write_text(text, encoding='utf-8'); git(repo, 'add', '--', 'blob.txt'); git(repo, 'commit', '-qm', 'fixture')
    return repo, remote, ref_line(git(repo, 'rev-parse', 'HEAD'), '0' * 40), profile
def test_scan_integrity(tmp_path):
    value = __import__('hashlib').sha256(b'TK-0072 synthetic Hex fixture').hexdigest()
    text = 'Nguon JSON SHA256: ' + value + '\n'
    args = integrity_repo(tmp_path, text)
    p = hook_run(tmp_path / 'original', 'real', *args); assert p.returncode != 0 and 'secret detected' in p.stderr
    flags = [x for value in DISABLED for x in ('--disable-filter', value)]
    sample = tmp_path / 'sample.txt'
    hook = (ROOT / 'tools/hooks/pre-push').read_text(encoding='utf-8')
    plugins = re.search(r'^PLUGINS = "([^"]+)"', hook, re.M).group(1).split(); filters = re.search(r'^FILTERS = "([^"]+)"', hook, re.M).group(1).split()
    expected_plugins = [{'name': n, **({'limit': 4.5} if n == 'Base64HighEntropyString' else {'limit': 3.0} if n == 'HexHighEntropyString' else {'keyword_exclude': ''} if n == 'KeywordDetector' else {})} for n in plugins]
    expected_filters = [{'path': 'detect_secrets.filters.heuristic.' + n} for n in filters]
    for body, expected in [(text, [('Hex High Entropy String', 1)]), (text + 'canary = "' + 'AKIA' + 'N7Y6F8P4M2K9Q3Z5' + '"\n', [('AWS Access Key', 2)])]:
        sample.write_text(body, encoding='utf-8')
        p = subprocess.run([sys.executable, '-m', 'detect_secrets', 'scan', '--all-files', '--no-verify', *flags, sample.name], cwd=tmp_path, capture_output=True, check=True)
        data = json.loads(p.stdout); assert sorted((x['type'], x['line_number']) for x in data['results'].get(sample.name, [])) == expected
        canonical = lambda items: sorted(json.dumps(item, sort_keys=True) for item in items)
        assert canonical(data['plugins_used']) == canonical(expected_plugins) and canonical(data['filters_used']) == canonical(expected_filters)
def test_scan_evidence_fail_closed(tmp_path):
    args = integrity_repo(tmp_path, 'ordinary fixture\n')
    for mode, detail in [('no_progress', 'did not confirm'), ('foreign_result', 'scanner profile'), ('missing_canary', 'canary'), ('duplicate_canary', 'canary'), ('wrong_line', 'canary'), ('mismatch', 'scanner profile'), ('exit3', 'scanner exit 3'), ('read_error', 'scanner read warning')]:
        p = hook_run(tmp_path / mode, mode, *args); assert p.returncode != 0 and detail in p.stderr, mode
    if os.name == 'nt':
        p = hook_run(tmp_path / 'without-utf8', 'real_no_utf8', *args); assert p.returncode != 0 and 'canary' in p.stderr
def test_scan_no_added_newline(tmp_path):
    args = integrity_repo(tmp_path, 'ordinary fixture')
    p = hook_run(tmp_path / 'no-newline', 'no_newline', *args); assert p.returncode == 0
def requirements_errors(requirements, readme):
    issues = []
    if not re.search(r'(?m)^detect-secrets==\d+\.\d+\.\d+$', requirements):
        issues.append('pin_missing')
    section = readme.partition('## O3.4')[2]
    tokens = ('TK-0056', 'pip install -r tools/requirements.txt', 'detect-secrets --version', 'core.hooksPath')
    if not section or not all(x in section for x in tokens) or [section.index(x) for x in tokens] != sorted(section.index(x) for x in tokens):
        issues.append('instructions_missing')
    return issues
def test_requirements_and_readme():
    req = (ROOT / 'tools/requirements.txt').read_text(encoding='utf-8'); doc = (ROOT / 'tools/README.md').read_text(encoding='utf-8')
    assert requirements_errors(req, doc) == []
    assert 'pin_missing' in requirements_errors(re.sub(r'(?m)^detect-secrets==[^\n]+$', 'detect-secrets', req), doc)
    assert 'instructions_missing' in requirements_errors(req, doc.replace('O3.4', ''))
    assert 'instructions_missing' in requirements_errors(req, '## O3.4\nTK-0056 core.hooksPath pip install -r tools/requirements.txt detect-secrets --version')
def short_hook(tmp_path):
    text = (ROOT / 'tools/hooks/pre-push').read_text(encoding='utf-8')
    short = text.replace('HOOK_TIMEOUT = 120', 'HOOK_TIMEOUT = 3').replace('HOOK_GRACE = 30', 'HOOK_GRACE = 5').replace('timeout=120', 'timeout=3')
    assert 'HOOK_TIMEOUT = 3' in short and 'HOOK_GRACE = 5' in short
    path = tmp_path / 'pre-push-short'
    path.write_text(short, encoding='utf-8', newline='\n')
    return path
def hang_driver(tmp_path):
    path = tmp_path / 'hang_driver.py'
    path.write_text('import pathlib, sys, time\npathlib.Path(sys.argv[1]).write_text("started", encoding="utf-8")\ntime.sleep(float(sys.argv[2]))\n', encoding='utf-8', newline='\n')
    return path.as_posix()
def hang_stub(tmp_path, token):
    py = Path(sys.executable).as_posix()
    driver = hang_driver(tmp_path)
    outside = tmp_path / 'outside'
    outside.mkdir(exist_ok=True)
    mark = {name: (tmp_path / ('mark-' + name + '.txt')).as_posix() for name in 'abc'}
    return ('#!/bin/sh\n'
        'if [ "$1" = "--version" ]; then echo 1.5.0; exit 0; fi\n'
        f'( cd "{outside.as_posix()}"; "{py}" "{driver}" "{mark["c"]}" 90 {token}-c <&- >/dev/null 2>&1 & )\n'
        f'( "{py}" "{driver}" "{mark["b"]}" 60 {token}-b & )\n'
        f'"{py}" "{driver}" "{mark["a"]}" 60 {token}-a\n')
def hook_hang_run(tmp_path, token, repo, remote, refs, hook, temp):
    sh = shell_path()
    bin_dir = tmp_path / 'bin'
    bin_dir.mkdir(parents=True, exist_ok=True)
    stub = bin_dir / 'detect-secrets'
    stub.write_text(hang_stub(tmp_path, token), encoding='utf-8', newline='\n')
    stub.chmod(0o755)
    git_root = Path(shutil.which('git')).resolve().parent.parent
    env = os.environ.copy()
    env['PATH'] = os.pathsep.join([str(bin_dir), str(Path(sys.executable).parent), str(Path(shutil.which('git')).resolve().parent), str(sh.parent), str(git_root / 'usr/bin')])
    env.update(TEMP=str(temp), TMP=str(temp), TMPDIR=str(temp))
    return subprocess.run([str(sh), str(hook), 'origin', str(remote)], input=refs, text=True, capture_output=True, env=env, cwd=repo)
def outgoing_repo(tmp_path):
    repo = tmp_path / 'repo'; repo.mkdir(); remote = tmp_path / 'remote.git'; remote.mkdir()
    git(repo, 'init', '-q'); git(repo, 'config', 'user.name', 'fixture'); git(repo, 'config', 'user.email', 'fixture@localhost'); git(remote, 'init', '--bare', '-q')
    (repo / 'base.txt').write_text('base', encoding='utf-8'); git(repo, 'add', '--', 'base.txt'); git(repo, 'commit', '-qm', 'base'); git(repo, 'push', str(remote), 'HEAD:refs/heads/baseline')
    (repo / 'new.txt').write_text('new safe content', encoding='utf-8'); git(repo, 'add', '--', 'new.txt'); git(repo, 'commit', '-qm', 'new')
    return repo, remote, ref_line(git(repo, 'rev-parse', 'HEAD'), '0' * 40)
def marked_pids(token):
    script = 'Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -and $_.CommandLine.Contains($env:TK_TOKEN) } | ForEach-Object { $_.ProcessId }'
    out = subprocess.run(['powershell', '-NoProfile', '-NonInteractive', '-Command', script], capture_output=True, text=True, env=dict(os.environ, TK_TOKEN=token)).stdout
    return [int(item) for item in out.split()]
def kill_marked(token):
    for pid in marked_pids(token):
        subprocess.run(['taskkill', '/F', '/T', '/PID', str(pid)], capture_output=True)
def test_pre_push_timeout_returns(tmp_path):
    if os.name != 'nt': return
    token = 'tk0075' + uuid.uuid4().hex
    repo, remote, refs = outgoing_repo(tmp_path)
    temp = tmp_path / 'temp'; temp.mkdir()
    try:
        start = time.monotonic()
        p = hook_hang_run(tmp_path, token, repo, remote, refs, short_hook(tmp_path), temp)
        elapsed = time.monotonic() - start
        assert elapsed <= 20
        assert p.returncode == 1 and 'BLOCKED: command timed out' in p.stderr
        assert 'WARNING: job object unavailable' not in p.stderr
        assert all((tmp_path / ('mark-' + name + '.txt')).is_file() for name in 'abc')
    finally:
        kill_marked(token)
def test_pre_push_timeout_cleans_up(tmp_path):
    if os.name != 'nt': return
    token = 'tk0075' + uuid.uuid4().hex
    repo, remote, refs = outgoing_repo(tmp_path)
    temp = tmp_path / 'temp'; temp.mkdir()
    try:
        p = hook_hang_run(tmp_path, token, repo, remote, refs, short_hook(tmp_path), temp)
        assert p.returncode == 1 and 'BLOCKED: command timed out' in p.stderr
        assert 'WARNING: job object unavailable' not in p.stderr
        assert all((tmp_path / ('mark-' + name + '.txt')).is_file() for name in 'abc')
        deadline = time.monotonic() + 10
        while marked_pids(token) and time.monotonic() < deadline:
            time.sleep(0.5)
        assert marked_pids(token) == []
        assert list(temp.glob('pre-push-scan-*')) == []
    finally:
        kill_marked(token)
def test_pre_push_after_timeout(tmp_path):
    if os.name != 'nt': return
    token = 'tk0075' + uuid.uuid4().hex
    repo, remote, refs = outgoing_repo(tmp_path)
    temp = tmp_path / 'temp'; temp.mkdir()
    try:
        p = hook_hang_run(tmp_path, token, repo, remote, refs, short_hook(tmp_path), temp)
        assert p.returncode == 1 and 'BLOCKED: command timed out' in p.stderr
    finally:
        kill_marked(token)
    profile = scanner_profile(tmp_path)
    after = hook_run(tmp_path / 'after', 'clean', repo, remote, refs, profile, temp=temp)
    assert after.returncode == 0 and 'BLOCKED' not in after.stderr

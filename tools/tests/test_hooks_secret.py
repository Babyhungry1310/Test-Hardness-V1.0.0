import copy
import json
import os
import re
import shutil
import subprocess
import sys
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
def hook_run(tmp_path, scanner, ref='refs/heads/task/test'):
    sh = shell_path(); bin_dir = tmp_path / 'bin'; bin_dir.mkdir(parents=True, exist_ok=True)
    stub = bin_dir / 'detect-secrets'
    if scanner is not None:
        stub.write_text('#!/bin/sh\n' + scanner + '\n', encoding='utf-8', newline='\n'); stub.chmod(0o755)
    env = os.environ.copy(); env['PATH'] = os.pathsep.join([str(bin_dir), str(Path(sys.executable).parent), str(sh.parent)])
    refs = f'refs/heads/task/test abc {ref} def\n'
    return subprocess.run([str(sh), str(ROOT / 'tools/hooks/pre-push')], input=refs, text=True, capture_output=True, env=env)
def test_pre_push_policy(tmp_path):
    hook = (ROOT / 'tools/hooks/pre-push').read_text(encoding='utf-8'); assert re.search(r'^ON_CRASH=block$', hook, re.M)
    clean = "printf '%s' '{\"results\":{}}'"
    p = hook_run(tmp_path / 'clean', clean); assert p.returncode == 0
    for label, script, ref in [('secret', "printf '%s' '{\"results\":{\"x\":[{}]}}'", 'refs/heads/task/test'), ('main', clean, 'refs/heads/main'), ('tag', clean, 'refs/tags/v1'), ('unknown', 'exit 3', 'refs/heads/task/test'), ('missing', None, 'refs/heads/task/test'), ('crash', 'exit 7', 'refs/heads/task/test'), ('badjson', "printf '%s' invalid", 'refs/heads/task/test')]:
        folder = tmp_path / label; folder.mkdir()
        p = hook_run(folder, script, ref); assert p.returncode != 0 and 'BLOCKED' in p.stderr, label
def requirements_errors(requirements, readme):
    issues = []
    if not re.search(r'(?m)^detect-secrets==\d+\.\d+\.\d+$', requirements):
        issues.append('pin_missing')
    if not all(x in readme for x in ('O3.4', 'TK-0056', 'pip install -r tools/requirements.txt', 'detect-secrets', 'core.hooksPath')):
        issues.append('instructions_missing')
    return issues
def test_requirements_and_readme():
    req = (ROOT / 'tools/requirements.txt').read_text(encoding='utf-8'); doc = (ROOT / 'tools/README.md').read_text(encoding='utf-8')
    assert requirements_errors(req, doc) == []
    assert 'pin_missing' in requirements_errors(re.sub(r'(?m)^detect-secrets==[^\n]+$', 'detect-secrets', req), doc)
    assert 'instructions_missing' in requirements_errors(req, doc.replace('O3.4', ''))

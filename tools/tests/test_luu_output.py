import hashlib
import importlib.util
import re
import subprocess
import sys
import time
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[2]
TOOL = ROOT / 'tools' / 'luu_output.py'
spec = importlib.util.spec_from_file_location('luu_output', TOOL)
lo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lo)
HEADER = re.compile(r'^LUU_OUTPUT (\w+) \| exit (-?\d+) \| (\d+) dong \| (\d+) byte \| [\d.]+ s \| sha256:([0-9a-f]{64}) \| (.+)$')
def call(tmp_path, code, *extra, ten='t'):
    script = tmp_path / f'child_{ten}.py'
    script.write_text(code, encoding='utf-8')
    cmd = [sys.executable, '-X', 'utf8', str(TOOL), '--task', 'TK-0999', '--run', 'R1', '--ten', ten, '--thu-muc', str(tmp_path / 'logs'), *extra, '--', sys.executable, '-X', 'utf8', str(script)]
    p = subprocess.run(cmd, capture_output=True, timeout=120)
    out = p.stdout.decode('utf-8')
    head = HEADER.match(out.splitlines()[0])
    assert head, out
    return p.returncode, out, head, Path(head.group(6))
def test_log_bytes_identical_and_hash(tmp_path):
    code = "import sys\nsys.stdout.buffer.write('dòng một\\r\\nhai\\n'.encode('utf-8') + b'x' * 1048576 + b'\\n')\nsys.stdout.flush()\nsys.stderr.write('lỗi\\n')\n"
    rc, out, head, log = call(tmp_path, code)
    data = log.read_bytes()
    assert data.startswith('dòng một\r\nhai\n'.encode('utf-8'))
    assert 'lỗi'.encode('utf-8') in data
    assert len(data) == int(head.group(4))
    assert hashlib.sha256(data).hexdigest() == head.group(5)
    assert rc == 0 and head.group(1) == 'PASS'
@pytest.mark.parametrize('exit_code', [0, 1, 3])
def test_exit_code_passthrough(tmp_path, exit_code):
    rc, out, head, log = call(tmp_path, f'import sys\nprint("x")\nsys.exit({exit_code})\n')
    assert rc == exit_code and int(head.group(2)) == exit_code
    assert head.group(1) == ('PASS' if exit_code == 0 else 'FAIL')
def test_fail_excerpt_head_tail(tmp_path):
    rc, out, head, log = call(tmp_path, 'import sys\nfor i in range(100):\n    print(f"L{i}")\nsys.exit(1)\n')
    body = out.splitlines()[1:]
    assert body[:10] == [f'L{i}' for i in range(10)]
    assert body[-30:] == [f'L{i}' for i in range(70, 100)]
    assert len(body) == 41
    assert len(log.read_bytes().splitlines()) == 100
def test_fail_short_output_not_duplicated(tmp_path):
    rc, out, head, log = call(tmp_path, 'import sys\nfor i in range(5):\n    print(f"L{i}")\nsys.exit(1)\n')
    assert out.splitlines()[1:] == [f'L{i}' for i in range(5)]
def test_pass_excerpt_last_line(tmp_path):
    rc, out, head, log = call(tmp_path, 'for i in range(50):\n    print(f"L{i}")\n')
    assert out.splitlines()[1:] == ['L49']
def test_excerpt_cap(tmp_path):
    rc, out, head, log = call(tmp_path, 'import sys\nprint("y" * 1048576)\nsys.exit(1)\n')
    body = '\n'.join(out.splitlines()[1:])
    assert len(body.encode('utf-8')) < 8192 + 200
    assert '[trich da rut gon: 8192/' in body
    assert len(log.read_bytes()) > 1048576
def test_not_found_marked_incomplete(tmp_path):
    cmd = [sys.executable, str(TOOL), '--task', 'TK-0999', '--run', 'R1', '--ten', 'nf', '--thu-muc', str(tmp_path / 'logs'), '--', str(tmp_path / 'khong_co_lenh_nay')]
    p = subprocess.run(cmd, capture_output=True, timeout=60)
    out = p.stdout.decode('utf-8')
    assert p.returncode == lo.NOT_FOUND
    assert out.startswith('LUU_OUTPUT LOI_WRAPPER') and 'LOG_CHUA_DAY_DU' in out
    assert list((tmp_path / 'logs').glob('TK-0999_R1_nf_*.log'))
def test_timeout_kills_tree(tmp_path):
    code = "import subprocess, sys, time\nsubprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])\nprint('bat dau', flush=True)\ntime.sleep(60)\n"
    start = time.monotonic()
    rc, out, head, log = call(tmp_path, code, '--timeout', '3')
    assert time.monotonic() - start < 40
    assert rc == lo.TIMEOUT and head.group(1) == 'LOI_WRAPPER'
    assert 'LOG_CHUA_DAY_DU' in out
    assert b'bat dau' in log.read_bytes()
def test_same_name_never_overwrites(tmp_path):
    rc1, out1, head1, log1 = call(tmp_path, 'print("lan 1")\n', ten='g')
    first = log1.read_bytes()
    rc2, out2, head2, log2 = call(tmp_path, 'print("lan 2")\n', ten='g')
    assert log1 != log2
    assert log1.read_bytes() == first
    assert log1.name.endswith('_01.log') and log2.name.endswith('_02.log')
def test_log_folder_unwritable(tmp_path):
    blocker = tmp_path / 'la_tep'
    blocker.write_text('x', encoding='utf-8')
    cmd = [sys.executable, str(TOOL), '--task', 'TK-0999', '--run', 'R1', '--ten', 'w', '--thu-muc', str(blocker), '--', sys.executable, '-c', 'print(1)']
    p = subprocess.run(cmd, capture_output=True, timeout=60)
    assert p.returncode == lo.WRAPPER_ERROR
    assert p.stdout.decode('utf-8').startswith('LUU_OUTPUT LOI_WRAPPER')
def test_rejects_bad_name():
    with pytest.raises(SystemExit):
        lo.parse(['--task', '../x', '--run', 'R1', '--ten', 't', '--thu-muc', 'd', '--', 'echo'])

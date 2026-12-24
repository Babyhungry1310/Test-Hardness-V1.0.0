import ctypes
import hashlib
import importlib.util
import io
import os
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
def run_main(argv):
    try:
        return lo.main(argv)
    except Exception as exc:
        raise AssertionError(f'TRACEBACK_NGOAI_KIEM_SOAT: {exc!r}') from exc
def marker(lines):
    assert len(lines) > 1 and lines[1].startswith('LOG_CHUA_DAY_DU | '), 'THIEU_DAU_LOG_CHUA_DAY_DU'
    return lines[1]
def make_driver(tmp_path, patch):
    path = tmp_path / 'driver.py'
    path.write_text(f'''import importlib.util, io, sys
spec = importlib.util.spec_from_file_location('luu_output', {str(TOOL)!r})
lo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lo)
{patch}
sys.exit(lo.main(sys.argv[1:]))
''', encoding='utf-8')
    return path
def call(tmp_path, code, *extra, ten='t', tool=TOOL):
    script = tmp_path / f'child_{ten}.py'
    script.write_text(code, encoding='utf-8')
    cmd = [sys.executable, '-X', 'utf8', str(tool), '--task', 'TK-0999', '--run', 'R1', '--ten', ten, '--thu-muc', str(tmp_path / 'logs'), *extra, '--', sys.executable, '-X', 'utf8', str(script)]
    p = subprocess.run(cmd, capture_output=True, timeout=120)
    out = p.stdout.decode('utf-8')
    assert p.stderr == b'', f'STDERR_KHONG_RONG: {p.stderr.splitlines()[-1]!r}'
    head = HEADER.match(out.splitlines()[0])
    assert head, out
    return p.returncode, out, head, Path(head.group(6))
@pytest.mark.parametrize('exit_code', [0, 3])
def test_log_bytes_identical_and_hash(tmp_path, exit_code):
    out_bytes = 'dòng một\r\nhai\n'.encode('utf-8') + bytes(range(256)) * 4096 + b'\n'
    err_bytes = 'lỗi\n'.encode('utf-8')
    payload = tmp_path / 'payload.bin'
    payload.write_bytes(out_bytes)
    code = f"import sys, pathlib\nsys.stdout.buffer.write(pathlib.Path({str(payload)!r}).read_bytes())\nsys.stdout.flush()\nsys.stderr.buffer.write({err_bytes!r})\nsys.stderr.flush()\nsys.exit({exit_code})\n"
    rc, out, head, log = call(tmp_path, code)
    expected = out_bytes + err_bytes
    data = log.read_bytes()
    same = data == expected
    assert same, f'LOG_KHAC_BYTE_GOC: {len(data)}/{len(expected)}'
    assert int(head.group(4)) == len(expected), 'SAI_SO_BYTE'
    assert head.group(5) == hashlib.sha256(expected).hexdigest(), 'SAI_SHA256'
    assert (rc, head.group(1)) == (exit_code, 'FAIL' if exit_code else 'PASS'), f'SAI_MA_THOAT: {rc}'
@pytest.mark.parametrize('exit_code', [0, 1, 3])
def test_exit_code_passthrough(tmp_path, exit_code):
    rc, out, head, log = call(tmp_path, f'import sys\nprint("x")\nsys.exit({exit_code})\n')
    assert rc == exit_code and int(head.group(2)) == exit_code, f'SAI_MA_THOAT: {rc}'
    assert head.group(1) == ('PASS' if exit_code == 0 else 'FAIL')
def test_fail_excerpt_head_tail(tmp_path):
    rc, out, head, log = call(tmp_path, 'import sys\nfor i in range(100):\n    print(f"L{i}")\nsys.exit(1)\n')
    body = out.splitlines()[1:]
    assert body[:10] == [f'L{i}' for i in range(10)]
    assert body[-30:] == [f'L{i}' for i in range(70, 100)]
    assert len(body) == 41, f'SAI_SO_DONG_TRICH: {len(body)}'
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
    assert len(body.encode('utf-8')) < 8192 + 200, 'VUOT_TRAN_TRICH'
    assert '[trich da rut gon: 8192/' in body
    assert len(log.read_bytes()) > 1048576
@pytest.mark.parametrize('name, reason', [('khong_co_lenh_nay', 'khong tim thay lenh'), ('.', 'khong khoi chay duoc')], ids=['khong_co', 'thu_muc'])
def test_not_found_marked_incomplete(tmp_path, name, reason):
    cmd = [sys.executable, str(TOOL), '--task', 'TK-0999', '--run', 'R1', '--ten', 'nf', '--thu-muc', str(tmp_path / 'logs'), '--', str(tmp_path / name)]
    p = subprocess.run(cmd, capture_output=True, timeout=60)
    out = p.stdout.decode('utf-8')
    assert p.returncode == lo.NOT_FOUND, f'SAI_MA_THOAT: {p.returncode}'
    assert out.startswith('LUU_OUTPUT LOI_WRAPPER') and reason in marker(out.splitlines())
    assert list((tmp_path / 'logs').glob('TK-0999_R1_nf_*.log'))
BEAT = "import os, sys, time\nfor _ in range(600):\n    with open(sys.argv[1], 'a') as f:\n        f.write(f'{os.getpid()}\\n')\n    time.sleep(0.05)\n"
def test_timeout_kills_tree(tmp_path):
    beats = [tmp_path / 'nhip_con.txt', tmp_path / 'nhip_chau.txt']
    code = f"import os, subprocess, sys\nsubprocess.Popen([sys.executable, '-c', {BEAT!r}, {str(beats[1])!r}], cwd=os.path.dirname(sys.executable))\nprint('bat dau', flush=True)\nsys.argv[1:] = [{str(beats[0])!r}]\nexec({BEAT!r})\n"
    start = time.monotonic()
    rc, out, head, log = call(tmp_path, code, '--timeout', '3')
    assert time.monotonic() - start < 30
    before = [p.read_text().split() if p.exists() else [] for p in beats]
    assert all(len(x) >= 3 for x in before), f'CON_CHAU_CHUA_DUOC_TAO: {[len(x) for x in before]}'
    assert len({pid for x in before for pid in x}) == 2, 'CON_VA_CHAU_PHAI_LA_HAI_TIEN_TRINH'
    time.sleep(1)
    assert [p.read_text().split() for p in beats] == before, 'CON_CHAU_CON_SONG_SAU_TIMEOUT'
    assert rc == lo.TIMEOUT and head.group(1) == 'LOI_WRAPPER', f'HET_GIO_PHAI_LA_124: {rc}'
    assert 'het thoi gian 3 s' in marker(out.splitlines())
    assert b'bat dau' in log.read_bytes()
def test_timeout_kills_orphan_grandchild(tmp_path):
    beats = tmp_path / 'nhip_mo_coi.txt'
    quiet = 'stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd=os.path.dirname(sys.executable)'
    middle = f"import os, subprocess, sys\nsubprocess.Popen([sys.executable, '-c', {BEAT!r}, {str(beats)!r}], {quiet})\n"
    code = f"import subprocess, sys, time\nsubprocess.run([sys.executable, '-c', {middle!r}], check=True)\nprint('trung gian da thoat', flush=True)\ntime.sleep(60)\n"
    rc, out, head, log = call(tmp_path, code, '--timeout', '3')
    before = beats.read_text().split() if beats.exists() else []
    assert len(before) >= 3 and b'trung gian da thoat' in log.read_bytes(), f'CHAU_MO_COI_CHUA_DUOC_TAO: {len(before)}'
    time.sleep(1)
    assert beats.read_text().split() == before, 'CHAU_MO_COI_CON_SONG_SAU_TIMEOUT'
    assert rc == lo.TIMEOUT, f'HET_GIO_PHAI_LA_124: {rc}'
    assert 'het thoi gian 3 s' in marker(out.splitlines())
@pytest.mark.parametrize('exit_code', [0, 3])
def test_console_not_utf8_keeps_exit_code(tmp_path, exit_code):
    env = {k: v for k, v in os.environ.items() if k != 'PYTHONUTF8'}
    env['PYTHONIOENCODING'] = 'cp1252'
    code = f"import sys; sys.stdout.buffer.write('d\\u1ed9ng \\U0001f600\\n'.encode('utf-8') + b'\\xff\\n'); sys.exit({exit_code})"
    p = subprocess.run([sys.executable, str(TOOL), '--task', 'TK-0999', '--run', 'R1', '--ten', 'cp', '--thu-muc', str(tmp_path / 'thư mục'), '--', sys.executable, '-c', code], capture_output=True, env=env, timeout=60)
    assert p.stderr == b'', f'TRACEBACK_NGOAI_KIEM_SOAT: {p.stderr.splitlines()[-1]!r}'
    out = p.stdout.decode('utf-8')
    assert p.returncode == exit_code and 'thư mục' in out and '\ufffd' in out, f'SAI_MA_THOAT: {p.returncode}'
def test_same_name_never_overwrites(tmp_path):
    rc1, out1, head1, log1 = call(tmp_path, 'print("lan 1")\n', ten='g')
    first = log1.read_bytes()
    rc2, out2, head2, log2 = call(tmp_path, 'print("lan 2")\n', ten='g')
    assert log1 != log2, 'LOG_TRUNG_TEN'
    assert log1.read_bytes() == first
    assert log1.name.endswith('_01.log') and log2.name.endswith('_02.log')
def test_log_folder_unwritable(tmp_path):
    blocker = tmp_path / 'la_tep'
    blocker.write_text('x', encoding='utf-8')
    cmd = [sys.executable, str(TOOL), '--task', 'TK-0999', '--run', 'R1', '--ten', 'w', '--thu-muc', str(blocker), '--', sys.executable, '-c', 'print(1)']
    p = subprocess.run(cmd, capture_output=True, timeout=60)
    assert p.stderr == b'', f'TRACEBACK_NGOAI_KIEM_SOAT: {p.stderr.splitlines()[-1]!r}'
    assert p.returncode == lo.WRAPPER_ERROR
    assert p.stdout.decode('utf-8').startswith('LUU_OUTPUT LOI_WRAPPER')
    assert 'khong tao duoc log' in marker(p.stdout.decode('utf-8').splitlines())
def test_rejects_bad_name():
    with pytest.raises(SystemExit):
        lo.parse(['--task', '../x', '--run', 'R1', '--ten', 't', '--thu-muc', 'd', '--', 'echo'])
def test_rejects_bad_timeout():
    for value in ('inf', 'nan', '0', '-1', '1e12'):
        try:
            code = lo.parse(['--task', 'TK-0999', '--run', 'R1', '--ten', 't', '--thu-muc', 'd', '--timeout', value, '--', 'x']).timeout
        except SystemExit as exc:
            code = f'exit {exc.code}'
        assert code == 'exit 2', f'NHAN_TIMEOUT_SAI: {value}'
def test_unit_parse_accepts_and_rejects():
    a = lo.parse(['--task', 'TK-0999', '--run', 'R1', '--ten', 'gate', '--thu-muc', 'd', '--', 'echo', 'x'])
    assert a.lenh == ['echo', 'x'] and (a.dau, a.duoi, a.tran_trich) == (10, 30, 8192)
    for bad in (['--task', 'TK-0999', '--run', 'R1', '--ten', 'g', '--thu-muc', 'd'], ['--task', 'TK-0999', '--run', 'R1', '--ten', 'g', '--thu-muc', 'd', '--dau', '-1', '--', 'x'], ['--task', 'a/b', '--run', 'R1', '--ten', 'g', '--thu-muc', 'd', '--', 'x']):
        with pytest.raises(SystemExit):
            lo.parse(bad)
def test_unit_open_log_numbers_and_never_overwrites(tmp_path):
    p1, s1 = lo.open_log(tmp_path / 'logs', 'TK-0999_R1_g')
    s1.write(b'mot'); s1.close()
    p2, s2 = lo.open_log(tmp_path / 'logs', 'TK-0999_R1_g')
    s2.close()
    assert p1.name.endswith('_01.log') and p2.name.endswith('_02.log') and p1.read_bytes() == b'mot', 'LOG_TRUNG_TEN'
def test_unit_open_log_bad_folder_raises(tmp_path):
    blocker = tmp_path / 'tep'
    blocker.write_text('x', encoding='utf-8')
    with pytest.raises(OSError):
        lo.open_log(blocker, 'TK-0999_R1_g')
def test_unit_excerpt_rules():
    data = '\n'.join(f'L{i}' for i in range(100)).encode('utf-8')
    assert lo.excerpt(data, True, 10, 30, 8192) == 'L99'
    fail = lo.excerpt(data, False, 10, 30, 8192).splitlines()
    assert fail[:10] == [f'L{i}' for i in range(10)] and fail[-30:] == [f'L{i}' for i in range(70, 100)] and len(fail) == 41, f'SAI_SO_DONG_TRICH: {len(fail)}'
    short = b'a\nb\nc'
    assert lo.excerpt(short, False, 10, 30, 8192) == 'a\nb\nc'
    big = lo.excerpt(b'y' * 20000, False, 10, 30, 8192)
    assert '[trich da rut gon: 8192/20000 byte]' in big and len(big.encode('utf-8')) < 8192 + 64, 'VUOT_TRAN_TRICH'
    assert lo.excerpt(b'A\nB\nC\nD', False, 1, 0, 8192).splitlines() == ['A', '... (3 dong bo qua) ...'], 'DUOI_0_LAP_OUTPUT'
    long_head = ('H' * 10000 + '\n' + '\n'.join(f'M{i}' for i in range(60)) + '\nLAST').encode('utf-8')
    cut = lo.excerpt(long_head, False, 10, 30, 8192)
    assert cut.endswith('LAST') and '[trich da rut gon:' in cut and len(cut.encode('utf-8')) < 8192 + 64, 'MAT_DONG_CUOI'
def test_unit_kill_tree_reports_problems(monkeypatch):
    class Done:
        returncode = 1
    class Proc:
        pid = 4242
        def wait(self, timeout=None):
            raise subprocess.TimeoutExpired('x', timeout)
    monkeypatch.setattr(lo.os, 'name', 'nt')
    seen = []
    monkeypatch.setattr(lo.subprocess, 'run', lambda cmd, **k: seen.append(cmd) or Done())
    problem = lo.kill_tree(Proc())
    assert '/T' in seen[0], 'TASKKILL_THIEU_T'
    assert 'taskkill tra ma 1' in problem and 'chua dung' in problem, f'THIEU_LY_DO: {problem}'
def test_unit_main_create_log_error_has_marker(monkeypatch, capsys, tmp_path):
    def boom(folder, stem):
        raise PermissionError('cam ghi')
    monkeypatch.setattr(lo, 'open_log', boom)
    rc = run_main(['--task', 'TK-0999', '--run', 'R1', '--ten', 'g', '--thu-muc', str(tmp_path / 'x\udcff'), '--', sys.executable, '-c', 'print(1)'])
    out = capsys.readouterr().out.splitlines()
    assert rc == lo.WRAPPER_ERROR and out[0].startswith('LUU_OUTPUT LOI_WRAPPER') and 'khong tao duoc log' in marker(out)
def test_unit_main_read_back_error_has_marker(monkeypatch, capsys, tmp_path):
    real = lo.Path.read_bytes
    def flaky(self):
        if self.suffix == '.log':
            raise OSError('doc hong')
        return real(self)
    monkeypatch.setattr(lo.Path, 'read_bytes', flaky)
    rc = run_main(['--task', 'TK-0999', '--run', 'R1', '--ten', 'g', '--thu-muc', str(tmp_path), '--', sys.executable, '-c', 'print(1)'])
    out = capsys.readouterr().out.splitlines()
    assert rc == lo.WRAPPER_ERROR and out[0].startswith('LUU_OUTPUT LOI_WRAPPER') and 'khong doc lai duoc log' in marker(out)
class FakeLog(io.FileIO):
    calls, limit, fail_at, close_fails, delay = 0, None, None, False, 0
    def write(self, data):
        self.calls += 1
        if self.fail_at and self.calls >= self.fail_at:
            raise OSError(28, 'dia day gia lap')
        time.sleep(self.delay)
        return super().write(data[:self.limit])
    def close(self):
        super().close()
        if self.close_fails:
            raise OSError(5, 'dong hong gia lap')
def main_fake(monkeypatch, capsys, tmp_path, code, *extra, **faults):
    script = tmp_path / 'child.py'
    script.write_text(code, encoding='utf-8')
    path = tmp_path / 'gia.log'
    log = FakeLog(path, 'xb')
    vars(log).update(faults)
    monkeypatch.setattr(lo, 'open_log', lambda folder, stem: (path, log))
    rc = run_main(['--task', 'TK-0999', '--run', 'R1', '--ten', 'g', '--thu-muc', str(tmp_path), *extra, '--', sys.executable, '-X', 'utf8', str(script)])
    text = capsys.readouterr()
    assert text.err == '', f'STDERR_KHONG_RONG: {text.err.splitlines()[-1]}'
    return rc, text.out.splitlines(), path.read_bytes(), log
@pytest.mark.parametrize('fault, reason', [('tao', 'khong tao duoc log'), ('doc', 'khong doc lai duoc log'), ('dong', 'loi dong log')], ids=['tao', 'doc', 'dong'])
def test_log_fault_in_real_process_no_traceback(tmp_path, fault, reason):
    driver = make_driver(tmp_path, f'''def hong(*a, **k):
    raise OSError(5, 'loi gia lap')
class Log(io.FileIO):
    def close(self):
        super().close()
        hong()
real = lo.open_log
def open_close_fails(folder, stem):
    path, stream = real(folder, stem)
    stream.close()
    return path, Log(path, 'wb')
if {fault!r} == 'tao':
    lo.open = hong
elif {fault!r} == 'doc':
    lo.Path.read_bytes = hong
else:
    lo.open_log = open_close_fails
''')
    p = subprocess.run([sys.executable, '-X', 'utf8', str(driver), '--task', 'TK-0999', '--run', 'R1', '--ten', 'g', '--thu-muc', str(tmp_path / 'logs'), '--', sys.executable, '-c', 'print(1)'], capture_output=True, timeout=60)
    out = p.stdout.decode('utf-8').splitlines()
    assert p.stderr == b'', f'TRACEBACK_NGOAI_KIEM_SOAT: {p.stderr.splitlines()[-1]!r}'
    assert p.returncode == lo.WRAPPER_ERROR and out[0].startswith('LUU_OUTPUT LOI_WRAPPER | exit 125 |'), f'LOI_LOG_KHONG_RA_125: {p.returncode}'
    assert reason in marker(out) and 'loi gia lap' in marker(out)
@pytest.mark.parametrize('exit_code', [0, 3])
def test_write_error_midway_marks_125(monkeypatch, capsys, tmp_path, exit_code):
    done = tmp_path / 'con_chay_het.txt'
    code = f"import sys, pathlib\nsys.stdout.buffer.write(b'x' * 3000000)\nsys.stdout.flush()\npathlib.Path({str(done)!r}).write_text('x')\nsys.exit({exit_code})\n"
    rc, out, data, log = main_fake(monkeypatch, capsys, tmp_path, code, '--timeout', '60', fail_at=2)
    assert rc == lo.WRAPPER_ERROR, f'LOI_GHI_KHONG_RA_125: {rc}'
    assert out[0].startswith('LUU_OUTPUT LOI_WRAPPER | exit 125 |') and 'loi ghi log' in marker(out) and 'dia day gia lap' in marker(out)
    assert 0 < len(data) < 3000000 and log.calls == 2, 'PHAI_NGUNG_GHI_SAU_LOI_DAU'
    assert done.exists(), 'LENH_CON_BI_CAT_NGANG'
def test_short_write_keeps_all_bytes(monkeypatch, capsys, tmp_path):
    rc, out, data, log = main_fake(monkeypatch, capsys, tmp_path, "import sys\nsys.stdout.buffer.write(bytes(range(256)) * 800)\n", limit=1000)
    assert log.calls >= 205, f'WRAPPER_KHONG_GHI_LAP: {log.calls}'
    assert data == bytes(range(256)) * 800 and rc == 0
def test_slow_write_with_full_pipe_keeps_all_bytes(monkeypatch, capsys, tmp_path):
    rc, out, data, log = main_fake(monkeypatch, capsys, tmp_path, "import sys\nsys.stdout.buffer.write(bytes(range(256)) * 4096)\nsys.exit(3)\n", delay=0.03)
    same = data == bytes(range(256)) * 4096
    assert log.calls >= 16 and same, f'LOG_THIEU_KHI_GHI_CHAM: {len(data)}'
    assert rc == 3, f'SAI_MA_THOAT: {rc}'
def test_background_child_holding_pipe_is_bounded(tmp_path):
    grace = getattr(lo, 'PIPE_GRACE', None)
    assert grace == 10, f'HAN_PIPE_KHAC_10_GIAY: {grace}'
    code = "import os, subprocess, sys\nprint('cha xong', flush=True)\nsubprocess.Popen([sys.executable, '-c', 'import time; time.sleep(15)'], stdout=sys.stdout, stderr=sys.stderr, cwd=os.path.dirname(sys.executable))\n"
    start = time.monotonic()
    rc, out, head, log = call(tmp_path, code, tool=make_driver(tmp_path, 'lo.PIPE_GRACE = 1'))
    seconds = time.monotonic() - start
    assert seconds < 10, f'QUA_HAN_CHO_PIPE: {seconds:.1f} s'
    assert rc == lo.WRAPPER_ERROR, f'PIPE_CHUA_DONG_KHONG_RA_125: {rc}'
    assert head.group(1) == 'LOI_WRAPPER' and 'pipe chua dong sau 1 s' in marker(out.splitlines())
    assert log.read_bytes().splitlines() == [b'cha xong']
def test_close_error_has_marker(monkeypatch, capsys, tmp_path):
    rc, out, data, log = main_fake(monkeypatch, capsys, tmp_path, 'print("x")\n', close_fails=True)
    assert rc == lo.WRAPPER_ERROR and out[0].startswith('LUU_OUTPUT LOI_WRAPPER | exit 125 |'), f'LOI_DONG_KHONG_RA_125: {rc}'
    assert 'loi dong log' in marker(out) and data.split() == [b'x']
@pytest.mark.parametrize('exit_code', [124, 125, 127])
def test_child_exit_125_is_not_wrapper_error(tmp_path, exit_code):
    rc, out, head, log = call(tmp_path, f'import sys\nprint("x")\nsys.exit({exit_code})\n')
    assert rc == exit_code and head.group(1) == 'FAIL' and 'LOG_CHUA_DAY_DU' not in out, f'SAI_MA_THOAT: {rc}'
def test_timeout_with_write_error_keeps_124(monkeypatch, capsys, tmp_path):
    rc, out, data, log = main_fake(monkeypatch, capsys, tmp_path, "import time\nprint('x', flush=True)\ntime.sleep(60)\n", '--timeout', '2', fail_at=1)
    assert rc == lo.TIMEOUT, f'HET_GIO_PHAI_LA_124: {rc}'
    assert 'het thoi gian 2 s' in marker(out) and 'loi ghi log' in marker(out), f'THIEU_LY_DO: {out[1]}'
@pytest.mark.parametrize('error, reason', [(FileNotFoundError(2, 'khong co taskkill'), 'khong co taskkill'), (subprocess.TimeoutExpired('taskkill', 10), 'timed out')], ids=['khong_goi_duoc', 'treo'])
def test_unit_kill_tree_oserror_is_reported(monkeypatch, error, reason):
    class Proc:
        pid = 4242
        def wait(self, timeout=None):
            return 0
    def missing(*a, **k):
        assert k.get('timeout') == 10, 'TASKKILL_KHONG_CO_HAN'
        raise error
    monkeypatch.setattr(lo.os, 'name', 'nt')
    monkeypatch.setattr(lo.subprocess, 'run', missing)
    try:
        problem = lo.kill_tree(Proc())
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise AssertionError(f'TRACEBACK_NGOAI_KIEM_SOAT: {exc!r}') from exc
    assert reason in problem
def test_pipe_read_error_marks_125(monkeypatch, capsys, tmp_path):
    class BadPipe:
        def __init__(self, source):
            self.source, self.calls = source, 0
        def __enter__(self):
            return self
        def __exit__(self, *exc):
            self.source.close()
        def read(self, size):
            self.calls += 1
            if self.calls > 1:
                raise OSError(5, 'pipe hong gia lap')
            return self.source.read(size)
    real = lo.Pump
    monkeypatch.setattr(lo, 'Pump', lambda source, stream: real(BadPipe(source), stream))
    rc, out, data, log = main_fake(monkeypatch, capsys, tmp_path, 'print("x")\n')
    assert rc == lo.WRAPPER_ERROR, f'LOI_DOC_PIPE_KHONG_RA_125: {rc}'
    assert 'pipe hong gia lap' in marker(out) and data.split() == [b'x']
def test_fsync_error_marks_125(monkeypatch, capsys, tmp_path):
    def bad(fd):
        raise OSError(28, 'fsync hong gia lap')
    monkeypatch.setattr(lo.os, 'fsync', bad)
    rc, out, data, log = main_fake(monkeypatch, capsys, tmp_path, 'print("x")\n')
    assert rc == lo.WRAPPER_ERROR, f'LOI_FSYNC_KHONG_RA_125: {rc}'
    assert 'fsync hong gia lap' in marker(out)
@pytest.mark.parametrize('assign, reason', [(0, 'khong gan duoc job: ma 5'), (1, 'khong dung duoc job: ma 5')], ids=['gan', 'dung'])
def test_unit_job_failure_is_reported(monkeypatch, assign, reason):
    assert hasattr(lo, 'make_job'), 'CHUA_CO_JOB'
    class Call:
        def __init__(self, value):
            self.value = value
        def __call__(self, *args):
            return self.value
    class Kernel:
        CreateJobObjectW, AssignProcessToJobObject, TerminateJobObject = Call(77), Call(assign), Call(0)
    class Proc:
        pid, _handle, returncode = 4242, 88, 0
        def wait(self, timeout=None):
            return 0
    monkeypatch.setattr(ctypes, 'WinDLL', lambda *a, **k: Kernel, raising=False)
    monkeypatch.setattr(ctypes, 'get_last_error', lambda: 5, raising=False)
    monkeypatch.setattr(lo.os, 'name', 'nt')
    monkeypatch.setattr(lo.subprocess, 'run', lambda *a, **k: Proc)
    problem = lo.kill_tree(Proc(), lo.make_job(Proc()))
    assert reason in problem, f'THIEU_LY_DO_JOB: {problem}'
def parent_of_beat(beats):
    return f"import os, subprocess, sys, time\nsubprocess.Popen([sys.executable, '-c', {BEAT!r}, {str(beats)!r}], cwd=os.path.dirname(sys.executable))\ntime.sleep(60)\n"
def job_broken(*args):
    raise RuntimeError('job nem ngoai le')
def test_job_exception_keeps_timeout_and_stops_tree(monkeypatch, capsys, tmp_path):
    monkeypatch.setattr(lo, 'make_job', job_broken)
    beats = tmp_path / 'nhip_job.txt'
    code = parent_of_beat(beats)
    rc, out, data, log = main_fake(monkeypatch, capsys, tmp_path, code, '--timeout', '3')
    before = beats.read_text().split() if beats.exists() else []
    assert len(before) >= 3, f'CHAU_CHUA_DUOC_TAO: {len(before)}'
    time.sleep(1)
    assert beats.read_text().split() == before, 'CHAU_CON_SONG_KHI_JOB_LOI'
    assert rc == lo.TIMEOUT, f'HET_GIO_PHAI_LA_124: {rc}'
    assert 'het thoi gian 3 s' in marker(out) and 'loi goi job: job nem ngoai le' in marker(out), f'THIEU_LY_DO_JOB: {out[1]}'
def test_reader_thread_not_started_stops_tree(monkeypatch, capsys, tmp_path):
    beats = tmp_path / 'nhip_luong.txt'
    def no_start(self):
        limit = time.monotonic() + 20
        while time.monotonic() < limit and not (beats.exists() and len(beats.read_text().split()) >= 3):
            time.sleep(0.05)
        raise RuntimeError('khong tao duoc luong gia lap')
    monkeypatch.setattr(lo.Pump, 'start', no_start)
    rc, out, data, log = main_fake(monkeypatch, capsys, tmp_path, parent_of_beat(beats))
    before = beats.read_text().split() if beats.exists() else []
    assert len(before) >= 3, f'CHAU_CHUA_DUOC_TAO: {len(before)}'
    time.sleep(1)
    assert beats.read_text().split() == before, 'CHAU_CON_SONG_KHI_THIEU_LUONG'
    assert rc == lo.WRAPPER_ERROR, f'THIEU_LUONG_KHONG_RA_125: {rc}'
    assert 'khong tao duoc luong gia lap' in marker(out), f'THIEU_LY_DO: {out[1]}'
def test_unit_stop_job_exception_is_reported(monkeypatch):
    Proc = type('Proc', (), {'pid': 4242, 'returncode': 0, 'wait': lambda self, timeout=None: 0})
    monkeypatch.setattr(lo.os, 'name', 'nt')
    monkeypatch.setattr(lo.subprocess, 'run', lambda *a, **k: Proc)
    try:
        problem = lo.kill_tree(Proc(), job_broken)
    except RuntimeError as exc:
        problem = f'TRACEBACK_NGOAI_KIEM_SOAT: {exc!r}'
    assert problem == 'loi goi job: job nem ngoai le', problem

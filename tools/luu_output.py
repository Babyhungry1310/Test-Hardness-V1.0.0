import argparse
import ctypes
import hashlib
import os
import re
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path
TIMEOUT = 124
WRAPPER_ERROR = 125
NOT_FOUND = 127
PIPE_GRACE = 10
CHUNK = 65536
NAME = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._-]*$')
def parse(argv):
    p = argparse.ArgumentParser(prog='luu_output.py')
    p.add_argument('--task', required=True)
    p.add_argument('--run', required=True)
    p.add_argument('--ten', required=True)
    p.add_argument('--thu-muc', required=True)
    p.add_argument('--timeout', type=float)
    p.add_argument('--dau', type=int, default=10)
    p.add_argument('--duoi', type=int, default=30)
    p.add_argument('--tran-trich', type=int, default=8192)
    p.add_argument('lenh', nargs=argparse.REMAINDER)
    args = p.parse_args(argv)
    if args.lenh[:1] == ['--']:
        args.lenh = args.lenh[1:]
    if not args.lenh:
        p.error('thieu lenh sau --')
    for value in (args.task, args.run, args.ten):
        if not NAME.match(value):
            p.error(f'ten khong hop le: {value!r}')
    if args.timeout is not None and not 0 < args.timeout < threading.TIMEOUT_MAX:
        p.error('timeout phai la so giay huu han > 0')
    if min(args.dau, args.duoi) < 0 or args.tran_trich < 256:
        p.error('dau, duoi phai >= 0; tran-trich phai >= 256')
    return args
def open_log(folder, stem):
    folder.mkdir(parents=True, exist_ok=True)
    n = 1
    while True:
        path = folder / f'{stem}_{n:02d}.log'
        try:
            return path, open(path, 'xb', buffering=0)
        except FileExistsError:
            n += 1
def make_job(proc):
    # Windows: job gom ca tien trinh chau mo coi ma taskkill /T khong tim thay. Tra ve ham dung job, ham do tra '' hoac ly do loi.
    if os.name != 'nt':
        return lambda: ''
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    kernel.CreateJobObjectW.restype = ctypes.c_void_p
    kernel.AssignProcessToJobObject.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
    kernel.TerminateJobObject.argtypes = [ctypes.c_void_p, ctypes.c_uint]
    job = kernel.CreateJobObjectW(None, None)
    if not job or not kernel.AssignProcessToJobObject(job, int(proc._handle)):
        reason = f'khong gan duoc job: ma {ctypes.get_last_error()}'
        return lambda: reason
    return lambda: '' if kernel.TerminateJobObject(job, 1) else f'khong dung duoc job: ma {ctypes.get_last_error()}'
def kill_tree(proc, stop_job=lambda: ''):
    problem = ''
    try:
        if os.name == 'nt':
            done = subprocess.run(['taskkill', '/T', '/F', '/PID', str(proc.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10)
            if done.returncode != 0:
                problem = f'taskkill tra ma {done.returncode}'
        else:
            os.killpg(proc.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    except (OSError, subprocess.TimeoutExpired) as exc:
        problem = f'khong goi duoc lenh dung cay: {exc}'
    try:
        job_problem = stop_job()
    except Exception as exc:
        job_problem = f'loi goi job: {exc}'
    problem = '; '.join(x for x in (problem, job_problem) if x)
    try:
        proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        problem = (problem + '; ' if problem else '') + 'tien trinh cha chua dung sau 10 s'
    return problem
class Pump(threading.Thread):
    # Luong nay la noi duy nhat doc va dong pipe; ghi log duoi khoa de main khong dong log giua mot lan ghi.
    def __init__(self, source, stream):
        super().__init__(daemon=True)
        self.source, self.stream = source, stream
        self.lock, self.stopped, self.error = threading.Lock(), False, ''
    def run(self):
        try:
            with self.source:
                while chunk := self.source.read(CHUNK):
                    self.store(memoryview(chunk))
        except Exception as exc:
            self.error = self.error or f'loi doc pipe: {exc}'
    def store(self, view):
        with self.lock:
            while view and not self.error and not self.stopped:
                try:
                    done = self.stream.write(view)
                    if not done:
                        raise OSError('ghi duoc 0 byte')
                    view = view[done:]
                except Exception as exc:
                    self.error = f'loi ghi log: {exc}'
    def finish(self):
        self.join(PIPE_GRACE)
        late = f'pipe chua dong sau {PIPE_GRACE} s, con tien trinh nen giu dau ra' if self.is_alive() else ''
        with self.lock:
            self.stopped = True
        return self.error, late
def add_problem(code, error, problem):
    # Da co loi wrapper (127, 124, 125) thi giu ma va noi ly do; chua co thi thanh 125.
    if not problem:
        return code, error
    return (code, f'{error}; {problem}') if error else (WRAPPER_ERROR, problem)
def run(args, stream):
    extra = {'creationflags': subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == 'nt' else {'start_new_session': True}
    try:
        proc = subprocess.Popen(args.lenh, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, bufsize=0, **extra)
    except FileNotFoundError:
        return NOT_FOUND, 'khong tim thay lenh'
    except OSError as exc:
        return NOT_FOUND, f'khong khoi chay duoc: {exc}'
    try:
        stop_job = make_job(proc)
    except Exception as exc:
        reason = f'loi goi job: {exc}'
        stop_job = lambda: reason
    pump = Pump(proc.stdout, stream)
    try:
        pump.start()
    except Exception as exc:
        problem = kill_tree(proc, stop_job)
        note = f'; dung cay tien trinh: {problem}' if problem else ''
        return WRAPPER_ERROR, f'khong khoi dong duoc luong doc pipe: {exc}{note}'
    try:
        code, error = proc.wait(timeout=args.timeout), ''
    except subprocess.TimeoutExpired:
        problem = kill_tree(proc, stop_job)
        note = f'; dung cay tien trinh: {problem}' if problem else ''
        code, error = TIMEOUT, f'het thoi gian {args.timeout:g} s{note}'
    for problem in pump.finish():
        code, error = add_problem(code, error, problem)
    return code, error
def clip(text, budget, from_end):
    raw = text.encode('utf-8')
    if len(raw) <= budget:
        return text
    part = raw[len(raw) - budget:] if from_end else raw[:budget]
    return part.decode('utf-8', 'ignore')
def excerpt(data, ok, head, tail, cap):
    lines = data.decode('utf-8', 'replace').splitlines()
    if ok:
        first, last = [], lines[-1:]
    elif len(lines) <= head + tail:
        first, last = lines, []
    else:
        first = lines[:head] + [f'... ({len(lines) - head - tail} dong bo qua) ...']
        last = lines[len(lines) - tail:] if tail else []
    top, bottom = '\n'.join(first), '\n'.join(last)
    total = len(top.encode('utf-8')) + len(bottom.encode('utf-8')) + (1 if top and bottom else 0)
    if total <= cap:
        return '\n'.join(x for x in (top, bottom) if x)
    if not bottom and not ok:
        top, bottom = clip(top, cap // 2, False), clip(top, cap - cap // 2, True)
    elif bottom:
        keep = min(len(top.encode('utf-8')), cap // 2)
        top, bottom = clip(top, keep, False), clip(bottom, cap - keep, True)
    else:
        top = clip(top, cap, False)
    note = f'[trich da rut gon: {cap}/{total} byte]'
    return '\n'.join(x for x in (top, note, bottom) if x)
def bao_loi(code, reason, where):
    print(f'LUU_OUTPUT LOI_WRAPPER | exit {code} | {where}')
    print(f'LOG_CHUA_DAY_DU | {reason}')
    return code
def main(argv=None):
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')
    args = parse(argv)
    stem = f'{args.task}_{args.run}_{args.ten}'
    try:
        path, stream = open_log(Path(args.thu_muc), stem)
    except OSError as exc:
        return bao_loi(WRAPPER_ERROR, f'khong tao duoc log: {exc}', args.thu_muc)
    start = time.monotonic()
    code, error = WRAPPER_ERROR, ''
    try:
        with stream:
            try:
                code, error = run(args, stream)
                os.fsync(stream.fileno())
            except OSError as exc:
                code, error = add_problem(code, error, f'loi ghi log: {exc}')
    except OSError as exc:
        code, error = add_problem(code, error, f'loi dong log: {exc}')
    seconds = time.monotonic() - start
    try:
        data = path.read_bytes()
    except OSError as exc:
        return bao_loi(WRAPPER_ERROR, f'khong doc lai duoc log: {exc}', path.as_posix())
    digest = hashlib.sha256(data).hexdigest()
    state = 'LOI_WRAPPER' if error else 'PASS' if code == 0 else 'FAIL'
    lines = len(data.splitlines())
    print(f'LUU_OUTPUT {state} | exit {code} | {lines} dong | {len(data)} byte | {seconds:.1f} s | sha256:{digest} | {path.as_posix()}')
    if error:
        print(f'LOG_CHUA_DAY_DU | {error}')
    body = excerpt(data, state == 'PASS', args.dau, args.duoi, args.tran_trich)
    if body:
        print(body)
    return code
if __name__ == '__main__':
    sys.exit(main())

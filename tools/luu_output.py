import argparse
import hashlib
import os
import re
import signal
import subprocess
import sys
import time
from pathlib import Path
TIMEOUT = 124
WRAPPER_ERROR = 125
NOT_FOUND = 127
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
    if min(args.dau, args.duoi) < 0 or args.tran_trich < 256:
        p.error('dau, duoi phai >= 0; tran-trich phai >= 256')
    return args
def open_log(folder, stem):
    folder.mkdir(parents=True, exist_ok=True)
    n = 1
    while True:
        path = folder / f'{stem}_{n:02d}.log'
        try:
            return path, open(path, 'xb')
        except FileExistsError:
            n += 1
def kill_tree(proc):
    if os.name == 'nt':
        subprocess.run(['taskkill', '/T', '/F', '/PID', str(proc.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    else:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    try:
        proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        pass
def run(args, stream):
    extra = {'creationflags': subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == 'nt' else {'start_new_session': True}
    try:
        proc = subprocess.Popen(args.lenh, stdout=stream, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, **extra)
    except FileNotFoundError:
        return NOT_FOUND, 'khong tim thay lenh'
    except OSError as exc:
        return WRAPPER_ERROR, f'khong khoi chay duoc: {exc}'
    try:
        return proc.wait(timeout=args.timeout), ''
    except subprocess.TimeoutExpired:
        kill_tree(proc)
        return TIMEOUT, f'het thoi gian {args.timeout:g} s'
def excerpt(data, ok, head, tail, cap):
    lines = data.decode('utf-8', 'replace').splitlines()
    if ok:
        picked = lines[-1:]
    elif len(lines) <= head + tail:
        picked = lines
    else:
        picked = lines[:head] + [f'... ({len(lines) - head - tail} dong bo qua) ...'] + lines[-tail:]
    text = '\n'.join(picked)
    raw = text.encode('utf-8')
    if len(raw) > cap:
        text = raw[:cap].decode('utf-8', 'ignore') + f'\n[trich da rut gon: {cap}/{len(raw)} byte]'
    return text
def main(argv=None):
    args = parse(argv)
    stem = f'{args.task}_{args.run}_{args.ten}'
    try:
        path, stream = open_log(Path(args.thu_muc), stem)
    except OSError as exc:
        print(f'LUU_OUTPUT LOI_WRAPPER | khong tao duoc log: {exc}')
        return WRAPPER_ERROR
    start = time.monotonic()
    with stream:
        try:
            code, error = run(args, stream)
            stream.flush()
            os.fsync(stream.fileno())
        except OSError as exc:
            code, error = WRAPPER_ERROR, f'loi ghi log: {exc}'
    seconds = time.monotonic() - start
    data = path.read_bytes()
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

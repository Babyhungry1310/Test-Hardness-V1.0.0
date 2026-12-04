"""Runner CI A' (DEC-0055, TK-0074): hook pre-push lay tu base chay tren object cua PR, roi injection_scan --diff lay tu base.
Tap quet: object reachable tu HEAD_SHA ma BASE_SHA chua co (bare repo tam chi quang ba BASE tai refs/heads/main).
Tap nay bao trum tap cua push that; chenh lech chi co the BLOCK them.
Dung tu goc repo: python tools/ci/run_checks.py [--base SHA] [--head SHA] [--repo .]; mac dinh lay env BASE_SHA, HEAD_SHA.
Ma thoat: 0 sach; 1 hook BLOCK; 2 thieu SHA/ref/hook/scanner/sh, checkout shallow, bare repo loi (fail closed).
"""
import argparse, hashlib, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

ZERO = "0" * 40

class Fail(Exception):
    pass

def git(repo, *args, data=None):
    r = subprocess.run(["git", "-C", str(repo), *args], input=data, capture_output=True, timeout=600)
    return r.returncode, r.stdout.decode("utf-8", "replace").strip(), r.stderr.decode("utf-8", "replace").strip()

def find_sh():
    sh = shutil.which("sh")
    if sh: return sh
    code, out, _ = git(".", "--exec-path")
    if code == 0:
        root = Path(out).parents[2]
        for cand in (root / "bin" / "sh.exe", root / "usr" / "bin" / "sh.exe"):
            if cand.is_file(): return str(cand)
    raise Fail("khong tim thay sh (Git sh)")

def hook_shell():
    """Git sh cho ca hai tang: hook chay bang sh, Python trong hook goi tiep sh qua PATH."""
    sh = find_sh(); env = dict(os.environ, PATH=str(Path(sh).parent) + os.pathsep + os.environ.get("PATH", ""))
    probe = "python -c \"import shutil, sys; sys.exit(shutil.which('sh') is None)\""
    r = subprocess.run([sh, "-c", probe], env=env, capture_output=True, timeout=600)
    if r.returncode: raise Fail("tang trong cua hook khong thay sh/python trong PATH")
    return sh, env

def push_line(head):
    return "refs/heads/ci %s refs/heads/task/ci %s\n" % (head, ZERO)

def blob_from_base(repo, base, path):
    code, oid, _ = git(repo, "rev-parse", "--verify", "-q", base + ":" + path)
    if code: raise Fail("base khong co " + path)
    r = subprocess.run(["git", "-C", str(repo), "cat-file", "blob", oid], capture_output=True, timeout=600)
    if r.returncode: raise Fail("khong doc duoc " + path + " tu base")
    print("%s: git:%s sha256:%s (tu base)" % (path, oid, hashlib.sha256(r.stdout).hexdigest()))
    return r.stdout

def check_inputs(repo, base, head):
    for name, sha in (("base", base), ("head", head)):
        if len(sha) not in (40, 64) or any(c not in "0123456789abcdef" for c in sha): raise Fail(name + " khong phai SHA day du")
    code, shallow, _ = git(repo, "rev-parse", "--is-shallow-repository")
    print("checkout: shallow=%s" % shallow)
    if code or shallow != "false": raise Fail("checkout shallow hoac khong phai repo git (can fetch-depth: 0)")
    for name, sha in (("base", base), ("head", head)):
        if git(repo, "cat-file", "-e", sha + "^{commit}")[0]: raise Fail(name + " git:%s khong co trong checkout" % sha)
    if git(repo, "rev-parse", "HEAD")[1] != head: raise Fail("checkout khong o head (can ref: pull_request.head.sha)")

def secret_step(repo, base, head, tmp):
    hook = Path(tmp, "pre-push"); hook.write_bytes(blob_from_base(repo, base, "tools/hooks/pre-push"))
    bare = Path(tmp, "base.git")
    if subprocess.run(["git", "init", "-q", "--bare", str(bare)], capture_output=True, timeout=600).returncode: raise Fail("khong tao duoc bare repo")
    if git(bare, "fetch", "-q", "--no-tags", str(repo), base + ":refs/heads/main")[0]: raise Fail("khong nap duoc base vao bare repo")
    if git(repo, "ls-remote", "--heads", str(bare))[1].split() != [base, "refs/heads/main"]: raise Fail("bare repo quang ba sai")
    sh, env = hook_shell()
    p = subprocess.run([sh, str(hook), "ci", str(bare)], cwd=repo, env=env, input=push_line(head).encode(), capture_output=True, timeout=3600)
    sys.stdout.write(p.stdout.decode("utf-8", "replace")); sys.stderr.write(p.stderr.decode("utf-8", "replace"))
    print("pre-push (base) exit %d" % p.returncode)
    return p.returncode

def injection_step(repo, base, tmp):
    scanner = Path(tmp, "injection_scan.py"); scanner.write_bytes(blob_from_base(repo, base, "tools/injection_scan.py"))
    env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
    p = subprocess.run([sys.executable, str(scanner), "--diff", base, "--json"], cwd=repo, env=env, capture_output=True, timeout=3600)
    if p.returncode == 66: return print("injection_scan: khong co file .md thay doi")
    if p.returncode != 0: raise Fail("injection_scan ma %d" % p.returncode)
    data = json.loads(p.stdout.decode("utf-8"))
    for f in data["findings"]: print("WARN injection %s:%d %s (%s)" % (f["path"], f["line"], f["id"], f["kind"]))
    print("injection_scan: " + data["summary"])

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", default=os.environ.get("BASE_SHA", "")); ap.add_argument("--head", default=os.environ.get("HEAD_SHA", ""))
    ap.add_argument("--repo", default=".")
    a = ap.parse_args(argv); repo = Path(a.repo).resolve()
    for s in (sys.stdout, sys.stderr): s.reconfigure(encoding="utf-8", errors="backslashreplace")
    print("base git:%s head git:%s" % (a.base, a.head))
    try:
        check_inputs(repo, a.base, a.head)
        with tempfile.TemporaryDirectory(prefix="run-checks-") as tmp:
            if secret_step(repo, a.base, a.head, tmp):
                print("RUN_CHECKS BLOCK: hook cua base chan", file=sys.stderr); return 1
            injection_step(repo, a.base, tmp)
    except Fail as e:
        print("RUN_CHECKS ERROR: " + str(e), file=sys.stderr); return 2
    except Exception as e:
        print("RUN_CHECKS ERROR: %s" % type(e).__name__, file=sys.stderr); return 2
    print("RUN_CHECKS OK"); return 0

if __name__ == "__main__":
    sys.exit(main())

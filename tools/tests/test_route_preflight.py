import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "route_preflight.py"


def route(name, quota="OK", circuit="CLOSED"):
    return {"route": name, "quota": quota, "circuit": circuit}


def run_cli(*args):
    proc = subprocess.run(
        [sys.executable, "-X", "utf8", str(SCRIPT), *map(str, args)],
        capture_output=True, text=True, encoding="utf-8",
    )
    lines = proc.stdout.splitlines()
    assert len(lines) == 1, proc.stderr
    result = json.loads(lines[0])
    assert set(result) == {"status", "route", "reason"}
    assert isinstance(result["reason"], str) and result["reason"]
    return proc.returncode, result["status"], result["route"]


def run_text(tmp_path, text):
    path = tmp_path / "input.json"
    path.write_text(text, encoding="utf-8")
    return run_cli(path)


def run_routes(tmp_path, primary, backup):
    return run_text(tmp_path, json.dumps({"primary": primary, "backup": backup}))


def test_primary_usable_exit0(tmp_path):
    for quota in ("OK", "LOW"):
        for backup in (None, route("b"), route("b", "UNKNOWN"), route("b", circuit="OPEN")):
            assert run_routes(tmp_path, route("a", quota), backup) == (0, "USE_PRIMARY", "a")


def test_blocked_primary_uses_backup(tmp_path):
    for quota in ("OK", "LOW"):
        backup = route("b", quota)
        assert run_routes(tmp_path, route("a", circuit="OPEN"), backup) == (0, "USE_BACKUP", "b"), "blocked_primary"
        assert run_routes(tmp_path, route("a", "UNKNOWN", "OPEN"), backup) == (0, "USE_BACKUP", "b"), "blocked_primary"
        assert run_routes(tmp_path, route("a", "EXHAUSTED"), backup) == (0, "USE_BACKUP", "b"), "blocked_primary"


def test_no_usable_route_exit1(tmp_path):
    for primary in (route("a", "EXHAUSTED"), route("a", circuit="OPEN")):
        for backup in (None, route("b", "EXHAUSTED"), route("b", circuit="OPEN"), route("b", "UNKNOWN", "OPEN")):
            assert run_routes(tmp_path, primary, backup) == (1, "BLOCKED", None)


def test_unknown_quota_exit3(tmp_path):
    for backup in (None, route("b"), route("b", "EXHAUSTED"), route("b", "UNKNOWN")):
        assert run_routes(tmp_path, route("a", "UNKNOWN"), backup) == (3, "UNKNOWN", None)
    for primary in (route("a", "EXHAUSTED"), route("a", circuit="OPEN")):
        assert run_routes(tmp_path, primary, route("b", "UNKNOWN")) == (3, "UNKNOWN", None)


def test_route_name_does_not_change_result(tmp_path):
    for name in ("x", "claude-haiku", "BLOCKED", "OPEN", "tuyến dự phòng", " "):
        assert run_routes(tmp_path, route(name), route("b")) == (0, "USE_PRIMARY", name)
        assert run_routes(tmp_path, route("a", "EXHAUSTED"), route(name)) == (0, "USE_BACKUP", name)
        assert run_routes(tmp_path, route(name, "EXHAUSTED"), None) == (1, "BLOCKED", None)
        assert run_routes(tmp_path, route(name, "UNKNOWN"), route(name)) == (3, "UNKNOWN", None)


def test_invalid_input_exit2(tmp_path):
    error = (2, "INPUT_ERROR", None)
    good = route("a")
    bad_routes = [
        "a", [], {}, {"route": "a", "quota": "OK"}, {**good, "model": "m"},
        route(""), route(None), route(1), route("a", "ok"), route("a", None), route("a", []),
        route("a", circuit="HALF_OPEN"), route("a", circuit=False),
    ]
    for bad in bad_routes:
        assert run_routes(tmp_path, bad, None) == error, bad
        assert run_routes(tmp_path, good, bad) == error, bad
    assert run_routes(tmp_path, None, good) == error
    for data in ([], None, {"primary": good}, {"primary": good, "backup": None, "note": ""}):
        assert run_text(tmp_path, json.dumps(data)) == error, data
    duplicate = '{"primary": %s, "backup": null, "backup": null}' % json.dumps(good)
    for text in ("", "{", "[" * 200000, duplicate):
        assert run_text(tmp_path, text) == error, text[:80]
    binary = tmp_path / "binary.json"
    binary.write_bytes(b"\xff\xfe\x00")
    valid = tmp_path / "valid.json"
    valid.write_text(json.dumps({"primary": good, "backup": None}), encoding="utf-8")
    for args in ((), (valid, valid), (binary,), (tmp_path / "missing.json",), (tmp_path,)):
        assert run_cli(*args) == error, args

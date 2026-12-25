import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "free_circuit.py"
LIMITS = ("--max-errors", "3", "--window-min", "30", "--cooldown-min", "60")
CLOSED = (0, "CLOSED", None)
ERROR = (2, "INPUT_ERROR", None)


def at(clock):
    return f"2026-12-25T{clock}+00:00"


def run_cli(path, limits=LIMITS):
    proc = subprocess.run(
        [sys.executable, "-X", "utf8", str(SCRIPT), str(path), *limits],
        capture_output=True, text=True, encoding="utf-8",
    )
    lines = proc.stdout.splitlines()
    assert len(lines) == 1, proc.stderr
    result = json.loads(lines[0])
    assert set(result) == {"circuit", "reopen_at", "reason"}
    assert isinstance(result["reason"], str) and result["reason"]
    return proc.returncode, result["circuit"], result["reopen_at"]


def run_text(tmp_path, text, limits=LIMITS):
    path = tmp_path / "input.json"
    path.write_text(text, encoding="utf-8")
    return run_cli(path, limits)


def run_times(tmp_path, now, errors, limits=LIMITS):
    return run_text(tmp_path, json.dumps({"now": now, "errors": errors}), limits)


def test_below_threshold_closed(tmp_path):
    assert run_times(tmp_path, at("10:00:00"), []) == CLOSED
    assert run_times(tmp_path, at("10:00:00"), [at("09:59:00"), at("10:00:00")]) == CLOSED


def test_threshold_opens_circuit(tmp_path):
    repeated = [at("10:00:00")] * 3
    assert run_times(tmp_path, at("10:00:00"), repeated) == (1, "OPEN", at("11:00:00"))
    local = ["2026-12-25T17:00:00+07:00", "2026-12-25T10:05:00Z", "2026-12-25T05:10:00-05:00", at("10:50:00")]
    assert run_times(tmp_path, "2026-12-25T18:00:00+07:00", local) == (1, "OPEN", at("11:10:00"))


def test_window_boundary(tmp_path):
    exact = [at("10:00:00"), at("10:10:00"), at("10:30:00")]
    beyond = [at("10:00:00"), at("10:10:00"), at("10:30:00.000001")]
    assert run_times(tmp_path, at("10:31:00"), exact) == (1, "OPEN", at("11:30:00")), "window_boundary"
    assert run_times(tmp_path, at("10:31:00"), beyond) == CLOSED, "window_boundary"


def test_cooldown_boundary(tmp_path):
    errors = [at("10:00:00"), at("10:05:00"), at("10:10:00")]
    assert run_times(tmp_path, at("11:09:59.999999"), errors) == (1, "OPEN", at("11:10:00"))
    assert run_times(tmp_path, at("11:10:00"), errors) == CLOSED


def test_unsorted_errors_same_result(tmp_path):
    errors = [at("10:20:00"), at("08:00:00"), at("10:00:00"), at("10:25:00"), at("10:10:00")]
    expected = (1, "OPEN", at("11:25:00"))
    for order in (sorted(errors), errors, sorted(errors, reverse=True)):
        assert run_times(tmp_path, at("10:30:00"), order) == expected, order


def test_invalid_input_exit2(tmp_path):
    now = at("10:00:00")
    for text in ("{", "[]", '{"now": "%s", "errors": [], "errors": []}' % now):
        assert run_text(tmp_path, text) == ERROR, text
    for errors in (None, [1], ["2026-12-25T09:00:00"], ["later"], [at("10:00:01")]):
        assert run_times(tmp_path, now, errors) == ERROR, errors
    assert run_times(tmp_path, "0001-01-01T00:00:00+07:00", []) == ERROR
    assert run_times(tmp_path, "9999-12-31T23:59:00Z", ["9999-12-31T23:59:00Z"] * 3) == ERROR
    assert run_text(tmp_path, json.dumps({"now": now, "errors": [], "note": ""})) == ERROR
    for limits in (LIMITS[:4], (*LIMITS[:5], "0"), (*LIMITS[:5], "1.5"), (*LIMITS, "extra")):
        assert run_times(tmp_path, now, [], limits) == ERROR, limits
    assert run_cli(tmp_path / "missing.json") == ERROR

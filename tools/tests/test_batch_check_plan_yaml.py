import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
BODY = "<!-- ANCHOR: CYC_03 -->\n## CYC-03\n<!-- END: CYC_03 -->\n"


def run(tmp_path, front, *extra):
    plan = tmp_path / "PLAN.md"
    plan.write_text("---\n" + front + "---\n" + BODY, encoding="utf-8", newline="\n")
    tasks = tmp_path / "tasks"
    tasks.mkdir()
    command = [sys.executable, "-X", "utf8", "tools/batch_check.py", "--plan", str(plan), "--tasks", str(tasks), *extra]
    return subprocess.run(command, cwd=ROOT, capture_output=True, text=True, encoding="utf-8")


BROKEN = {
    "unclosed_list": "schema: 1\nid: [PLAN\n",
    "duplicate_key": "schema: 1\nid: PLAN\nid: PLAN\n",
}


@pytest.mark.parametrize("name", sorted(BROKEN))
def test_broken_plan_yaml_json(tmp_path, name):
    done = run(tmp_path, BROKEN[name], "--json")
    assert done.returncode == 2, "plan_yaml_error"
    assert "Traceback" not in done.stderr, "plan_yaml_error"
    data = json.loads(done.stdout)
    assert data["ok"] is False
    assert data["error"]
    assert data["violations"] == []
    assert data["sequential"] == []


def test_broken_plan_yaml_text(tmp_path):
    done = run(tmp_path, BROKEN["unclosed_list"])
    assert done.returncode == 2, "plan_yaml_error"
    assert done.stdout.startswith("error: ")
    assert "Traceback" not in done.stderr


def test_valid_plan_still_exits_0(tmp_path):
    done = run(tmp_path, "schema: 1\nid: PLAN\n", "--json")
    assert done.returncode == 0, done.stderr
    assert json.loads(done.stdout)["ok"] is True

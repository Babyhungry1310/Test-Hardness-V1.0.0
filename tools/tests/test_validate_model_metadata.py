import json
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "validate.py"
REVIEW = """---
schema: 1
id: RVW-CYC-09
cycle: CYC-09
date: 2026-12-25
reviewer_model: {reviewer}
worker_models: {workers}
verdict: PASS
items: ["TK-1234 | done 1/1 | PASS"]
findings: []
---
"""


@pytest.fixture
def repo(tmp_path):
    def git(*args):
        subprocess.run(["git", *args], cwd=tmp_path, check=True, capture_output=True)

    git("init", "-q")
    git("config", "user.email", "tester@localhost")
    git("config", "user.name", "tester")
    git("commit", "-q", "--allow-empty", "-m", "base")

    def strict(files):
        for name, text in files.items():
            path = tmp_path / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
        git("add", "-A")
        git("commit", "-qm", "change")
        proc = subprocess.run(
            [sys.executable, "-X", "utf8", str(SCRIPT), "--base", "HEAD~1", "--strict", "--json"],
            cwd=tmp_path, capture_output=True, text=True, encoding="utf-8",
        )
        result = json.loads(proc.stdout)
        return proc.returncode, result["status"], {item["code"] for item in result["issues"]}

    return strict


def review(reviewer, workers):
    return {"03_output/CYC-09/checks/RVW-CYC-09.md": REVIEW.format(reviewer=reviewer, workers=workers)}


def test_unknown_model_does_not_block(repo):
    assert repo(review("UNKNOWN", "[UNKNOWN]")) == (0, "PASS", {"MODEL_UNKNOWN"}), "model_metadata"


def test_same_model_does_not_block(repo):
    assert repo(review("alpha", "[alpha, beta]")) == (0, "PASS", {"SAME_MODEL"}), "model_metadata"


def test_invalid_worker_models_still_blocks(repo):
    assert repo(review("alpha", "[]")) == (1, "WARN", {"C1", "MODEL_UNKNOWN"})


def test_other_finding_still_blocks(repo):
    files = {**review("UNKNOWN", "[UNKNOWN]"), "02_work/runs/bad.md": "x\n"}
    assert repo(files) == (1, "WARN", {"C1", "MODEL_UNKNOWN"})

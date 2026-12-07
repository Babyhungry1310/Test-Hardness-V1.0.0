import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
BASE = "2cefbdec6526"
TITLE = "# RATIONALE — Phu luc cua HARNESS"
ANCHOR_RE = re.compile(r"^<!-- (ANCHOR|END): ([A-Z][A-Z0-9_]*) -->$")
POINTER_RE = re.compile(r"harness/(HARNESS|RATIONALE)\.md#([A-Z][A-Z0-9_]*)")


def _git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True).stdout


def _base_commit():
    out = _git("rev-parse", "--verify", BASE + "^{commit}").decode().split()
    assert len(out) == 1 and out[0].startswith(BASE)
    return out[0]


def _outside_fence(text):
    fence = False
    for line in text.split("\n"):
        if line.startswith("```"):
            fence = not fence
            continue
        if not fence:
            yield line


def _anchors(name):
    text = (ROOT / name).read_bytes().decode("utf-8")
    opens, closes = [], []
    for line in _outside_fence(text):
        m = ANCHOR_RE.match(line)
        if m:
            (opens if m.group(1) == "ANCHOR" else closes).append(m.group(2))
    return opens, closes


def _repo_md_yaml():
    for p in ROOT.rglob("*"):
        if p.suffix not in (".md", ".yaml") or not p.is_file():
            continue
        rel = p.relative_to(ROOT).parts
        if rel[0] in (".git", "03_output") or rel[:2] == ("02_work", "runs"):
            continue
        yield p


def test_rationale_moved_verbatim():
    base = _git("show", _base_commit() + ":harness/HARNESS.md").decode("utf-8")
    base_block = base[base.index("## PHỤ LỤC A"):]
    rat = (ROOT / "harness" / "RATIONALE.md").read_bytes().decode("utf-8")
    parts = rat.split("\n", 3)
    assert parts[0] == TITLE
    assert parts[2] == ""
    assert parts[3] == base_block


def test_harness_anchors_resolve():
    names = {}
    for name in ("harness/HARNESS.md", "harness/RATIONALE.md"):
        opens, closes = _anchors(name)
        assert len(opens) == len(set(opens)), name
        assert sorted(opens) == sorted(closes), name
        names[name.split("/")[1][:-3]] = set(opens)
    for p in _repo_md_yaml():
        text = p.read_bytes().decode("utf-8", errors="replace")
        for m in POINTER_RE.finditer(text):
            assert m.group(2) in names[m.group(1)], (p.name, m.group(0))

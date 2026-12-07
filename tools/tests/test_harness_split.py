import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE_SHA = "05c392643320"
HARNESS = ROOT / "harness" / "HARNESS.md"
RATIONALE = ROOT / "harness" / "RATIONALE.md"
APPENDIX_START = "## PHỤ LỤC A"
RATIONALE_TITLE = "# RATIONALE — Phu luc cua HARNESS"
ANCHOR_RE = re.compile(r"^<!-- ANCHOR: (\S+) -->$")
END_RE = re.compile(r"^<!-- END: (\S+) -->$")
POINTER_RE = re.compile(r"harness/(HARNESS|RATIONALE)\.md#([A-Z0-9_]+)")
SKIP_PARTS = {".git", "03_output"}
DATA_CONTRACT = ROOT / "harness" / "DATA_CONTRACT.md"
CONTRACT_TITLE = "# DATA_CONTRACT — Muc 8 cua HARNESS"
CONTRACT_HEADING = "## 8. Hợp đồng dữ liệu"
CONTRACT_START = "### 8.1. Schema"
CONTRACT_NEXT = "## 9. Danh mục script (mức ý tưởng và công dụng)"
CONTRACT_HEADINGS = [
    "### 8.1. Schema",
    "### 8.2. Ba kết quả kiểm tra",
    "### 8.3. Các kiểm tra trên mỗi PR",
    "### 8.4. Quy tắc không ghi chú",
]


def read_lines(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read().split("\n")


def outside_fence(lines):
    inside = False
    for line in lines:
        if line.startswith("```"):
            inside = not inside
            continue
        if not inside:
            yield line


def anchors(path):
    opened, closed = [], []
    for line in outside_fence(read_lines(path)):
        m = ANCHOR_RE.match(line)
        if m:
            opened.append(m.group(1))
        m = END_RE.match(line)
        if m:
            closed.append(m.group(1))
    return opened, closed


def base_block():
    sha = subprocess.run(
        ["git", "rev-parse", "--verify", BASE_SHA + "^{commit}"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout.split()
    assert len(sha) == 1 and sha[0].startswith(BASE_SHA)
    raw = subprocess.run(
        ["git", "show", BASE_SHA + ":harness/HARNESS.md"],
        cwd=ROOT, capture_output=True, check=True,
    ).stdout.decode("utf-8")
    lines = raw.split("\n")
    starts = [i for i, line in enumerate(lines) if line.startswith(APPENDIX_START)]
    assert len(starts) == 1
    return "\n".join(lines[starts[0]:])


def text_files():
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in (".md", ".yaml"):
            continue
        rel = path.relative_to(ROOT)
        if SKIP_PARTS & set(rel.parts) or rel.parts[:2] == ("02_work", "runs"):
            continue
        yield path


def test_rationale_moved_verbatim():
    lines = read_lines(RATIONALE)
    assert lines[0] == RATIONALE_TITLE
    assert lines[3].startswith(APPENDIX_START)
    assert lines[2] == ""
    assert "\n".join(lines[3:]) == base_block()


def test_harness_anchors_resolve():
    for path in (HARNESS, RATIONALE):
        opened, closed = anchors(path)
        assert len(opened) == len(set(opened)), path.name
        assert len(closed) == len(set(closed)), path.name
        assert sorted(opened) == sorted(closed), path.name
    known = {"HARNESS": set(anchors(HARNESS)[0]), "RATIONALE": set(anchors(RATIONALE)[0])}
    missing = []
    for path in text_files():
        for line in read_lines(path):
            for file_key, name in POINTER_RE.findall(line):
                if name not in known[file_key]:
                    missing.append((str(path.relative_to(ROOT)), file_key, name))
    assert not missing, missing


def contract_block_base():
    raw = subprocess.run(
        ["git", "show", BASE_SHA + ":harness/HARNESS.md"],
        cwd=ROOT, capture_output=True, check=True,
    ).stdout.decode("utf-8")
    lines = raw.split("\n")
    assert lines.count(CONTRACT_START) == 1
    start = lines.index(CONTRACT_START)
    end = lines.index(CONTRACT_NEXT)
    return "\n".join(lines[start:end])


def test_data_contract_moved_verbatim():
    rev = subprocess.run(
        ["git", "rev-parse", "--verify", BASE_SHA + "^{commit}"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout.split()
    assert len(rev) == 1 and rev[0].startswith(BASE_SHA)
    lines = read_lines(DATA_CONTRACT)
    assert lines[0] == CONTRACT_TITLE
    for heading in CONTRACT_HEADINGS:
        assert lines.count(heading) == 1, heading
    start = lines.index(CONTRACT_START)
    assert "\n".join(lines[start:]) == contract_block_base()
    home = read_lines(HARNESS)
    assert CONTRACT_HEADING in home
    assert any("harness/DATA_CONTRACT.md" in line for line in home)
    for heading in CONTRACT_HEADINGS:
        assert heading not in home, heading

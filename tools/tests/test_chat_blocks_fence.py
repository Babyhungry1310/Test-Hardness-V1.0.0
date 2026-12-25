from tools.chat_blocks import check_text

DOT = " \u00b7 "
TICK = "`" * 3
TILDE = "~" * 3
TABLE = ["| left | right |", "| --- | --- |", "| a | b |"]


def message(*inner):
    lines = [
        "SUMMARY",
        "did: checked fences",
        *inner,
        "changed: 0",
        "decide: 0",
        "limits: none",
        "evidence: none",
        "",
        "REVIEW",
        "cycle: CYC-09" + DOT + "verdict: PASS",
        "tasks: 1" + DOT + "pass: 1" + DOT + "fail: 0",
        "record: none",
    ]
    return "\n".join(lines) + "\n"


def codes(*inner):
    _code, data = check_text(message(*inner))
    return [item["code"] for item in data["issues"]]


def test_tilde_line_does_not_close_backtick_fence():
    assert codes(TICK, TILDE, *TABLE, TICK) == [], "fence_marker"


def test_backtick_line_does_not_close_tilde_fence():
    assert codes(TILDE, TICK, *TABLE, TILDE) == [], "fence_marker"


def test_shorter_line_does_not_close_longer_fence():
    assert codes(TICK + "`", TICK, *TABLE[:2], TICK, TICK + "`") == [], "fence_length"


def test_line_with_info_string_does_not_close_fence():
    assert codes(TICK, TICK + "python", *TABLE, TICK) == [], "fence_info"


def test_longer_line_closes_fence_and_table_after_is_reported():
    assert codes(TICK + "text", "x", TICK + "`") == []
    assert codes(TICK + "text", "x", TICK + "`", *TABLE) == ["table"]

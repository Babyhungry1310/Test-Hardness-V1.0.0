import json
import sqlite3

import pytest

from tools.usage_9router import main

COLUMNS = "timestamp, provider, model, promptTokens, completionTokens, tokens, status, endpoint"
WINDOW = ["--start", "2026-01-02T00:00:00+00:00", "--end", "2026-01-02T01:00:00+00:00", "--format", "json"]


def database(tmp_path, *tokens):
    path = tmp_path / "data.sqlite"
    con = sqlite3.connect(path)
    con.execute(f"CREATE TABLE usageHistory ({COLUMNS})")
    for index, value in enumerate(tokens):
        row = (f"2026-01-02T00:00:0{index}.000Z", "p", "m", 10 + index, 2, value, "ok", "/x")
        con.execute("INSERT INTO usageHistory VALUES (?, ?, ?, ?, ?, ?, ?, ?)", row)
    con.commit()
    con.close()
    return path


def read(path, capsys):
    try:
        code = main(["--db", str(path), *WINDOW])
    except AttributeError as exc:
        pytest.fail(f"tokens_not_object: {exc}")
    return code, json.loads(capsys.readouterr().out)


@pytest.mark.parametrize("value", ["null", "[]", "5"], ids=["null", "list", "number"])
def test_tokens_not_object_counts_as_empty(tmp_path, capsys, value):
    code, rows = read(database(tmp_path, '{"cached_tokens": 4}', value), capsys)
    assert code == 0
    assert [row["prompt_tokens"] for row in rows] == [10, 11]
    assert [row["cached_tokens"] for row in rows] == [4, 0]


def test_object_and_broken_json_unchanged(tmp_path, capsys):
    nested = '{"prompt_tokens_details": {"cached_tokens": 7}}'
    code, rows = read(database(tmp_path, nested, "{broken"), capsys)
    assert code == 0
    assert [row["cached_tokens"] for row in rows] == [7, 0]

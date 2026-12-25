import argparse
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)


def positive_int(text):
    if not re.fullmatch(r"[0-9]+", text) or int(text) == 0:
        raise ValueError(text)
    return int(text)


def parse_args(argv):
    parser = Parser(add_help=False, allow_abbrev=False)
    parser.add_argument("input")
    options = ("max_errors", "window_min", "cooldown_min")
    for name in options:
        parser.add_argument("--" + name.replace("_", "-"), type=positive_int, action="append", required=True)
    args = parser.parse_args(argv)
    values = [getattr(args, name) for name in options]
    if any(len(value) != 1 for value in values):
        raise ValueError("each option must be given once")
    return args.input, *(value[0] for value in values)


def unique_object(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("duplicate key")
    return data


def parse_time(value, label):
    if not isinstance(value, str):
        raise ValueError(f"{label} must be a string")
    moment = datetime.fromisoformat(value)
    if moment.utcoffset() is None:
        raise ValueError(f"{label} must have a UTC offset")
    return moment.astimezone(timezone.utc)


def load_input(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    if not isinstance(data, dict) or set(data) != {"now", "errors"}:
        raise ValueError("input must be an object with exactly the keys errors, now")
    if not isinstance(data["errors"], list):
        raise ValueError("errors must be a list")
    now = parse_time(data["now"], "now")
    errors = sorted(parse_time(value, "error time") for value in data["errors"])
    if errors and errors[-1] > now:
        raise ValueError("an error time is later than now")
    return now, errors


def decide(now, errors, max_errors, window, cooldown):
    triggers = [last for first, last in zip(errors, errors[max_errors - 1:]) if last - first <= window]
    if not triggers:
        return 0, "CLOSED", None, "no trigger: the error threshold was not reached within the window"
    reopen_at = triggers[-1] + cooldown
    if now < reopen_at:
        return 1, "OPEN", reopen_at.isoformat(), "error threshold reached and the cooldown has not ended"
    return 0, "CLOSED", None, "the cooldown of the latest trigger has ended"


def run(argv):
    try:
        path, max_errors, window_min, cooldown_min = parse_args(argv)
        now, errors = load_input(path)
        return decide(now, errors, max_errors, timedelta(minutes=window_min), timedelta(minutes=cooldown_min))
    except OSError:
        return 2, "INPUT_ERROR", None, "cannot read input file"
    except (ValueError, OverflowError, RecursionError) as exc:
        return 2, "INPUT_ERROR", None, f"invalid input: {exc}"


def main():
    code, circuit, reopen_at, reason = run(sys.argv[1:])
    print(json.dumps({"circuit": circuit, "reopen_at": reopen_at, "reason": reason}))
    return code


if __name__ == "__main__":
    sys.exit(main())

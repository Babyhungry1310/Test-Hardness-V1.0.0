import json
import sys
from pathlib import Path

QUOTAS = ("OK", "LOW", "EXHAUSTED", "UNKNOWN")
CIRCUITS = ("CLOSED", "OPEN")


def unique_object(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("duplicate key")
    return data


def require_keys(value, keys, label):
    if not isinstance(value, dict) or set(value) != keys:
        raise ValueError(f"{label} must be an object with exactly the keys {', '.join(sorted(keys))}")


def check_route(value, label):
    require_keys(value, {"route", "quota", "circuit"}, label)
    if not isinstance(value["route"], str) or not value["route"]:
        raise ValueError(f"{label}.route must be a non-empty string")
    if value["quota"] not in QUOTAS:
        raise ValueError(f"{label}.quota must be one of {', '.join(QUOTAS)}")
    if value["circuit"] not in CIRCUITS:
        raise ValueError(f"{label}.circuit must be one of {', '.join(CIRCUITS)}")


def load_input(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    require_keys(data, {"primary", "backup"}, "input")
    check_route(data["primary"], "primary")
    if data["backup"] is not None:
        check_route(data["backup"], "backup")
    return data["primary"], data["backup"]


def route_state(route):
    if route["circuit"] == "OPEN":
        return "blocked"
    if route["quota"] == "EXHAUSTED":
        return "blocked"
    if route["quota"] == "UNKNOWN":
        return "unknown"
    return "usable"


def decide(primary, backup):
    state = route_state(primary)
    if state == "usable":
        return 0, "USE_PRIMARY", primary["route"], "primary is usable"
    if state == "unknown":
        return 3, "UNKNOWN", None, "primary quota is unknown"
    if backup is None:
        return 1, "BLOCKED", None, "primary is blocked and there is no backup"
    state = route_state(backup)
    if state == "usable":
        return 0, "USE_BACKUP", backup["route"], "primary is blocked and backup is usable"
    if state == "unknown":
        return 3, "UNKNOWN", None, "primary is blocked and backup quota is unknown"
    return 1, "BLOCKED", None, "primary and backup are blocked"


def run(args):
    if len(args) != 1:
        return 2, "INPUT_ERROR", None, "expected exactly one argument: <input.json>"
    try:
        primary, backup = load_input(args[0])
    except OSError:
        return 2, "INPUT_ERROR", None, "cannot read input file"
    except (ValueError, RecursionError) as exc:
        return 2, "INPUT_ERROR", None, f"invalid input: {exc}"
    return decide(primary, backup)


def main():
    code, status, route, reason = run(sys.argv[1:])
    print(json.dumps({"status": status, "route": route, "reason": reason}))
    return code


if __name__ == "__main__":
    sys.exit(main())

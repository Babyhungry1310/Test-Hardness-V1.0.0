import argparse
import hashlib
import io
import ast
import json
import os
import platform
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import tokenize
import unicodedata
import zipfile
import zlib
from pathlib import Path, PurePosixPath

PHIEN_BAN = "0.7"
MAU_GOI = 1
MAX_FILES = 1000
MAX_FILE_BYTES = 16 * 1024 * 1024
MAX_TOTAL_BYTES = 64 * 1024 * 1024
MAX_ARCHIVE_BYTES = 64 * 1024 * 1024
MAX_DIRECTORY_BYTES = 2 * 1024 * 1024
DENY_PREFIX = ("tools/hooks/", ".github/")
DENY_EXACT = {"tools/scan.py", "tools/scan_rules.json"}
DENY_NAMES = {".gitattributes", ".gitmodules"}
SUBPROCESS_TIMEOUT = 600
BASE_TOOLS = ("tools/scan.py", "tools/scan_rules.json", "tools/hooks/pre-push", "tools/validate_task_schema.py", "harness/schemas/task.schema.json", "harness/schemas/decision.schema.json")
SCAN_EXIT = {"ALLOW": 0, "WARN": 0, "QUARANTINE": 1, "BLOCK": 1}
SCAN_RANK = {"ALLOW": 0, "WARN": 1, "QUARANTINE": 2, "BLOCK": 3}
INCOMPLETE_RULES = {"too_large", "binary_file", "limit_exceeded", "depth_exceeded"}
STRUCT_RULES = {"hidden_char": "QUARANTINE", "homoglyph": "QUARANTINE", "html_hidden": "QUARANTINE", "too_large": "QUARANTINE", "depth_exceeded": "QUARANTINE", "limit_exceeded": "QUARANTINE", "binary_file": "QUARANTINE"}
FORBIDDEN_HEADERS = (("old mode ", "đổi mode"), ("new mode ", "đổi mode"), ("copy from ", "copy"), ("copy to ", "copy"), ("GIT binary patch", "nhị phân"), ("Binary files ", "nhị phân"))
HEX40 = re.compile(r"[0-9a-f]{40}")


GIT_CONFIG = ("core.ignorecase=false", "core.splitIndex=false", "index.sparse=false", "core.sparseCheckout=false", "core.fsmonitor=false", "core.untrackedCache=false", "core.quotepath=false", "apply.whitespace=nowarn", "diff.algorithm=myers", "diff.renames=false", "diff.noprefix=false", "diff.mnemonicPrefix=false", "apply.ignoreWhitespace=no")
GIT_EXE = None
NEUTRAL_DIR = None
EMPTY_ATTRIBUTES = None


class Loi(Exception):
    pass


class Xong(Exception):
    pass


def clean(text, limit=8000):
    text = "".join("?" if unicodedata.category(char) in ("Cc", "Cf", "Cs", "Zl", "Zp") and char != " " else char for char in str(text))
    return text if len(text) <= limit else text[:limit] + "…"


def ten(name):
    name = str(name)
    if safe_path(name) and len(name) <= 200:
        return name
    digest = hashlib.sha256(name.encode("utf-8", "surrogatepass")).hexdigest()[:12]
    return f"<tên bị từ chối, {len(name)} ký tự, sha256:{digest}>"


def find_git():
    names = ["git.exe"] if os.name == "nt" else ["git"]
    for folder in os.environ.get("PATH", "").split(os.pathsep):
        if not folder or not os.path.isabs(folder):
            continue
        for name in names:
            candidate = os.path.join(folder, name)
            if os.path.isfile(candidate) and os.access(candidate, os.X_OK):
                return candidate
    return None


def remove_tree(path):
    def retry(function, target, _):
        try:
            os.chmod(target, 0o700)
            function(target)
        except OSError:
            pass
    if sys.version_info >= (3, 12):
        shutil.rmtree(path, onexc=retry)
    else:
        shutil.rmtree(path, onerror=retry)
    return not os.path.exists(path)


def safe_path(name):
    if not isinstance(name, str) or not re.fullmatch(r"[\x20-\x7e]+", name):
        return False
    path = PurePosixPath(name)
    if not name or path.is_absolute() or ".." in path.parts or "\\" in name or ":" in name or name.endswith("/"):
        return False
    for index, component in enumerate(path.parts):
        if component in ("", ".") or component.endswith((" ", ".")) or re.search(r'[\x00-\x1f\x7f<>"|?*~]', component):
            return False
        if any(unicodedata.category(char) in ("Cc", "Cf", "Zl", "Zp") for char in component):
            return False
        if re.fullmatch(r"(?:CON|PRN|AUX|NUL|COM[0-9]|LPT[0-9]|CONIN\$|CONOUT\$|CLOCK\$)(?:\..*)?", component, re.I):
            return False
    return True


def denied(path):
    folded = path.casefold()
    parts = [part.casefold() for part in PurePosixPath(path).parts]
    return folded in {item.casefold() for item in DENY_EXACT} or folded.startswith(tuple(item.casefold() for item in DENY_PREFIX)) or ".git" in parts or (bool(parts) and parts[-1] in DENY_NAMES)


def in_scope(path, scope):
    folded = path.casefold()
    return any(folded == item.casefold() or (item.endswith("/") and folded.startswith(item.casefold())) for item in scope)


def bounded_read(stream, name, total):
    if total >= MAX_TOTAL_BYTES:
        raise Loi("gói vượt giới hạn tổng dung lượng")
    limit = min(MAX_FILE_BYTES, MAX_TOTAL_BYTES - total)
    chunks, size = [], 0
    while True:
        chunk = stream.read(min(1024 * 1024, limit - size + 1))
        if not chunk:
            break
        size += len(chunk)
        if size > limit:
            raise Loi(f"vượt giới hạn dung lượng: {ten(name)}")
        chunks.append(chunk)
    return b"".join(chunks)


def check_zip_metadata(data):
    size = len(data)
    if size > MAX_ARCHIVE_BYTES:
        raise Loi("ZIP vượt giới hạn kích thước")
    tail = data[max(0, size - 65557):]
    offset = tail.rfind(b"PK\x05\x06")
    if offset < 0 or len(tail) - offset < 22:
        raise Loi("ZIP thiếu end-of-central-directory")
    _, disk, central_disk, disk_count, count, central_size, central_offset, comment = struct.unpack_from("<4s4H2LH", tail, offset)
    if offset + 22 + comment != len(tail) or disk or central_disk or disk_count != count:
        raise Loi("ZIP nhiều đĩa hoặc metadata không hợp lệ")
    if count == 0xFFFF or central_size == 0xFFFFFFFF or central_offset == 0xFFFFFFFF:
        raise Loi("ZIP64 chưa được hỗ trợ")
    if count > MAX_FILES or central_size > MAX_DIRECTORY_BYTES or central_offset + central_size > size - len(tail) + offset:
        raise Loi("ZIP vượt giới hạn entry hoặc metadata")
    directory = data[central_offset:central_offset + central_size]
    position = entries = 0
    while position < len(directory):
        if len(directory) - position < 46 or directory[position:position + 4] != b"PK\x01\x02":
            raise Loi("central directory không hợp lệ")
        name_length, extra_length, comment_length = struct.unpack_from("<HHH", directory, position + 28)
        position += 46 + name_length + extra_length + comment_length
        entries += 1
        if position > len(directory) or entries > MAX_FILES:
            raise Loi("ZIP vượt giới hạn entry")
    if entries != count:
        raise Loi("số entry ZIP không khớp metadata")


def read_zip(data):
    check_zip_metadata(data)
    files, folded, total = {}, set(), 0
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for entry in archive.infolist():
            if entry.is_dir():
                continue
            name = entry.filename
            if entry.orig_filename != name:
                raise Loi(f"tên entry bị đổi khi đọc (có \\ hoặc ký tự lạ): {ten(entry.orig_filename)}")
            if entry.flag_bits & 1 or entry.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED):
                raise Loi(f"ZIP mã hóa hoặc phương thức nén không hỗ trợ: {ten(name)}")
            if not safe_path(name) or (entry.external_attr >> 16) & 0o170000 == 0o120000:
                raise Loi(f"đường dẫn trong ZIP không an toàn: {ten(name)}")
            if name in files or name.casefold() in folded:
                raise Loi(f"tên trùng trong ZIP (kể cả khác hoa thường): {ten(name)}")
            if len(files) >= MAX_FILES or entry.file_size > MAX_FILE_BYTES or total + entry.file_size > MAX_TOTAL_BYTES:
                raise Loi(f"ZIP vượt giới hạn: {ten(name)}")
            with archive.open(entry) as stream:
                files[name] = bounded_read(stream, name, total)
            folded.add(name.casefold())
            total += len(files[name])
    return files


def check_manifest(files):
    if "MANIFEST.sha256" not in files:
        raise Loi("thiếu MANIFEST.sha256")
    try:
        lines = files["MANIFEST.sha256"].decode("utf-8").splitlines()
    except UnicodeDecodeError:
        raise Loi("MANIFEST.sha256 không phải UTF-8")
    entries = {}
    for number, line in enumerate(lines, 1):
        match = re.fullmatch(r"([0-9a-f]{64})  (?:\./)?(.+)", line)
        if not match or not safe_path(match.group(2)) or match.group(2) in entries:
            raise Loi(f"MANIFEST dòng {number} không hợp lệ")
        entries[match.group(2)] = match.group(1)
    issues = []
    for name in sorted(set(entries) | (set(files) - {"MANIFEST.sha256"})):
        if name not in entries:
            issues.append(f"thừa (không có trong manifest): {name}")
        elif name not in files:
            issues.append(f"thiếu: {name}")
        elif hashlib.sha256(files[name]).hexdigest() != entries[name]:
            issues.append(f"lệch hash: {name}")
    if issues:
        raise Loi("; ".join(issues))
    return len(entries)


def git_env(extra=None):
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_OPTIONAL_LOCKS"] = "0"
    env["GIT_NO_REPLACE_OBJECTS"] = "1"
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_ATTR_NOSYSTEM"] = "1"
    env["NoDefaultCurrentDirectoryInExePath"] = "1"
    env.update(extra or {})
    return env


def git_command(repo, *args):
    options = ["--no-replace-objects"]
    for item in GIT_CONFIG:
        options += ["-c", item]
    if EMPTY_ATTRIBUTES:
        options += ["-c", f"core.attributesFile={EMPTY_ATTRIBUTES}"]
    return [GIT_EXE or "git", *options, "-C", str(repo), *args]


def git(repo, *args, env=None, data=None):
    try:
        result = subprocess.run(git_command(repo, *args), input=data, capture_output=True, env=git_env(env), cwd=NEUTRAL_DIR, timeout=SUBPROCESS_TIMEOUT)
    except subprocess.TimeoutExpired:
        raise Loi(f"git {args[0]} quá {SUBPROCESS_TIMEOUT} giây")
    if result.returncode != 0:
        raise Loi(f"git {args[0]} lỗi exit {result.returncode}{git_label(result.stderr)}")
    return result.stdout


def git_label(stderr):
    text = stderr.decode("utf-8", "replace").lower()
    for needle, label in (("dubious ownership", "repo không được tin cậy (safe.directory)"), ("not a git repository", "không phải repo Git"), ("cannot change to", "không vào được thư mục repo"), ("patch failed", "patch không áp được"), ("does not apply", "patch không áp được"), ("corrupt patch", "patch hỏng"), ("no valid patches", "không có patch hợp lệ"), ("unknown revision", "không tìm thấy revision"), ("bad object", "object không có")):
        if needle in text:
            return f" ({label})"
    return ""


def base_entry(repo, base, name, env=None):
    listing = [entry for entry in git(repo, "ls-tree", "-z", "--full-tree", base, "--", name, env=env).split(b"\x00") if entry]
    if not listing:
        return None
    if len(listing) != 1:
        raise Loi(f"ls-tree trả nhiều mục cho {name}")
    meta, _, path = listing[0].partition(b"\t")
    mode, kind, oid = meta.decode("ascii").split()
    if path.decode("utf-8") != name or kind != "blob" or mode not in ("100644", "100755"):
        raise Loi(f"base có {name} nhưng không phải file thường")
    return mode, oid


def blob(repo, oid, env=None):
    raw = git(repo, "cat-file", "blob", oid, env=env)
    if hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\x00" + raw).hexdigest() != oid:
        raise Loi(f"blob git:{oid} không khớp hash")
    return raw


def parse_numstat(raw):
    parts = raw.split(b"\x00")
    rows, index = [], 0
    while index < len(parts) - 1:
        field = parts[index].decode("utf-8")
        if not field:
            index += 1
            continue
        added, removed, path = field.split("\t", 2)
        if not path:
            raise Loi("numstat có mục đổi tên ngoài mong đợi")
        rows.append((added, removed, [path]))
        index += 1
    return rows


def unquote_git(text):
    if not (text.startswith('"') and text.endswith('"') and len(text) >= 2):
        return text
    out, index, body = bytearray(), 0, text[1:-1]
    simple = {"n": 10, "t": 9, '"': 34, "\\": 92, "a": 7, "b": 8, "f": 12, "r": 13, "v": 11}
    while index < len(body):
        char = body[index]
        if char == "\\" and index + 1 < len(body):
            nxt = body[index + 1]
            if re.fullmatch(r"[0-7]{3}", body[index + 1:index + 4]):
                out.append(int(body[index + 1:index + 4], 8))
                index += 4
                continue
            if nxt in simple:
                out.append(simple[nxt])
                index += 2
                continue
        out += char.encode("utf-8")
        index += 1
    return out.decode("utf-8", "replace")


def patch_headers(text):
    issues, names, inside, started = [], set(), False, False
    for line in text.split("\n"):
        if line.startswith("diff --git "):
            inside, started = True, True
            continue
        if line.startswith("@@"):
            if not started:
                issues.append("hunk trước dòng diff --git")
            inside = False
            continue
        if not started and line.startswith(("--- ", "+++ ")):
            issues.append("patch không theo định dạng git (thiếu diff --git)")
        if inside:
            for prefix in ("rename from ", "rename to "):
                if line.startswith(prefix):
                    names.add(unquote_git(line[len(prefix):]))
            for prefix, label in FORBIDDEN_HEADERS:
                if line.startswith(prefix):
                    issues.append(label)
            match = re.match(r"(?:new file mode|deleted file mode) (\d+)$", line)
            if match and match.group(1) != "100644":
                issues.append("mode khác 100644 không hỗ trợ")
    if not started:
        issues.append("không có diff --git")
    return sorted(set(issues)), names


def strict_scan(raw, path, scanner):
    path.write_bytes(raw)
    try:
        result = subprocess.run([sys.executable, "-I", str(scanner["py"]), "--rules", str(scanner["rules"]), str(path)], cwd=path.parent, capture_output=True, timeout=SUBPROCESS_TIMEOUT)
    except subprocess.TimeoutExpired:
        raise Loi(f"scan quá {SUBPROCESS_TIMEOUT} giây")
    try:
        lines = result.stdout.decode("utf-8").splitlines()
        if len(lines) != 1:
            raise ValueError
        data = json.loads(lines[0])
    except (UnicodeDecodeError, ValueError):
        raise Loi(f"scan không trả đúng một dòng JSON (exit {result.returncode})")
    if not isinstance(data, dict) or data.get("level") not in SCAN_EXIT or result.returncode != SCAN_EXIT[data["level"]]:
        raise Loi("scan trả level hoặc mã thoát không hợp lệ")
    if data.get("ruleset") != scanner["ruleset"] or data.get("sha256") != hashlib.sha256(raw).hexdigest():
        raise Loi("scan sai ruleset hoặc sai nội dung")
    reasons = data.get("reasons")
    if not isinstance(reasons, list) or not isinstance(data.get("decoded_skipped"), int):
        raise Loi("scan thiếu reasons hoặc decoded_skipped")
    skipped = data.get("decoded_skipped")
    if isinstance(skipped, bool) or skipped < 0:
        raise Loi("scan decoded_skipped không hợp lệ")
    for item in reasons:
        if not isinstance(item, dict) or not isinstance(item.get("rule"), str) or item["rule"] not in scanner["levels"]:
            raise Loi("scan có reason không hợp lệ")
        if not all(isinstance(item.get(key), int) and not isinstance(item.get(key), bool) and item[key] >= 0 for key in ("position", "layer")):
            raise Loi("scan có position hoặc layer không hợp lệ")
        if item["layer"] == 0 and not item["position"] < len(raw):
            raise Loi("scan position ngoài tệp")
    if (data["level"] == "ALLOW") != (not reasons):
        raise Loi("scan mâu thuẫn level và reasons")
    if reasons and SCAN_RANK[data["level"]] < max(SCAN_RANK[scanner["levels"][item["rule"]]] for item in reasons):
        raise Loi("scan mâu thuẫn: level thấp hơn mức của rule")
    return data, reasons


def line_at(raw, position):
    start = raw.rfind(b"\n", 0, position) + 1
    end = raw.find(b"\n", position)
    return raw[start:end if end >= 0 else len(raw)], raw.count(b"\n", 0, position) + 1


def nth_line(raw, number):
    lines = raw.split(b"\n")
    return lines[number - 1] if 0 < number <= len(lines) else b""


def scan_one(name, head, old, scratch, index, scanner):
    suffix = PurePosixPath(name).suffix
    data, hits = strict_scan(head, scratch / f"h{index}{suffix}", scanner)
    old_data, old_hits = strict_scan(old, scratch / f"b{index}{suffix}", scanner) if old is not None else ({"decoded_skipped": 0}, [])
    remaining, new, issues, warns = {}, [], [], []
    for item in old_hits:
        if item["layer"] == 0 and item["rule"] not in INCOMPLETE_RULES:
            key = (item["rule"], line_at(old, item["position"])[0])
            remaining[key] = remaining.get(key, 0) + 1
    for item in hits:
        if item["rule"] in INCOMPLETE_RULES:
            issues.append(f"{name}: quét chưa đầy đủ ({item['rule']})")
            continue
        if item["layer"] != 0:
            issues.append(f"{name}: {item['rule']} ở layer {item['layer']} không đối chiếu được")
            continue
        text, number = line_at(head, item["position"])
        if remaining.get((item["rule"], text), 0) > 0:
            remaining[(item["rule"], text)] -= 1
        else:
            new.append(f"{name}:{number} {item['rule']}")
    if data["level"] == "BLOCK":
        issues.append(f"{name}: BLOCK")
    if data["decoded_skipped"] > old_data["decoded_skipped"]:
        warns.append(f"{name}: decoded_skipped tăng {old_data['decoded_skipped']} → {data['decoded_skipped']}")
    return data["level"], new, issues, warns


def profile_one(name, head, old, scratch, index, profile, hook):
    found = {}
    for label, raw in (("h", head), ("b", old)):
        if raw is None:
            found[label] = []
            continue
        path = scratch / f"p{label}{index}{PurePosixPath(name).suffix}"
        path.write_bytes(raw)
        try:
            result = subprocess.run([sys.executable, "-I", str(profile), "--hook", str(hook), "--file", str(path)], cwd=scratch, capture_output=True, timeout=SUBPROCESS_TIMEOUT)
        except subprocess.TimeoutExpired:
            raise Loi(f"{name}: profile scanner quá {SUBPROCESS_TIMEOUT} giây")
        try:
            data = json.loads(result.stdout.decode("utf-8").strip().splitlines()[-1])
        except (UnicodeDecodeError, ValueError, IndexError):
            raise Loi(f"{name}: profile scanner không trả JSON (exit {result.returncode})")
        if result.returncode != 0 or data.get("valid") is not True or data.get("profile_ok") is not True or not isinstance(data.get("findings"), list):
            raise Loi(f"{name}: profile scanner báo không hợp lệ")
        found[label] = [(str(kind) if re.fullmatch(r"[A-Za-z0-9 _.-]{1,60}", str(kind)) else "?", nth_line(raw, int(number))) for kind, number in data["findings"]]
    remaining = {}
    for key in found["b"]:
        remaining[key] = remaining.get(key, 0) + 1
    new = []
    for kind, text in found["h"]:
        if remaining.get((kind, text), 0) > 0:
            remaining[(kind, text)] -= 1
        else:
            number = head.split(b"\n").index(text) + 1
            new.append(f"{name}:{number} {kind}")
    return new


def check_code(changed):
    issues = []
    for name, raw in changed.items():
        path = PurePosixPath(name)
        if not path.parts or path.parts[0].casefold() != "tools" or not (path.suffix == ".py" or raw.startswith(b"#!")):
            continue
        try:
            text = raw.decode("utf-8")
            for token in tokenize.generate_tokens(io.StringIO(text).readline):
                if token.type == tokenize.COMMENT and not (token.start[0] == 1 and token.string.startswith("#!")):
                    issues.append(f"{name}:{token.start[0]} comment")
            if path.suffix == ".py" or "python" in text.splitlines()[0].lower():
                for node in ast.walk(ast.parse(text)):
                    if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and ast.get_docstring(node, clean=False) is not None:
                        issues.append(f"{name}:{getattr(node, 'lineno', 1)} docstring")
        except (UnicodeDecodeError, SyntaxError, tokenize.TokenError, IndexError) as exc:
            issues.append(f"{name}: không kiểm được code: {type(exc).__name__}")
    return ("FAIL", "; ".join(issues)) if issues else ("PASS", "không ghi chú, không docstring trong tools/")


def check_schemas(changed, tools_dir, scratch):
    candidates = [name for name in changed if re.fullmatch(r"04_control/decisions/dec-[^/]+\.md", name.casefold()) or (name.casefold().startswith("06_sources/") and name.casefold().endswith(".md"))]
    if not candidates:
        return "SKIP", "không có DEC/SRC đổi"
    try:
        import jsonschema
        import yaml
    except ImportError:
        return "FAIL", "thiếu jsonschema hoặc PyYAML"
    loader = type("L", (yaml.SafeLoader,), {})
    loader.yaml_implicit_resolvers = {key: [item for item in values if item[0] != "tag:yaml.org,2002:timestamp"] for key, values in yaml.SafeLoader.yaml_implicit_resolvers.items()}
    issues, no_input, checked = [], [], 0
    for index, name in enumerate(candidates):
        try:
            if name.casefold().startswith("04_control/"):
                parts = changed[name].decode("utf-8").split("---", 2)
                if len(parts) < 3 or parts[0].strip():
                    raise Loi("thiếu front matter")
                schema = json.loads((tools_dir / "harness/schemas/decision.schema.json").read_text(encoding="utf-8"))
                checked += 1
                issues.extend(f"{name}: schema {error.validator} tại /{'/'.join(str(part) if re.fullmatch(r"[A-Za-z0-9_]{1,40}", str(part)) else "?" for part in error.absolute_path)}" for error in jsonschema.Draft202012Validator(schema).iter_errors(yaml.load(parts[1], Loader=loader)))
            else:
                path = scratch / f"s{index}.md"
                path.write_bytes(changed[name])
                result = subprocess.run([sys.executable, "-I", str(tools_dir / "tools/validate_task_schema.py"), "--schema", str(tools_dir / "harness/schemas/task.schema.json"), "--json", str(path)], cwd=scratch, capture_output=True, timeout=SUBPROCESS_TIMEOUT)
                data = json.loads(result.stdout.decode("utf-8"))
                if data.get("status") == "NO_INPUT":
                    no_input.append(name)
                    continue
                if data.get("status") not in ("PASS", "FAIL") or result.returncode not in (0, 1):
                    raise Loi(f"validator lỗi exit {result.returncode}")
                for item in data.get("findings", []):
                    task = item.get("task") if re.fullmatch(r"TK-\d{4}", str(item.get("task"))) else "?"
                    rule = item.get("rule") if re.fullmatch(r"[A-Za-z0-9_.-]{1,40}", str(item.get("rule"))) else "?"
                    issues.append(f"{name}: {task}:{rule}")
                checked += 1
        except Loi as exc:
            issues.append(f"{name}: {exc}")
        except (OSError, ValueError, UnicodeDecodeError, subprocess.TimeoutExpired, yaml.YAMLError, jsonschema.SchemaError) as exc:
            issues.append(f"{name}: lỗi {type(exc).__name__}")
    if issues:
        return "FAIL", "; ".join(issues)
    if no_input:
        return "WARN", f"{checked} tệp đạt schema của base; {len(no_input)} tệp SRC không có thẻ để kiểm (không tính là đạt): {', '.join(no_input)}"
    return "PASS", f"{checked} tệp DEC/SRC đạt schema của base"


def check_text(changed, old_raw):
    errors, warnings = [], []
    for name, raw in changed.items():
        problems = []
        if raw.startswith(b"\xef\xbb\xbf"):
            problems.append("BOM")
        if b"\x00" in raw:
            problems.append("NUL")
        if raw.count(b"\r") > (old_raw.get(name) or b"").count(b"\r"):
            problems.append("thêm CR")
        try:
            raw.decode("utf-8")
        except UnicodeDecodeError:
            problems.append("không phải UTF-8")
        if problems:
            errors.append(f"{name}: {', '.join(problems)}")
        if re.search(rb"\x1b\[[0-?]*[ -/]*[@-~]", raw):
            warnings.append(f"{name}: ANSI")
    if errors:
        return "FAIL", "; ".join(errors + warnings)
    return ("WARN", "; ".join(warnings)) if warnings else ("PASS", f"{len(changed)} file UTF-8, không BOM/NUL/CR mới")


def check_version_words(changed, deleted, repo, base, limits):
    issues, notes = [], []
    for name in ("harness/VERSION", "harness/HARNESS.md"):
        if name.casefold() in {item.casefold() for item in deleted}:
            issues.append(f"{name} bị xóa")
        for item in changed:
            if item.casefold() == name.casefold() and item != name:
                issues.append(f"{ten(item)} trùng {name} khi bỏ hoa thường")
    if issues:
        return "FAIL", "; ".join(issues)
    for name, limit in limits.items():
        if name in changed:
            count = len(changed[name].decode("utf-8", "replace").split())
            (issues if count > limit else notes).append(f"{name}: {count}/{limit} từ")
    version_path, harness_path = "harness/VERSION", "harness/HARNESS.md"
    if version_path in changed or harness_path in changed:
        def get(name):
            if name in changed:
                return changed[name].decode("utf-8")
            entry = base_entry(repo, base, name)
            return blob(repo, entry[1]).decode("utf-8") if entry else ""
        version = get(version_path).strip()
        match = re.search(r"^\|\s*Phiên bản\s*\|\s*(\d+\.\d+\.\d+)\b", get(harness_path), re.M)
        actual = match.group(1) if match else None
        if not re.fullmatch(r"\d+\.\d+\.\d+", version):
            issues.append("VERSION không đúng dạng số.số.số")
        elif actual is None:
            issues.append("HARNESS.md không có dòng Phiên bản")
        elif version != actual:
            issues.append(f"VERSION {version} khác HARNESS {actual}")
        else:
            notes.append(f"VERSION = HARNESS = {version}")
    if issues:
        return "FAIL", "; ".join(issues)
    return ("PASS", "; ".join(notes)) if notes else ("SKIP", "không chạm VERSION/HARNESS/tệp có trần số từ")


def cmd_ap(args):

    items = []
    def add(check, level, msg):
        items.append({"check": check, "level": level, "msg": clean(msg)})
    report = {"cong_cu": "ap_dung_goi", "phien_ban": PHIEN_BAN, "cong_cu_sha256": tool_digest(), "muc_dich": "nghiem_thu" if args.nghiem_thu else "thu", "mau_goi": MAU_GOI, "goi": args.goi.name, "zip": None, "base": None, "scope": [], "tep": {}, "kem": [], "moi_truong": environment(), "items": items}

    want = args.zip_sha256.lower().removeprefix("sha256:")
    if not re.fullmatch(r"[0-9a-f]{64}", want) or not HEX40.fullmatch(args.base or ""):
        print("lỗi dùng: --zip-sha256 phải là sha256:<64 hex>, --base phải là SHA 40 ký tự", file=sys.stderr)
        return 2
    scope = []
    for item in args.scope:
        if not safe_path(item.rstrip("/")) or denied(item.rstrip("/") + ("/x" if item.endswith("/") else "")):
            print(f"lỗi dùng: --scope không hợp lệ hoặc thuộc vùng cấm: {ten(item)}", file=sys.stderr)
            return 2
        scope.append(item)
    limits = {"04_control/STATE.md": 300}
    for value in args.max_words:
        name, _, number = value.rpartition("=")
        if not safe_path(name) or not number.isdigit():
            print("lỗi dùng: --max-words dạng path=số", file=sys.stderr)
            return 2
        limits[name] = int(number)
    if args.out and args.out.exists():
        print("lỗi dùng: --out đã tồn tại", file=sys.stderr)
        return 2
    if args.out and not args.out.parent.is_dir():
        print("lỗi dùng: thư mục của --out không tồn tại", file=sys.stderr)
        return 2
    if args.profile_scanner and not args.profile_scanner.is_file():
        print("lỗi dùng: --profile-scanner không tồn tại", file=sys.stderr)
        return 2
    try:
        repo = Path(git(args.repo, "rev-parse", "--show-toplevel").decode("utf-8").strip()).resolve()
        if repo != args.repo.resolve():
            raise Loi("--repo phải là gốc repo")
        common = Path(git(repo, "rev-parse", "--git-common-dir").decode("utf-8").strip())
        objects = (common if common.is_absolute() else repo / common).resolve() / "objects"
        if git(repo, "rev-parse", "--verify", "--end-of-options", args.base + "^{commit}").decode("ascii").strip() != args.base:
            raise Loi("base không có trong repo")
    except (Loi, OSError, UnicodeDecodeError) as exc:
        print(f"lỗi dùng: {exc}", file=sys.stderr)
        return 2
    base = args.base
    report["base"] = "git:" + base
    report["scope"] = scope

    steps = ["A1", "A2", "A3", "A4", "A5", "A6", "K1", "K2", "K3", "K4", "K5", "K6"]
    def skip_rest(reason):
        done = {item["check"] for item in items}
        for step in steps:
            if step not in done:
                add(step, "SKIP", reason)

    report["git_cau_hinh_ep"] = list(GIT_CONFIG) + ["--no-replace-objects"]
    if args.out:
        try:
            args.out_stream = open(args.out, "x", encoding="utf-8", newline="\n")
        except OSError as exc:
            print(f"lỗi dùng: không tạo được --out ({type(exc).__name__})", file=sys.stderr)
            return 2
    diff, changed, old_raw = {}, {}, {}
    scratch_root = Path(tempfile.mkdtemp(prefix="ap_dung_goi_"))
    try:
        try:
            if args.goi.stat().st_size > MAX_ARCHIVE_BYTES:
                raise Loi("ZIP vượt giới hạn kích thước")
            with args.goi.open("rb") as stream:
                data = stream.read(MAX_ARCHIVE_BYTES + 1)
            if len(data) > MAX_ARCHIVE_BYTES:
                raise Loi("ZIP vượt giới hạn kích thước")
            digest = hashlib.sha256(data).hexdigest()
            report["zip"] = "sha256:" + digest
            if digest != want:
                raise Loi("digest ZIP khác giá trị được cung cấp")
            add("A1", "PASS", "digest ZIP khớp")
        except (Loi, OSError) as exc:
            add("A1", "FAIL", str(exc))
            skip_rest("không chạy do A1 FAIL")
            raise Xong()

        try:
            files = read_zip(data)
            count = check_manifest(files)
            add("A2", "PASS", f"{count} file khớp manifest, đường dẫn an toàn")
        except (Loi, zipfile.BadZipFile, zlib.error, EOFError, RuntimeError, NotImplementedError) as exc:
            add("A2", "FAIL", str(exc))
            skip_rest("không chạy do A2 FAIL")
            raise Xong()

        try:
            if "GOI.json" not in files:
                raise Loi("thiếu GOI.json")
            spec = json.loads(files["GOI.json"].decode("utf-8"))
            if not isinstance(spec, dict) or set(spec) != {"mau", "base", "patches", "post_apply"}:
                raise Loi("GOI.json phải có đúng các khóa mau, base, patches, post_apply")
            if spec["mau"] != MAU_GOI:
                raise Loi(f"mẫu gói không hỗ trợ (kiểu {type(spec['mau']).__name__}, cần {MAU_GOI})")
            if spec["base"] != "git:" + base:
                raise Loi("base trong GOI.json khác --base")
            patches = spec["patches"]
            if not isinstance(patches, list) or not patches or len(set(patches)) != len(patches) or any(not isinstance(p, str) or p not in files or not p.endswith(".patch") for p in patches):
                raise Loi("patches phải là danh sách tệp .patch có trong gói, không trùng")
            stray = sorted(name for name in files if name.endswith(".patch") and name not in patches)
            if stray:
                raise Loi(f"tệp .patch không khai trong GOI.json: {', '.join(stray)}")
            post = spec["post_apply"]
            if not isinstance(post, dict) or not post:
                raise Loi("post_apply rỗng hoặc sai kiểu")
            for path, value in post.items():
                if not safe_path(path) or not isinstance(value, dict) or set(value) != {"oid", "them", "xoa"}:
                    raise Loi(f"post_apply sai dạng ở {ten(path)}")
                if value["oid"] is not None and not (isinstance(value["oid"], str) and re.fullmatch(r"git:[0-9a-f]{40}", value["oid"])):
                    raise Loi(f"oid sai dạng ở {ten(path)}")
                if not all(isinstance(value[key], int) and not isinstance(value[key], bool) and value[key] >= 0 for key in ("them", "xoa")):
                    raise Loi(f"them/xoa sai dạng ở {ten(path)}")
            report["kem"] = sorted(name for name in files if name not in patches and name not in ("MANIFEST.sha256", "GOI.json"))
            add("A3", "PASS", f"mẫu {MAU_GOI}, {len(patches)} patch, {len(post)} tệp khai sau áp, {len(report['kem'])} tệp kèm (không chạy)")
        except (Loi, UnicodeDecodeError, ValueError) as exc:
            add("A3", "FAIL", str(exc))
            skip_rest("không chạy do A3 FAIL")
            raise Xong()

        try:
            touched, issues = set(), []
            for number, name in enumerate(patches):
                raw = files[name]
                try:
                    text = raw.decode("utf-8")
                except UnicodeDecodeError:
                    raise Loi(f"{name}: không phải UTF-8")
                if "\x00" in text:
                    raise Loi(f"{name}: có NUL")
                problems, renamed = patch_headers(text)
                issues.extend(f"{name}: {problem}" for problem in problems)
                touched.update(renamed)
                for added, removed, paths in parse_numstat(git(repo, "apply", "--numstat", "-z", "-", data=raw)):
                    if added == "-" or removed == "-":
                        issues.append(f"{name}: nhị phân")
                    touched.update(paths)
            for path in sorted(touched):
                if not safe_path(path):
                    issues.append(f"đường dẫn không an toàn: {ten(path)}")
                elif denied(path):
                    issues.append(f"vùng cấm: {path}")
                elif not in_scope(path, scope):
                    issues.append(f"ngoài scope: {path}")
            if issues:
                raise Loi("; ".join(issues))
            add("A4", "PASS", f"{len(touched)} đường dẫn (gồm tên cũ và mới khi đổi tên, so khớp không phân biệt hoa thường) đều trong scope, không vùng cấm, chỉ patch văn bản")
        except Loi as exc:
            add("A4", "FAIL", str(exc))
            skip_rest("không chạy do A4 FAIL")
            raise Xong()

        object_dir = scratch_root / "objects"
        object_dir.mkdir()
        env = {"GIT_INDEX_FILE": str(scratch_root / "index"), "GIT_OBJECT_DIRECTORY": str(object_dir), "GIT_ALTERNATE_OBJECT_DIRECTORIES": str(objects)}
        try:
            git(repo, "read-tree", base, env=env)
            for number, name in enumerate(patches):
                git(repo, "apply", "--cached", "--check", "-", env=env, data=files[name])
                git(repo, "apply", "--cached", "-", env=env, data=files[name])
            add("A5", "PASS", f"áp {len(patches)} patch vào index tạm tại base (object ghi vào thư mục tạm, không ghi vào repo)")
        except Loi as exc:
            add("A5", "FAIL", str(exc))
            skip_rest("không chạy do A5 FAIL")
            raise Xong()

        try:
            status = git(repo, "diff-index", "--cached", "-z", "--name-status", "--no-renames", base, env=env).split(b"\x00")
            diff = {status[i + 1].decode("utf-8"): status[i].decode("ascii") for i in range(0, len(status) - 1, 2)}
            numstat = {paths[0]: (added, removed) for added, removed, paths in parse_numstat(git(repo, "diff-index", "--cached", "-z", "--numstat", "--text", "--no-renames", base, env=env))}
            base_paths = {}
            for item in git(repo, "ls-tree", "-r", "-z", "--name-only", "--full-tree", base, env=env).split(b"\x00"):
                if item:
                    base_paths[item.decode("utf-8", "replace")] = item.decode("utf-8", "replace")
            staged = {}
            for entry in git(repo, "ls-files", "-s", "-z", env=env).split(b"\x00"):
                if entry:
                    meta, _, path = entry.partition(b"\t")
                    mode, oid, stage = meta.decode("ascii").split()
                    staged[path.decode("utf-8")] = (mode, oid, stage)
            issues = []
            if set(diff) != set(post):
                extra, missing = sorted(set(diff) - set(post)), sorted(set(post) - set(diff))
                issues.append("tập tệp đổi khác post_apply" + (f"; thừa: {', '.join(ten(item) for item in extra)}" if extra else "") + (f"; thiếu: {', '.join(ten(item) for item in missing)}" if missing else ""))
            final = {}
            for item in set(base_paths.values()) - {path for path, state in diff.items() if state == "D"} | {path for path, state in diff.items() if state != "D"}:
                final.setdefault(item.casefold(), set()).add(item)
            for group in sorted(final.values(), key=sorted):
                if len(group) > 1 and group & set(diff):
                    issues.append("trùng tên khi bỏ hoa thường: " + ", ".join(ten(item) for item in sorted(group)))
            for path in sorted(diff):
                if not safe_path(path) or denied(path) or not in_scope(path, scope):
                    issues.append(f"sau áp ngoài scope, vùng cấm hoặc tên không an toàn: {ten(path)}")

                old = base_entry(repo, base, path, env=env)
                if old:
                    old_raw[path] = blob(repo, old[1], env=env)
                record = {"oid": None, "mode": None, "them": int(numstat.get(path, ("0", "0"))[0]), "xoa": int(numstat.get(path, ("0", "0"))[1]), "quet": None}
                if diff[path] != "D":
                    mode, oid, stage = staged[path]
                    if stage != "0":
                        issues.append(f"{ten(path)}: stage khác 0")
                    if mode != (old[0] if old else "100644"):
                        issues.append(f"{ten(path)}: mode khác mong đợi")
                    record["oid"] = "git:" + oid
                    record["mode"] = mode
                    changed[path] = blob(repo, oid, env=env)
                report["tep"][path] = record
                want_item = post.get(path)
                if want_item is not None:
                    if want_item["oid"] != record["oid"]:
                        issues.append(f"{ten(path)}: OID khác post_apply")
                    if (want_item["them"], want_item["xoa"]) != (record["them"], record["xoa"]):
                        issues.append(f"{ten(path)}: numstat {record['them']}/{record['xoa']} khác post_apply {want_item['them']}/{want_item['xoa']}")
            if issues:
                raise Loi("; ".join(issues))
            add("A6", "PASS", f"{len(diff)} tệp đổi khớp post_apply (OID lấy từ index tạm, numstat), đều trong scope")
        except (Loi, KeyError, ValueError, UnicodeDecodeError) as exc:
            add("A6", "FAIL", str(exc))

        tools_dir = scratch_root / "base_tools"
        try:
            for name in BASE_TOOLS:
                entry = base_entry(repo, base, name, env=env)
                if not entry:
                    raise Loi(f"base không có {name}")
                target = tools_dir / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(blob(repo, entry[1], env=env))
            rules = json.loads((tools_dir / "tools/scan_rules.json").read_text(encoding="utf-8"))
            levels = dict(STRUCT_RULES)
            levels.update({item["rule"]: item["level"] for item in rules["patterns"]})
            scanner = {"py": tools_dir / "tools/scan.py", "rules": tools_dir / "tools/scan_rules.json", "ruleset": rules["ruleset"], "levels": levels}
            report["scanner"] = {"nguon": "base", "scan_py": "sha256:" + hashlib.sha256(scanner["py"].read_bytes()).hexdigest(), "ruleset": rules["ruleset"]}
        except (Loi, OSError, ValueError, KeyError, TypeError) as exc:
            add("K1", "FAIL", f"không lấy được scanner từ base: {exc}")
            skip_rest("không chạy do K1 FAIL")
            raise Xong()

        add("K1", *check_text(changed, old_raw))

        scan_dir = scratch_root / "scan"
        scan_dir.mkdir()
        new, issues, warns, scanned = [], [], [], 0
        for index, (name, raw) in enumerate(sorted(changed.items())):
            try:
                level, found, problems, cautions = scan_one(name, raw, old_raw.get(name), scan_dir, index, scanner)
                report["tep"][name]["quet"] = level
                scanned += 1
                new.extend(found)
                issues.extend(problems)
                warns.extend(cautions)
            except Loi as exc:
                issues.append(f"{name}: {exc}")
        if scanned != len(changed):
            issues.append(f"chỉ quét {scanned}/{len(changed)} tệp")
        report["quet"] = f"{scanned}/{len(changed)}"
        message = f"scanner base, ruleset {scanner['ruleset']}, quét {scanned}/{len(changed)} tệp, mới {len(new)}"
        add("K2", "FAIL" if new or issues else ("WARN" if warns else "PASS"), "; ".join([message] + new + issues + warns))

        if args.profile_scanner:
            profile_dir = scratch_root / "profile"
            profile_dir.mkdir()
            profile_bytes = args.profile_scanner.read_bytes()
            profile_copy = scratch_root / "profile_scanner" / "quet_profile_hook.py"
            profile_copy.parent.mkdir()
            profile_copy.write_bytes(profile_bytes)
            new, issues, scanned = [], [], 0
            for index, (name, raw) in enumerate(sorted(changed.items())):
                try:
                    new.extend(profile_one(name, raw, old_raw.get(name), profile_dir, index, profile_copy, tools_dir / "tools/hooks/pre-push"))
                    scanned += 1
                except (Loi, ValueError) as exc:
                    issues.append(str(exc))
            if scanned != len(changed):
                issues.append(f"chỉ quét {scanned}/{len(changed)} tệp")
            report["profile"] = {"scanner": "sha256:" + hashlib.sha256(profile_bytes).hexdigest(), "hook": "sha256:" + hashlib.sha256((tools_dir / "tools/hooks/pre-push").read_bytes()).hexdigest(), "quet": f"{scanned}/{len(changed)}"}
            add("K3", "FAIL" if new or issues else "PASS", "; ".join([f"profile hook của base, quét {scanned}/{len(changed)} tệp, mới {len(new)}"] + new + issues))
        else:
            if args.nghiem_thu:
                add("K3", "FAIL", "nghiệm thu yêu cầu profile scan nhưng không có --profile-scanner: chưa đủ bằng chứng")
            else:
                add("K3", "KHONG_CHAY", "không có --profile-scanner (lượt thử, không dùng cho nghiệm thu)")

        add("K4", *check_code(changed))
        add("K5", *check_schemas(changed, tools_dir, scan_dir))
        try:
            add("K6", *check_version_words(changed, {path for path, state in diff.items() if state == "D"}, repo, base, limits))
        except (Loi, UnicodeDecodeError) as exc:
            add("K6", "FAIL", str(exc))
    except Xong:
        pass
    except Exception as exc:
        add("X", "FAIL", f"lỗi nội bộ: {type(exc).__name__}")
        skip_rest("không chạy do lỗi nội bộ")
    finally:
        report["tam_da_xoa"] = remove_tree(scratch_root)
    if not report["tam_da_xoa"]:
        add("T", "WARN", "thư mục tạm còn sót, cần xóa tay")
    return finish(report, args)


def finish(report, args):
    items = report["items"]
    items.append({"check": "V", "level": "CHUA_CHAY", "msg": "validate.py --strict --drift và gate chạy trên commit thật, không chạy ở bước áp thử"})
    failures = [item["check"] for item in items if item["level"] == "FAIL"]
    absent = [item["check"] for item in items if item["level"] == "KHONG_CHAY"]
    warnings = [item["check"] for item in items if item["level"] == "WARN"]
    verdict = "KHONG_DAT" if failures else ("DAT_MOT_PHAN" if absent else "DAT")
    report["ket_qua"] = verdict
    report["van_tay"] = fingerprint(report["tep"])
    report["summary"] = f"AP_DUNG_GOI {verdict} · FAIL: {','.join(failures) or '-'} · WARN: {','.join(warnings) or '-'} · KHONG_CHAY: {','.join(absent) or '-'} · zip={report['zip'] or '-'} · base={report['base']} · muc_dich={report['muc_dich']} · tep={len(report['tep'])} · van_tay={report['van_tay']} · quet={report.get('quet', '-')} · validate=CHUA_CHAY"
    text = json.dumps(report, ensure_ascii=False, indent=1)
    stream = getattr(args, "out_stream", None)
    if stream:
        try:
            stream.write(text + "\n")
            stream.close()
        except OSError as exc:
            print(f"lỗi ghi --out: {type(exc).__name__}", file=sys.stderr)
            return 1
    if args.json:
        print(text)
    else:
        print(report["summary"])
        for item in items:
            print(f"  {item['check']} {item['level']}: {item['msg']}")
        for path, record in sorted(report["tep"].items()):
            print(f"  tep {ten(path)}: {record['oid'] or 'xoa'} +{record['them']}/-{record['xoa']} quet={record['quet'] or '-'}")
    return 1 if failures else (3 if verdict == "DAT_MOT_PHAN" else 0)


def tool_digest():
    return "sha256:" + hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def fingerprint(tep):
    lines = sorted(f"{path} {record['oid'] or 'xoa'}" for path, record in tep.items())
    return "sha256:" + hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest() if lines else None


def git_version():
    try:
        out = subprocess.run([GIT_EXE or "git", "--version"], capture_output=True, env=git_env(), cwd=NEUTRAL_DIR, timeout=60).stdout.decode("utf-8", "replace")
        match = re.search(r"(\d+)\.(\d+)\.(\d+)", out)
        return match.group(0) if match else None
    except (OSError, subprocess.TimeoutExpired):
        return None


def environment():
    return {"python": platform.python_version(), "git": git_version(), "he_dieu_hanh": platform.system()}


def cmd_moi_truong(args):
    items = []
    def add(check, ok, msg):
        items.append({"check": check, "level": "PASS" if ok else "FAIL", "msg": msg})
    env = environment()
    add("M1", sys.version_info >= (3, 9), f"Python {env['python']} (cần ≥ 3.9)")
    version = tuple(int(x) for x in (env["git"] or "0.0.0").split("."))
    add("M2", version >= (2, 20, 0), f"Git {env['git']} (cần ≥ 2.20)")
    missing = []
    for module in ("jsonschema", "yaml"):
        try:
            __import__(module)
        except ImportError:
            missing.append(module)
    add("M3", not missing, "đủ jsonschema, PyYAML" if not missing else f"thiếu: {', '.join(missing)}")
    try:
        top = Path(git(args.repo, "rev-parse", "--show-toplevel").decode("utf-8").strip()).resolve()
        add("M4", top == args.repo.resolve(), "REPO là gốc repo Git" if top == args.repo.resolve() else "REPO không phải gốc repo")
    except (Loi, OSError, UnicodeDecodeError) as exc:
        add("M4", False, f"REPO không đọc được: {exc}")
    if args.base:
        try:
            ok = bool(HEX40.fullmatch(args.base)) and git(args.repo, "rev-parse", "--verify", "--end-of-options", args.base + "^{commit}").decode("ascii").strip() == args.base
        except (Loi, UnicodeDecodeError):
            ok = False
        add("M5", ok, "base có trong REPO" if ok else "base không có trong REPO (cần fetch)")
    profile = None
    if args.profile_scanner:
        exists = args.profile_scanner.is_file()
        profile = "sha256:" + hashlib.sha256(args.profile_scanner.read_bytes()).hexdigest() if exists else None
        add("M6", exists, f"profile scanner {profile}" if exists else "PROFILE_SCANNER không tồn tại")
    failures = [item["check"] for item in items if item["level"] == "FAIL"]
    report = {"cong_cu": "ap_dung_goi moi-truong", "cong_cu_sha256": tool_digest(), "moi_truong": env, "profile_scanner_sha256": profile, "items": items, "ket_qua": "KHONG_DAT" if failures else "DAT"}
    print(json.dumps(report, ensure_ascii=False, indent=1) if args.json else f"MOI_TRUONG {report['ket_qua']} · cong_cu={report['cong_cu_sha256']} · python={env['python']} · git={env['git']} · {env['he_dieu_hanh']}")
    if not args.json:
        for item in items:
            print(f"  {item['check']} {item['level']}: {item['msg']}")
    return 1 if failures else 0


def load_report(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("cong_cu") != "ap_dung_goi" or not isinstance(data.get("tep"), dict):
        raise Loi(f"{ten(path.name)} không phải báo cáo ap_dung_goi")
    return data


def cmd_doi_chieu(args):
    issues = []
    try:
        report = load_report(args.bao_cao)
        base = (report.get("base") or "").removeprefix("git:")
        if not HEX40.fullmatch(base) or not HEX40.fullmatch(args.commit):
            raise Loi("base trong báo cáo hoặc --commit không phải SHA 40 ký tự")
        if report.get("ket_qua") != "DAT":
            issues.append(f"báo cáo áp thử là {report.get('ket_qua')}, không phải DAT")
        if args.nghiem_thu and report.get("muc_dich") != "nghiem_thu":
            issues.append("báo cáo không chạy ở chế độ nghiệm thu")
        if git(args.repo, "rev-parse", "--verify", "--end-of-options", args.commit + "^{commit}").decode("ascii").strip() != args.commit:
            raise Loi("commit không có trong repo")
        result = subprocess.run(git_command(args.repo, "merge-base", "--is-ancestor", base, args.commit), capture_output=True, env=git_env(), cwd=NEUTRAL_DIR, timeout=SUBPROCESS_TIMEOUT)
        if result.returncode != 0:
            issues.append("base của báo cáo không phải tổ tiên của commit")
        status = git(args.repo, "diff-tree", "-r", "-z", "--name-status", "--no-renames", base, args.commit).split(b"\x00")
        actual = {status[i + 1].decode("utf-8"): status[i].decode("ascii") for i in range(0, len(status) - 1, 2)}
        numstat = {paths[0]: (added, removed) for added, removed, paths in parse_numstat(git(args.repo, "diff-tree", "-r", "-z", "--numstat", "--text", "--no-renames", base, args.commit))}
        expected = report["tep"]
        extra, missing = sorted(set(actual) - set(expected)), sorted(set(expected) - set(actual))
        if extra:
            issues.append(f"commit đổi thêm: {', '.join(ten(item) for item in extra)}")
        if missing:
            issues.append(f"commit thiếu: {', '.join(ten(item) for item in missing)}")
        for path in sorted(set(actual) & set(expected)):
            entry = base_entry(args.repo, args.commit, path) if actual[path] != "D" else None
            oid = "git:" + entry[1] if entry else None
            if oid != expected[path]["oid"]:
                issues.append(f"{ten(path)}: OID trên commit khác lần áp thử")
            if "mode" not in expected[path]:
                issues.append(f"{ten(path)}: báo cáo không có mode (báo cáo cũ hơn 0.4)")
            elif (entry[0] if entry else None) != expected[path]["mode"]:
                issues.append(f"{ten(path)}: mode trên commit khác lần áp thử")
            if numstat.get(path) != (str(expected[path]["them"]), str(expected[path]["xoa"])):
                issues.append(f"{ten(path)}: numstat khác lần áp thử")
    except Loi as exc:
        issues.append(str(exc))
    except (OSError, ValueError, KeyError, UnicodeDecodeError, subprocess.TimeoutExpired) as exc:
        issues.append(f"lỗi {type(exc).__name__}")
        report = {}
    verdict = "LECH" if issues else "KHOP"
    out = {"cong_cu": "ap_dung_goi doi-chieu", "cong_cu_sha256": tool_digest(), "bao_cao_sha256": "sha256:" + hashlib.sha256(args.bao_cao.read_bytes()).hexdigest() if args.bao_cao.is_file() else None, "commit": "git:" + args.commit, "van_tay": report.get("van_tay"), "ket_qua": verdict, "lech": issues}
    print(json.dumps(out, ensure_ascii=False, indent=1) if args.json else f"DOI_CHIEU {verdict} · commit=git:{args.commit} · bao_cao={out['bao_cao_sha256']} · van_tay={out['van_tay']}" + "".join(f"\n  LECH: {clean(item, 300)}" for item in issues))
    return 1 if issues else 0


COMPARE_KEYS = ("cong_cu_sha256", "muc_dich", "mau_goi", "zip", "base", "kem", "ket_qua", "van_tay", "quet", "scanner")


def cmd_so_sanh(args):
    issues = []
    try:
        left, right = load_report(args.a), load_report(args.b)
        for key in COMPARE_KEYS:
            if left.get(key) != right.get(key):
                issues.append(f"{key} khác")
        if sorted(left.get("scope", [])) != sorted(right.get("scope", [])):
            issues.append("scope khác")
        if left["tep"] != right["tep"]:
            for path in sorted(set(left["tep"]) | set(right["tep"])):
                if left["tep"].get(path) != right["tep"].get(path):
                    issues.append(f"tep {ten(path)} khác")
        levels = lambda data: {item["check"]: item["level"] for item in data.get("items", [])}
        a_levels, b_levels = levels(left), levels(right)
        for check in sorted(set(a_levels) | set(b_levels)):
            if a_levels.get(check) != b_levels.get(check):
                issues.append(f"{check}: {a_levels.get(check)} / {b_levels.get(check)}")
        if (left.get("profile") or {}).get("scanner") != (right.get("profile") or {}).get("scanner"):
            issues.append("profile scanner khác (ghi nhận, kiểm nguồn)")
        notes = [f"môi trường A {left.get('moi_truong')}, B {right.get('moi_truong')}"]
    except Loi as exc:
        issues.append(str(exc))
    except (OSError, ValueError, KeyError) as exc:
        issues.append(f"lỗi {type(exc).__name__}")
        notes = []
    verdict = "LECH" if issues else "KHOP"
    print(f"SO_SANH {verdict}" + "".join(f"\n  LECH: {clean(item, 300)}" for item in issues) + "".join(f"\n  ghi chú: {item}" for item in notes))
    return 1 if issues else 0


def main():
    parser = argparse.ArgumentParser(description="Kiểm và áp thử gói patch vào index tạm tại base. Không commit, không push, không chạy mã trong gói. validate/gate chạy sau trên commit thật.")
    sub = parser.add_subparsers(dest="lenh", required=True)
    ap = sub.add_parser("ap", help="kiểm và áp thử một gói")
    ap.add_argument("--repo", required=True, type=Path, help="gốc repo (chỉ đọc; object mới ghi vào thư mục tạm)")
    ap.add_argument("--goi", required=True, type=Path, help="file ZIP của gói")
    ap.add_argument("--zip-sha256", required=True, help="digest ZIP nhận riêng từ người soạn, dạng sha256:<64 hex>")
    ap.add_argument("--base", required=True, help="SHA commit base đầy đủ 40 ký tự")
    ap.add_argument("--scope", action="append", required=True, help="đường dẫn được phép sửa, lấy từ write_scope của thẻ hoặc câu 🔒; thư mục kết thúc bằng /")
    ap.add_argument("--profile-scanner", type=Path, help="đường dẫn quet_profile_hook.py tin cậy, ngoài gói")
    ap.add_argument("--nghiem-thu", action="store_true", help="lượt nghiệm thu: thiếu profile scan là FAIL")
    ap.add_argument("--max-words", action="append", default=[], help="path=số từ tối đa")
    ap.add_argument("--out", type=Path, help="ghi báo cáo JSON vào file mới")
    ap.add_argument("--json", action="store_true", help="in JSON thay cho bảng")
    env = sub.add_parser("moi-truong", help="kiểm đầu phiên: Python, Git, thư viện, repo, scanner")
    env.add_argument("--repo", required=True, type=Path)
    env.add_argument("--base")
    env.add_argument("--profile-scanner", type=Path)
    env.add_argument("--json", action="store_true")
    check = sub.add_parser("doi-chieu", help="đối chiếu commit thực tế với báo cáo áp thử")
    check.add_argument("--repo", required=True, type=Path)
    check.add_argument("--bao-cao", required=True, type=Path)
    check.add_argument("--commit", required=True)
    check.add_argument("--nghiem-thu", action="store_true", help="báo cáo phải chạy ở chế độ nghiệm thu")
    check.add_argument("--json", action="store_true")
    compare = sub.add_parser("so-sanh", help="so hai báo cáo áp thử từ hai máy hoặc hai model")
    compare.add_argument("a", type=Path)
    compare.add_argument("b", type=Path)
    args = parser.parse_args()
    global GIT_EXE, NEUTRAL_DIR, EMPTY_ATTRIBUTES
    GIT_EXE = find_git()
    if not GIT_EXE:
        print("lỗi dùng: không tìm thấy git trong PATH (đường dẫn tuyệt đối)", file=sys.stderr)
        return 2
    NEUTRAL_DIR = tempfile.mkdtemp(prefix="ap_dung_goi_cwd_")
    EMPTY_ATTRIBUTES = os.path.join(NEUTRAL_DIR, "attributes_rong")
    try:
        open(EMPTY_ATTRIBUTES, "w").close()
        return {"ap": cmd_ap, "moi-truong": cmd_moi_truong, "doi-chieu": cmd_doi_chieu, "so-sanh": cmd_so_sanh}[args.lenh](args)
    except Exception as exc:
        print(f"KHONG_DAT · lỗi nội bộ: {type(exc).__name__}", file=sys.stderr)
        return 1
    finally:
        remove_tree(NEUTRAL_DIR)


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    sys.exit(main())

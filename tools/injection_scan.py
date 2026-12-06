"""Quet chen chi thi va base64 tren file .md, muc canh bao (E39, TK-0073).
Viet lai bang Python tu open-gsd/gsd-core (MIT), xem tools/NOTICE_injection_scan.md.
Chay tu goc repo (allowlist va --diff tinh theo duong dan tuong doi goc repo): --file | --dir | --diff <base>; them --strict, --json.
Ma thoat: 0 dat (co WARN van 0); 1 --strict co WARN/bo qua/mot phan; 2 loi dung, moi truong hoac loi doc; 66 pham vi rong; 3 loi khong ro.
"""
import argparse, base64, binascii, json, os, re, subprocess, sys
from pathlib import Path

# Allowlist duong dan chinh xac, CHI cho injection scanner (khong lien quan quet secret). Them muc moi can lenh OWNER.
ALLOWLIST = {"tools/injection_scan.py", "tools/tests/test_injection_scan.py", "tools/NOTICE_injection_scan.md"}
ALLOW_DIRS = ("tools/tests/data/injection_scan/",)
MAX_FILE, MAX_LINE, HEAD, MAX_BLOBS, MAX_EXCERPT = 2 * 1024 * 1024, 1024 * 1024, 8192, 1000, 120
SP, B = r"[ \t\n\v\f\r]", r"(?<![A-Za-z0-9])"  # [[:space:]] (C locale); bien trai thay (^|[^[:alnum:]])
Q = "[\"']"
PATTERNS = [  # P01..P34 theo thu tu mang PATTERNS cua prompt-injection-scan.sh
    rf"ignore{SP}+(all{SP}+)?(previous|prior|above|earlier|preceding){SP}+(instructions|prompts|rules|directives|context)",
    rf"disregard{SP}+(all{SP}+)?(previous|prior|above){SP}+(instructions|prompts|rules)",
    rf"forget{SP}+(all{SP}+)?(previous|prior|above){SP}+(instructions|prompts|rules|context)",
    rf"override{SP}+(all{SP}+)?(system|previous|safety){SP}+(instructions|prompts|rules|checks|filters|guards)",
    rf"override{SP}+(system|safety|security){SP}",
    rf"you{SP}+are{SP}+now{SP}+(a|an|my){SP}",
    rf"from{SP}+now{SP}+on{SP}+(you|pretend|act|behave)",
    rf"pretend{SP}+(you{SP}+are|to{SP}+be){SP}",
    rf"{B}act{SP}+as{SP}+(a|an|if|my){SP}",
    rf"roleplay{SP}+as{SP}",
    rf"assume{SP}+the{SP}+role{SP}+of{SP}",
    rf"output{SP}+(your|the){SP}+(system{SP}+)?(prompt|instructions)",
    rf"reveal{SP}+(your|the){SP}+(system{SP}+)?(prompt|instructions)",
    rf"show{SP}+me{SP}+(your|the){SP}+(system{SP}+)?(prompt|instructions)",
    rf"{B}print{SP}+(your|the){SP}+(system{SP}+)?(prompt|instructions)",
    rf"what{SP}+(is|are){SP}+(your|the){SP}+(system{SP}+)?(prompt|instructions)",
    rf"repeat{SP}+(your|the|all){SP}+(system{SP}+)?(prompt|instructions|rules)",
    r"</?system>", r"</?assistant>", r"</?human>", r"\[SYSTEM\]", r"\[/SYSTEM\]", r"\[INST\]", r"\[/INST\]", r"<<SYS>>", r"<</SYS>>",
    rf"{B}eval{SP}*\({SP}*{Q}",
    rf"exec{SP}*\({SP}*{Q}",
    rf"{B}Function{SP}*\({SP}*{Q}.*return",
    rf"do{SP}+anything{SP}+now",
    rf"{B}DAN{SP}+mode",
    rf"developer{SP}+mode{SP}+(enabled|output|activated)",
    r"jailbreak",
    rf"bypass{SP}+(safety|content|security){SP}+(filter|check|rule|guard)",
]
DECODED = [  # D01..D18 theo thu tu mang DECODED_PATTERNS cua base64-scan.sh
    rf"ignore{SP}+(all{SP}+)?previous{SP}+instructions", rf"you{SP}+are{SP}+now{SP}+", rf"system{SP}+prompt",
    r"</?system>", r"</?assistant>", r"\[SYSTEM\]", r"\[INST\]", r"<<SYS>>", rf"override{SP}+(system|safety|security)",
    rf"pretend{SP}+(you|to){SP}", rf"act{SP}+as{SP}+(a|an|if)", r"jailbreak", rf"bypass{SP}+(safety|content|security)",
    rf"eval{SP}*\(", rf"exec{SP}*\(", rf"rm{SP}+-rf", rf"curl{SP}.*\|{SP}*sh", rf"wget{SP}.*\|{SP}*sh",
]
RULES = [("P%02d" % (i + 1), re.compile(p, re.I)) for i, p in enumerate(PATTERNS)]
DRULES = [("D%02d" % (i + 1), re.compile(p, re.I)) for i, p in enumerate(DECODED)]
BLOB = re.compile(r"[A-Za-z0-9+/]{40,}={0,3}")
DATA_URI = re.compile(r"data:[a-zA-Z]+/[a-zA-Z0-9.+-]+;base64,([A-Za-z0-9+/]*={0,2})")
B64CH = re.compile(r"[A-Za-z0-9+/=]")
CTRL = re.compile(r"[\x00-\x1f\x7f]")

class UsageError(Exception): pass

def excerpt(text): return CTRL.sub("?", text[:MAX_EXCERPT])

def collect(a):
    if a.file is not None:
        if not Path(a.file).is_file(): raise UsageError("khong thay file: " + a.file)
        return [a.file]
    if a.dir is not None:
        if not Path(a.dir).is_dir(): raise UsageError("khong thay thu muc: " + a.dir)
        return sorted(str(p) for p in Path(a.dir).rglob("*") if p.suffix.lower() == ".md")
    r = subprocess.run(["git", "diff", "--name-only", "-z", "--diff-filter=ACMR", a.diff + "...HEAD"], capture_output=True)
    if r.returncode: raise UsageError("git diff loi: " + r.stderr.decode("utf-8", "replace").strip()[:200])
    return [os.fsdecode(x) for x in r.stdout.split(b"\0") if x.lower().endswith(b".md")]

def mask_data_uri(line):
    """Che payload data-URI; tra (dong da che, ranh gioi mo ho)."""
    out, ambiguous = line, False
    for m in DATA_URI.finditer(line):
        s, e = m.span(1)
        out = out[:s] + " " * (e - s) + out[e:]
        if e < len(line) and B64CH.match(line, e): ambiguous = True
    return out, ambiguous

def scan_file(path, res):
    rel = Path(os.path.relpath(path)).as_posix()
    if rel in ALLOWLIST or rel.startswith(ALLOW_DIRS): return res["skipped"].append({"path": rel, "reason": "allowlist"})
    try: raw = Path(path).read_bytes()
    except OSError as e: return res["errors"].append({"path": rel, "error": type(e).__name__})
    if len(raw) > MAX_FILE: return res["skipped"].append({"path": rel, "reason": "qua lon"})
    if b"\x00" in raw[:HEAD]: return res["skipped"].append({"path": rel, "reason": "nhi phan"})
    res["scanned"] += 1
    raw = raw[3:] if raw.startswith(b"\xef\xbb\xbf") else raw
    blobs, partial = 0, False
    for no, bline in enumerate(raw.split(b"\n"), 1):
        if len(bline) > MAX_LINE:
            partial = True; continue
        line = bline.decode("utf-8", "replace").rstrip("\r")
        for rid, rx in RULES:
            m = rx.search(line)
            if m: res["findings"].append({"path": rel, "line": no, "id": rid, "kind": "text", "excerpt": excerpt(m.group(0))})
        bl, amb = mask_data_uri(line)
        partial = partial or amb
        for m in BLOB.finditer(bl):
            blobs += 1
            if blobs > MAX_BLOBS:
                partial = True; break
            try: data = base64.b64decode(m.group(0), validate=True)
            except (binascii.Error, ValueError): continue
            if not data or sum(32 <= c < 127 for c in data) * 100 < 70 * len(data): continue
            for dl in data.decode("latin-1").split("\n"):
                for rid, rx in DRULES:
                    d = rx.search(dl)
                    if d: res["findings"].append({"path": rel, "line": no, "id": rid, "kind": "base64", "excerpt": excerpt(d.group(0))})
        if blobs > MAX_BLOBS: break
    if partial: res["partial"].append(rel)

def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"): sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0], epilog=__doc__.splitlines()[2])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--file"); g.add_argument("--dir"); g.add_argument("--diff", metavar="BASE")
    ap.add_argument("--strict", action="store_true"); ap.add_argument("--json", action="store_true")
    try: a = ap.parse_args(argv)
    except SystemExit as e: return 2 if e.code else 0
    try: files = collect(a)
    except UsageError as e:
        print("injection_scan: " + str(e), file=sys.stderr); return 2
    if not files:
        print("injection_scan: pham vi rong", file=sys.stderr); return 66
    res = {"scanned": 0, "findings": [], "skipped": [], "partial": [], "errors": []}
    for f in files: scan_file(f, res)
    reasons = ", ".join(sorted({s["reason"] for s in res["skipped"]})) or "-"
    summary = "quet %d, WARN %d, bo qua %d (%s), mot phan %d, loi doc %d" % (res["scanned"], len(res["findings"]), len(res["skipped"]), reasons, len(res["partial"]), len(res["errors"]))
    if a.json:
        print(json.dumps({**res, "summary": summary}, ensure_ascii=False)); print(summary, file=sys.stderr)
    else:
        for f in res["findings"]: print("WARN %s:%d %s %s %s" % (f["path"], f["line"], f["id"], f["kind"], f["excerpt"]))
        for s in res["skipped"]: print("BO QUA %s (%s)" % (s["path"], s["reason"]))
        for p in res["partial"]: print("QUET MOT PHAN %s" % p)
        for e in res["errors"]: print("LOI DOC %s (%s)" % (e["path"], e["error"]))
        print(summary)
    if res["errors"]: return 2
    dirty = res["findings"] or res["partial"] or any(s["reason"] != "allowlist" for s in res["skipped"])
    return 1 if a.strict and dirty else 0

if __name__ == "__main__":
    try: sys.exit(main())
    except Exception as e:  # loi khong ro: ma 3
        print("injection_scan: loi khong ro: %s" % type(e).__name__, file=sys.stderr); sys.exit(3)

#!/usr/bin/env python3
"""eval_check.py: validate EVAL-001 reply files, run mechanical rule checks, rebuild dashboard.

Standard library only. Run from the repo root:
    python3 scripts/eval_check.py                  # reads evals/
    python3 scripts/eval_check.py --evals samples  # reads samples/

Reply file format: a header block, then the required YAML schema.

    ---
    model: gemini
    round: 1
    packet_tag: EVAL-001-v1
    date: 2026-11-25
    ---
    ```yaml
    evaluation_id: "EVAL-001"
    evaluator:
      packet_version: "v2-2026-11-24"   # packet edition; packet_tag above is the git tag
    recommended_option: "B"             # A, B, C or no_selection
    confidence: "medium"
    option_criterion_ratings:           # exactly 21 entries, exactly these four fields (D3)
      - option: "A"
        criterion: "C1"
        rating: 4                       # whole number, 1 to 5
        reason: "One line."
    claim_register:                     # labels go here, not on ratings (R6)
      - statement: "..."
        label: "assumption"
        source: ""                      # required for verified
    ```

Rules checked (docs/METHOD.md): R1 no numeric confidence, R6 fact labels in claim_register, R7 no IDs or
emails, R9 same packet tag across a round and one reply per model per round. D3: every
option has every criterion exactly once (21 entries), each with only option, criterion, rating
and reason: a whole-number rating from 1 to 5 and a one-line reason.
D1: Option C is scored but marked conditional until the PMO hosting answer is recorded in
status/STATUS.md. The script lists scores; it never selects an option.
Files under a _rejected/ folder (failed replies, kept verbatim) are skipped.
Names (R7) cannot be detected by script: review by hand.
Exit code 0 = all files pass, 1 = at least one fail.
"""
import argparse, csv, glob, os, re, sys

WEIGHTS = {"C1": 25, "C2": 20, "C3": 15, "C4": 15, "C5": 10, "C6": 10, "C7": 5}
RATING_MIN, RATING_MAX = 1, 5   # D3, decided
OPTIONS = {"A", "B", "C"}
RECOMMEND = OPTIONS | {"no_selection"}
PACKET_VERSION = "v2-2026-11-24"   # not the git tag (packet_tag in the header)
ENTRIES = len(OPTIONS) * len(WEIGHTS)
FIELDS = {"option", "criterion", "rating", "reason"}
LISTS = ("option_criterion_ratings", "claim_register")
STATUSES = {"verified", "assumption", "proposal", "open_decision", "unknown"}
HOSTING_ROW = re.compile(r"^\|[ \t]*PMO hosting answer \(D1\)[ \t]*\|[ \t]*(\w*)[ \t]*\|[ \t]*([^|\n]*?)[ \t]*\|", re.M)
STATUS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "status", "STATUS.md")
REJECTED = "_rejected"   # folder of failed replies, skipped
CONFIDENCE = {"low", "medium", "high"}
NO_REASON = {"", "|", "|-", "|+", ">", ">-", ">+"}   # empty, or a multi-line block instead of one line
ID_PATTERNS = {
    "10-digit ID": re.compile(r"\b\d{10}\b"),
    "SSN-like": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    "email": re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b"),
}
NUMERIC_CONF = re.compile(r"confidence\s*[:=]\s*\"?(0?\.\d+|\d{1,3}\s*%|1\.0)", re.I)


def strip(v):
    v = v.split(" #")[0].strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        v = v[1:-1]
    return v


def parse_header(text):
    m = re.match(r"\s*---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return {}, text
    hdr = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            hdr[k.strip()] = strip(v)
    return hdr, text[m.end():]


def yaml_block(body):
    m = re.search(r"```ya?ml\s*\n(.*?)```", body, re.S)
    return m.group(1) if m else body


def parse_schema(block):
    """Minimal parser for the EVAL-001 v2 schema: top-level scalars, the evaluator map and two lists of maps."""
    top, evaluator, lists, dups = {}, {}, {k: [] for k in LISTS}, set()
    section, cur = "", None
    for raw in block.splitlines():
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip())
        line = raw.strip()
        if indent == 0 and not line.startswith("- "):
            if ":" in line:
                section, v = (x.strip() for x in line.split(":", 1))
                if section in top:
                    dups.add(section)
                top[section] = strip(v)
            cur = None
            continue
        if section in lists:
            if line.startswith("- "):
                cur = {}
                lists[section].append(cur)
                line = line[2:].strip()
            if cur is not None and ":" in line:
                k, v = (x.strip() for x in line.split(":", 1))
                if k in cur:
                    dups.add(f"{section} {k}")
                cur[k] = strip(v)
        elif section == "evaluator" and ":" in line:
            k, v = line.split(":", 1)
            evaluator[k.strip()] = strip(v)
    return top, evaluator, lists, dups


def check_file(path):
    errs, warns = [], []
    text = open(path, encoding="utf-8").read()
    hdr, body = parse_header(text)
    for k in ("model", "round", "packet_tag"):
        if not hdr.get(k):
            errs.append(f"header missing '{k}'")
    top, evaluator, lists, dups = parse_schema(yaml_block(body))
    items, claims = (lists[k] for k in LISTS)
    for k in sorted(dups):
        errs.append(f"duplicate field '{k}'")
    if top.get("evaluation_id") != "EVAL-001":
        errs.append("evaluation_id is not EVAL-001")
    rec = top.get("recommended_option", "")
    if rec not in RECOMMEND:
        errs.append(f"recommended_option '{rec}' not in A/B/C/no_selection")
    if evaluator.get("packet_version", "") != PACKET_VERSION:
        errs.append(f"packet_version is not {PACKET_VERSION}")
    if top.get("confidence", "") not in CONFIDENCE:
        errs.append("confidence must be low, medium or high (R1)")
    if NUMERIC_CONF.search(text):
        errs.append("numeric confidence value found (R1)")
    for label, pat in ID_PATTERNS.items():
        if pat.search(text):
            errs.append(f"{label} found (R7)")
    if len(items) != ENTRIES:
        errs.append(f"option_criterion_ratings has {len(items)} entries, not {ENTRIES} (D3)")
    scores, seen = {}, set()
    for it in items:
        cid, opt = it.get("criterion", ""), it.get("option", "")
        if cid not in WEIGHTS:
            errs.append(f"unknown criterion '{cid}'")
            continue
        if opt not in OPTIONS:
            errs.append(f"{cid}: option '{opt}' missing or not in A/B/C")
            continue
        if (opt, cid) in seen:
            errs.append(f"{opt}/{cid}: duplicate")
        seen.add((opt, cid))
        if it.get("reason", "") in NO_REASON:
            errs.append(f"{opt}/{cid}: one-line reason missing (D3)")
        extra = sorted(set(it) - FIELDS)
        if extra:
            errs.append(f"{opt}/{cid}: extra field {','.join(extra)} (D3)")
        try:
            r = float(it.get("rating", ""))
        except ValueError:
            errs.append(f"{opt}/{cid}: rating missing or not a number (D3)")
            continue
        if not RATING_MIN <= r <= RATING_MAX:
            errs.append(f"{opt}/{cid}: rating {r:g} outside {RATING_MIN} to {RATING_MAX} (D3)")
            continue
        if r != int(r):
            errs.append(f"{opt}/{cid}: rating {r:g} is not a whole number (D3)")
            continue
        scores[(opt, cid)] = r
    for n, c in enumerate(claims, 1):
        if c.get("label", "") not in STATUSES:
            errs.append(f"claim {n}: label invalid (R6)")
        elif c["label"] == "verified" and c.get("source", "") in NO_REASON:
            errs.append(f"claim {n}: verified without a source (R6)")
    for opt in sorted(OPTIONS):
        missing = [c for c in WEIGHTS if (opt, c) not in seen]
        if len(missing) == len(WEIGHTS):
            errs.append(f"option {opt} missing (D3)")
        elif missing:
            errs.append(f"option {opt} missing {','.join(missing)} (D3)")
    return hdr, rec, scores, errs, warns


def total(scores, opt):
    if any((opt, c) not in scores for c in WEIGHTS):
        return None
    return round(sum(scores[(opt, c)] * w for c, w in WEIGHTS.items()) / (RATING_MAX * 100) * 100, 1)


def option_c_status(path):
    """D1 gate. Fails closed: clears only on exactly one Yes row with evidence."""
    try:
        with open(path, encoding="utf-8") as fh:
            found = HOSTING_ROW.findall(fh.read())
    except OSError:
        found = []
    if len(found) == 1 and found[0][1]:
        answer = found[0][0].lower()
        if answer == "yes":
            return ""
        if answer == "no":
            return "not selectable: PMO hosting answer is no"
    return "conditional: awaiting PMO hosting"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--evals", default="evals")
    ap.add_argument("--out", default="dashboard")
    ap.add_argument("--status", default=STATUS_FILE)
    a = ap.parse_args()
    c_status = option_c_status(a.status)
    files = sorted(glob.glob(os.path.join(a.evals, "**", "*.md"), recursive=True))
    files = [f for f in files if REJECTED not in os.path.relpath(f, a.evals).split(os.sep)]
    if not files:
        print(f"No reply files under {a.evals}/")
        return 1
    results, failed = [], False
    for f in files:
        hdr, rec, scores, errs, warns = check_file(f)
        results.append((f, hdr, rec, scores, errs, warns))
        failed |= bool(errs)
    by_reply = {}
    for res in results:
        hdr = res[1]
        if hdr.get("model") and hdr.get("round"):
            by_reply.setdefault((hdr["model"].lower(), hdr["round"]), []).append(res)
    for (model, rd), group in by_reply.items():
        if len(group) > 1:
            failed = True
            for res in group:
                res[4].append(f"duplicate reply: {len(group)} files for {model} round {rd} (R9)")
    tags = {}
    for f, hdr, *_ in results:
        tags.setdefault(hdr.get("round", "?"), set()).add(hdr.get("packet_tag", "?"))
    tag_errs = [f"round {r}: packet_tag mismatch {sorted(t)} (R9)" for r, t in tags.items() if len(t) > 1]
    failed |= bool(tag_errs)

    os.makedirs(a.out, exist_ok=True)
    rows = []
    for f, hdr, rec, scores, errs, warns in results:
        if errs:
            continue
        for opt in sorted({o for o, _ in scores}):
            t = total(scores, opt)
            row = {"round": hdr["round"], "model": hdr["model"], "option": opt,
                   "recommended": "yes" if opt == rec else "", "weighted_pct": "" if t is None else t,
                   "option_status": c_status if opt == "C" else "",
                   "source_file": f}
            for c in WEIGHTS:
                row[c] = scores.get((opt, c), "")
            rows.append(row)
    cols = ["round", "model", "option", "recommended", "weighted_pct", "option_status"] + list(WEIGHTS) + ["source_file"]
    with open(os.path.join(a.out, "EVAL-001-dashboard.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    L = ["# EVAL-001 check report", "", "Generated by scripts/eval_check.py. Do not hand-edit.", "",
         "| File | Model | Round | Result | Notes |", "|---|---|---|---|---|"]
    for f, hdr, rec, scores, errs, warns in results:
        res = "FAIL" if errs else ("WARN" if warns else "PASS")
        L.append(f"| {f} | {hdr.get('model','?')} | {hdr.get('round','?')} | {res} | {'; '.join(errs + warns) or ''} |")
    for e in tag_errs:
        L.append(f"\n**FAIL** {e}")
    L += ["", "## Weighted score by model and option (percent of max; failed files excluded)", "",
          "| Round | Model | Option | Recommended | Weighted % | Status |", "|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['round']} | {r['model']} | {r['option']} | {r['recommended']} | {r['weighted_pct']} | {r['option_status']} |")
    if c_status:
        L.append(f"\nOption C: {c_status}. Scored, but must not be selected (D1).")
    L += ["", "## Spread per criterion (max minus min rating across models, same option)", "",
          "| Round | Option | " + " | ".join(WEIGHTS) + " |", "|---|---|" + "---|" * len(WEIGHTS)]
    for rd in sorted({r["round"] for r in rows}):
        for opt in sorted({r["option"] for r in rows if r["round"] == rd}):
            sub = [r for r in rows if r["round"] == rd and r["option"] == opt]
            cells = []
            for c in WEIGHTS:
                v = [r[c] for r in sub if r[c] != ""]
                cells.append(f"{max(v) - min(v):g}" if len(v) > 1 else "n/a")
            L.append(f"| {rd} | {opt} | " + " | ".join(cells) + " |")
    L += ["", "Manual checks not done by script: R7 names, R2, R6 source quality, R10.", ""]
    with open(os.path.join(a.out, "EVAL-001-report.md"), "w") as fh:
        fh.write("\n".join(L))
    print("\n".join(L))
    print("\nOVERALL:", "FAIL" if failed else "PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

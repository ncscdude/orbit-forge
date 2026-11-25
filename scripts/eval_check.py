#!/usr/bin/env python3
"""eval_check.py: validate EVAL-001 reply files, run mechanical rule checks, rebuild dashboard.

Needs PyYAML. Run from the repo root:
    python3 scripts/eval_check.py                       # reads evals/round-N/replies/*.md (N = 1 to 3)
    python3 scripts/eval_check.py --evals samples/pass  # reads samples/pass/round-N/replies/*.md

Every other file, including results and round-0, is ignored.

Reply file format: a header block, then the required YAML schema.

    ---
    model: gemini
    round: 1
    packet_tag: EVAL-001-v2.1
    date: 2026-11-25
    ---
    ```yaml
    evaluation_id: "EVAL-001"
    evaluator:
      packet_version: "v2.1-2026-11-25"   # packet edition; packet_tag above is the git tag
    recommended_option: "B"             # A, B, C or no_selection
    option_b_basis: "One line."         # optional; needed to recommend B without FS-13 evidence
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
D1: the packet's FS-01 row is the only source for the PMO hosting answer. It counts as recorded when
the row is labeled `verified` and its last cell starts "Evidence: Yes," or "Evidence: No," with the
evidence after it. Until it is Yes, Option C is marked not selectable and recommending C is a FAIL.
Option B: recommending B is a FAIL unless FS-13 is recorded as Yes the same way, or option_b_basis gives a
one-line reason. With only a reason, the reply gets a REVIEW note for a human; "FS-13 evidence" is not a
reason while FS-13 has none.
A reply (an .md with a reply header) under evals/round-N/ but outside replies/ is a FAIL.
The script lists scores; it never selects an option.
Names (R7) cannot be detected by script: review by hand.
Exit code 0 = all files pass, 1 = at least one fail.
"""
import argparse, csv, glob, os, re, sys

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is missing. Install it, then rerun. No reply was checked.")

WEIGHTS = {"C1": 25, "C2": 20, "C3": 15, "C4": 15, "C5": 10, "C6": 10, "C7": 5}
RATING_MIN, RATING_MAX = 1, 5   # D3, decided
OPTIONS = {"A", "B", "C"}
RECOMMEND = OPTIONS | {"no_selection"}
PACKET_VERSION = "v2.1-2026-11-25"   # not the git tag (packet_tag in the header)
ENTRIES = len(OPTIONS) * len(WEIGHTS)
FIELDS = {"option", "criterion", "rating", "reason"}
STATUSES = {"verified", "assumption", "proposal", "open_decision", "unknown"}
PACKET_GLOB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "packet", "EVAL-001_*_Packet_v2.1_*.md")
PACKET_ROW = r"^\|[ \t]*%s[ \t]*\|[^|\n]*\|[ \t]*([^|\n]*?)[ \t]*\|[ \t]*([^|\n]*?)[ \t]*\|"
REVIEW_B = "REVIEW: human must confirm the no-custom-widget case"
CONFIDENCE = {"low", "medium", "high"}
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


def duplicate_keys(node, seen=None):
    """Repeated fields in a YAML node tree; safe_load would silently keep only the last."""
    seen = set() if seen is None else seen
    if node is None or id(node) in seen:
        return set()
    seen.add(id(node))
    out = set()
    if isinstance(node, yaml.MappingNode):
        keys = [k.value for k, _ in node.value if isinstance(k, yaml.ScalarNode)]
        out |= {k for k in keys if keys.count(k) > 1}
        for k, v in node.value:
            out |= duplicate_keys(k, seen) | duplicate_keys(v, seen)
    elif isinstance(node, yaml.SequenceNode):
        for v in node.value:
            out |= duplicate_keys(v, seen)
    return out


def load_reply(block, errs):
    try:
        data = yaml.safe_load(block)
        dups = duplicate_keys(yaml.compose(block, Loader=yaml.SafeLoader))
    except (yaml.YAMLError, ValueError, RecursionError) as e:
        mark = getattr(e, "problem_mark", None)
        where = f" at YAML line {mark.line + 1}" if mark else ""
        errs.append(f"not valid YAML{where}")
        return {}
    if not isinstance(data, dict):
        errs.append("reply is not a YAML mapping")
        return {}
    for k in sorted(dups):
        errs.append(f"duplicate field '{k}'")
    return data


def text_of(v):
    return v.strip() if isinstance(v, str) else ""


def maps(data, key, errs):
    v = data.get(key)
    if not isinstance(v, list):
        errs.append(f"{key} missing or not a list")
        return []
    if any(not isinstance(x, dict) for x in v):
        errs.append(f"{key} has an entry that is not a mapping")
    return [x if isinstance(x, dict) else {} for x in v]


def check_file(path, c_evidence, b_evidence):
    errs, warns = [], []
    with open(path, encoding="utf-8-sig") as fh:
        text = fh.read()
    hdr, body = parse_header(text)
    for k in ("model", "round", "packet_tag"):
        if not hdr.get(k):
            errs.append(f"header missing '{k}'")
    data = load_reply(yaml_block(body), errs)
    for label, pat in ID_PATTERNS.items():
        if pat.search(text):
            errs.append(f"{label} found (R7)")
    if NUMERIC_CONF.search(text):
        errs.append("numeric confidence value found (R1)")
    if not data:
        return hdr, "", {}, errs, warns
    if data.get("evaluation_id") != "EVAL-001":
        errs.append("evaluation_id is not EVAL-001")
    rec = text_of(data.get("recommended_option"))
    if rec not in RECOMMEND:
        errs.append(f"recommended_option '{rec}' not in A/B/C/no_selection")
    if rec == "C" and not c_evidence:
        errs.append("recommends C without PMO hosting evidence in the packet (D1)")
    if rec == "B" and not b_evidence:
        basis = text_of(data.get("option_b_basis"))
        if not basis or "\n" in basis:
            errs.append("recommends B without FS-13 evidence or a one-line option_b_basis")
        elif basis.rstrip(".").lower() == "fs-13 evidence":
            errs.append("option_b_basis cites FS-13 evidence, but the packet records none")
        else:
            warns.append(REVIEW_B)
    evaluator = data.get("evaluator")
    if not isinstance(evaluator, dict) or evaluator.get("packet_version") != PACKET_VERSION:
        errs.append(f"packet_version is not {PACKET_VERSION}")
    if text_of(data.get("confidence")) not in CONFIDENCE:
        errs.append("confidence must be low, medium or high (R1)")
    items = maps(data, "option_criterion_ratings", errs)
    if len(items) != ENTRIES:
        errs.append(f"option_criterion_ratings has {len(items)} entries, not {ENTRIES} (D3)")
    scores, seen = {}, set()
    for it in items:
        cid, opt = text_of(it.get("criterion")), text_of(it.get("option"))
        if cid not in WEIGHTS:
            errs.append(f"unknown criterion '{cid}'")
            continue
        if opt not in OPTIONS:
            errs.append(f"{cid}: option '{opt}' missing or not in A/B/C")
            continue
        if (opt, cid) in seen:
            errs.append(f"{opt}/{cid}: duplicate")
        seen.add((opt, cid))
        reason = text_of(it.get("reason"))
        if not reason or "\n" in reason:
            errs.append(f"{opt}/{cid}: one-line reason missing (D3)")
        extra = sorted(str(k) for k in set(it) - FIELDS)
        if extra:
            errs.append(f"{opt}/{cid}: extra field {','.join(extra)} (D3)")
        rating = it.get("rating")
        if isinstance(rating, bool) or not isinstance(rating, (int, float)):
            errs.append(f"{opt}/{cid}: rating missing or not a number (D3)")
            continue
        if not isinstance(rating, int):
            errs.append(f"{opt}/{cid}: rating {rating} is not a whole number (D3)")
            continue
        if not RATING_MIN <= rating <= RATING_MAX:
            errs.append(f"{opt}/{cid}: rating {rating} outside {RATING_MIN} to {RATING_MAX} (D3)")
            continue
        scores[(opt, cid)] = rating
    for n, c in enumerate(maps(data, "claim_register", errs), 1):
        label = text_of(c.get("label"))
        if label not in STATUSES:
            errs.append(f"claim {n}: label invalid (R6)")
        elif label == "verified" and not text_of(c.get("source")):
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


def packet_answer(pattern, row_id):
    """Yes or No from one packet row, else "". Fails closed: one packet, one row, verified, with evidence."""
    paths = glob.glob(pattern)
    found = []
    if len(paths) == 1:
        try:
            with open(paths[0], encoding="utf-8") as fh:
                found = re.findall(PACKET_ROW % row_id, fh.read(), re.M)
        except (OSError, UnicodeDecodeError):
            found = []
    if len(found) == 1 and found[0][0].strip("`") == "verified":
        m = re.match(r"Evidence:\s*(Yes|No)\s*,\s*\S", found[0][1])
        if m:
            return m.group(1)
    return ""


def option_c_status(pattern):
    """D1 gate, from the packet's FS-01 row only."""
    return {"Yes": "", "No": "not selectable: PMO hosting answer is no"}.get(
        packet_answer(pattern, "FS-01"), "conditional: awaiting PMO hosting")


def misplaced_replies(evals):
    """Files with a reply header under a round folder but not directly in replies/."""
    out = []
    for f in sorted(glob.glob(os.path.join(evals, "round-*", "**", "*.md"), recursive=True)):
        parts = os.path.relpath(f, evals).split(os.sep)
        if len(parts) == 3 and re.fullmatch(r"round-[1-3]", parts[0]) and parts[1] == "replies":
            continue
        with open(f, encoding="utf-8-sig", errors="replace") as fh:
            hdr, _ = parse_header(fh.read())
        if "model" in hdr or "packet_tag" in hdr:
            out.append(f)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--evals", default="evals")
    ap.add_argument("--out", default="dashboard")
    ap.add_argument("--packet", default=PACKET_GLOB)
    a = ap.parse_args()
    c_status = option_c_status(a.packet)
    b_evidence = packet_answer(a.packet, "FS-13") == "Yes"
    misplaced = misplaced_replies(a.evals)
    files = sorted(glob.glob(os.path.join(a.evals, "round-[1-3]", "replies", "*.md")))
    if not files and not misplaced:
        print(f"No reply files under {a.evals}/round-N/replies/")
        return 1
    results, failed = [], bool(misplaced)
    for f in files:
        hdr, rec, scores, errs, warns = check_file(f, not c_status, b_evidence)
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
        res = "FAIL" if errs else "PASS"
        L.append(f"| {f} | {hdr.get('model','?')} | {hdr.get('round','?')} | {res} | {'; '.join(errs + warns) or ''} |")
    for f in misplaced:
        L.append(f"| {f} | ? | ? | FAIL | reply is outside evals/round-N/replies/ |")
    for f, hdr, rec, scores, errs, warns in results:
        for w in warns:
            L.append(f"\n**{w}** ({hdr.get('model', '?')})")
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

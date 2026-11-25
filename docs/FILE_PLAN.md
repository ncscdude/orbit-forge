# FILE_PLAN.md: one filing pattern for the Neural Network and orbit-forge

Version 0.1 · 2026-11-24 · Draft

## Pattern
1. Land: a file arrives in an inbox.
2. Header: it gets a short header (what, who or which model, date, version).
3. Check: mechanical checks run (pass or fail).
4. File: it moves to its folder by rule. WARN waits for a human. FAIL is rejected.
5. Log: the move is recorded (what, from, to, when, by whom).
6. Learn: a human correction becomes a test (R8).

## Twin table
| Stage | Neural Network | orbit-forge |
|---|---|---|
| Inbox | 00_INBOX | evals/ (new reply file saved by hand) |
| Header | canon filename and register row | front matter: model, round, packet_tag, date |
| Check | canon tests (29 of 29 at v3.1) | scripts/eval_check.py |
| File by rule | category folders | evals/round-1, round-2, round-3 |
| Hold for human | sorting buffer | WARN row in dashboard/EVAL-001-report.md |
| Log | central shared log | dashboard/EVAL-001-report.md and git history |
| Learn | learn script, 90% gate | new test or sample under samples/ |

NN details are from notes, not re-read today. Unverified until checked.

## GitHub bridge
Personal side prepares and pushes. The AFNET side pulls. Nothing syncs by itself.

Crosses the bridge:
- docs/ (method, plans, guide), AGENTS.md, README.md
- Frozen packet and its tag
- Model replies (verbatim, data-free)
- Reports, dashboard CSV, research findings

Never crosses:
- Medical, VA, financial, legal or family content
- Real names, DoD IDs, grades, narrative text, PII or PHI
- Credentials, tokens, exports from live systems
- Anything from the Neural Network outside the method files above

Check before every push: run `python3 scripts/eval_check.py`, then search the staged files for names and IDs. Fix: remove the file or redact, then recheck.

## Flow
Personal side: draft, check, push. AFNET side: pull, read, add AFNET-only evidence (sanitized), push back through the approved path. Each side keeps one current copy. Old versions live in git tags.

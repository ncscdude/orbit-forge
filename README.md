# orbit-forge

ORBIT Forge holds the EVAL-001 evaluation, the shared method (docs/METHOD.md) and the deployment decision dashboard. Production specs are currently in orbit-helios (private) and will move here. Nothing here changes a spec or ADR.

## Layout
| Path | Holds |
|---|---|
| docs/METHOD.md | Shared rules R1 to R12, each with a check and a fix |
| AGENTS.md | Rules every model and agent follows in this repo |
| packet/ | EVAL-001 packet v2.1, MANIFEST.md (SHA-256 values), the Gemini handoff and the orbit-helios source export (frozen when tagged EVAL-001-v2.1) |
| evals/round-1 .. round-3 | replies/: one verbatim reply file per model per round. Only these are checked |
| dashboard/ | Generated output. Never hand-edit |
| scripts/eval_check.py | Validates reply files, runs mechanical checks, rebuilds dashboard |
| samples/ | Structural test files, no real data |
| docs/FILE_PLAN.md | One filing pattern for the NN and this repo, and what crosses the bridge |
| docs/MODEL_ROLES.md | Who does what |
| docs/STYLE_GUIDE.md | Dashboard look and feel from the demo |
| docs/guide/ | Training guide for product owners and engineers |
| status/STATUS.md | Phase, gates, decisions, risks, blockers |
| research/ | Monthly findings and the Palantir capability register |
| archive/ | Session archives |
| NEXT_SESSION.md | Where to pick up |

## Run the check
From the repo root, in any terminal with Python 3 and PyYAML:

    python3 scripts/eval_check.py

Reads evals/round-N/replies/, writes dashboard/EVAL-001-dashboard.csv and dashboard/EVAL-001-report.md.

## Flow
1. Human freezes and tags the packet (EVAL-001-v2.1).
2. Each model runs in a fresh chat with only the packet.
3. Human reviews each reply (docs/METHOD.md), then saves it as evals/round-N/replies/<model>_round-N_<tag>.md.
4. Run the check. Read the report.
5. Human decides and records it in orbit-helios as ADR-011.

## Self-test
    python3 scripts/eval_check.py --evals samples/pass --out ../eval-selftest    # expect PASS
    python3 scripts/eval_check.py --evals samples/fail --out ../eval-selftest    # expect FAIL (planted: rating 9, numeric confidence, wrong tag, duplicate reply, missing option, criterion, score or reason, score out of range, score not whole, extra field, duplicate rating, wrong packet_version, verified claim without a source, recommends C without PMO evidence, recommends B without FS-13 evidence or a basis, invalid YAML, repeated field, reply outside replies/)

`--out` keeps sample results out of dashboard/.

## Open items
- Next: Round 1, by the evaluators listed in REVIEW.md (evals/round-1/). PyYAML on AFNET is not yet confirmed. Packet v2.1 and the Gemini handoff are done (packet/).
- Reply header (model, round, packet_tag) is added by you above the YAML.

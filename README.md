# orbit-forge

Holds the EVAL-001 evaluation, the shared method (docs/METHOD.md), and the dashboard for the ORBIT Helios deployment decision. Production specs stay in orbit-helios. Nothing here changes a spec or ADR.

## Layout
| Path | Holds |
|---|---|
| docs/METHOD.md | Shared rules R1 to R12, each with a check and a fix |
| AGENTS.md | Rules every model and agent follows in this repo |
| packet/ | Frozen EVAL-001 packet (add after tagging EVAL-001-v1) |
| evals/round-1 .. round-3 | One verbatim reply file per model per round |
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
From the repo root, in any terminal with Python 3:

    python3 scripts/eval_check.py

Reads evals/, writes dashboard/EVAL-001-dashboard.csv and dashboard/EVAL-001-report.md.

## Flow
1. Human freezes and tags the packet (EVAL-001-v1).
2. Each model runs in a fresh chat with only the packet.
3. Human saves each reply as evals/round-N/<model>_round-N_<tag>.md.
4. Run the check. Read the report.
5. Human decides and records it in orbit-helios as ADR-011.

## Self-test
    python3 scripts/eval_check.py --evals samples/pass --out ../eval-selftest    # expect PASS
    python3 scripts/eval_check.py --evals samples --out ../eval-selftest         # expect FAIL (planted: rating 9, numeric confidence, wrong tag, duplicate reply, missing criterion)

`--out` keeps sample results out of dashboard/.

## Open items
- Rating scale: the packet schema says `rating: 0` with no scale. Script assumes 1 to 5. Confirm before Round 1.
- Schema gives one rating per criterion, not per option. Script accepts an optional `option:` field per item. Add it to the required-output schema or Round 1 cannot be compared by option.
- Reply header (model, round, packet_tag) is added by you above the YAML.

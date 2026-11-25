# STATUS.md: project view (PM)

As of 2026-11-25. Edit this file by hand for now; a script will generate the dashboard view from it later. Phase names are from notes (Frame, Understand, Discovery, Strategy, Backlog, Prototype, Ship, Justify, Defend, Decide). Unverified until the PM documents are read.

## Phase
Current: Discovery (EVAL-001 preparation). Production build: Phase A not started (STATE.md, orbit-helios, 24 Nov).

## Gates
| Gate | Status | Evidence |
|---|---|---|
| Packet v2 returned by ChatGPT | Closed | Added 2026-11-25; superseded by v2.1-2026-11-25 in packet/ |
| Gemini Evidence Handoff received | Closed | packet/gemini-handoff.yaml, with review notes in the packet, 2026-11-25 |
| STATE.md dated status line after 12 Nov | Closed | orbit-helios STATE.md, 2026-11-24 (commit ba93eeb, merged to main in a29d89d, PR #1) |
| Repo guard passes | Closed | guard: clean, run by hand 2026-11-24 (orbit-helios commit ba93eeb) |
| Packet frozen and tagged | Closed | Tag EVAL-001-v2.1, 2026-11-25. Replaces EVAL-001-v1 (312799a) for Round 1 |
| Round 1 complete (the evaluators listed in REVIEW.md) | Open | Next. Grok skipped for Round 1: not working on AFNET (Robert, 2026-11-25). Gemini reply restored with header; ChatGPT and claude-opus replies rejected, rerun on EVAL-001-v2.1 (evals/round-1/REVIEW.md) |
| PMO hosting answer (D1) | See packet FS-01 | Not blocking Round 1 (D7) |
| PMO custom Workshop widget authorization | See packet FS-13 | Not blocking Round 1 |

## Open decisions
| ID | Decision | Owner | Due |
|---|---|---|---|
| D6 | rollbackScoring is not in the 17 MVP Actions. Keep it out of Round 2, or extend the MVP scope by ADR? | Robert | Before Round 2 |

## Closed decisions
| ID | Decision | Outcome | Closed |
|---|---|---|---|
| D5 | Git name and email on commits | Repo owner name and email set; used on the initial commit | 2026-11-24 |
| D3 | Rating scale and per-option field in schema | Every reply rates every option with a whole number from 1 to 5 on each criterion, with a one-line reason. Decided by Robert | 2026-11-24 |
| D1 | C7 weight vs hard no-go for Option C | Conditional gate. C7 keeps its 5% weight. Option C is scored in Round 1 but cannot be the selected option until the PMO hosting answer is recorded. Decided by Robert | 2026-11-24 |
| D2 | One document type list (canonicalizer spec vs ADR-010) | Primary: SOI, ROPs, SURF, ARMS, PSDM (ADR-010 board types). Generic fallbacks: meeting, agenda, minutes, sop, checklist, report. Catch-all: UNKNOWN. Spec and ADR-010 edits done 2026-11-24: orbit-helios `spec/data-model.yaml` and ADR-010 (commit d029ded, merged to main in a29d89d, PR #1). Decided by Robert | 2026-11-24 |
| D4 | ADR-009 approval | Approved by Maj Ruiz for EVAL-001. Recorded by Robert, 2026-11-24 | 2026-11-24 |
| D7 | Is the PMO hosting answer needed for Round 1? | No. Not blocking Round 1. The D1 gate on selecting Option C stays. Decided by Robert | 2026-11-24 |
| D8 | POC requester | Maj Ruiz. Recorded by Robert | 2026-11-24 |

## Risks
| ID | Risk | Mitigation |
|---|---|---|
| K1 | PMO says a custom app cannot be hosted | Option A or B; C7 no-go |
| K2 | Builder friction (Gemini step 6 created extra pipelines) | One-step build aid; log as BF-001 |
| K3 | GitHub Actions may be blocked on AFNET | Script runs by hand. Needs PyYAML; not yet confirmed on AFNET. If missing, run it on the personal side after the reply review |
| K4 | Doc claims about Palantir do not match the tenant | R12 marks tenant items unverified |

## Blockers
- No longer a blocker 2026-11-25: Gemini step-6 pipeline list. BF-001 is superseded and is not evaluation evidence (packet status line).
- PMO answers outstanding: hosting (not blocking Round 1, D7), custom Workshop widgets (FS-13), file storage, models for PII, ATO inheritance.
- Done 2026-11-24, no longer a blocker: spec and ADR-010 updated to the D2 document type list in orbit-helios `spec/data-model.yaml` and ADR-010 (commit d029ded, merged to main in a29d89d, PR #1).

# NEXT_SESSION.md: pick up here

Written 2026-11-25.

## Do first
1. Confirm the evaluators listed in REVIEW.md (evals/round-1/) are each available, and that PyYAML is installed on AFNET.
2. Round 1 by the evaluators listed in REVIEW.md, each in a fresh chat, frozen packet v2.1 (tag EVAL-001-v2.1) only. Review each reply (docs/METHOD.md), then save it in evals/round-1/replies/. Run `python3 scripts/eval_check.py` (needs PyYAML).

## Then
3. Decide D6 before Round 2 (rollbackScoring is outside the 17-Action MVP: keep it out, or extend scope by ADR).
4. Update the Gemini project skill to the D2 document types (CONF-1). CONF-3 stays open for Round 3.

## Done
- Git identity set, private repo orbit-forge created, initial commit (f9bee7f) pushed.
- eval_check.py accepts open_decision, and fails duplicate replies.
- D3 decided and enforced: every option, every criterion, whole number 1 to 5, one-line reason.
- D1 decided: C7 stays at 5%; Option C is scored but not selectable until the PMO hosting answer is recorded in the packet (FS-01).
- D2 decided: Primary: SOI, ROPs, SURF, ARMS, PSDM (ADR-010 board types). Generic fallbacks: meeting, agenda, minutes, sop, checklist, report. Catch-all: UNKNOWN.
- D2 spec and ADR-010 edits done 2026-11-24: orbit-helios `spec/data-model.yaml` and ADR-010 (commit d029ded, merged to main in a29d89d, PR #1).
- STATE.md dated line added in orbit-helios and guard run clean, 2026-11-24 (commit ba93eeb, merged to main in a29d89d, PR #1).
- Packet v2.1 (v2.1-2026-11-25), MANIFEST.md, the source export and the Gemini handoff are in packet/, 2026-11-25. eval_check.py matches packet v2.1.
- Privacy check passed, main pushed and tag EVAL-001-v1 pushed on 312799a, 2026-11-25. Round 1 uses tag EVAL-001-v2.1.
- D4: ADR-009 approved by Maj Ruiz for EVAL-001.
- D7 decided: PMO hosting answer not needed for Round 1; the D1 gate stays.
- D8: Maj Ruiz is the POC requester.

## Open items
See status/STATUS.md. Research queue: peer-reviewed agent-design publications (R11). BF-001 is superseded and is not evaluation evidence.

## Not done
- Push only when the owner approves. Run `git status -sb` to see unpushed commits.
- AI 101 and PM documents not read; phase and layer names are from notes.
- Auditor agent not defined.
- Tenant availability of every Palantir feature is unverified.

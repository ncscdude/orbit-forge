# 6. The method

Full rules with checks and fixes: [docs/METHOD.md](../METHOD.md). Plain-language version:

| Rule | In one line | Example here |
|---|---|---|
| R1 | Gates use fields, not model confidence | File gate PASS/WARN/FAIL from keywords and dates |
| R2 | Propose, then a human executes | A model suggests a filename; a person renames |
| R3 | Audit every change | Each DecisionEvent has actor, time, before, after |
| R4 | One slice, one failure mode | Build the file gate before the dashboard |
| R5 | Do-not-build list first | No icon libraries, no web fonts, no unrequested screens |
| R6 | Label every fact | verified (with source), assumption, proposal, open_decision, unknown |
| R7 | Test with IDs and numbers only | BR-1, 7.5 |
| R8 | Corrections become tests | Fix a miss, add a test row |
| R9 | Independent rounds | Fresh chat, frozen packet |
| R10 | One source of truth | Same tagged files for every model |
| R11 | Monthly research scan | research/findings/YYYY-MM.md |
| R12 | Check Palantir first | research/palantir-capability-register.md |

## What a reply must contain (D3)
Every reply rates every option (A, B, C) with a whole number from 1 to 5 on each criterion (C1 to C7), with a one-line reason. The check script gives FAIL for a missing option, a missing criterion score, a score outside 1 to 5, a score that is not a whole number, or a missing reason.

## Option C gate (D1)
C7 keeps its 5% weight. Option C is scored in Round 1 but cannot be the selected option until the PMO hosting answer is recorded in the packet (FS-01). Until then the dashboard marks it "conditional: awaiting PMO hosting".

## Option B gate (packet v2.1)
Option B is rated in Round 1. It can't be selected until the PMO authorizes custom Workshop widgets with evidence, unless the evaluator shows B meets the EVAL-001 boundary without custom widgets. Recommending B needs FS-13 evidence or `option_b_basis`; a basis alone is flagged for human review.

## The five-step loop for any task
1. Say the goal and the stop condition.
2. Do one step.
3. Run its check (pass or fail).
4. If fail, use the fix path; do not continue.
5. Record the result in the repo.

## Why Gemini step 6 went wrong (hypothesis, not confirmed)
Step 6 bundled six actions. R4 says split it. Log what actually happened as BF-001 after Gemini's handoff.

## Source of the method
Taken from the File Canonicalizer HARDENED_BUILD_SPEC.md (EARS requirements, ADRs, slice plan, do-not-build list, self-verification checklist) and ORBIT ADRs 005, 006, 007 and 010. The AI 101 five-layer protocol and the PM ten-phase method are known from notes only: unverified until the documents are read.

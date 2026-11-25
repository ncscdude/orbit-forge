# 3. How the pieces connect

## Data path (planned; every Envision step unverified)
```mermaid
flowchart TB
  subgraph Sources[Source systems, read-only]
    M[MilPDS] --- A[AFVEC / DCPDS]
    X[ARMS, MyVector, DAFLR]
  end
  Sources --> C[Connect and pipelines<br/>Envision]
  C --> O[Ontology<br/>objects, links, Actions, functions]
  O --> W[Workshop screens<br/>Options A and B]
  O --> R[React app via OSDK<br/>Options B widgets and C]
  O --> G[Advisory agents<br/>summaries, fit, no authority]
  O --> L[DecisionEvents plus platform Action log]
```

## A score, end to end (spec)
```mermaid
sequenceDiagram
  participant P as Panelist
  participant UI as Screen
  participant A as submitScore Action
  participant O as Ontology
  participant L as DecisionEvent
  P->>UI: enters score
  UI->>A: request
  A->>O: check seat, board status, permissions
  O-->>A: allowed
  A->>O: write Score (revision)
  A->>L: create DecisionEvent (no score value in text)
  O-->>UI: panelist sees own score only
```

## Rollback (ADR-006)
Note: rollbackScoring is in the full spec (INTENT-003) but is not one of the 17 MVP Actions in spec/mvp-scope.yaml. Treat it as next increment unless the MVP scope changes.

rollbackScoring needs the BMO Lead and the board President. It voids named scores by writing new revisions. It never deletes. It reopens scoring.

## File gate (ADR-010)
File arrives, gets renamed to the canonical standard, typed and checked: PASS, WARN or FAIL. FAIL is rejected. WARN waits in the sorting buffer (00SRT). A file after lock is always WARN and only the BMO Lead can accept it, with a reason. Certification is blocked while a WARN file is uncommitted.

## Build and decision loop (orbit-forge)
```mermaid
flowchart LR
  H[Gemini evidence handoff] --> P[Frozen packet<br/>tag EVAL-001-v2.1]
  P --> R1[Round 1<br/>the evaluators listed in REVIEW.md, fresh chats]
  R1 --> CK[eval_check.py]
  CK --> DB[Dashboard and report]
  DB --> R2[Round 2 workflow tests]
  R2 --> R3[Round 3 challenge]
  R3 --> D[Human decision<br/>ADR-011]
```

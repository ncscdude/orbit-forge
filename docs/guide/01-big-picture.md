# 1. Big picture

## What ORBIT is
A board management tool for the USSF board lifecycle: build a board, set who is eligible, seat panelists, score records, review disagreements, lock, certify the Order of Merit. Every consequential change is a governed Action and is logged.

## The repos
| Repo | Role | Data |
|---|---|---|
| orbit-envision-demo (branch mvp-scope) | The demo. Shows look, feel and interactions. Reference only. | Fictional |
| orbit-prototype-archive | Older prototypes. Reference only. | Fictional |
| orbit-helios | Production spec: data model, permissions, security rules, Actions, ADRs, Envision mapping | None (specs) |
| orbit-forge | Evaluation, shared method, dashboard, this guide | None (no personnel data) |

```mermaid
flowchart LR
  D[Demo<br/>fictional data<br/>shows the experience] --> S[orbit-helios specs<br/>what ORBIT must do]
  S --> E[Envision build<br/>real connected data]
  F[orbit-forge<br/>evaluation and method] -. decides how to build .-> E
  F -. reads .-> S
```

## Why the evaluation exists
Three ways to build the MVP (one board, five roles, eight pages, seventeen Actions):

| Option | Plain description |
|---|---|
| A. Workshop-first | Build mostly with Palantir's low-code app builder |
| B. Hybrid | Workshop for standard screens, custom widgets only where needed, agents advisory |
| C. Custom React | Build ORBIT's own app that talks to the platform through the SDK |

The evaluators listed in REVIEW.md score the options against a locked rubric. A human decides and records it as ADR-011.

## Rules that never bend (spec)
- Real connected data only in production
- Health data never enters ORBIT
- The platform enforces security, not hidden screens
- Agents advise; humans decide

## Boundary to remember
The MVP is 17 Actions (spec/mvp-scope.yaml). Rollback, matching, the career planner and more screens are the next increment.

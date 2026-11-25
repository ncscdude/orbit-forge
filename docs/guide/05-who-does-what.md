# 5. Who does what

## Agents and tools
| Actor | Job | Authority |
|---|---|---|
| Gemini project agent | Tenant evidence handoff (sanitized) | Evidence only |
| Gemini, ChatGPT, Grok (evaluators) | Score Options A, B, C from the frozen packet in fresh chats | Advisory |
| ChatGPT | Packet structure, schema, change logs | Advisory |
| Claude | Spec and ADR consistency, repo files, check script | Advisory |
| eval_check.py | Mechanical checks (R1, R6, R7 IDs, R9), dashboard rebuild | None; reports only |
| Auditor agent (later) | Checks rules were followed, no drift | Never picks a winner |

## People
| Person | Decision |
|---|---|
| Robert (ORBIT Gov Lead) | Freeze, tag, final option, ADR-011 |
| Maj Ruiz (POC requester) | ADR-009: approved for EVAL-001, 2026-11-24 |
| Envision PMO | Hosting, storage, models for PII, ATO inheritance |
| Security and data owners | Health screening, access |

## Inside ORBIT (spec/actions.yaml, who may run each Action)
| Role | Runs (examples) |
|---|---|
| Admin | seatMember, vacateSeat, resyncSeatedUserIds. Never decides board outcomes. |
| BMO Lead | createBoard, setRosterRule, generateBoardRecords, resolveRosterReview, lockPopulation, acceptFile, certifyOrderOfMerit (with the President or alone, per spec groups), adjudicateOutlier |
| Board President | setAiVisibility, callRevote, pin and close threads, submitScore, adjudicateOutlier, certifyOrderOfMerit |
| Panelist | submitScore, reviseScore, flagRecord, postChatMessage, approveAiSummary |
| Board Recorder | receiveFile, routeFile, updates to milestones, risks and AAR. Sees the full ledger (ADR-005). |

The spec lists groups per Action. Where several groups are listed, any one of them may run it, except rollbackScoring, which needs both the BMO Lead and the President (ADR-006). Confirm single versus joint approval for certifyOrderOfMerit in spec/actions.yaml before quoting it to engineers.

## Rule of thumb
Models produce evidence. Scripts check it. A human decides. The decision becomes a record.

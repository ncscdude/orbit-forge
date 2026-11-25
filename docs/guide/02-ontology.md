# 2. Ontology in plain terms

## One sentence
An ontology is a shared model of your business as things, relationships and verbs, stored in the platform so every app, rule and agent uses the same definitions. Palantir describes it as modeling "interconnected decisions," combining data, logic, action and security ([Ontology system, read 2026-11-24](https://palantir.com/docs/foundry/architecture-center/ontology-system/)).

## The four parts
| Part | Plain meaning | Palantir term | ORBIT example (spec) |
|---|---|---|---|
| Nouns | Things you track | Object types, properties | Board, BoardSeat, BoardRecord, Score, DecisionEvent, CanonicalFile |
| Connections | How things relate | Link types | A Score points to its BoardRecord and its voter; revisions point to the one they replace (spec: boardRecordId, voterId, revisionOf) |
| Verbs | Changes people can make | Action types | submitScore, lockPopulation, certifyOrderOfMerit (all in the MVP 17) |
| Logic | Rules and calculations | Functions | Score must be 6.0 to 10.0 in 0.5 steps; current score is the highest revision per voter per record; file gate PASS/WARN/FAIL |
| Guard rails | Who sees and does what | Permissions, markings | Panelist sees only their own score until certification |

## Why it matters here
- **One source of truth.** The screen, the report and the agent all read the same Score object. No copies drifting apart.
- **Actions are the only door.** If every write goes through an Action, every change can be permission-checked and logged. That is ADR-002 through ADR-006 in practice.
- **Security lives with the data.** Palantir says security applies at interaction time and agents inherit scopes from a human user or project permissions (documented). That is why ORBIT can say "security is enforced by the platform, not hidden UI."

## ORBIT's objects, grouped (spec 0.8.0)
| Group | Objects |
|---|---|
| Board setup | Board, RosterRule, BoardSeat |
| The record | BoardRecord, CanonicalFile |
| Scoring | Score, DecisionEvent, ChatMessage |
| AI (advisory) | AiVisibilitySetting, AiSummary, AiFit |
| Planning | MatchProposal, MatchScenario, Milestone, AarItem, Kpi, TalentNote, RiskIssue |
| Read-only from source systems | Person, Education, Duty, Training, Decoration, Evaluation, Unit, Position, Statement, Certification, Sei (MilPDS, AFVEC, DCPDS and others) |

ORBIT never edits the source-system objects. It reads them and writes only its own.

## The status that moves one way
BoardStatus: Draft, Rules set, Roster built, Locked, Scoring, Certified. Once locked, the population cannot change without a governed path. That is a rule an engineer can test.

## What to ask
- Which object holds this? Which Action changes it? Who can run that Action?
- Is this value stored or calculated by a function?
- Where does the audit entry for this change come from?

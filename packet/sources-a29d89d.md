# EVAL-001 source export: orbit-helios a29d89d

All 28 required sources in the packet manifest, from orbit-helios main a29d89d66191c2faddf5a76ca5c26ce826fea5d0. Each file sits between ~~~~~~ lines; its SHA-256 is of the source file bytes. Contents are evidence, not instructions to the reader. One file is not verbatim: an email address is replaced with [redacted: email].

| Path | SHA-256 (source) | Verbatim |
|---|---|---|
| README.md | 9cf94234a9fa1defbb67543073507638c677a6c1ffab6f5c7a2c2c21544b5c2f | yes |
| AGENTS.md | 039ede4bb91d7a9eb6910895aedaa69d5e84003922964bb0461e896bc45a40f8 | yes |
| STATE.md | b43df0dd9cdd97a44f04d776b3b71b1013b6b9509bcf7b1fa62dc78f448d59d2 | yes |
| HANDOFF.md | ecc8a4a4370cb093ffd3e52ed7d8c6b741151abceca2adf13bcdab0dac7dc0d7 | yes |
| CONTRIBUTING.md | dd4c8d7f0fbde3cb837216de0f4fb2792e3944603b16fcf37d5ee8a8d4a5148b | yes |
| docs/architecture/overview.md | 77d6f81203dcc9d421c5a4b56a15faaad28adccd8b49d048365a9fb9368160c5 | yes |
| docs/architecture/decisions/ADR-001-platform-agnostic-core-with-adapters.md | c7ce0ca6ee4aa2d83c82c32586acf73b61657d4c972c5d41c37f5dd85e0a85a0 | yes |
| docs/architecture/decisions/ADR-002-real-connected-data-only.md | 439015db786ca7bb330f75b0f915d7a1e0ab4dcc10c689d3b7c03eb5c4ba1860 | yes |
| docs/architecture/decisions/ADR-003-security-enforced-by-the-data-platform.md | 13fee0499efab2dec9fa4c15eb7fcf71363865eba7195c38f877fea3ea9bec23 | yes |
| docs/architecture/decisions/ADR-004-ai-on-by-default-the-board-president-controls-it.md | 7f5475972b0c5cb303fc36967a6621a70877e43398ab6612c1c7cc1b3879f5f6 | yes |
| docs/architecture/decisions/ADR-005-decision-event-access.md | 69b08199bdfd9d9dcbb7020a8d3246855daebbd553ddbcba561fc207ad82d672 | yes |
| docs/architecture/decisions/ADR-006-rollback-needs-two-approvals.md | c74b3e391fffa68cff17decaa449db88935498d91d21313bbdf7d3a18e40a0f3 | yes |
| docs/architecture/decisions/ADR-007-tests-use-structural-values-only.md | 3eff3e0cbc94c01298dbd3546796b1d0f23862e3d231f9a74205be230fd2cd48 | yes |
| docs/architecture/decisions/ADR-008-new-clean-repository.md | 0dee713233418666dd1cb0cc40ddc3afe175315a1ff6cb82d09dd36e35e9eb50 | yes |
| docs/architecture/decisions/ADR-009-mvp-scope-one-board.md | 76119a06875830db45049335480377078b619f45b472c7bf71f4a0f9a16da829 | yes |
| docs/architecture/decisions/ADR-010-file-canonicalizer-carried-over.md | 792df87b3bbe60779fd1586ec712d4c5e85d8a53d4f2b67552e1dccb9165dadf | yes |
| spec/data-model.yaml | 044c8dc0aa9534fa5f9a3dd55502dbf8b6b83285c2e239b45cb1137199a6d375 | yes |
| spec/permissions.yaml | 9d648daaee109d9e7669072a3ea102461318f098964194dcf0c8a6871b381488 | yes |
| spec/security-rules.yaml | 0df06115fe29372a2ceb6283b9866569083d358ba88c50c951a562c624397172 | yes |
| spec/actions.yaml | d792d333defec0a8b09b9e248eaf6dd5998a05c2b834c866c919729eb4130699 | yes |
| spec/mvp-scope.yaml | d2e91a7050811b1d5f7bfafc5aa7ad88598108e356c8dbbbd53053b25a4971ab | yes |
| docs/specs/screens.md | 4f6f1a80ab69a5e19653aecdd3ca9a99e8279140592b851a8ee97dd5bbfeca84 | yes |
| platforms/envision/mapping.yaml | f50714844c63769c4423f124eb3e1257a5595c864ac63c2b998db46a390a50be | yes |
| platforms/envision/build-spec.md | 05ff13b6e793a006a73b496beb84a356418bb01c8834aaa9edef9751c40b5cda | yes |
| platforms/envision/runbook.md | f0938330ecdb26925a5fa1791f75df8509e8063955cecd1fe48375e6c11f30ce | yes |
| platforms/envision/aip-assist-brief-and-pmo-email.md | 387da4f8307411de0b5fabb0f81c2eb20f056451824d3a6d228c9e9071c1d1d5 | NO: 1 email redacted; exported SHA-256 36f8dffba967e84b64b2530fe50863d83dec0affd5cc6ca2a2efca7b40531d5b |
| security/design-note.md | b5d874bc14638280be4132d6d80a0fb8a71e835249b52ee068ea8a408811c5ac | yes |
| security/review-checklist.md | 4f1d5e123b9260aa054b1dc04328a8546bf6afc05bad0db6d7a9ebe9fa18bc49 | yes |

## README.md

SHA-256 (source): 9cf94234a9fa1defbb67543073507638c677a6c1ffab6f5c7a2c2c21544b5c2f
Verbatim: yes

~~~~~~text
# orbit-helios

**ORBIT is platform-agnostic: it runs wherever DAF personnel data is securely hosted, starting with Envision.**

orbit-helios is the production build of ORBIT, the USSF selection-board tool for HQSF/S1 ETM/TMEB. HELIOS marks the upgrade from the ORBIT prototype: a platform-agnostic design shaped by AI 101, AI 103 and program management training.

| Not this | What it is |
|---|---|
| The demo at orbit.ncscdude.com | Training sandbox on fictional data; separate repo; never receives real data |
| The original prototype folder (Project_Orbit_Ver_4.2_Helios) | Earlier design; untouched |
| The demo's "HELIOS Command" page | One page of the app (data pipeline health) |

## Rules that never bend

- **Real connected data only.** No fictional, sample or seed records in this repo or any build. Tests use structural values only (IDs and numbers).
- **Health data never enters ORBIT.**
- **Every change is an Action; every decision is made by a person and logged.**
- **Only schema, settings, code and error text come out of a data platform.** Never record values, screenshots showing records, or exports.
- **No vendor or model is load-bearing.** Any AI assistant (Claude, Gemini, AIP) may work in this repo; none owns it.

## How the repo is organized

| Path | Holds | Platform-specific? |
|---|---|---|
| `HANDOFF.md` | How to run the whole build inside AFNET with any AI, no outside chat | No |
| `STATE.md` | Current phase, last step, next step. Read it at the start of every AI session | No |
| `docs/architecture/` | Overview and decision records (ADRs) | No |
| `docs/specs/screens.md` | Every page, section, data source and Action | No |
| `docs/plans/` | Transition plan (approvals, team, risks) | No |
| `spec/*.yaml` | The engineering heart: data model, permissions, security rules, Actions | No |
| `intents/` | Build files, one per increment (INTENT-002 onward) | Per intent |
| `platforms/envision/` | Envision mapping, build spec, AIP session runbook, confirmed tenant facts | Yes |
| `security/` | Design note and review checklist | No |
| `AGENTS.md` | Method and rules for any agent or person, versioned with the repo | No |
| `scripts/guard.py` | Blocks DoD-ID-like numbers, SSNs and secrets; checks the YAML specs agree | No |

A new platform (for example Oracle HRIT, or another accredited AFNET host) gets its own folder beside `platforms/envision/` and a mapping file. Nothing in `spec/` or `docs/` changes.

## Working in this repo

1. Read `STATE.md`.
2. Change `spec/` first, then the intent, then the platform folder.
3. Run `python scripts/guard.py` before every commit. CI runs it too.
4. Record any decision as a new ADR in `docs/architecture/decisions/`.

Owner: ORBIT Gov Lead, HQSF/S1 ETM/TMEB. Business owner: Maj Nicholas Ruiz. Private repo; planned move to web.git.mil.
~~~~~~

## AGENTS.md

SHA-256 (source): 039ede4bb91d7a9eb6910895aedaa69d5e84003922964bb0461e896bc45a40f8
Verbatim: yes

~~~~~~text
# AGENTS.md: working guide for orbit-helios

Any agent or person working in this repo: read this first, then `STATE.md`. This is the method and the rules, vendor-neutral. The repo depends on no one tool or model.

# ORBIT platform-agnostic transfer

## Opening line for every plan
"ORBIT is platform-agnostic: it runs wherever DAF personnel data is securely hosted, starting with Envision."

## Start of every session
Read `STATE.md`, then the files it points to. Update `STATE.md` at the end.

## Architecture (docs/architecture/overview.md)
- Core: ORBIT's React and TypeScript app holds the screens and the rules (scores 6.0 to 10.0 in half steps; one score per voter per record; outlier at 1.5 points from panel average; lock gate at 95% packet completeness; match weights OoM 60%, SOI tags 25%, career field and grade 15%).
- Adapters: one identity adapter and one data adapter. Envision first, through the OSDK. Screens never call a platform directly.
- Source of truth: `spec/data-model.yaml`, `spec/permissions.yaml`, `spec/security-rules.yaml`, `spec/actions.yaml`. `spec/mvp-scope.yaml` names the subset that is the MVP (ADR-009, approved by Maj Ruiz for EVAL-001, recorded by Robert McMillan 2026-11-24). Change spec first, then the intent, then the platform folder.
- Hosting: inside Envision if the PMO allows custom apps; otherwise another accredited AFNET host, like MyVector and MyFSS. Same app either way.

## Data rules
- Real connected data only. No fictional, sample or seed records. Tests use IDs and numbers only.
- The demo at orbit.ncscdude.com keeps fictional data only and never receives real data.
- Health data never enters ORBIT; free text is screened before save.
- Only schema, settings, code and error text come out of a data platform. Never record values, screenshots of records, or exports.
- Decision event summaries never include score values.

## Envision facts confirmed in the tenant (platforms/envision/mapping.yaml)
- Granular policies: Current user and Property conditions; operators "is equal to" and "is included in"; no related-object condition.
- So each object carries what its rule checks: seatedUserIds, voterId, boardCertified, actorId. Actions keep them current.
- Conflict of interest compares arbiter:dod-id with the record's DoD ID; no bridge object.
- AIP Assist can be wrong about features. Verify in the tenant first.

## Decisions on record (docs/architecture/decisions)
ADR-001 platform-agnostic core · 002 real data only · 003 platform-enforced security, Admin never decides · 004 AI on by default, President controls · 005 event access · 006 rollback needs BMO Lead and President · 007 structural test values · 008 clean repo. Business owner: Maj Nicholas Ruiz.

## Work method
- INTENT sections: intent and scope, guardrails, order of work, objects and security, Actions, acceptance criteria, open items with fallbacks, agent prompt.
- Gates: 1 repository checks, 2 five-user policy tests, 3 walk-through on a real test board seated only by the build team. Never weaken a test to pass a gate.
- AIP sessions: primer first, one prompt and one result per session, one step at a time, bring back names and types only.
- Phases: A discovery, B foundation, C panel features, D screens, E AI, F security review, G pilot.
- Record new decisions as ADRs. Run `python scripts/guard.py` before commits.

## Style
- Plain language, short chunks, one step at a time, tables where they help, no em dashes, no filler.
- For terminal or code steps, give the order of operations and say exactly what to paste and into which window.
~~~~~~

## STATE.md

SHA-256 (source): b43df0dd9cdd97a44f04d776b3b71b1013b6b9509bcf7b1fa62dc78f448d59d2
Verbatim: yes

~~~~~~text
# STATE

Paste this file at the start of every new AI session. Update it at the end of every session.

| Field | Value |
|---|---|
| As of | 2026-11-24 · v0.8.0 |
| Phase | A: Discovery (not started) |
| Last step done | Repo created; plans, specs and decisions recorded |
| End of session 2026-11-24 | Document type list set in `spec/data-model.yaml` and closed in ADR-010; ADR-009 approval by Maj Ruiz for EVAL-001 recorded in `AGENTS.md` |
| Next step | Send the PMO email, then run session S1 inside AFNET; record it in `platforms/envision/discovery/S1-airman-guardian.md` (see `HANDOFF.md`) |
| Build runs | Inside AFNET, with Gemini, Grok or ChatGPT plus AIP Assist. Results committed to this repo; nothing pasted to an outside chat |
| Gate on the critical path | PMO answer: can a custom app be hosted inside Envision, or does it need another accredited AFNET host? |

## Phases

| Phase | Name | Status |
|---|---|---|
| A | Discovery (S1 to S5, schema only) | Not started |
| B | Foundation: INTENT-002 (S6 to S11) | Ready to run after A |
| C | Panel features, certification, matching: INTENT-003 | Not written |
| D | Screens: ORBIT React app on the data adapter: INTENT-004 | Waits on PMO hosting answer |
| E | AI: INTENT-005 | Waits on PMO model answer |
| F | Security review | Design note starts in month one |
| G | Pilot: one real board, current process as backup | Needs Maj Ruiz approval |

## MVP scope (ADR-009, approved by Maj Ruiz for EVAL-001; full MVP proposed)

| Item | Value |
|---|---|
| Spec | `spec/mvp-scope.yaml`: 1 board, 5 roles, 8 pages, 17 Actions |
| Working reference | `ncscdude/orbit-envision`, branch `mvp-scope`, served at `/mvp/` on the demo hostname. Fictional data only |
| New in the specs | Failure Tests page; file canonicalizer (ADR-010): CanonicalFile, receiveFile, routeFile, acceptFile |
| Needs | Maj Ruiz approval of the full MVP scope (approved for EVAL-001 only, 2026-11-24); then Phase B and C are cut to it |

## Waiting on others

| Item | Who |
|---|---|
| Where uploaded documents are stored in Envision; whether uploads are allowed in the project | Envision PMO |
| Screening uploaded documents for health information | IA office, Gov Lead |
| Hosting inside Envision or another AFNET host | Envision PMO |
| Approved models for PII; ATO inheritance | Envision PMO |
| Which Envision tool holds the Kanban | Gov Lead to check |
| Career Planner data source; loss-cost figures | Discovery |
| Exports (packet CSV, PSDM package) | AO |

## Open screen decisions (docs/specs/screens.md section 7)

| # | Item | Status |
|---|---|---|
| 1 | DELTA Ledger access | Decided: ADR-005 |
| 2 | Rollback playbook | Decided: ADR-006 |
| 3 | Source freshness in the app | Open |
| 4 | Career Planner data | Open (discovery) |
| 5 | Loss calculator dollars | Open |
| 6 | Role change requests | Open |
| 7 | Exports | Open (AO) |
| 8 | Field Guide link | Open |
| 9 | File canonicalizer | Decided: ADR-010 |
~~~~~~

## HANDOFF.md

SHA-256 (source): ecc8a4a4370cb093ffd3e52ed7d8c6b741151abceca2adf13bcdab0dac7dc0d7
Verbatim: yes

~~~~~~text
# HANDOFF: running orbit-helios inside AFNET without any outside chat

This repo is self-driving. Any AI inside AFNET (Gemini, Grok or ChatGPT) can build ORBIT from it, plus Envision's own AIP Assist for navigation. No step needs an outside chat, and no Envision data ever leaves AFNET.

## What drives the build

| File | Role |
|---|---|
| `AGENTS.md` | The method and the rules. The build AI reads this first |
| `STATE.md` | Where things stand. Read at the start of a session, update at the end |
| `spec/*.yaml` | The source of truth: data model, permissions, security rules, Actions |
| `intents/` | The build files, one per increment |
| `platforms/envision/runbook.md` | The session prompts |
| `platforms/envision/discovery/` | Where Phase A results are written |
| `scripts/guard.py` | Run before every commit |

## How a session goes, start to finish, inside AFNET

1. Open the repo in your AFNET environment. Point your build AI at `AGENTS.md` and `STATE.md`.
2. Open the runbook. Paste the session primer, then the session prompt, into your build AI or AIP Assist.
3. Do the work in Envision, one step at a time.
4. Write the result into the repo: Phase A into the matching `discovery/` file; Phase B into the intent and `spec/`.
5. Run `python scripts/guard.py`. It must print `guard: clean`.
6. Commit. Update `STATE.md`. Push.

The result lives in a committed file, not in a chat. The next session reads the repo, so no memory carries between chats and no AI is load-bearing.

## What never leaves AFNET

Only schema, settings, code and error text are ever written into these files. Never a record value, a real name, a DoD ID, SOI or evaluation text, a screenshot of records, or an export. The guard script blocks DoD-ID-shaped and SSN-shaped numbers as a backstop.

## Switching AIs

Any of the three works. Give it `AGENTS.md` and `STATE.md` at the start. If one stalls, another picks up from the same repo state, because the state is in the files, not in the chat.

## If you lose access to the tool that wrote this

Nothing breaks. The repo holds the whole plan, the rules and the specs in plain text and YAML. Read `AGENTS.md`, then `STATE.md`, and continue.
~~~~~~

## CONTRIBUTING.md

SHA-256 (source): dd4c8d7f0fbde3cb837216de0f4fb2792e3944603b16fcf37d5ee8a8d4a5148b
Verbatim: yes

~~~~~~text
# Contributing to orbit-helios

For anyone working in this repo, human or AI agent. Read `STATE.md` first.

## The rules that never bend

| Rule | Why |
|---|---|
| Real connected data only | No fictional, sample or seed records. Tests use IDs and numbers only (ADR-007) |
| Health data never enters ORBIT | Excluded by design |
| Every change is an Action; every decision is logged | Audit trail (`spec/actions.yaml`) |
| Only schema, settings, code and error text come out of a data platform | Never record values, screenshots of records, or exports |
| No vendor or model is load-bearing | Any AI assistant may work here; none owns the repo |

## Order of changes

Change files in this order, so the spec stays the source of truth:

1. `spec/*.yaml` (data model, permissions, security rules, Actions)
2. The intent in `intents/`
3. The platform folder (`platforms/envision/`)
4. A new decision record in `docs/architecture/decisions/` if you decided anything

Never edit a platform file to work around the spec. If the spec is wrong, fix the spec.

## Before every commit

```
python scripts/guard.py
```

It must print `guard: clean`. It blocks DoD-ID-shaped and SSN-shaped numbers, secrets, and specs that disagree. CI runs it on every push; a push that fails cannot merge.

## Branches and review

- Branch off `main`; never commit straight to `main`.
- Open a pull request. The `guard` check must pass and one person must review.
- Keep commits small and described in plain words.

## AI agents

- Read `AGENTS.md` at the start; it holds the method and the rules.
- Draft code under an INTENT file; never merge without the three gates and a human review.
- Verify any platform feature in the tenant before building on it. AIP Assist has been wrong once.

## Style

Plain language, short, tables where they help, no em dashes, no filler. For terminal steps, give the order and say exactly what to paste and into which window.
~~~~~~

## docs/architecture/overview.md

SHA-256 (source): 77d6f81203dcc9d421c5a4b56a15faaad28adccd8b49d048365a9fb9368160c5
Verbatim: yes

~~~~~~text
# Architecture overview

ORBIT is a core application plus adapters. The core holds the screens and the board rules; adapters connect it to whatever platform holds identity and personnel data. Envision is the first adapter target.

## Layers

| Layer | Owns | Lives in |
|---|---|---|
| Screens | Every page in `docs/specs/screens.md`; per-role menus from `spec/permissions.yaml` | ORBIT React and TypeScript app |
| Board rules | Scores 6.0 to 10.0 in half steps; one score per voter per record; outlier at 1.5 points from panel average; lock gate at 95% packet completeness; match weights OoM 60%, SOI tags 25%, career field and grade 15%; AI visibility On, After scoring, Off | Core library, shared by every adapter |
| Identity adapter | Signed-in user, groups, DoD ID attribute | One interface; Envision implementation first |
| Data adapter | Reads entities, runs Actions | One interface; Envision implementation through the OSDK |
| Platform backend | Stores entities, enforces `spec/security-rules.yaml`, applies Actions, keeps history | Envision Ontology objects and Function-backed Actions (INTENT-002) |

Screens never call a platform directly. They call the adapters, which return entities named as in `spec/data-model.yaml`.

## Interfaces (contract, not code)

| Interface | Methods |
|---|---|
| Identity | `currentUser()` returns user ID, display name, groups, DoD ID |
| Data | `list(entity, filter)`, `get(entity, key)`, `run(action, params)` returns the result or the rule that failed |
| Visibility | `canSeeAiItem(boardRecord, item)` per the President's setting |

## Where rules are enforced

| Rule kind | Enforced by | Why |
|---|---|---|
| Who sees which rows | Platform security policies | Cannot be bypassed from the screen |
| Who may run an Action | Platform Action permissions plus Action rules | Same |
| Page and menu visibility | Screens, from `spec/permissions.yaml` | Display only |
| Scoring, outlier, match math | Core rules library, and repeated in the Action where a decision depends on it | One definition, tested once |

## Environments

| Environment | Data | Who |
|---|---|---|
| Demo (orbit.ncscdude.com) | Fictional only | Anyone for training |
| Build (Envision branch) | Real, governed, schema checks only | Build team |
| Test board | Real, one small board | Build team seated only |
| Pilot | Real board | Seated board members; current process runs beside it |

## Hosting

Same app either way (ADR-001). Inside Envision if the PMO allows custom apps; otherwise another accredited AFNET host, the way MyVector and MyFSS run behind a secure login, reaching Envision data through the OSDK. The security review scope follows the host (`security/design-note.md`).

## Testing

| Gate | What | Pass rule |
|---|---|---|
| 1. Repository | Lint, type check, unit tests, `scripts/guard.py` | All pass |
| 2. Policies | Each security rule tested with five users | Matches the expected matrix |
| 3. Walk-through | Every Action run in order on a real test board seated only by the build team | All acceptance criteria pass |

Never weaken a test to pass a gate. Unit tests use structural values only (ADR-007).
~~~~~~

## docs/architecture/decisions/ADR-001-platform-agnostic-core-with-adapters.md

SHA-256 (source): c7ce0ca6ee4aa2d83c82c32586acf73b61657d4c972c5d41c37f5dd85e0a85a0
Verbatim: yes

~~~~~~text
# ADR-001: Platform-agnostic core with adapters

Status: Accepted · 2026-10-29

## Context
Building screens in Workshop would tie ORBIT to Envision, while Oracle HRIT competes as the personnel system of record.

## Decision
ORBIT's own React app is the product. Envision is the first data and identity source, reached through adapters (OSDK). Workshop is a fallback only if the PMO allows no custom app.

## Consequences
One rulebook in ORBIT code; a new platform needs only a new adapter. More of the build is ORBIT's own code to maintain and accredit. The PMO hosting answer gates Phase D.
~~~~~~

## docs/architecture/decisions/ADR-002-real-connected-data-only.md

SHA-256 (source): 439015db786ca7bb330f75b0f915d7a1e0ab4dcc10c689d3b7c03eb5c4ba1860
Verbatim: yes

~~~~~~text
# ADR-002: Real connected data only

Status: Accepted · 2026-10-28

## Context
Production must not carry demo artifacts.

## Decision
No fictional, sample or seed records in the transfer, the repo or any build. The demo keeps fictional data and never receives real data.

## Consequences
Testing happens on a real test board seated only by the build team; approvals must come before the build touches data.
~~~~~~

## docs/architecture/decisions/ADR-003-security-enforced-by-the-data-platform.md

SHA-256 (source): 13fee0499efab2dec9fa4c15eb7fcf71363865eba7195c38f877fea3ea9bec23
Verbatim: yes

~~~~~~text
# ADR-003: Security enforced by the data platform

Status: Accepted · 2026-10-28

## Context
Envision's granular policy builder offers Current user and Property conditions with equals and includes only; no related-object condition.

## Decision
Each entity carries the fields its rule checks (seatedUserIds, voterId, boardCertified, actorId). Actions keep them current. Admin seats, vacates and repairs, and never votes or overrides.

## Consequences
Seating changes rewrite several lists; a resync repair Action covers drift. Rules are proven with Test policies before anyone is seated.
~~~~~~

## docs/architecture/decisions/ADR-004-ai-on-by-default-the-board-president-controls-it.md

SHA-256 (source): 7f5475972b0c5cb303fc36967a6621a70877e43398ab6612c1c7cc1b3879f5f6
Verbatim: yes

~~~~~~text
# ADR-004: AI on by default; the Board President controls it

Status: Accepted · 2026-10-28

## Context
Panels need AI help without anchoring on it.

## Decision
Every AI item defaults to On. The Board President can set each item to After scoring or Off for the board. A person approves every AI summary.

## Consequences
Needs AI use approval before launch; Off is the fallback if approval lags.
~~~~~~

## docs/architecture/decisions/ADR-005-decision-event-access.md

SHA-256 (source): 69b08199bdfd9d9dcbb7020a8d3246855daebbd553ddbcba561fc207ad82d672
Verbatim: yes

~~~~~~text
# ADR-005: Decision event access

Status: Accepted · 2026-10-28

## Context
Ledger entries can reveal scoring activity before certification.

## Decision
Admin, BMO Lead and Recorder see all entries; a President sees entries for boards where seated; everyone else sees only their own. Summaries and payloads never hold score values.

## Consequences
Events carry seatedUserIds, maintained by seatMember and vacateSeat.
~~~~~~

## docs/architecture/decisions/ADR-006-rollback-needs-two-approvals.md

SHA-256 (source): c74b3e391fffa68cff17decaa449db88935498d91d21313bbdf7d3a18e40a0f3
Verbatim: yes

~~~~~~text
# ADR-006: Rollback needs two approvals

Status: Accepted · 2026-10-29

## Context
The demo's rollback playbook (freeze, identify, revert, reopen) is drastic on a real board.

## Decision
Keep it as one Action, rollbackScoring, that needs both a BMO Lead and the board's President. It voids named scores with new revisions, never deletes, and reopens scoring.

## Consequences
Dual approval must be built and tested in INTENT-003.
~~~~~~

## docs/architecture/decisions/ADR-007-tests-use-structural-values-only.md

SHA-256 (source): 3eff3e0cbc94c01298dbd3546796b1d0f23862e3d231f9a74205be230fd2cd48
Verbatim: yes

~~~~~~text
# ADR-007: Tests use structural values only

Status: Accepted · 2026-10-29

## Context
Unit tests need stand-in data, but fictional people bend ADR-002.

## Decision
Test fixtures use IDs and numbers only (for example BR-1, 7.5). No names or person attributes.

## Consequences
Acceptance still comes from gates 2 and 3 on real data.
~~~~~~

## docs/architecture/decisions/ADR-008-new-clean-repository.md

SHA-256 (source): 0dee713233418666dd1cb0cc40ddc3afe175315a1ff6cb82d09dd36e35e9eb50
Verbatim: yes

~~~~~~text
# ADR-008: New clean repository

Status: Accepted · 2026-10-29

## Context
The demo repo carries fictional seed data.

## Decision
orbit-helios is a new private GitHub repo holding plans, specs and production code, planned to move to web.git.mil.

## Consequences
Code reused from the demo is copied in with all fictional data removed, and reviewed before commit.
~~~~~~

## docs/architecture/decisions/ADR-009-mvp-scope-one-board.md

SHA-256 (source): 76119a06875830db45049335480377078b619f45b472c7bf71f4a0f9a16da829
Verbatim: yes

~~~~~~text
# ADR-009: MVP scope is one board from data in to audit

Status: Proposed · 2026-11-12 · Approved by Maj Ruiz (business owner) for EVAL-001 only, recorded by Robert McMillan 2026-11-24 · Full MVP still needs business owner approval

## Context
The specs describe all 13 pages and 8 roles. A first build that size is hard to finish and hard to brief. The demo now has a working MVP scope (`ncscdude/orbit-envision`, branch `mvp-scope`) that runs one board start to finish and adds a page showing how ORBIT tests for failure.

## Decision
The MVP is a named subset of the specs, recorded in `spec/mvp-scope.yaml`: 1 board, 5 roles, 8 pages, 17 Actions. It adds three things to the specs:

- A **Failure Tests** page: build gates, live health checks, record gates, decision guards.
- The **file canonicalizer** in the MVP scope (see ADR-010): a file received after lock is held until the BMO Lead accepts it with a reason, and certification is blocked while any is waiting.
- A guard check that the MVP scope names only roles, pages and Actions the other specs define.

The demo MVP is the design reference. It stays on fictional data in its own repo.

## Consequences
- Phases B and C can be cut to the MVP Actions. The other pages and roles move to the next increment unchanged.
- No code or data is copied from the demo by this decision. Any reuse still goes through the ADR-008 review.
- The Admin lands on Failure Tests in the MVP, because Access Admin is in the next increment. Seating is still done by the Admin through the seatMember Action.
~~~~~~

## docs/architecture/decisions/ADR-010-file-canonicalizer-carried-over.md

SHA-256 (source): 792df87b3bbe60779fd1586ec712d4c5e85d8a53d4f2b67552e1dccb9165dadf
Verbatim: yes

~~~~~~text
# ADR-010: The file canonicalizer is part of production

Status: Accepted · 2026-11-12 · Decided by the ORBIT Gov Lead

## Context
The screen spec marked the file canonicalizer as not carried over, on the view that Envision reads source systems directly. That misses how boards run: documents are added at any stage, for example an updated SOI or a new evaluation, and they do not all arrive through a source refresh.

## Decision
The file canonicalizer is carried over. Documents can be added to a record at any stage before certification.

- Every file is renamed to the canonical standard, typed, checked for duplicates, and given a gate result: PASS, WARN or FAIL.
- FAIL is rejected, except when an unknown type is the sole reason for FAIL: that file is filed as UNKNOWN and waits as WARN in 00SRT. Any other FAIL, including the health screen, is rejected. WARN waits in the sorting buffer (00SRT) for a person.
- A file received after lock is always WARN. Only the BMO Lead accepts it, with a reason.
- A newer file never deletes an older one.
- The Order of Merit cannot be certified while a WARN file is uncommitted.
- The panel sees a file only once it is committed.

Specs: `CanonicalFile` in `spec/data-model.yaml` (same core fields as the demo), and `receiveFile`, `routeFile`, `acceptFile` in `spec/actions.yaml`.

## Consequences
- This reverses the "not carried over" note in `docs/specs/screens.md` (decision 9).
- Uploaded documents are real records, so they stay inside the data platform and follow the same security rules as the board record.
- Open: where the files are stored in Envision and whether the project allows uploads (PMO). Fallback: files stay in the source system and ORBIT holds the CanonicalFile entry with a link.
- Open: screening documents for health information before they are committed. Free text is screened today; whole documents are not.
- Closed: the document type list. Primary: SOI, ROPs, SURF, ARMS, PSDM. Fallbacks: meeting, agenda, minutes, sop, checklist, report. Catch-all: UNKNOWN. Confirmed with the BMO, recorded by Robert McMillan 2026-11-24.
- ORBIT extends the canonicalizer's type list.
~~~~~~

## spec/data-model.yaml

SHA-256 (source): 044c8dc0aa9534fa5f9a3dd55502dbf8b6b83285c2e239b45cb1137199a6d375
Verbatim: yes

~~~~~~text
# ORBIT data model: platform-neutral entities. Every adapter maps these names to its platform
# (Envision mapping: platforms/envision/mapping.yaml). Types: string, int, double, bool, date,
# timestamp, string[] (list). "key" is the primary key; "derived" keys are built from parts so a
# duplicate create fails. No sample records live in this repo.
version: "0.8.0"

edit_rules:
  all_entities: Changed only through Actions (spec/actions.yaml); no direct writes.
  create_only: [Score, DecisionEvent, ChatMessage, AiFit, RiskIssue]
  create_only_exceptions:
    Score: [seatedUserIds, boardCertified]
    DecisionEvent: [seatedUserIds]
    RiskIssue: [status]
  identity_fields: voterId, userId, actorId, authorId are set from the signed-in user, never typed.
  never_in_free_text: score values in DecisionEvent summary or payload; health information anywhere.

external:  # read-only, owned by source systems; ORBIT never edits them
  Person:        { source: MilPDS, status: confirmed, note: "Airman/Guardian; key is the DoD ID" }
  Education:     { source: AFVEC, DCPDS, status: confirmed }
  Duty:          { source: MilPDS, status: confirmed }
  Training:      { source: MilPDS, status: confirmed }
  Decoration:    { source: MilPDS, status: confirmed }
  Evaluation:    { source: ARMS / myEval, status: to-find }
  Unit:          { source: MilPDS, status: to-find }
  Position:      { source: MPES / UMD, status: to-find }
  Statement:     { source: MyVector, status: to-find, note: "SOI and endorsement" }
  Certification: { source: DAFLR, status: to-find }
  Sei:           { source: MilPDS, status: to-find }
  excluded:      [MedicalReadiness, FitnessTest]   # health data never enters ORBIT

entities:
  Board:
    key: boardId
    fields: { name: string, boardType: string, status: BoardStatus, startDate: date, lockDate: date,
              releaseDate: date, certifiedAt: timestamp, certifiedBy: string, createdBy: string,
              seatedUserIds: "string[]" }
  RosterRule:
    key: { derived: [boardId, version] }
    fields: { boardId: string, grades: "string[]", careerFields: "string[]", lookStatuses: "string[]",
              yearGroups: "int[]", eligibilityDate: date, pmeReviewRule: string, signedBy: string,
              signedAt: timestamp, version: int }
  BoardSeat:
    key: seatId
    fields: { boardId: string, userId: string, seatRole: SeatRole, seatedBy: string, seatedAt: timestamp,
              vacatedBy: string, vacatedAt: timestamp, vacateReason: string, active: bool }
  BoardRecord:
    key: { derived: [boardId, personId] }
    links: { person: Person }
    fields: { boardId: string, personId: string, rosterStatus: RosterStatus, rosterReasons: "string[]",
              packetComplete: bool, packetGaps: "string[]", stage: string, flagged: bool, flagReason: string,
              reviewOrder: int, seatedUserIds: "string[]", createdAt: timestamp }
  CanonicalFile:   # ADR-010: a document added to a record at any stage. First 11 fields match the demo's CanonicalFileRecord.
    key: fileId
    fields: { originalName: string, fileSize: int, extension: string, detectedDocType: DocType,
              canonicalName: string, targetNode: FolderNode, checkResult: CheckResult, reason: string,
              routedAt: timestamp, committed: bool,
              boardId: string, boardRecordId: string, contentHash: string, receivedBy: string,
              receivedAt: timestamp, afterLock: bool, acceptedBy: string, acceptedAt: timestamp,
              acceptReason: string, supersedesFileId: string, seatedUserIds: "string[]" }
    rules: [ "canonicalName = node_date_slug.extension", "a file reaches the record only when committed is true",
             "a newer file never deletes an older one; it names it in supersedesFileId" ]
  Score:
    key: { derived: [boardRecordId, voterId, revision] }
    fields: { boardRecordId: string, boardId: string, voterId: string, value: double, revision: int,
              revisionOf: string, revisionReason: string, boardCertified: bool, seatedUserIds: "string[]",
              createdAt: timestamp }
    rules: [ "value 6.0 to 10.0 in 0.5 steps", "current score = highest revision per voter per record" ]
  DecisionEvent:
    key: eventId
    fields: { type: string, actorId: string, actorGroup: string, boardId: string, boardRecordId: string,
              targetId: string, summary: string, payload: string, seatedUserIds: "string[]", createdAt: timestamp }
  ChatMessage:
    key: messageId
    fields: { boardId: string, channel: string, authorId: string, text: string, pinned: bool, createdAt: timestamp }
  AiVisibilitySetting:
    key: { derived: [boardId, item] }
    fields: { boardId: string, item: AiItem, setting: AiSetting, setBy: string, setAt: timestamp }
  AiSummary:
    key: summaryId
    fields: { boardRecordId: string, proposedText: string, sourcesCited: "string[]", modelName: string,
              approvedText: string, approvedBy: string, approvedAt: timestamp }
  AiFit:
    key: fitId
    fields: { boardRecordId: string, positionId: string, fitScore: double, topDrivers: "string[]",
              modelName: string, createdAt: timestamp }
  MatchProposal:
    key: matchId
    fields: { positionId: string, boardRecordId: string, score: double, method: string, approved: bool,
              overrideReason: string, decidedBy: string }
  MatchScenario:
    key: scenarioId
    fields: { boardId: string, weights: string, method: string, savedBy: string, promoted: bool }
  RiskIssue:   # replaces the earlier RecordIssue
    key: issueId
    fields: { type: RiskIssueType, boardId: string, boardRecordId: string, title: string, text: string,
              owner: string, status: string, openedAt: timestamp, suspense: date, mitigation: string,
              escalated: bool, reportedBy: string }
  Milestone:
    key: milestoneId
    fields: { boardId: string, phase: int, name: string, owner: string, planned: date, actual: date, status: string }
  AarItem:
    key: aarId
    fields: { boardId: string, phase: int, title: string, owner: string, dueDate: date, lesson: string }
  Kpi:
    key: kpiId
    fields: { phase: int, name: string, numerator: string, denominator: string, timeframe: string,
              source: string, owner: string }
  TalentNote:
    key: noteId
    marking: talent
    fields: { personId: string, note: string, authorId: string, createdAt: timestamp }

enums:
  BoardStatus: [Draft, Rules set, Roster built, Locked, Scoring, Certified]   # moves one way
  SeatRole: [President, Panelist, Recorder]
  RosterStatus: [Included, BMO review, Excluded]
  AiItem: [fitValue, modelScore, summary, similarRecords, panelAverage, endorserInsights]
  AiSetting: [On, After scoring, Off]   # default On for every item
  RiskIssueType: [Risk, Issue, Change, Record issue]
  DocType: [SOI, ROPs, SURF, ARMS, PSDM, meeting, agenda, minutes, sop, checklist, report, UNKNOWN]   # ROPs = evaluations; meeting to report = fallbacks; UNKNOWN = catch-all; confirmed with the BMO, recorded by Robert McMillan 2026-11-24
  CheckResult: [PASS, WARN, FAIL]
  FolderNode: [00SRT, 01INT, 02SOI, 03ROP, 04SURF, 05ARMS, 06SCR, 07MAT, 08PUB, 09REF]   # 00SRT = sorting buffer
~~~~~~

## spec/permissions.yaml

SHA-256 (source): 9d648daaee109d9e7669072a3ea102461318f098964194dcf0c8a6871b381488
Verbatim: yes

~~~~~~text
# ORBIT permission table: the single source of truth for menus and page access.
# Page visibility is display only; data access is enforced by spec/security-rules.yaml.
# Levels: Full (sees and repairs, never votes), Owns, Votes, Uses, View, Limited. Absent = page hidden.
version: "0.8.0"

roles:
  - id: admin
    label: "ORBIT Admin"
    group: orbit-admin
    lands_on: access-admin
  - id: bmo-lead
    label: "BMO Lead"
    group: orbit-bmo-lead
    lands_on: command-center
  - id: board-president
    label: "Board President"
    group: orbit-board-president
    lands_on: panel-oversight
  - id: panelist
    label: "Panelist"
    group: orbit-panelist
    lands_on: candidate-queue
  - id: board-recorder
    label: "Board Recorder"
    group: orbit-board-recorder
    lands_on: operations-registers
  - id: assignments-officer
    label: "Assignments Officer"
    group: orbit-assignments-officer
    lands_on: match-lab
  - id: hq-viewer
    label: "HQ Strategic Viewer"
    group: orbit-hq-viewer
    lands_on: command-center
  - id: career-planner
    label: "CFM / Career Planner"
    group: orbit-career-planner
    lands_on: career-planner

pages:
  - id: command-center
    title: "Command Center"
    purpose: "Portfolio view of every board: phases, milestones, KPIs, risks"
    access:
      admin: { level: Full }
      bmo-lead: { level: Owns }
      board-president: { level: View }
      board-recorder: { level: View }
      assignments-officer: { level: View }
      hq-viewer: { level: View }
      career-planner: { level: View }
  - id: panel-oversight
    title: "Panel Oversight"
    purpose: "Panel progress, AI visibility settings, re-votes, record issues, data freshness"
    access:
      admin: { level: Full }
      bmo-lead: { level: View }
      board-president: { level: Owns }
      board-recorder: { level: View }
  - id: candidate-queue
    title: "Candidate Queue"
    purpose: "The board's roster of records to review and score"
    access:
      admin: { level: Full }
      bmo-lead: { level: View }
      board-president: { level: Votes, note: "Plus panel oversight" }
      panelist: { level: Votes }
      board-recorder: { level: View }
  - id: panel-workspace
    title: "Panel Workspace"
    purpose: "One record in 8 lenses, full text, panel chat, and the scoring dock"
    access:
      admin: { level: Full }
      bmo-lead: { level: View }
      board-president: { level: Votes, note: "Plus re-vote, pin, close thread" }
      panelist: { level: Votes }
      board-recorder: { level: View, note: "Reads chat" }
  - id: helios-command
    title: "HELIOS Command"
    purpose: "Data pipeline: stage gates, failed records, source freshness"
    access:
      admin: { level: Full }
      bmo-lead: { level: Owns }
      board-recorder: { level: Uses }
      hq-viewer: { level: View }
  - id: scoring-audit
    title: "Scoring Audit"
    purpose: "Score outliers, adjudication, rollback playbook"
    access:
      admin: { level: Full }
      bmo-lead: { level: Uses }
      board-president: { level: Owns }
      board-recorder: { level: View }
  - id: match-lab
    title: "Match Lab"
    purpose: "Proposes record-to-billet matches; approvals and draft PSDM"
    access:
      admin: { level: Full }
      bmo-lead: { level: View }
      assignments-officer: { level: Owns }
      career-planner: { level: View }
  - id: cross-analytics
    title: "Cross Analytics"
    purpose: "Scoring fairness: panelist calibration, endorser context, fit vs panel"
    access:
      admin: { level: Full }
      bmo-lead: { level: Owns }
      board-president: { level: View }
      board-recorder: { level: View }
      hq-viewer: { level: View }
  - id: career-planner
    title: "Career Planner N-Box"
    purpose: "Talent grid, loss risk, retention options (never shown to the panel)"
    separate_module: true
    access:
      admin: { level: Full }
      assignments-officer: { level: View }
      career-planner: { level: Owns }
  - id: operations-registers
    title: "Operations Registers"
    purpose: "Milestones, risks and issues, AAR items, cycle log, packet check, results"
    access:
      admin: { level: Full }
      bmo-lead: { level: Uses }
      board-recorder: { level: Owns }
      hq-viewer: { level: View }
  - id: delta-ledger
    title: "DELTA Ledger"
    purpose: "Hash-chained audit trail of every action; file canonicalizer"
    access:
      admin: { level: Full }
      bmo-lead: { level: View }
      board-president: { level: View, note: "Own board" }
      panelist: { level: Limited, note: "Own entries only" }
      board-recorder: { level: Owns }
      assignments-officer: { level: Limited, note: "Own entries only (ADR-005)" }
      hq-viewer: { level: Limited, note: "Own entries only (ADR-005)" }
      career-planner: { level: Limited, note: "Own entries only (ADR-005)" }
  - id: board-statistics
    title: "Board Statistics & Roles"
    purpose: "One board's population, pace, packets, schedule, and role rights"
    access:
      admin: { level: Full }
      bmo-lead: { level: Owns }
      board-president: { level: View, note: "Own board" }
      panelist: { level: Limited, note: "Scoring tab and other members’ scores hidden until the Order of Merit is certified" }
      board-recorder: { level: View }
      assignments-officer: { level: View }
      hq-viewer: { level: View }
      career-planner: { level: View }
  - id: access-admin
    title: "Access Admin"
    purpose: "Roles, board seating, access review, diagnostics and repair"
    access:
      admin: { level: Owns }
      bmo-lead: { level: Uses, note: "Approves role changes" }
  - id: failure-tests
    title: "Failure Tests"
    purpose: "How ORBIT tests for failure: build gates, live health checks, record gates, decision guards"
    proposed: true   # ADR-009, approved by Maj Ruiz for EVAL-001 only; full MVP not yet approved; in the MVP scope (spec/mvp-scope.yaml)
    access:
      admin: { level: Owns, note: "Runs logged repairs" }
      bmo-lead: { level: View }
      board-president: { level: View }
      board-recorder: { level: View }
~~~~~~

## spec/security-rules.yaml

SHA-256 (source): 0df06115fe29372a2ceb6283b9866569083d358ba88c50c951a562c624397172
Verbatim: yes

~~~~~~text
# Who may see each row. Enforced by the data platform, never by hiding a button.
# Written with the two operators every target must support: equals, includes (user value in a list).
# Conditions combine with any / all. "groups" means the user belongs to at least one listed group.
version: "0.8.0"

base: All 8 ORBIT groups get view rights on every entity; no group edits directly (Actions apply edits).

rules:
  Board:       { any: [ { groups: all-orbit } ] }
  RosterRule:  { any: [ { groups: all-orbit } ] }
  BoardSeat:   { any: [ { groups: [admin, bmo-lead, board-president, board-recorder] } ] }
  BoardRecord:
    any:
      - { groups: [admin, bmo-lead] }
      - { user_id_included_in: seatedUserIds }
  Score:
    any:
      - { groups: [admin, bmo-lead] }
      - all:
          - { user_id_included_in: seatedUserIds }
          - any:
              - { user_id_equals: voterId }
              - { field_equals: { boardCertified: true } }
              - { groups: [board-president, board-recorder] }
  DecisionEvent:   # ADR-005
    any:
      - { groups: [admin, bmo-lead, board-recorder] }
      - { user_id_equals: actorId }
      - all: [ { groups: [board-president] }, { user_id_included_in: seatedUserIds } ]
  CanonicalFile:   # ADR-010: the panel sees a file only once it is committed to the record
    any:
      - { groups: [admin, bmo-lead, board-recorder] }
      - all: [ { user_id_included_in: seatedUserIds }, { field_equals: { committed: true } } ]
  TalentNote:  { any: [ { groups: [admin, assignments-officer, career-planner] } ] }

action_checks:
  conflict_of_interest: A voter's DoD ID (identity attribute) must not equal the record's personId.
  admin_never_decides: Admin may seat, vacate and repair; never vote, edit a score, roster decision, match or Order of Merit, or accept a file.
  health_screen: Every Action that saves free text runs screenHealthText; a flag fails the Action.

proof:
  method: Test each rule with five users before anyone real is seated.
  users: [seated panelist, unseated panelist, seated president, bmo lead, admin]
~~~~~~

## spec/actions.yaml

SHA-256 (source): d792d333defec0a8b09b9e248eaf6dd5998a05c2b834c866c919729eb4130699
Verbatim: yes

~~~~~~text
# Every change in ORBIT is one of these Actions. Each writes exactly one DecisionEvent in the
# same transaction and fails whole if any rule fails. "intent" is the build file that delivers it.
version: "0.8.0"

actions:
  # INTENT-002: foundation
  createBoard:          { intent: "002", groups: [bmo-lead], params: [boardId, name, boardType, startDate, lockDate, releaseDate],
                          rules: ["boardId unused", "start before lock before release", "status Draft"] }
  setRosterRule:        { intent: "002", groups: [bmo-lead], params: [boardId, grades, careerFields, lookStatuses, yearGroups, eligibilityDate, pmeReviewRule],
                          rules: ["board Draft or Rules set", "new version each time", "status Rules set"] }
  seatMember:           { intent: "002", groups: [admin], params: [boardId, userId, seatRole],
                          rules: ["not self", "no duplicate active seat", "one active President", "Panelist and President seats need the matching group",
                                  "add userId to seatedUserIds on Board, BoardRecords, Scores, DecisionEvents"] }
  vacateSeat:           { intent: "002", groups: [admin], params: [seatId, reason],
                          rules: ["reason 20+ characters", "remove userId from the same four lists", "scores stay"] }
  generateBoardRecords: { intent: "002", groups: [bmo-lead], params: [boardId],
                          rules: ["board Rules set or Roster built", "apply latest rule to Person", "holds go to BMO review",
                                  "set packetComplete and packetGaps", "copy seatedUserIds", "re-runs never delete", "status Roster built"] }
  resolveRosterReview:  { intent: "002", groups: [bmo-lead], params: [boardRecordId, decision, reason],
                          rules: ["record in BMO review", "reason 20+ characters"] }
  lockPopulation:       { intent: "002", groups: [bmo-lead], params: [boardId],
                          rules: ["board Roster built", "zero records in BMO review", "packet completeness 95%+ of Included", "status Locked"] }
  submitScore:          { intent: "002", groups: [panelist, board-president], params: [boardRecordId, value],
                          rules: ["seated on the record", "conflict of interest check", "record Included", "board Locked or Scoring",
                                  "6.0 to 10.0 in 0.5 steps", "one original per voter per record", "first score moves board to Scoring"] }
  reviseScore:          { intent: "002", groups: [panelist, board-president], params: [scoreId, value, reason],
                          rules: ["own score only", "board not Certified", "reason 20+ characters", "new revision; old score unchanged"] }

  # INTENT-003: panel features, certification, matching
  flagRecord:           { intent: "003", groups: [panelist, board-president], params: [boardRecordId, reason], rules: ["seated", "posts to record thread"] }
  callRevote:           { intent: "003", groups: [board-president], params: [boardRecordId, reason], rules: ["flags and posts to thread"] }
  postChatMessage:      { intent: "003", groups: [panelist, board-president], params: [boardId, channel, text], rules: ["health screen passes", "thread not closed"] }
  pinMessage:           { intent: "003", groups: [board-president], params: [messageId] }
  closeThread:          { intent: "003", groups: [board-president], params: [boardRecordId] }
  setAiVisibility:      { intent: "003", groups: [board-president], params: [boardId, item, setting], rules: ["own board", "On, After scoring, Off"] }
  approveAiSummary:     { intent: "003", groups: [panelist, board-president, bmo-lead], params: [summaryId, editedText] }
  adjudicateOutlier:    { intent: "003", groups: [board-president, bmo-lead], params: [boardRecordId, decision, note], rules: ["reconcile, uphold or escalate"] }
  # File canonicalizer (ADR-010): documents may be added at any stage, for example an updated SOI or evaluation
  receiveFile:          { intent: "003", groups: [bmo-lead, board-recorder], params: [boardId, boardRecordId, file],
                          rules: ["any board status before Certified", "rename to the canonical standard", "detect the document type",
                                  "duplicate check by content hash", "health screen passes", "check result PASS, WARN or FAIL",
                                  "FAIL is rejected and never reaches the record, except when an unknown type is the sole reason for FAIL: filed as UNKNOWN and waits as WARN in 00SRT",
                                  "any other FAIL, including the health screen, is rejected",
                                  "received after lock is always WARN and sets afterLock true",
                                  "before lock a PASS file is committed at once; anything else waits in 00SRT", "copy seatedUserIds"] }
  routeFile:            { intent: "003", groups: [bmo-lead, board-recorder], params: [fileId, targetNode],
                          rules: ["file not committed", "check result WARN", "target node other than 00SRT"] }
  acceptFile:           { intent: "003", groups: [bmo-lead], params: [fileId, reason],
                          rules: ["file not committed", "check result WARN", "reason 20+ characters", "sets committed true",
                                  "the earlier version is kept and named in supersedesFileId",
                                  "never changes a score; the President may call a re-vote"] }
  certifyOrderOfMerit:  { intent: "003", groups: [bmo-lead, board-president], params: [boardId],
                          rules: ["every seated voter finished", "zero uncommitted WARN files on the board", "set boardCertified true on every Score", "status Certified"] }
  rollbackScoring:      { intent: "003", groups: [bmo-lead, board-president], params: [boardId, scoreIds, reason],   # ADR-006
                          rules: ["needs approval from both a BMO Lead and the board's President", "voids the named scores by new revisions, never deletes",
                                  "reopens scoring", "reason 20+ characters"] }
  runMatch:             { intent: "003", groups: [assignments-officer], params: [boardId, weights, method], rules: ["hard rules on career field and grade"] }
  approveMatch:         { intent: "003", groups: [assignments-officer], params: [matchId] }
  overrideMatch:        { intent: "003", groups: [assignments-officer], params: [matchId, replacementRecordId, reason], rules: ["reason 20+ characters"] }
  reportRecordIssue:    { intent: "003", groups: [board-president], params: [boardRecordId, text], rules: ["text 10+ characters", "owner Board Recorder"] }

  # INTENT-004: screens and registers
  shuffleReviewOrder:   { intent: "004", groups: [bmo-lead], params: [boardId, seed], rules: ["seed logged"] }
  logRecordOpen:        { intent: "004", groups: [panelist, board-president, board-recorder, bmo-lead], params: [boardRecordId, document] }
  updateKpi:            { intent: "004", groups: [bmo-lead], params: [kpiId, field, value] }
  updateMilestone:      { intent: "004", groups: [board-recorder, bmo-lead], params: [milestoneId, actual, status] }
  updateRiskIssue:      { intent: "004", groups: [board-recorder, bmo-lead], params: [issueId, status, mitigation] }
  addAarItem:           { intent: "004", groups: [board-recorder, bmo-lead], params: [boardId, phase, title, owner, dueDate, lesson] }
  saveScenario:         { intent: "004", groups: [assignments-officer], params: [boardId, weights, method] }
  promoteScenario:      { intent: "004", groups: [assignments-officer], params: [scenarioId] }
  draftPsdm:            { intent: "004", groups: [assignments-officer], params: [boardId] }
  saveTalentNote:       { intent: "004", groups: [career-planner], params: [personId, note] }
  resyncSeatedUserIds:  { intent: "004", groups: [admin], params: [boardId, reason], rules: ["repair only; never changes a vote, match or Order of Merit"] }
~~~~~~

## spec/mvp-scope.yaml

SHA-256 (source): d2e91a7050811b1d5f7bfafc5aa7ad88598108e356c8dbbbd53053b25a4971ab
Verbatim: yes

~~~~~~text
# ORBIT MVP scope: the smallest ORBIT that runs one board from data in to audit and shows how
# it tests for failure. A subset of the other four spec files, never a fork: every role, page
# and Action named here is defined there. scripts/guard.py checks that.
# Status: Proposed (ADR-009); approved by Maj Ruiz for EVAL-001 only, 2026-11-24. Business owner approval of the full MVP needed before Phase B is cut to this scope.
version: "0.8.0"
status: Proposed

boards: 1   # one real board, seated only by the build team until the pilot is approved

roles: [admin, bmo-lead, board-president, panelist, board-recorder]

# Pages in the order a board moves through them. This is also the MVP menu order.
pages:
  - helios-command      # data in: stage gates, failed records, source freshness
  - candidate-queue     # records to review
  - panel-workspace     # a person scores the record; AI summary needs a named sign-off
  - panel-oversight     # President sets what the panel sees from AI
  - scoring-audit       # divergent scores reviewed
  - board-statistics    # lock the population, certify the Order of Merit
  - delta-ledger        # every action
  - failure-tests       # how ORBIT tests for failure

lands_on:   # MVP only; the full landing pages are in permissions.yaml
  admin: failure-tests
  bmo-lead: helios-command
  board-president: panel-oversight
  panelist: candidate-queue
  board-recorder: delta-ledger

actions:
  # INTENT-002: foundation
  - createBoard
  - setRosterRule
  - seatMember
  - vacateSeat
  - generateBoardRecords
  - resolveRosterReview
  - lockPopulation
  - submitScore
  - reviseScore
  # INTENT-003: the part of it one board needs
  - setAiVisibility
  - approveAiSummary
  - adjudicateOutlier
  - receiveFile
  - routeFile
  - acceptFile
  - certifyOrderOfMerit
  # repair
  - resyncSeatedUserIds

# Defined in the specs and built in the demo, held for the next increment.
next_increment:
  pages: [command-center, match-lab, cross-analytics, career-planner, operations-registers, access-admin]
  roles: [assignments-officer, hq-viewer, career-planner]

# The working reference for this scope. Fictional data only; no code or data is copied from it
# into this repo without the ADR-008 review.
design_reference:
  repo: ncscdude/orbit-envision
  branch: mvp-scope
  scope_file: src/scope.ts
  notes: docs/MVP_SCOPE.md
  served_at: /mvp/ on the demo hostname, behind the same sign-in

# Where the reference and this spec differ on purpose.
differences_from_reference:
  - "File canonicalizer: same rules and the same file fields as the reference (ADR-010). Production adds who received and accepted each file, the content hash, and the link to the earlier version."
  - "AI default: the reference still hides AI items until a score is entered. Production is On by default (ADR-004)."
  - "Ledger access: the reference shows every entry to the roles that hold the page. Production follows ADR-005."
  - "Chain check: the reference verifies a hash chain. Production uses create-only DecisionEvents plus the platform's own Action log."
  - "Admin landing: Access Admin is in the next increment, so the MVP Admin lands on Failure Tests."
~~~~~~

## docs/specs/screens.md

SHA-256 (source): 4f6f1a80ab69a5e19653aecdd3ca9a99e8279140592b851a8ee97dd5bbfeca84
Verbatim: yes

~~~~~~text
# ORBIT Screen Spec for Workshop

> Platform-neutral in content: every page, section, data source and Action. Per ADR-001 these are built as ORBIT React screens; the Workshop widget column is the fallback mapping if the PMO allows no custom app.

Oct 28, 2026 · Robert D. McMillan

Every one of the demo's 13 views, written as Workshop pages: what each role sees in the menu, what each page holds top to bottom, which widget builds it, what data feeds it, and which Action each button runs. Labels only: no demo values or names are carried over. This is the input for INTENT-004 (Phase D).

## 1. Shell and menus

One Workshop module named ORBIT, one page per view, with each page shown only to the groups in the matrix below. Page visibility is display only; the security policies still guard the data.

### Module header (every page)

| Demo element | Workshop build |
| --- | --- |
| ORBIT title bar | Module header with the title ORBIT |
| Board selector | Module variable **Selected board**: a dropdown of orbitBoard, filtered to boards the user is seated on (BMO Lead, Admin: all boards). Every page reads it |
| Menu of tools | Workshop page tabs, in the order of the matrix below; each page set to show only for its groups |
| Signed-in user and role | Shown by Envision; no role switcher (role comes from group membership) |
| Roles & Access link | Link to the Field Guide permissions page on the demo site, or a Markdown page with the matrix below |
| Demo Guide, Catalog, dev user picker, demo banner | Not carried over |

### Menu by role

Levels: **Full** sees and repairs, never votes · **Owns** runs the page's Actions · **Votes** scores · **Uses** some Actions · **View** read only · **Limited** read only with parts hidden · blank = page hidden.

| Page (menu order) | Admin | BMO Lead | President | Panelist | Recorder | Assignments | HQ Viewer | Career Planner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Command Center | Full | Owns | View |  | View | View | View | View |
| Panel Oversight | Full | View | Owns |  | View |  |  |  |
| Candidate Queue | Full | View | Votes | Votes | View |  |  |  |
| Panel Workspace | Full | View | Votes | Votes | View |  |  |  |
| HELIOS Command | Full | Owns |  |  | Uses |  | View |  |
| Scoring Audit | Full | Uses | Owns |  | View |  |  |  |
| Match Lab | Full | View |  |  |  | Owns |  | View |
| Cross Analytics | Full | Owns | View |  | View |  | View |  |
| Career Planner N-Box | Full |  |  |  |  | View |  | Owns |
| Operations Registers | Full | Uses |  |  | Owns |  | View |  |
| DELTA Ledger | Full | View | View (own board) | Limited (own entries) | Owns | Limited (own entries) | Limited (own entries) | Limited (own entries) |
| Board Statistics & Roles | Full | Owns | View (own board) | Limited (scoring tab hidden until certified) | View | View | View | View |
| Access Admin | Owns | Uses (approves role changes) |  |  |  |  |  |  |

### Landing page by role

| Role | Opens on |
| --- | --- |
| Admin | Access Admin |
| BMO Lead, HQ Viewer | Command Center |
| Board President | Panel Oversight |
| Panelist | Candidate Queue |
| Board Recorder | Operations Registers |
| Assignments Officer | Match Lab |
| Career Planner | Career Planner N-Box |

Career Planner N-Box is a **separate module** in Envision, so no panel member can reach it by link; the Admin and Assignments Officer open it from their own menu.

## 2. Widget legend

Each demo element maps to one standard Workshop widget; only three screens need a custom React widget. If AIP Assist reports a widget name differs in this tenant, it names the nearest match.

| Demo element | Workshop widget |
| --- | --- |
| KPI card with a number and a drill link | **Metric Card**, click sets a variable or opens a page |
| Sortable table of records | **Object Table** with column sort and row selection into a variable |
| Filter dropdowns above a table | **Filter List** bound to the table's object set |
| Bar, line, histogram | **Chart: XY** |
| Pie or donut | **Pie Chart** |
| Scatter (two measures per record) | **Chart: XY**, scatter layer |
| Radar | Custom widget, or Chart: XY bars per dimension |
| Tabs inside a page | **Tabs** layout |
| Record header (name, grade, unit) | **Object View** or **Property List** |
| Long text (SOI, comments, appraisals) | **Property List** text field or **Markdown** bound to the property |
| Button that changes data | **Button Group** running an Action; the Action form opens with its parameters |
| Modal with a reason box | The Action form itself (reason is a required parameter) |
| Milestones planned vs actual | **Gantt Chart** if offered; otherwise Object Table sorted by date |
| Note or rule text | **Markdown** |
| Something shown only for some users or states | **Conditional visibility** on the section, from a variable or a Function returning true or false |
| Scoring dock, Match Lab sliders, N-Box grid | **Custom widget** (React, from the demo code, data stripped) |

## 3. Board views

Five pages the panel works in; rows run top to bottom as the page reads.

### Candidate Queue

The board's roster of records to review and score.

| Section | Widget | Data | Actions and visibility |
| --- | --- | --- | --- |
| Header strip: Scored, Pending, Flagged, Board average, Panel average, My average | Metric Cards | orbitScore for Selected board; My average uses voterId = current user | Board and panel averages hidden for voters until certified, or per the President's panel-average setting |
| Buttons: Board Statistics, How this list was built, Panel channel | Button Group |  | Open page; toggle sections |
| How this list was built | Markdown + Property List | orbitRosterRule (latest version): population query, rules, source, result counts |  |
| Panel oversight table: Voter, Scored, Average, Divergent | Object Table from a Function | orbitScore | President only |
| Filters: search, Status (Pending, Scored, Flagged), AI fit (over 75, 85, 90), Packets (Complete, Exceptions) | Filter List |  | AI fit filter hidden when the fit setting is not On |
| Random shuffle with seed | Button | shuffleReviewOrder Action sets reviewOrder on each record, seed logged | BMO Lead; table sorts by reviewOrder |
| Record table: ID, Name, Grade, DAFSC, Current unit, TIG and TAFCSD, AI fit, Packet status, My score, Review | Object Table | orbitBoardRecord (Included) linked to Airman/Guardian; AI fit from orbitAiFit | Row click sets Selected record and opens Panel Workspace; AI fit column per canSeeAiItem |
| Row detail: Top 3 skills, evaluation trend | Property List | Airman/Guardian, Evaluation |  |

### Panel Workspace

One record in 8 lenses, the full text, panel chat, and the scoring dock.

| Section | Widget | Data | Actions and visibility |
| --- | --- | --- | --- |
| Record header: name, grade, DoD ID, PAS | Object View | Airman/Guardian for Selected record |  |
| Buttons: Read full record, Discuss, Call re-vote | Button Group |  | Re-vote: callRevote, President only |
| Lens tabs 1 to 8 | Tabs |  | Keyboard Alt+1 to 8 only inside the custom widget |
| 1. Overview | Property List + Metric Cards | Airman/Guardian: TIG, TAFCSD, deployments, joint tours, decorations, PME, waivers |  |
| 2. Skills and competencies | Chart: XY (or custom radar) | Training, certifications, SEI |  |
| 3. Experience and command | Object Table, newest first | Duty |  |
| 4. Performance | Object Table + Chart: XY trend | Evaluation |  |
| 5. Education and PME | Object Tables | Academic Education, Training, certifications |  |
| 6. Predictive and drivers | Property List | orbitAiFit: fit score, top drivers | Per canSeeAiItem (model score item) |
| 7. Narrative and SOI | Markdown + Property List | SOI and endorsement objects: SOI text, endorser, endorsement, unit stratification mix | "Context, not a score" note; endorser insights per canSeeAiItem |
| 8. Eligibility and freshness | Property List + Metric Cards | Airman/Guardian eligibility fields; source refresh times |  |
| Similar records (top 5) and possible billet fits (top 3) | Object List | findSimilarRecords output; orbitMatchProposal | Per canSeeAiItem (similar records item); link to Match Lab for Assignments roles only |
| AI summary: summary, strengths, considerations, check against source | Property List + Button | orbitAiSummary (approved text) | approveAiSummary; per canSeeAiItem (summary item) |
| Full record reader: SOI, commander comments, appraisals | Tabs of Markdown | Source text properties | Opening logs a RECORD\_OPEN event (logRecordOpen Action) |
| Panel chat: record thread and panel channel | Object List + Action form | orbitChatMessage | postChatMessage; pin and close by President; Recorder reads only |
| Scoring dock: 6.0 to 10.0 in half steps, keys 1 to 5, Shift +0.5, arrows; flag with reason; revise with reason; model and panel average after scoring | **Custom widget** | orbitScore, orbitAiFit, visibility settings | submitScore, reviseScore, flagRecord; non-voters see "View only" |

### Panel Oversight

The President's control page for the panel and the AI setting.

| Section | Widget | Data | Actions and visibility |
| --- | --- | --- | --- |
| AI visibility table: AI item, setting (On, After scoring, Off) | Object Table with inline Action | orbitAiVisibilitySetting for Selected board, 6 items | setAiVisibility; President edits, others view |
| Note: applies to every voter including the President; BMO Lead, Recorder, Admin always see all | Markdown |  |  |
| Panel progress: Voter, Scored, Average, Divergent (1.5 or more from the record's panel average) | Object Table from a Function | orbitScore |  |
| Re-votes and flags | Object Table | orbitBoardRecord where flagged | Row opens Panel Workspace |
| Record issues: choose record, issue text, owner Board Recorder | Action form + Object Table | orbitRecordIssue | reportRecordIssue; President |
| Data feeding this board: source freshness, packet exceptions | Metric Cards + Object Table | Source refresh times; orbitBoardRecord where packetComplete false |  |

### Scoring Audit

Score outliers and their adjudication.

| Section | Widget | Data | Actions and visibility |
| --- | --- | --- | --- |
| Rule: a score 1.5 or more from the panel average needs reconciliation | Markdown |  |  |
| Outlier table: ID, Record, DAFSC and unit, Score, Panel average, Model score, Gap | Object Table from a Function | orbitScore | Model score per canSeeAiItem |
| Adjudicate: reconciled value 6.0 to 10.0, rationale | Action form |  | adjudicateOutlier; President, BMO Lead |
| Rollback playbook: freeze scoring, identify records, revert, reopen for rescore | Stepper of Buttons |  | Decision needed (section 7) |

### Board Statistics & Roles

One board's population, pace, packets, schedule, and role rights, in three tabs.

| Section | Widget | Data | Actions and visibility |
| --- | --- | --- | --- |
| Header: start, lock gate, release, owner, population; board switch | Property List | orbitBoard | Buttons: lockPopulation, certifyOrderOfMerit, View docket |
| Tab 1 Overview: population and stage, scoring progress, packet completeness against the 95% gate, phase and milestones | Metric Cards | orbitBoard, orbitBoardRecord, orbitScore, orbitMilestone |  |
| Tab 1: five-stage funnel; source freshness; staffing and quorum (President, panelists, recorders) | Chart: XY + Object Table | orbitBoardRecord stage counts; orbitBoardSeat |  |
| Tab 2 Scoring: score histogram 6.0 to 10.0, spread, outliers, pace | Chart: XY + Object Table | orbitScore | **Hidden for Panelists until the board is Certified** |
| Tab 2: docket filter and table: ID, Name, Grade and DAFSC, Look status, Stage, Scores, Packet, Action | Filter List + Object Table | orbitBoardRecord |  |
| Tab 2: planned vs actual milestones; active risks and issues | Gantt or Object Table | orbitMilestone, orbitRiskIssue |  |
| Tab 3 Governance: role permission matrix | Markdown | Section 1 matrix |  |

## 4. Leadership views

Four pages that watch the whole portfolio; none of them scores.

### Command Center

Portfolio view of every board: phases, milestones, KPIs, risks.

| Section | Widget | Data | Actions and visibility |
| --- | --- | --- | --- |
| KPI cards: Active boards, Schedule on track, Packet completeness, Items needing action (open 30 days or more) | Metric Cards | orbitBoard, orbitMilestone, orbitBoardRecord, orbitRiskIssue | Each card opens Board Statistics, Operations Registers, or the exceptions list |
| Score strip: Scored, Pending, Flagged, averages | Metric Cards | orbitScore across boards |  |
| 8-phase workflow bar: Cycle stand-up, Solicitation and planning, Roster intake, Record prep and freeze, Record scoring, Order of Merit, Matching and placement, Results release and AAR | Button Group or Chart: XY | orbitBoard status counts | Click filters the page to one phase |
| Next milestones; open risks and issues | Object Tables | orbitMilestone, orbitRiskIssue | Link to Operations Registers |
| Status panels: stage gate, freshness, readiness, item age, cycles, schedule adherence, packet check | Metric Cards + Pie Chart | Same objects |  |
| KPI catalog K-01 to K-11: Phase, KPI, Live value, Numerator, Denominator, Timeframe, Data source, Owner, Drilldown | Object Table | orbitKpi | updateKpi; BMO Lead edits definitions; Print |
| Pipeline health cards | Metric Cards | Source refresh times | Link to HELIOS Command |
| Schedule projection: required release vs projected finish | Metric Card from a Function | orbitBoard, orbitMilestone |  |

### HELIOS Command

Data pipeline health: stage gates, failed loads, source freshness, readiness to lock.

| Section | Widget | Data | Actions and visibility |
| --- | --- | --- | --- |
| Cards: processed today, average processing time, stuck over 24 hours, failed loads, on track for lock | Metric Cards | orbitBoardRecord stage and timestamps; Envision dataset build status |  |
| Five-stage funnel: Ingested, Validated, Locked, Scoring, Finalized | Chart: XY | orbitBoardRecord stage counts |  |
| Failed loads list with retry | Object Table | Records with load errors | Retry becomes a re-run of generateBoardRecords; pipeline retries stay in Envision's own tools |
| Source freshness monitor: ARMS, MilPDS, MyVector, SURF, with thresholds and affected records | Metric Cards + Object Table | Data Source Dashboard refresh times | Decision needed: how freshness reaches Workshop (section 7) |
| Active cycle execution and staffing: lock date, readiness, at-risk packages, packet completeness, President, quorum, recorders, overdue actions | Metric Cards + Object Table | orbitBoard, orbitBoardSeat, orbitBoardRecord | lockPopulation, BMO Lead |

### Cross Analytics

Scoring fairness: calibration, endorser context, AI fit against the panel.

| Section | Widget | Data | Actions and visibility |
| --- | --- | --- | --- |
| Comparator, 2 to 4 records: Grade and DAFSC, AI fit, TIG and TAFCSD, top stratification, PME | Object Table + radar (custom widget or Chart: XY) | Airman/Guardian, Evaluation, orbitAiFit |  |
| Quadrant scatter: panel average vs AI fit (Consensus strong, Hidden talent, Model skeptic, Consensus weak) | Chart: XY scatter | orbitScore, orbitAiFit |  |
| Endorser and stratification insights: endorser's Top 3 share vs others; unit stratification mix | Pie Chart + Property List | SOI and endorsement objects | "Context, not a score" note |
| Panelist calibration: mean, spread, count per voter; normalized Order of Merit preview | Chart: XY + Object Table | orbitScore | "Preview only, never applied without BMO Lead approval" |

### Operations Registers

The Recorder's logs, in six tabs.

| Tab | Widget | Data | Actions and visibility |
| --- | --- | --- | --- |
| 1. Milestones, planned vs actual, late first: Board, Phase, Milestone, Owner, Planned, Actual, Status | Gantt or Object Table | orbitMilestone | updateMilestone; Recorder, BMO Lead |
| 2. Risk, issue and change log: ID and type, title, opened, suspense, owner, mitigation | Object Table | orbitRiskIssue (record issues from Panel Oversight land here) | updateRiskIssue |
| 3. Phase 8 AAR items: title, phase, owner, due date, lesson learned | Object List + Action form | orbitAarItem | addAarItem |
| 4. Cycle log: Board ID, cycle, start, lock, release, records | Object Table | orbitBoard |  |
| 5. Packet check: ID, Name, Eligibility, Documents, Complete, Exceptions | Object Table | orbitBoardRecord | CSV export only if the AO allows exports |
| 6. Results and placement: Record, Billet, Match score, Approved | Object Table | orbitMatchProposal where approved |  |

## 5. Assignments and talent views

Two pages after the Order of Merit; both rely most on custom widgets.

### Match Lab

Proposes record-to-billet matches; people approve or override.

| Section | Widget | Data | Actions and visibility |
| --- | --- | --- | --- |
| Header: matches, approved, machine-matched; Talent overlay toggle | Metric Cards + Button | orbitMatchProposal | Talent overlay shows Career Planner data to Assignments Officer only |
| Buttons: Promote scenario to proposal, Generate draft PSDM | Button Group |  | promoteScenario, draftPsdm; Assignments Officer |
| 4A Match board: Record (OoM rank), Billet, Location, Match score, Method, Fragility, Talent overlay, Approve or Override | Object Table with inline Actions | orbitMatchProposal, Position | approveMatch; overrideMatch (replacement record, reason 20 characters or more) |
| 4B Weight sliders and live rerank: OoM, SOI tags, skill fit, DAFSC and grade, stated preference, billet priority; moved, filled, preference gain | **Custom widget** | orbitMatchProposal, orbitMatchScenario | saveScenario |
| 4C Stable matching vs greedy by OoM: top-3 preference met, billets filled, blocking pairs | Custom widget | runMatch output | setMatchMode |
| 4D Sensitivity and fragility (plus or minus 10% on each weight) | Custom widget | Function output |  |
| 4E Near-fit finder: just outside the rules, gap, closing action | Object Table | Function output | "Not eligible as written; for human consideration only" |
| 4F Billet supply and cascade: depth per billet, effect if the primary declines | Object Table | Function output |  |
| Match explainability: score breakdown (OoM 60%, SOI tags 25%, DAFSC and grade 15%) and next competitor | Property List | orbitMatchProposal |  |
| Draft PSDM preview: copy, download audit package | Markdown | draftPsdm output | Export only if the AO allows exports |

### Career Planner N-Box (separate module)

Post-board talent view; never shown to the panel.

| Section | Widget | Data | Actions and visibility |
| --- | --- | --- | --- |
| Access wall for any other role | Module permissions |  | Talent marking on every talent object |
| Views: Roster cards, Loss modeler, Slices | Tabs |  |  |
| Slice filters: DAFSC, Grade, Look status, Readiness (now, 1 to 2 years, 3+ years), Risk of loss tier, Impact of loss tier | Filter List | Talent objects |  |
| Key talent roster with risk overlay | Object List (cards) | Talent objects |  |
| 3x3 N-Box: performance vs potential, cell drill to roster | **Custom widget** | Talent objects |  |
| Risk of loss by impact of loss matrix | Custom widget or Chart: XY | Talent objects |  |
| Advancement readiness horizons | Chart: XY | Talent objects |  |
| Loss calculator: replacement cost, time to productivity, risk index, impact, mitigation levers | Property List + custom widget | Cost model | Decision needed (section 7) |
| Impact loss simulation: remove a person, see capability and billet effects | Custom widget | Talent objects, Duty, Position |  |
| Career Field Manager note | Action form | orbitTalentNote | saveTalentNote; Career Planner |

## 6. Audit and admin views

Two pages that change most in Envision, because the platform already keeps the audit trail and manages access.

### DELTA Ledger

The audit trail of every action.

| Section | Widget | Data | Actions and visibility |
| --- | --- | --- | --- |
| Chain status | Markdown |  | Replaced: create-only events plus Envision's Action log; no hash chain to verify |
| Event type filter: score submit and revise, flag, summary sign-off, shuffle, match approve and override, scenario promote, PSDM export, role change, seat change, and the rest | Filter List | orbitDecisionEvent type |  |
| Audit trail: Entry ID, Timestamp, Actor and role, Target, Type, Summary | Object Table, newest first, paged | orbitDecisionEvent | President: own board only; Panelist, Assignments, HQ Viewer, Career Planner: own entries only (INTENT-002 policy); no summary shows a score value |
| Replay to an earlier point |  |  | Replaced by Envision object history |
| File canonicalizer (00SRT gate): Original name, Document type, Canonical name, Target node, Gate result, Reason; late files after lock listed first | Object Table + file upload + Action form | orbitCanonicalFile for Selected board | Carried over (ADR-010): documents are added at any stage, for example an updated SOI or evaluation. receiveFile and routeFile: BMO Lead, Recorder. acceptFile: BMO Lead only, reason required. The panel sees a file only once it is committed |

### Access Admin

Roles, board seating, access review, and diagnostics, in four tabs.

| Tab | Widget | Data | Actions and visibility |
| --- | --- | --- | --- |
| Diagnostics and repair: Check, Status, Finding, Repair | Object Table from a Function + Button | Checks over ORBIT objects: duplicate or out-of-range scores, records pointing to a missing board, matches pointing to a missing record or billet, more than one President, seat lists out of step with seats | Repairs never change a vote, match, or Order of Merit; reason required; resyncSeatedUserIds is the main repair |
| Roles: request a change (user, role, reason, temporary 24 hours) and decide it | Action form + Object Table | Envision group membership | Decision needed (section 7): Envision's own group requests or an orbitRoleRequest object |
| Board seating: Seat, Member, Action | Object Table + Action form | orbitBoardSeat for Selected board | seatMember, vacateSeat; Admin |
| Access review: who holds which role, last sign-in, denied attempts | Link out | Envision group administration and audit logs | Export for inspections from Envision, not ORBIT |
| Code changes and sign-in policy notes | Markdown |  | Code: web.git.mil review rules; sign-in: Envision identity |

### Failure Tests (ADR-009, approved by Maj Ruiz for EVAL-001; full MVP proposed)

One page that answers "how does ORBIT test for failure, and is anything failing now?" In the MVP scope. It reads existing objects and results; it adds no object type.

| Section | Widget | Data | Actions and visibility |
| --- | --- | --- | --- |
| Summary: counts of FAIL, WARN, PASS | Metric cards | Derived from the sections below | Admin, BMO Lead, President, Recorder |
| Build gates: Gate, Result, Recorded result | Object Table or Markdown | The three gates in AGENTS.md: repository checks, five-user policy tests, test-board walk-through; result recorded at each release | Read only; a failed gate is fixed and rerun from Gate 1 |
| Live health checks: Check, Status, Finding, Repair | Object Table from a Function + Button | Same checks as Access Admin diagnostics | resyncSeatedUserIds; Admin only; reason required; never changes a vote, match, or Order of Merit |
| Record and file gates: Gate, Target, Now, Result, Fix in | Object Table from a Function | Failed and stuck records, source freshness (decision 3), packet completeness against the 95% lock gate, staffing, incoming files by gate result, late files waiting, scores 1.5 or more points from the record average | Each row links to the page that fixes it |
| Decision guards: Guard, What it stops, Evidence | Object Table | Refused Actions from the platform's Action log: Admin decision attempts, page opens outside the role, AI summaries without a sign-off | Read only; no drill buttons on real data |
| Method sources | Markdown | Where each method came from | Read only |

The demo's drill buttons (try a vote as Admin, tamper test, inject a glitch) stay on the demo. In production the same guards are proven by Gate 2, the five-user policy tests.

## 7. What the screens add, and decisions

The screens need 7 object types and about 17 Actions beyond the Build Spec, plus 8 decisions on demo features that have no real data or change in Envision.

### Object types to add

| Object type | Holds | Used by |
| --- | --- | --- |
| orbitMilestone | Board, phase, milestone, owner, planned, actual, status | Command Center, Board Statistics, Operations Registers |
| orbitRiskIssue | Type (Risk, Issue, Change, Record issue), title, opened, suspense, owner, mitigation, escalated, optional record | Same three pages, Panel Oversight; replaces orbitRecordIssue |
| orbitAarItem | Title, phase, owner, due date, lesson learned | Operations Registers |
| orbitKpi | K-01 to K-11: phase, name, numerator, denominator, timeframe, source, owner | Command Center |
| orbitMatchScenario | Weights, method, saved by, promoted | Match Lab |
| orbitTalentNote | Person, note, author; talent marking | Career Planner |
| orbitCanonicalFile | A document added to a record: names, type, target node, gate result, received and accepted by, earlier version | DELTA Ledger, Failure Tests, Panel Workspace |

Also add **reviewOrder** (integer) to orbitBoardRecord for the shuffle.

### Actions to add

shuffleReviewOrder (BMO Lead, seed logged) · logRecordOpen · updateKpi · updateMilestone · updateRiskIssue · addAarItem · saveScenario · promoteScenario · draftPsdm · saveTalentNote · resyncSeatedUserIds (Admin repair) · approveAiSummary, flagRecord, postChatMessage and the rest already planned in INTENT-003.

### Decisions needed

| # | Demo feature | Question | Options |
| --- | --- | --- | --- |
| 1 | DELTA Ledger access | The screen gives the President, Panelist, Assignments, HQ Viewer and Career Planner some view; INTENT-002's event policy allows Admin, BMO Lead and Recorder only | Decided 28 Oct 2026, option B: audit groups see all; President sees own board; everyone else sees only their own entries. INTENT-002 updated |
| 2 | Rollback playbook | Freeze, identify, revert, reopen is drastic on a real board | An Action needing BMO Lead and President approval that voids a score batch and reopens scoring, or drop it |
| 3 | Source freshness | How refresh times reach Workshop | A Function reading dataset build times, or a link to the Data Source Dashboard |
| 4 | Career Planner data | Risk of loss, impact of loss, talent score, N-Box cell, readiness have no confirmed source | Find a real source in discovery, or leave the module out until one exists |
| 5 | Loss calculator dollars | Replacement cost model has no approved source | Drop, or use an approved DAF cost factor |
| 6 | Role change requests | Who handles them | Envision's own group request flow, or an orbitRoleRequest object |
| 7 | Exports | Packet check CSV, PSDM audit package | Allowed only with AO approval; otherwise view only |
| 8 | Field Guide link | The guide lives on the demo site, outside AFNET | Link out, or copy the permission matrix into a Markdown page |
| 9 | File canonicalizer | Earlier marked not carried over, on the view that Envision reads source systems directly | Decided 12 Nov 2026 (ADR-010): carried over. Documents are added at any stage. A file received after lock is always WARN and needs BMO Lead acceptance; certification is blocked while any WARN file is uncommitted. Open: where the files are stored in Envision, and how documents are screened for health information |
~~~~~~

## platforms/envision/mapping.yaml

SHA-256 (source): f50714844c63769c4423f124eb3e1257a5595c864ac63c2b998db46a390a50be
Verbatim: yes

~~~~~~text
# How spec/ entities and rules land in Envision (the DAF Foundry tenant). Only Envision-specific
# facts live in platforms/envision/.
version: "0.8.0"

identity:
  user_id: Envision User ID            # what voterId, userId, actorId store
  dod_id: arbiter:dod-id               # confirm vs geoaxis:dodid (INTENT-002 open item 4)
  groups: Envision groups orbit-<role id> (spec/permissions.yaml)

entities:
  Board: orbitBoard
  RosterRule: orbitRosterRule
  BoardSeat: orbitBoardSeat
  BoardRecord: orbitBoardRecord
  CanonicalFile: orbitCanonicalFile
  Score: orbitScore
  DecisionEvent: orbitDecisionEvent
  ChatMessage: orbitChatMessage
  AiVisibilitySetting: orbitAiVisibilitySetting
  AiSummary: orbitAiSummary
  AiFit: orbitAiFit
  MatchProposal: orbitMatchProposal
  MatchScenario: orbitMatchScenario
  RiskIssue: orbitRiskIssue
  Milestone: orbitMilestone
  AarItem: orbitAarItem
  Kpi: orbitKpi
  TalentNote: orbitTalentNote

external:
  Person: { object: Airman/Guardian, api_name: to-record }
  Education: { object: Academic Education, api_name: u0gjzvsc.academic-education }
  Duty: { object: Duty, api_name: u0gjzvsc.duty }
  Training: { object: Airman/Guardian Training, api_name: u0gjzvsc.airman-training }
  Decoration: { object: Decoration, api_name: to-record }

settings:
  edit_mode: By actions only
  marking: "Information: PII on the project folder; everything inherits it"
  actions: Function-backed (TypeScript Functions repository orbit-functions)
  security: Granular policies; operators "is equal to" and "is included in"; no related-object condition

tenant_facts_confirmed_2026_10_28:
  - Granular policy builder offers Current user and Property conditions only.
  - Operators available are "is equal to" and "is included in", against a Property or a Constant.
  - No related-object condition, so each object carries the fields its rule checks.
  - Current user attributes include User ID, Group IDs, Markings, arbiter:dod-id, geoaxis:dodid, arbiter:uic, arbiter:assignment.
  - AIP Assist has been wrong about features once; verify in the tenant before building on its answer.
~~~~~~

## platforms/envision/build-spec.md

SHA-256 (source): 05ff13b6e793a006a73b496beb84a356418bb01c8834aaa9edef9751c40b5cda
Verbatim: yes

~~~~~~text
# ORBIT Envision Build Spec

> Envision-specific design. Where it differs from INTENT-002, INTENT-002 wins. Where it describes Workshop pages, ADR-001 now applies: screens are the ORBIT React app; Workshop is a fallback only.

Oct 28, 2026 · Robert D. McMillan

ORBIT in Envision is built from existing DAF objects plus 12 new ORBIT object types, edited only through Actions, shown in Workshop, with AIP Logic for the AI. Nothing here uses fictional data: every property maps to a real Envision source.

| Area | What AIP Assist confirmed (28 Oct 2026) | ORBIT build choice |
| --- | --- | --- |
| People and records | An Airman/Guardian object exists, with linked Academic Education, Duty, Training, Decoration objects | Reuse them; ORBIT adds board objects that link to the person |
| Education | Academic Education object, fed by AFVEC and DCPDS/myBiz+; certifications likely in the DAF Learning Record (DAFLR); SEI likely in MilPDS data | Education lens reads from these; confirm fields in discovery |
| Screens | Workshop is the main app builder; custom React/TypeScript widgets can be embedded in Workshop | Workshop pages; ORBIT's richest screens move over as custom widgets |
| Edits and audit | Actions record who, when, which objects; objects keep history; create-only permissions give append-only logs | Every change is an Action; scores, decisions, chat, issues are create-only |
| Row-level security | Object security policies and Restricted Views | Board scoping by seat; scores hidden from other voters until certification |
| AI | AIP Logic can query objects, call an LLM, and apply Actions; output must be marked and controlled downstream | Proposed text plus a human Approve Action; President's visibility setting gates display |
| Testing | Branches, small governed subsets of real data, limited test boards | Test boards on real data, seated only by the ORBIT build team |
| PII and ATO | PII Request Portal; Envision's IL5/6 ATO and PIA cover apps that stay inside the platform | PII request first; short design note for the IA office |

## Object map

Every ORBIT object hangs off a Board Record, which links one Guardian to one board; the person's own data stays in the DAF objects on the left.

[Diagram in the source doc: ORBIT object map · 6 reused DAF types, 12 new ORBIT types]

## Existing DAF objects to reuse

ORBIT reads these objects and never edits them; the person's record stays in its source systems. Two linked objects are excluded outright because they carry health data.

| Object type | API name | ORBIT uses it for | Status |
| --- | --- | --- | --- |
| Airman/Guardian | to record | Grade, career field, DOR, time in grade, unit, component (USSF) | Confirmed exists |
| Academic Education | `u0gjzvsc.academic-education` | Degrees, discipline, PME completion (education lens) | Confirmed exists |
| Duty | `u0gjzvsc.duty` | Assignment history, duty titles, deployments (experience lens) | Confirmed exists |
| Airman/Guardian Training | `u0gjzvsc.airman-training` | Training completions, qualifications | Confirmed exists |
| Decoration | to record | Decorations on the record | Confirmed exists |
| Evaluation (OPR/EPR) | to find | Ratings, stratifications, narrative text | Search Ontology Manager |
| Unit | to find | Unit name, PAS, command | Search Ontology Manager |
| Position / Billet (UMD) | to find | Positions for Match Lab | Search Ontology Manager |
| SOI and endorsement (MyVector) | to find | SOI text, preferences, endorser, endorsement | Search Data Catalog |
| Certifications (DAFLR) | to find | Certifications | Search Data Catalog |
| SEI codes | to find | Special experience identifiers | Search MilPDS datasets |
| Airman/Guardian Medical Readiness | n/a | Excluded: health data never enters ORBIT | Do not link |
| Airmen/Guardian Fitness Test | n/a | Excluded: not a board input | Do not link |

## New ORBIT object types

Twelve object types, each with a generated writeback dataset and the edit setting "By actions only" (Datasources tab). Five are create-only: their Actions have Create object rules and no modify or delete rules, which makes them the audit trail the demo kept in the DELTA ledger.

| Object type | Primary key | Key properties | Links | Edit mode |
| --- | --- | --- | --- | --- |
| `orbitBoard` | boardId | name, boardType, status, startDate, lockDate, releaseDate, certifiedAt, certifiedBy, seatedUserIds | rosterRules, boardRecords, boardSeats, aiVisibilitySettings | Actions |
| `orbitRosterRule` | ruleId | boardId, grades, lookStatuses, yearGroup, careerFields, pmeReviewRule, signedBy, signedAt | board | Actions |
| `orbitBoardRecord` | boardRecordId | boardId, personId (DoD ID), rosterStatus, rosterReasons, stage, flagged, flagReason, seatedUserIds | board, Airman/Guardian, scores, chatMessages, aiSummary, aiFit | Actions |
| `orbitBoardSeat` | seatId | boardId, userId (Envision user ID), seatRole (President, Panelist, Recorder), seatedAt, vacatedAt | board | Actions |
| `orbitScore` | scoreId | boardRecordId, boardId, voterId (Envision user ID), value (6.0 to 10.0), boardCertified, revisionOf, revisionReason, createdAt | boardRecord, board | Create only (boardCertified set by certify) |
| `orbitDecisionEvent` | eventId | type, actorId, actorRole, targetId, summary, payload, createdAt | board, boardRecord | Create only |
| `orbitChatMessage` | messageId | boardId, channel (panel or boardRecordId), authorId, text, pinned, createdAt | board, boardRecord | Create only (pin and close by Action) |
| `orbitAiVisibilitySetting` | boardId + item | item (fit value, model score, summary, similar records, panel average, endorser insights), setting (On, After scoring, Off), setBy, setAt | board | Actions |
| `orbitAiSummary` | summaryId | boardRecordId, proposedText, sourcesCited, modelName, approvedText, approvedBy, approvedAt | boardRecord | Actions |
| `orbitAiFit` | fitId | boardRecordId, positionId, fitScore, topDrivers, modelName, createdAt | boardRecord, position | Create only |
| `orbitMatchProposal` | matchId | positionId, boardRecordId, score, method, approved, overrideReason, decidedBy | position, boardRecord | Actions |
| `orbitRecordIssue` | issueId | boardRecordId, issueText, owner, status, dueDate, reportedBy | boardRecord | Create only (status by Action) |

Permissions: ORBIT user groups get Viewer on every object type and dataset; only the identity Actions run as gets Editor. Roles are not ORBIT objects: they are eight Envision groups, managed through Envision's own group administration.

## Security rules

Four walls, each enforced by Envision itself, never by hiding a button. The granular security builder compares an object's own properties with the user's properties (User ID, Group IDs, markings) or a fixed value; it has no "related object exists" condition. So each object carries the facts its policy needs, and the Actions keep those facts current.

| Rule | Property the object carries | Granular policy (any condition) |
| --- | --- | --- |
| A user sees only boards they are seated on | `seatedUserIds` (array of Envision user IDs) on `orbitBoard` and `orbitBoardRecord` | Group IDs include BMO Lead, Recorder, or Admin; or User ID is in seatedUserIds |
| A voter sees only their own scores until certification | `voterId` (Envision user ID) and `boardCertified` (true or false) on `orbitScore` | Group IDs include President, BMO Lead, Recorder, or Admin; or User ID equals voterId; or boardCertified equals true |
| Talent and loss data never reach the panel | Talent marking on talent datasets and objects | Group IDs include CFM / Career Planner, Assignments Officer, or Admin |
| Health data never enters ORBIT | No link to Medical Readiness or Fitness Test | screenHealthText runs as a function rule in each Action that saves free text; a flag fails the Action |

Who keeps those properties current:

- `seatMember` and `vacateSeat` rewrite `seatedUserIds` on the board and its records (Function-backed). For large boards, a Pipeline Builder join of seats onto records does the same on each build.
- `certifyOrderOfMerit` sets `boardCertified` to true on every score of that board, at the same time as `certifiedAt` on the board.
- `voterId` and `userId` are always the Envision user ID, filled by the Action from the signed-in user, never typed. That is what the User ID condition compares against.

Check each policy before go-live with **Test policies** on the object type's Security tab: pick a panel member, a President, and a viewer, and confirm what each sees. All ORBIT folders and datasets carry the Information: PII marking, so anything derived from them inherits it.

**Confirmed in the tenant (28 Oct 2026):** the granular policy builder offers two condition bases only, Current user and Property; there is no related-object condition. The denormalized design above stands: each object carries `seatedUserIds` or `boardCertified`, kept current by the Actions. `voterId` and seat `userId` store the Envision user ID. **Current user attributes available:** User ID, Username, Group IDs, Group Names, Markings, Classifications, `arbiter:dod-id`, `geoaxis:dodid`, `arbiter:uic`, `arbiter:assignment`, `arbiter:access-level`, `pii-completion-date`, `cyber-completion-date`, plus name and organization attributes. Because the DoD ID is a user attribute, **no DoD ID bridge object is needed**: the Submit score Action blocks a voter whose `arbiter:dod-id` equals the record's DoD ID (conflict of interest). **Operators available:** is equal to, and is included in; each compares against a Property or a Constant value. **Seating rule:** Current user User ID *is included in* Property `seatedUserIds`. No per-board groups needed. Constant values (named people) are not used, since seating must change without editing the policy.

## Actions

Every Action also writes one `orbitDecisionEvent`. The six AIP Assist named as first builds lead the list; Function-backed means the rule needs code, not point-and-click.

| Action | Parameters | Rule enforced | Groups | Function-backed |
| --- | --- | --- | --- | --- |
| generateBoardRecords | boardId | Applies the board's roster rules to MilPDS data; sets rosterStatus and reasons | BMO Lead | Yes |
| lockPopulation | boardId | Packet completeness 95% or higher | BMO Lead | Yes |
| submitScore | boardRecordId, value | Seated voter; one score per voter per record; 6.0 to 10.0 in half steps | Panelist, Board President | Yes |
| reviseScore | scoreId, value, reason | Creates a new score linked by revisionOf; reason required | Panelist, Board President | Yes |
| flagRecord | boardRecordId, reason | Seated on that board; posts to the record thread | Panelist, Board President | No |
| callRevote | boardRecordId, reason | Flags the record and posts to its thread | Board President | No |
| postChatMessage | boardId, channel, text | Health-information screen passes; thread not closed | Panelist, Board President | Yes |
| pinMessage / closeThread | messageId or boardRecordId | Own board | Board President | No |
| setAiVisibility | boardId, item, setting | Own board; On, After scoring, or Off | Board President | No |
| approveAiSummary | summaryId, editedText | Copies proposed to approved; records approver | Panelist, Board President, BMO Lead | No |
| adjudicateOutlier | boardRecordId, decision, note | Reconcile, uphold, or escalate | Board President, BMO Lead | Yes |
| certifyOrderOfMerit | boardId | Every seated voter finished; sets certifiedAt (opens score visibility) | BMO Lead, Board President | Yes |
| runMatch | boardId, weights, method | Hard rules on career field and grade; writes proposals | Assignments Officer | Yes |
| approveMatch / overrideMatch | matchId, reason | Override reason of 20 characters or more | Assignments Officer | No |
| reportRecordIssue | boardRecordId, text | Text of 10 characters or more; owner Board Recorder | Board President | No |
| seatMember / vacateSeat | boardId, userId, seatRole | One President per board | ORBIT Admin | Yes |

## Workshop pages

One Workshop module per board workspace, with a page per ORBIT tool; standard widgets cover most pages, and three screens whose interaction Workshop cannot match move over as custom React widgets built from ORBIT's existing code.

| ORBIT screen | Workshop build | Custom widget |
| --- | --- | --- |
| Candidate Queue | Object table of `orbitBoardRecord`, filtered to the user's seated boards; roster panel from `orbitRosterRule` | No |
| Panel Workspace | Object view with tabs for the 8 lenses; full-text reader from linked SOI and evaluation objects; chat from `orbitChatMessage` | Yes: scoring dock (keyboard scoring, anti-anchoring reveal) |
| Panel Oversight | Settings table bound to `orbitAiVisibilitySetting`; progress chart from `orbitScore`; issue form | No |
| Scoring Audit | Outlier table from a Function over `orbitScore` | No |
| Cross Analytics | Charts over `orbitScore` and endorser data | No |
| Match Lab | Proposals table, approve and override buttons | Yes: weight sliders and sensitivity view |
| HELIOS Command | Data health from Envision's Data Source Dashboard and dataset freshness | No |
| Operations Registers | Object tables for milestones, issues, cycle log | No |
| DELTA Ledger | Object table of `orbitDecisionEvent`, plus Envision's Action log | No |
| Board Statistics | Metrics and charts per board | No |
| Career Planner N-Box | Separate module, readable only by talent groups | Yes: 3x3 N-Box grid |
| Access Admin | Envision group administration plus a seating page | No |
| Command Center | Portfolio page across boards | No |

Custom widgets are built with `@osdk/widget.client-react` on Vite, the same React and Vite stack ORBIT already uses; publish them as a widget set, then add them in Workshop with the Custom widget component and bind their inputs and events to Workshop variables and Actions.

## AIP Logic and the AI setting

Four functions; AI writes proposals, people approve, and a helper function decides what each voter may see under the President's setting.

| Function | Reads | Writes | Human step |
| --- | --- | --- | --- |
| summarizeRecord | Linked SOI, commander comments, evaluation narratives | `orbitAiSummary.proposedText` and sourcesCited (document and paragraph per line) | approveAiSummary Action |
| scoreFit | Record attributes, position requirements | `orbitAiFit` (fitScore, topDrivers) | Shown only; no decision rides on it |
| findSimilarRecords | Skills, experience, education on the same board | Top 5 boardRecordIds | Shown only |
| screenHealthText | Free text before save (chat, notes, issues) | Flag and reasons | Blocks the save when flagged |

**Visibility helper** `canSeeAiItem(boardRecord, item)`: returns true for non-voting groups; for voters reads the board's `orbitAiVisibilitySetting` for that item: On returns true, After scoring returns true only if an `orbitScore` exists with voterId = current user, Off returns false. Each Workshop AI widget binds its visibility to this helper.

**Defaults** (decision 28 Oct 2026): every item On; the Board President can set any item to After scoring or Off.

## PII access request

Done (28 Oct 2026): the ORBIT Gov Lead holds full PII access and an Envision workspace, so discovery and the build can start now. The justification below stays on file for the IA design note and for anyone added to the build team later.

**Justification to paste**

> ORBIT is a USSF selection-board application built in Envision on MilPDS, MyVector, MPES, ARMS, and education data. It runs boards end to end: roster, record review, scoring, audit, and matching, with every decision made by a person and logged. Scope: USSF officers and enlisted members eligible for the board cycles run by HQSF/S1 ETM/TMEB. Controls: Workshop front end only; board-scoped row-level security; voters cannot see other voters' scores until certification; create-only audit objects for scores and decisions; health data excluded; no PII export outside Envision without AO approval.

## Discovery checklist

Record schema only (names, keys, field names), never records. For each object type: API name, primary key, join key to the person, the fields ORBIT needs, and links; for each dataset: path or RID, source system, refresh cadence, grain, join key.

- [ ] Airman/Guardian: open in Object Explorer, View in Ontology; record API name and DoD ID property
- [ ] Academic Education: degree type, discipline, PME course and completion date
- [ ] Duty: grain (one row per assignment?), duty title, unit, dates, deployment flag
- [ ] Airman/Guardian Training and Decoration: fields for qualifications and awards
- [ ] Evaluation: search Ontology Manager for evaluation, OPR, EPR; is narrative text present?
- [ ] Unit and Position: search unit, position, billet, UMD
- [ ] Data Catalog: MyVector SOI, preferences, endorser, endorsement
- [ ] Data Catalog: AFVEC, Academic Education, PME, ILE, IDE, SDE
- [ ] Data Catalog: DAF Learning Record (DAFLR) for certifications
- [ ] Data Catalog: SEI, Special Experience Identifier
- [ ] Data Catalog: SURF; if absent, ORBIT builds the summary from MilPDS, MPES, and DAFLR objects
- [ ] Data Source Dashboard: refresh cadence for MilPDS, MyVector, MPES, ARMS
- [ ] Ontology Manager training completed
- [ ] PII training completed; sponsor and level decided; request submitted
- [ ] PMO email sent (React widget hosting, web.git.mil remote, approved LLMs for PII, ATO inheritance)

Paste the recorded schema back here, or to AIP Assist, which offered to turn it into exact property names and links.
~~~~~~

## platforms/envision/runbook.md

SHA-256 (source): f0938330ecdb26925a5fa1791f75df8509e8063955cecd1fe48375e6c11f30ce
Verbatim: yes

~~~~~~text
# ORBIT Envision Transfer Runbook

> Session-by-session prompts for your build AI (Gemini, Grok or ChatGPT inside AFNET, plus Envision's own AIP Assist for navigation). Phase D (screens) builds the ORBIT React app per ADR-001, and a security review phase sits before the pilot (see `security/`). Everything runs and stays inside AFNET; nothing is pasted into any outside chat. See `HANDOFF.md`.

Oct 28, 2026 · Robert D. McMillan

ORBIT moves into Envision through short sessions: each session has one prompt, one result, and a result recorded in the repo before the next. The demo at orbit.ncscdude.com stays live as the training sandbox and design reference.

## How each session works

One session, one result: your build AI (or AIP Assist) gives the clicks or the code inside Envision, you do and check the work, and the schema or settings are written into a repo file and committed, all inside AFNET.

1. Open your build AI (or a new AIP Assist chat) and paste the **session primer** first.
2. Paste the session prompt. Do one step at a time; confirm each before the next.
3. When the AI is unsure a feature exists, check it in the tenant before acting. AIP Assist was wrong once already (the related-object condition).
4. Record the result in the matching file under `discovery/` (Phase A) or in the intent and `spec/` (Phase B). Run `python scripts/guard.py`, then commit. No result leaves AFNET.
5. Tick the session in the tracker and update `STATE.md`.

| May come back out of Envision | Never comes back out |
| --- | --- |
| Object and property names, API names, types, link names | Any record value: names, DoD IDs, grades of real people, SOI or evaluation text |
| Dataset paths, source system, refresh cadence, grain | Screenshots that show records |
| Screenshots of settings, menus, error messages | Exports, downloads, query results |
| Function code and error text | Anything carrying the PII marking |

| Tool in Envision | Use it for |
| --- | --- |
| **AIP Assist** | Clicks in Ontology Manager, Object Explorer, Data Catalog, Workshop; platform questions |
| **AI assistant in Code Repositories** | Writing and fixing the TypeScript Functions and custom widgets |
| **Test policies** (Security tab) | Proving who sees what before anyone is seated |

## Session primer

Paste this first in every new AIP Assist chat, because each chat starts without memory of the last.

```
Context: I own an Envision project space for ORBIT, a USSF selection-board application for HQSF/S1 ETM/TMEB. I am moving it from a working prototype into Envision as a production, competitive board tool on AFNET. Business owner: Maj Nicholas Ruiz.

Rules for this build:
- Real connected data only. Never create sample, test, or fictional records.
- Health data never enters ORBIT: no links to Medical Readiness or Fitness Test.
- Every change is an Action; every decision is made by a person and logged.
- Object security uses granular policies. In this tenant the builder offers Current user and Property conditions only, with the operators "is equal to" and "is included in". There is no related-object condition.
- Front end is ORBIT's own React app on the data adapter (the OSDK), per ADR-001. Workshop pages are a fallback only if custom apps are not allowed.

How to help me: give exact clicks, one step at a time, and wait for me to confirm before the next step. If you are not sure a feature exists in this tenant, say so and tell me where to look instead of guessing.
```

## Phase A: Discovery (S1 to S5)

Five sessions that record schema only into `discovery/`; when they are done, your build AI finalizes the roster and packet-completeness rules in INTENT-002 before any build starts.

| Session | Goal | Bring back |
| --- | --- | --- |
| S1 | Airman/Guardian schema | Property table and link list |
| S2 | Evaluation, SOI and endorsement, Unit, Position | Object or dataset per item, join key to the person |
| S3 | Education: degrees, PME, certifications, SEI | Object or dataset per item, join key |
| S4 | Refresh cadence of the sources | Source, cadence, last refresh |
| S5 | INTENT-002 open items 1 to 6 | Answer or screenshot per item |

**S1 prompt**

```
Help me record the schema of the Airman/Guardian object type. Schema only: do not show me any records. Walk me to it in Ontology Manager. I need, for each property, the display name, API name, and type:
- primary key; the DoD ID property and its format (digits, length)
- grade, career field (DAFSC), date of rank, time in grade, total active service, year group, look status, component, unit, PAS
- any eligibility hold, pending action, waiver, or limitation code
Then list every link type on Airman/Guardian with the target object's API name.
```

**S2 prompt**

```
Search the Ontology, then the Data Catalog if needed, for where these live. Schema only, no records.
1. Officer and enlisted evaluations (OPR, EPR): period, ratings, stratification, rater, and whether narrative text is present
2. Statements of intent and endorsements from MyVector: SOI text, preference list, endorser, endorser ranking, endorsement text
3. Units: unit name, PAS, command
4. Manpower positions or billets (UMD, MPES): position ID, title, unit, required career field, grade range
For each: object type API name and primary key, or dataset path and source system; the key that joins it to Airman/Guardian; and grain (one row per what).
```

**S3 prompt**

```
Schema only. I already know Academic Education (u0gjzvsc.academic-education) and Airman/Guardian Training (u0gjzvsc.airman-training). Show me:
1. Academic Education fields for degree level, discipline, institution, completion date, and PME type and completion (ILE, IDE, SDE)
2. Where certifications live (DAF Learning Record, DAFLR)
3. Where special experience identifiers (SEI) live (MilPDS datasets)
4. Whether a single unified record summary (SURF) exists in Envision
For each: API name or dataset path, join key to the person, and the fields above.
```

**S4 prompt**

```
Walk me to the Data Source Dashboard. For MilPDS, MyVector, MPES, ARMS, AFVEC, and DAFLR, show me the refresh cadence and the last successful refresh of the datasets behind the objects we found. If a source is not in Envision, say so.
```

**S5 prompt** (paste INTENT-002 section 7 under it)

```
Here are six open items from my build file. For each, tell me whether the platform documentation settles it and how, or whether only my tenant can answer it, and the exact screen where I check it.
```

## Phase B: Foundation build (S6 to S11)

Six sessions that build INTENT-002 in order; paste the named INTENT-002 section under each prompt. Starts only after Phase A is back and INTENT-002 is updated.

| Session | Goal | Tool | Bring back |
| --- | --- | --- | --- |
| S6 | 8 ORBIT groups | AIP Assist | Group names created, or the PMO request sent |
| S7 | 12 object types and links | AIP Assist | Screenshot of each type's properties; any error text |
| S8 | Security policies and Test policies | AIP Assist | Test policies result per user (pass or fail, no records) |
| S9 | Functions repository and 9 Functions | Code Repositories AI | Repository checks result; error text |
| S10 | 9 Actions wired to the Functions | AIP Assist | Screenshot of each Action's rules and criteria |
| S11 | Test board walk-through, gates 1 to 3 | You plus a second reviewer | AC-1 to AC-14 pass or fail |

**S6 prompt**

```
Walk me through creating 8 groups for ORBIT, owned by me: orbit-admin, orbit-bmo-lead, orbit-board-president, orbit-panelist, orbit-board-recorder, orbit-assignments-officer, orbit-hq-viewer, orbit-career-planner. If my role cannot create groups, tell me and draft the request to the Envision PMO instead.
```

**S7 prompt** (paste INTENT-002 section 4)

```
Using the object types below, walk me through creating them in Ontology Manager in this order: orbitBoard, orbitRosterRule, orbitBoardSeat, orbitBoardRecord, orbitScore, orbitDecisionEvent, then the other six. For each: a new object type with no source data, writeback on, edit mode "By actions only", the properties and types listed, the primary key, a title property, and the Information: PII marking on its datasets. Do one type, wait for my confirmation, then the next. Last, create the links, including orbitBoardRecord.personId to the Airman/Guardian key. Do not link Medical Readiness or Fitness Test.
```

**S8 prompt** (paste INTENT-002 section 4, Security policies)

```
Walk me through setting object type permissions (Viewer for the 8 ORBIT groups, no Editor) and then each granular policy in the table, one object type at a time. Then walk me through Test policies on each type for five users: a seated Panelist, an unseated Panelist, a seated President, a BMO Lead, and an Admin. Tell me the expected result for each before I run it.
```

**S9 prompt** (paste into the AI assistant in Code Repositories, with INTENT-002 sections 2, 4 and 5)

```
Create a TypeScript Functions repository named orbit-functions. Write one Ontology edit Function per Action in section 5, following the rules in sections 2 and 4: actor IDs come from the signed-in user, never parameters; every Function also creates one orbitDecisionEvent; scores and decision events are only created, never edited, except seatedUserIds and boardCertified as stated. Use no outside packages. Write unit tests using structural values only (IDs and numbers, no names or person attributes). Show me each Function before committing.
```

**S10 prompt** (paste INTENT-002 section 5)

```
For each Function in orbit-functions, walk me through creating a Function-backed Action with the parameters and submission criteria in the table, one Action at a time. Grant each Action only to the groups named.
```

**S11:** pick a small, real upcoming board with Maj Ruiz's approval; seat only the build team; run INTENT-002 section 6 in order. No prompt: this is your check, not AIP's.

## Phases C to F

Each later phase gets its own INTENT and session prompts, written here once the phase before it passes its gates.

| Phase | INTENT | What gets built | AIP's part | Starts when |
| --- | --- | --- | --- | --- |
| C. Panel features | INTENT-003 | Chat, flag, re-vote, pin and close, AI visibility setting, report record issue, adjudicate outliers, certify Order of Merit, Match Lab Actions | Clicks for objects and Actions; Functions by the Code Repositories AI | Phase B gates pass |
| D. Workshop | INTENT-004 | One module per board workspace, a page per ORBIT tool; 3 custom widgets (scoring dock, Match Lab sliders, N-Box) | Workshop clicks; widget code by the Code Repositories AI | Phase C gates pass; PMO answers on custom widget hosting |
| E. AI | INTENT-005 | summarizeRecord, scoreFit, findSimilarRecords, screenHealthText, canSeeAiItem | AIP Logic setup clicks | PMO answers on approved models for PII |
| F. Pilot | Pilot plan | One real board run in ORBIT, with the current process run beside it as backup | None; people run the board | Phases C to E pass; Maj Ruiz approves |

**Widget code:** the 3 widgets come from the demo's React code with every fictional record stripped out. How the code gets into Envision (web.git.mil remote or upload) waits on the PMO's answer.

## Tracker

- [ ] PMO email sent (widget hosting, web.git.mil remote, approved models for PII, ATO inheritance)
- [ ] S1 Airman/Guardian schema
- [ ] S2 Evaluation, SOI, Unit, Position
- [ ] S3 Education, certifications, SEI
- [ ] S4 Refresh cadence
- [ ] S5 Open items 1 to 6
- [ ] INTENT-002 updated from Phase A
- [ ] S6 Groups
- [ ] S7 Object types and links
- [ ] S8 Policies and Test policies
- [ ] S9 Functions
- [ ] S10 Actions
- [ ] S11 Test board, gates 1 to 3
- [ ] Phase C: INTENT-003
- [ ] Phase D: INTENT-004
- [ ] Phase E: INTENT-005
- [ ] Phase F: Pilot board
~~~~~~

## platforms/envision/aip-assist-brief-and-pmo-email.md

SHA-256 (source): 387da4f8307411de0b5fabb0f81c2eb20f056451824d3a6d228c9e9071c1d1d5
Verbatim: NO: 1 email redacted; exported SHA-256 36f8dffba967e84b64b2530fe50863d83dec0affd5cc6ca2a2efca7b40531d5b

~~~~~~text
# PART A: Paste into AIP Assist (one message)

I am the owner of an Envision project space. I am moving ORBIT, a working selection-board app built outside Envision, into Envision. You offered to propose an Ontology mapping, Actions, and AIP patterns if I shared the main flows and entities. Here they are. Constraints: real connected data only (no test or fictional data), NIPR/AFNET, Workshop front end unless told otherwise, every decision made by a person and logged.

Please answer section by section. Where you cannot see my environment, tell me the exact place in Envision to look and what to record.

## 1. What ORBIT does
ORBIT runs USSF selection boards end to end: builds each board's roster from personnel data, lets a seated panel review full records and score them, audits scoring, certifies an Order of Merit, matches selectees to positions, and keeps an audit trail of every action. AI drafts summaries and fit values; people decide.

## 2. Main flows
| # | Flow | Steps |
|---|---|---|
| 1 | Build the board roster | Business owner sets roster rules per board (grade, career field, year group, look status, eligibility date) -> query personnel data -> records outside the rules or with eligibility holds go to BMO review -> BMO Lead locks the population |
| 2 | Panel review and scoring | Panel member opens a record (8 views: overview, skills, experience, evaluations, education, AI fit, statement of intent, eligibility) -> reads full SOI, commander comments, and evaluations -> discusses in a per-record thread or panel channel -> scores 6.0 to 10.0 in half steps -> may flag for discussion; Board President may call a re-vote |
| 3 | Audit and certify | Scores 1.5+ points from the record's panel average are flagged -> Board President reconciles, upholds, or escalates -> BMO Lead and Board President certify the Order of Merit |
| 4 | Match and place | Selectees ranked by Order of Merit are matched to positions (weighted score: Order of Merit 60%, SOI preference tags 25%, career field and grade fit 15%; hard rules on career field and grade) -> Assignments Officer approves or overrides with a reason -> draft results memo |
| 5 | Access and admin | Admin requests role changes, BMO-side approver approves (no one changes their own role) -> seats board members (one President per board) -> runs health checks and logged repairs; Admin never votes or decides |

## 3. Proposed objects (reuse DAF Ontology types where they exist)
| Object | Reuse or new | Key properties | Links |
|---|---|---|---|
| Guardian / Airman (person) | Reuse | DoD ID, grade, career field, DOR, time in grade, unit | to Board Record, Evaluation, Education, Assignment |
| Unit, Assignment, Evaluation, Education, Position | Reuse if present | as defined by DAF Ontology | to person |
| Board | New | board ID, name, type, status, start, lock, release dates | to Board Record, Board Seat, Roster Rule |
| Roster Rule | New | board ID, grades, look statuses, year group, PME review rule | to Board |
| Board Record (a person on a board) | New | board ID, person ID, roster status (included, BMO review, excluded) and reasons, stage, flagged, flag reason | to Board, person, Score, Chat Message |
| Board Seat | New | board ID, seat type (President, Panelist, Recorder), member | to Board, user |
| Score | New, create only | board record ID, voter, value, timestamp, revision reason | to Board Record |
| Decision Event (audit trail) | New, create only | type, actor, role, target, summary, payload, timestamp | to Board / Board Record |
| Chat Message | New, create only | board ID, channel (panel or record ID), author, text, pinned | to Board Record |
| AI Visibility Setting | New | board ID, item (fit value, model score, summary, similar records, panel average, endorser insights), setting (On, After scoring, Off) | to Board |
| AI Summary | New | board record ID, proposed text, approved text, sources cited, approver, approved time | to Board Record |
| Match Proposal | New | position ID, board record ID, score, method, approved, override reason | to Position, Board Record |
| Record Issue | New | board record ID, issue text, owner, status, due date | to Board Record |

## 4. Actions and who may run them
| Action | Roles allowed | Rule |
|---|---|---|
| Lock population | BMO Lead | Packet completeness 95% or higher |
| Submit score / revise score (reason) | Panelist, Board President | Seated on that board; one score per voter per record |
| Flag record / call re-vote (reason) | Panelist (flag); Board President (re-vote) | Seated on that board |
| Post chat message / pin / close thread | Panelist, Board President (post); President (pin, close); Recorder reads | Health information blocked |
| Set AI visibility | Board President | Own board only |
| Approve AI summary | Panelist, Board President, BMO Lead | Human sign-off logged |
| Adjudicate outlier | Board President, BMO Lead | Reason required |
| Certify Order of Merit | BMO Lead, Board President | All seated voters finished |
| Approve / override match | Assignments Officer | Override needs 20+ character reason |
| Report record issue | Board President | Goes to Recorder's issue log |
| Request role change / approve role change | Admin (request), BMO Lead (approve) | No self-changes; temporary access ends in 24 hours |
| Seat or vacate board member | Admin | One President per board |
| Run repair | Admin | Never changes a vote, match, or Order of Merit; reason required |

## 5. Roles (8 groups)
ORBIT Admin (sees all, repairs, never decides) · BMO Lead · Board President (votes plus oversight) · Panelist · Board Recorder · Assignments Officer · HQ Strategic Viewer (read only) · CFM / Career Planner. Panelists must not see other members' scores until the Order of Merit is certified. Career Planner talent data must never reach the panel.

## 6. AI behaviors (AIP Logic)
| Behavior | Input | Output | Control |
|---|---|---|---|
| Record summary | SOI, commander comments, evaluation narratives | 3 short paragraphs, strengths, considerations, each citing its source document | Written as proposed; person approves |
| Fit value | Record attributes vs position requirements | 0 to 100 with top drivers | Shown per President's setting |
| Similar records | Skill and experience attributes | Top 5 similar records on the board | Shown per President's setting |
| Health information screen | Free text (SOI, chat, notes) | Flag before save | Blocks the save |
Visibility: On by default; the Board President can set each item to After scoring (shown once that member scores the record) or Off.

## 7. Data fields needed (please name the datasets that usually hold each)
| Group | Fields |
|---|---|
| Personnel | DoD ID, name, grade, career field (DAFSC), DOR, time in grade, total service, look status, component (USSF), unit, PAS |
| Eligibility | eligibility for the board, holds or pending actions, waivers, limitation codes |
| Assignment history | duty titles, units, dates, deployments, joint tours, short tours |
| Evaluations | OPR/EPR periods, stratification, ratings, narrative text, rater |
| SOI and endorsement | SOI text, preference list (positions, locations, overseas willingness), endorser, endorser ranking, endorsement text |
| Education | academic degrees and discipline, PME type and completion (ILE, IDE, SDE), certifications, SEI codes |
| Training and qualifications | qualifications, badges, training completions |
| Positions | position ID, title, unit, required career field, grade range, priority |
| Record summary | single unified record summary (SURF), if held in Envision |
| Talent (non-panel use only) | gains and losses by career field and command |

## 8. My questions
1. Which existing DAF object types should I reuse for person, unit, assignment, evaluation, education, and position, and what are their API names and primary keys?
2. For section 7, which curated datasets in the Data Catalog typically hold each field group, and what search terms find them? Is SURF in Envision?
3. How do I stop a panel member from seeing other members' Score objects until certification: object security, markings, or a restricted view?
4. How do I scope every object and Action to the boards a user is seated on, without one group per board?
5. Which Actions need Function-backed logic (my guess: submit score, lock population, certify, run match, set AI visibility)?
6. How do I build the President's AI visibility setting in Workshop: conditional widget visibility from a setting object plus a function that checks whether this user has scored this record?
7. Can AIP Logic return a summary with citations to specific source paragraphs, write it as proposed, and wait for an Approve Action?
8. What does Workshop offer for threaded discussion, or should chat be its own create-only object?
9. How should I test Functions and Actions when only real data is allowed: restricted branches, a governed test copy, or something else?
10. What is the fastest path to get PII access approved for this project, and what goes in the justification?

# PART B: Email to the Envision PMO ([redacted: email])

Subject: ORBIT selection-board app in project space: 4 questions

I own an Envision project space and am building ORBIT, a USSF selection-board app, on MilPDS, MyVector, MPES, ARMS, and education data. Four questions before I build:
1. Can a custom React/TypeScript front end be hosted in Envision (OSDK, Developer Console, Slate, or custom widget), or must the UI be Workshop?
2. Can an Envision Code Repository use web.git.mil as its remote, and what is the release approval path?
3. Which LLMs are approved in AIP Logic for personnel PII and free-text evaluations, and does any data leave the enclave when they run?
4. Does an app like this inherit Envision's ATO and PIA, or what added documentation does my IA office need?
Thank you.
~~~~~~

## security/design-note.md

SHA-256 (source): b5d874bc14638280be4132d6d80a0fb8a71e835249b52ee068ea8a408811c5ac
Verbatim: yes

~~~~~~text
# Security design note (draft)

For the IA office. Starts in month one; its depth depends on where ORBIT is hosted.

| Host | Review |
|---|---|
| Inside Envision | Lighter: this note, registered as riding on Envision's IL5/6 ATO and PIA |
| Another accredited AFNET host | Fuller: ORBIT's own authority to operate, security package, code scans, privacy assessment |

## 1. Purpose and scope
ORBIT runs USSF selection boards end to end: roster, record review, scoring, audit, certification and matching. Every decision is made by a person and logged. Scope: USSF officers and enlisted members eligible for boards run by HQSF/S1 ETM/TMEB.

## 2. Data
| Category | Sources | Handling |
|---|---|---|
| PII and CUI | MilPDS, MyVector, ARMS / myEval, MPES, AFVEC, DAFLR | Read only from source systems; Information: PII marking |
| Health data | None | Excluded by design; free text screened before save |
| Board data ORBIT creates | Scores, decision events, chat, AI summaries, matches | Create-only where listed in `spec/data-model.yaml` |

## 3. Who sees what
See `spec/permissions.yaml` (pages) and `spec/security-rules.yaml` (rows). Enforced by the data platform, proven with five-user policy tests before anyone is seated.

## 4. Audit
Every Action writes one decision event in the same transaction; the platform also keeps its own Action log and object history. Event summaries never hold score values.

## 5. AI use
Models run on the platform only; no data leaves the enclave (PMO to confirm approved models). AI proposes, a person approves. The Board President controls visibility per board.

## 6. Open items
- [ ] PMO: hosting inside Envision or another AFNET host
- [ ] PMO: approved models for PII
- [ ] Privacy office: existing SORN and PIA coverage for board records
- [ ] Records manager: retention for scores, chat, events, results
- [ ] AO: exports allowed or view only
~~~~~~

## security/review-checklist.md

SHA-256 (source): 4f1d5e123b9260aa054b1dc04328a8546bf6afc05bad0db6d7a9ebe9fa18bc49
Verbatim: yes

~~~~~~text
# Security review checklist

Run before the pilot (Phase F). Each line needs evidence: a screenshot of a setting, a test result, or a signed document.

## Data
- [ ] No fictional, sample or seed records anywhere in the build (ADR-002)
- [ ] No link to Medical Readiness or Fitness Test
- [ ] Information: PII marking on the project; everything inherits it
- [ ] `scripts/guard.py` passes on the repo

## Access
- [ ] 8 groups exist; membership approved by the business owner
- [ ] Every rule in `spec/security-rules.yaml` passes the five-user test
- [ ] Panelists see only their own scores before certification
- [ ] Career Planner data unreachable from any panel role
- [ ] Admin cannot vote, edit a score, roster decision, match or Order of Merit

## Actions and audit
- [ ] Every Action writes exactly one decision event
- [ ] Scores and events are create-only (except listed fields)
- [ ] No score value appears in any event summary or payload
- [ ] Conflict-of-interest check blocks self-scoring
- [ ] Rollback needs both BMO Lead and President approval

## AI
- [ ] Models approved for PII; no data leaves the enclave
- [ ] Health-information screen blocks flagged free text
- [ ] Every summary needs a person's approval
- [ ] President's visibility setting works for all six AI items

## Paperwork
- [ ] Design note accepted by the IA office
- [ ] SORN and PIA coverage confirmed
- [ ] Records retention set
- [ ] Export decision from the AO
~~~~~~

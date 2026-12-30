# CR-EA-CAT-12 — Candidate Dossier Lifecycle, Owner Disposition and Audit Controls

**Status:** Implemented  
**Date:** 2026-12-30  
**Accountable catalogue owner:** Emmanuel A. Otchere  
**Depends on:** CR-EA-CAT-03; CR-EA-CAT-10; CR-EA-CAT-11

## 1. Objective

Make candidate dossier review and disposition auditable and machine-checkable. Establish a clear distinction between research intake, owner review, candidate-corpus acceptance and canonical admission. Strengthen the research-scope validator so a prior approval decision cannot continue authorizing work after suspension, withdrawal or expiry.

## 2. Candidate dossier lifecycle

Each dossier must declare an owner-review status:
- `pending`: no owner disposition has been made; the dossier remains under research or awaiting review.
- `completed`: an attributable owner disposition has been recorded with its rationale, review date, evidence reviewed and immutable decision reference.

Only the five CR-EA-CAT-03 dispositions are permitted:
- `accept-for-candidate-corpus`
- `return-for-evidence`
- `defer`
- `reject-out-of-scope`
- `duplicate-review`

A completed review must identify the reviewer, ISO review date, decision rationale, evidence keys actually reviewed, decision reference and any conditions/follow-up. Evidence keys must resolve to entries in that dossier's evidence register. If a later review supersedes an earlier one, retain the earlier decision in Git history and identify the superseded decision reference; do not overwrite or erase the audit trail.

## 3. Scope-status enforcement

A research scope must have both an approved decision and a status consistent with the date of the research activity. New work cannot proceed under a scope currently suspended, expired or withdrawn. Historical work may remain valid only where the dossier's research date is within the approved effective period and strictly precedes the recorded effective date of a later suspension, expiry or withdrawal. Non-approved status transitions must carry an ISO effective date. Missing or ambiguous transition dates fail closed.

Approved scopes must have explicit start and end dates; an unbounded "until" statement is insufficient. Research dates must not be future-dated. Dossier research activity must be covered by the permitted activities in the scope record.

## 4. Validator and tests

Add `scripts/check_candidate_governance.py` to validate review completeness, allowed dispositions, evidence-key references, date syntax, decision references and separation from canonical identity. Extend `scripts/check_research_scope.py` for scope status transitions, effective-period enforcement and permitted-activity binding. Run both in catalogue CI.

Provide automated tests for pending review, each allowed disposition, missing reviewer/date/rationale/reference, invalid evidence keys, non-approved current scope, valid historical activity before a status transition, expired effective period, future-dated research and unbounded approval periods. Tests must use synthetic fixtures only.

## 5. Governance boundaries

This CR:
- does not approve an actual enterprise scope or authorize research;
- does not create or populate candidate dossiers, batches or evidence;
- does not accept, reject or defer any real candidate;
- does not admit canonical entities or allocate IDs;
- does not confirm Party identity or authorize Actor, Stakeholder, EcosystemPlatform or Value Stream associations;
- does not change schemas, allocation rules, dependency pins or production integrations;
- preserves OTCHERE Inc as fictional/figurative illustration only.

Candidate-corpus acceptance remains a research disposition, not canonical admission. Canonical promotion, ID allocation, entity validation, duplicate resolution, release/versioning and downstream consumer qualification require a separate CR and explicit gates.

## 6. Acceptance criteria

- [x] CR-EA-CAT-11 is reconciled to its merged implementation and successful post-merge run #26.
- [x] Candidate dossier template distinguishes pending and completed owner review and captures attributable decision evidence.
- [x] Candidate disposition validator enforces all five CR-EA-CAT-03 dispositions and required audit fields.
- [x] Evidence-reviewed keys must resolve to dossier evidence-register keys.
- [x] Research-scope validator rejects non-approved current scopes for new work and validates historical activity against effective transition dates.
- [x] Approved scope periods require explicit start and end dates; future research dates are rejected.
- [x] Permitted research activity is checked against the approved scope.
- [x] Automated synthetic tests cover positive, negative, historical and boundary cases.
- [x] Both validators and tests run in catalogue CI.
- [x] `CATALOG.yaml` remains empty; no actual scope, batch, candidate or canonical record is introduced.
- [x] Allocation and catalogue conformance workflows pass.

## 7. Implementation record

Implemented via PR #12 and merged to `main` in commit `9695ab4c78d89a19589c1980da5700c01e66ef2f` on 2026-12-30. Post-merge `validate-catalogue` run #36 completed successfully, including the candidate lifecycle validator, synthetic candidate-governance tests, research-scope authorization/evidence validation, generated-index verification and empty-catalogue conformance. Post-merge `validate-allocation` run #36 also completed successfully against the pinned OpenDEAM v0.9.5 release. `CATALOG.yaml` remains empty. No actual enterprise scope, batch, candidate, evidence record or canonical entity was introduced. This CR establishes review-integrity controls only; it does not authorize candidate research or canonical admission.

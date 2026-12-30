# CR-EA-CAT-23 — Post-Merge Reconciliation of CR-EA-CAT-22 and Identity-Gate Status

**Status:** Proposed; implementation submitted in PR #26  
**Date:** 2026-12-30  
**Accountable catalogue owner:** Emmanuel A. Otchere  
**Depends on:** CR-EA-CAT-16; CR-EA-CAT-17; CR-EA-CAT-18; CR-EA-CAT-19; CR-EA-CAT-21; CR-EA-CAT-22

## 1. Objective

Reconcile the merged CR-EA-CAT-22 implementation against the exact PR merge commit and post-merge workflow runs; close its implementation record; make the batch's completed initial owner review distinct from its still-open evidence follow-ups; and record the current upstream identity-contract dependency without treating a proposal as ratification.

## 2. CR-EA-CAT-22 merge verification

PR #25 merged to `main` at `b2cb6b8d1b98668e33a3e0eb26827eac69f7fd72` on 2026-12-30. The main branch was verified to point to this exact commit.

PR-head validation at `c54c983bb6590a4f6d335eee6ad826aca5f6c303`:
- `validate-catalogue` run #52713920377 — passed.
- `validate-allocation` run #52713921189 — passed.

Post-merge validation against the exact merge commit:
- `validate-catalogue` run #52715754332 — passed.
- `validate-allocation` run #52715755162 — passed.

The validator correction for batch-scoped evidence keys and its positive/negative regression tests are included in the merged commit.

## 3. Owner disposition and batch-state reconciliation

The three accountable owner dispositions recorded under CR-EA-CAT-22 remain:
- C001 — `accept-for-candidate-corpus`, bounded solely to April 2024 GPA supplier expenditure to ARCADIS (UK) LIMITED; not framework-counterparty attribution.
- C002 — `return-for-evidence`, pending authoritative evidence identifying the TCS contracting and/or delivering legal entity for the specific NHS Supply Chain engagement.
- C003 — `defer`, pending authoritative evidence of actual service commencement, delivery, customer acceptance, payment or other actual exchange.

The batch manifest now records owner review as completed, while the batch itself remains open for C002 and C003 evidence follow-up. This is not a full batch closure and does not reopen or alter C001's bounded disposition.

## 4. CR-EA-CAT-16 verification and current upstream identity dependency

CR-EA-CAT-16's read-only verification criteria are complete. The catalogue correctly distinguishes OpenDEAM entity-type allocation from canonical entity-instance ID allocation and records that the pinned DEA Metamodel 1.0.0 schema provides a lexical constraint, not an allocation algorithm or namespace/collision authority.

The upstream metamodel now contains CR-MET-032, *Canonical Identifier Taxonomy, Namespace and Instance Identity*, at [the proposed change request](https://github.com/technehub-labs/dea-metamodel/blob/main/change-requests/CR-MET-032-canonical-identifier-taxonomy-namespace-and-instance-identity.md). It is currently proposed, not ratified. It addresses the identity taxonomy, syntax and namespace, entity-instance allocation, relationship-instance identity, immutability and compatibility. CR-MET-031's accepted interoperability model governs source-scoped external identifiers and reconciliation; it does not itself settle canonical OpenDEA instance-ID allocation.

Therefore, the CR-EA-CAT-16 canonical identity gate remains active. No canonical EcosystemActor ID may be minted, reserved, predicted or published until the upstream identity contract is ratified, implemented and released, the catalogue pins that approved release, and the consumer contract is revalidated. No local hash, slug, sequence, UUID/ULID or fallback namespace is authorized.

## 5. Governance boundaries

- Candidate-corpus acceptance remains distinct from canonical admission.
- No canonical entity record or instance ID is created.
- No Party/DigitalIdentity resolution or cross-catalogue relationship is inferred.
- No catalogue dependency pin, schema, allocation, lifecycle or production write-path change is made.
- C002 and C003 remain open evidence follow-ups; the initial owner review is complete.
- `CATALOG.yaml` remains empty.

## 6. Acceptance criteria

- [ ] PR #25 merge commit and exact main pointer are recorded.
- [ ] Both PR-head validation workflows and both exact-merge post-merge workflows are recorded as passed.
- [ ] CR-EA-CAT-22 status and implementation record are reconciled.
- [ ] Batch manifest records completed owner review and outstanding C002/C003 evidence follow-up.
- [ ] CR-EA-CAT-16 read-only verification is marked complete without lifting the identity gate.
- [ ] Proposed CR-MET-032 is referenced accurately as proposed, not accepted.
- [ ] `CATALOG.yaml` remains empty; no canonical IDs or records are created.
- [ ] Catalogue and allocation workflows pass on the PR head and exact merge commit.

## 7. Implementation record

Submitted for review in [PR #26](https://github.com/technehub-labs/dea-catalog-ecosystem-actors/pull/26). Merge SHA and post-merge workflow evidence will be added after merge.

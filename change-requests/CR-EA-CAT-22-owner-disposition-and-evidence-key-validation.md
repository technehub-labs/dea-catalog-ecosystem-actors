# CR-EA-CAT-22 — EA-PUBLIC-BATCH-001 Owner Dispositions and Evidence-Key Validation

**Status:** Implemented and merged via PR #25  
**Date:** 2026-12-30  
**Accountable catalogue owner:** Emmanuel A. Otchere  
**Depends on:** CR-EA-CAT-03; CR-EA-CAT-12; CR-EA-CAT-15; CR-EA-CAT-16; CR-EA-CAT-17; CR-EA-CAT-21

## 1. Objective

Record attributable owner dispositions for the three dossiers in EA-PUBLIC-BATCH-001, preserve the distinction between candidate-corpus disposition and canonical admission, and correct a validator defect that prevented dossier-specific evidence keys from resolving during completed owner review.

## 2. Owner dispositions

The accountable catalogue owner reviewed the evidence and limitations recorded in each dossier on 2026-12-30. The decision reference for each disposition is PR #25; the evidence keys reviewed are listed in the dossier's completed Owner review block.

### C001 — ARCADIS (UK) LIMITED / Government Property Agency

**Disposition:** `accept-for-candidate-corpus`

Accept only the evidenced GPA supplier-expenditure relationship to ARCADIS (UK) LIMITED (Companies House 01093549). The Cabinet Office April 2024 expenditure dataset identifies the legal entity as a GPA payee, and Companies House confirms its legal identity. The separate GPA announcement establishes an Arcadis-brand framework appointment but does not establish that ARCADIS (UK) LIMITED was the contracting entity, nor that the expenditure lines map to that framework. The disposition is bounded to the April 2024 supplier-expenditure evidence and does not assert current operational status or framework counterparty identity.

### C002 — Tata Consultancy Services / Supply Chain Coordination Limited (SCCL)

**Disposition:** `return-for-evidence`

The NHS Supply Chain customer-side statement and TCS supplier-side statement corroborate the five-year services engagement. SCCL's official statement and Companies House record identify the legal entity behind the NHS Supply Chain procurement operation, but do not establish that SCCL executed the specific TCS agreement. The TCS contracting/delivering legal person remains unresolved among multiple corporate presences. Return for authoritative public evidence connecting the specific agreement to the contracting and/or delivering TCS legal entity. Do not infer the parent, UK establishment or UK subsidiary.

### C003 — Exponential-e Limited / Havant Borough Council

**Disposition:** `defer`

Official procurement records establish supplier selection and awarded contract relationships, and Companies House confirms Exponential-e Limited's identity. However, the records reviewed do not establish actual service commencement, delivery, customer acceptance or payment. An awarded contract whose term includes the research date is not, by itself, proof that the proposed inbound service exchange has occurred. Revisit when authoritative evidence establishes actual exchange, while keeping the wider ICT infrastructure/security procurement distinct from the separate network-connectivity call-off.

## 3. Evidence-key validator correction

The candidate-governance validator previously extracted only keys beginning `E-`, while the actual public research dossiers use batch-scoped keys such as `C001-S01`, `C002-S06` and `C003-S03`. Pending dossiers bypassed the completed-review evidence-resolution check, so the mismatch was not exposed by the prior empty/pending review state.

Correct the parser to recognize the dossier's evidence-key token in the first column of its evidence register, regardless of whether the key uses the synthetic `E-01` form or a batch dossier prefix. Add tests proving that valid C001-style keys resolve and unknown C001-style keys fail. This change validates references only; it does not alter evidence grades or dispositions.

## 4. CR-EA-CAT-21 implementation reconciliation

CR-EA-CAT-21 was implemented by PR #24 and merged at `5ada2b23143fd032a814e0f3e8a4cf2d6bc15d44`. Its change record had remained marked proposed despite the merge. Reconcile its status, acceptance checklist and implementation record with the exact merge commit and post-merge workflow evidence:
- `validate-catalogue` run #52712495326 — passed.
- `validate-allocation` run #52712496552 — passed.

## 5. Governance boundaries

- Candidate-corpus acceptance is not canonical admission.
- No canonical EcosystemActor record, canonical ID or entity YAML is created.
- No Party/DigitalIdentity resolution, Actor/Stakeholder/EcosystemPlatform association or Value Stream mapping is asserted.
- No dependency pin, schema, allocation or lifecycle change is made.
- CR-EA-CAT-16 remains a hard prerequisite for canonical instance-ID generation and publication.
- C002 remains returned for evidence; C003 remains deferred; neither is accepted into the candidate corpus.
- The canonical catalogue and `CATALOG.yaml` entity counts remain empty.

## 6. Acceptance criteria

- [x] C001 has a completed, attributable `accept-for-candidate-corpus` disposition bounded to the GPA supplier-expenditure evidence.
- [x] C002 has a completed, attributable `return-for-evidence` disposition with an explicit TCS legal-entity evidence requirement.
- [x] C003 has a completed, attributable `defer` disposition with an explicit actual-exchange evidence trigger.
- [x] Each completed review records reviewer, date, rationale, evidence keys, immutable decision reference and supersession state.
- [x] Candidate-governance validation recognizes dossier-specific evidence keys and rejects unknown keys.
- [x] Automated tests cover valid and invalid batch-scoped evidence-key references.
- [x] EA-PUBLIC-BATCH-001 inventory and summary reflect the three dispositions.
- [x] CR-EA-CAT-21 status, checklist and implementation record are reconciled to PR #24 and its exact post-merge runs.
- [x] `CATALOG.yaml` remains empty; no canonical IDs or entity records are created.
- [x] Catalogue and allocation workflows pass on the PR head and exact merge commit.

## 7. Implementation record

Implemented via [PR #25](https://github.com/technehub-labs/dea-catalog-ecosystem-actors/pull/25), merged to `main` at `b2cb6b8d1b98668e33a3e0eb26827eac69f7fd72` on 2026-12-30. The PR head `c54c983bb6590a4f6d335eee6ad826aca5f6c303` passed `validate-catalogue` run #52713920377 and `validate-allocation` run #52713921189. Post-merge validation against the exact merge commit passed: `validate-catalogue` run #52715754332 and `validate-allocation` run #52715755162. `CATALOG.yaml` remains empty.

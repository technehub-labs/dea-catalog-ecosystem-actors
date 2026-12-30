# CR-EA-CAT-18 — First Public-Source Research Batch and Programme-State Reconciliation

**Status:** Implemented and merged via PR #20  
**Date:** 2026-12-30  
**Accountable catalogue owner:** Emmanuel A. Otchere  
**Depends on:** CR-EA-CAT-03; CR-EA-CAT-12; CR-EA-CAT-15; CR-EA-CAT-16; CR-EA-CAT-17

## 1. Objective

Reconcile the post-merge status of CR-EA-CAT-17 and establish the first bounded evidence batch under EA-PUBLIC-RESEARCH-001. The batch demonstrates relationship-centred research across multiple real reference enterprises, preserves unresolved legal-entity questions, and does not promote candidates to canonical records.

## 2. Authorization and temporal boundary

Research is conducted under the active public-source-independent programme EA-PUBLIC-RESEARCH-001 (version 1.0.0), effective 2026-12-30 through 2027-12-30, subject to programme status and permitted source classes. Only lawfully accessible public sources are used. No enterprise authorization or endorsement is implied. No CR-EA-CAT-10 restricted/non-public evidence is used.

The batch records its source retrieval date as 2026-12-30. The programme and CR17 merge SHA are recorded in the batch manifest. OTCHERE Inc is excluded as a real-world subject.

## 3. Batch scope and method

Batch: `EA-PUBLIC-BATCH-001`.

The bounded discovery scope covers publicly evidenced supplier/service-provider relationships with two actual reference enterprises:
- Government Property Agency (GPA), United Kingdom.
- NHS Supply Chain, United Kingdom.

The batch uses official customer/authority announcements, public government expenditure data, official corporate registry records and supplier-side public statements. Each candidate dossier identifies a separate reference-enterprise relationship, records the source claim and its exact limitation, and assesses corporate identity separately from the relationship claim.

This batch is a bounded demonstration and not a complete census of either enterprise's ecosystem.

## 4. Research findings and disposition posture

- `EA-PUB-001-C001`: Arcadis (UK) Limited relative to the Government Property Agency. The GPA's published award announcement names Arcadis among the appointed three-year professional-services suppliers; Cabinet Office public expenditure data separately identifies Arcadis (UK) Ltd in GPA workplace-project expenditure; Companies House confirms the UK legal entity. Evidence is graded E3 for the bounded supplier relationship. The dossier remains pending accountable owner review.
- `EA-PUB-001-C002`: Tata Consultancy Services (TCS) relative to NHS Supply Chain. NHS Supply Chain publicly describes a five-year partnership and TCS service delivery; TCS independently reports selection for the same five-year NHS Supply Chain engagement. The relationship is graded E2. The legal contracting/delivering entity is not identified by those relationship sources; Companies House records multiple TCS UK legal presences. The dossier is therefore not eligible for candidate-corpus acceptance until the specific contracting/delivering entity is evidenced. No subsidiary or branch is inferred.

No candidate disposition is made by this CR. Owner review remains pending. Candidate research keys are batch-local and are not canonical IDs.

## 5. Programme-state reconciliation

CR-EA-CAT-17 merged via PR #19 at `13affebed5d36c4184334c51f966bc43f848fcae`. Both post-merge workflows passed against that exact commit:
- `validate-catalogue`: run #52701924951.
- `validate-allocation`: run #52701925364.

This CR corrects the stale proposal-state wording in the CR-EA-CAT-17 implementation record, the catalogue README and the programme authorization reference. It does not change programme scope, effective dates, source restrictions or the canonical admission gates.

## 6. Explicit exclusions

This CR does not:
- make any CR-EA-CAT-03 owner disposition;
- accept a candidate into the candidate corpus;
- create or modify `CATALOG.yaml`, entity YAML, schemas, dependency pins or allocation rules;
- mint, reserve or infer canonical IDs;
- resolve Party/DigitalIdentity identity or corporate-group ambiguity by inference;
- authorize Actor, Stakeholder, EcosystemPlatform or Value Stream associations;
- authorize migration, cutover, runtime resolution or production writes;
- use restricted, confidential, credentialed or non-public evidence.

CR-EA-CAT-16 remains a hard prerequisite for canonical instance identity. No local instance-ID generation is introduced.

## 7. Acceptance criteria

- [x] CR-EA-CAT-17 is recorded as merged/ratified with exact merge SHA and successful post-merge workflow references.
- [ ] Programme authorization reference no longer says it is subject to merge.
- [ ] Catalogue README accurately describes the effective public-source programme and current candidate/canonical posture.
- [ ] Batch manifest binds to the active programme and exact programme commit.
- [ ] Each dossier identifies a real reference enterprise, external-party candidate, specific exchange, direction, temporal status and evidence limitations.
- [ ] E0–E3 grading and independence reasoning are explicit.
- [ ] TCS legal-entity ambiguity is preserved and blocks corpus acceptance pending evidence.
- [ ] Candidate owner dispositions remain pending; no acceptance is implied.
- [ ] CATALOG remains empty and no canonical ID is minted.
- [ ] Both catalogue and allocation workflows pass.

## 8. Implementation record

Implemented by [PR #20](https://github.com/technehub-labs/dea-catalog-ecosystem-actors/pull/20), merged to `main` at `9cfedacaf8e3d4392225432aab21d8ef4b079ade` on 2026-12-30. Post-merge `validate-catalogue` run [#52703527605](https://github.com/technehub-labs/dea-catalog-ecosystem-actors/actions/runs/52703527605) and `validate-allocation` run [#52703528178](https://github.com/technehub-labs/dea-catalog-ecosystem-actors/actions/runs/52703528178) both passed against the exact merge commit. The two dossiers remain research artifacts with owner disposition pending. `CATALOG.yaml` remains empty. CR-EA-CAT-16 continues to block canonical instance-ID generation and publication.

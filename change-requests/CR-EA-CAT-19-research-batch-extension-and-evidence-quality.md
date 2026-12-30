# CR-EA-CAT-19 — Research Batch Extension and Evidence-Quality Controls

**Status:** Implemented and merged via PR #21  
**Date:** 2026-12-30  
**Accountable catalogue owner:** Emmanuel A. Otchere  
**Depends on:** CR-EA-CAT-03; CR-EA-CAT-12; CR-EA-CAT-15; CR-EA-CAT-16; CR-EA-CAT-17; CR-EA-CAT-18

## 1. Objective

Extend the first public-source research batch with a third real reference enterprise and a legally identified external supplier. Reconcile CR-EA-CAT-18's implementation record with its PR #20 merge and post-merge workflow evidence. Preserve owner-disposition and canonical-admission boundaries.

## 2. Authorization

Research uses only lawfully accessible public sources under EA-PUBLIC-RESEARCH-001 v1.0.0, effective 2026-12-30 through 2027-12-30, established by CR-EA-CAT-17 at merge commit `13affebed5d36c4184334c51f966bc43f848fcae`. No CR-EA-CAT-10 restricted or non-public evidence is used. The retrieval date is 2026-12-30. OTCHERE Inc is excluded as a real-world subject.

## 3. Batch extension

Add `EA-PUB-001-C003` to `EA-PUBLIC-BATCH-001`:

- External party candidate: **Exponential-e Limited**, Companies House company 04499567.
- Reference enterprise: **Havant Borough Council**, United Kingdom.
- Relationship: supplier of ICT infrastructure and security services under the Council's procurement decision and a separately evidenced IT networking services call-off.
- Evidence: (a) the Council's 16 October 2024 committee report records Exponential-e Ltd as the recommended supplier, the award decision, service scope, term structure and planned onboarding; (b) the official Contracts Finder award notice identifies Exponential-e Limited, company 04499567, as the sole supplier for a £194,000 IT networking services contract running 8 April 2025 to 7 April 2029; (c) Companies House confirms the exact legal entity is active.
- Proposed actor kind: supplier.
- Proposed exchange direction: inbound services to Havant Borough Council. No payment flow is asserted from the award value alone.
- Evidence grade: E3 for the existence of the awarded supplier relationships and legal-entity attribution. Service quality, actual delivery milestones and performance are not independently audited.
- Temporal status: the separate network-connectivity call-off has a published contract period ending 7 April 2029 and is marked as an awarded contract in Contracts Finder. This supports a contractually current relationship at retrieval, but does not establish service performance or the status of the separate wider ICT infrastructure/security agreement.
- Owner disposition: pending. This CR does not accept the candidate into the candidate corpus.

## 4. Evidence interpretation and limitations

The council committee report is the primary reference-enterprise source for the wider ICT infrastructure/security procurement. Contracts Finder is an official procurement record for a distinct network-connectivity call-off and identifies the supplier legal entity by company number. Companies House independently verifies that legal entity. Do not conflate the two contracts or infer that one contract's value, term or performance applies to the other.

C001 Arcadis/GPA remains E3 with a disclosed gap between the Arcadis brand in the award notice and the exact legal contracting entity. C002 TCS/NHS Supply Chain remains E2 with contracting/delivering legal entity unresolved. Neither is upgraded or accepted by this CR.

## 5. CR-EA-CAT-18 implementation reconciliation

CR-EA-CAT-18 was implemented by PR #20, merged to `main` at `9cfedacaf8e3d4392225432aab21d8ef4b079ade` on 2026-12-30. Both post-merge workflows passed against that exact SHA:
- `validate-catalogue`: run #52703527605.
- `validate-allocation`: run #52703528178.

The CR-EA-CAT-18 change record is updated to reflect its implemented/merged status and exact validation evidence. The batch index and manifest are extended to include C003. No programme scope, validity dates, source restrictions or admission criteria are changed.

## 6. Explicit exclusions

This CR does not:
- make owner dispositions for C001, C002 or C003;
- accept any dossier into the candidate corpus;
- create or modify `CATALOG.yaml`, canonical entity YAML, schemas, allocation rules or dependency pins;
- mint, reserve or infer canonical IDs;
- resolve C002's TCS contracting entity or C001's Arcadis legal contracting entity;
- infer Party/DigitalIdentity, Actor, Stakeholder, EcosystemPlatform or Value Stream associations;
- authorize migration, cutover, runtime resolution or production writes;
- use restricted, confidential, credentialed or non-public evidence.

CR-EA-CAT-16 remains a hard prerequisite for canonical instance identity. No local instance-ID generation is introduced.

## 7. Acceptance criteria

- [x] CR-EA-CAT-18 implementation record identifies PR #20, exact merge SHA and successful post-merge workflow runs.
- [x] Batch index and manifest identify three dossiers across three real reference enterprises.
- [x] C003 names the exact external legal entity and actual reference enterprise.
- [x] C003 distinguishes the broader ICT infrastructure/security award from the separate networking call-off.
- [x] C003 evidence grade, temporal status and limitations are explicit.
- [x] C001 and C002 limitations remain intact; no unsupported identity resolution is introduced.
- [x] All three owner dispositions remain pending; no candidate-corpus acceptance is implied.
- [x] CATALOG remains empty and no canonical ID is minted.
- [x] Both catalogue and allocation workflows pass against the PR head and merge commit.

## 8. Implementation record

Implemented by [PR #21](https://github.com/technehub-labs/dea-catalog-ecosystem-actors/pull/21), merged to `main` at `cf9f8f03806d18619de06a8d52899f43ebc487b1` on 2026-12-30. Post-merge `validate-catalogue` run [#52707195751](https://github.com/technehub-labs/dea-catalog-ecosystem-actors/actions/runs/52707195751) and `validate-allocation` run [#52707196433](https://github.com/technehub-labs/dea-catalog-ecosystem-actors/actions/runs/52707196433) both passed against that exact merge commit. The three dossiers remain research artifacts with owner disposition pending. `CATALOG.yaml` remains empty. CR-EA-CAT-16 continues to block canonical instance-ID generation and publication.

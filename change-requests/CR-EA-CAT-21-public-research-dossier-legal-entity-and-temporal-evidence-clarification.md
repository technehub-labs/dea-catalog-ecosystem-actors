# CR-EA-CAT-21 — Public Research Dossier Legal-Entity and Temporal-Evidence Clarification

**Status:** Implemented and merged via PR #24  
**Date:** 2026-12-30  
**Accountable catalogue owner:** Emmanuel A. Otchere  
**Depends on:** CR-EA-CAT-03; CR-EA-CAT-12; CR-EA-CAT-15; CR-EA-CAT-16; CR-EA-CAT-17; CR-EA-CAT-18; CR-EA-CAT-19; CR-EA-CAT-20

## 1. Objective

Improve the evidential precision of EA-PUBLIC-BATCH-001 without making candidate dispositions. Distinguish a brand-level framework appointment from legal-entity-specific supplier expenditure for C001, identify the legal entity behind the NHS Supply Chain operating name for C002, and preserve the unresolved identity of the TCS contracting/delivering party.

## 2. Authorization and scope

All research uses lawfully accessible public sources under EA-PUBLIC-RESEARCH-001 v1.0.0 and CR-EA-CAT-17. No enterprise-controlled, restricted or non-public evidence is used. OTCHERE Inc remains fictional and is excluded as a research subject.

This CR updates C001 and C002 dossiers, the EA-PUBLIC-BATCH-001 manifest, index and source register, and the catalogue change-request register. C003 is unchanged.

## 3. C001 — Arcadis / Government Property Agency

Clarify two independently evidenced facts:
1. GPA's 10 April 2024 announcement names Arcadis as an appointed supplier under three-year professional-services contracts.
2. The Cabinet Office April 2024 expenditure dataset identifies ARCADIS (UK) LIMITED as a GPA payee in specified workplace-project and building-lifecycle categories; Companies House confirms company 01093549.

Do not assert that ARCADIS (UK) LIMITED was the contracting entity for the announced framework. The public evidence does not map the expenditure lines to the framework lot or identify the legal person that executed the framework. Correct temporal interpretation: the appointment announcement states a three-year term, but exact commencement, expiry, extension and current operational status are not established. April 2024 spend evidences payment activity in that reporting period only.

Retain E3 only for the bounded facts supported by the independent official sources; state the legal-entity and temporal limitations explicitly. Do not infer current service delivery.

## 4. C002 — TCS / NHS Supply Chain

Identify the reference enterprise as **Supply Chain Coordination Limited (SCCL), company number 10881715, operating as NHS Supply Chain**. SCCL's official corporate statement says it is the legal entity through which NHS Supply Chain undertakes procurement services and transacts with customers and suppliers. Companies House confirms the exact legal name, company number and active status.

This clarifies the legal identity behind the NHS Supply Chain operating name. It does not, by itself, establish that SCCL executed the specific five-year TCS agreement.

Retain TCS as the external-party candidate at E2, because customer-side and supplier-side public statements corroborate the five-year services relationship. The contracting/delivering TCS legal entity remains unresolved. Do not infer Tata Consultancy Services Limited, its UK establishment, Tata Consultancy Services UK Limited, or any other group entity as the contract party. The dossier remains ineligible for candidate-corpus acceptance until authoritative evidence identifies the TCS contracting/delivering legal person and identity review is completed.

## 5. Evidence and source-register updates

Add the SCCL official About Us statement and Companies House company overview as C002-S06. Record the exact claim and limitation: these sources identify SCCL as the legal entity behind NHS Supply Chain procurement and supplier transactions; they do not identify the party to the specific TCS agreement.

Preserve source provenance and independence distinctions. Do not treat corporate identity evidence as proof of a particular contract. Do not treat a press release issued by a corporate parent as proof that the parent is the contracting entity.

## 6. Explicit governance boundaries

This CR does not:
- make or imply owner dispositions for C001, C002 or C003;
- accept any dossier into the candidate corpus;
- create or modify canonical records, CATALOG.yaml, entity IDs, schemas, allocation rules or dependency pins;
- resolve Party/DigitalIdentity identity or corporate-group ambiguity by inference;
- establish Actor, Stakeholder, EcosystemPlatform or Value Stream associations;
- authorize migration, cutover, runtime resolution or production writes.

CR-EA-CAT-16 remains a hard prerequisite for canonical instance-ID generation and publication.

## 7. Acceptance criteria

- [x] C001 distinguishes Arcadis-brand appointment from GPA expenditure to ARCADIS (UK) LIMITED.
- [x] C001 does not claim legal-entity mapping to the framework or current operational status without evidence.
- [x] C002 names SCCL (10881715), operating as NHS Supply Chain, as the reference-enterprise legal entity.
- [x] C002 adds official SCCL and Companies House evidence with explicit claim limitations.
- [x] C002 retains TCS contracting/delivering legal-entity ambiguity and E2 grade.
- [x] Batch manifest, index and source register are consistent with both dossier corrections.
- [x] C003 remains unchanged.
- [x] All owner dispositions remain pending; no candidate-corpus acceptance is made.
- [x] CATALOG.yaml remains empty; no canonical IDs or records are created.
- [x] Catalogue and allocation workflows pass against the PR head and merge commit.

## 8. Implementation record

Implemented via [PR #24](https://github.com/technehub-labs/dea-catalog-ecosystem-actors/pull/24), merged to `main` at `5ada2b23143fd032a814e0f3e8a4cf2d6bc15d44` on 2026-12-30. Post-merge `validate-catalogue` run #52712495326 and `validate-allocation` run #52712496552 passed against the exact merge commit. C003 was unchanged by this CR. Owner dispositions were outside CR-EA-CAT-21 scope and are recorded separately under CR-EA-CAT-22.
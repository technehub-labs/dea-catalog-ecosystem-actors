# CR-EA-CAT-06 — Figurative Enterprise Scope Correction and Illustrative Scenario Controls

**Status:** Implemented — merged via PR #6 on 2026-12-30  
**Date:** 2026-12-30  
**Accountable catalogue owner:** Emmanuel A. Otchere  
**Depends on:** CR-EA-CAT-01 through CR-EA-CAT-05

## 1. Purpose

Correct the enterprise-context interpretation introduced by CR-EA-CAT-04 and carried into CR-EA-CAT-05. The owner has clarified that **OTCHERE Inc is a figurative enterprise**, used for illustrations, exemplars and use cases that avoid naming specific entities. It is not an actual enterprise or a reference subject for real-world ecosystem research.

## 2. Normative interpretation

1. OTCHERE Inc is fictional/figurative and must be used only in explicitly illustrative contexts.
2. No real-world legal identity, external party, counterparty, contract, transaction, service, regulatory interaction or value-exchange relationship may be attributed to OTCHERE Inc.
3. The EcosystemActor concept remains enterprise-relative. A real-world assessment requires a separately approved actual enterprise scope and attributable, lawfully usable evidence.
4. Synthetic examples may use role-based labels (for example, “Illustrative Supplier A” or “Illustrative Customer B”) rather than naming real organisations.
5. Illustrative scenarios are not candidate dossiers, candidate corpus admissions, canonical records or evidence.
6. The existence of OTCHERE Inc in examples must not be used to infer the user's real enterprise, customers, suppliers, partners or business relationships.

## 3. Scope

- Correct README and semantic knowledge assets to describe OTCHERE Inc as figurative.
- Correct CR-EA-CAT-04's enterprise-context description through this superseding clarification.
- Reconcile CR-EA-CAT-05's implementation status and withdraw its invalid interpretation as real-world research.
- Close EA-RESEARCH-001 to further intake and correct its source, exclusion, ambiguity and evidence-acquisition registers.
- Add a clearly labelled illustrative examples asset using role-based fictional labels.
- Preserve the empty canonical catalogue and zero candidate state.

## 4. Explicit exclusions

This CR does not authorize real-world research against an unspecified enterprise, claims about OTCHERE Inc counterparties or business activity, importing synthetic example parties into candidate inventories, canonical IDs or entity records, Party identity resolution, Actor/Stakeholder/EcosystemPlatform associations, Value Stream mappings, schema changes, dependency pin changes, allocation receiver changes or production write paths.

## 5. Acceptance criteria

- [x] Repository references identify OTCHERE Inc as figurative only.
- [x] Evidence and research guidance require a separately approved real-world enterprise scope.
- [x] EA-RESEARCH-001 is closed to further intake; no search results are treated as enterprise evidence.
- [x] Synthetic examples are explicitly hypothetical and use role-based labels.
- [x] No illustrative example is stored as a candidate dossier or canonical record.
- [x] CR-EA-CAT-05 status and implementation record accurately reflect PR #5.
- [x] `CATALOG.yaml` remains unchanged with zero canonical entities and zero candidates.
- [x] Existing allocation and catalogue validation workflows pass on merge commit `9511822262d355d0f0d194ccd8e5c9f7a6bf5cdf` (post-merge push runs #13).

## 6. Verification

Review all changed references to OTCHERE Inc and ensure they are explicitly figurative. Validate that examples use role-based labels, candidate inventory remains empty, and canonical catalogue/index/schema/pins remain unchanged. Run the existing allocation and catalogue validation workflows.

## 7. Implementation record

Implemented through [PR #6](https://github.com/technehub-labs/dea-catalog-ecosystem-actors/pull/6), merged on 2026-12-30. Post-merge `main` verification confirmed that `main` points to merge commit `9511822262d355d0f0d194ccd8e5c9f7a6bf5cdf`; both `validate-allocation` and `validate-catalogue` completed successfully (push run #13). `CATALOG.yaml` remains unchanged with `entities: []`, zero candidates and zero canonical records. The illustrative scenario asset is `docs/ILLUSTRATIVE-EXAMPLES.md`. This CR does not admit or create any EcosystemActor records.

# CR-EA-CAT-08 — Illustrative Scenario Coverage and Classification Test Matrix

**Status:** Implemented — merged via PR #8 on 2026-12-30  
**Date:** 2026-12-30  
**Accountable catalogue owner:** Emmanuel A. Otchere  
**Depends on:** CR-EA-CAT-01 through CR-EA-CAT-07

## 1. Purpose

Complete the illustrative scenario set across all six normative actor kinds and add a controlled positive/negative scenario matrix. The purpose is to make classification guidance more testable while keeping OTCHERE Inc and every example explicitly fictional.

## 2. Implemented scope

- Expanded illustrative examples to cover customer, supplier, partner, regulator, platform and competitor cases.
- Distinguished positive, conditional and non-qualifying cases.
- Added a scenario test matrix with expected interpretations and explicit test assertions.
- Linked the matrix from the repository README.
- Preserved the empty candidate and canonical catalogue state.

## 3. Semantic constraints

- No new actor_kind or exchange_directions values.
- Actor kind and exchange direction remain independent.
- The competitor example is conditional and does not imply that market rivalry alone establishes active value exchange.
- Regulator qualification requires a specific evidenced interaction; statutory jurisdiction alone is insufficient.
- Planned, speculative and unknown states are not described as active exchange.
- Illustrative material is not evidence and must not be copied into candidate dossiers.
- OTCHERE Inc remains a figurative enterprise, never an actual evidence subject.

## 4. Acceptance criteria

- [x] Illustrative examples cover all six normative actor kinds.
- [x] Positive, conditional and non-qualifying cases are documented.
- [x] Scenario matrix includes explicit expected interpretation and test assertions.
- [x] README links to the scenario matrix.
- [x] CR-EA-CAT-07 status and implementation record reflect PR #7.
- [x] CR-EA-CAT-07 acceptance checklist is complete and the register lists it as implemented.
- [x] CR-EA-CAT-08 is recorded as implemented following merge.
- [x] No candidate dossier, canonical entity, schema, allocation rule or dependency pin is added or changed.

## 5. Verification evidence

- PR #8: https://github.com/technehub-labs/dea-catalog-ecosystem-actors/pull/8
- Merge commit: `202c27c7ccefe261923bcbdc7e748d5770c2e0aa`
- `main` points to that exact merge commit.
- Post-merge push workflow run #17: `validate-allocation` — success.
- Post-merge push workflow run #17: `validate-catalogue` — success.
- `CATALOG.yaml` remains unchanged with `entities: []`, zero candidates and zero canonical records.
- The post-merge governance record is reconciled by CR-EA-CAT-09.

## 6. Explicit exclusions

This change adds explanatory and test-design documentation only. It does not admit or create EcosystemActor records, establish real-world relationships, authorize candidate intake for a real enterprise, or change schemas, allocation rules, dependency pins, Party grounding or production integrations.

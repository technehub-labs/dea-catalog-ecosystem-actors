# CR-EA-CAT-08 — Illustrative Scenario Coverage and Classification Test Matrix

**Status:** Proposed for review  
**Date:** 2026-12-30  
**Accountable catalogue owner:** Emmanuel A. Otchere  
**Depends on:** CR-EA-CAT-01 through CR-EA-CAT-07

## 1. Purpose

Complete the illustrative scenario set across all six normative actor kinds and add a controlled positive/negative scenario matrix. The purpose is to make classification guidance more testable while keeping OTCHERE Inc and every example explicitly fictional.

This CR also records the verified implementation of CR-EA-CAT-07, which was merged via PR #7 but remained marked proposed in its own file and was omitted from the change-request register.

## 2. Scope

- Expand illustrative examples to cover customer, supplier, partner, regulator, platform and competitor cases.
- Distinguish positive, conditional and non-qualifying cases.
- Add a scenario test matrix with expected interpretations and explicit test assertions.
- Link the matrix from the repository README.
- Mark CR-EA-CAT-07 implemented and complete its acceptance criteria; register CR-EA-CAT-07 and CR-EA-CAT-08 accurately.
- Preserve empty candidate and canonical catalogue state.

## 3. Semantic constraints

- No new actor_kind or exchange_directions values.
- Actor kind and exchange direction remain independent.
- The competitor example is conditional and must not imply that market rivalry alone establishes active value exchange.
- Regulator qualification requires a specific evidenced interaction; statutory jurisdiction alone is insufficient.
- Planned, speculative and unknown states are not described as active exchange.
- Illustrative material is not evidence and must not be copied into candidate dossiers.
- OTCHERE Inc remains a figurative enterprise, never an actual evidence subject.

## 4. Acceptance criteria

- [ ] Illustrative examples cover all six normative actor kinds.
- [ ] Positive, conditional and non-qualifying cases are documented.
- [ ] Scenario matrix includes explicit expected interpretation and test assertions.
- [ ] README links to the scenario matrix.
- [ ] CR-EA-CAT-07 status and implementation record reflect PR #7.
- [ ] CR-EA-CAT-07 acceptance checklist is complete and the register lists it as implemented.
- [ ] CR-EA-CAT-08 is listed as proposed.
- [ ] No candidate dossier, canonical entity, schema, allocation rule or dependency pin is added or changed.

## 5. Verification

Review the examples and matrix against `docs/CLASSIFICATION-GUIDE.md`, `docs/EXCHANGE-SEMANTICS.md` and `docs/EVIDENCE-AND-REVIEW.md`. Confirm that all examples are explicitly fictional, the competitor case is conditional, and no example is treated as evidence. Run the repository allocation and empty-catalogue conformance workflows.

## 6. Implementation record

Pending review and merge. This CR changes explanatory and test-design documentation only; it does not admit or create EcosystemActor records.

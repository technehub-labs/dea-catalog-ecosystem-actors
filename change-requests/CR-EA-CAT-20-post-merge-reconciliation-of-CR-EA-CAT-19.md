# CR-EA-CAT-20 — Post-Merge Reconciliation of CR-EA-CAT-19

**Status:** Implemented and merged via PR #22  
**Date:** 2026-12-30  
**Depends on:** CR-EA-CAT-19

## 1. Objective

Record the post-merge reconciliation work performed after CR-EA-CAT-19 was merged through PR #21. This change request provides the missing standalone governance record for the PR #22 work and makes the numbered change-control sequence auditable.

## 2. Reconciliation scope

PR #22 performed the following documentation and manifest corrections:

1. Updated CR-EA-CAT-19 from proposed to implemented/merged and recorded its exact merge commit and post-merge validation evidence.
2. Completed the CR-EA-CAT-19 acceptance checklist based on the merged implementation and exact-commit validation.
3. Updated the catalogue README to identify CR-EA-CAT-19 as merged and to retain the three-dossier, owner-review-pending posture.
4. Updated the change-request register to identify CR-EA-CAT-19 as implemented via PR #21.
5. Removed a duplicate `Permitted research source classes` field from the EA-PUBLIC-BATCH-001 manifest.

## 3. Verification basis

CR-EA-CAT-19 was merged through PR #21 at `cf9f8f03806d18619de06a8d52899f43ebc487b1`. Its post-merge `validate-catalogue` run #52707195751 and `validate-allocation` run #52707196433 both passed against that exact commit.

This reconciliation was implemented through [PR #22](https://github.com/technehub-labs/dea-catalog-ecosystem-actors/pull/22), merged to `main` at `146d52b94a3825486da7dd5ae5405d7eaa0c9a85` on 2026-12-30. Post-merge `validate-catalogue` run [#52708321995](https://github.com/technehub-labs/dea-catalog-ecosystem-actors/actions/runs/52708321995) and `validate-allocation` run [#52708322433](https://github.com/technehub-labs/dea-catalog-ecosystem-actors/actions/runs/52708322433) both passed against that exact merge commit.

## 4. Preserved governance boundaries

- C001, C002 and C003 remain research dossiers with owner disposition pending.
- No candidate-corpus acceptance or canonical admission was made.
- `CATALOG.yaml` remains empty; no canonical IDs or entity records were created.
- CR-EA-CAT-16 remains a hard gate on canonical instance-ID generation and publication.
- No Party/DigitalIdentity resolution, cross-catalogue associations, schema changes, dependency-pin changes, migration, cutover or production write path was authorized.

## 5. Acceptance criteria

- [x] CR-EA-CAT-19 implementation status, acceptance checklist and implementation evidence are reconciled.
- [x] Catalogue README and change-request register reflect the merged state.
- [x] Duplicate manifest field is removed without changing research scope or source permissions.
- [x] Exact PR #22 merge SHA and successful post-merge validation runs are recorded.
- [x] Candidate dispositions and canonical admission boundaries remain unchanged.

## 6. Implementation record

Implemented through PR #22, merged at `146d52b94a3825486da7dd5ae5405d7eaa0c9a85`. Both post-merge workflows passed against that exact commit. This CR records the governance reconciliation; it does not authorize candidate dispositions or canonical admission.

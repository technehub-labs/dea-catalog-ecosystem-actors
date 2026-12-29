# CR-EA-CAT-02 — Allocation receiver, immutable pins and empty-catalogue conformance

**Status:** Proposed for review  
**Depends on:** CR-EA-CAT-01; CR-AR-FMWK-22; OpenDEAM v0.9.5  
**Scope:** Install the downstream receiver contract for the allocated EcosystemActor catalogue.

## Decision intent

Make the dedicated catalogue a verifiable consumer of the published OpenDEAM allocation. The root model remains the sole authority for entity identity, alias, layer, building block, and catalogue allocation.

## Immutable dependencies

| Dependency | Release | Commit |
|---|---|---|
| OpenDEAM root model | v0.9.5 | 07f11ff358453f155300a21047746c07d594213e |
| DEA metamodel | v1.0.0 | 8da4ebf96f9855a1a1571952f225aaba36951183 |
| DEA metaframework | v2.8.0 | 607eef61a258c45eaf5d9365f4a83c35feb13593 |

The root-model release is checked through the reusable allocation validator and the immutable pin is recorded in dependencies.yaml. Changes to these pins require a governed CR and requalification.

## Controls introduced

1. Allocation receiver pointer mirrors the published entity allocation.
2. CI validates the pointer against OpenDEAM v0.9.5 and its approved VERSION.
3. CATALOG.yaml is generated deterministically from the pointer and catalogue filesystem.
4. The generated index is validated against the shared catalogue-index schema.
5. The catalogue schema preserves the normative EcosystemActor required fields and enums from dea-metamodel v1.0.0.
6. Empty-catalogue posture is enforced. No record YAML is admitted by this CR.
7. Validation workflows run on pull requests and pushes to main.

## Explicit non-effects

This CR does not promote the OpenDEAM allocation from planned, admit candidate or canonical records, assert Party identity, create Actor/Stakeholder links, modify served-party or performer mappings, or authorize migration, cutover, or canonical write-path changes.

## Acceptance criteria

- Allocation workflow passes against OpenDEAM v0.9.5.
- Local pointer and dependency checks pass.
- Schema projection and relationship-schema resolution checks pass.
- CATALOG.yaml is reproducible and validates against the shared index schema.
- Empty-catalogue gate confirms zero admitted records.
- CI checks are green before merge.

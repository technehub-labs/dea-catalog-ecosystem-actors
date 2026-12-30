# CR-EA-CAT-16 — Upstream Allocation and Instance Identity Contract Verification

**Status:** Verification complete; canonical instance identity remains blocked pending upstream contract ratification  
**Date:** 2026-12-30  
**Accountable catalogue owner:** Emmanuel A. Otchere  
**Depends on:** CR-EA-CAT-02; CR-EA-CAT-10; CR-EA-CAT-15

## 1. Objective

Verify the exact immutable upstream pins referenced by this catalogue and establish what they do—and do not—authorize for EcosystemActor instance identity and canonical ID allocation. This is a read-only contract-verification tranche. It creates no IDs, records, candidates or research authorization.

## 2. Verified dependency pins

The catalogue's `dependencies.yaml` declares:

| Dependency | Version | Immutable commit |
|---|---|---|
| OpenDEAM root model | v0.9.5 | `07f11ff358453f155300a21047746c07d594213e` |
| DEA Metamodel | 1.0.0 | `8da4ebf96f9855a1a1571952f225aaba36951183` |

The OpenDEAM pin resolves to `technehub-labs/dea-architecture-framework`. The metamodel pin resolves to `technehub-labs/dea-metamodel`.

## 3. OpenDEAM v0.9.5 findings

At the pinned root-model commit:

- `model/opendeam-model.yaml` allocates `dea:entity-ecosystem-actor` with alias `EA`, layer `L1`, building block `L1-external-parties`, lifecycle `planned`, and `catalog_repo: dea-catalog-ecosystem-actors`.
- CR-AR-FMWK-22 states that this is an entity-type/catalogue allocation. It does not admit instance records or establish Party identity.
- `scripts/project_catalogue_allocation.py` projects the model version, entity ID, alias, display name, layer/building block, lifecycle and viewer URL into a consumer pointer. It does not generate catalogue-instance IDs, hash names, resolve collisions or allocate individual external-party records.
- `scripts/validate_consumer.py` validates consumer pointer consistency against the root-model entity allocation and release pin. It does not validate or generate EcosystemActor instance IDs.

**Conclusion:** OpenDEAM v0.9.5 is authoritative for the EcosystemActor *metamodel entity allocation and lifecycle*. It is not an instance-ID allocator. The catalogue must not describe the root-model allocation projection as a record-ID generation contract.

## 4. DEA Metamodel 1.0.0 findings

At the pinned metamodel commit:

- `schemas/entities/ecosystem-actor.json` requires `id`, `name`, `type`, `version` and `actor_kind`; `type` is exactly `EcosystemActor`.
- The EcosystemActor `id` property is a string constrained by `^[a-z][a-z0-9-]*:[a-z0-9-]+$`, with example `dea:ecosystem-actor-acme-bank`.
- The shared `schemas/entities/entity.json` repeats the same lexical pattern and describes the value as a URN-style identifier.
- `external_references` are explicitly described as identifiers in external systems and never a substitute for the OpenDEA `id`.
- `schemas/relationships/relationship-instance.json` applies the same lexical pattern to `source_id` and `target_id`. Its optional relationship `id` is only typed as a string and has no generation or uniqueness rule.
- `specification/naming-conventions.md` contains unresolved inconsistencies: its instance-ID examples use dotted forms such as `cap.customer-service` and `agent.customer-service`, while the entity schemas require a colon-separated form; its concept-ID examples include uppercase suffixes such as `dea:Decision`, which also do not satisfy the schema's lowercase pattern.

**Conclusion:** The pinned metamodel defines a lexical validation pattern and some examples, but does not define an instance-ID generation algorithm, collision-resolution procedure, namespace-allocation authority, or complete immutability/rename protocol. Its naming guide and schemas require upstream reconciliation before an allocator can be implemented safely.

## 5. Catalogue-local gap identified

The existing `docs/RECORD-STANDARD.md` refers to a future “ID suffix algorithm”, a “hash contract” and an admission-tool assignment step. Those are not established by the pinned upstream contracts. They must remain explicitly unapproved assumptions, not be implemented or presented as normative.

The catalogue may not resolve this gap by inventing a hash, slug, suffix, sequence, UUID or local namespace rule. The lexical schema pattern alone does not authorize any particular generation algorithm.

## 6. Decision and controls

1. Treat OpenDEAM v0.9.5 as authority for the entity-type allocation only.
2. Treat the pinned DEA Metamodel 1.0.0 schemas as authority for the current record field contract and lexical ID validation pattern.
3. Do not allocate any canonical EcosystemActor instance ID until upstream identity semantics are reconciled and the applicable authority is explicit.
4. Do not use `dea:entity-ecosystem-actor` as an instance ID; it identifies the metamodel entity type.
5. Do not treat an external reference, legal/company registration number, web domain, name or candidate key as a canonical ID.
6. Keep candidate keys batch-local and non-canonical.
7. No allocator, ID migration, canonical record, candidate dossier, Party grounding or production reference is introduced by this CR.

## 7. Required upstream resolution

A subsequent upstream change request in the DEA Metamodel governance domain should:

- reconcile `specification/naming-conventions.md` with the entity and relationship schema patterns;
- define the canonical instance-ID namespace and ownership;
- specify deterministic generation or assignment, collision detection/resolution and uniqueness scope;
- define immutability, rename, retirement, successor/predecessor and migration semantics;
- clarify relationship-instance ID requirements and whether they share the entity-ID namespace;
- add positive and negative schema/conformance tests covering the normative examples and invalid forms.

The catalogue should then pin the approved metamodel release and implement only the verified contract. Whether OpenDEAM requires a companion change depends on the upstream governance decision; no root-model instance allocator is presumed.

## 8. Acceptance criteria

- [x] Exact dependency pins and source commits are recorded.
- [x] OpenDEAM entity allocation is distinguished from instance-ID generation.
- [x] The pinned EcosystemActor and shared Entity schemas are inspected and their lexical constraint recorded.
- [x] The naming-guide/schema inconsistency is documented as an upstream issue.
- [x] Catalogue-local hash/suffix assumptions are explicitly blocked.
- [x] No canonical ID, candidate, entity record, research scope or production reference is created.
- [x] Follow-up upstream work is specified without inventing an allocator.

## 9. Current upstream dependency and implementation boundary

The metamodel now contains [CR-MET-032 — Canonical Identifier Taxonomy, Namespace and Instance Identity](https://github.com/technehub-labs/dea-metamodel/blob/main/change-requests/CR-MET-032-canonical-identifier-taxonomy-namespace-and-instance-identity.md), dated 2026-12-30 and currently **Proposed**. It explicitly addresses the definition-ID/entity-instance-ID/relationship-instance-ID/external-identifier distinctions, syntax and namespace ownership, allocation authority, relationship assertion identity, immutability and legacy compatibility. It is not ratified and does not authorize an allocator. CR-MET-031's accepted interoperability contracts govern source-scoped external identifiers and reconciliation; they do not by themselves define canonical OpenDEA instance-ID allocation.

Accordingly, CR-EA-CAT-16's read-only verification is complete, but its downstream identity gate remains active. The catalogue must not mint, reserve, predict or publish canonical EcosystemActor instance IDs until CR-MET-032 (or its formally accepted successor) is ratified, implemented and released, the catalogue pins that approved release, and the consumer contract is revalidated. No local hash, slug, sequence, UUID/ULID or fallback namespace is authorized by this CR. No instance-ID generation or admission implementation is authorized.

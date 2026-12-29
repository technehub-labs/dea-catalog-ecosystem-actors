# Foundations: EcosystemActor Catalogue

This document establishes catalogue scope, admission logic, allocation boundary, cross-catalogue policy and decision register. The normative entity definition remains in the DEA Metamodel.

## 1. Cardinal scope

**EcosystemActor** — an external party that actively exchanges value with the enterprise. The metamodel describes this category using `actor_kind` and `exchange_directions`.

The catalogue owns instances of the allocated EcosystemActor entity. It is not a general directory of every external person, organisation or agent.

## 2. Inclusion and exclusion

Admit a candidate only when evidence supports an active value-exchange relationship and the candidate satisfies the normative EcosystemActor contract.

Do not admit a record solely because the subject:
- is named as an Actor in a process, value stream or event;
- is affected by or engaged with the enterprise (Stakeholder semantics);
- operates, owns or participates in an EcosystemPlatform;
- appears in an external directory, contract or partner list without evidence of active value exchange;
- has a name or external identifier resembling an existing Party or catalogue record.

A real-world party may hold multiple semantic capacities, but cross-catalogue associations must be explicit, evidenced and separately governed.

## 3. Normative field contract

Source: `dea-metamodel/schemas/entities/ecosystem-actor.json`, metamodel 1.0.0.

| Field | Meaning |
|---|---|
| `id` | Canonical OpenDEA identifier in the EcosystemActor namespace. |
| `type` | Fixed value `EcosystemActor`. |
| `name` | Recognized name of the external party. |
| `description` | Contextual description and exchange relevance. |
| `version` | Semantic version of the record. |
| `lifecycle_status` | Proposed, planned, active, deprecated or retired. |
| `actor_kind` | Customer, supplier, partner, regulator, platform or competitor. |
| `exchange_directions` | Inbound and/or outbound value-flow directions. |
| `external_references` | External-system identifiers, never canonical IDs or Party-resolution keys. |
| `tags` | Descriptive tags where governed. |
| `relationships` | Typed, directed relationship instances. |
| `metadata` | Metamodel base-entity metadata. |

The catalogue-instance projection adds evidence, provenance and governance. It must not widen normative enums or invent entity semantics.

## 4. Admission evidence ladder

1. **Candidate** — intake exists; no assertion of correctness or completeness.
2. **Corroborated** — evidence supports existence and active exchange.
3. **Reviewed** — designated reviewer assesses distinctness, scope, evidence and relationships.
4. **Canonical** — authorized disposition admits the record.

At least one verifiable source is required. Evidence should identify a repository path, system of record or published document. The rationale must explain why the evidence establishes EcosystemActor scope. A name match or list entry alone is insufficient.

## 5. Identity and references

- Canonical identity is assigned through the governed catalogue ID procedure.
- An identifier is stable and is not recomputed on rename.
- `external_references` are scoped to the named external system.
- An external reference, name, domain, address or archetype must not independently establish Party identity.
- Conflicts and duplicate-looking records remain explicit review cases; they are not automatically merged.
- Preserve legacy identifiers, evidence and temporal history through any later identity transition.

## 6. Cross-catalogue relationships

Assert relationships on the source record using typed relationship instances. A relationship requires a normative relationship type, canonical target ID, supported direction and evidence. It must not imply Actor fulfilment, Stakeholder status, Party identity or Value Stream performer eligibility without its own contract.

Missing targets are deferred. Do not invent local substitute IDs, resolve remote repositories at runtime or add back-references merely to create symmetry.

## 7. Allocation and authority

The allocation target is `dea:entity-ecosystem-actor` / `EA` / L1 / `L1-external-parties`. OpenDEAM is the allocation authority. The catalogue pointer is a generated consumer projection from an immutable published release.

Allocation CR: [CR-AR-FMWK-22 / PR #47](https://github.com/technehub-labs/dea-architecture-framework/pull/47). The generated pointer and exact pins are deferred until merge and publication.

## 8. Decision register

| # | Decision | Status |
|---|---|---|
| D-1 | Dedicated catalogue for EcosystemActor | Approved in principle; root-model allocation pending |
| D-2 | Active value exchange defines EcosystemActor scope | Normative metamodel definition |
| D-3 | Distinct from Actor, Stakeholder, EcosystemPlatform and Party identity | Adopted boundary |
| D-4 | Candidate → corroborated → reviewed → canonical | Adopted admission ladder |
| D-5 | No records before foundation and population authorization | Adopted |
| D-6 | External references never substitute for canonical identity | Adopted |
| D-7 | Generated pointer and index are not hand-authored | Adopted |

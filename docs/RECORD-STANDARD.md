# EcosystemActor Record Standard

This standard applies to every candidate and canonical EcosystemActor instance. Machine-checkable requirements are enforced by catalogue gates; semantic sufficiency remains subject to steward review.

## 1. Record file and identifier

Each record occupies one entity subtree under `entities/v1-alpha/<slug>/`. The canonical file naming convention and instance-ID generation policy are **not yet approved**.

The record envelope requires `id`, `type: EcosystemActor`, `name`, `version`, `lifecycle_status` and `actor_kind`, plus a substantive description of the external party and its active exchange context.

The pinned DEA Metamodel 1.0.0 schema currently constrains `id` to the lexical pattern `^[a-z][a-z0-9-]*:[a-z0-9-]+$`. This is a validation pattern, not an ID-generation algorithm. OpenDEAM v0.9.5 allocates the EcosystemActor metamodel entity to this catalogue; it does not allocate individual EcosystemActor records.

Canonical ID assignment, namespace ownership, uniqueness scope, collision handling and rename/successor semantics remain blocked pending upstream reconciliation of the metamodel naming guide and schemas. No hash, slug, suffix, sequence, UUID or local namespace convention is authorized by implication. Do not hand-invent IDs or copy identifiers from another entity family. See CR-EA-CAT-16.

## 2. Evidence

Every candidate and canonical record must include at least one verifiable source, a source kind and resolvable artifact reference, and a rationale explaining how the evidence supports active value exchange and EcosystemActor classification.

Distinguish primary sources from secondary corroboration. Record publication date or effective period where relevant. Preserve superseded evidence when assertions change.

## 3. Exchange semantics

`actor_kind` uses only: `customer`, `supplier`, `partner`, `regulator`, `platform`, `competitor`.

`exchange_directions` uses only `inbound` and `outbound`. Do not infer direction from actor kind. If evidence does not support a direction, leave it absent.

## 4. Relationships

Relationship instances conform to the metamodel relationship contract and target canonical IDs. Do not assert relationships merely because records share a name, organisation, website or external reference.

If no relationship is asserted, the per-record README states `Deferred:` and explains the missing target or evidence.

## 5. Per-record README

Each admitted record has a README containing a heading, a blockquote reproducing the record description verbatim, and sections:
- `## Identity`
- `## Evidence`
- `## Classification-or-relationships`
- `## Provenance`
- `## Governance`

## 6. Provenance and governance

The provenance ladder records each stage with date and an authorship-bearing actor. Canonical status requires an explicit approval reference. Governance identifies functional owner, steward and approval status.

## 7. Change discipline

Every record change lands through a CR and PR. A rename does not change canonical identity. Retirement preserves the original record, references, evidence and history. Destructive deletion and implicit merging are prohibited.

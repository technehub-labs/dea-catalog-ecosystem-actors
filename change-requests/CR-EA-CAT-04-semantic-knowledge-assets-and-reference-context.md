# CR-EA-CAT-04 — Semantic Knowledge Assets and Reference Context

**Status:** Implemented — merged via PR #4 on 2026-12-30  
**Catalogue:** `urn:opendea:catalog:ecosystem-actors`  
**Reference enterprise for research context:** OTCHERE Inc  
**Depends on:** CR-EA-CAT-01, CR-EA-CAT-02 and CR-EA-CAT-03

## 1. Purpose

Develop durable, navigable knowledge assets that make the EcosystemActor catalogue understandable and consistently usable by business, architecture, governance and technical contributors. Establish OTCHERE Inc as the named reference enterprise for interpreting the enterprise-relative active-value-exchange criterion in subsequent candidate research.

This CR improves semantic explanation and research repeatability. It does not alter the normative DEA Metamodel entity contract or authorize canonical population.

## 2. Scope

- Expand the repository's conceptual explanation of EcosystemActor and its relationship to the enterprise.
- Explain the six normative `actor_kind` values without widening or redefining the metamodel vocabulary.
- Define practical interpretation of inbound and outbound exchange directions, including mixed and time-bounded cases.
- Provide classification decision guidance, semantic boundary tests and worked hypothetical examples.
- Document evidence quality, temporal validity, corroboration, uncertainty, and owner-review expectations for candidate research.
- Identify OTCHERE Inc as the reference enterprise for research dossiers, while requiring every asserted relationship to be supported by attributable evidence.
- Improve README navigation and link the knowledge assets.

## 3. Normative constraints

1. The DEA Metamodel remains authoritative for entity fields and controlled vocabularies.
2. An EcosystemActor is an external party for which evidence supports active value exchange with the reference enterprise.
3. Public visibility, commercial prominence, sector relevance, a website, a product, or a possible future relationship is not evidence of active exchange.
4. `actor_kind` and `exchange_directions` are independent assessments. Neither may be inferred from the other.
5. Candidate dossiers are research artefacts only, governed by CR-EA-CAT-03.
6. OTCHERE Inc is a research reference context, not a source of assumed facts. No relationship is asserted by naming it.
7. No Party identity, Actor, Stakeholder or EcosystemPlatform association is created by these assets.

## 4. Deliverables

- `docs/CONCEPTUAL-MODEL.md`
- `docs/CLASSIFICATION-GUIDE.md`
- `docs/EXCHANGE-SEMANTICS.md`
- `docs/EVIDENCE-AND-REVIEW.md`
- README and change-request register navigation updates.

## 5. Explicit exclusions

- Candidate dossier creation or acceptance under this CR.
- Canonical record admission, canonical ID allocation, lifecycle promotion or `CATALOG.yaml` population.
- Party grounding, identity resolution, persistence design or migration.
- Actor, Stakeholder, EcosystemPlatform or Value Stream associations.
- Changes to metamodel schemas, enum values, allocation pins or receiver behaviour.
- Claims that the candidate corpus is complete or representative of the whole external ecosystem.

## 6. Acceptance criteria

- The four knowledge assets are internally consistent with CR-EA-CAT-01 through CR-EA-CAT-03 and the pinned metamodel contract.
- Classification guidance distinguishes party identity, actor kind, exchange direction and semantic associations.
- Exchange guidance explains evidence needed for inbound/outbound classification and temporal limits.
- Evidence guidance is actionable and aligned with CR-EA-CAT-03's dossier requirements and dispositions.
- OTCHERE Inc is explicitly named only as the reference enterprise; no external party is asserted to exchange value without evidence.
- README links all new assets and clearly describes the current empty-catalogue state.
- `CATALOG.yaml`, entity directories, schemas, dependency pins and allocation receiver remain unchanged.

## 7. Verification

Review the rendered Markdown links and diagrams; run the repository's existing allocation and catalogue validation workflows; compare the resulting diff to confirm that no canonical data, schemas, pins or generated index files changed.

## 8. Implementation record and subsequent work

Implemented through [PR #4](https://github.com/technehub-labs/dea-catalog-ecosystem-actors/pull/4), merged on 2026-12-30. Candidate research may proceed under CR-EA-CAT-03 as a bounded, evidence-led exercise with explicit exclusions and owner dispositions. Any later canonical admission or identity/migration work requires separate change control.

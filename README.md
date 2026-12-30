# Ecosystem Actor Catalogue

> The governed catalogue of external parties that have an evidenced relationship involving active value exchange with a reference enterprise.

**Layer:** L1 — Ecosystem & Value Network · **Entity:** `dea:entity-ecosystem-actor` · **Alias:** `EA` · **Building block:** `L1-external-parties`  
**Catalogue identifier:** `urn:opendea:catalog:ecosystem-actors`  
**Normative sources:** [DEA Metamodel](https://github.com/technehub-labs/dea-metamodel) · [OpenDEAM root model](https://github.com/technehub-labs/dea-architecture-framework)  
**Accountable catalogue owner:** Emmanuel A. Otchere  
**Illustrative enterprise:** OTCHERE Inc (fictional; examples only)

## Purpose and architectural position

This repository is the authoritative instance catalogue for **EcosystemActor** records: external parties whose relationship with the reference enterprise includes evidenced active or historically bounded value exchange. It provides stable, governed references for enterprise architects, business analysts, governance stewards, catalogue contributors and machine consumers.

EcosystemActor is an L1 ecosystem and value-network entity. It describes an external participant relative to an enterprise; it is not a generic organisation directory, a party-identity registry, a process actor register or a platform inventory. The repository projects the normative DEA Metamodel contract into a governed catalogue with evidence, provenance, review and lifecycle controls.

**OTCHERE Inc is a figurative enterprise**, not an actual organisation or reference enterprise for real-world research. It is used only in illustrations, exemplars and use cases where naming specific real entities is unnecessary or undesirable. It must never be treated as having real counterparties, contracts, transactions, legal identity or enterprise evidence. Real-world research uses either the CR-EA-CAT-10 enterprise-authorized route for non-public evidence or the CR-EA-CAT-17 public-source-independent programme for lawfully accessible public evidence. Neither route is inferred from the enterprise's prominence or public presence.

## Conceptual model

An EcosystemActor assessment keeps five concerns distinct:

1. **External party** — the external participant being researched.
2. **Actor kind** — customer, supplier, partner, regulator, platform or competitor.
3. **Exchange direction** — inbound and/or outbound from the reference enterprise's perspective.
4. **Evidence and temporal context** — the sources, claims, validity period, limitations and contradictions.
5. **Governance disposition** — the current research and owner-review decision.

```mermaid
flowchart LR
    E["Illustrative enterprise\nOTCHERE Inc (fictional)"] <-->|"Evidenced value exchange\ninbound and/or outbound"| X["External party"]
    X --> K["actor_kind"]
    X --> D["exchange_directions"]
    X --> P["Evidence · provenance\nvalidity · review"]
    X -. "separate identity concern" .-> I["Party / DigitalIdentity"]
    X -. "separate association" .-> A["Actor"]
    X -. "separate concern" .-> S["Stakeholder"]
    X -. "not the participant" .-> M["EcosystemPlatform"]
```

## Normative contract

The source contract is `schemas/entities/ecosystem-actor.json` in [DEA Metamodel](https://github.com/technehub-labs/dea-metamodel/blob/v1.0.0/schemas/entities/ecosystem-actor.json), metamodel version 1.0.0. The catalogue schema adds instance-level evidence, provenance and governance controls; it does not widen normative semantics.

- `actor_kind`: `customer`, `supplier`, `partner`, `regulator`, `platform` or `competitor`.
- `exchange_directions`: `inbound` and/or `outbound`, assessed independently of actor kind.
- `external_references`: identifiers in external systems only; never substitutes for canonical OpenDEA identity or proof of Party identity.
- OpenDEAM v0.9.5 governs entity-type allocation and lifecycle; the pinned DEA Metamodel governs the instance field contract and current lexical ID constraint. Instance-ID generation semantics remain unresolved and are blocked under CR-EA-CAT-16.

## Semantic boundaries

| Concept | Distinction |
|---|---|
| **Actor** | Agency or participation in an action. Any association with an EcosystemActor must be explicit, evidenced and separately governed. |
| **Stakeholder** | A party affected by or engaged with the enterprise, including parties without active value exchange. |
| **EcosystemPlatform** | A standing multi-sided platform construct, not the external party operating or providing a platform. |
| **Party / DigitalIdentity** | Identity and representation are governed separately. Names, domains, addresses and external references do not establish Party identity. |

A real-world party may have multiple semantic capacities, but the catalogue records and relationships are not interchangeable. Do not create duplicate records or implied cross-catalogue associations to make concepts appear symmetrical.

## Knowledge assets

| Asset | Purpose |
|---|---|
| [Conceptual Model](docs/CONCEPTUAL-MODEL.md) | Entity purpose, conceptual structure, enterprise-relative qualification and semantic boundaries |
| [Classification Guide](docs/CLASSIFICATION-GUIDE.md) | Decision guidance for the six normative actor kinds and ambiguous cases |
| [Exchange Semantics](docs/EXCHANGE-SEMANTICS.md) | Inbound/outbound convention, exchange patterns and temporal qualification |
| [Evidence and Review](docs/EVIDENCE-AND-REVIEW.md) | Evidence hierarchy, claim mapping, provenance, corroboration and owner dispositions |
| [Research Scope Authorization](docs/RESEARCH-SCOPE-AUTHORIZATION.md) | Separate public-source and enterprise-authorized research routes, scope records and evidence handling |
| [Public-Source Research](docs/PUBLIC-SOURCE-RESEARCH.md) | Multi-enterprise public-source method, evidence grades, corroboration and source controls |
| [Canonical Admission Policy](change-requests/CR-EA-CAT-15-canonical-admission-policy-and-governance.md) | Ratified evidence, identity, duplicate, approval and release gates |
| [Public Research Programme](contributions/research-programmes/EA-PUBLIC-RESEARCH-001/README.md) | Bounded independent public-source research authorization |
| Candidate lifecycle and owner disposition | CR-EA-CAT-03 review dispositions, lifecycle states and auditable evidence review enforced by CI |
| [Illustrative Examples](docs/ILLUSTRATIVE-EXAMPLES.md) | Fictional worked examples and non-qualifying cases across the six actor kinds |
| [Scenario Test Matrix](docs/SCENARIO-TEST-MATRIX.md) | Positive, conditional and negative scenario tests with expected interpretations |
| [Foundations](docs/FOUNDATIONS.md) | Scope, admission logic, identity boundaries and catalogue governance |
| [Record Standard](docs/RECORD-STANDARD.md) | Normative instance envelope and record-level controls |
| [Research Scope Authorization Template](contributions/RESEARCH-SCOPE-AUTHORIZATION-TEMPLATE.md) | Public-safe authorization metadata for a real-world research scope |
| [Research Batch Manifest Template](contributions/RESEARCH-BATCH-MANIFEST-TEMPLATE.md) | Batch-level authorization, scope binding and research traceability |
| [Candidate Dossier Template](contributions/CANDIDATE-DOSSIER-TEMPLATE.md) | Relationship-centred dossier bound to the applicable CR-EA-CAT-10 or CR-EA-CAT-17 research route |
| [EA-RESEARCH-001](contributions/candidates/EA-RESEARCH-001/README.md) | Superseded zero-candidate intake controls; closed to further intake |

## Repository structure

```
├── change-requests/          # Governed catalogue evolution
├── classifications/          # Approved classification guidance
├── contributions/            # Evidence-backed candidate intake; not canonical records
├── docs/                      # Conceptual, classification, exchange and governance guidance
├── entities/v1-alpha/         # Future admitted records; currently empty
├── reconciliation/            # Authorship and entity-system controls
├── schemas/                   # Metamodel projection and relationship schema
└── scripts/                   # Validation and index toolchain
```

## Candidate research and admission

CR-EA-CAT-03 establishes evidence-led candidate intake and owner review. Research now has two distinct authorization routes: CR-EA-CAT-10 requires an attributable, approved actual-enterprise scope for restricted or non-public evidence; CR-EA-CAT-17 provides a bounded public-source-independent programme for lawfully accessible public evidence across multiple real enterprises. The public route does not imply authorization or endorsement by the enterprises named in sources. Each dossier identifies one actual reference enterprise, one external-party candidate and the specific exchange relationship, with direction, temporal status, source provenance, corroboration and limitations. Batch-local keys are not canonical IDs. OTCHERE Inc is fictional and cannot be used as a real-world research subject.

Candidate dispositions are limited to:
- `accept-for-candidate-corpus`
- `return-for-evidence`
- `defer`
- `reject-out-of-scope`
- `duplicate-review`

E0 discovery leads are not eligible for candidate-corpus acceptance; E1 single-source relationship claims remain provisional and must be returned for corroboration or deferred; E2/E3 evidence may be considered after semantic review. Acceptance for the research corpus is not canonical admission under ratified CR-EA-CAT-15. A bounded search does not establish completeness. Do not infer relationships from prominence, sector, website, product, directory listing or likely future dealings.

## Governance invariants

1. OpenDEAM is the authority for entity allocation and lifecycle.
2. The DEA Metamodel is the normative source for the EcosystemActor field contract.
3. Catalogue schemas are projections, not alternative semantic authorities.
4. Canonical IDs are immutable; renames do not rewrite identity.
5. External references are identifiers, not identity resolution.
6. Actor, Stakeholder, EcosystemPlatform and Party remain distinct semantic concerns.
7. Candidate dossiers do not change canonical records, `CATALOG.yaml` or allocation state.
8. Party grounding, identity resolution, migration, cutover and production write paths require separate governance.
9. Retired records and their evidence are preserved, never deleted.

## Current state

The allocation receiver and conformance foundation are installed. CR-EA-CAT-17 is merged and its public-source-independent programme EA-PUBLIC-RESEARCH-001 is effective from 2026-12-30 through 2027-12-30, subject to its active status and source restrictions. CR-EA-CAT-10 remains mandatory for non-public evidence. EA-PUBLIC-BATCH-001 was established under CR-EA-CAT-18 (merged via PR #20 at `9cfedacaf8e3d4392225432aab21d8ef4b079ade`) and extended under CR-EA-CAT-19 (merged via PR #21 at `cf9f8f03806d18619de06a8d52899f43ebc487b1`); its initial owner review is now complete under CR-EA-CAT-22. CR-EA-CAT-21 was implemented and merged via PR #24 at `5ada2b23143fd032a814e0f3e8a4cf2d6bc15d44`; it separates the Arcadis-brand framework appointment from GPA expenditure to ARCADIS (UK) LIMITED and identifies SCCL as the legal entity behind NHS Supply Chain while retaining uncertainty over the TCS contracting/delivering entity. CR-EA-CAT-22 (merged via PR #25 at `b2cb6b8d1b98668e33a3e0eb26827eac69f7fd72`) records completed owner dispositions: C001 accepted for the narrowly evidenced GPA supplier-expenditure relationship, C002 returned for TCS legal-entity evidence, and C003 deferred pending evidence of actual service exchange. Its PR-head and exact-merge catalogue/allocation workflows passed. The initial owner review is complete, but EA-PUBLIC-BATCH-001 remains open for C002/C003 evidence follow-up. CR-EA-CAT-16's verification is complete; canonical ID generation remains blocked pending ratification and implementation of proposed upstream CR-MET-032. Candidate dossiers remain research artifacts, not canonical catalogue records. The existence of a template or proposal does not itself grant authorization. CR-EA-CAT-04 adds semantic knowledge assets; CR-EA-CAT-06 clarifies OTCHERE Inc as figurative only and closes the incorrectly framed EA-RESEARCH-001 intake batch. CR-EA-CAT-08 extends the fictional scenario set and classification test coverage; its examples do not populate the catalogue.

## Change control

Every change lands through a numbered change request and reviewed pull request. See the [change-request register](change-requests/README.md), [Contributing guide](CONTRIBUTING.md), [Foundations](docs/FOUNDATIONS.md) and [Record Standard](docs/RECORD-STANDARD.md).

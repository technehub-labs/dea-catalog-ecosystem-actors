# Ecosystem Actor Catalogue

> The governed catalogue of external parties that have an evidenced relationship involving active or historically bounded value exchange with a reference enterprise.

**Layer:** L1 — Ecosystem & Value Network · **Entity:** dea:entity-ecosystem-actor · **Alias:** EA · **Building block:** L1-external-parties  
**Catalogue identifier:** urn:opendea:catalog:ecosystem-actors  
**Normative sources:** [DEA Metamodel](https://github.com/technehub-labs/dea-metamodel) · [OpenDEAM root model](https://github.com/technehub-labs/dea-architecture-framework)  
**Accountable catalogue owner:** Emmanuel A. Otchere  
**Illustrative enterprise:** OTCHERE Inc (fictional; examples only)

## Purpose and architectural position

This repository is the authoritative instance catalogue for **EcosystemActor** records: external parties whose relationship with a reference enterprise includes evidenced active or historically bounded value exchange. It provides stable, governed references for enterprise architects, business analysts, governance stewards, catalogue contributors and machine consumers.

EcosystemActor is an L1 ecosystem and value-network entity. It describes an external participant relative to an enterprise; it is not a generic organisation directory, party-identity registry, process actor register or platform inventory. The repository projects the normative DEA Metamodel contract into a governed catalogue with evidence, provenance, review and lifecycle controls.

**OTCHERE Inc is fictional**, not an actual organisation or reference enterprise for real-world research. It is used only in illustrations, exemplars and hypothetical use cases. It must never be treated as having real counterparties, contracts, transactions, legal identity or enterprise evidence. It is never a reference enterprise or evidence subject for candidate research.

## Conceptual model

An EcosystemActor assessment keeps five concerns distinct:

1. **External party** — the external participant being researched.
2. **Reference enterprise** — the actual enterprise relative to which exchange is assessed.
3. **Relationship and direction** — the specific exchange and inbound/outbound direction.
4. **Evidence and temporal context** — sources, claims, validity period, limitations and contradictions.
5. **Governance disposition** — research and owner-review decision.

~~~mermaid
flowchart LR
    R["Real reference enterprise"] <-->|"Evidenced value exchange"| X["External party candidate"]
    X --> K["actor_kind"]
    X --> D["exchange_directions"]
    X --> P["Evidence · provenance · validity · review"]
    X -. "separate identity concern" .-> I["Party / DigitalIdentity"]
    X -. "separate association" .-> A["Actor"]
    X -. "separate concern" .-> S["Stakeholder"]
    X -. "not the participant" .-> M["EcosystemPlatform"]
~~~

## Normative contract

The source contract is schemas/entities/ecosystem-actor.json in [DEA Metamodel](https://github.com/technehub-labs/dea-metamodel/blob/v1.0.0/schemas/entities/ecosystem-actor.json), metamodel version 1.0.0. The catalogue schema adds instance-level evidence, provenance and governance controls; it does not widen normative semantics.

- **actor_kind:** customer, supplier, partner, regulator, platform or competitor.
- **exchange_directions:** inbound and/or outbound, assessed independently of actor kind from the reference enterprise perspective.
- **external_references:** identifiers in external systems only; never substitutes for canonical OpenDEA identity or proof of Party identity.
- Canonical identity and lifecycle authority remain with OpenDEAM and the governed catalogue release process.

## Semantic boundaries

| Concept | Distinction |
|---|---|
| **Actor** | Agency or participation in an action. Any association with an EcosystemActor must be explicit, evidenced and separately governed. |
| **Stakeholder** | A party affected by or engaged with the enterprise, including parties without active value exchange. |
| **EcosystemPlatform** | A standing multi-sided platform construct, not the external party operating or providing a platform. |
| **Party / DigitalIdentity** | Identity and representation are governed separately. Names, domains, addresses and external references do not establish Party identity. |

A real-world party may have multiple semantic capacities, but catalogue records and relationships are not interchangeable. Do not create duplicate records or implied cross-catalogue associations to make concepts appear symmetrical.

## Knowledge assets

| Asset | Purpose |
|---|---|
| [Conceptual Model](docs/CONCEPTUAL-MODEL.md) | Entity purpose, conceptual structure, enterprise-relative qualification and semantic boundaries |
| [Classification Guide](docs/CLASSIFICATION-GUIDE.md) | Decision guidance for the six normative actor kinds and ambiguous cases |
| [Exchange Semantics](docs/EXCHANGE-SEMANTICS.md) | Inbound/outbound convention, exchange patterns and temporal qualification |
| [Evidence and Review](docs/EVIDENCE-AND-REVIEW.md) | Evidence hierarchy, claim mapping, provenance, corroboration and owner dispositions |
| [Public-Source Research](docs/PUBLIC-SOURCE-RESEARCH.md) | Multi-enterprise public research method, evidence grades and source controls |
| [Research Authorization](docs/RESEARCH-SCOPE-AUTHORIZATION.md) | Distinct public-source and enterprise-authorized research routes |
| [Illustrative Examples](docs/ILLUSTRATIVE-EXAMPLES.md) | Fictional worked examples and non-qualifying cases across the six actor kinds |
| [Scenario Test Matrix](docs/SCENARIO-TEST-MATRIX.md) | Positive, conditional and negative scenario tests with expected interpretations |
| [Foundations](docs/FOUNDATIONS.md) | Scope, admission logic, identity boundaries and catalogue governance |
| [Record Standard](docs/RECORD-STANDARD.md) | Normative instance envelope and record-level controls |
| [Public Research Programme](contributions/research-programmes/EA-PUBLIC-RESEARCH-001/README.md) | Bounded independent public-source research authorization |
| [Research Scope Authorization Template](contributions/RESEARCH-SCOPE-AUTHORIZATION-TEMPLATE.md) | Public-safe authorization metadata for non-public enterprise research |
| [Research Batch Manifest Template](contributions/RESEARCH-BATCH-MANIFEST-TEMPLATE.md) | Batch-level research authorization and traceability |
| [Candidate Dossier Template](contributions/CANDIDATE-DOSSIER-TEMPLATE.md) | CR-EA-CAT-03 dossier structure and relationship evidence |
| [EA-RESEARCH-001](contributions/candidates/EA-RESEARCH-001/README.md) | Superseded zero-candidate intake controls; closed to further intake |

## Repository structure

~~~
├── change-requests/          # Governed catalogue evolution
├── classifications/          # Approved classification guidance
├── contributions/            # Research programmes, batches and candidate dossiers
├── docs/                      # Conceptual, classification, evidence and governance guidance
├── entities/v1-alpha/         # Future admitted records; currently empty
├── reconciliation/            # Authorship and entity-system controls
├── schemas/                   # Metamodel projection and relationship schema
└── scripts/                   # Validation and index toolchain
~~~

## Candidate research and admission

CR-EA-CAT-16 establishes independent public-source research across multiple real enterprises. CR-EA-CAT-15 defines the separate canonical admission policy; public-source research can support admission only through the explicitly recognized CR-EA-CAT-16 authorization route and after the CR-EA-CAT-15 evidence and approval gates are satisfied. The catalogue owner authorizes the bounded programme and public-source method; this does not imply authorization or endorsement by any enterprise named in the sources. Each dossier identifies one actual reference enterprise, one external-party candidate and the specific exchange relationship.

CR-EA-CAT-10 remains the separate route for restricted, internal or non-public enterprise evidence and still requires attributable approval from the actual enterprise authority or explicitly delegated authority. Public-source research must not bypass this requirement. Candidate dossiers bind to the applicable programme or enterprise scope, version and research date. Batch-local keys are not canonical IDs.

Product/service listings, vendor capabilities, assets, expertise, sector presence and reputation are discovery leads, not proof of exchange. Evidence grades are:
- **E0:** discovery lead only; no specific relationship established.
- **E1:** one attributable public source asserts a specific relationship; provisional.
- **E2:** independent source or counterparty/official record corroborates the material relationship claim.
- **E3:** multiple independent sources, or authoritative counterparty/procurement/regulatory evidence plus corroboration, support identity, exchange and temporal status.

E0 is not eligible for candidate-corpus acceptance. E1 must be returned for corroboration or deferred. E2/E3 may be considered after semantic review. The five CR-EA-CAT-03 dispositions remain in force. Candidate-corpus acceptance is not canonical admission. A bounded search does not establish completeness. Do not infer relationships from prominence, sector, website, product, directory listing or likely future dealings.

## Governance invariants

1. OpenDEAM is the authority for entity allocation and lifecycle.
2. The DEA Metamodel is the normative source for the EcosystemActor field contract.
3. Catalogue schemas are projections, not alternative semantic authorities.
4. Canonical IDs are immutable; renames do not rewrite identity.
5. External references are identifiers, not identity resolution.
6. Actor, Stakeholder, EcosystemPlatform and Party remain distinct semantic concerns.
7. Candidate dossiers do not change canonical records, CATALOG.yaml or allocation state.
8. Party grounding, identity resolution, migration, cutover and production write paths require separate governance.
9. Retired records and their evidence are preserved, never deleted.

## Current state

The allocation receiver and conformance foundation are installed. The catalogue remains intentionally empty: zero canonical records and no admitted candidate dossiers. CR-EA-CAT-15 proposes the canonical admission policy and CR-EA-CAT-16 proposes the public-source research route. Neither proposal is effective until merged and validated. Existing enterprise-authorized research remains subject to CR-EA-CAT-10. No candidate is accepted and no canonical entity is created by this CR.

## Change control

Every change lands through a numbered change request and reviewed pull request. See the [change-request register](change-requests/README.md), [Contributing guide](CONTRIBUTING.md), [Foundations](docs/FOUNDATIONS.md) and [Record Standard](docs/RECORD-STANDARD.md).

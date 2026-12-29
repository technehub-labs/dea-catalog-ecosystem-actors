# Ecosystem Actor Catalogue

> The governed catalogue of external parties that actively exchange value with the enterprise.

**Layer:** L1 — Ecosystem & Value Network · **Entity:** `dea:entity-ecosystem-actor` · **Alias:** `EA` · **Building block:** `L1-external-parties`  
**Normative sources:** [DEA Metamodel](https://github.com/technehub-labs/dea-metamodel) · [OpenDEAM root model](https://github.com/technehub-labs/dea-architecture-framework)  
**Accountable catalogue owner:** Emmanuel A. Otchere

## Purpose

This repository is the authoritative instance catalogue for **EcosystemActor** records: external parties whose relationship with the enterprise includes active value exchange. The semantic category includes customers, suppliers, partners, regulators and competitors, subject to the normative `actor_kind` vocabulary and evidence-based admission.

It provides architects, analysts, governance stewards and machine consumers with stable, versioned references for the enterprise's external value network.

## Semantic boundary

| Concept | Distinction |
|---|---|
| **Actor** | Agency or participation in an action. An EcosystemActor may also be represented by an Actor, but that association must be explicit and evidenced. |
| **Stakeholder** | A party affected by or engaged with the enterprise, including parties without active value exchange. |
| **EcosystemPlatform** | A standing multi-sided structure hosted by the enterprise, not a participant record. |
| **Party / DigitalIdentity** | Identity and representation are governed separately. This catalogue does not mint Party identities or infer them from names, external references, archetypes or relationships. |

A real-world party may have multiple semantic capacities, but this does not make the catalogue records interchangeable. The catalogue must not duplicate records from Actors, Stakeholders or Ecosystem Platforms.

## Normative contract

The source contract is [`schemas/entities/ecosystem-actor.json`](https://github.com/technehub-labs/dea-metamodel/blob/main/schemas/entities/ecosystem-actor.json), metamodel version 1.0.0. The catalogue schema adds only instance-level evidence, provenance and governance controls.

- `actor_kind`: customer, supplier, partner, regulator, platform or competitor.
- `exchange_directions`: inbound and/or outbound.
- `external_references`: identifiers in external systems only; never substitutes for the canonical OpenDEA ID or proof of Party identity.

## Repository structure

```
├── change-requests/          # Governed catalogue evolution
├── classifications/          # Approved classification guidance
├── contributions/             # Evidence-backed candidate intake
├── docs/                      # Foundations and record standard
├── entities/v1-alpha/         # Future admitted records; currently empty
├── reconciliation/            # Authorship and entity-system controls
├── schemas/                   # Metamodel projection and relationship schema
└── scripts/                   # Validation and index toolchain (follow-on tranche)
```

This first foundation tranche establishes semantic scope, documentation and schema projection. The generated allocation pointer, immutable dependency pins, CI validators and `CATALOG.yaml` are installed in CR-EA-CAT-02 after CR-AR-FMWK-22 is merged and its OpenDEAM release is published. No entity records are admitted by this foundation.

## Admission and change control

Every change lands through a numbered change request and pull request. Candidate intake requires verifiable evidence and a stated admission rationale. Canonical admission requires review and provenance; a candidate submission is not a canonical assertion.

Cross-catalogue relationships may refer only to canonical target identifiers supported by the relevant catalogue contract. Missing or ambiguous targets are deferred; local substitute IDs and inferred relationships are prohibited.

## Governance invariants

1. OpenDEAM is the sole authority for entity allocation and lifecycle.
2. The DEA Metamodel is the normative source for the EcosystemActor field contract.
3. Catalogue schemas are projections, not alternative semantic authorities.
4. Canonical IDs are immutable; renames do not rewrite identity.
5. External references are identifiers, not identity resolution.
6. Actor, Stakeholder, EcosystemPlatform and Party remain distinct semantic concerns.
7. Catalogue bootstrap does not authorize Party identity, migration, cutover or production write-path changes.
8. Retired records and their evidence are preserved, never deleted.

**Current state:** foundation in progress; the catalogue is intentionally empty. Population is gated on a separate CR after allocation projection, receiver registration and conformance qualification.

See [Foundations](docs/FOUNDATIONS.md), [Record Standard](docs/RECORD-STANDARD.md), [Contributing](CONTRIBUTING.md) and the [change-request register](change-requests/README.md).

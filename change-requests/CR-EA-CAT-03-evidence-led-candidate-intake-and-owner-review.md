# CR-EA-CAT-03 — Evidence-Led Candidate Intake and Owner Review

**Status:** Proposed for review  
**Date:** 2026-12-29  
**Accountable catalogue owner:** Emmanuel A. Otchere  
**Depends on:** CR-EA-CAT-01; CR-EA-CAT-02; CR-AR-FMWK-22; CR-027; CR-014 reconciliation  
**Scope:** Candidate research dossiers, evidence qualification, semantic classification review and owner disposition only.

## 1. Objective

Establish a controlled, reproducible process for building an evidence-backed EcosystemActor candidate corpus and obtaining accountable owner review before any candidate is represented as a catalogue entity.

The catalogue is allocated, its receiver is installed, its empty posture is validated, and its portfolio registration reconciles with zero findings. These are prerequisites for candidate research, not evidence that any particular external party qualifies.

This CR authorizes the preparation and review of candidate dossiers in `contributions/`. It does not admit entity records or change the current empty catalogue posture.

## 2. Governing classification test

A candidate must be an identifiable external party whose evidenced relationship with the enterprise includes active value exchange. The classification must be supported by a specific, current or historically bounded exchange context—not merely by the party's existence, sector, public prominence, name, website, product, or possible future relationship.

Use only the metamodel-controlled `actor_kind` values:

- `customer`
- `supplier`
- `partner`
- `regulator`
- `platform`
- `competitor`

Use `exchange_directions` only where evidence supports `inbound` and/or `outbound`. Do not infer direction from `actor_kind`. Record uncertainty explicitly; do not force a classification to complete a dossier.

A candidate may be relevant to more than one catalogue concept. The dossier must explain why EcosystemActor is warranted and distinguish it from Actor, Stakeholder, EcosystemPlatform and Party/DigitalIdentity. Potential overlap is a review flag, not permission to copy, merge or cross-link records.

## 3. Evidence admissibility

Each candidate dossier must provide:

1. At least one resolvable, attributable source artifact.
2. Source title, publisher/issuing authority, URL or repository path, publication/effective date where available, retrieval date and source type.
3. A precise claim-to-evidence mapping: identify the passage, section, dataset field or repository artifact supporting each material assertion.
4. A reasoned explanation of how the evidence establishes an external party and active value exchange with the enterprise.
5. Any corroborating evidence, contradiction, limitation, temporal qualification or known uncertainty.

Preferred evidence order:

1. Primary enterprise records or authoritative systems of record that can be lawfully and appropriately used.
2. Contractual, regulatory, procurement, partnership, transaction or other published primary documents.
3. Official statements and registries issued by the party or a competent authority.
4. Reputable secondary sources, used as corroboration and never silently substituted for missing primary evidence.

A web presence, directory listing, search snippet, unsourced spreadsheet, inferred relationship, or name match alone is insufficient. Record access restrictions and source limitations. Do not place credentials, personal data or confidential commercial material in public candidate dossiers; reference an approved restricted evidence location where necessary.

## 4. Candidate dossier and identity discipline

Candidate dossiers are research artifacts, not entity instances. Store them under `contributions/candidates/<batch-id>/<candidate-key>/` using the template in `contributions/CANDIDATE-DOSSIER-TEMPLATE.md`.

- Use a batch-local research key such as `EA-CAND-0001`; it is not a canonical ID and must never be used as a catalogue reference.
- Do not mint, reserve, predict or copy a `dea:ecosystem-actor-*` identifier.
- Do not create entity YAML under `entities/v1-alpha/`.
- Do not change `CATALOG.yaml`, its counts, allocation pointer, dependency pins or schemas to represent dossiers.
- Preserve source snapshots or immutable artifact references where permitted; record checksums for retained files and preserve superseded evidence rather than overwriting it.
- Keep one dossier per distinct evidenced party hypothesis. Possible duplicates are linked as a review question; they are not merged.

The existing record standard's canonical-ID allocation contract remains unmodified. Any future candidate-to-entity promotion requires a separately qualified ID-system and admission gate.

## 5. Owner review and disposition

The accountable catalogue owner reviews each dossier against the classification test, evidence sufficiency, temporal validity, identity distinctness and cross-catalogue boundary. A reviewer must record a dated, attributable disposition with rationale and evidence references.

Allowed dispositions:

| Disposition | Meaning | Effect |
|---|---|---|
| `accept-for-candidate-corpus` | Evidence supports retaining the dossier as a qualified research candidate | Dossier remains in contributions; no entity is admitted |
| `return-for-evidence` | Potentially in scope but evidence or rationale is incomplete | Dossier remains unresolved; missing evidence is specified |
| `defer` | Scope, temporal status, identity or semantic boundary is unresolved | No promotion; preserve the reason and revisit trigger |
| `reject-out-of-scope` | Evidence does not establish EcosystemActor classification | Preserve disposition and rationale; do not create an entity |
| `duplicate-review` | Possible duplicate or same-party hypothesis requires comparison | Keep dossiers separate until a governed resolution exists |

No disposition in this CR means canonical approval, Party identity confirmation, Actor/Stakeholder association, relationship approval or migration authorization. An accepted dossier is still only a research candidate.

Where the owner has a conflict of interest or lacks the necessary domain evidence, record the limitation and obtain an explicitly named independent reviewer before disposition. Do not infer delegated approval authority from repository write access.

## 6. Batch controls and audit trail

Each research batch must include:

- A batch manifest with batch ID, scope, research date/window, compiler, sources searched and inclusion/exclusion method.
- A candidate inventory with stable batch-local keys and dossier paths.
- A source register with retrieval dates and immutable references/checksums where practicable.
- An explicit exclusion log for screened items that fail the threshold or are out of scope.
- An overlap/ambiguity register covering Actor, Stakeholder, EcosystemPlatform and Party/DigitalIdentity distinctions.
- Owner dispositions and unresolved questions.
- A reproducibility note sufficient for another reviewer to repeat the search and understand the selection boundary.

Do not claim population completeness from a bounded search. Report corpus size as a research count, not as canonical catalogue count.

## 7. Relationship and Party safeguards

This CR authorizes no relationship assertions. In particular:

- Do not infer Actor records or Actor-role fulfilment from an EcosystemActor candidate.
- Do not infer Stakeholder associations from impact, engagement or public visibility.
- Do not create EcosystemPlatform links from product, marketplace or hosting evidence alone.
- Do not infer, resolve, mint or reconcile Party or DigitalIdentity identities from names, domains, external references or candidate keys.
- Do not alter Value Stream served-party mappings or stage-level performer references.
- If a relationship is relevant to a dossier, record it as an unverified hypothesis with evidence and target-resolution requirements, not as a relationship instance.

Party grounding remains governed by CR-MET-029 and its separately controlled persistence, compatibility and release gates.

## 8. Acceptance criteria

- [ ] Candidate dossier template and batch manifest requirements are published.
- [ ] Every submitted dossier satisfies the evidence and traceability requirements or is explicitly returned/deferred/rejected.
- [ ] Candidate classification is reasoned against the normative actor-kind and exchange semantics.
- [ ] Owner review dispositions are attributable, dated and supported by rationale.
- [ ] Duplicate, ambiguity, temporal and cross-catalogue questions are preserved.
- [ ] No canonical IDs are minted and no entity YAML is added under `entities/v1-alpha/`.
- [ ] `CATALOG.yaml` remains generated, unchanged in entity counts and at zero candidates/zero canonical/zero retired until a future separately approved promotion contract.
- [ ] All catalogue CI gates pass and the batch is independently reproducible.

## 9. Explicit exclusions and subsequent gates

This CR does not authorize:

- Canonical record admission, entity-ID allocation or lifecycle promotion.
- Party identity grounding, Party/DigitalIdentity resolution or persistence implementation.
- Actor, Stakeholder or EcosystemPlatform conversion, merging or association.
- Value Stream served-party or performer mapping changes.
- Information Model schema changes.
- CR-024 consumer adoption, production references, migration, cutover or canonical write-path changes.
- Changes to the root-model allocation or its `planned` lifecycle.

A later CR must separately define candidate promotion, canonical ID generation, entity schema validation, duplicate resolution, owner approval evidence, catalogue-index generation for actual records, release/versioning and downstream consumer qualification. Any Party grounding or migration remains subject to its own authority and release gates.

## 10. Decision requested

Approve, approve with conditions, reject or defer this candidate-intake and owner-review contract. Until approved and merged, no candidate batch is treated as governed intake. Even after approval, only research dossiers and owner dispositions are in scope; canonical admission remains prohibited by this CR.

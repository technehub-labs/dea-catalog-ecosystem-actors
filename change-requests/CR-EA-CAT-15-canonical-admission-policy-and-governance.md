# CR-EA-CAT-15 — Canonical EcosystemActor Admission Policy and Governance

**Status:** Ratified by accountable catalogue owner  
**Date:** 2026-12-30  
**Ratification evidence:** PR #16 merged by the accountable catalogue owner to `main` at `a57acd9a952c614857c44124269e3c315f18512f` on 2026-12-30  
**Accountable catalogue owner:** Emmanuel A. Otchere  
**Depends on:** CR-EA-CAT-03; CR-EA-CAT-10; CR-EA-CAT-12; CR-EA-CAT-14

## 1. Objective

Define the policy boundary and accountable decision process for promoting an evidence-reviewed candidate into the canonical EcosystemActor catalogue. This is a ratified policy tranche. It does not implement ID allocation, create records, authorize research or admit entities.

## 2. Normative semantic contract

Canonical admission must conform to the pinned DEA Metamodel 1.0.0 EcosystemActor schema:

- Entity type is exactly `EcosystemActor`.
- Required fields and all property types/enums are governed by the pinned schema, not a catalogue-local redefinition.
- `actor_kind` is limited to customer, supplier, partner, regulator, platform and competitor.
- `exchange_directions`, when asserted, uses inbound and/or outbound and is supported independently by evidence.
- `external_references` remain identifiers in named external systems. They are not canonical OpenDEA IDs, Party-resolution keys or proof of identity.
- Relationship instances must conform to the pinned relationship-instance contract and separately governed target/relationship rules.

The metamodel schema is normative. The catalogue may add evidence, provenance and governance projection fields only where these do not widen or contradict the metamodel contract.

## 3. Admission states and decision separation

The following are distinct states and decisions:

1. **Intake candidate:** a dossier exists under an effective research authorization route. This does not assert correctness.
2. **Corroborated candidate:** attributable evidence supports subject distinctness, active value exchange, actor-kind classification and asserted exchange direction.
3. **Reviewed candidate:** the designated reviewer has assessed evidence sufficiency, temporal validity, scope fit, duplicate/conflict findings and relationship assertions.
4. **Canonical admission decision:** the authorized catalogue owner or explicitly delegated approver approves or rejects admission with an immutable decision reference.
5. **Canonical record:** a validated record is created only after approval, using the authoritative allocation mechanism and a controlled PR.
6. **Published release:** a canonical record becomes a consumer-visible catalogue member only through the separately qualified release process.

Candidate-corpus dispositions under CR-EA-CAT-03 and owner dossier review under CR-EA-CAT-12 do not constitute canonical admission approval.

## 4. Minimum admission evidence

A proposed admission dossier must demonstrate all of the following:

- **Subject distinctness:** evidence distinguishes the external party from similarly named parties, subsidiaries, brands, individuals, platforms and intermediaries to the extent material to the claim.
- **Value exchange and temporal state:** primary or otherwise authoritative evidence supports an actual current or historically bounded value-exchange relationship with the specifically identified reference enterprise, not merely a possible, announced, directory-listed, unbounded historical or future relationship. A historical relationship may be admitted only with an evidenced validity interval and a lifecycle state that does not imply current activity.
- **Temporal validity:** evidence establishes the relevant effective period and supports the lifecycle state requested at admission.
- **Classification:** the selected actor_kind and each exchange direction are individually reasoned and evidence-backed.
- **Source quality:** primary evidence is preferred; secondary sources corroborate but do not replace missing authoritative evidence for material claims.
- **Provenance:** every material assertion maps to a stable evidence key, source locator, source date/effective period, retrieval or custody metadata and an explanation of evidential relevance.
- **Conflict disclosure:** contradictions, gaps, uncertainty, duplicate candidates and unresolved identity conflicts are explicitly recorded; unresolved material conflicts block admission.
- **Research authorization:** evidence was collected under either (a) an approved and effective CR-EA-CAT-10 enterprise scope covering the enterprise subject, activity, period and source classes; or (b) the active CR-EA-CAT-17 public-source-independent programme, where all evidence relied upon is public, the research date is within the programme's effective period, and the activity/source class is permitted. The public-source route does not imply authorization or endorsement by the reference enterprise. Restricted, confidential or non-public evidence cannot be qualified under the public-source programme.

A minimum of one source is not automatically sufficient. Sufficiency is claim-specific and must support the complete admission case.

## 5. Identity, duplicates and external references

- Canonical identity represents the distinct external party, not a name string, web domain, address, product, contract, contact person or external identifier in isolation.
- Candidate similarity is a review trigger, not proof of sameness.
- Duplicate resolution must compare authoritative identity attributes, temporal continuity, legal/operational distinctions and evidence provenance.
- Unresolved same-party or different-party ambiguity blocks canonical admission.
- Merging records, transferring references, asserting successor/predecessor continuity or collapsing subsidiaries into a parent requires explicit evidence and a separately recorded decision.
- External references must retain their issuing system and identifier scope. They must never be used as the canonical ID or silently promoted to Party identity.
- No Party grounding or cross-catalogue association is implied by canonical EcosystemActor admission.

## 6. Lifecycle, versioning and retirement policy

- Initial lifecycle status must be justified by the evidence and the metamodel lifecycle vocabulary.
- A proposed or planned relationship must not be represented as active exchange.
- Changes to names, classifications, exchange directions, evidence, relationships or lifecycle state require an attributable change decision and preserved history.
- Rename does not create a new identity by itself.
- Retirement is non-destructive: preserve the canonical record, previous versions, evidence, decision references and inbound consumer history.
- Reactivation, successor/predecessor assertions and identity consolidation require explicit review and approval.
- Temporal assertions must retain effective dates; later evidence must not silently rewrite historical truth.

Detailed transition mechanics, semantic-version rules, immutable release manifests and consumer migration remain implementation topics for subsequent CRs.

## 7. Approval and separation of duties

The catalogue owner is accountable for canonical admission policy and approval unless a specific written delegation is recorded. Reviewers may assess evidence and recommend a disposition; they do not gain admission authority merely by performing dossier review.

Every admission decision must record:
- decision ID or immutable decision reference;
- subject candidate key and dossier revision;
- approve/reject outcome and rationale;
- reviewer and authorized approver identities and roles;
- decision date;
- evidence keys reviewed;
- conditions, exclusions and unresolved non-blocking limitations;
- superseded decision reference, where applicable.

The implementation must prevent a candidate disposition from being interpreted as canonical approval and prevent an unapproved record from entering the published catalogue.

## 8. ID allocation and release boundary

This CR does not specify or invent a canonical ID algorithm. CR-EA-CAT-16 records the verification of the exact pinned OpenDEAM v0.9.5 and DEA Metamodel 1.0.0 contracts. That verification found that OpenDEAM allocates the EcosystemActor *entity type* to this catalogue, while the metamodel supplies a lexical ID pattern; neither defines an instance-ID generation, collision-resolution or canonical namespace-allocation algorithm. The metamodel naming guide also contains examples inconsistent with its schema pattern.

No local allocator, hash/suffix algorithm or instance-ID convention is approved by this CR. Canonical record creation remains blocked until the upstream identity contract is reconciled and a governed implementation decision is approved.

## 9. Required conformance gates for subsequent implementation

Subsequent implementation CRs must provide synthetic tests for at least:

- sufficient versus insufficient active-exchange evidence;
- scope authorization and temporal validity;
- distinct-party versus duplicate/ambiguous identity;
- conflicting evidence and unresolved claims;
- actor_kind and exchange-direction justification;
- external-reference namespace isolation;
- candidate disposition versus canonical admission separation;
- approver authority and immutable decision evidence;
- lifecycle transitions, rename, retirement and reactivation;
- collision and immutable ID allocation using a verified normative contract;
- release exclusion of unapproved or invalid records.

## 10. Explicit exclusions

This CR:
- does not approve an actual enterprise research scope or authorize real-world research;
- does not populate candidate dossiers or evidence;
- does not accept, reject or defer any candidate;
- does not allocate canonical IDs or create canonical records;
- does not change the pinned metamodel schema or OpenDEAM allocation authority;
- does not authorize Party grounding, Actor/Stakeholder/EcosystemPlatform associations, Value Streams mappings, migration, cutover or production write paths;
- preserves OTCHERE Inc as fictional/figurative illustration only.

## 11. Acceptance criteria

- [x] Canonical admission is explicitly separated from candidate intake, candidate-corpus disposition, dossier review, record creation and publication.
- [x] Minimum evidence, identity distinctness, temporal validity, classification and conflict requirements are defined.
- [x] Duplicate and identity-conflict cases fail closed pending attributable resolution.
- [x] External references are explicitly separated from canonical identity and Party grounding.
- [x] Lifecycle, version-history and non-destructive retirement principles are defined.
- [x] Approval authority, evidence of decision and separation of duties are defined.
- [x] ID allocation is deferred pending verification of the pinned upstream contracts; CR-EA-CAT-16 records the verified limitation.
- [x] Subsequent conformance gates are specified.
- [x] No research authorization, candidate disposition, canonical ID or entity is created by this CR.

## 12. Implementation boundary

Ratified policy. Implementation proceeds only through separately reviewable CRs. Upstream instance-identity semantics remain unresolved and are a hard gate; this ratification does not authorize local ID generation, real-world research or canonical admission.

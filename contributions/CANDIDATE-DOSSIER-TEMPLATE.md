# EcosystemActor Candidate Dossier Template

Copy this file into contributions/candidates/<batch-id>/<candidate-key>/README.md only after the referenced research scope has an approved authorization record. Do not create an entity YAML record or canonical ID.

## Research authorization

- Approved research scope ID: [scope identifier]
- Authorization record path: [path under contributions/research-scopes/]
- Authorization version / commit: [immutable version or commit]
- Scope status at research start: [must be approved]
- Approved enterprise subject: [exactly as identified in scope record]
- Research batch ID: [batch identifier]
- Candidate key: [batch-local key, e.g. EA-CAND-0001; not a canonical ID]
- Researcher: [attributable actor]
- Research date: [YYYY-MM-DD]
- Research activity within approved scope: [specific permitted activity]

Gate: if the scope record is absent, not approved, expired, suspended, withdrawn or does not cover this activity, do not conduct research or create this dossier.

## Candidate research identity

- Candidate name as evidenced: [name]
- Known aliases / legal names: [evidence-backed values or Unknown]
- Temporal scope: [current, historical interval, or unresolved]

## Proposed EcosystemActor classification

- Proposed actor_kind: [customer | supplier | partner | regulator | platform | competitor | unresolved]
- Proposed exchange_directions: [inbound and/or outbound, each with evidence; otherwise Unknown]
- Enterprise exchange context: [specific evidenced exchange; do not infer]
- Why this is an external party: [reasoned explanation]
- Why EcosystemActor is appropriate: [classification rationale]
- Confidence and limitations: [explicitly state uncertainty]

## Evidence register

| Evidence key | Claim supported | Source title / publisher | Source type | Evidence class | Artifact URL or approved locator | Published/effective date | Retrieved date | Exact locator | Integrity reference | Access / handling restriction |
|---|---|---|---|---|---|---|---|---|---|---|
| E-01 | [claim] | [source] | [primary / official / secondary] | [public / restricted] | [public URL or approved non-sensitive locator] | [date or Unknown] | [YYYY-MM-DD] | [page, section, field, clause reference] | [checksum or N/A] | [public or approved access condition] |

Do not include confidential evidence, credentials, personal data, restricted source content, or copies of restricted artefacts in this public dossier. Confidential evidence is inadmissible to this public-repository workflow. Restricted evidence may be referenced only by an owner-approved, non-sensitive locator where the scope authorization explicitly permits its use and identifies the access control. If no safe locator is approved, do not cite or use that evidence in this public dossier.

## Semantic boundary review

- Actor overlap: [none / possible / evidenced; explain]
- Stakeholder overlap: [none / possible / evidenced; explain]
- EcosystemPlatform overlap: [none / possible / evidenced; explain]
- Party / DigitalIdentity: Unresolved unless separately grounded under its own authority.
- Possible duplicate dossiers or records: [keys/IDs and evidence, or None identified]
- Relationship hypotheses: [describe as hypotheses only, or None]

## Exclusions and contradictions

- Evidence against classification: [details or None found]
- Conflicting sources: [details or None found]
- Missing evidence: [specific requirements]
- Exclusion / defer rationale: [if applicable]

## Provenance

- Search method and sources searched: [reproducible description within approved scope]
- Original artifact locations: [public URLs or approved non-sensitive locators]
- Retained public artifact checksums: [values or Not retained, with reason]
- Restricted evidence reference and access owner: [approved non-sensitive locator and custodian, or None]
- Superseded evidence: [references; never overwrite history]

## Owner review

- Owner review status: [pending | completed]
- Reviewer: [name / role]
- Review date: [YYYY-MM-DD]
- Disposition: [Not yet decided while pending; otherwise one of the five CR-EA-CAT-03 values]
- Rationale: [specific findings against CR-EA-CAT-03 and approved scope]
- Conditions / follow-up: [actions and owner]
- Evidence reviewed: [one or more evidence keys from this dossier's evidence register]
- Decision reference: [immutable GitHub pull-request/issue URL or full 40-character commit SHA]
- Supersedes decision reference: [prior decision reference or None]

Disposition effect: this dossier is a research artifact only. Acceptance does not create an entity, allocate a canonical ID, confirm Party identity, approve relationships or authorize migration.

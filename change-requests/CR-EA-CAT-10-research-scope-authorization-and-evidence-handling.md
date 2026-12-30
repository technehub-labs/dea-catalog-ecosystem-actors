# CR-EA-CAT-10 — Real-World Research Scope Authorization and Evidence Handling

**Status:** Implemented  
**Date:** 2026-12-30  
**Accountable catalogue owner:** Emmanuel A. Otchere  
**Depends on:** CR-EA-CAT-03; CR-EA-CAT-06; CR-EA-CAT-09

## 1. Objective

Introduce a mandatory, attributable authorization gate before any real-world EcosystemActor candidate research begins. Establish a public-safe research-scope record, bind every authorized batch and dossier to that record, and define evidence classification and handling controls appropriate to a public repository.

This CR closes the gap between CR-EA-CAT-03's candidate research process and CR-EA-CAT-06's correction that OTCHERE Inc is fictional only. It does not select or approve an actual enterprise research subject.

## 2. Authorization principle

No real-world candidate research may begin until a separately identified actual enterprise scope is explicitly approved by the accountable enterprise authority or an explicitly delegated authority.

Approval must be attributable, auditable, effective for the research period and specific to the enterprise perimeter, purpose, temporal/geographic boundary, permitted activities, source classes and evidence-handling conditions. Repository write access, catalogue ownership, researcher preference, an illustrative scenario or a previous candidate disposition is not enterprise authorization.

OTCHERE Inc is a fictional/figurative enterprise for illustrations only. It is prohibited as the actual enterprise subject, evidence subject, candidate batch scope or basis for real-world relationship assertions.

## 3. Scope authorization record

Add a public-safe authorization template and guide. An approved scope record must capture:

- stable scope ID and version;
- actual enterprise name and attributable identity reference;
- accountable enterprise authority and approval evidence;
- included/excluded legal entities, affiliates, business units and perimeter;
- research purpose and intended use;
- actor kinds and exchange classes in scope;
- temporal and geographic boundaries;
- permitted research activities and source classes;
- privacy, contractual, confidentiality and publication restrictions;
- evidence custodian and access-handling controls;
- effective period, review/expiry trigger and change history.

Scope statuses are draft, proposed, approved, suspended, expired and withdrawn. Only approved is eligible to authorize research, and only within its effective period and approved boundaries. Material scope changes require renewed approval.

A scope record is public-safe metadata only. It must not contain confidential contracts, credentials, personal data, restricted source content or private contact details.

## 4. Mandatory intake gate

Before creating a research batch, candidate inventory row, dossier or collecting candidate evidence, the researcher must verify:

1. An authorization record exists under contributions/research-scopes/<scope-id>/.
2. It is approved by the accountable enterprise authority or explicitly delegated authority.
3. The decision is attributable and supported by a resolvable, auditable reference.
4. The approval is effective on the research date and not suspended, expired or withdrawn.
5. The enterprise subject, perimeter, purpose, temporal/geographic boundary, permitted activities and source classes cover the work.
6. The handling and publication restrictions can be complied with.

Every batch manifest and candidate dossier must reference the approved scope ID, version and immutable approval evidence. If authorization is absent, invalid, out of date or outside the activity, research is a hard stop. No candidate dossier or evidence collection is permitted.

## 5. Evidence handling

Evidence must be classified before use:

- **Public:** may be cited and, where lawful and permitted, retained in the repository subject to source terms and approved scope.
- **Restricted:** source content must not be copied into the public repository. It may be referenced only by an owner-approved non-sensitive locator, named custodian/access owner and explicit handling restriction, where the approved scope permits it.
- **Confidential:** excluded from this public-repository workflow. No confidential source content, extracts, summaries or identifying metadata may be uploaded or used as public dossier evidence. Any separate enterprise-controlled process is outside this CR and requires independent authorization.

Credentials, secrets and personal data must not be placed in public dossiers. Personal data must not be collected merely because it is available. If lawful basis, minimization, publication safety or contractual permission is uncertain, stop and obtain the required enterprise/privacy review.

## 6. Dossier and batch traceability

Update the candidate dossier template to require:
- approved scope ID, version, approval reference and status check;
- exact enterprise subject as defined in the scope;
- evidence class for each item;
- safe public URL or approved non-sensitive restricted locator;
- publication/effective and retrieval dates;
- exact safe locator and integrity reference where permitted;
- custodian/access restriction for restricted evidence.

Update the evidence guide to distinguish source publication date from event validity, require claim-to-evidence mapping, and prevent restricted/confidential content from entering the public repository. Update contribution guidance so closed EA-RESEARCH-001 cannot be mistaken for a valid scope or research precedent.

## 7. Governance boundaries

This CR authorizes no research on any actual enterprise. It does not approve a scope, candidate, evidence source, exchange relationship or candidate disposition. It does not:
- create candidate dossiers or populate a candidate corpus;
- create canonical EcosystemActor records or allocate IDs;
- confirm Party identity or establish Actor, Stakeholder or EcosystemPlatform associations;
- modify schemas, allocation rules, dependency pins or catalogue counts;
- authorize Value Stream mappings, migration, cutover or production write paths.

Candidate research remains subject to CR-EA-CAT-03 after scope approval. Canonical admission remains a separate future governance decision.

## 8. Acceptance criteria

- [x] A research-scope authorization guide defines authority, scope perimeter, approval evidence, validity, permitted activities and handling conditions.
- [x] A public-safe research-scope authorization template is added.
- [x] A research batch manifest template binds each batch to the approved scope ID, version and approval reference.
- [x] Contribution guidance imposes a hard stop before batch, dossier or evidence creation without effective approved scope.
- [x] Candidate dossier template requires scope ID, version, immutable approval reference and research date.
- [x] CI validator checks candidate dossiers and batch manifests against approved scope records and rejects confidential evidence classification.
- [x] Evidence guidance distinguishes public, restricted and confidential handling.
- [x] Public dossiers prohibit confidential content, credentials, secrets and personal data.
- [x] Restricted evidence can be referenced only by approved non-sensitive locator and custodian where the scope permits it.
- [x] Stale OTCHERE Inc research-subject instructions are removed; its fictional-only boundary is explicit.
- [x] README links to the authorization guide and template.
- [x] No actual enterprise scope is approved or selected by this CR.
- [x] No candidate, canonical entity, schema, allocation rule, dependency pin or production integration is added or changed.
- [x] Allocation and empty-catalogue conformance workflows pass.

## 9. Implementation record

Implemented via PR #10 and merged to `main` in commit `6b66b2ef57fd94f5b44ae46f52c4f7ddd13b1109` on 2026-12-30. The post-merge `validate-catalogue` and `validate-allocation` push workflows both completed successfully (run #24). The research-scope authorization validator is included in the catalogue workflow and passed. `CATALOG.yaml` remains empty: zero entities, candidates, canonical records and retired records; no research scope has been approved by this CR. This implementation establishes authorization and evidence-handling controls only. It does not authorize or commence real-world research.

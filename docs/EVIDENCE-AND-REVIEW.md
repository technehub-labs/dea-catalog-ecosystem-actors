# Evidence, Provenance and Owner Review

## 1. Purpose

This guide operationalises the evidence and review controls established by CR-EA-CAT-03, subject to the prior research-scope authorization gate in CR-EA-CAT-10. It applies to candidate research concerning a separately identified real enterprise only where an approved, effective scope record covers the work. OTCHERE Inc is figurative only and may appear only in explicitly fictional examples; it is not an actual enterprise or evidence subject.

A candidate dossier is a traceable research argument. It is not a canonical entity record, a Party identity assertion or a claim that the candidate corpus is complete.

## 2. Mandatory authorization gate

Before research collection begins, the researcher must verify that:

1. A scope record exists under contributions/research-scopes/<scope-id>/.
2. Its status is approved, with an attributable decision by the accountable enterprise authority or explicitly delegated authority.
3. The approval evidence is resolvable and immutable or otherwise auditable.
4. Its effective period includes the research date.
5. The actual enterprise subject, included entities, purpose, temporal coverage, permitted activities and source classes cover the proposed work.
6. Evidence-handling, privacy, contractual and publication restrictions are understood and can be followed.

A missing, draft, proposed, rejected, suspended, expired or withdrawn scope is a hard stop. Do not start research, create candidate dossiers, populate batch inventories or collect candidate evidence under such a scope. A scope change that materially alters the enterprise perimeter, purpose, source permissions, temporal boundary or handling conditions requires renewed approval before affected work continues.

Repository access, a catalogue owner's preference, an illustrative example, a previous research batch, or a candidate disposition does not constitute enterprise authorization. OTCHERE Inc must never be entered as the actual enterprise subject.

## 3. Evidence hierarchy

Prefer evidence in this order, subject to lawful access, relevance, scope authorization and source integrity:

1. Primary enterprise records — authoritative contracts, procurement records, billing, delivery, service, transaction, regulatory or operational systems that can appropriately be cited.
2. Primary contractual or transactional artefacts — executed agreements, purchase orders, invoices, delivery/acceptance records, licences, formal filings and transaction records.
3. Official statements and registers — statements or registers issued by the external party or competent authority, where they directly support the relevant claim.
4. Reputable secondary sources — independent reporting or analysis used as corroboration, not as a substitute where primary evidence is reasonably available.

A public website, search result snippet, generic directory, unsourced spreadsheet, company profile or product description does not establish active exchange by itself. Evidence hierarchy does not override the permitted source classes in the approved scope.

## 4. Evidence classification and handling

Every evidence item must be classified before it is cited or retained in the repository:

| Evidence class | Public-repository treatment |
|---|---|
| Public | May cite a resolvable public source and retain only material permitted by its licence, terms and scope authorization. |
| Restricted | Do not copy or upload source content. Cite only an owner-approved, non-sensitive locator, custodian/access owner and handling restriction where the scope explicitly permits it. |
| Confidential | Excluded from this public-repository workflow. Do not upload, quote, summarize sensitive contents, expose metadata that itself is confidential, or use it as dossier evidence under this workflow. A separate enterprise-controlled process would require its own authorization and is outside this CR. |

Credentials, secrets, personal data, special-category data and private contact details must not be placed in public dossiers. Do not collect personal data merely because it appears in a source. If a public source contains personal data, cite only what is necessary and lawful, minimize it, and do not reproduce the personal data in the dossier. If lawful basis, minimization or publication safety is uncertain, stop and obtain the required enterprise/privacy review.

Restricted evidence is usable only where the approved scope names the permitted source class, access custodian and non-sensitive locator mechanism. If the researcher cannot cite a safe locator without disclosing restricted information, the item must not be used in the public dossier.

## 5. Claim-to-evidence mapping

Every material assertion must map to one or more evidence entries. Each entry should record:

| Attribute | Required content |
|---|---|
| Evidence ID | Stable dossier-local reference |
| Claim supported | Exact proposition the source is used to support |
| Title and publisher | Source title and issuing/publishing body |
| Source type | Contract, transaction, official registry, enterprise record, announcement, reporting, etc. |
| Evidence class | Public or restricted |
| URL or approved locator | Resolvable public source or owner-approved non-sensitive restricted reference |
| Publication/effective date | Date of source or the event's effective period |
| Retrieval date | Date the researcher accessed the source |
| Exact locator | Clause, page, section, transaction reference or other precise locator that is safe to disclose |
| Integrity reference | Commit, immutable URL, checksum or other reproducibility reference where permitted |
| Limitations | What the source does not establish, uncertainty, scope and access constraints |

A dossier must distinguish source publication date from the date of the relationship or event. Do not silently treat one as the other. Do not publish hashes or metadata if those values themselves reveal confidential information.

## 6. Corroboration and contradiction

Corroboration should increase confidence in a claim, not merely repeat the same underlying announcement. Where possible, use sources with independent provenance.

Record corroborating evidence and which claim it strengthens; contradictions, including differences in dates, legal names, status or exchange description; missing primary evidence and the reason it is unavailable; source limitations, including promotional bias or indirect reporting; and unresolved ambiguity about distinct parties, subsidiaries, trading names or intermediaries.

Do not resolve identity ambiguity by selecting the most familiar name. Keep candidate keys dossier-local and use the duplicate-review disposition when needed.

## 7. Temporal validity

For every relationship claim, record the best-supported validity period:
- start date, if established;
- end date, if established;
- whether the relationship is active, historical, planned, speculative or unknown;
- date of last verification;
- whether the source is contemporaneous or retrospective.

If the current status cannot be verified, say so. An old contract or historical transaction may establish a historical relationship, but it does not establish that the relationship remains active today.

## 8. Research discipline and illustrative use

A real-world candidate research batch must name and define its actual enterprise scope before evidence collection begins, and must reference the approved scope ID and version in its batch manifest and every dossier.

OTCHERE Inc may be used in fictional examples with role-based labels such as “Illustrative Supplier A”. Such examples must be explicitly marked hypothetical and kept outside candidate inventories, candidate dispositions and canonical catalogue records. Never imply that OTCHERE Inc has actual suppliers, customers, partners, regulators, platforms or competitors.

Do not place credentials, personal data, confidential commercial material or restricted enterprise records into public repository dossiers. For restricted evidence in an approved real-world scope, record only an owner-approved non-sensitive reference and access limitation.

## 9. Review dispositions

Use only the CR-EA-CAT-03 dispositions:

| Disposition | Meaning |
|---|---|
| accept-for-candidate-corpus | Sufficiently supported for inclusion in the research candidate corpus; not canonical approval |
| return-for-evidence | Potentially in scope, but evidence or claim mapping is insufficient |
| defer | Unresolved timing, identity, scope or dependency prevents a decision |
| reject-out-of-scope | Evidence does not support EcosystemActor scope or the candidate is outside scope |
| duplicate-review | Possible duplicate or overlapping identity requires separate review |

Each disposition needs a rationale, reviewer/owner attribution, date and any conditions or follow-up actions. Acceptance for the candidate corpus does not allocate a canonical ID and must not be represented as catalogue admission. A disposition cannot cure absent or invalid scope authorization.

## 10. Candidate dossier review lifecycle

Each dossier declares `Owner review status` as `pending` or `completed`. Pending dossiers have no disposition. A completed review must use exactly one CR-EA-CAT-03 disposition and record reviewer, ISO review date, rationale, evidence keys reviewed and an immutable decision reference. The validator confirms that every reviewed evidence key exists in the dossier evidence register. Superseded decisions remain recoverable in Git history and are explicitly referenced; do not erase or silently replace review history. A completed disposition is a research-governance decision only and never a canonical admission decision.

## 11. Batch controls and reproducibility

Each authorized research batch must include:
- approved scope ID, version, immutable approval reference and validity check;
- batch manifest and scope statement;
- candidate inventory with dossier-local keys;
- source register with retrieval dates and immutable references/checksums where safe and permitted;
- evidence-class and access-handling classification;
- exclusion log;
- overlap and ambiguity register;
- owner dispositions and unresolved questions;
- reproducibility note describing search boundaries, methods and known gaps.

A bounded search is not evidence of completeness. State the sectors, source classes, time window, search terms or other practical limits used. Preserve excluded candidates and reasons sufficiently to avoid repeating the same unsupported assumptions, subject to the same evidence-handling restrictions.

## 12. Separation of governance stages

Candidate research and owner review do not authorize canonical EcosystemActor record creation or ID allocation; Party identity resolution or persistence; Actor, Stakeholder or EcosystemPlatform associations; Value Stream performer or stage-actor mappings; schema changes, migration, cutover or production write paths. Those activities require their own explicit change requests, authority and conformance gates.

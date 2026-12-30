# Evidence, Provenance and Owner Review

## 1. Purpose

This guide operationalises the evidence and review controls established by CR-EA-CAT-03. It applies to candidate research dossiers concerning parties proposed for the EcosystemActor catalogue in relation to a separately approved enterprise scope. **OTCHERE Inc is figurative only** and may appear only in explicitly fictional examples; it is not an actual enterprise or evidence subject.

A candidate dossier is a traceable research argument. It is not a canonical entity record, a Party identity assertion or a claim that the candidate corpus is complete.

## 2. Evidence hierarchy

Prefer evidence in this order, subject to lawful access, relevance and source integrity:

1. **Primary enterprise records** — authoritative contracts, procurement records, billing, delivery, service, transaction, regulatory or operational systems that can appropriately be cited.
2. **Primary contractual or transactional artefacts** — executed agreements, purchase orders, invoices, delivery/acceptance records, licences, formal filings and transaction records.
3. **Official statements and registers** — statements or registers issued by the external party or competent authority, where they directly support the relevant claim.
4. **Reputable secondary sources** — independent reporting or analysis used as corroboration, not as a substitute where primary evidence is reasonably available.

A public website, search result snippet, generic directory, unsourced spreadsheet, company profile or product description does not establish active exchange by itself.

## 3. Claim-to-evidence mapping

Every material assertion must map to one or more evidence entries. Each entry should record:

| Attribute | Required content |
|---|---|
| Evidence ID | Stable dossier-local reference |
| Claim supported | Exact proposition the source is used to support |
| Title and publisher | Source title and issuing/publishing body |
| Source type | Contract, transaction, official registry, enterprise record, announcement, reporting, etc. |
| URL or repository path | Resolvable source location, subject to access controls |
| Publication/effective date | Date of source or the event's effective period |
| Retrieval date | Date the researcher accessed the source |
| Exact locator | Clause, page, section, transaction reference or other precise locator |
| Integrity reference | Commit, immutable URL, checksum or other reproducibility reference where available |
| Limitations | What the source does not establish, uncertainty, scope and access constraints |

A dossier must distinguish source publication date from the date of the relationship or event. Do not silently treat one as the other.

## 4. Corroboration and contradiction

Corroboration should increase confidence in a claim, not merely repeat the same underlying announcement. Where possible, use sources with independent provenance.

Record:
- corroborating evidence and which claim it strengthens;
- contradictions, including differences in dates, legal names, status or exchange description;
- missing primary evidence and the reason it is unavailable;
- source limitations, including promotional bias or indirect reporting;
- unresolved ambiguity about distinct parties, subsidiaries, trading names or intermediaries.

Do not resolve identity ambiguity by selecting the most familiar name. Keep candidate keys dossier-local and use the duplicate-review disposition when needed.

## 5. Temporal validity

For every relationship claim, record the best-supported validity period:

- start date, if established;
- end date, if established;
- whether the relationship is active, historical, planned, speculative or unknown;
- date of last verification;
- whether the source is contemporaneous or retrospective.

If the current status cannot be verified, say so. An old contract or historical transaction may establish a historical relationship, but it does not establish that the relationship remains active today.

## 6. Research discipline and illustrative use

A real-world candidate research batch must name and define its actual enterprise scope before evidence collection begins. Each dossier must identify a specific exchange with the approved enterprise and map the claim to attributable evidence.

OTCHERE Inc may be used in fictional examples with role-based labels such as “Illustrative Supplier A”. Such examples must be explicitly marked hypothetical and kept outside candidate inventories, candidate dispositions and canonical catalogue records. Never imply that OTCHERE Inc has actual suppliers, customers, partners, regulators, platforms or competitors.

Do not place credentials, personal data, confidential commercial material or restricted enterprise records into public repository dossiers. For restricted evidence in an approved real-world scope, record only an owner-approved non-sensitive reference and access limitation.

## 7. Review dispositions

Use only the CR-EA-CAT-03 dispositions:

| Disposition | Meaning |
|---|---|
| `accept-for-candidate-corpus` | Sufficiently supported for inclusion in the research candidate corpus; not canonical approval |
| `return-for-evidence` | Potentially in scope, but evidence or claim mapping is insufficient |
| `defer` | Unresolved timing, identity, scope or dependency prevents a decision |
| `reject-out-of-scope` | Evidence does not support EcosystemActor scope or the candidate is outside scope |
| `duplicate-review` | Possible duplicate or overlapping identity requires separate review |

Each disposition needs a rationale, reviewer/owner attribution, date and any conditions or follow-up actions. Acceptance for the candidate corpus does not allocate a canonical ID and must not be represented as catalogue admission.

## 8. Batch controls and reproducibility

Each batch must include the CR-EA-CAT-03 controls:

- batch manifest and scope statement;
- candidate inventory with dossier-local keys;
- source register with retrieval dates and immutable references/checksums where possible;
- exclusion log;
- overlap and ambiguity register;
- owner dispositions and unresolved questions;
- reproducibility note describing search boundaries, methods and known gaps.

A bounded search is not evidence of completeness. State the sectors, source classes, time window, search terms or other practical limits used. Preserve excluded candidates and reasons sufficiently to avoid repeating the same unsupported assumptions.

## 9. Separation of governance stages

Candidate research and owner review do not authorize:
- canonical EcosystemActor record creation or ID allocation;
- Party identity resolution or persistence;
- Actor, Stakeholder or EcosystemPlatform associations;
- Value Stream performer or stage-actor mappings;
- schema changes, migration, cutover or production write paths.

Those activities require their own explicit change requests, authority and conformance gates.

# Research Scope Authorization

## 1. Purpose

This guide defines the mandatory authorization gate for real-world EcosystemActor candidate research introduced by CR-EA-CAT-10. It operates before the candidate-intake and owner-review process in CR-EA-CAT-03.

No real-world research batch, candidate inventory, candidate dossier or candidate evidence collection may begin until an actual enterprise scope has been separately approved by the accountable enterprise authority or explicitly delegated authority.

OTCHERE Inc is fictional and may be used only in illustrations. It is never an actual enterprise subject or evidence source.

## 2. What constitutes an approved scope

A research scope is an attributable authorization decision with a defined boundary, not merely a document, a statement of interest or permission to access the repository.

The record must identify:
- the actual enterprise and an attributable identity reference;
- the authority accountable for authorizing the research;
- the approval decision and resolvable evidence reference;
- included and excluded entities, affiliates and business units;
- purpose, intended use and permitted research activities;
- actor kinds, exchange classes and temporal/geographic boundaries;
- permitted source classes and evidence custodians;
- privacy, contractual, confidentiality and publication restrictions;
- effective period, review/expiry trigger and change history.

Use the Research Scope Authorization Template. Store records under contributions/research-scopes/<scope-id>/. Only public-safe authorization metadata belongs in this repository.

## 3. Authority and approval evidence

Approval must be made by the accountable authority for the actual enterprise or an explicitly delegated authority whose delegation is itself attributable and in scope. The record must cite an auditable decision, such as an approved enterprise change/decision record or other immutable controlled reference.

The following do not constitute approval:
- repository write or merge permission;
- the catalogue owner's role absent enterprise authorization;
- researcher self-approval;
- a fictional example or prior illustrative scenario;
- a candidate dossier, candidate disposition or public web presence;
- a scope template with fields filled but no approval decision.

If the enterprise authority or delegation cannot be verified, status must not be set to approved.

## 4. Status and validity

Use only these scope statuses:

| Status | Meaning | Research permitted? |
|---|---|---|
| draft | Being prepared; no approval decision | No |
| proposed | Submitted for authority review | No |
| approved | Attributable approval is evidenced and effective | Yes, within the approved boundary |
| suspended | Temporarily stopped by authority or control failure | No |
| expired | Effective period ended or review trigger lapsed | No |
| withdrawn | Approval revoked | No |

Approved scopes must carry explicit ISO start and end dates; open-ended or ambiguous intervals do not authorize research. Record `Status effective date` whenever the current status changes to suspended, expired or withdrawn. The validator blocks research dated on or after that transition and rejects missing or future transition dates. Historical work remains assessable only when its recorded research date falls inside the approved effective period and strictly before the later status transition. A currently approved status does not override an expired effective period. Recheck status before each batch and when a material scope change or suspension notice occurs. Material changes to enterprise perimeter, purpose, permitted source classes, handling constraints or temporal/geographic boundary require renewed approval before affected work resumes.

## 5. Intake hard stop

Before any batch or dossier is created, confirm that:
1. the approved scope record exists and is versioned;
2. its approval evidence is attributable and resolvable;
3. the actual enterprise subject and perimeter are unambiguous;
4. status is approved and effective;
5. the proposed research activity exactly matches one of the semicolon-separated permitted activity labels, and its source class is permitted;
6. privacy, contractual and publication restrictions can be met.

Every batch manifest and dossier must reference scope ID, version and immutable approval evidence. An invalid or out-of-scope authorization is a hard stop, not a candidate disposition.

## 6. Evidence handling

Classify each item as public, restricted or confidential before use.

- Public evidence may be cited subject to source terms and approved scope.
- Restricted evidence may be referenced only through an owner-approved non-sensitive locator and named custodian/access owner, where the scope explicitly permits it. Never copy restricted content into the public repository.
- Confidential evidence is excluded from this public-repository workflow. Do not upload, quote, summarize or expose identifying metadata from confidential sources here.

Never publish credentials, secrets or personal data. Do not collect personal data merely because it is available. If lawful basis, minimization, source permission or publication safety is uncertain, stop and obtain the required enterprise/privacy review.

## 7. Separation of authority

Scope approval authorizes only the research activity expressly described. It does not establish that any candidate qualifies, authorize candidate acceptance, create canonical records, allocate IDs, confirm Party identity, approve cross-catalogue associations or permit migration and production writes. These remain separately governed decisions.

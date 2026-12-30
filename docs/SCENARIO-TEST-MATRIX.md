# Illustrative Scenario Test Matrix

> **Synthetic test material only.** Every enterprise, external-party label, event and artefact in this matrix is fictional. OTCHERE Inc is figurative and is used only to avoid naming specific real entities. No row is evidence, a candidate dossier, a corpus admission or a canonical record.

## 1. Purpose

This matrix tests whether classification guidance distinguishes:
- an external party from an internal or individual contact;
- an evidenced exchange from mere presence, capability, intent or market overlap;
- actor kind from exchange direction;
- a plausible classification from an automatic qualification decision;
- hypothetical teaching examples from real research evidence.

The matrix is an interpretive aid. It does not amend the DEA Metamodel enum, redefine value exchange or authorize catalogue admission.

## 2. Positive and conditional illustrative cases

| ID | Hypothetical facts | Illustrative actor kind | Direction from OTCHERE Inc perspective | Expected interpretation |
|---|---|---|---|---|
| EA-S01 | OTCHERE Inc receives and accepts a component delivery from Illustrative Supplier A under a fictional purchase arrangement; payment is also made. | supplier | Inbound component; outbound payment and acceptance information | Supplier classification is illustrated. Record each flow separately; actor kind does not determine direction. |
| EA-S02 | OTCHERE Inc delivers a managed service to Illustrative Customer B and receives payment and service requirements. | customer | Outbound service; inbound payment and requirements | Customer classification is illustrated. Both flows are assessed independently. |
| EA-S03 | OTCHERE Inc and Illustrative Partner C jointly deliver a fictional solution, contributing expertise and exchanging delivery outputs. | partner | Potentially both | Partnership requires evidence of the actual cooperative arrangement and delivery in a real dossier. |
| EA-S04 | OTCHERE Inc subscribes to Illustrative Platform Provider D, receives hosted service and sends fees, configuration and operational data. | platform | Inbound service; outbound fees/configuration/data | The provider is the external party; it is not the EcosystemPlatform construct. |
| EA-S05 | OTCHERE Inc submits a fictional licence application and fee to Illustrative Authority E, which issues a case-specific permission and decision. | regulator | Outbound filing/fee; inbound decision/permission | A specific, attributable regulatory interaction is illustrated. Mere statutory jurisdiction would not qualify. |
| EA-S06 | Illustrative Rival F and OTCHERE Inc exchange documented bids, counter-proposals and responses in a defined competitive tender. | competitor — conditional | Potentially both, depending on the exchanged proposal, response and decision artefacts | This is a review case, not automatic qualification. A real dossier must explain why the specific interaction constitutes the required value-exchange relationship under the approved scope and normative contract. Market rivalry alone is insufficient. |

## 3. Negative and non-qualifying cases

| ID | Hypothetical facts | Expected result | Reason |
|---|---|---|---|
| EA-N01 | Illustrative Vendor G appears in a public supplier directory but no procurement or delivery occurs. | Do not qualify | Directory presence does not evidence exchange. |
| EA-N02 | Illustrative Platform H is popular in the market, but OTCHERE Inc has no account, subscription or use. | Do not qualify | Platform availability and market prominence are not enterprise relationships. |
| EA-N03 | Illustrative Authority I has statutory jurisdiction over OTCHERE Inc but no case-specific interaction is evidenced. | Do not qualify on this basis alone | General jurisdiction is not a demonstrated exchange. |
| EA-N04 | Illustrative Rival J offers similar products and appears in the same market analysis. | Do not qualify | Market overlap is not a specific competitive exchange. |
| EA-N05 | OTCHERE Inc and Illustrative Supplier K sign a future-dated agreement, but service commencement has not occurred. | Planned; not active exchange | Contractual intent does not establish an active exchange. A separately evidenced historical exchange, if any, must be assessed on its own facts. |
| EA-N06 | An individual at Illustrative Customer L is copied on correspondence but no separate personal exchange exists. | Do not create a separate individual EcosystemActor | A contact or representative is not automatically a distinct external party. |
| EA-N07 | An old announcement names Illustrative Partner M, but no operational activity, dates or current/historical exchange can be established. | Defer or return for evidence | Announcement alone does not substantiate execution, temporal bounds or exchange. |
| EA-N08 | Illustrative Supplier N is listed as an approved vendor, but no order, delivery, service consumption or other exchange is evidenced. | Do not qualify yet | Approval/listing is not proof of a transaction or active value exchange. |

## 4. Test assertions

A reviewer applying the guidance should reach these outcomes:

1. No positive example becomes a candidate dossier or canonical record merely by appearing here.
2. Actor kind and each direction are reasoned independently.
3. Reciprocal flows are decomposed into originating party, receiving party and value item.
4. The regulator case requires a specific interaction, not jurisdiction alone.
5. The competitor case remains conditional and requires explicit explanation of the qualifying exchange; market overlap alone fails.
6. Planned, speculative and unknown temporal states are not described as active.
7. A person acting as a contact is not automatically a separate EcosystemActor.
8. Any real-world assessment requires a separately approved actual enterprise scope and attributable evidence.
9. OTCHERE Inc and all illustrative labels remain fictional; no actual counterparties or events are asserted.

## 5. Governance and use

Use this matrix for documentation review, contributor training and test-case design only. Do not use it to seed `contributions/candidates/`, assign batch keys, allocate canonical IDs, ground Party identity or create cross-catalogue associations. Any future executable validator or machine-readable test fixture requires a separate change request and must preserve these distinctions.

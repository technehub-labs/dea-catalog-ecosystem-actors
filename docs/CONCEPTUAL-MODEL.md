# EcosystemActor Conceptual Model

## 1. Definition and purpose

An **EcosystemActor** is an external party that actively exchanges value with a reference enterprise. It is a catalogue-level representation of a participant in the enterprise's external value network. It is not a general-purpose directory entry for every organisation, person, institution, digital service or public body that may be relevant to the enterprise.

The catalogue answers a deliberately narrow question:

> Which external parties have an evidenced, attributable relationship involving active value exchange with the reference enterprise, and how should that relationship be classified?

**OTCHERE Inc is a figurative enterprise**, used only in illustrations, exemplars and use cases that avoid naming specific real entities. It is not an actual enterprise or a subject for real-world evidence collection. The model's enterprise-relative qualification is generic: a real-world catalogue assessment requires a separately approved real enterprise scope; illustrative scenarios must be labelled fictional.

## 2. Conceptual structure

```mermaid
flowchart LR
    E["Illustrative enterprise\nOTCHERE Inc (fictional)"] <-->|"Evidenced value exchange\ninbound and/or outbound"| X["External party"]
    X --> K["actor_kind\ncustomer · supplier · partner\nregulator · platform · competitor"]
    X --> D["exchange_directions\ninbound · outbound"]
    X --> P["Evidence and provenance"]
    X -. "separate, governed identity concern" .-> I["Party / DigitalIdentity"]
    X -. "possible distinct representation" .-> A["Actor"]
    X -. "possible distinct representation" .-> S["Stakeholder"]
    X -. "not the participant itself" .-> M["EcosystemPlatform"]
```

The solid relationship is the qualifying exchange context. The dashed links indicate concepts that may be relevant in a wider enterprise model but are not implied by EcosystemActor classification.

## 3. Core dimensions

| Dimension | Question answered | Authority |
|---|---|---|
| External party | What external participant is being described? | Evidence and later identity governance |
| Actor kind | What kind of ecosystem role best characterises the party in this relationship context? | DEA Metamodel controlled vocabulary |
| Exchange direction | In which direction does value flow between the party and reference enterprise? | Evidence-based assessment |
| Evidence | What attributable sources substantiate each assertion? | CR-EA-CAT-03 |
| Temporal context | When was the relationship or supporting fact valid? | Source evidence and dossier assessment |
| Governance disposition | What is the current research/approval state? | CR-EA-CAT-03 and subsequent separate admission gate |

These dimensions must not be collapsed. A party's actor kind does not determine exchange direction; a source's mention of a party does not establish active exchange; and an external identifier does not resolve canonical identity.

## 4. Normative actor kinds

The metamodel vocabulary is fixed to:

- **Customer** — an external party receiving value from the enterprise in a customer relationship.
- **Supplier** — an external party providing goods, services, resources or other value to the enterprise in a supplier relationship.
- **Partner** — an external party participating in a cooperative arrangement that creates or exchanges value with the enterprise.
- **Regulator** — a competent public or delegated authority whose regulatory interaction with the enterprise forms part of an evidenced value-exchange context. Mere jurisdiction or general oversight is insufficient.
- **Platform** — an external platform provider or platform operator participating in an evidenced exchange with the enterprise. This is a party classification, not the EcosystemPlatform construct.
- **Competitor** — an external party in an evidenced competitive relationship with the enterprise. Market presence alone is not proof of a relationship involving active value exchange; the dossier must explain the specific exchange context and the applicable interpretation.

The descriptions above are interpretive guidance. They do not add enum values or replace the metamodel's normative definitions.

## 5. Semantic boundaries

| Nearby concept | What it represents | Why it is not interchangeable |
|---|---|---|
| Actor | Agency or participation in an action | An EcosystemActor may be represented as an Actor only through a separate, explicit and evidenced association. |
| Stakeholder | A party affected by or engaged with the enterprise | Stakeholder status can exist without active value exchange. |
| EcosystemPlatform | A multi-sided structure or platform construct in the ecosystem | The platform construct is not the same thing as the external party operating or providing a platform. |
| Party / DigitalIdentity | Identity, identity-bearing subject and digital representation concerns | Names, domains, addresses and external references do not establish Party identity. |
| Organisation | An organisational form or legal/administrative subject | Not every organisation has an evidenced active exchange with the reference enterprise. |
| Contact / person | An individual or contact point | A person must not be treated as a separate EcosystemActor merely because they appear in correspondence or a transaction record. |

## 6. Enterprise-relative qualification

Qualification is relational and contextual, not intrinsic. An organisation is not an EcosystemActor simply because it is large, well known, operates in a relevant sector, supplies a product category, or could plausibly transact with the enterprise.

For a real-world enterprise scope, each candidate assessment must establish:

1. The external party can be distinguished sufficiently for research purposes.
2. A specific exchange relationship with the approved enterprise scope is evidenced.
3. The evidence supports an active or historically bounded exchange, rather than a speculative, planned or merely possible relationship.
4. The proposed actor kind is supported by the nature of that relationship.
5. Each asserted exchange direction is supported independently.
6. Contradictory, stale, incomplete or ambiguous evidence is disclosed.

## 7. Relationship to catalogue state

The conceptual model does not itself create a record. Research progresses through the CR-EA-CAT-03 dossier dispositions. A candidate dossier may be accepted for the research corpus without being a canonical catalogue entity. Canonical identity, Party grounding and downstream associations remain separate governance decisions.

## 8. Related assets

- [Foundations](FOUNDATIONS.md)
- [Classification Guide](CLASSIFICATION-GUIDE.md)
- [Exchange Semantics](EXCHANGE-SEMANTICS.md)
- [Evidence and Review](EVIDENCE-AND-REVIEW.md)
- [Record Standard](RECORD-STANDARD.md)

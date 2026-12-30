# EcosystemActor Classification Guide

## 1. Purpose

This guide supports consistent research classification against the six `actor_kind` values defined by the DEA Metamodel. It is an interpretation aid, not an extension of the normative entity contract.

Classification is performed relative to the enterprise defined by the approved research scope and the specific evidenced relationship under assessment. **OTCHERE Inc is figurative only** and is used in hypothetical examples; it is not an actual enterprise or evidence subject. Do not classify an entity solely from its public identity, industry label, website wording or general market position.

## 2. Classification sequence

```mermaid
flowchart TD
    A["Identify an external party"] --> B{"Evidence of active or historically bounded value exchange with the enterprise defined by the approved scope?"}
    B -- "No / unknown" --> C["Do not qualify yet\nreturn for evidence, defer or reject"]
    B -- "Yes" --> D["Describe the evidenced exchange"]
    D --> E["Assess actor_kind independently"]
    E --> F["Assess inbound and outbound directions independently"]
    F --> G["Check semantic boundaries and overlap"]
    G --> H["Record rationale, limits and owner disposition"]
```

## 3. Actor-kind decision table

| Actor kind | Positive evidence pattern | Insufficient by itself | Common ambiguity |
|---|---|---|---|
| customer | Executed order, invoice, payment, service delivery, subscription or other direct evidence of value received by the party from the enterprise | A prospect list, enquiry, website visit or target market segment | A reseller may be customer, partner, or both depending on distinct evidenced arrangements |
| supplier | Purchase order, contract, invoice, payment, accepted delivery or service consumption by the enterprise | Supplier directory entry, product catalogue or generic vendor capability | A platform provider may also be a supplier where procurement evidence supports it |
| partner | Executed collaboration, joint delivery, co-development, distribution or other reciprocal arrangement | Partnership announcement without evidence that the relationship became operational | A partner may also be customer or supplier in a separate exchange |
| regulator | Case-specific filing, licence, inspection, regulatory service, required submission or documented regulatory interaction | The party's statutory jurisdiction over the enterprise or general publication of rules | A regulator is not automatically a supplier or customer because fees or filings exist; explain the relationship |
| platform | Contracted/operational use, tenant relationship, service access, platform fees, integration or documented platform-mediated exchange | The existence of a popular platform or the enterprise's ability to sign up | Distinguish the platform provider/operator from the EcosystemPlatform construct |
| competitor | Evidence of a specific competitive exchange context involving the enterprise, such as a documented bid, contested opportunity, competitive tender or directly evidenced market interaction | A company offering similar products or appearing in the same industry | Competitor classification needs particular care: explain how the specific evidence establishes active value exchange rather than merely market overlap |

A single external party may have more than one evidenced relationship. Do not force mutually exclusive classification if the metamodel allows one primary `actor_kind` only: document the ambiguity and seek owner disposition rather than inventing multi-valued semantics.

## 4. Actor kind is not exchange direction

The classification question is *what kind of party is this in the evidenced relationship?* Direction asks *which way does value flow?* These are separate assessments.

Examples:

- A supplier commonly provides inbound value, but may also receive outbound value such as payment. Do not assume the schema's inbound/outbound convention without applying the catalogue's defined enterprise-relative perspective.
- A customer commonly receives outbound value, but may provide inbound value such as payment, data or feedback.
- A regulator interaction may involve submissions, fees, decisions, permissions or compliance information in different directions.
- A platform relationship may involve services, data, access, fees and usage obligations in both directions.

Use [Exchange Semantics](EXCHANGE-SEMANTICS.md) for the direction convention and document the value exchanged.

## 5. Boundary tests

Before classifying, ask:

1. Is the subject an external party, rather than an internal business unit, process, capability, product or platform construct?
2. Is there evidence of a specific exchange with the enterprise defined by the approved scope?
3. Is the exchange active or historically bounded and relevant to the research scope?
4. Does the evidence support the proposed actor kind?
5. Are other kinds plausible under distinct arrangements?
6. Is the subject a person acting only as a contact or representative of another party?
7. Would classification accidentally imply Actor, Stakeholder, Party or EcosystemPlatform identity/association?
8. Are the claims time-bounded and corroborated where possible?

If the answer to the exchange test is no or unknown, do not qualify the candidate. Use the CR-EA-CAT-03 dispositions `return-for-evidence`, `defer` or `reject-out-of-scope` as appropriate.

## 6. Worked examples (hypothetical)

These examples are hypothetical illustrations only. They do not assert actual relationships and must not be copied into candidate dossiers as evidence.

| Scenario | Possible classification | Why qualification still depends on evidence |
|---|---|---|
| A firm hypothetically has an agreement to deliver managed services to the illustrative enterprise | supplier | Contract and evidence of delivery/active service are needed |
| An organisation and the illustrative enterprise and a hypothetical partner jointly deliver a defined customer solution | partner | The collaboration and operational exchange must be documented |
| A company appears in an online directory of cloud platforms | none yet | Listing does not establish use, procurement or exchange |
| A public authority issues a case-specific licence to the enterprise | regulator | The authority and interaction must be attributable and temporally bounded |
| A business submits an order to the enterprise and receives a delivered service | customer | Transaction or fulfilment evidence is required |
| A competitor appears in a public market map | none yet | Market overlap alone is not an evidenced exchange relationship |

## 7. Classification record

Every candidate dossier should record:

- proposed actor kind and the exact rationale;
- the exchange relationship and counterpart context;
- evidence references supporting the classification;
- plausible alternative classifications and why they were not selected;
- date range and current/historical status;
- uncertainty, contradiction and missing evidence;
- reviewer/owner disposition under CR-EA-CAT-03.

## 8. Controlled vocabulary

Allowed values are exactly: `customer`, `supplier`, `partner`, `regulator`, `platform`, `competitor`. Do not add subtypes as enum values. More detailed distinctions may be expressed in evidence-backed rationale or governed descriptive tags only where the record contract permits them.

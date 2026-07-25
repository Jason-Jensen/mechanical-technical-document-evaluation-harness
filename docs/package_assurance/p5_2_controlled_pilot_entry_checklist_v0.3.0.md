# P5.2 Controlled Pilot Entry Checklist

**Version:** 0.3.0

**Date:** 2026-07-24

**Status:** Accepted by D-123; provider not ready and no client intake authorized

**Authority:** Accepted D-123

## 1. Decision Rule

No client artifact may be requested, transferred, opened, or run until every
mandatory item below is `pass` with an owner, date, and evidence reference.

Allowed checklist states:

- `pass`
- `fail`
- `not_applicable_with_rationale`
- `clarification_required`

`not_applicable_with_rationale` is not allowed for a mandatory item. One
`fail` or `clarification_required` result keeps intake closed.

## 2. Provider Readiness

| ID | Mandatory check | Required evidence |
| --- | --- | --- |
| PE-01 | Intended service and prohibited uses match the accepted P5.2 offer. | Signed scope and current offer version |
| PE-02 | Jurisdiction and professional-practice classification are documented. | Competent legal/regulatory review |
| PE-03 | Required individual licence, business registration, Permit to Practice, Responsible Member, or equivalent is confirmed. | Registry or written applicability record |
| PE-04 | Professional liability, cyber insurance, and contractual liability positions are reviewed. | Coverage record or documented owner risk decision |
| PE-05 | NDA, statement of work, limitation language, fees, change control, and termination terms are approved. | Signed agreement |
| PE-06 | A named service owner, security contact, incident contact, and evidence custodian are assigned. | Engagement role record |
| PE-07 | Secure transfer, encrypted storage, least-privilege access, malware scanning, backup, and deletion processes are configured and tested. | Control test record |
| PE-08 | The exact evaluator commit, environment, schemas, and accepted check set are pinned. | Readiness manifest |
| PE-09 | Governance, focused tests, protected-safe regression, repository validation, Ruff, baseline, and demonstration checks pass at the pinned revision. | Exact command evidence |
| PE-10 | No release hold other than the explicitly accepted controlled-pilot hold is being bypassed. | Governance validator output and owner gate |

## 3. Client and Rights Qualification

| ID | Mandatory check | Required evidence |
| --- | --- | --- |
| CR-01 | Client legal identity and authorized engagement contact are known. | Contract record |
| CR-02 | Client confirms ownership or lawful authority to submit every artifact. | Signed rights declaration |
| CR-03 | Intended use is pre-release consistency support for one package. | Intake form |
| CR-04 | Package owner and document-control contact are named. | Intake form |
| CR-05 | Client-designated qualified technical reviewer is named and accepts final decision responsibility. | Reviewer acknowledgment |
| CR-06 | Confidentiality and data classification are declared. | Data schedule |
| CR-07 | Personal information, credentials, secrets, and unrelated records are removed or expressly approved. | Data-minimization attestation |
| CR-08 | Export-control, sanctions, classified-information, contract, copyright, and third-party license restrictions are resolved. | Client attestation and exception record |
| CR-09 | No submitted standard or publication has an unverified copying or processing right. | Source-rights inventory |
| CR-10 | Client accepts the no-sign-off, no-guarantee, and human-review boundaries. | Signed scope |

## 4. Technical Fit Preflight

This section is completed from declarations and a client-provided inventory
before content access.

| ID | Mandatory check | Required evidence |
| --- | --- | --- |
| TF-01 | Exactly one package is proposed. | Intake inventory |
| TF-02 | All seven mandatory structured sources are available. | Intake inventory |
| TF-03 | Inputs are UTF-8 JSON or comma-delimited CSV using the accepted v0.3.0 profiles. | Client export attestation |
| TF-04 | Record counts and total size are within the P5.2 caps. | Inventory counts and byte total |
| TF-05 | All paths are package-relative and the package contains no executable, script, disk-image, archive, or password-protected file. | Extension and path inventory |
| TF-06 | Canonical identifiers, authority rules, and revision schemes are client-controlled and declared. | Authority-map review |
| TF-07 | The client understands that PDF/CAD content will not be opened or evaluated. | Intake acknowledgment |
| TF-08 | No requested outcome depends on an excluded or deferred check. | Scope-to-check mapping |
| TF-09 | The package is not needed for emergency, active-incident, or autonomous release. | Intended-use declaration |
| TF-10 | The client can preserve authoritative originals and submit a read-only transfer copy. | Custody declaration |

## 5. Data Handling Plan

Before transfer, record:

| Field | Required value |
| --- | --- |
| Data classification | Explicit client and provider classification |
| Transfer method | Approved encrypted channel |
| Storage location | Approved encrypted workspace and jurisdiction |
| Authorized users | Named least-privilege list |
| External processors | None, or separately approved and contracted |
| Generative-AI access | Prohibited for client artifacts |
| Git/public repository access | Prohibited |
| Training/benchmark reuse | Prohibited without separate written permission |
| Source deletion date | Agreed date |
| Evidence retention period | Agreed period and legal/professional basis |
| Incident contacts | Client and provider contacts |
| Return or destruction evidence | Required closeout artifact |

Alberta private-sector organizations may be subject to PIPA. Public guidance
requires reasonable purpose, consent where applicable, safeguards, limited
retention, and destruction or anonymization when information is no longer
needed:

- https://oipc.ab.ca/resource/privacy-laws-in-alberta/
- https://oipc.ab.ca/resource/pipa-on-a-page/

Security control selection should be risk based. The Canadian Centre for Cyber
Security baseline includes incident response, strong authentication,
encryption, backups, secure configuration, outsourced-service review, and
least-privilege access:

- https://www.cyber.gc.ca/en/guidance/baseline-cyber-security-controls-small-and-medium-organizations

These sources inform the checklist and are not a claim of legal compliance or
security certification.

## 6. Artifact Receipt and Pre-Execution Control

Only after Sections 2 through 5 pass:

1. create a unique read-only intake workspace outside Git;
2. malware-scan the unopened transfer;
3. inventory exact relative paths, sizes, and SHA-256 hashes;
4. compare the inventory with the signed intake declaration;
5. reject prohibited types, path traversal, unexplained additions, or hash
   changes;
6. create a read-only execution copy;
7. record the exact evaluator commit and environment;
8. run validation without editing the source package; and
9. stop for a separate execution decision if any accepted precondition is no
   longer true.

An intake failure is evidence. It is not repaired by the provider and is not
reported as a semantic package finding.

## 7. Human Review and Delivery Control

Before delivery:

- confirm all four required outputs exist and agree;
- confirm result state, hold, finding set, identifiers, expected/actual values,
  and source locators agree across views;
- confirm no absolute provider path, credential, unrelated client data, or
  protected internal asset appears;
- confirm the limitation statement is present;
- record provider quality-control reviewer and date;
- deliver only through the approved channel; and
- require the client-designated qualified reviewer to record dispositions.

Allowed client finding dispositions:

- `confirmed_open`
- `confirmed_corrected_in_new_revision`
- `accepted_client_deviation`
- `false_positive_suspected`
- `false_negative_reported`
- `authority_gap`
- `source_data_defect`
- `usability_or_explanation_issue`

The immutable evaluator result is never edited to reflect a disposition.

## 8. Controlled Improvement Loop

Every client correction or challenge creates an improvement record containing:

- engagement and package revision IDs;
- evaluator commit and finding ID, if present;
- disposition category;
- client reviewer role and evidence;
- provider assessment;
- safety and release impact;
- containment action;
- whether a false negative may exist;
- synthetic reproduction status;
- proposed control, test, or documentation change;
- approval authority;
- regression and hosted-CI proof; and
- closure date or open hold.

Rules:

1. Preserve the original package result and reports unchanged.
2. Stop delivery and escalation on a possible high-severity false negative,
   misleading pass, evidence-integrity issue, or security incident.
3. Do not tune a rule, schema, oracle, or authority map directly against client
   content.
4. Reproduce the issue with a rights-safe synthetic case before implementation
   where practical.
5. Add a prevention test or control before closing the improvement.
6. Rerun focused, protected-safe regression, governance, and hosted CI.
7. Broaden a product claim only through a separate accepted decision.
8. Review aggregate lessons after each pilot and pricing after three pilots.

## 9. Pilot Closeout

A pilot closes only when:

- the qualified reviewer received and dispositioned the findings;
- original and corrected package runs remain separately identifiable;
- contested results entered the improvement loop;
- deliverables and hashes are recorded;
- all transfers are accounted for;
- source and evidence retention follow the signed plan;
- deletion or return is confirmed;
- any incident or nonconformity is recorded; and
- no prohibited claim appears in the client communication.

## 10. Intake Record Template

| Field | Entry |
| --- | --- |
| Intake ID | |
| Client legal name | |
| Jurisdiction | |
| Package ID and revision | |
| Intended use | |
| Package owner | |
| Document-control contact | |
| Qualified reviewer | |
| Rights owner | |
| Data classification | |
| Record and file counts | |
| Total bytes | |
| Evaluator commit | |
| Entry checklist result | |
| Failed or open item IDs | |
| Owner decision | |
| Decision date | |
| Evidence location | |

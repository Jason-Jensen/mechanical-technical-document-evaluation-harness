# P5.3 Controlled Pilot Engagement Template

**Version:** 0.3.0

**Date:** 2026-07-24

**Status:** Internal template; competent review and signature required

**Authority:** Accepted D-123

## Use and Limitation

This document consolidates the proposed statement of work, rights declaration,
data-handling schedule, qualified-reviewer acknowledgment, and closeout record
for one bounded pilot.

It is not legal advice, an approved contract, a privacy policy, an engineering
work product, or a substitute for competent professional and legal review.
Every bracketed field must be completed. Conflicts with applicable obligations
or reviewed agreement terms are resolved in favour of those obligations and
terms.

No artifact may be requested or transferred while any mandatory field or entry
check is unresolved.

## 1. Parties and Authority

| Field | Required entry |
| --- | --- |
| Engagement ID | `[PILOT-ID]` |
| Provider legal name | `[PROVIDER LEGAL NAME]` |
| Provider business form and jurisdiction | `[FORM / JURISDICTION]` |
| Client legal name | `[CLIENT LEGAL NAME]` |
| Authorized client contact | `[NAME / ROLE / CONTACT]` |
| Client package owner | `[NAME / ROLE]` |
| Client document-control contact | `[NAME / ROLE]` |
| Client-designated qualified reviewer | `[NAME / QUALIFICATION / ROLE]` |
| Provider service owner | `[NAME / ROLE]` |
| Provider security and incident contact | `[NAME / CONTACT]` |
| Provider evidence custodian | `[NAME / ROLE]` |
| Delivery jurisdiction | `[JURISDICTION]` |
| Professional-practice classification | `[REVIEWER / RESULT / EVIDENCE]` |
| Permit, licence, and insurance evidence | `[REFERENCES]` |

## 2. Intended Service

The provider will perform one structured Mechanical Package Consistency Audit
using the accepted v0.3.0 service definition.

Included:

- one package within the accepted intake caps;
- one original structured-package audit;
- one separately versioned corrected-package re-audit;
- immutable `package_result.json`;
- evidence-linked CSV and Markdown issue registers;
- Markdown release-readiness summary;
- provider output-completeness review;
- one 60-minute findings walkthrough; and
- closeout and deletion evidence.

The fixed pilot hypothesis is CAD 1,500 plus applicable tax, including a CAD
350 preflight credited if the package is accepted. Additional work requires a
written change order at the agreed rate. Pricing is not final until inserted in
the signed agreement.

## 3. Explicit Exclusions

The engagement does not include:

- engineering sign-off, authentication, sealing, or release approval;
- code, standard, safety, design, calculation, or fitness-for-service review;
- PDF, image, drawing, or native CAD content extraction;
- correction, redlining, or authorship of client records;
- checks outside the accepted eight gates and eleven relationship checks;
- guaranteed accuracy, complete defect detection, or zero false negatives;
- use of generative AI on client artifacts;
- API, database, frontend, SaaS, RAG, agent, or hosted deployment;
- legal compliance, ISO conformity, certification, or independent assurance;
  or
- use of client content for training, tuning, benchmarks, demonstrations, or
  marketing without a separate written agreement.

## 4. Client Rights Declaration

The client represents and records that:

1. it owns or has lawful authority to submit every artifact;
2. the stated purpose is authorized;
3. confidentiality, privacy, export-control, sanctions, contractual,
   copyright, and third-party licence restrictions are disclosed;
4. restricted standards or publications are excluded unless copying and
   processing rights are documented;
5. credentials, secrets, unrelated personal information, and unrelated files
   have been removed;
6. authoritative originals remain under client control;
7. the submitted transfer is a read-only copy;
8. the authority hierarchy and revision rules are client-controlled;
9. the package is not being submitted for emergency or autonomous release;
   and
10. the client-designated qualified reviewer retains final technical and
    release authority.

Exceptions:

`[NONE, OR COMPLETE EXCEPTION RECORD]`

## 5. Package Declaration

| Field | Required entry |
| --- | --- |
| Package ID and revision | `[ID / REVISION]` |
| Intended use | `[BOUNDED PURPOSE]` |
| Structured source count | `[COUNT]` |
| Drawing-register rows | `[COUNT, MAXIMUM 100]` |
| Drawing-metadata records | `[COUNT, MAXIMUM 100]` |
| BOM/equipment rows | `[COUNT, MAXIMUM 500]` |
| Datasheet/specification records | `[COUNT, MAXIMUM 200]` |
| Revision-history rows | `[COUNT, MAXIMUM 500]` |
| Controlled file references | `[COUNT, MAXIMUM 250]` |
| Total bytes | `[BYTES, MAXIMUM 500 MB]` |
| Data classification | `[CLASSIFICATION]` |
| Prohibited file types absent | `[CONFIRMED / EVIDENCE]` |
| Authority-map owner | `[NAME / ROLE]` |

## 6. Data-Handling Schedule

| Control | Required entry |
| --- | --- |
| Approved encrypted transfer | `[METHOD / OWNER / TEST EVIDENCE]` |
| Encrypted storage | `[LOCATION / JURISDICTION / TEST EVIDENCE]` |
| Authorized users | `[NAMED LEAST-PRIVILEGE LIST]` |
| Malware scan | `[TOOL / SIGNATURE DATE / RESULT]` |
| Backup and restoration | `[METHOD / ENCRYPTION / TEST RESULT]` |
| External processors | `[NONE OR APPROVED LIST]` |
| Generative-AI access | `Prohibited` |
| Git or public repository access | `Prohibited` |
| Training and benchmark reuse | `Prohibited without separate written permission` |
| Source deletion deadline | `[DATE]` |
| Evidence retention period and basis | `[PERIOD / BASIS]` |
| Incident contacts | `[CLIENT AND PROVIDER CONTACTS]` |
| Breach and stop process | `[REFERENCE]` |
| Return or destruction evidence | `Required` |

The provider will not silently repair client inputs. Intake failures, malware
events, rights gaps, and tool failures are preserved and reported separately
from semantic findings.

## 7. Human Authority and Finding Disposition

The client-designated qualified reviewer:

- receives the immutable evaluator result and all report views;
- decides whether each finding is technically valid and how it affects release;
- records contested or corrected findings without editing the original result;
- accepts that `automatic_pass` means only that the submitted structured
  package passed the implemented checks; and
- retains all engineering, code, safety, and release responsibility.

Allowed dispositions:

- `confirmed_open`
- `confirmed_corrected_in_new_revision`
- `accepted_client_deviation`
- `false_positive_suspected`
- `false_negative_reported`
- `authority_gap`
- `source_data_defect`
- `usability_or_explanation_issue`

## 8. Stop, Incident, and Change Rules

Work stops when:

- ownership, authority, intended use, professional responsibility, or
  qualified review is unclear;
- the package or requested outcome exceeds the accepted scope;
- an unexpected artifact, executable, archive, password protection, path
  traversal, malware event, or hash change appears;
- privacy, confidentiality, export-control, licence, or security conditions
  differ from the signed declaration;
- a possible high-severity false negative, misleading pass, or
  evidence-integrity problem appears;
- the evaluator or environment differs from the pinned readiness manifest; or
- any signed entry condition ceases to be true.

No verbal request changes scope. Any change requires a written description,
impact review, fee and schedule effect, approval authority, and evidence
reference.

## 9. Closeout Record

| Field | Required entry |
| --- | --- |
| Original audit run ID | `[RUN ID]` |
| Corrected-package run ID | `[RUN ID OR NOT USED]` |
| Delivered output hashes | `[EVIDENCE REFERENCE]` |
| Qualified-reviewer acknowledgment | `[NAME / DATE]` |
| Contested findings recorded | `[YES / NONE]` |
| Improvement records opened | `[IDS / NONE]` |
| All transfers accounted for | `[YES / EVIDENCE]` |
| Source returned or deleted | `[DATE / EVIDENCE]` |
| Retained evidence and expiry | `[DESCRIPTION / DATE]` |
| Incident or nonconformity | `[IDS / NONE]` |
| Provider closeout reviewer | `[NAME / DATE]` |

## 10. Acceptance

By signing, the parties confirm that the completed document and its referenced
evidence accurately describe the bounded pilot, rights, roles, data controls,
limitations, stop conditions, fees, and human-decision boundary.

| Party | Name and authority | Signature | Date |
| --- | --- | --- | --- |
| Provider | `[NAME / ROLE]` | `[SIGNATURE]` | `[DATE]` |
| Client | `[NAME / ROLE]` | `[SIGNATURE]` | `[DATE]` |
| Client qualified reviewer | `[NAME / QUALIFICATION]` | `[ACKNOWLEDGMENT]` | `[DATE]` |

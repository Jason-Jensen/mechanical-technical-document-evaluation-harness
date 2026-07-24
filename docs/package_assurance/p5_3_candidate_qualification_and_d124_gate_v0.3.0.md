# P5.3 Candidate Qualification and D-124 Gate

**Version:** 0.3.0

**Date:** 2026-07-24

**Status:** Candidate not nominated; D-124 blocked and not ready for acceptance

**Authority:** Accepted D-123

## Executive Result

The project now has a non-confidential way to determine whether a possible
pilot fits the accepted service before any artifact is requested.

No candidate has been nominated. The provider readiness assessment is also
`not_ready`. D-124 therefore remains blocked.

## Non-Confidential Candidate Screen

The candidate may answer only the questions below. Do not request or include
artifact names, drawings, technical values, personal information, proprietary
content, credentials, or files.

| ID | Required non-confidential question | Pass condition |
| --- | --- | --- |
| `CQ-01` | What is the candidate's legal organization name and delivery jurisdiction? | Legal identity and jurisdiction are known. |
| `CQ-02` | Is one small mechanical package available for a pre-release consistency screen? | Exactly one package and the intended use match P5.2. |
| `CQ-03` | Can the candidate export the seven required structured JSON/CSV sources? | All mandatory source types are available or can be created by the candidate. |
| `CQ-04` | Are the approximate record counts and total size within the published caps? | Every count and size is within the accepted ceiling. |
| `CQ-05` | Can the candidate name a package owner and document-control contact? | Both roles are available. |
| `CQ-06` | Can the candidate assign a qualified technical reviewer with final decision authority? | Named qualified review is available in principle. |
| `CQ-07` | Does the candidate own or control the package and have authority to provide a review copy? | The candidate can sign the rights declaration. |
| `CQ-08` | Can the package be minimized to the authorized purpose and handled under the proposed classification? | No unresolved personal, classified, export-controlled, or restricted-standard issue is expected. |
| `CQ-09` | Does the candidate accept no sign-off, no guarantee, no PDF/CAD extraction, and human release authority? | All service limitations are accepted. |
| `CQ-10` | Is the work non-emergency and can the candidate follow the controlled transfer, retention, incident, and deletion process? | No urgent or autonomous release need exists and the process can be followed. |

Every item must be `pass`. A failed or uncertain answer rejects or pauses the
candidate without requesting artifacts.

## Candidate Record

| Field | Current value |
| --- | --- |
| Candidate ID | `NOT-NOMINATED` |
| Legal name | `not provided` |
| Jurisdiction | `not provided` |
| Candidate screen | `not started` |
| Qualified reviewer available | `not established` |
| Rights declaration available | `not established` |
| Data classification | `not established` |
| Package fit | `not established` |
| Artifact request authorized | `false` |
| Semantic execution authorized | `false` |

## D-124 Readiness Conditions

D-124 cannot be presented for acceptance until:

1. `PE-01` through `PE-10` are all `pass`;
2. `CQ-01` through `CQ-10` are all `pass`;
3. the named candidate completes `CR-01` through `CR-10`;
4. the candidate's declaration supports `TF-01` through `TF-10`;
5. the engagement and data-handling schedule receive competent review and are
   signed;
6. the provider's professional-practice, licence, permit, Responsible Member,
   insurance, and business positions are evidenced;
7. encrypted transfer, encrypted storage, least-privilege access, malware
   scanning, backup/restore, incident, retention, and deletion controls pass a
   test;
8. a final evaluator commit, environment, schemas, and 8-gate/11-check set are
   pinned;
9. focused tests, protected-safe regression, repository validation, Ruff,
   governance, frozen baseline, demonstration, and hosted CI pass; and
10. `AIR-003` remains explicit and no other mandatory hold is bypassed.

## Reserved D-124 Decision

When all readiness conditions pass, D-124 may be presented with the following
exact boundary:

> Authorize one controlled intake and one bounded semantic execution of one
> named, rights-cleared structured package using the pinned evaluator and
> signed data-handling plan. Preserve all source hashes, failures, immutable
> outputs, qualified-review dispositions, and deletion evidence.

D-124 would not authorize:

- a second client or package;
- an urgent or autonomous release decision;
- engineering sign-off, authentication, sealing, or code-compliance opinion;
- PDF/CAD or unstructured-content extraction;
- repair of client records;
- evaluator tuning from client content;
- external AI, training, benchmark, demonstration, or marketing reuse;
- API, database, frontend, SaaS, RAG, agent, or hosted deployment;
- P4.3 or v0.3.0 release; or
- broader performance, legal-compliance, security-certification, or
  independent-assurance claims.

If an intake fact differs from the accepted record, work stops before semantic
execution and D-124 is not consumed.

## Current Gate

`D-124`: `blocked_not_ready`

Blocking groups:

- provider professional and business authority;
- insurance and approved contract;
- named security, incident, custody, and backup owners;
- approved encrypted transfer and verified encrypted storage;
- tested backup, restoration, retention, and deletion;
- one named candidate;
- client-designated qualified reviewer;
- signed rights, data, and technical-fit records; and
- final pinned revision and closeout verification.

No client contact, artifact request, intake, or execution is authorized by this
document.

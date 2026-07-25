# P5.3 Provider Readiness Assessment

**Version:** 0.3.0

**Date:** 2026-07-24

**Status:** Complete with mandatory holds; provider not ready for client intake

**Authority:** Accepted D-123

## Executive Result

The project is ready to prepare for a pilot, but it is not ready to receive a
client package.

The technical evaluator is stable and the service boundary is defined. A
synthetic custody rehearsal also proved several local mechanics. The remaining
gaps are business, professional-practice, contractual, security, and
client-specific controls that cannot be inferred or solved by software alone.

No client was contacted. No client, protected, restricted, or held-out artifact
was requested, transferred, opened, stored, or executed.

## Provider Readiness Decision

Overall result: `not_ready`

| ID | Result | Evidence and remaining work |
| --- | --- | --- |
| `PE-01` | `pass` | The accepted P5.2 service offer defines the intended use, outputs, limits, and prohibited uses. |
| `PE-02` | `clarification_required` | Alberta is the working jurisdiction assumption, but a competent professional/legal classification has not determined whether delivery is regulated engineering, document-control support, or both. |
| `PE-03` | `clarification_required` | The provider legal entity, individual licence position, business registration, Permit to Practice applicability, and Responsible Member position are not recorded. |
| `PE-04` | `clarification_required` | Professional liability, cyber coverage, exclusions, limits, and contractual liability have not been reviewed. |
| `PE-05` | `clarification_required` | A consolidated engagement template exists, but it has not received competent legal/professional review and no client agreement is signed. |
| `PE-06` | `clarification_required` | The project owner is known. Named human security, incident, evidence-custody, and backup/restore responsibilities still require assignment and acknowledgment. |
| `PE-07` | `fail` | Private ACL, active antivirus, custom scan, hash parity, read-only copying, and logical deletion passed on synthetic data. Encrypted storage, approved encrypted transfer, backup/restore, incident exercise, and defensible deletion remain unproved. |
| `PE-08` | `clarification_required` | The accepted evaluator and 8-gate/11-check scope are known, but the final pilot execution commit and environment cannot be pinned before readiness work is integrated. |
| `PE-09` | `pass` | P5.3 focused tests pass 32/32; protected-safe regression passes 374 tests with one expected Windows skip; repository validation 5/5, Ruff, normal governance, frozen baseline 9/9, and portfolio demo 2/2 pass. PR #76 initial revision `a389fb1` passed 2/2 hosted Linux CI jobs. |
| `PE-10` | `pass` | Governance passes normally and continues to hold release on `AIR-003`; D-124 is not ready for acceptance. |

One `fail` or `clarification_required` result keeps client intake closed.

## Synthetic Custody Rehearsal

Run:
`CUSTODY-20260724T232827Z-90ef946d`

Generated evidence:

- `runs/p53-pilot-custody-dry-run/CUSTODY-20260724T232827Z-90ef946d/custody_summary.json`
- `runs/p53-pilot-custody-dry-run/CUSTODY-20260724T232827Z-90ef946d/custody_report.md`

Passed mechanics:

- generated synthetic input only;
- external workspace outside Git;
- inherited access removed;
- access limited to the current user, SYSTEM, and local administrators;
- Microsoft Defender service, real-time protection, downloaded-file
  protection, and network inspection reported enabled;
- a Defender custom scan completed;
- incoming and read-only execution-copy inventories matched exactly;
- two files were hashed and copied read-only; and
- incoming and execution workspaces were logically deleted and confirmed
  absent.

Unproved controls:

- BitLocker or equivalent encryption at rest could not be verified with the
  current account;
- no approved encrypted transfer channel was exercised;
- no encrypted backup and restoration test was performed;
- no named incident contacts or notification exercise existed; and
- logical deletion does not prove physical erasure from storage media.

The dry run therefore passed as a custody rehearsal with holds. It is not
evidence of legal compliance, security certification, secure erasure, or
client readiness.

## Professional-Practice Boundary

Current APEGA public guidance says it regulates individuals and companies that
practise engineering in Alberta. A Permit to Practice allows a company to
practise engineering, and one requirement is a licensed Responsible Member.
APEGA's outsourcing standard also imposes professional-responsibility and
review requirements when work is performed by others.

Control sources:

- https://www.apega.ca/enforcement/rights
- https://www.apega.ca/apply/permit-to-practice/
- https://www.apega.ca/members/responsible-members
- https://www.apega.ca/about-apega/publications/standards-guidelines/relying-on-the-work-of-others-and-outsourcing

These sources establish why a competent classification is mandatory. They do
not determine this project's legal status and are not legal advice.

## Privacy and Security Boundary

Alberta PIPA may apply to personal information handled by a private-sector
organization. Public OIPC guidance addresses reasonable safeguards, limited
collection and retention, secure destruction, and breach notification. The
Canadian Centre for Cyber Security recommends layered controls including strong
authentication, encryption, backups, least privilege, incident response, and
supplier review.

Control sources:

- https://oipc.ab.ca/resource/pipa-on-a-page/
- https://oipc.ab.ca/wp-content/uploads/2024/04/Guidance-for-Notifying-the-OIPC-about-a-Privacy-Breach-Under-PIPA-April-2024.pdf
- https://www.cyber.gc.ca/en/guidance/baseline-cyber-security-controls-small-and-medium-organizations
- https://www.cyber.gc.ca/en/guidance/cyber-security-hygiene-best-practices-your-organization-itsap10102

The project has adopted these as conservative control inputs. It does not claim
PIPA compliance or cybersecurity certification.

## Required Owner-Supplied Facts

The following facts must be provided and evidenced before D-124 can be offered
for acceptance:

1. provider legal name and business form;
2. intended delivery jurisdiction;
3. individual professional-registration status relevant to the service;
4. Permit to Practice and Responsible Member applicability;
5. professional liability, cyber, and commercial insurance position;
6. competent reviewer for the engagement template;
7. named service, security, incident, custody, and backup owners;
8. approved encrypted transfer and storage arrangements;
9. backup, restoration, retention, and deletion method; and
10. one named candidate willing to provide non-confidential fit information
    and a client-designated qualified reviewer.

These are facts, not permissions. They cannot be invented or replaced by a
blanket approval.

## Management Conclusion

P5.3 has reduced uncertainty and produced reusable controls. It has also shown
that the remaining barrier to a real pilot is no longer evaluator development.
The barrier is provider and candidate readiness.

`AIR-003` remains open. D-124 is defined but blocked. No client artifact access
or semantic execution is authorized.

# P5.2 Bounded Mechanical Package Consistency Audit Service

**Version:** 0.3.0

**Date:** 2026-07-24

**Status:** Accepted internal service definition; not authorized for client delivery

**Authority:** Accepted D-123

## 1. Service in Plain Language

The pilot service checks whether one small, structured mechanical document
package is internally consistent before a qualified person makes a release
decision.

It compares declared drawing, equipment, datasheet, specification, revision,
and controlled-file relationships. It returns a traceable issue register and
release-readiness summary. It does not read engineering meaning from PDF or CAD
content and does not approve the package.

The offer is service-first. A client buys a bounded review package, not access
to software, an API, a hosted platform, or an autonomous engineering system.

## 2. Intended Client and Use

The initial pilot is intended for a small engineering, fabrication, equipment,
or document-control team that:

- has one controlled mechanical package;
- can export the required structured metadata;
- wants an independent consistency screen before its own release review;
- can name the package owner and qualified human reviewer; and
- accepts that all findings remain subject to its own technical judgment.

The service is not suitable for emergency release, active incident response,
life-safety approval, code-compliance certification, or a client seeking to
replace its document controller or engineer.

## 3. Exact Service Boundary

The service accepts one package containing:

1. `package_manifest.json`;
2. `inputs/drawing_register.csv`;
3. `inputs/drawing_metadata.json`;
4. `inputs/bom_or_equipment_list.csv`;
5. `inputs/datasheet_spec_metadata.json`;
6. `inputs/revision_history.csv`;
7. `authority/authority_map.json`; and
8. optional controlled files referenced by the manifest.

The structured inputs must follow the accepted v0.3.0 package and authority
contracts. The client remains responsible for preparing and verifying those
exports.

The pilot runs only the accepted:

- eight mandatory package gates;
- eleven deterministic relationship checks;
- six-state result router;
- immutable package result;
- CSV and Markdown issue registers; and
- Markdown release-readiness summary.

No evaluator rule, schema, authority declaration, or acceptance criterion is
changed during a client engagement.

## 4. Initial Pilot Intake Caps

The first pilot is deliberately limited to a small package:

| Item | Admission ceiling |
| --- | ---: |
| Packages per engagement | 1 |
| Drawing-register rows | 100 |
| Drawing-metadata records | 100 |
| BOM or equipment-list rows | 500 |
| Datasheet/specification records | 200 |
| Revision-history rows | 500 |
| Controlled file references | 250 |
| Total submitted package size | 500 MB |
| Package revisions included in the fixed fee | Original plus 1 corrected revision |

These are conservative operating limits, not demonstrated scale or performance
claims. A package over any ceiling is rejected or separately scoped before any
artifact is opened.

All structured files must be UTF-8 JSON or comma-delimited CSV. Paths must be
package-relative. Password-protected files, executables, scripts, disk images,
and archives are not accepted. Referenced engineering files may be retained for
existence and path checks, but their contents are not opened, extracted, or
evaluated in v0.3.0.

## 5. Client Responsibilities

Before intake, the client must:

- identify the legal owner of the submitted information;
- confirm its right to provide every file for the agreed purpose;
- identify confidentiality, privacy, export-control, contractual, and
  third-party license restrictions;
- remove unrelated personal information, credentials, and secrets;
- name a package owner and document-control contact;
- name the qualified person who will review findings and make release
  decisions;
- provide the source-authority hierarchy and revision conventions;
- confirm that the package is not being submitted for an urgent or autonomous
  release decision;
- preserve its authoritative originals; and
- accept that a missing or contradictory authority declaration causes a hold,
  not an inferred answer.

The client is responsible for the completeness and truthfulness of the intake
declaration. Acceptance of an intake does not transfer ownership or engineering
responsibility to the service provider.

## 6. Provider Responsibilities

For an accepted pilot, the provider must:

- complete the controlled intake checklist before accessing artifacts;
- use a pinned evaluator revision and record its exact commit;
- work from a read-only source copy in an access-controlled local workspace;
- preserve source hashes, run evidence, failures, and corrections;
- prevent source or result data from entering Git, public repositories,
  external AI services, training data, or unrelated benchmarks;
- run the package without silently repairing client inputs;
- distinguish evaluator findings from tool or publication failures;
- perform a human quality-control review of report completeness and evidence
  links;
- explain limitations and challenge routes in the delivery;
- obtain client disposition for contested findings; and
- delete or return data under the agreed retention terms.

The provider may explain what the system found and how the evidence was linked.
The provider may not clear a technical deviation, authenticate a document,
approve a design, or release the package unless separately licensed, engaged,
and authorized to provide that professional service.

## 7. Deliverables

An accepted fixed-scope pilot includes:

1. intake disposition: accepted, rejected, or clarification required;
2. immutable `package_result.json`;
3. evidence-linked `issue_register.csv`;
4. evidence-linked `issue_register.md`;
5. `release_readiness.md`;
6. a short provider quality-control note confirming output completeness,
   evaluator identity, and known limitations;
7. a 60-minute findings walkthrough with the client package owner and
   client-designated qualified reviewer; and
8. one controlled re-audit of a separately versioned corrected structured
   package, with the original result preserved.

The client receives flags, evidence, and a review package. The client does not
receive an engineering approval, compliance opinion, sealed deliverable, or
guarantee that every defect was found.

## 8. Result Meaning

`automatic_pass` means only that the submitted structured package passed the
implemented gates and checks. It does not mean the design, calculations,
drawings, files, codes, or package are correct or approved.

Every non-pass result remains a release hold or human-review item according to
the accepted result contract. The qualified reviewer records the final
disposition outside the immutable evaluator result.

## 9. Data, Security, and Retention Boundary

The first real-world pilot may not begin until the project records and verifies:

- a written statement of work and confidentiality terms;
- the applicable professional-practice and business-licensing position;
- data ownership and processing authority;
- an approved data classification;
- encrypted transfer and encrypted storage;
- named least-privilege access;
- malware scanning and safe file-type handling;
- an incident-response contact and stop process;
- backup, recovery, retention, and deletion rules; and
- any required privacy notice, consent, or breach process.

Default proposed retention, subject to written legal and contractual review:

- source and working copies deleted within 30 calendar days after final client
  acknowledgment;
- immutable run evidence retained only for the period expressly agreed with
  the client and required by applicable professional or legal obligations;
- retained evidence remains access controlled and encrypted; and
- no client content is reused for training, demonstrations, rule tuning,
  benchmarks, or marketing without separate written permission.

Until those controls are implemented and verified, only public, synthetic,
self-authored, or repository-internal data may be used.

## 10. Professional and Legal Boundary

Before marketing or contracting this service in any jurisdiction, a competent
person must determine whether the proposed scope is the practice of
engineering, document-control support, software-assisted quality control, or a
combination.

For Alberta, current APEGA public guidance says only licensed individuals and
permit holders may independently practise engineering, and a company engaged
in engineering as part of its business may require a Permit to Practice.
Outsourced engineering work also carries documented responsibility and review
obligations. These sources are control inputs, not legal advice:

- https://www.apega.ca/enforcement/rights
- https://www.apega.ca/apply/permit-to-practice/
- https://www.apega.ca/about-apega/publications/standards-guidelines/relying-on-the-work-of-others-and-outsourcing

No client engagement begins until this classification and any permit,
insurance, contracting, and responsible-member requirements are resolved in
writing.

## 11. Pricing and Turnaround Hypothesis

The initial commercial hypothesis, in Canadian dollars plus applicable tax, is:

| Item | Hypothesis |
| --- | ---: |
| Intake and fit preflight | CAD 350, credited to an accepted pilot |
| Fixed-scope pilot described above | CAD 1,500 total |
| Additional approved work | CAD 225 per hour under a written change order |
| Standard turnaround | 5 business days after complete accepted intake |
| Rush work | Not offered during the controlled pilot |

The fixed fee includes one package, one original audit, one corrected-package
re-audit, the listed reports, and one findings walkthrough. It excludes source
data creation, manual PDF/CAD review, engineering judgment, redlining,
correction of client records, site work, code review, and expedited delivery.

The hypothesis uses a six-to-seven-hour bounded delivery model and a blended
rate near the 2025 Consulting Engineers of Alberta E3 public rate. It is not a
published quote or market-performance claim. Current public context:

- https://cea.ca/advocacy-publications/index.html
- https://acec-bc.ca/2026_acec-bc_fee-guideline_final_web_v1/

After three completed pilots, management must review actual delivery effort,
client value, rework, liability, and conversion before keeping or changing the
price. Pricing must not be reduced by silently removing review, security, or
evidence controls.

## 12. Acceptance Criteria for One Pilot

A pilot is complete only when:

- the entry checklist was approved before artifact access;
- every source and output hash is recorded;
- the exact evaluator revision and environment are recorded;
- all required outputs are complete and mutually consistent;
- tool failure is not reported as a semantic result;
- the client-designated qualified reviewer receives the findings;
- every contested finding receives a recorded disposition;
- any false positive, false negative, authority gap, source defect, or
  usability issue enters the improvement loop;
- the original and corrected audit results remain separate and immutable;
- the client receives the stated limitations and deletion confirmation; and
- no release, engineering-correctness, compliance, safety, or certification
  claim is made.

## 13. Explicit Exclusions

The service does not include:

- engineering sign-off, authentication, sealing, or release approval;
- code, standard, safety, design, calculation, or fitness-for-service review;
- PDF, image, drawing, or native CAD content extraction;
- quantity, material, technical-value, or other deferred reconciliation not
  covered by the eleven accepted checks;
- client record repair, document redlining, or configuration management;
- arbitrary formats, unstructured email collections, or live system access;
- API, database, frontend, SaaS, hosted deployment, or client portal;
- use of generative AI on client artifacts;
- benchmark, model, or rule tuning using client artifacts;
- production integration or monitoring;
- guaranteed accuracy, zero false negatives, or complete defect detection; or
- legal compliance, ISO/IEC 42001 conformity, certification, or independent
  assurance.

## 14. Stop Conditions

The provider rejects or stops the engagement if:

- ownership, rights, intended use, scope, or authority is unclear;
- the qualified reviewer is not named;
- the service may be used as autonomous release approval;
- professional-practice, permit, insurance, or contract requirements are
  unresolved;
- sensitive, personal, export-controlled, classified, or restricted data is
  not expressly authorized and protected;
- package limits or formats are exceeded;
- source integrity cannot be established;
- the evaluator, environment, or evidence controls differ from the accepted
  baseline without impact review;
- a security, privacy, or evidence-integrity incident occurs; or
- a high-severity false negative or misleading result is discovered.

No schedule, fee, client request, or apparently clean result overrides a stop
condition.

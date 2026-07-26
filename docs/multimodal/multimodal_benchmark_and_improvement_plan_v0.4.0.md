# Multimodal Benchmark and Improvement Plan

**Version:** 0.4.0 candidate

**Date:** 2026-07-26

**WBS:** P6.0

**Status:** Definition ready for owner review; execution not authorized

## Purpose

This plan determines whether a multimodal observation pipeline can reliably
support BOM/drawing assurance without turning model output into unsupported
engineering authority.

It evaluates extraction, evidence location, relationships, uncertainty,
findings, and result-state routing separately. A visually impressive result is
not accepted when its evidence or failure behavior is incomplete.

## Benchmark Questions

1. Can the system locate the correct drawing and BOM regions?
2. Can it extract required identifiers and values exactly?
3. Can it connect BOM rows, balloons, drawings, and revisions correctly?
4. Can deterministic rules find the seeded conflict after extraction?
5. Can the system abstain when evidence is unreadable or inconsistent?
6. Can a reviewer trace, challenge, and correct every material output?
7. Does behavior remain bounded across repeated runs and provider changes?
8. What latency, cost, and manual review burden accompany the result?
9. Is every draft redline anchored to the correct evidence and review lens?

## Evidence Levels

### Level 1: Self-authored development

The Jensen Guarded Drive Assembly clean package and seeded fault variants are
visible to implementers. They support architecture, prompt, parser, and user
experience development. They do not prove generalization.

### Level 2: Protected held-out synthetic

A materially different drawing layout and assembly family is authored and
frozen outside the implementation context. Its truth and faults remain under a
benchmark custodian. It is run only after the extractor configuration is
frozen.

### Level 3: Rights-reviewed external public package

A conventional mechanical drawing/BOM package with explicit reuse rights is
used to measure transfer without tuning. NASA/JPL and OpenFlexure remain useful
fit-gap sources but are not conventional drawing-release packages.

### Level 4: Controlled manufacturer package

Future real-world evidence requires D-124 readiness, explicit owner and client
authorization, rights and confidentiality records, a qualified reviewer, and
a separate execution gate.

P6.0 authorizes none of Levels 2 through 4.

## Truth Model

Truth is independent from model output and includes:

- file and page identity;
- expected region polygons;
- raw and normalized field values;
- BOM row and column meaning;
- item-balloon relationships;
- document and revision relationships;
- accepted authority source;
- expected finding set;
- expected package state;
- acceptable uncertainty conditions; and
- reviewer rationale.

Every truth change requires a new version, rationale, reviewer, pre/post hash,
and impact review. A failing result never justifies changing truth.

## Evaluation Units

| Level | Unit | Example metric |
|---|---|---|
| File | package artifact | read success, hash parity, mutation |
| Page | rendered sheet | page count, orientation, render success |
| Region | title block, table, balloon, note | precision, recall, overlap |
| Field | revision, item, quantity, material | exact and normalized accuracy |
| Relationship | BOM row to balloon or drawing | exact edge match |
| Finding | expected controlled conflict | precision, recall, evidence completeness |
| Redline | finding-linked annotation sidecar | anchor, text, lens, and disposition accuracy |
| Package | complete audit result | exact state, hold, and finding set |
| Review | human disposition | accepted, rejected, corrected, unresolved |

## Metrics

### Integrity and processing

- 100 percent input hash parity;
- zero source mutation;
- exact page and workbook inventory;
- rendering and parser completion rate;
- explicit failed and partial run count; and
- raw provider response preservation.

### Region detection

- region precision and recall;
- polygon intersection over union where appropriate;
- page and region identity accuracy; and
- false region count on the clean package.

### Field extraction

- exact raw-value accuracy;
- exact normalized-value accuracy;
- per-field precision and recall;
- confidence calibration by field;
- disagreement across repeated runs; and
- correct abstention on unreadable evidence.

### Relationships and findings

- exact BOM-to-balloon edge accuracy;
- exact drawing/revision edge accuracy;
- expected-finding true positives;
- false negatives;
- unexpected findings;
- clean-package false positives;
- complete expected/observed/authority/evidence fields; and
- correct result state and release hold;
- exact redline-to-finding and redline-to-region linkage; and
- review-lens identity and scope accuracy.

### Operational measures

- wall-clock latency;
- provider and rendering cost;
- number of pages and regions processed;
- manual review actions;
- corrections per package; and
- reviewer time recorded only when a later study explicitly requires it.

## Development Acceptance Floor

The first technical slice cannot be accepted unless:

1. input hashes and source mutation controls pass 100 percent;
2. every material candidate includes document, page, and valid region
   evidence;
3. all required title-block and BOM fields in the clean vector package are
   extracted exactly;
4. all required item balloons in the clean vector package are located and
   linked exactly;
5. the clean package has zero unexpected release-blocking findings;
6. every seeded Tier 1 development fault is detected with the exact expected
   evidence on the fixed development benchmark;
7. no seeded release-blocking fault is reported as an automatic pass;
8. failed, partial, unreadable, or disagreeing extraction cannot produce
   automatic pass;
9. three repeated runs produce the accepted canonical agreement or an explicit
   uncertainty state;
10. provider, model/tool, prompt/configuration, renderer, code, and input
    versions are recorded;
11. a reviewer can contest and correct every finding without overwriting the
    original; and
12. every expected draft redline is linked to the exact finding, lens, and
    stored evidence region without changing the source drawing; and
13. all lower-level frozen tests and release holds remain intact.

These are exact-family development criteria, not public performance claims.

## Model and Tool Comparison

Each candidate configuration receives the same inputs and output contract.

The comparison should include:

- native PDF text and workbook parsing baseline;
- one OCR/layout configuration;
- one vision-language configuration;
- a hybrid region-first configuration; and
- an optional second independent provider when data terms permit.

The evaluation report must not hide a cheaper or simpler baseline. A
multimodal model is justified only when it improves a material metric or
enables a required visual relationship.

Model and provider selection considers:

- exact field and region performance;
- abstention behavior;
- repeatability;
- structured-output support;
- snapshot/version controls;
- data retention and training terms;
- regional processing and security;
- cost and latency;
- service availability; and
- ability to preserve auditable raw evidence.

No provider is selected by P6.0.

## Repeatability Rule

Probabilistic output is not assumed to be byte-identical.

For each frozen configuration:

1. run three independent observations;
2. canonicalize only through reviewed field-specific rules;
3. compare required values, regions, and relationships;
4. report exact agreement and disagreement;
5. preserve all three outputs; and
6. route unresolved disagreement to `evaluator_uncertainty`.

Voting or averaging cannot convert disagreement into authority.

## Human Review Record

Every candidate finding receives one disposition:

- `accepted`;
- `rejected_false_positive`;
- `corrected_value`;
- `insufficient_evidence`;
- `duplicate`;
- `out_of_scope`; or
- `escalated_engineering_review`.

The record includes:

- reviewer role;
- original value and evidence;
- corrected value and evidence, if any;
- rationale;
- affected check and artifact;
- severity and possible consequence;
- whether the issue could be a false negative elsewhere; and
- required prevention or benchmark update.

The original run and finding remain immutable.

## Controlled Improvement Loop

```mermaid
flowchart LR
    A["Preserved run"] --> B["Reviewer disposition"]
    B --> C["Classify error or useful finding"]
    C --> D["Create rights-safe reproducible case"]
    D --> E["Propose parser, prompt, model, or rule change"]
    E --> F["Run full development and protected benchmark"]
    F --> G{"Improves target without regression?"}
    G -- No --> H["Reject change and preserve evidence"]
    G -- Yes --> I["Independent review and controlled promotion"]
    I --> J["Versioned production candidate"]
```

Reviewer feedback never directly changes a live model, prompt, rule, golden,
or threshold.

## Change Classes

| Change | Required evidence |
|---|---|
| Renderer or OCR version | Impact review, exact benchmark replay, coordinate comparison |
| Model snapshot or provider | Data/supplier review, full benchmark, repeatability, cost and retention record |
| Prompt or schema | Configuration hash, targeted proof, full benchmark regression |
| Normalization | Field contract review, collision tests, complete benchmark replay |
| Authority rule | Owner and engineering review before evaluator implementation |
| Confidence or abstention threshold | Calibration evidence and false-pass analysis |
| Viewer overlay logic | Stored-coordinate parity and browser visual tests |
| Review lens or redline template | Scope and authority review, anchor parity, finding-link integrity, and reviewer-disposition tests |
| Reviewer correction workflow | Immutability, authorization, and audit-log tests |

## False-Negative Response

A possible high-consequence false negative stops promotion and triggers:

1. preserve the original run and package;
2. classify the missed condition and affected scope;
3. assess whether any prior claim is invalid;
4. create a rights-safe reproducible synthetic case;
5. add or update a preventive test;
6. evaluate whether a rule, extractor, prompt, or authority gap caused it;
7. rerun the full authorized benchmark; and
8. obtain review before restoring the affected claim.

The project does not tune directly against confidential client bytes.

## Held-Out Protection

- implementation jobs may not list, open, or search protected family paths;
- truth and expected findings remain outside the implementation context;
- first-run order, hashes, and configuration are frozen;
- the custodian compares outputs only after raw results are preserved;
- failed publication or extraction is not a semantic score;
- no rerun occurs merely because a result is disappointing; and
- exposed or tuned cases move to development and require replacement.

## Stop Conditions

Benchmark or implementation work stops when:

- artifact rights or ownership are uncertain;
- the intended user or authority source is undefined;
- a model/provider data term is unacceptable or unknown;
- required evidence cannot be located;
- tool failure could be mistaken for semantic output;
- a required field can silently disappear;
- the clean package can pass with incomplete extraction;
- a high-consequence false negative is unresolved;
- reviewer competence or authority is missing;
- protected truth is exposed to implementers; or
- a product claim exceeds the evidence level.

## Proposed D-129

After P6.1 artifacts and truth are reviewed:

> Authorize one self-authored, local development-only multimodal extraction
> spike over the exact Jensen Guarded Drive Assembly inputs. The spike may
> compare approved native, OCR/layout, and vision-language observation
> providers under the frozen candidate schema and benchmark. It may not process
> client or protected artifacts, change evaluator rules, authorize release,
> train a model, add RAG or an agent, or create a public upload service.

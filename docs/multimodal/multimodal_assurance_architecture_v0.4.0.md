# Multimodal Manufacturing Assurance Architecture

**Version:** 0.4.0 candidate

**Date:** 2026-07-26

**WBS:** P6.0

**Status:** Architecture definition ready for owner review; implementation blocked

## Architecture Decision

Multimodal models may propose observations. They may not directly create
authoritative engineering facts or a release decision.

The architecture separates:

1. artifact custody;
2. deterministic rendering and native extraction;
3. OCR and layout observations;
4. vision-language observations;
5. candidate normalization and confidence;
6. source authority and deterministic comparison;
7. immutable results, visual evidence, and draft redline sidecars; and
8. qualified human disposition.

This preserves the accepted project invariant:

`producer or extractor != evaluator != qualified human`

## Intended Flow

```mermaid
flowchart LR
    A["Authorized BOM and drawing package"] --> B["Custody, rights, hashes, malware checks"]
    B --> C["Deterministic PDF rendering and native text extraction"]
    C --> D["Layout/OCR region candidates"]
    C --> E["Vision-language field candidates"]
    D --> F["Typed candidate normalizer"]
    E --> F
    F --> G["Completeness, confidence, and repeatability gate"]
    G --> H["Reviewed authority map and deterministic relationships"]
    H --> I["Canonical result-state router"]
    I --> J["Immutable result, visual evidence, and draft redline"]
    J --> K["Qualified human accepts, rejects, corrects, or escalates"]
    K --> L["Controlled benchmark and improvement record"]
```

No model or document content is permitted to call tools, change files, access
the network, select its own authority, or approve a result.

## Layer 0: Custody and Rights

Before semantic processing:

- identify the package owner and intended use;
- record the license or explicit authorization;
- classify confidentiality, privacy, export, and IP constraints;
- inventory files by literal path;
- hash original bytes;
- scan and stage a read-only execution copy;
- reject symlinks, traversal, macros, executables, and unsupported containers;
- record retention and deletion behavior; and
- stop when authority or rights are unknown.

P6.0 and proposed P6.1 use only self-authored synthetic artifacts. D-124
remains mandatory before any client artifact.

## Layer 1: Deterministic Document Preparation

The preparation layer should:

- validate file signatures and declared MIME types;
- preserve original bytes unchanged;
- render each PDF page with a pinned renderer and DPI;
- extract embedded text and coordinates when present;
- convert coordinates to one normalized page convention;
- produce page thumbnails and full-resolution page images;
- read BOM workbooks through a structured spreadsheet parser;
- preserve sheet, row, column, formula, displayed value, and type;
- record every tool version and parameter; and
- emit explicit failures rather than blank semantic output.

This layer is independently testable and does not make an engineering
interpretation.

## Layer 2: Observation Providers

### Native parser

Best for vector PDF text, workbook cells, filenames, page dimensions, and
stable coordinates. It is local, inexpensive, and relatively reproducible but
cannot understand graphical relationships or scanned content.

### OCR and layout provider

Best for text, table cells, selection marks, figures, and bounding polygons in
scanned or flattened documents. It remains probabilistic and must be
benchmarked on engineering layouts.

### Vision-language provider

Best for contextual questions such as identifying a title block, associating a
balloon with a view, or deciding which nearby note supplies a field candidate.
It is not the authority source and is not allowed to directly pass or fail a
package.

### Future native CAD provider

Native CAD metadata or geometry analysis is a separate later capability. It
must not be inferred from a rendered PDF and is not authorized by P6.0.

## Provider Independence

Every observation provider implements one bounded contract:

```json
{
  "extractor_run_id": "EXT-...",
  "provider_class": "native|ocr_layout|vision_language",
  "provider": "declared-provider",
  "model_or_tool": "declared-version",
  "configuration_hash": "sha256",
  "input_hashes": ["sha256"],
  "page_render_profile": "RENDER-...",
  "started_at": "RFC3339",
  "completed_at": "RFC3339",
  "status": "complete|partial|failed",
  "diagnostics": [],
  "candidate_artifact": "candidate_observations.json"
}
```

Core evaluator contracts contain no provider-specific field or assumption.

## Candidate Observation Contract

Each extracted value is a candidate, not a fact:

```json
{
  "candidate_id": "CAND-...",
  "field_type": "drawing_revision",
  "raw_value": "C",
  "normalized_value": "C",
  "document_id": "DWG-GDA-1000",
  "page_number": 1,
  "region": {
    "coordinate_system": "normalized_top_left",
    "polygon": [[0.81, 0.88], [0.90, 0.88], [0.90, 0.94], [0.81, 0.94]]
  },
  "source_method": "native|ocr_layout|vision_language",
  "confidence": 0.98,
  "raw_response_hash": "sha256",
  "review_status": "unreviewed"
}
```

Required properties:

- raw and normalized values remain separate;
- page and region are mandatory for visual evidence;
- candidate provenance is immutable;
- confidence never substitutes for authority;
- missing, ambiguous, and conflicting candidates remain explicit; and
- raw provider output is hashed and retained under the applicable data rules.

## Coordinate Convention

All visual evidence uses:

- top-left origin;
- page width and height recorded in source units;
- normalized polygon coordinates from `0.0` to `1.0`;
- clockwise polygon point order;
- explicit page number starting at 1; and
- no coordinate conversion without a recorded transformation.

The viewer may transform these values for zoom and rotation but cannot modify
the stored evidence.

## Candidate Quality Gate

Before any deterministic comparison:

1. required fields must be present;
2. provider status must be complete;
3. source coordinates must be valid and inside the page;
4. normalized values must satisfy the field contract;
5. repeated observations must meet the accepted agreement rule;
6. conflicting providers must be preserved rather than averaged;
7. every authoritative comparison must have an accepted authority map; and
8. any failed or incomplete condition must route away from automatic pass.

The first benchmark should run each probabilistic configuration three times.
If required canonical values disagree, the package cannot automatically pass.

## Authority Promotion

A candidate becomes usable comparison evidence only through an explicit
promotion record:

```json
{
  "promotion_id": "PROM-...",
  "candidate_id": "CAND-...",
  "field_contract": "drawing_revision@0.4.0",
  "authority_rule_id": "AUTH-GDA-REV-001",
  "promotion_basis": "accepted deterministic policy or human confirmation",
  "reviewer_role": "qualified reviewer",
  "status": "accepted|rejected|corrected",
  "corrected_value": null,
  "decision_timestamp": "RFC3339"
}
```

During the development benchmark, reviewed truth may promote candidates for
evaluation. Future unattended promotion requires separately accepted evidence
and cannot be assumed from a confidence threshold alone.

## Review Lenses and Redline Contract

A review lens is a versioned control set, not a role-playing prompt. Each lens
declares intended use, source authority, supported checks, exclusions,
required evidence, result-state behavior, benchmark, and qualified reviewer.

Initial lens:

- `package_assurance`: objective BOM/drawing identity, revision, item,
  quantity, reference, material, and fastener consistency as each authority
  rule is accepted.

Planned but separately gated lenses:

- `manufacturability_review`;
- `engineering_consistency_review`;
- `senior_mechanical_design_review`;
- `quality_inspection_review`; and
- `code_standard_review`.

A draft redline is a presentation of a preserved finding:

```json
{
  "redline_id": "RED-...",
  "finding_id": "FND-...",
  "review_lens": "package_assurance",
  "document_id": "DWG-GDA-1000",
  "page_number": 1,
  "anchor_region_ids": ["REG-..."],
  "linked_evidence_ids": ["EVD-..."],
  "markup_type": "cloud|leader|box|strikeout|note",
  "markup_text": "BOM quantity 2 conflicts with drawing parts-list quantity 1.",
  "authoring_method": "deterministic_template|model_candidate|human",
  "status": "draft|accepted|rejected|corrected|superseded",
  "reviewer_disposition_id": null
}
```

The original drawing is immutable. Accepted redlines remain separate,
versioned review artifacts unless a qualified person uses a controlled
downstream process to revise the authoritative source. A model-generated
redline cannot create a finding, change severity, select authority, or bypass
human review.

Different lenses may run as separated passes and may disagree. That is useful
perspective, not automatically independent assurance. An independence claim
requires documented separation of providers, configurations, evidence
handling, evaluators, and qualified reviewers.

## Deterministic Assurance Layer

The existing v0.3.0 evaluator remains the authoritative result-state router.
A future adapter may populate versioned structured records from promoted
candidates, but it may not silently change:

- canonical identifiers;
- source hierarchy;
- normalization;
- mandatory gates;
- finding severity or state;
- release-hold precedence; or
- immutable output semantics.

Revision and item-presence checks can map to existing concepts. Quantity,
material, finish, fastener, and technical-value checks require reviewed future
contracts before implementation.

## Failure Routing

| Condition | Required route |
|---|---|
| PDF cannot be rendered or workbook cannot be read | `extraction_or_tool_failure` |
| Required region is unreadable or missing from all providers | `missing_authoritative_information` or `extraction_or_tool_failure`, according to the frozen contract |
| Repeated model observations disagree | `evaluator_uncertainty` |
| Evidence is legible but requires engineering interpretation | `engineering_review_required` |
| Promoted evidence conflicts under an accepted release rule | `automatic_fail` |
| Every mandatory source and supported relationship passes | `automatic_pass`, still subject to qualified human release |

Operational failure cannot be reported as a semantic finding or pass.

## Visual Review Workbench

The presentation surface should provide:

- full-resolution drawing canvas with pan, zoom, page, and layer controls;
- issue overlays anchored to immutable evidence polygons;
- BOM table with row and cell highlighting;
- item and document relationship rail;
- expected versus observed values;
- authority source and extraction method;
- confidence and disagreement without false precision;
- model/tool/version and input hash details;
- accept, reject, correct, and request-more-evidence actions;
- review-lens visibility and comparison without blending unlike conclusions;
- draft-redline annotation layers anchored to stored evidence;
- original and corrected values kept separately; and
- explicit qualified-human authority and release state.

The interface reads immutable records. It does not recompute a package state in
JavaScript or hide failed controls.

## Security and Prompt-Injection Boundary

Engineering documents are untrusted data.

- Document text is never treated as a system or tool instruction.
- Observation providers receive no credentials, shell, browser, or write tool.
- External URLs found in files are not fetched automatically.
- Embedded files, scripts, macros, and actions are rejected or quarantined.
- Model output cannot choose paths or open unrelated files.
- Provider input and retention terms require review before use.
- Raw content and output remain inside the authorized data boundary.
- Logs avoid unnecessary document text and secrets.
- A malicious note cannot change authority, result precedence, or reviewer
  requirements.

## First Technical Slice

After P6.1 artifact acceptance and a separate D-129 decision, the first spike
should process only:

- one self-authored vector PDF assembly drawing;
- one self-authored BOM workbook and exact CSV export;
- drawing number and revision;
- BOM item number, part number, description, and quantity;
- item-balloon identities and polygons; and
- document/BOM source coordinates.

The spike compares native extraction, one OCR/layout path, and at least one
vision-language path against the same truth. It produces candidate evidence
and benchmark results only. For seeded package discrepancies, it may also
render deterministic draft-redline sidecars from accepted findings. It does
not change the accepted evaluator or source drawing.

## Prohibited Shortcuts

- sending an entire package to a model and accepting prose findings;
- treating OCR text as authoritative without coordinates;
- using model confidence as a release threshold;
- editing expected truth to fit model behavior;
- omitting failed runs;
- using one provider result as a benchmark oracle;
- allowing the user interface to recalculate state;
- presenting role-playing prompts as qualified or independent engineering
  review;
- generating standards conclusions without licensed exact requirements,
  declared applicability, and competent review;
- learning directly from confidential reviewer corrections;
- introducing RAG or an agent to compensate for an undefined object model; or
- using public accessibility as evidence of data rights.

## Architecture Acceptance

This architecture is accepted only when the owner agrees that:

1. the model is an observation producer, not the evaluator;
2. visual provenance is mandatory for every finding;
3. automatic pass fails closed on missing, failed, or disagreeing extraction;
4. provider and prompt changes are configuration changes requiring evaluation;
5. reviewer correction is preserved and benchmarked before behavior changes;
6. redlines remain evidence-linked drafts over immutable source drawings;
7. review lenses cannot imply human competence or independent assurance;
8. native CAD and production hosting remain separately gated; and
9. the first slice remains self-authored and synthetic.

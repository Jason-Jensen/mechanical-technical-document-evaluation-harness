# P6.0 Manufacturer Multimodal Product Discovery

**Version:** 0.4.0 candidate

**Date:** 2026-07-26

**WBS:** P6.0

**Branch:** `codex/p6.0-multimodal-product-discovery`

**Authority:** D-127

**Status:** Definition complete and ready for owner review

## Executive Decision

The initial product user is a manufacturer reviewing a mechanical drawing and
its bill of materials before purchasing, fabrication, or assembly acts on the
package.

The product is not a general engineering chatbot and is not initially a CAD or
PLM replacement. Its first job is:

> Find expensive or time-wasting inconsistencies between a BOM and its
> mechanical drawings, show the exact conflicting locations, explain the
> controlling source and consequence, and prepare evidence for a qualified
> human release decision.

This direction is based on the owner's manufacturing-focused market evidence,
the accepted v0.3.0 relationship engine, prior public-package fit-gap work, and
current product and research evidence. It is a product hypothesis until it is
tested with people outside the project.

## Owner Market Evidence

The owner supplied the following initial evidence on 2026-07-26:

- the first intended user is a manufacturer;
- the best-understood package is a BOM plus mechanical drawing combination;
- any error can damage trust, but priority should follow potential cost and
  wasted time;
- the desired product needs a stronger visual and multimodal demonstration;
  and
- independent-client contact is intentionally deferred for now.

This evidence is sufficient to select and build a bounded demonstrator. It is
not sufficient to claim product-market fit, willingness to pay, or broad
generalization.

## Manufacturer Job

### Trigger

A drawing package and BOM are about to be released to purchasing, machining,
fabrication, assembly, inspection, or an outside supplier.

### Current work

A reviewer opens multiple files, locates title blocks and revision tables,
compares BOM rows with balloons and notes, searches detail drawings, and tries
to determine whether every changed fact propagated to every affected source.

### Desired outcome

The reviewer should spend less time locating and transcribing information and
more time deciding whether a real conflict is acceptable.

### Product promise

The product provides a first-pass package assurance review. It does not approve
the design, certify compliance, replace engineering judgment, or guarantee
that every defect was found.

## The Product Moment

The first compelling demonstration should show one understandable assembly,
not a dashboard full of abstract control identifiers.

1. The reviewer opens a mechanical assembly drawing and BOM.
2. The system identifies the drawing number, revision, BOM table, item
   balloons, quantities, materials, and relevant notes.
3. One click on a finding highlights the exact drawing region and the exact
   BOM row.
4. The finding explains the expected value, observed value, authority source,
   extraction confidence, and manufacturing consequence.
5. A draft redline marks the affected drawing region and links it to the
   conflicting BOM cell or related drawing region.
6. Related documents and revisions appear as a small relationship map.
7. The reviewer accepts, rejects, corrects, or escalates the candidate finding
   and its draft redline.
8. The original extraction, review decision, accepted markup, and final
   evidence remain
   traceable.

The intended reaction is not merely "the software read a PDF." It is:

> It connected the same part across the assembly drawing, detail drawing, and
> BOM, found the stale or conflicting value, and showed me exactly where it
> came from.

## Mistake Risk Model

"Find any mistake" is not testable. The product therefore ranks mistakes by
manufacturing consequence, source authority, and technical feasibility.

| ID | Mistake class | Example | Likely consequence | First product treatment |
|---|---|---|---|---|
| `MFG-001` | Revision or release-state conflict | BOM refers to Rev C while the supplied drawing is Rev B | Fabrication or purchasing acts on obsolete definition | Tier 1 |
| `MFG-002` | BOM item missing from drawing | BOM item 7 has no balloon or accepted drawing representation | Part is omitted, relationship is wrong, or BOM is stale | Tier 1 |
| `MFG-003` | Drawing item missing from BOM | Balloon 12 appears on the assembly but no BOM row resolves to it | Purchasing shortage, undocumented part, or assembly delay | Tier 1 |
| `MFG-004` | Quantity conflict | BOM requires two bearings while drawing callouts imply one or four | Shortage, excess purchasing, incomplete assembly, or rework | Tier 1 |
| `MFG-005` | Part, material, or finish conflict | Shaft detail calls for 1045 steel while the BOM lists 4140 | Wrong stock or process, scrap, rework, or supplier query | Tier 1 |
| `MFG-006` | Fastener or purchased-part conflict | Drawing calls for M10 hardware while the BOM lists M8 | Assembly stoppage, field substitution, or rework | Tier 1 |
| `MFG-007` | Change-propagation gap | A revised detail or note did not update the assembly or BOM | Stale downstream work and repeated nonconformance | Tier 2 |
| `MFG-008` | Conflicting dimension, tolerance, or unit | Two views give different dimensions or incompatible units | Machined scrap, inspection failure, or engineering clarification | Tier 2 |
| `MFG-009` | Missing manufacturing requirement | Heat treatment, coating, weld, inspection, or special-process note is absent from a required view | Improper manufacture, rework, quality escape, or delay | Tier 2 |
| `MFG-010` | Configuration or effectivity mismatch | Parts from different product variants appear in one release package | Wrong product configuration or unusable inventory | Tier 2 |
| `MFG-011` | Unreadable or ambiguous evidence | A scan, overlapping callout, or weak table extraction cannot support one exact interpretation | False confidence unless the system abstains | Mandatory uncertainty control |
| `MFG-012` | Deep design or DFM concern | Datum strategy, tolerance stack, tooling access, or structural adequacy is questionable | Potential scrap, redesign, or safety concern | Explicitly deferred |

Tier 1 errors form the first product benchmark. Tier 2 errors remain roadmap
items until Tier 1 extraction, evidence location, and abstention are reliable.
`MFG-012` is not part of the initial product claim.

## Prioritized Initial Checks

The first three multimodal checks should be:

1. **Drawing and BOM revision agreement.**
2. **BOM row and drawing-balloon reciprocity.**
3. **BOM and drawing quantity agreement.**

Material/finish and fastener checks follow after the same evidence and
authority mechanism is proven. Dimension, tolerance, GD&T, DFM, code, and
safety judgments do not enter the first slice.

The first two checks reuse concepts already present in the accepted v0.3.0
relationship model. Quantity agreement remains a previously declared authority
gap and requires a new reviewed authority rule before it becomes an evaluator
claim.

## Redline and Review-Lens Direction

Evidence-linked drawing redlines are a target product capability, not merely a
presentation effect. A redline is a versioned annotation sidecar over the
unchanged source drawing. It contains the exact source region, finding,
review-lens identity, authoring method, consequence, status, and reviewer
disposition.

The product should eventually support these separately controlled lenses:

| Review lens | Review question | Near-term treatment |
|---|---|---|
| Package assurance | Do the BOM, drawing identities, revisions, items, quantities, and references agree? | First product and demonstrator |
| Manufacturability | Is the part definition likely to create avoidable machining, fabrication, tooling, access, or process difficulty? | Later engineering-review research |
| Engineering consistency | Are dimensions, notes, materials, interfaces, calculations, and configuration internally coherent? | Later bounded checks |
| Senior mechanical design | Does the package show the completeness, clarity, maintainability, and design intent expected from an experienced mechanical review? | Later checklist and evidence model; not a simulated human authority |
| Quality and inspection | Can critical requirements be verified, and are inspection, traceability, acceptance, and special-process needs clear? | Later bounded checks |
| Code and standard | Does the package meet exact applicable requirements from an authorized source and declared jurisdiction or project basis? | Blocked until licensed requirements and competent review are available |

Each lens must have its own:

- intended question and exclusions;
- accepted source-authority map;
- deterministic checks or bounded observation questions;
- evidence and uncertainty requirements;
- qualified reviewer role;
- benchmark cases; and
- versioned result and redline layer.

Running several prompts through one model is not independent review. The
product may call them separate review lenses, but it may claim independence
only when provider, configuration, evidence path, evaluator, and human reviewer
separation are documented and sufficient for the stated claim.

The first redlines will cover objective package discrepancies only: revision,
item-presence, quantity, missing reference, material, and fastener conflicts.
DFM, senior-design, quality, code, and standards redlines remain
`engineering_review_required` suggestions until their own authority and
benchmark gates are accepted.

## Market and Competitive Reading

The current market establishes several table stakes:

- CoLab AutoReview promotes visual markups, cross-sheet inconsistencies,
  standards-guided checklists, direct CAD context, and human review.
- Bluebeam Smart Review detects drawing-set health and coordination issues and
  presents findings in an issue dashboard.
- Autodesk promotes drawing-data extraction, specification sectioning, and
  risk surfacing inside its construction platform.
- Siemens treats design structure and engineering BOM as separate but aligned
  objects, with visual cross-probing and controlled change propagation.
- OpenBOM describes BOM review as an object-and-relationship workflow rather
  than a prompt over a spreadsheet.

These products mean that generic OCR, document chat, a PDF viewer, and a list
of AI comments are not meaningful differentiation.

## Positioning Hypothesis

### Wedge

Evidence-grade pre-release assurance for manufacturers exchanging mechanical
drawings and BOMs as files.

### Initial user hypothesis

The strongest initial fit is a small or mid-sized manufacturer, machine
builder, contract manufacturer, or supplier that receives or releases PDF
drawings and spreadsheet BOMs but does not have a clean, fully aligned PLM
digital thread.

### Differentiation hypothesis

- source-linked findings instead of unsupported comments;
- cross-document relationships instead of single-page review;
- visible authority and uncertainty instead of model confidence alone;
- deterministic release-state routing after extraction;
- immutable evidence and reviewer decisions;
- local or private deployment as an eventual option; and
- useful operation on ordinary PDF and spreadsheet handoffs.

These are hypotheses, not accepted market facts.

## What We Will Not Build First

- a general engineering chatbot;
- broad "find every error" claims;
- autonomous drawing approval or release;
- full native CAD geometry analysis;
- authoritative DFM, FEA, tolerance-stack, or code-compliance judgment;
- standards content copied from restricted publications;
- a PLM, ERP, PDM, or document-management replacement;
- a public multi-tenant upload service;
- automatic modification of authoritative drawings or accepted redlines;
- online learning from reviewer behavior;
- RAG over uncontrolled client data; or
- agentic actions that change engineering records.

## Evidence Strategy Without Client Outreach

The project can make meaningful progress before independent-client contact by
using three controlled evidence layers:

1. **Self-authored development package:** the Jensen Guarded Drive Assembly,
   with a clean drawing/BOM package and reviewed seeded faults.
2. **Rights-reviewed public packages:** existing NASA/JPL Open Source Rover and
   OpenFlexure evidence, plus a later clearly licensed conventional drawing
   package if one passes the rights and fit gate.
3. **Future external manufacturer package:** only after D-124 provider
   readiness and a separate client/data authorization.

Public accessibility is not treated as permission. Every external artifact
requires an explicit license, version, attribution, allowed-use record, and
hash before content is used.

## Research Findings That Constrain Claims

Current research supports a hybrid, evidence-first approach:

- DrawingVQA reports that state-of-the-art multimodal models remain
  substantially behind experts on deeper engineering-drawing reasoning.
- A 2025 mechanical-drawing study used a region detector plus specialized
  vision-language parsing rather than one unrestricted prompt. Its reported
  hallucination rate remained material even after domain-specific training.
- Current document-layout services can return text, tables, figures, and
  coordinates, but those capabilities do not by themselves establish
  engineering meaning or source authority.

The product must therefore separate observation, normalization, authority,
deterministic comparison, and human decision.

## Product Measures

The first prototype is judged by:

- percentage of required fields with exact source coordinates;
- exact title-block and BOM-field accuracy;
- exact balloon-to-BOM relationship accuracy;
- seeded-fault detection and clean-package false findings;
- rate of correct abstention on unreadable or ambiguous evidence;
- reviewer acceptance, rejection, and correction rates;
- exact result-state routing;
- reproducibility across model and environment versions;
- time and cost per package, recorded but not yet optimized; and
- findings that prevent a simulated purchasing or fabrication error.

The project does not set a revenue, adoption, or time-savings claim before
external evidence exists.

## Later Market Validation

Independent-client interviews are not required to begin the demonstrator. They
will be required before the project claims demand or commits to a commercial
product.

The later validation package should test:

- who owns the release check;
- which files arrive together in practice;
- the most costly recent package error;
- current review effort and interruption cost;
- acceptable false-positive and false-negative behavior;
- data residency and confidentiality requirements;
- who would pay and from which budget;
- integration expectations; and
- whether a visual finding plus evidence is sufficient to change a release
  decision.

No outreach is authorized by P6.0.

## P6.0 Definition of Done

P6.0 is complete when:

1. the manufacturer user and BOM/drawing job are frozen;
2. the high-cost mistake taxonomy and initial three checks are frozen;
3. the Jensen demonstrator package is specified;
4. the extraction-to-evaluator architecture is specified;
5. the benchmark and improvement loop are specified;
6. the draft-redline contract and staged review-lens roadmap are specified;
7. current market, research, rights, security, and human-authority evidence is
   recorded;
8. P5.4 owner acceptance and P6.0 authority are recorded;
9. no model, PDF, CAD, upload, API, database, RAG, or agent implementation is
   added; and
10. the next implementation gate remains an explicit owner decision.

## Proposed D-128

> Accept the P6.0 manufacturer product thesis, mistake priorities, demonstrator
> specification, evidence-linked draft-redline direction, staged review-lens
> roadmap, multimodal architecture, benchmark, and improvement loop.
> Authorize P6.1 to create only the self-authored Jensen Guarded Drive Assembly
> development artifacts and reviewed truth labels. Do not yet authorize model
> calls, external artifact ingestion, native CAD interpretation, evaluator
> rule changes, public upload, client data, or product release.

## Sources

Research was performed on 2026-07-26. Product pages are vendor claims and are
used for market positioning, not independent performance evidence.

- CoLab AutoReview:
  https://www.colabsoftware.com/product/autoreview
- CoLab AI drawing review:
  https://www.colabsoftware.com/product/ai-drawing-reviews
- Bluebeam Smart Review:
  https://support.bluebeam.com/revu/how-to/use-smart-review.html
- Autodesk AI for Construction:
  https://construction.autodesk.com/workflows/artificial-intelligence-construction/
- Siemens design and BOM alignment:
  https://blogs.sw.siemens.com/teamcenter/why-cad-bom-separation/
- Siemens multi-BOM change:
  https://blogs.sw.siemens.com/teamcenter/teamcenter-multi-bom-edits/
- OpenBOM object and relationship workflow:
  https://www.openbom.com/blog/plm-and-bom-management/ai-workflows-plm-business-objects
- DrawingVQA:
  https://arxiv.org/abs/2607.15418
- Hybrid 2D engineering-drawing parsing:
  https://arxiv.org/abs/2506.17374
- Microsoft Document Intelligence layout model:
  https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/prebuilt/layout
- Google Document AI layout parser:
  https://docs.cloud.google.com/document-ai/docs/layout-parse-chunk
- OpenAI image and PDF input overview:
  https://platform.openai.com/docs/quickstart/make-your-first-api-request
- CERN Open Hardware:
  https://openscience.web.cern.ch/hardware
- Existing public-package research:
  `docs/package_assurance/dual_public_package_intake_fit_gap_2026-07-20.md`

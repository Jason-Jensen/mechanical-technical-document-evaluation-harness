# Jensen Guarded Drive Assembly Demonstrator Specification

**Version:** 0.4.0 implementation candidate

**Date:** 2026-07-26

**WBS:** P6.0 accepted; P6.1 owner review

**Package ID:** `PKG-JE-GDA-001`

**Status:** P6.1 artifact set authored and verification-ready; owner acceptance pending

## Purpose

The Jensen Guarded Drive Assembly is a self-authored mechanical manufacturing
package for developing and evaluating visual BOM/drawing assurance.

It is deliberately small enough to understand in one sitting but rich enough
to exercise revisions, balloons, quantities, materials, purchased parts,
fabricated details, fasteners, referenced drawings, and visual evidence.

The package is a software-development and demonstration artifact. It is not a
released design, fabrication instruction, safety guard design, or statement
that the assembly is fit for physical manufacture.

## Assembly Concept

The demonstrator is a bench-scale guarded belt-drive assembly containing:

- a fabricated base plate;
- an adjustable motor plate;
- one electric motor;
- a driven shaft;
- two mounted bearings;
- two pulleys and one belt;
- a sheet-metal guard and brackets;
- keys, bolts, washers, and mounting hardware; and
- one assembly drawing plus controlled detail drawings.

The assembly should be visually recognizable and suitable for an exploded or
isometric view with item balloons. No engineering load, speed, guard,
electrical, or safety adequacy is claimed.

## Controlled Artifact Set

| Artifact ID | Proposed path | Purpose | Authority class |
|---|---|---|---|
| `DOC-GDA-INDEX` | `package/files/control/document_register.csv` | Human-readable drawing identity, revision, status, and file list | Self-authored controlling register |
| `DOC-GDA-BOM` | `package/files/control/bom.xlsx` | Released assembly items, quantities, identifiers, materials, and drawing references | Self-authored BOM authority |
| `DOC-GDA-BOM-CSV` | `package/inputs/bom_or_equipment_list.csv` | Canonical machine-readable export accepted by the v0.3 loader | Derived exact export |
| `DWG-GDA-1000` | `package/files/drawings/JE-GDA-1000.pdf` | Assembly and exploded views, balloons, revision table, and assembly notes | Self-authored assembly authority |
| `DWG-GDA-1101` | `package/files/drawings/JE-GDA-1101.pdf` | Base plate detail | Self-authored detail authority |
| `DWG-GDA-1102` | `package/files/drawings/JE-GDA-1102.pdf` | Motor plate detail | Self-authored detail authority |
| `DWG-GDA-1103` | `package/files/drawings/JE-GDA-1103.pdf` | Driven shaft detail | Self-authored detail authority |
| `DWG-GDA-1104` | `package/files/drawings/JE-GDA-1104.pdf` | Guard body detail | Self-authored detail authority |
| `DWG-GDA-1105` | `package/files/drawings/JE-GDA-1105.pdf` | Guard bracket detail | Self-authored detail authority |
| `DOC-GDA-AUTH` | `package/authority/authority_map.json` | Exact field authority and conflict behavior | Accepted v0.3 authority model plus package-specific reviewed extensions |
| `DOC-GDA-MANIFEST` | `package/package_manifest.json` | Versioned package inventory and hashes | Derived package control |
| `DOC-GDA-TRUTH` | `truth/development_truth.json` | Expected fields, regions, relationships, and findings | Development truth, excluded from candidate package access |
| `CAD-GDA-SOURCE` | `source/jensen_guarded_drive.FCStd` | Parametric FreeCAD source for the package | Self-authored deterministic BREP |
| `CAD-GDA-STEP` | `source/jensen_guarded_drive.step` | Neutral 3D derivative for inspection | Derived from the self-authored CAD source |

The source geometry and drawings were authored with FreeCAD 1.1.1. The PDFs
are native TechDraw vector sheets, not generated drawing-like images. The
FreeCAD and STEP sources remain outside the candidate evaluator contract; the
controlled PDFs and BOM are the first multimodal product inputs.

## Drawing Register Baseline

| Drawing number | Title | Clean revision | Status |
|---|---|---:|---|
| `JE-GDA-1000` | Guarded Drive Assembly | C | Released for demonstrator |
| `JE-GDA-1101` | Base Plate | B | Released for demonstrator |
| `JE-GDA-1102` | Adjustable Motor Plate | A | Released for demonstrator |
| `JE-GDA-1103` | Driven Shaft | B | Released for demonstrator |
| `JE-GDA-1104` | Guard Body | A | Released for demonstrator |
| `JE-GDA-1105` | Guard Bracket | A | Released for demonstrator |

"Released for demonstrator" is a synthetic package state. It is not
engineering release authority.

## BOM Baseline

| Item | Part number | Description | Quantity | Type | Material or specification | Drawing |
|---:|---|---|---:|---|---|---|
| 1 | `JE-GDA-1101` | Base plate | 1 | Fabricated | ASTM A36 declared for demonstrator only | `JE-GDA-1101` |
| 2 | `JE-GDA-1102` | Adjustable motor plate | 1 | Fabricated | ASTM A36 declared for demonstrator only | `JE-GDA-1102` |
| 3 | `JE-GDA-1103` | Driven shaft | 1 | Fabricated | AISI 1045 declared for demonstrator only | `JE-GDA-1103` |
| 4 | `JE-GDA-2101` | Driver pulley | 1 | Purchased | Synthetic catalog value | Reference only |
| 5 | `JE-GDA-2102` | Driven pulley | 1 | Purchased | Synthetic catalog value | Reference only |
| 6 | `JE-GDA-2103` | Mounted bearing | 2 | Purchased | Synthetic catalog value | Reference only |
| 7 | `JE-GDA-2104` | V-belt | 1 | Purchased | Synthetic catalog value | Reference only |
| 8 | `JE-GDA-1104` | Guard body | 1 | Fabricated | 16 ga mild steel, demonstrator value | `JE-GDA-1104` |
| 9 | `JE-GDA-1105` | Guard bracket | 2 | Fabricated | ASTM A36 declared for demonstrator only | `JE-GDA-1105` |
| 10 | `JE-GDA-2105` | Electric motor | 1 | Purchased | Synthetic catalog value | Reference only |
| 11 | `JE-GDA-3101` | M8 x 25 hex bolt | 8 | Hardware | Synthetic specification | Assembly drawing |
| 12 | `JE-GDA-3102` | M8 flat washer | 8 | Hardware | Synthetic specification | Assembly drawing |
| 13 | `JE-GDA-3103` | M10 x 35 hex bolt | 4 | Hardware | Synthetic specification | Assembly drawing |
| 14 | `JE-GDA-3104` | Parallel key | 2 | Hardware | Synthetic specification | Shaft and assembly drawings |

Material and specification strings are development values. The project will
not copy controlled text from ASME, ISO, ASTM, or another restricted standard.

## Visual Regions to Author

The clean assembly drawing must contain clearly separable regions:

- title block with drawing number, revision, sheet, title, and status;
- revision table with at least three revision rows;
- exploded or isometric assembly view;
- at least one orthographic view;
- item balloons 1 through 14;
- one drawing-native parts list for comparison with the external BOM;
- fastener and quantity callouts;
- references to the five detail drawings;
- general notes including one material or finish statement; and
- a visible human-review and demonstrator-only disclaimer.

Every labeled region receives normalized page coordinates and a stable region
ID in the truth record.

## Development Scenarios

| Scenario ID | Seeded condition | Expected package state | Required visual evidence |
|---|---|---|---|
| `GDA-S00-CLEAN` | All accepted fields and relationships agree | `automatic_pass` only after complete, repeatable extraction | All required title-block, BOM, balloon, and reference regions |
| `GDA-S01-REVISION` | Assembly PDF title block says B while register and BOM release identify C | `automatic_fail` | Title-block revision plus controlling register/BOM revision |
| `GDA-S02-BOM-NO-BALLOON` | BOM item 7 has no accepted assembly balloon or representation | `automatic_fail` | BOM row 7 and negative-evidence drawing scope |
| `GDA-S03-BALLOON-NO-BOM` | Balloon 15 appears but no BOM row resolves to it | `automatic_fail` | Balloon 15 coordinates and complete BOM scope |
| `GDA-S04-QUANTITY` | Bearing quantity is 1 in the drawing parts list and 2 in the BOM | `automatic_fail` | Both quantity cells and authority rule |
| `GDA-S05-MATERIAL` | Shaft detail says 4140 while BOM authority says 1045 | `automatic_fail` | Shaft note and BOM material cell |
| `GDA-S06-FASTENER` | Assembly callout identifies M10 while BOM item identifies M8 | `automatic_fail` | Callout and BOM row |
| `GDA-S07-MISSING-DETAIL` | Assembly references `JE-GDA-1105`, but that controlled PDF is absent | `automatic_fail` | Drawing reference plus package inventory absence |
| `GDA-S08-DEGRADED-SCAN` | Required title-block or balloon evidence is intentionally unreadable | `extraction_or_tool_failure` or `evaluator_uncertainty` | Degraded region and extraction diagnostics |

The exact state for `GDA-S08-DEGRADED-SCAN` is frozen when the extraction
contract distinguishes tool failure from genuine model disagreement.

## Input Conditions

The complete future benchmark should include:

- original vector PDFs;
- 300 DPI rasterized PDFs;
- 200 DPI and 150 DPI degraded variants;
- one small rotation or skew variant;
- one light scan-noise variant;
- one title-block layout variant; and
- one BOM workbook plus its exact CSV export.

P6.1 includes the original vector PDFs and one deterministic 150 DPI,
noise-and-skew degraded assembly sheet with an intentionally unreadable title
block. The remaining resolution and layout variants are deferred until D-129
freezes the extraction contract. These conditions test document handling.
They do not create a broad scanned-drawing performance claim.

## Truth Record

The benchmark truth must be authored separately from extraction code and
include:

- exact input file hashes;
- document, page, and region IDs;
- normalized polygons for every expected field;
- raw and normalized expected text;
- expected BOM rows and column meanings;
- expected item-balloon identities and relationships;
- accepted source authority per field;
- expected findings and package state;
- expected uncertainty or abstention conditions; and
- a change history for every truth revision.

No held-out truth may be placed in an implementation branch or exposed to a
model-development context before the accepted custody gate.

## Demonstration Storyboard

The target review screen has five synchronized areas:

1. **Drawing canvas:** full-resolution sheet with visible issue overlays.
2. **BOM panel:** spreadsheet rows with exact matching or conflicting cells.
3. **Relationship rail:** item, drawing, revision, and source connections.
4. **Finding inspector:** expected, observed, authority, confidence,
   consequence, and reviewer controls.
5. **Review-lens and redline controls:** package-assurance findings are shown
   separately from future manufacturability, engineering, quality, and
   standards suggestions.

Clicking a finding must cross-highlight both the drawing evidence and BOM
evidence and show a draft redline anchored to the affected region. Clicking an
item must reveal every related balloon, detail drawing, BOM row, finding, and
redline.

The P6.1 artifact set should include a reviewed expected-redline sidecar for
each seeded package fault. It defines anchor regions, linked evidence, concise
markup text, lens `package_assurance`, and expected reviewer action. It does
not alter any PDF or source drawing.

## P6.1 Authoring Acceptance

P6.1 may be accepted only when:

1. every artifact is self-authored or has explicit recorded permission;
2. all files are marked synthetic and not for fabrication;
3. the clean package has one reviewed source of truth;
4. all item, quantity, material, revision, and drawing relationships are
   reviewed by the owner;
5. each fault changes only the intended condition;
6. all source and derivative hashes are recorded;
7. fault generation is reproducible;
8. truth labels are separate from candidate extraction outputs;
9. no restricted standard text or proprietary design is copied;
10. expected redlines are stored as sidecars and never alter source drawings;
11. no multimodal model is run during artifact authoring; and
12. a separate D-129 gate is reviewed before extraction implementation.

## Exclusions

This specification does not authorize:

- physical fabrication;
- engineering calculations or design adequacy claims;
- native CAD geometry interpretation;
- PDF/OCR/VLM implementation or provider calls;
- new evaluator checks;
- client or confidential data;
- public upload or hosting;
- agent, RAG, database, or production API work; or
- automatic release, approval, or redline modification.

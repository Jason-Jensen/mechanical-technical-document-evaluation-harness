# P6.1 Jensen Guarded Drive Authoring Evidence

**Date:** 2026-07-26

**Branch:** `codex/p6.1-jensen-guarded-drive-package`

**Status:** Review-ready; owner acceptance pending

## Objective

Create a realistic, rights-clear mechanical drawing and BOM package that can
support the first visual package-assurance demonstration without using
proprietary client data, generated drawing images, OCR, or a multimodal model.

## Authored Package

- A recognizable guarded belt-drive assembly with 14 controlled BOM items.
- One assembly drawing and five fabricated-part detail drawings.
- Native FreeCAD BREP geometry, a FreeCAD source file, and a STEP derivative.
- Native vector TechDraw PDFs with title blocks, views, notes, parts list, and
  assembly balloons.
- A controlled BOM workbook plus canonical CSV and JSON inputs.
- A package manifest that passes all eight accepted v0.3 authoring gates.
- A package-specific authority map extending the accepted v0.3 authority
  model.
- Development truth with page regions, BOM cells, relationships, and hashes.
- Eight isolated fault cases and eight expected-redline sidecars.
- Assembled, exploded, and degraded-scan preview images.

## Conventional Authoring Method

The engineering artifacts were built from an explicit design basis and
deterministic scripts. FreeCAD 1.1.1 produced the solid geometry, assembly,
STEP derivative, TechDraw views, title blocks, parts list, balloons, and PDF
exports. The BOM workbook was built as structured spreadsheet data. No image
generation model, OCR system, VLM, copied client package, vendor drawing, or
restricted standard content was used.

The package is self-authored and synthetic, but it follows normal mechanical
document conventions. It is explicitly marked `NOT FOR FABRICATION`.

## Controlled Fault Cases

| Scenario | Isolated change |
|---|---|
| `GDA-S01-REVISION` | Assembly title-block revision B replaces C |
| `GDA-S02-BOM-NO-BALLOON` | Assembly balloon 7 is removed |
| `GDA-S03-BALLOON-NO-BOM` | Assembly balloon 15 is added |
| `GDA-S04-QUANTITY` | Drawing parts-list bearing quantity changes from 2 to 1 |
| `GDA-S05-MATERIAL` | Shaft detail material changes from AISI 1045 to AISI 4140 |
| `GDA-S06-FASTENER` | Assembly fastener callout changes from M8 to M10 |
| `GDA-S07-MISSING-DETAIL` | Required drawing `JE-GDA-1105.pdf` is removed |
| `GDA-S08-DEGRADED-SCAN` | Assembly sheet becomes a noisy, skewed 150 DPI raster with an unreadable title block |

Materialization checks confirmed that S05 changes only
`JE-GDA-1103.pdf`, and S07 removes only `JE-GDA-1105.pdf`.

## Verification Evidence

- Every clean and changed PDF is a readable one-page PDF with the expected
  ANSI page size.
- All six clean drawings and the assembled/exploded CAD previews were rendered
  and visually inspected.
- The degraded scan was rendered and visually inspected.
- The BOM workbook was rendered, inspected, and checked for formula errors.
- All eight accepted package authoring gates pass.
- Package-specific automated tests cover the register, BOM, manifest, CAD
  sources, scenarios, truth, expected redlines, rights, and hashes.
- Artifact hashes use repository-relative POSIX paths.

## Review Boundary

P6.1 does not establish engineering design adequacy, guard safety, code or
standard compliance, manufacturability, or fabrication approval. Purchased
components are simplified self-authored representations, not vendor models.

FreeCAD 1.1 associative dimension references were not stable across the
multi-sheet scripted recomputes. Dimension callouts therefore come directly
from the controlled design basis, while views, title blocks, tables, and
balloons remain native TechDraw objects.

The accepted v0.3 structured relationship engine is datasheet-centric and is
not the future visual assembly evaluator. P6.1 proves package authorship,
control, and authoring-gate compatibility. It does not run extraction or make
a clean-package performance claim.

D-129 remains unaccepted. No OCR, PDF extraction, VLM provider, new visual
relationship evaluator, or client-facing release is authorized by this work.

## Owner Review

Owner acceptance should confirm that the six drawings, 14 BOM items,
quantities, materials, revisions, drawing references, eight fault cases, and
expected redline messages are suitable as the development truth for the next
multimodal work block.

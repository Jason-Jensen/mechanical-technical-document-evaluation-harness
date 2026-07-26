# Jensen Guarded Drive Assembly Development Package

**Package ID:** `PKG-JE-GDA-001`

**Status:** P6.1 development artifact; owner review required

This directory contains a self-authored mechanical assembly package used to
develop visual BOM and drawing assurance. The geometry, dimensions, drawing
content, BOM, truth labels, and controlled faults are generated
deterministically from the recorded design basis.

The package is realistic in structure but synthetic in ownership and intended
use. It is not an engineering release, a fabrication instruction, a safety
guard design, or evidence that the assembly is fit for manufacture.

## Artifact Separation

- `source/` contains the design basis and generated CAD source.
- `package/` contains the clean candidate manufacturing package.
- `truth/` contains development-only expected evidence and redlines.
- `scenarios/` contains isolated controlled-fault definitions and changed
  artifacts.
- `renders/` contains CAD render previews for human review.
- `provenance/` contains tool, rights, and hash records.

Candidate evaluation must not read `truth/` or scenario expected outcomes.
The package remains a development case and is not held-out benchmark evidence.

## Reproduction

Run the repository generation scripts using the recorded FreeCAD and workbook
toolchain. The generated source and derivative hashes are recorded in
`provenance/artifact_hashes.json`.

No image-generation model, OCR system, vision-language model, proprietary
design, client artifact, or restricted standard text is used.

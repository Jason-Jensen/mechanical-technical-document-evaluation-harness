# P5.4 Local Audit Explorer Gate

**Decision:** D-125

**Status:** Accepted for implementation

**Owner authority:** Project owner instruction dated 2026-07-24

## Objective

Create a local, read-only demonstration surface over the accepted deterministic
package-assurance evaluator. The explorer shall let a supervised reviewer run
the five accepted P5.1 development and synthetic scenarios, inspect the exact
staged structured inputs, follow gate and relationship outcomes, and inspect
the four immutable audit outputs.

This decision authorizes a presentation adapter only. It does not authorize a
new evaluator, rule, schema, oracle, benchmark claim, client workflow, or
production service.

## Intended Use

- Run locally on the project owner's Windows computer.
- Help the owner, qualified reviewers, and supervised demonstration audiences
  understand the current structured package-assurance workflow.
- Use only the accepted development package and fixed synthetic mutations.
- Show evidence already produced by the independently executable evaluator.

## Authorized Capability

The explorer may:

1. bind an HTTP server to `127.0.0.1` only;
2. list exactly the five accepted P5.1 demonstration scenarios;
3. execute one selected scenario through the accepted development benchmark
   runner;
4. create a unique evidence directory under
   `runs/package-assurance-audit-explorer/`;
5. show package state, release hold, gates, relationship checks, and findings;
6. list and read the staged producer-visible package files;
7. list and read the four published audit outputs; and
8. open the local interface in the user's default browser.

## Data Boundary

Allowed data:

- synthetic development package content;
- repository-internal public contracts and schemas needed by the evaluator;
- newly generated local run evidence.

Prohibited data and access:

- held-out, protected, oracle, or custodian-only content;
- client, confidential, personal, proprietary, export-controlled, or
  otherwise restricted artifacts;
- arbitrary user-selected directories or uploads;
- network retrieval or transmission; and
- existing run discovery outside the explorer's current in-memory session.

## Safety and Security Controls

- The server defaults to loopback and rejects non-loopback bind addresses.
- The browser cannot submit a filesystem path.
- Every readable file must belong to a server-registered explorer run.
- File access is containment-checked, extension-allowlisted, and size-limited.
- Inputs are read-only views. The explorer creates new evidence and never
  edits a source package, accepted fixture, result, or prior run.
- Security headers disable external content, framing, referrers, and MIME
  sniffing.
- The interface continuously states that a qualified human decision remains
  required and that the result is not engineering sign-off.

## Explicit Exclusions

P5.4 does not add or authorize:

- public or production hosting;
- authentication, accounts, API consumers, or databases;
- arbitrary package intake;
- client contact or client artifact access;
- PDF, CAD, image, or multimodal extraction;
- redline editing or correction workflows;
- evaluator tuning or acceptance-criteria changes;
- engineering approval, code-compliance opinions, or autonomous release;
- P4.3 release work; or
- ISO/IEC 42001 conformity, certification, or independent-assurance claims.

`AIR-003` remains the release hold and `D-124` remains blocked.

## Architecture Boundary

The accepted evaluator remains independently executable. The explorer is a
replaceable local presentation adapter:

`browser -> loopback explorer -> accepted development runner -> accepted evaluator -> immutable run outputs`

The explorer may summarize stored results but must not recompute, override, or
reinterpret evaluator states or findings.

## Acceptance Criteria

1. The server refuses non-loopback bind addresses.
2. The scenario catalog exactly matches the five ordered P5.1 cases.
3. A selected scenario executes in a unique non-overwriting directory.
4. Browsable inputs come only from the newly staged producer-visible package.
5. No `expected`, held-out, protected, or custodian path is exposed.
6. The four published outputs are present and browsable.
7. The interface shows the stored result state, release hold, gate/check
   outcomes, findings, evidence, evaluator revision, and human-review boundary.
8. Traversal, unknown run, unsupported file, oversized file, malformed request,
   and concurrent-run attempts fail closed.
9. Focused tests cover server, registry, execution, file access, and HTTP
   behavior.
10. Protected-safe regression, repository validation, lint, governance,
    frozen baseline, and portfolio demo remain passing.
11. Desktop and mobile browser inspection confirms that the interface is
    readable, interactive, and free of overlapping controls.

## Definition of Done

P5.4 is complete when the accepted implementation and evidence satisfy every
criterion above, the controlling workbook and governance impact record are
updated, hosted Linux CI passes, and the owner reviews the local explorer.

Public deployment remains a separate later decision.

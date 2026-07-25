# P5.4 Local Audit Explorer Review

**Version:** 0.3.0

**Date:** 2026-07-24

**Authority:** D-125

**Status:** Local and hosted verification passed; owner review pending

**Implementation:** `d4971f82e4cee6573e2fc534eef3929c8b0a2fab`

## Executive Result

P5.4 adds a useful local dashboard over the accepted structured package audit.
The owner can select any of the five reviewed P5.1 synthetic scenarios, execute
the real evaluator twice, see the stored package state and release hold, review
all eight gates and eleven relationship checks, inspect evidence-linked
findings, and browse the newly staged package inputs and four immutable
outputs.

The explorer is not a new evaluator or client portal. It is a replaceable
presentation adapter. It does not alter a rule, schema, fixture, oracle,
result-state decision, or output. It accepts no package path or upload and
cannot discover old runs.

## What Changed

- `explorer.py` provides the fixed scenario catalog, unique-run service,
  in-memory run registry, registered-file reader, and loopback HTTP server.
- The packaged HTML, CSS, and JavaScript provide the operational dashboard,
  control pipeline, finding details, and input/output evidence browser.
- `run_package_assurance_local_explorer.py` launches the local server and opens
  the browser.
- Focused tests cover real execution, exact output registration, loopback
  binding, host validation, same-origin headers, malformed requests,
  traversal, denied paths, unknown runs, oversized files, and concurrent-run
  rejection.
- The project handoff, impact assessment, improvement register, and controlling
  workbook now recognize the narrow D-125 exception without authorizing a
  broader frontend or service.

## Exact Runtime Boundary

The browser can submit only a reviewed `scenario_id`. It cannot submit a
filesystem path.

For each selected case, the server:

1. creates one new `EXP-*` evidence root;
2. calls the accepted development benchmark runner for that scenario;
3. requires two exact repetitions and the reviewed oracle match;
4. registers only that scenario's staged producer-visible package;
5. registers exactly `package_result.json`, `issue_register.csv`,
   `issue_register.md`, and `release_readiness.md`; and
6. serves registered UTF-8 text only after scope, path, extension, size, and
   containment checks.

The server binds to `127.0.0.1`, rejects a non-loopback bind, validates the
request host, emits no cross-origin permission, and applies a restrictive
content security policy.

## Browser Review

Live browser inspection exercised:

- the initial clean operational view;
- a clean package with `automatic_pass`, no hold, 8/8 gates, 11/11 checks,
  zero findings, and exact 2/2 repeatability;
- a drawing-revision fault with `automatic_fail`, a release hold, 8/8 gates,
  10/11 checks, and one exact `DRAWING_REVISION_MISMATCH` finding;
- the immutable release-readiness evidence viewer;
- the 390 by 844 responsive breakpoint; and
- browser diagnostics with zero warning or error entries.

At the mobile breakpoint, measured page and section widths remained inside the
viewport with no horizontal overflow. This is internal usability evidence, not
a general accessibility-conformance claim.

## Acceptance Review

| Criterion | Result |
|---|---|
| Loopback-only server | Pass |
| Exact five-scenario catalog | Pass |
| Unique non-overwriting evidence | Pass |
| Newly staged producer-visible inputs only | Pass |
| No hidden, held-out, protected, or old-run browsing | Pass |
| Exactly four immutable outputs | Pass |
| Stored state, hold, controls, findings, evidence, and version shown | Pass |
| Traversal, unknown, malformed, oversized, and concurrent requests fail closed | Pass |
| Focused implementation tests | Pass |
| Desktop and mobile live review | Pass |
| Protected-safe full regression | Pass |
| Frozen baseline and demonstrations | Pass |
| Hosted Linux CI | Pass |
| Owner acceptance | Pending |

## Verification

- Explorer focused tests: 6/6 passed.
- Integrated explorer, terminal-demo, and development-benchmark tests: 15/15
  passed.
- Protected-safe full regression: 374 passed, one expected Windows skip, and
  87.36 percent coverage under `runs/t54f023342`.
- Repository validation: 5/5 cases passed.
- Ruff: passed.
- Normal AI governance: passed; release remains held only by `AIR-003` with
  D-124 pending.
- Strict release governance: expected nonzero exit 1 because the release hold
  remains.
- Publication sentinel: passed with four outputs at the 193-character runs
  path.
- Frozen v0.2.0 baseline: 9/9 under `runs/b54e022939`.
- Frozen portfolio demonstration: 2/2 under `runs/d54e022946`.
- P5.1 terminal demonstration: 5/5 cases, 10 audits, and 40 outputs under
  `runs/p54d022951`.
- PR #77 revision `a98d65e60b62b8c6172fcebc74da8f1e4a2093d9`:
  both hosted Linux `Validate and test` jobs passed in Actions runs
  `30141190994` and `30141216565`.

The first full replay is preserved at `runs/t54f022551`. It failed two new
explorer tests because their pytest path repeated the long test name and
exceeded the known Windows publication-path budget. The product worked at its
normal default path. The tests were moved to short unique roots directly under
`runs/`, and the unchanged product passed.

The later `runs/t54f023218` replay preserves one test-only assumption failure:
pytest's controlled temporary root was already inside repository `runs/`, so it
could not prove rejection of an outside path. The test now uses a fixed
non-created path outside the repository, and the final replay passed. No
evaluator rule, fixture, oracle, or acceptance criterion changed in either
correction.

## Limits That Remain

- Only the five accepted synthetic scenarios are available.
- The explorer is local and single-process. It has no authentication,
  multi-user isolation, database, retention manager, or production threat
  model.
- It does not accept a real package, client data, PDF, CAD, images, or native
  engineering files for semantic review.
- It does not add qualified-human real-world evidence or remove `AIR-003`.
- D-124 remains blocked, P4.3 remains held, and public deployment requires a
  separate decision.

## Review Decision

Hosted CI evidence is recorded. The owner may now review proposed D-126:

> Accept P5.4 as an internal loopback-only synthetic demonstration and preserve
> its fixed-scenario, registered-file, immutable-result, and human-authority
> boundaries as prerequisites for any later public demonstration.

D-126 would not authorize public hosting, client contact, artifact intake,
real-world execution, engineering sign-off, P4.3, or release.

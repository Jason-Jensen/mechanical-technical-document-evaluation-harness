# P4.2 D-120 New External Family Result Review

**Version:** 0.3.0

**Date:** 2026-07-24

**Status:** D-120 complete; D-121 accepted

**Authority:** D-120 accepted by the project owner on 2026-07-24

**Branch:** `codex/p4.2-new-external-family-official-execution`

**Integrated predecessor:** PR #72 at exact `main` `22ed0a5`

**Frozen evaluator:** `17830bd3aecfe6b51f6f8d983a67129757208b1c`

## Executive Result

D-120 completed exactly one controlled official batch against the frozen
D-119 family. All eight package attempts completed once, and all eight
published the required four-output audit package. The raw evidence was frozen,
independently verified without oracle access, and compared once in a separate
protected context.

The comparison passed every exact metric:

- 8/8 package states matched;
- 8/8 finding sets matched;
- all seven expected findings were detected;
- no expected finding was missed;
- no unexpected finding was produced;
- the clean package had no false positive; and
- all seven protected targets executed and remained reachable without an
  unintended shared blocker.

This is the first unconfounded official relationship-performance result in the
pilot. It demonstrates that the D-118 benchmark-authoring correction worked on
this exact frozen synthetic family. It does not prove broad real-world
generalization, engineering correctness, or release readiness.

## Controlled Execution

- Official batch count: 1
- Write-once authorizations consumed: 1
- Planned and completed attempts: 8/8
- Complete four-output publications: 8/8
- Published outputs: 32
- Retry, resume, repair, overwrite, or second authorization use: none
- Publication, schema, or tool failures: none
- Protected comparison inside the execution context: none
- Frozen evaluator or family mutation: none

The oracle-blind actual results were one `automatic_pass`, seven
`automatic_fail`, one package with zero findings, and seven packages with one
finding each. Seven distinct accepted finding codes occurred exactly once.

## Raw-Evidence Freeze and Verification

The frozen raw set contains 82 files with aggregate SHA-256
`fa3be63d141c922fd446fef940872a6417375c4e8c2d9e44ccf48030f381f451`.

A fresh verifier independent of execution and protected comparison passed:

- 12/12 control groups;
- 1,715 atomic checks;
- 8/8 attempts and publication sets;
- 32/32 schema-valid outputs;
- exact raw aggregate reproduction;
- exact static and family pre/post identity;
- zero protected-path access;
- zero oracle values loaded;
- zero semantic attempts; and
- no review-time mutation.

The accepted verifier handoff is SHA-256
`7237272120235fa1bab24b9d239544fe73ac2e5f992389e35a5fa5bd503e5c2d`.

The verifier relied on the complete frozen commitment chain for historical
zero-run and no-retry facts and did not rehash the executable under its
repository read boundary. Those limits do not change the reproduced raw set
or authorize a semantic rerun.

## Protected Comparison

Comparison `CMP-D120-7DF5B18C44C4EE58` bound the protected expectations to the
exact raw aggregate and accepted independent verification.

It reported:

- completed, comparable, and not evaluable: 8, 8, and 0;
- exact state, finding-set, and combined matches: 8/8 each;
- expected finding true positives: 7/7;
- false negatives: 0;
- unexpected findings: 0;
- clean-package false positives: 0/1;
- protected targets executed and reachable: 7/7;
- unintended shared blockers: 0; and
- publication, schema, and tool failures: 0.

Raw, protected, producer, static-source, and complete-family pre/post
identities all remained equal. The redacted comparison handoff is SHA-256
`79941cdffcd67637be20d02e392c99b7f8c0ef33c2fde83bfe027d1e48cba50e`.
No scenario mapping, protected target, expected value, nonce, package, or raw
result enters Git.

## Corrective Action

The D-117 family failed because the authoring freeze accepted a shared public
authority-scope defect. D-118 added public package-contract validation and
separate protected target-reachability verification. D-119 proved those
controls during authoring, and D-120 now proves their downstream effectiveness
on a new family: every intended target was reached and detected with no shared
authoring blocker.

The evidence supports closing `NC-002`. D-121 provides the required explicit
owner acceptance and moves `AIR-008` and `AIR-011` from release holds to
controlled monitoring while retaining all custody, redaction, gate, and claim
controls.

`AIR-003` should remain a release hold. This family is synthetic and the batch
is Windows-local. A qualified human review and bounded real-world artifact
pilot are still needed before broader client or generalization claims.

## Claims Boundary

The project may claim one exact frozen synthetic family achieved complete
publication, independent raw verification, 8/8 exact state and finding
agreement, 7/7 expected-finding detection, zero false negatives, and zero
clean-package false positives.

The project may not claim broad accuracy, real-world generalization,
engineering correctness, code compliance, release readiness, autonomous
release, independent external assurance, legal compliance, guaranteed AI
safety, ISO/IEC 42001 conformity, or certification.

## Repository Verification

The closeout revision passed:

- authoring-control and AI-governance tests: 36/36;
- protected-safe full regression: 354 passed and one expected Windows skip at
  88.02% coverage;
- repository validation: 5/5;
- Ruff;
- normal AI-governance validation;
- strict release-ready validation with the expected hold and exit 2;
- four-output development publication sentinel;
- development benchmark: 22/22;
- frozen v0.2.0 baseline: 9/9 with generated evidence under `runs/`; and
- portfolio demo: 2/2.

The controlling `gantt.xlsx` was reopened after export, returned zero formula
error matches, and passed a full 18-sheet contact review plus corrected
closeout focus views. Its SHA-256 is
`d485f40ab10a3a79586786ceac6feb8a085b855f93f0c2df18a9777b8de621e7`.

After D-121 acceptance, the focused governance and authoring set passed 36/36
at `runs/t121b`; the protected-safe full suite passed 354 with one expected
Windows skip at `runs/f121a`; repository validation passed 5/5; Ruff passed;
the frozen baseline passed 9/9 using `runs/b121a` and `runs/v121a`; and the
portfolio demo passed 2/2 at `runs/d121a`.

One final governance-only replay rejected a schema-invalid objective status
before acceptance and failed 22 tests at `runs/t120g`. During the pending-review
state, the objective retained the existing `not_met_release_hold` contract; the
unchanged governance suite then passed 22/22 at `runs/t120h`. Both records are
preserved. The final combined authoring-and-governance set passed 36/36 at
`runs/t120i`.

A fresh public closeout review found four stale gate, containment,
improvement-register, and historical-tense records. All four were corrected,
and the affected combined focused set passed 36/36 at `runs/t120j`. The
reviewer accessed no protected content; the workbook was separately reopened,
formula-scanned, and visually reviewed by the primary closeout.

Both hosted Linux validation jobs pass on PR #73. The D-120 exact-oracle batch
itself is Windows-local and cannot be replayed in CI without violating the
consumed one-shot and custody controls.

## Accepted Transition

D-121 accepts this bounded result, closes `NC-002`, moves `AIR-008` and
`AIR-011` to controlled monitoring, and preserves `AIR-003` as the sole
release hold. P4.2 is complete and P5.1 terminal-first demonstration work is
authorized.

P4.3, qualified-human or real-world execution, release, multimodal work, and
broader performance claims remain held.

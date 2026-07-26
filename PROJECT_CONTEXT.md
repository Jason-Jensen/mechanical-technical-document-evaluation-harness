# Project Context

**Updated:** 2026-07-26
**Repository:** `C:\Projects\mechanical-technical-document-evaluation-harness`
**Current branch:** `codex/p6.0-multimodal-product-discovery`

## Executive Summary

The repository contains two deliberately different assets:

- **v0.2.0 Mechanical Technical Document Evaluation Harness:** a frozen, verified evaluation kernel;
- **v0.3.0 Package Assurance Pilot:** the active effort to prove one complete structured Mechanical Package Consistency Audit.

The project is not building a generic AI platform or SaaS product. Its near-term goal is to prove that a bounded, deterministic-first workflow can identify package inconsistencies, preserve evidence, route uncertainty correctly, and support qualified human release review.

## Frozen Baseline

v0.2.0 is frozen at accepted commit `45336a2` and the annotated `v0.2.0` tag.

Accepted evidence:

- five reviewed mechanical cases;
- 121 passing tests;
- 9/9 harness-verification baseline;
- 2/2 deterministic portfolio demo;
- immutable result records, CI, release documentation, and clean-clone acceptance.

Do not rewrite this kernel or alter its protected evidence without an approved interface-conflict decision.

## Active Work

- **Release:** v0.3.0 Package Assurance Pilot
- **Active WBS:** P6.0 manufacturer multimodal product discovery
- **Status:** D-126 accepts P5.4 and PR #77 is integrated at exact `main` `966b2b7`. D-127 selects a manufacturer reviewing a BOM plus mechanical drawing and authorizes definition work. P6.0 is review-ready under proposed D-128; no multimodal implementation is authorized. D-124 is blocked, the provider remains `not_ready`, and `AIR-003` remains the sole release hold
- **Implementation state:** Eight ordered gates and eleven ordered relationship checks feed the canonical result and report views through one bounded `audit-package` command. P2.3 is complete for that exact scope; quantity, part/material, BOM-item/drawing, equipment/specification, datasheet-revision, and controlled technical-value reconciliation are excluded from v0.3.0 claims

The highest-level internal project controls are
`docs/governance/ai_management_system_policy_v0.3.0.md` and
`governance/ai_management_system.json`. The system covers current generative-AI
project assistance, the deterministic evaluator as an AI-adjacent control, and
blocked future model capabilities. It defines thirteen risks, twenty controls,
eight gates, six objectives, two closed corrective-action records, and qualified-human release
authority. CI validates its schema, relationships, evidence, risk arithmetic,
minimum controls, and exact release state. It does not establish ISO/IEC 42001
conformity, certification, legal compliance, or guaranteed AI safety.

P0.1 is accepted. Its reviewed workflow contract and authority-map example freeze the package boundary, identifiers, authority rules, result states, evidence contract, human-review boundary, and exclusions.

P0.2 is accepted. It freezes the development/held-out split, minimum scenario matrix, exact oracle matching, state and CLI routing, reproducibility, contamination handling, false-positive/false-negative review, bounded claims, and release stop conditions.

P1.1 is accepted and locally integrated at commit `42ad037`. It validates package metadata, mandatory source declarations, canonical manifest identifiers, document revisions, relationship declarations, authority-map references, and controlled paths. It resolves source and file declarations without parsing source records or assigning package result states; those behaviors remain in later gated work.

P1.2 is accepted at commit `f26ed27`. It provides `SCN-DEV-PUMP-SKID-CLEAN-001`, a clean, fully synthetic pump-skid package with all seven mandatory sources, nine controlled file references, 20 reviewed semantic relationships, exact hidden evidence locators, expected clean results, and a package-tree content hash. Its source layouts are fixture examples rather than accepted general schemas.

P1.3 is accepted at commit `4b7516e`. It provides a materially distinct synthetic held-out family with exact protected findings, evidence locators, check IDs, package states, per-scenario hashes, material-distinction evidence, contamination controls, and freeze-set hash `428f8c31f35e5c4f20a345621b937628c686576617bb5348db60db4d90e25884`. Its recorded `frozen_pre_tuning` status is active. It is self-authored pre-tuning, not independently blind. During P2.1, tracked held-out path names were inadvertently enumerated and the full suite exercised opaque integrity checks; protected source and oracle values were not surfaced to or inspected by the implementation agent or used to tune evaluator behavior. The first semantic held-out evaluation remains gated.

P2.1 implementation is committed at `e1ada72`. It adds fail-closed structured-source adapters, deterministic evidence models, eight ordered package gates, stable findings, and explicit prerequisite skips without selecting a package-level result state. Focused verification passed 60 tests with one expected Windows symlink skip; the full suite passed 187 tests with the same skip. An approved EOL-only repair adds byte-preserving Git attributes so raw benchmark inventories remain reproducible on Windows; no fixture JSON value, oracle, expected state, or accepted hash changed.

The accepted stabilization block closes cross-platform evidence-path and JSON fixture-profile version gaps, adds ten regression cases, installs Ruff and an 80% coverage floor in CI, ignores temporary Excel lock files, and records reusable lessons in `docs/quality/improvement_register.md`. Verification passes 26 focused tests, 197 full-suite tests with one expected Windows symlink skip, five-case repository validation, Ruff, and 84.33% coverage. No P2.2 relationship, package-state routing, report, CLI, semantic held-out execution, or deferred capability was added.

The accepted P2.2 definition freezes one drawing-register-to-metadata revision comparison under `AUTH-DWG-001`. It defines exact joining, pass/fail behavior, a high-severity release-hold finding, both field-level evidence locators, deterministic identity, a separate `relationships.py` boundary, downstream P2.4/P3 handoff, acceptance tests, and explicit exclusions. It does not authorize any other relationship rule, package-state routing, report, CLI, or protected-asset change.

The implemented slice keeps P2.1 gates unchanged, consumes their completed evaluation, and emits no package-level state. The clean development package passes; a temporary metadata mutation from revision `C` to `A` produces exactly one stable `DRAWING_REVISION_MISMATCH` finding with both frozen locators. Repeated runs and reordered records preserve semantic finding identity and order. Verification passes 30 focused tests, 201 full-suite tests with one expected skip, repository validation 5/5, Ruff, and 84.64% coverage.

The user accepted the implementation by merging PR #29 into the accepted definition branch on 2026-07-17. PR #28 then integrated the complete definition-and-implementation chain to `main` at `5866212`. Verification on that exact merged tree passes 30 focused tests, 201 full-suite tests with one expected skip, repository validation 5/5, Ruff, and 84.64% coverage.

The accepted second slice checks only whether every authoritative drawing-register entry has a drawing-metadata counterpart. It deliberately excludes the reverse orphan-record direction because a metadata record with no register authority routes to `missing_authoritative_information`, not the same `automatic_fail`, and needs separate absence evidence. The user accepted the definition and implementation on 2026-07-17. PR #31 integrated the complete slice to `main` at `36338c0`. Verification on that exact merged tree passes 35 focused tests, 206 full-suite tests with one expected skip, repository validation 5/5, Ruff, and 84.93% coverage.

The accepted third direction is `drawing_metadata_register_authority` v0.3.0. PR #32 integrated its definition to `main` at `6d1f2f2`; implementation commit `8eb431d` appends the third check without changing the first two. PR #33 integrated the accepted implementation and acceptance evidence to `main` at `8d7f314`. Exact merged-tree verification passes 40 focused tests, 211 full-suite tests with one expected skip, repository validation 5/5, Ruff, and 85.37% coverage. No accepted fixture, golden, held-out asset, schema, authority map, or historical evidence changed.

The accepted fourth slice is `drawing_register_metadata_file_reference` v0.3.0 under `AUTH-DWG-002`. A temporary development-package copy proves the gap: metadata drawing `DWG-PSK-1001` can point to the valid `FILE-DWG-002` reference while all eight P2.1 gates and the first three P2.2 checks pass. PR #34 integrated the definition and acceptance record at exact `main` commit `12c45dd`. Implementation commit `74970c3` appends the fourth check, requires the exact accepted authority rule, and produces the frozen high-severity `automatic_fail` release hold with both compared field locators and both resolved manifest file-reference locators. PR #35 integrated the accepted implementation and evidence at exact `main` commit `e5db29e`. Exact merged-tree verification passes 19 relationship tests, 45 focused tests, 216 full-suite tests with one expected skip, repository validation 5/5, Ruff, and 85.47% coverage. Accepted fixtures, schemas, authority maps, goldens, held-out assets, and historical evidence remain unchanged. Full document-to-file reciprocity and shared undeclared source references remain explicit gaps.

The accepted first-usable-audit definition closes the planning gap identified
by `IMP-012`. It freezes five implementation blocks: P2.2 manifest reciprocity,
P2.4 result core, P3.1/P3.2 report views, P3.3 CLI integration, then broad P2.3
expansion before P4. The current authorization is limited to the first block.
The fifth check reuses `AUTH-DWG-002`, evaluates one authoritative drawing at a
time, and produces one evidence-rich automatic-fail release hold per drawing
whose manifest inventory, controlled file, or required document-to-file mapping
is not reciprocal.

Implementation commit `4f06352` appends that fifth check without changing the
eight P2.1 gates or the first four relationship checks. Temporary development
copies prove the clean case, missing required mapping, wrong-but-valid target,
conflicting required mapping, shared undeclared reference, two-finding order,
repeatability, exact authority prerequisite, and portable evidence. Verification
passes 25 relationship tests, 51 focused package tests, 222 full-suite tests
with one expected Windows symlink skip, repository validation 5/5, Ruff, and
85.64% coverage. No accepted fixture, schema, authority map, golden, held-out
asset, historical evidence, or v0.2 behavior changed. The user accepted and
authorized integration on 2026-07-19. PR #36 merged the definition at
`5b32b6d`; PR #37 merged the implementation at exact `main` `5571d2a`.
Verification on that merged tree passes 25 relationship tests, 51 focused
package tests, 222 full-suite tests with one expected Windows symlink skip,
repository validation 5/5, Ruff, and 85.64% coverage. P2.2 is closed for the
accepted vertical slice.

P2.4 implementation commit `cbcfc2b` adds the bounded package-result core on
`codex/p2.4-result-core` from accepted predecessor `1e7da37`. It requires the
exact ordered eight-gate/five-check result set and fails closed on missing,
duplicate, out-of-order, or unexplained skipped results. It converts gate and
relationship findings into one canonical report-ready finding set, applies the
accepted six-state precedence without scoring, fingerprints only declared
package inputs, validates `package_result.json` against a separate v0.3.0
schema, and writes new run directories without overwrite. The frozen v0.2
result schema and persistence path are unchanged. Verification passes 15
focused result tests, 237 full-suite tests with one expected Windows symlink
skip, repository validation 5/5, Ruff, and 86.10% coverage. P2.4 acceptance
and integration evidence is recorded below. Reports, CLI, P2.3 expansion, and
deferred capabilities were not part of the implementation.

The user accepted P2.4 on 2026-07-19. PR #39 merged the implementation and
review evidence at exact `main` commit `cd9b52e`. Verification on that merged
tree passes 15 focused result tests, 237 full-suite tests with one expected
Windows symlink skip, repository validation 5/5, Ruff, and 86.10% coverage.
P2.4 is closed. P3.1 is authorized next only for deterministic CSV and Markdown
issue-register views of the immutable canonical result; P3.2 release summary,
P3.3 CLI, P2.3 expansion, semantic held-out execution, and deferred
capabilities remain blocked.

P3.1 implementation commit `2f93335` adds a package-assurance-specific issue
register renderer on `codex/p3.1-issue-register` from accepted predecessor
`b9de4e6`. It reads strict JSON, rejects duplicate keys and non-JSON numeric
constants, validates the immutable result against `package_result.schema.json`,
and emits deterministic CSV and Markdown strings from the stored canonical
finding order. Structured identifiers, expected/actual values, and evidence
remain JSON in the CSV; the Markdown preserves the same facts and the accepted
human-review limitation. It does not rerun gates, checks, authority selection,
state routing, or holds, and it does not write reports or add CLI behavior.
Verification passes 11 renderer tests, 26 focused result/report tests, 248
full-suite tests with one expected Windows symlink skip, repository validation
5/5, Ruff, and 86.49% coverage. A real drawing-revision conflict report was
inspected and contains package-relative evidence without approval language.
That review evidence was the basis for the acceptance and integration recorded
below.

The user accepted P3.1 and authorized its merge on 2026-07-19. The exact
reviewed branch was fast-forwarded to `main` at `8f66b12`. Verification on that
exact merged tree passes 26 focused package-result/report tests, 248 full-suite
tests with one expected Windows symlink skip, repository validation 5/5, Ruff,
and 86.49% coverage. P3.1 is closed. P3.2 is authorized next only for one
concise, non-approving Markdown release-readiness view of the immutable result;
report publishing, P3.3 CLI, broad P2.3, semantic held-out execution, and
deferred capabilities remain blocked.

P3.2 implementation commit `7536bea` adds one in-memory Markdown
release-readiness renderer on `codex/p3.2-release-readiness-summary` from
accepted predecessor `3466398`. It shares P3.1's strict JSON and schema-valid
result loading, then reports only stored package/run identity, state, release
hold, blocking states, gate/check status counts, finding counts by state,
output names, the exact engineering-review limitation, and the required
qualified-human decision. It does not rerun evaluator logic, publish reports,
or add CLI behavior. Verification passes 36 focused package-result/report
tests, 258 full-suite tests with one expected Windows symlink skip, repository
validation 5/5, Ruff, and 86.75% coverage. An inspected drawing-revision fault
summary matches the immutable result and contains no absolute machine path or
approval claim. That review evidence was the basis for the acceptance and
integration recorded below.

The user accepted P3.2 and authorized continuation on 2026-07-19. The exact
reviewed branch was fast-forwarded to `main` at `4b848b9`. Verification on that
exact merged tree passes 36 focused package-result/report tests, 258 full-suite
tests with one expected Windows symlink skip, repository validation 5/5, Ruff,
and 86.75% coverage. P3.2 is closed. P3.3 is authorized next only for atomic
publication of the accepted result/report artifacts and the bounded
`audit-package` CLI with accepted exits. Broad P2.3, semantic held-out
execution, protected changes, and deferred capabilities remain blocked.

P3.3 implementation commit `b5f0fcd` adds a package-assurance workflow and
atomic multi-file publication boundary on `codex/p3.3-audit-package-cli` from
accepted predecessor `main` `441e521`. The command validates usage, runs the
accepted eight gates and five checks, builds the canonical result, and
publishes `package_result.json`, `issue_register.csv`, `issue_register.md`,
and `release_readiness.md` together. The v0.3 package-result schema keeps the
accepted one-file variant and adds one exact four-output variant; the frozen
v0.2 result schema and CLI behavior are unchanged. Verification passes 49
focused result/report/CLI tests, 271 full-suite tests with one expected Windows
symlink skip, repository validation 5/5, Ruff, and 86.76% coverage. Inspected
clean evidence has 8 passed gates, 5 passed checks, zero findings, and exit 0.
The inspected removed-mapping fault has 8 passed gates, 4 passed and 1 failed
check, exactly one `DRAWING_DOCUMENT_FILE_RECIPROCITY_FAILED` issue, release
hold true, and exit 1. Both runs contain exactly four outputs and no absolute
local paths. This was the evidence presented for the acceptance recorded below.

The user explicitly accepted P3.3 on 2026-07-20. PR #40 merged the reviewed
implementation and evidence at exact `main` commit `e4080fd`. Verification on
that exact merged tree passes 49 focused package-result/report/CLI tests, 271
full-suite tests with one expected Windows symlink skip, repository validation
5/5, Ruff, and 86.76% coverage. P3.3 is closed. P2.3 definition is authorized
next; evaluator implementation and semantic held-out execution remain blocked
until the definition is reviewed and accepted.

The P2.3 definition separates six checks supported by the accepted sources and
authority rules from six claims that are not currently supportable. The
supported sequence covers BOM item/equipment manifest reciprocity, BOM
equipment presence in drawing metadata, datasheet authority presence,
equipment/datasheet agreement, equipment/datasheet manifest reciprocity, and
specification revision history. Quantity reconciliation, part/material
agreement, BOM item/drawing agreement, equipment/specification association,
datasheet revision history, and controlled technical-value compliance remain
authority/source gaps. The user accepted this definition on 2026-07-20, and
PR #41 merged it at exact `main` commit `a855d99`. This distinction prevents a
parsed single-source value from being misreported as a reconciled
cross-document value.

Six temporary development-package definition probes confirmed the ownership
boundary: each proposed isolated fault passed all eight P2.1 gates and all five
accepted drawing checks with zero findings. The new checks therefore close
real gaps rather than duplicating current behavior. Only ignored scratch copies
were mutated.

Check 6 implementation `c1dcc4a` appends
`bom_item_equipment_manifest_reciprocity` without changing the eight gates or
five accepted drawing checks. It evaluates release-required BOM rows and
required manifest declarations in stable item order, requires every
behavior-critical field of exact `AUTH-BOM-002`, emits one high-severity
automatic-fail release hold per affected item, and remains independent of an
unrelated drawing-authority rule. Missing, extra, wrong, and multiple
declarations are covered without changing accepted fixtures or schemas.

Verification passes 31 relationship tests, 75 focused relationship/result/
report/CLI tests, 278 full-suite tests with one expected Windows symlink skip,
repository validation 5/5, Ruff, and 87.02% coverage. Inspected clean evidence
has 8/8 gates, 6/6 checks, no findings, state `automatic_pass`, hold false, and
exit 0. The isolated valid-but-wrong target has 8/8 gates, 5/6 checks, exactly
one `BOM_ITEM_EQUIPMENT_RECIPROCITY_FAILED` under `AUTH-BOM-002`, state
`automatic_fail`, hold true, and exit 1. Both runs contain exactly four outputs
and no absolute local path. The user accepted check 6. PR #42 merged it, and
PR #43 integrated its closeout at exact `main` `b36441f`.

Check 7, `bom_equipment_drawing_presence`, was accepted and integrated through
PR #45 at exact `main` `273c36a`. It verifies that every release-required BOM
equipment scope appears in drawing metadata under exact `AUTH-BOM-002` without
claiming that the BOM drawing number is authoritative. The clean development
package passes 7/7 checks; the isolated missing-tag fault produces one release
hold. Full verification remains 283 passed with one expected Windows skip.

The authorized structured-package trial, public-source selection, dual intake,
and fit-gap assessment were integrated through PRs #46-#48. D-097 accepted the
bounded NASA/JPL and OpenFlexure mappings plus the shared transformation log,
and PR #49 merged them at exact `main` `53e19ad`.

Both approved public packages are now prepared in separate Git-ignored roots.
Independent verification passed all pinned-source hashes, byte-preserved source
copies, manifest boundaries, structured-source loading, all fields across 91
BOM rows, 91 required manifest relationships, complete log coverage, explicit missing
authority, package-tree hashes, and audit-output absence. NASA/JPL contains 58
BOM rows and 126 copied source artifacts; OpenFlexure contains 33 BOM rows and
51 copied artifacts. Both are expected to route to
`missing_authoritative_information`. The tracked review is
`docs/package_assurance/dual_public_package_preparation_review_2026-07-20.md`.

D-098 was accepted and PR #50 merged the preparation review at exact `main`
`7009fe2`. The first controlled NASA/JPL audit reverified the accepted package
tree, then returned internal exit `70` before atomic publication. The identifier
gate treated each intentionally blank BOM drawing, datasheet, and specification
reference as a malformed required identifier and copied the blank value into
canonical `affected_identifiers`; the strict package-result schema rejected the
malformed findings. No output was published and no package changed. The
OpenFlexure audit was not executed; a read-only diagnostic confirmed the same
defect would produce 99 blank-identifier findings. `IMP-017` and
`docs/package_assurance/dual_public_package_audit_failure_review_2026-07-20.md`
record the root cause and proposed narrow stabilization.

D-099 was accepted and PR #51 merged the failure review at exact `main`
`624acce`. The stabilization changes only identifier-gate presence semantics and
invalid-finding representation. Six new tests prove exact optional blanks,
strict malformed nonblank handling, valid parent-row affected identifiers, and
full CLI publication for both missing-authority and automatic-fail outcomes.
The focused set passes 47 tests; the full suite passes 289 with one expected
Windows skip at 87.57% coverage; validation is 5/5; Ruff, baseline 9/9, and demo
2/2 pass. Both public package trees and all 1,764 accepted mapping-log rows
remain exact. The tracked review is
`docs/package_assurance/identifier_result_contract_stabilization_review_2026-07-20.md`.

D-100 was accepted and PR #52 merged the stabilization at exact `main`
`0611d916`. One and only one unchanged NASA/JPL audit was then executed. Run
`RUN-20260721T001431760486Z-4f1b9817` returned the predeclared
`missing_authoritative_information` state, release hold `true`, CLI exit `3`,
and exactly four outputs. The canonical result passed its strict schema; the
CSV and Markdown issue registers and release-readiness summary reproduced
exactly from it. Four gates passed, the authority gate failed with the one
expected `AUTHORITY_REQUIRED_RULE_MISSING` finding, three dependent gates were
skipped, and all seven relationship checks were skipped against that authority
prerequisite. No malformed-identifier finding or absolute local output path was
present. Pre- and post-run hashes confirm both accepted package trees and logs
remain unchanged, and OpenFlexure was not executed. The tracked review is
`docs/package_assurance/nasa_jpl_public_audit_confirmation_review_2026-07-20.md`.

D-101 was accepted and PR #53 merged that confirmation at exact `main`
`65c9699b`. One and only one unchanged OpenFlexure audit was then executed. Run
`RUN-20260721T004222043918Z-254a2eca` returned the same predeclared
`missing_authoritative_information` state, release hold `true`, CLI exit `3`,
and exactly four outputs. The canonical result passed its strict schema; both
issue-register views and the readiness summary reproduced exactly from it.
Four gates passed, the authority gate failed with one expected
`AUTHORITY_REQUIRED_RULE_MISSING` finding, three gates skipped, and all seven
relationship checks skipped against the authority prerequisite. Both public
package trees and all 1,764 accepted log rows remain exact after one authorized
audit each. `I-004` is closed, `IMP-017` is retained, `IMP-016` remains open,
and `IMP-018` records the package-scoped finding-ID requirement for future
multi-package reporting. The tracked review is
`docs/package_assurance/openflexure_public_audit_confirmation_review_2026-07-20.md`.

D-102 was accepted and PR #54 merged the OpenFlexure confirmation at exact
`main` `b0b32bb`. Check 8, `equipment_datasheet_authority_presence`, is now the
eighth ordered relationship check. It requires exactly one release-required
datasheet metadata record for each release-required BOM equipment tag under the
exact `AUTH-SPEC-001` rule. Zero or competing records produce a high-severity
`missing_authoritative_information` hold with deterministic BOM and datasheet
collection evidence. The clean development package passes 8/8 checks. An
isolated removed datasheet produces one exact finding, exit `3`, and four
schema-valid outputs. Focused verification passes 111 tests; the full suite
passes 295 with one expected Windows skip at 87.71% coverage; validation 5/5,
Ruff, baseline 9/9, and demo 2/2 pass. The tracked review is
`docs/package_assurance/equipment_datasheet_authority_presence_implementation_review_2026-07-20.md`.

D-103 was accepted and PR #55 merged check 8 at exact `main` `fb0113d`.
Check 9, `equipment_datasheet_association`, is now the ninth ordered
relationship check. It compares each release-required BOM `datasheet_id` with
the single authoritative metadata ID for the same normalized equipment tag.
The clean development package passes 9/9 checks. Changing only the pump BOM
reference to existing valid `DS-M-101` produces one
`EQUIPMENT_DATASHEET_MISMATCH`, `automatic_fail`, release hold true, exit `1`,
and four schema-valid outputs. Focused verification passes 88 tests; the full
suite passes 299 with one expected Windows skip at 87.86% coverage; validation
5/5, Ruff, baseline 9/9, and demo 2/2 pass. The first manual fault invocation
preserved a transient Windows final-rename `PermissionError` at exit `70`; an
unchanged retry succeeded. `IMP-019` records the required stabilization. The
tracked review is
`docs/package_assurance/equipment_datasheet_association_implementation_review_2026-07-20.md`.

D-104 was accepted and PR #56 merged check 9 at exact `main` `7146b23`.
The publication-resilience stabilization makes at most five final-rename
attempts with fixed waits of 50, 100, 200, and 400 milliseconds. Only
`PermissionError` qualifies. A collision or other operating-system error does
not retry, and exhaustion preserves the failed publication with CLI exit `70`.
Four injected publication tests and one CLI exhaustion test prove these
boundaries. Twenty consecutive Windows audits passed with nine relationship
checks and four outputs each, with no hidden failed-publication directory. The
full suite passes 304 tests with one expected Windows skip at 88.08% coverage;
validation 5/5, Ruff, baseline 9/9, and demo 2/2 pass. The tracked review is
`docs/package_assurance/publication_resilience_stabilization_review_2026-07-21.md`.

D-105 was accepted and PR #57 merged the publication stabilization at exact
`main` `dbcd242`. Check 10, `equipment_datasheet_manifest_reciprocity`, is now
the tenth ordered relationship check. It compares release-required
authoritative datasheet metadata with release-required manifest declarations
in both directions under exact `AUTH-SPEC-001`, while check 8 retains ownership
of missing or ambiguous authority for required BOM equipment. The clean
development package passes 10/10 checks. Changing only `REL-EQ-DS-001` to the
existing wrong target `DS-M-101` produces one
`EQUIPMENT_DATASHEET_RECIPROCITY_FAILED` finding, `automatic_fail`, release
hold true, exit `1`, and four consistent outputs. Focused verification passes
93 tests; the full suite passes 308 with one expected Windows skip at 88.27%
coverage; validation 5/5, Ruff, baseline 9/9, and demo 2/2 pass. The tracked
review is
`docs/package_assurance/equipment_datasheet_manifest_reciprocity_implementation_review_2026-07-21.md`.

D-106 was accepted and PR #58 merged check 10 at exact `main` `761ac76`.
Check 11, `specification_revision_history`, is now the eleventh ordered
relationship check. It compares every release-required specification-metadata
revision with exactly one current revision-history record joined by normalized
`specification_id` under exact `AUTH-SPEC-003`. The clean development package
passes 11/11 checks. Changing only `SPMETA-001.revision_id` from `A` to valid
value `B` produces one `SPECIFICATION_REVISION_MISMATCH` finding,
`automatic_fail`, release hold true, exit `1`, and four consistent outputs.
Focused verification passes 99 tests; the full suite passes 314 with one
expected Windows skip at 88.48% coverage; validation 5/5, Ruff, baseline 9/9,
and demo 2/2 pass. The tracked review is
`docs/package_assurance/specification_revision_history_implementation_review_2026-07-21.md`.

PR #59 merged accepted check 11 at exact `main` `69c0d1b`. D-108 then froze
P2.3 at eight gates and eleven checks, explicitly deferred six unsupported
cross-source claims, and integrated through PR #60 at exact `main` `b439974`.

P4.1 revision `P4.1-DEV-1` is implemented on
`codex/p4.1-development-benchmark` at implementation commit `4cf9fe8`. It
derives 22 controlled development scenarios from the accepted pump-skid
baseline without staging `expected/` assets. Every scenario runs the real
evaluator and four-output publication twice. The exact-commit acceptance
execution passed 22/22 scenarios, 44/44 complete
publications, all eight mandatory-gate failure cases, all eleven relationship
failure cases, repeated-run equality, and exact normalized publication hashes.
Generated evidence is preserved under
`runs/p4.1-development-acceptance-4cf9fe8-final/` and remains separate from
versioned benchmark definitions. No protected held-out semantics were
executed. Focused benchmark tests pass 5; the full suite passes 319 with one
expected Windows skip at 88.57% coverage; repository validation 5/5, Ruff,
frozen baseline 9/9, portfolio demo 2/2, and both hosted Linux CI jobs pass.
The first hosted run exposed one Windows/Linux separator difference in a
portable manifest-error message. Commit `4cf9fe8` canonicalizes the path,
updates only the affected reviewed oracle, and closes the red-to-green loop.

D-109 was accepted by the project owner on 2026-07-21. The evaluator has
accepted genuine full-package paths to four states;
`engineering_review_required` and `evaluator_uncertainty` remain tested at the
router and exit-contract layer but have no accepted end-to-end semantic
trigger. The bounded release decision discloses and defers those semantic
triggers rather than manufacturing evidence or reopening P2.3 in this release.
P4.1 is accepted and integrated through PR #61. The controlling review is
`docs/package_assurance/p4_1_development_benchmark_definition_and_review_v0.3.0.md`.

PR #61 integrated P4.1 at exact `main`
`5a4d57e534bd5e900abac3c455cd484ef083e972`. During the subsequent P4.2
definition review, the current implementation context enumerated held-out path
names and opened top-level freeze and family-review records before the first
run. No protected or scenario-expected value was surfaced to or inspected by
the implementation context, no semantic audit was run, and no evaluator
behavior changed. Existing hosted CI later ran opaque fixture-integrity tests
that load protected JSON internally without printing its values. The exposed
top-level records nevertheless contained expected conditions and states, so
Section 15 of the accepted plan makes the existing family contaminated for
release held-out claims. D-110 was accepted on 2026-07-21. It preserves the
family unchanged and unexecuted and requires a materially distinct replacement
authored in an isolated custodian context. The
controlling record is
`docs/package_assurance/p4_2_held_out_contamination_and_replacement_gate_v0.3.0.md`.

The replacement was authored from isolated public bundle
`P4.2-CUSTODIAN-EA45DCF-V1`. Recovery custodians completed 326 structural and
hash checks after the initial context stopped before its freeze records. A
separate verifier passed 14/14 controls, and an isolated import check proved
210/210 files byte-identical. The complete-family hash is
`e619c81854d9676b5d821a752e3b00e68d0072572cef64509d5cc9132a3e6ff6`.
No semantic run occurred and protected values were not exposed to the
implementation context. The controlling owner package is
`docs/package_assurance/p4_2_replacement_freeze_review_v0.3.0.md`.

PR #64 integrated D-112 at exact `main`
`0264db7d0c904452ffdec83c51f74103185a8e8d`. A materially distinct synthetic
overhead-crane hoist family was then authored entirely outside Git. Its first
freeze failed three independent oracle-contract categories and remains
preserved unchanged and unexecuted. Revision `FR-D112-HOIST-002` corrected only
those protected contract records while preserving producer bytes. It passed
68/68 independent controls with complete-family hash
`141f3d1b84691d9d87852e46754d139e5bd5d77b487b1b75c49964e969089190`.

Instruction-only staging boundaries proved insufficient, so an external
producer-only capsule physically separated the eight opaque packages from the
protected family. Independent static reviews then rejected runner controls for
inventory ordering, external path text, missing read-only attributes, and full
environment forwarding. Every failed runner remained unexecuted. Final runner
revision 6 preserves the accepted evaluator and producer bytes, contains 186
read-only static files, has zero execution artifacts, and passed 53/53 fresh
independent static controls. Its complete pre/post hash is
`54d01f7b9ef98893e9d1b05565829a7ac3d07eb58c8caf274465d944059598fb`.

PR #65 integrated accepted D-113 at exact `main`
`6a74c74a8331f92342008bff8dd376124148eb36`. The oracle-blind preflight then
passed 27/27 controls with 186/186 static files read-only and 181/181 input
identities exact. One runner invocation attempted and consumed all eight opaque
packages. Every evaluator process returned exit `70` before any complete
four-output publication; no result state was available.

The runner froze 40 raw-evidence files at aggregate hash
`5d45bfa31299aeae5fa9bf7ea3084f8f86835713d709d08d0f91a98bb18d3b21`.
A fresh oracle-blind verifier reproduced every static identity, marker order,
failure record, output absence, and raw hash with zero public-summary
mismatches. It classified the shared failure as an internal atomic-publication
tooling failure and found no lower-level root cause in the captured evidence.

A separate custodian accessed the protected oracle only after the raw freeze
and independent verification. All eight protected expectations mapped to a
consumed attempt, but zero outputs were comparable. Accuracy, exact-state and
finding performance, false positives, and false negatives are undefined. Raw,
protected, and complete-family pre/post hashes remained identical. The
benchmark verdict is `not_evaluable_due_to_output_publication_failure`; release
is held, all eight scenarios are consumed, and rerun is prohibited.

The controlling owner package is
`docs/package_assurance/p4_2_external_first_run_result_review_v0.3.0.md`.

PR #68 integrated D-114 at exact `main`
`3a6766f6f1cc563b27c24fa07a9a4a2a7d1206f6`. The short internal publication
names, exact stage diagnostics, fallback marker, and bounded four-output
sentinel close NC-001 without changing evaluator semantics. AIR-003 remains
the independent-benchmark release hold.

D-116 then created `FAM-D116-CIM-20260723-01`, a materially distinct synthetic
carton-indexing conveyor family with eight opaque scenarios under external
producer/protected separation. The implementation context read only public
handoffs. Runner revisions 1 through 3 were rejected and preserved for nested
dependency closure, import-time bytecode mutation, and whole-tree Windows path
budgeting. Final `RUNNER-D116-CIM-20260723-04` passed 8/8 mandatory and 51/51
detailed controls. Its single development sentinel published four schema-valid
automatic-pass outputs at the exact 193-character runs path while preserving
340/340 read-only static files. Opaque semantic executions, held-out
publications, and protected comparisons remain zero. The controlling records
are
`docs/package_assurance/p4_2_external_benchmark_recovery_freeze_review_v0.3.0.md`
and
`docs/package_assurance/p4_2_external_benchmark_execution_gate_v0.3.0.md`.

PR #69 integrated the freeze at exact `main`
`04d919f98f412fd0951cc804ce1a95f2ce078920`. D-117 then consumed one
authorization and invoked runner R4 exactly once. All eight attempts published
complete, schema-valid audit packages. Raw evidence contains 73 read-only files
at aggregate `f9bc8135...790cb5c`; oracle-blind verifier revision 3 passed
14/14 and separate protected comparison completed without mutation.

Every actual package returned `automatic_fail` with
`AUTHORITY_SCOPE_CONFLICT`. The public authoring contract requires each
authority map to apply to its package ID, but all eight maps used the family
ID. The evaluator correctly failed closed and skipped all downstream checks.
Protected comparison therefore found 7/8 state matches but 0/8 exact finding
matches and 0/7 intended target checks executed. The state agreement is
non-diagnostic. The family is consumed and invalid for downstream performance
claims.

The controlling records are
`docs/package_assurance/p4_2_external_benchmark_d117_result_review_v0.3.0.md`
and
`docs/package_assurance/p4_2_benchmark_authoring_corrective_action_gate_v0.3.0.md`.

PR #70 integrated D-117 at exact `main`
`2246d1ae1651b48d2dae2b2278e5120be168b9a1`. The owner then accepted D-118.
The corrective block adds producer-visible validator
`VAL-PKG-AUTHORING-001` and custodian-only verifier
`VER-PKG-TARGET-REACHABILITY-001` without changing the eight gates, eleven
relationship checks, result router, or consumed evidence.

The public validator runs no relationship checks and rejects the exact D-117
package/authority mismatch. The custodian verifier confines schema-valid
results, requires the clean scenario to pass every gate, checks each protected
target for earlier blockers, writes protected detail first, and writes a
redacted public attestation last. Development-only proof
`PROOF-D118-AUTHORING-CONTROLS-001` passes all six controls with zero held-out
semantic executions.

During discovery, one intended exact-file search unexpectedly returned
repository-wide matches and surfaced protected text from a tracked,
already-consumed historical family. No protected file changed, no protected
test ran, no external D-117 custody asset was accessed, and no disclosed value
informed implementation. IMP-040 strengthens the literal-path and approved-
root search boundary. Any future release-eligible family must remain
physically outside Git and implementer access.

PR #71 integrated D-118 at exact `main`
`17830bd3aecfe6b51f6f8d983a67129757208b1c`. The owner then accepted D-119.
One new synthetic family was authored and frozen outside Git under isolated
producer and reviewer custody. The public repository received only opaque
identity, aggregate counts, hashes, commitments, and redacted attestations.

The producer ran eight authoring preflights and reported 8/8 public-contract
passes, one clean scenario clearing every mandatory gate, and 7/7 protected
targets reachable with zero unintended earlier blockers. Three rejected
revisions remain preserved. A fresh reviewer independently replayed all eight
public validations and reproduced the 322-file read-only freeze, class and
inventory hashes, redaction, and exact pre/post identity. Official benchmark
invocations remain zero.

`NC-002` remains contained rather than closed. D-119 proves the authoring
controls on a genuinely new isolated family, but downstream effectiveness
still requires a separately authorized official run, raw freeze, protected
comparison, and owner closure review. The controlling records are
`docs/package_assurance/p4_2_benchmark_authoring_control_procedure_v0.3.0.md`,
`docs/package_assurance/p4_2_benchmark_authoring_corrective_action_review_v0.3.0.md`,
`docs/package_assurance/p4_2_new_external_family_preparation_review_v0.3.0.md`,
`docs/package_assurance/p4_2_new_external_family_preparation_evidence_v0.3.0.json`,
and proposed
`docs/package_assurance/p4_2_new_external_family_execution_gate_v0.3.0.md`.

PR #72 integrated D-119 at exact `main`
`22ed0a5771848b3a3737023dfe101ecee0f83f05`. The owner then accepted D-120.
One write-once authorization was consumed for exactly eight official package
attempts against evaluator commit `17830bd`. All eight attempts completed once
and published the required four outputs. The 82-file raw set is frozen at
aggregate `fa3be63d...f451`.

A fresh oracle-blind verifier passed 12/12 control groups and 1,715 atomic
checks, reproduced all 32 schema-valid outputs and the raw aggregate, accessed
zero protected paths and oracle values, and made no semantic invocation or
evidence mutation. A separate protected comparison then passed 8/8 exact
package states, 8/8 exact finding sets, 7/7 expected-finding detection, zero
false negatives, zero unexpected findings, zero clean-package false positives,
and 7/7 protected-target execution and reachability.

D-120 is the first unconfounded official relationship-performance result in
the pilot. It demonstrates D-118 corrective-control effectiveness on this
exact frozen synthetic family only. D-121 accepts the result, closes `NC-002`,
moves `AIR-008` and `AIR-011` to controlled monitoring, keeps `AIR-003` as the
sole release hold, and authorizes P5.1 terminal-demonstration work before P4.3.

PR #74 integrated P5.1 at exact `main` `c400224`. D-122 then accepted the
development/synthetic demonstration and authorized P5.2 definition. The P5.2
service offer is limited to one small structured package, the accepted eight
gates and eleven checks, four evidence outputs, a client-designated qualified
reviewer, and no engineering sign-off. Its controlled intake checklist blocks
artifact access until professional-practice, rights, confidentiality, privacy,
security, incident, retention, and deletion prerequisites are evidenced.

The internal pricing hypothesis is CAD 1,500 for one package, including
preflight, one original audit, one corrected-package re-audit, four outputs,
and a findings walkthrough. It is reviewed after three pilots and is not a
public quote. Client corrections enter a controlled improvement loop; original
results remain immutable, possible high-severity false negatives stop work,
and product changes require rights-safe synthetic reproduction and regression
proof. D-123 accepts this definition and authorizes provider readiness plus
non-confidential qualification of one possible pilot only. It does not
authorize client contact, artifact transfer, or real-world execution.

P5.3 separates successful technical rehearsal from provider readiness. A
synthetic-only custody dry run proved a private external workspace, active
malware protection and scanning, incoming/execution hash parity, read-only
execution copies, and logical workspace deletion. It did not prove encrypted
transfer, encryption at rest, backup/restore, incident response, or physical
erasure. Professional-practice classification, provider business and insurance
facts, competent agreement review, named control owners, a candidate, and a
client-designated qualified reviewer also remain unresolved. The provider is
therefore `not_ready`, and D-124 is blocked.

P5.4 is a deliberately narrow usability layer over the accepted evaluator.
It runs only the five fixed development and synthetic P5.1 scenarios, creates
new immutable evidence under `runs/`, and lets an internal reviewer inspect the
newly staged producer-visible inputs plus the four outputs. The server binds
only to `127.0.0.1`, accepts no package path or upload, keeps an in-memory run
registry, and fails closed on unregistered or protected paths. It does not
change any evaluator rule, schema, fixture, oracle, state, or release hold.

P6.0 defines the next product direction without implementing it. The initial
manufacturer job is to catch costly inconsistencies between a BOM and
mechanical drawings before purchasing, fabrication, or assembly acts. The
first three proposed checks are revision agreement, BOM-row/drawing-balloon
reciprocity, and quantity agreement. The self-authored Jensen Guarded Drive
Assembly will provide a clean package and controlled faults.

The target experience visually links drawing regions, BOM cells,
relationships, findings, and draft redline sidecars. Package assurance is the
first review lens. Manufacturability, engineering consistency, senior
mechanical design, quality and inspection, and code or standards review are
later separately gated lenses. They do not imply qualified or independent
human review. Source drawings remain immutable, every material observation
requires exact provenance, and models may propose observations but cannot
select authority or release a package.

## Intended Outcome

The pilot audits structured relationships among:

`drawing register <-> drawing metadata <-> BOM/equipment list <-> datasheet/specification metadata <-> revision history <-> controlled file references`

Primary deliverables:

- immutable machine-readable package result;
- evidence-linked issue register;
- release-readiness summary;
- explicit package states and stable CLI exits;
- benchmark and clean-clone evidence;
- bounded service demonstration.

## Operating Decisions

- Use gate and evidence completion, not hours, to control progress. Prospective time tracking is waived; historical values remain archival context.
- Keep the evaluator independent of any producer, model, or agent runtime.
- Prefer deterministic, source-linked checks and fail closed on unsafe normalization or missing authority.
- Preserve failed runs and keep package definitions, expected assets, candidate artifacts, traces, and results separate.
- Use only public, synthetic, self-authored, or explicitly authorized data.
- Treat the first commercial offer as a bounded audit service, not software access.
- Apply the AI management policy above schedule and implementation convenience; use the Gantt to control active work inside that governance boundary.

## Document Authority

Read current project information in this order:

1. `docs/governance/ai_management_system_policy_v0.3.0.md` for binding AI quality, safety, rights, and human-authority rules;
2. `governance/ai_management_system.json` for current systems, risks, controls, objectives, nonconformities, and release state;
3. `gantt.xlsx` for active status, gates, decisions, risks, evidence, and next action;
4. accepted workflow and acceptance contracts for product behavior;
5. `AGENTS.md` for durable repository execution controls;
6. this file for the compact current handoff;
7. architecture, strategy, commercial, and release documents for supporting context.

Files under `docs/archive/` and dated modernization records are historical provenance, not current control.

## Current Authorized Action

PR #77 is integrated at exact `main` `966b2b7`, and D-126 accepts P5.4.
D-127 authorizes P6.0 product, architecture, benchmark, and gate definition.
The current branch may prepare those definitions and the controlling Gantt.
Proposed D-128 requires owner review before P6.1 authors the self-authored
Jensen package. Proposed D-129 requires later review before any model or
multimodal extraction spike. D-124 remains blocked and is not ready for owner
review.

Do not access or import the isolated family, raw evidence, protected targets,
or expected values; repair, rerun, or reuse a consumed family; tune evaluator
behavior; add arbitrary package intake or public hosting; begin P4.3, client
artifact intake, real-world execution, public service delivery, or release; or
implement PDF/CAD/OCR/VLM extraction, authoritative redline editing, DFM,
standards judgment, or make an engineering-correctness or broader performance
claim. Before D-124 can
be offered for acceptance, every provider,
security, professional-practice, insurance, agreement, candidate, rights,
technical-fit, qualified-review, and closeout condition in the P5.3 gate must
pass. A later accepted D-124 is required before any client artifact is
transferred or run.

Reusable lessons, prevention actions, and proof are controlled in
`docs/quality/improvement_register.md`.

## Engineering Boundary

Outputs are flags, evidence, draft reports, and review packages. They are not engineering sign-off, code-compliance opinions, autonomous release decisions, or safety-critical final decisions.

# Execution Handoff

The detailed sequence, status, evidence, and next action are controlled in `gantt.xlsx`. This file is intentionally short so it cannot become a second schedule.

## Accepted Gates

- **P0.1:** Accepted. Workflow contract and authority-map boundary are frozen.
- **P0.2:** Accepted on 2026-07-16. Benchmark and acceptance policy are frozen.
- **P1.1:** Accepted and locally integrated at commit `42ad037`.
- **P1.2:** Accepted at commit `f26ed27`; clean development fixture is the frozen predecessor baseline.
- **P1.3:** Accepted at commit `4b7516e`; the recorded `frozen_pre_tuning` status is active without changing protected content.
- **P2.1:** Stabilization and implementation accepted by the user on 2026-07-17; accepted feature chain pushed on `codex/stabilization-improvement-loop`.
- **P2.2:** Complete for the accepted vertical slice. Five ordered drawing checks are integrated through PRs #35 and #37; the exact accepted main baseline is `5571d2a`.
- **First usable audit definition:** Accepted and integrated through PR #36 at `5b32b6d`.
- **P2.4:** Accepted and integrated through PR #39 at exact `main` commit `cd9b52e`.
- **P3.1:** Accepted and integrated at exact `main` commit `8f66b12`; exact-main verification is green.
- **P3.2:** Accepted and integrated at exact `main` commit `4b848b9`; exact-main verification is green.
- **P3.3:** Accepted and integrated through PR #40 at exact `main` commit `e4080fd`; exact-main verification is green.
- **P2.3:** Complete. D-107 accepted check 11 and PR #59 merged it at exact `main` `69c0d1b`. D-108 explicitly defers the six unsupported authority/source claims and limits v0.3.0 to the eleven proven relationship checks.
- **P4.1:** Accepted and integrated through PR #61 at exact `main` `5a4d57e`. Revision `P4.1-DEV-1` at implementation `4cf9fe8` passes 22/22 development scenarios twice on Windows and hosted Linux CI and freezes the D-109 claim boundary.
- **P4.2:** D-120 completed one accepted eight-attempt official batch with 32/32 outputs. Independent raw verification passed 12/12 control groups and 1,715 checks; protected comparison passed 8/8 exact states and finding sets with 7/7 expected findings, zero false negatives, and zero clean-package false positives. D-121 accepts the exact-family result, closes `NC-002`, and moves `AIR-008` and `AIR-011` to controlled monitoring.
- **P5.1:** Technically complete at implementation commit `8a40f80`. The terminal-first demonstration passed 5/5 fixed cases, 10/10 audits, 40/40 outputs, exact repeated publication, and exact frozen oracles using development and synthetic evidence only.
- **D-122:** Accepted on 2026-07-24. P5.1 is accepted at the development/synthetic boundary, PR #74 is integrated at exact `main` `c400224`, and P5.2 definition is authorized.
- **D-123:** Accepted on 2026-07-24. P5.2 is accepted and integrated through PR #75 at exact `main` `323563c`; provider readiness and non-confidential candidate qualification are authorized without client contact or artifact access.
- **P5.2:** Accepted and integrated. The service offer and hard pilot-entry checklist freeze input caps, deliverables, client/provider responsibilities, professional-practice and data/security prerequisites, qualified-human authority, pricing hypothesis, stop conditions, and a controlled client-correction loop.
- **P5.3:** Provider-readiness assessment complete with mandatory holds. The synthetic custody rehearsal passes private-workspace, antivirus, scan, hash-parity, read-only-copy, and logical-deletion mechanics, but the provider remains `not_ready`. D-124 is defined and blocked.
- **D-125:** Accepted on 2026-07-24. P5.4 may add one loopback-only local presentation adapter over exactly the five accepted P5.1 synthetic scenarios, without arbitrary package intake, client data, public hosting, or evaluator changes.
- **P5.4:** Implementation `d4971f8` is locally verified and review ready. D-126 is proposed but not accepted; hosted Linux CI and owner review remain.
- **G0.1:** D-115 is integrated through PR #67 at exact `main` `540a1f6`. It adopts an internal AI management and quality-control system as the highest-level repository governance. The system is ISO/IEC 42001-aligned at a public-guidance level, NIST-informed, machine validated, and explicitly not a conformity or certification claim.
- **Time tracking:** Waived prospectively; progress is gate- and evidence-based.

## Active Gate

D-115 is the active governance overlay. D-113 and D-117 remain consumed evidence. D-125 authorizes P5.4 local presentation work. D-124 remains blocked and is not ready for owner acceptance. `AIR-003` remains the sole release hold.

- **D-124:** When every provider, security, professional-practice, candidate, rights, technical-fit, qualified-review, and verification condition passes, review whether to authorize one controlled intake and one bounded execution of one named structured package. No condition currently authorizes client contact or artifact access.
- **D-125:** Run and inspect only fixed synthetic scenarios through a loopback-only, read-only explorer. Public deployment and client-package access require separate later decisions.

## Active Work Block

- **WBS:** P5.4 local audit explorer
- **Branch:** `codex/p5.4-local-audit-explorer`
- **Objective:** Give the owner a useful local dashboard for running the accepted five synthetic scenarios and inspecting exact inputs, control outcomes, findings, and immutable outputs.
- **Definition of done:** The loopback server, fixed scenario runner, stored-result dashboard, registered evidence browser, fail-closed file access, focused tests, desktop/mobile review, regression proof, governance update, hosted CI, and owner review are complete. Everything except hosted CI and owner review is now complete.

Next action: publish the verified branch, record hosted Linux CI, then review
one clean and one held scenario and decide proposed D-126. Any public synthetic
demonstration remains a separate later decision. Provider-readiness evidence and a
non-confidential candidate are still required before D-124 can be offered for
acceptance. Client contact, artifact intake, real-world execution, P4.3,
release, and broader claims remain held.

## Delivery Sequence

1. P1: package model plus separate development and held-out fixtures.
2. P2: mandatory gates, relationship checks, authority resolution, and state routing.
3. P3: immutable package result, issue register, release summary, and CLI.
4. P4: fault-injection regression, benchmark execution, clean-clone acceptance, and release evidence.
5. P5: terminal-first demonstration, case study, and bounded service proof.

## Hard Stops

Do not add PDF/CAD extraction, redline editing, agent orchestration, external
APIs, databases, observability, RAG, hosted deployment, reward models, or RL
during v0.3.0. D-125 permits only the bounded local presentation adapter
described above; it does not authorize a broader frontend or service layer.

Do not alter protected goldens, held-out packages, acceptance criteria, or failed-run evidence merely to obtain a pass.

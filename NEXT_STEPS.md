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
- **G0.1:** D-115 is integrated through PR #67 at exact `main` `540a1f6`. It adopts an internal AI management and quality-control system as the highest-level repository governance. The system is ISO/IEC 42001-aligned at a public-guidance level, NIST-informed, machine validated, and explicitly not a conformity or certification claim.
- **Time tracking:** Waived prospectively; progress is gate- and evidence-based.

## Active Gate

D-115 is the active governance overlay. D-113 and D-117 remain consumed evidence. D-120 proves the D-118 corrective controls through one exact-family official batch without changing evaluator semantics. `AIR-003`, `AIR-008`, `AIR-011`, `NC-002`, and proposed D-121 hold release.

- **P4.2:** PR #72 merged D-119 at exact `main` `22ed0a5`. D-120 is accepted, consumed, and complete on `codex/p4.2-new-external-family-official-execution`: one eight-attempt official batch published 32/32 outputs, independent raw verification passed 12/12 control groups and 1,715 checks, and protected comparison passed 8/8 exact states and finding sets with 7/7 expected findings, zero false negatives, and zero clean-package false positives. P4.2 remains at 99% until proposed D-121 controls result acceptance and transition.

## Active Work Block

- **WBS:** P4.2 D-120 official execution and result review
- **Branch:** `codex/p4.2-new-external-family-official-execution`
- **Objective:** Execute the exact frozen family once per package, preserve immutable raw evidence, verify it without oracle access, perform one separate protected comparison, and return a bounded owner decision.
- **Definition of done:** One authorization is consumed; 8/8 attempts publish four outputs; raw evidence is frozen; independent raw verification and protected comparison pass or preserve immutable failure; governance and Gantt records agree; regression checks pass; and D-121 returns for owner review.

Next action: review PR #73 and proposed D-121; both hosted validation jobs pass. The recommendation is to accept the exact-family result, close `NC-002`, move `AIR-008` and `AIR-011` to controlled monitoring, keep `AIR-003` as the release hold, and begin P5.1 terminal-first demonstration work. P4.3, release, and broader claims remain held.

## Delivery Sequence

1. P1: package model plus separate development and held-out fixtures.
2. P2: mandatory gates, relationship checks, authority resolution, and state routing.
3. P3: immutable package result, issue register, release summary, and CLI.
4. P4: fault-injection regression, benchmark execution, clean-clone acceptance, and release evidence.
5. P5: terminal-first demonstration, case study, and bounded service proof.

## Hard Stops

Do not add PDF/CAD extraction, redline editing, agent orchestration, API/database/frontend layers, observability, RAG, hosted deployment, reward models, or RL during v0.3.0.

Do not alter protected goldens, held-out packages, acceptance criteria, or failed-run evidence merely to obtain a pass.

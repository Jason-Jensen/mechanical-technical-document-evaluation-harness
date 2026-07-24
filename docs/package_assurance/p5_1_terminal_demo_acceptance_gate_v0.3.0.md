# P5.1 Terminal Demo Acceptance Gate

**Decision ID:** D-122

**Version:** 0.3.0

**Date:** 2026-07-24

**Status:** Accepted / Implemented

## Accepted Decision

Accept the P5.1 terminal-first demonstration at its bounded development and
synthetic evidence boundary.

D-122:

1. accept the five-case, ten-audit, forty-output P5.1 demonstration;
2. accept the evidence-linked terminal, JSON, and Markdown review experience;
3. preserve `P4.1-DEV-1`, evaluator semantics, and accepted benchmark oracles;
4. retain `AIR-003` as the sole release hold; and
5. authorize P5.2 bounded service-offer and pilot-entry definition.

## Evidence Basis

- implementation commit
  `8a40f80ed1b70dce322761194775e478baeb9a9b`;
- `docs/package_assurance/p5_1_terminal_demo_definition_v0.3.0.md`;
- `docs/package_assurance/p5_1_terminal_demo_review_v0.3.0.md`;
- `docs/package_assurance/p5_1_terminal_demo_result_evidence_v0.3.0.json`;
- acceptance output `runs/p51-acceptance-a`;
- 5/5 cases, 10/10 audits, and 40/40 outputs;
- exact repetitions and exact frozen oracles;
- focused terminal and benchmark tests 9/9, followed by final focused
  governance, authoring, terminal, and benchmark tests 45/45;
- PR #74 initial revision `9ff1a38` hosted Linux CI 2/2 jobs passed;
- protected-safe full regression 358 passed with one expected skip at 88.01%
  coverage;
- repository validation 5/5;
- Ruff, governance, frozen baseline 9/9, and portfolio demo 2/2; and
- `IMP-041`.

## Explicit Exclusions

D-122 would not authorize:

- qualified-human or real-world package execution;
- client-data intake;
- P4.3 release hardening;
- release, engineering-correctness, or autonomous sign-off claims;
- protected or held-out access;
- evaluator tuning or accepted-oracle changes;
- PDF, CAD, API, database, RAG, agent, or frontend implementation; or
- conformity, certification, legal-compliance, guaranteed-safety, or
  independent-assurance claims.

## Owner Acceptance

The project owner accepted D-122 on 2026-07-24. P5.1 is accepted at the
development/synthetic demonstration boundary, and P5.2 definition is
authorized. `AIR-003` and the release hold remain open. The acceptance does not
authorize client artifact intake, real-world execution, P4.3, or release.

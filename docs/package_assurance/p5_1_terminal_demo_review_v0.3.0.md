# P5.1 Terminal Demo Result Review

**Version:** 0.3.0

**Date:** 2026-07-24

**Status:** Accepted by D-122 at the development/synthetic boundary

**Authority:** Accepted D-121

**Implementation commit:** `8a40f80ed1b70dce322761194775e478baeb9a9b`

## Executive Result

P5.1 is technically complete at its approved boundary.

One terminal command now runs a clean structured pump-skid package and four
realistic synthetic faults. It prints a plain-language result for each case
and preserves JSON, Markdown, issue-register, release-summary, and immutable
package-result evidence.

The acceptance run at `runs/p51-acceptance-a` passed:

- 5/5 cases;
- 10/10 audit runs;
- 40/40 required outputs;
- 5/5 exact repeated publications;
- 5/5 exact frozen oracles; and
- all expected state, exit-code, hold, finding, gate, and relationship results.

## What A Reviewer Sees

| Case | Assigned state | Release hold | Primary finding |
| --- | --- | --- | --- |
| Clean pump-skid package | `automatic_pass` | no | none |
| Drawing revision mismatch | `automatic_fail` | yes | `DRAWING_REVISION_MISMATCH` |
| BOM equipment missing from drawing metadata | `automatic_fail` | yes | `BOM_EQUIPMENT_DRAWING_REFERENCE_MISSING` |
| Authoritative datasheet record missing | `missing_authoritative_information` | yes | `EQUIPMENT_DATASHEET_AUTHORITY_MISSING` |
| Mandatory source file missing | `extraction_or_tool_failure` | yes | `SOURCE_FILE_MISSING` |

For every fault, the human-readable report shows:

- why the result state was assigned;
- the actual finding message;
- affected identifiers;
- expected and actual values or conditions;
- source-file, row/column, or JSON-pointer evidence; and
- links to the immutable package result, issue register, and release summary.

## Exact Evidence

The acceptance report identifies exact implementation commit
`8a40f80ed1b70dce322761194775e478baeb9a9b`.

The 40 listed audit outputs contain 1,170,310 bytes and have aggregate SHA-256
`7f87c97d77736c9c3d066c3e6959b1e43ec167a5425cbd9ef26f0326b0bde26d`
using repository-portable relative paths plus file bytes.

Key reports:

- terminal JSON:
  `8bbfefe90fb9b8e940537b0a78a9b6c1e89ae7c2b3a6206d5ac7eceb0493a29a`;
- terminal Markdown:
  `95e68e552ee7dae4a0fcb462286d7fcc8f799b9f94ba73706bb30d168869a1f2`;
- source benchmark JSON:
  `0fe8880f8f08a17dfc9299eb71fa46622596479db979c1dd6d803ea1ac6707e2`;
  and
- source benchmark Markdown:
  `605638baa70e554a4091c0db9b1545b82dbf932a1f6b400118dade05a72418eb`.

The source benchmark correctly reports `acceptance_subset` and `unscored`.
P5.1 therefore demonstrates accepted behavior without creating or replacing a
benchmark-acceptance claim.

## Verification

- focused terminal-demo plus development-benchmark tests: 9/9 at
  `runs/tp51d`;
- final focused governance, authoring-control, terminal-demo, and
  development-benchmark tests: 45/45 at `runs/tp51e`;
- hosted Linux CI: PR #74 initial revision `9ff1a38` passed 2/2 jobs;
- protected-safe full regression: 358 passed with one expected Windows skip
  at 88.01% coverage using `runs/fp51b`;
- repository validation: 5/5;
- Ruff: passed;
- normal AI-governance validation: passed;
- frozen v0.2.0 baseline: 9/9 using `runs/bp51a` and `runs/vp51a`; and
- portfolio demo: 2/2 at `runs/dp51a`.

At the P5.1 pre-acceptance closeout, strict release-ready governance was
correctly held by `AIR-003` and reported proposed D-122 as pending. D-122 was
subsequently accepted without removing `AIR-003`.

The controlling `gantt.xlsx` was reopened after export with 18 sheets and zero
formula errors. Its exact byte count is 332,345 and SHA-256 is
`462450c78161330f55998937dd0f28f5f5501258ae52d4b53521b9c1b61e9e04`.
All sheets and the new D-122, WB-034, EV-207, and EV-208 rows were visually
reviewed.

## Improvement Loop

The review loop found two defects before the acceptance run:

1. the first command example used bare system Python even though the repository
   package is installed in `.venv`; and
2. the first Markdown report omitted expected values, actual values, and exact
   source locators that were present in JSON.

Both were corrected. The final public Windows command names the repository
`.venv`, and the human-readable report now carries the same decision evidence
needed for review. `IMP-041` retains this prevention rule.

## Boundary

This is a strong demonstration of the accepted structured-data workflow, not
a release or real-world validation.

It does not:

- access protected or held-out semantics;
- test client-owned or field artifacts;
- provide qualified-human engineering review;
- establish engineering correctness or release readiness;
- authorize P4.3;
- implement PDF, CAD, API, database, RAG, agent, or frontend capabilities; or
- establish conformity, certification, legal compliance, guaranteed safety,
  or independent assurance.

## Owner Disposition

The project owner accepted D-122 on 2026-07-24:

1. accept P5.1 at the development/synthetic terminal-demonstration boundary;
2. retain `AIR-003` as the sole release hold;
3. authorize P5.2 to define the bounded service offer, client input limits,
   security/data terms, human-review responsibility, and controlled pilot
   entry criteria; and
4. continue to prohibit real-world execution and P4.3 until separately
   authorized.

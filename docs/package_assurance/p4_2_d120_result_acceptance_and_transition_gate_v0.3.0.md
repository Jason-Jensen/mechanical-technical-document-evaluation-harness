# P4.2 D-120 Result Acceptance and Transition Gate

**Version:** 0.3.0

**Date:** 2026-07-24

**Status:** D-121 accepted and implemented

**Predecessor:** D-120 official batch and separated verification complete

## Proposed Decision D-121

Accept D-120 as bounded benchmark evidence for the exact frozen synthetic
family, close the benchmark-authoring nonconformity, reduce the process holds
supported by the evidence, preserve the real-world generalization hold, and
authorize a terminal-first demonstration block.

## Evidence Supporting Acceptance

D-120 completed one consumed authorization containing exactly eight package
attempts. All eight attempts published four schema-valid outputs with no
retry, repair, overwrite, publication failure, or tool failure.

A fresh oracle-blind verifier passed 12/12 control groups and 1,715 checks with
zero protected access. A separate protected comparison then reported:

- 8/8 exact package states;
- 8/8 exact finding sets;
- 7/7 expected finding true positives;
- zero false negatives;
- zero unexpected findings;
- zero clean-package false positives;
- 7/7 protected targets executed and reachable; and
- zero unintended shared blockers.

Every raw, protected, producer, source, and complete-family pre/post identity
remained equal.

## Recommended Governance Disposition

D-121 implements the following dispositions:

1. Close `NC-002` because D-118 prevention was applied during D-119 authoring
   and demonstrated downstream effectiveness during D-120.
2. Set `AIR-008` to controlled monitoring and remove its release hold because
   the new family remained protected through preparation, execution, raw
   verification, and comparison. Keep all custody and leakage controls active.
3. Set `AIR-011` to controlled monitoring and remove its release hold because
   the accepted gate, failure preservation, role separation, and bounded
   claims operated without bypass. Keep governance validation mandatory.
4. Keep `AIR-003` open as the remaining release hold. The result is exact but
   synthetic and Windows-local; it does not establish real-world
   generalization or qualified engineering acceptance.
5. Mark P4.2 accepted at its exact-family claim boundary.

## Recommended Next Work Block

Authorize P5.1 before P4.3:

- create a terminal-first demonstration using only approved development and
  synthetic packages;
- show a clean audit and at least three realistic faults end to end;
- make findings, evidence, result state, release hold, and human-review needs
  understandable to a non-software mechanical reviewer;
- preserve the four immutable outputs and stable CLI behavior; and
- define, but do not yet execute, a bounded qualified-human and real-world
  artifact pilot.

This ordering puts a viewable, testable product in front of the owner sooner
without weakening release controls. P4.3 release hardening remains blocked
until the qualified-human and real-world evidence plan is separately accepted
and completed.

## Explicit Exclusions

D-121 does not authorize:

- changing evaluator rules, schemas, gates, expected results, or consumed
  evidence;
- importing protected packages, raw results, or oracle detail into Git;
- PDF, CAD, image, or multimodal extraction;
- API, database, frontend, RAG, generic agent, or deployment work;
- P4.3 release, tagging, or production use;
- broad accuracy or real-world generalization claims;
- engineering sign-off, code-compliance opinion, or autonomous release; or
- legal-compliance, guaranteed-safety, external-assurance, conformity, or
  certification claims.

## Owner Acceptance

The project owner accepted D-121 on 2026-07-24. `NC-002` is closed,
`AIR-008` and `AIR-011` move to controlled monitoring, and `AIR-003` remains
the sole release hold. P4.2 is accepted at the exact-family boundary and P5.1
terminal-first demonstration work is authorized.

P4.3, release, qualified-human or real-world execution, multimodal work, and
all broader claims remain held.

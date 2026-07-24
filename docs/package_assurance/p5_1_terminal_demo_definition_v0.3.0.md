# P5.1 Terminal-First Package Assurance Demonstration

**Version:** 0.3.0

**Date:** 2026-07-24

**Status:** Active under accepted D-121

**Authority:** D-121 authorizes P5.1 on approved development and synthetic
evidence only

## Objective

Make the accepted structured package-assurance workflow directly usable and
reviewable from one terminal command without changing evaluator semantics or
weakening any release hold.

## Demonstration Cases

The demonstration reuses revision `P4.1-DEV-1` and runs these cases in this
order:

1. clean pump-skid package;
2. valid but non-authoritative drawing revision;
3. release-required BOM equipment tag missing from drawing metadata;
4. required authoritative datasheet record missing; and
5. mandatory drawing-metadata source missing.

This is one clean case plus four realistic synthetic faults. The cases cover:

- `automatic_pass`;
- `automatic_fail`;
- `missing_authoritative_information`; and
- `extraction_or_tool_failure`.

Every case runs twice through the real four-output package audit. The demo
must therefore preserve ten immutable audit publications.

## User Contract

The public command is:

```powershell
.\.venv\Scripts\python.exe scripts\run_package_assurance_terminal_demo.py --output <new-directory>
```

The command must:

- refuse to overwrite an existing output directory;
- display each case, assigned result state, release-hold status, finding codes,
  exact-repeat status, and evidence location;
- display an overall pass or fail result;
- return `0` only when all five cases match their frozen expected outcomes and
  both repetitions are exact;
- return `1` when the demonstration completes but an expected outcome does not
  match;
- return `2` when the demonstration cannot be prepared or completed;
- write `terminal_demo_report.json`;
- write `terminal_demo_report.md`; and
- retain the underlying development-benchmark report and all four outputs for
  every audit.

## Evidence Contract

The JSON and Markdown reports must identify:

- D-121 as authority;
- the evaluator commit and benchmark revision;
- the exact five-case selection and order;
- the number of cases, faults, repetitions, and audit publications;
- actual state, release hold, finding codes, failed gates, and failed checks;
- concise plain-language reasons for each state;
- repository-portable POSIX evidence paths;
- exact-repeat and exact-oracle results;
- the development-only source boundary; and
- all claim exclusions.

Each fault case must expose the actual finding message, affected identifiers,
expected value or condition, actual value or condition, and source evidence
locators from the immutable package result.

## Acceptance Criteria

P5.1 is complete only when:

1. the five fixed cases execute in the defined order;
2. 5/5 cases match their frozen expected state, exit code, hold, findings,
   failed controls, and normalized publication hash;
3. both repetitions of every case are identical;
4. 10/10 audits publish the exact four-output contract;
5. terminal output is concise and understandable without reading source code;
6. JSON and Markdown reports link each finding to preserved evidence;
7. existing output directories are never overwritten;
8. no held-out or protected family path or value is accessed;
9. focused tests, protected-safe full regression, repository validation, Ruff,
   normal AI governance, the frozen baseline, and the portfolio demo pass;
10. strict release-ready governance remains held by `AIR-003`; and
11. the Gantt, evidence register, decision handoff, and project context agree.

## Explicit Exclusions

P5.1 does not authorize:

- changing package loaders, schemas, gates, relationship rules, result
  precedence, or accepted benchmark oracles;
- accessing a protected or held-out family;
- qualified-human or real-world execution;
- P4.3 release hardening;
- PDF or CAD extraction;
- API, database, RAG, agent-orchestration, or frontend work;
- engineering sign-off or autonomous release decisions; or
- broad performance, real-world accuracy, conformity, certification, legal
  compliance, guaranteed-safety, or independent-assurance claims.

## Completion Decision

Successful implementation and verification will return proposed D-122 for
owner review. D-122 may accept the bounded P5.1 demonstration; it cannot
remove `AIR-003` or authorize P4.3, release, qualified-human/real-world
execution, or broader claims.

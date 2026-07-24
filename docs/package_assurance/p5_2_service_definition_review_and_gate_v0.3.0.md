# P5.2 Service Definition Review and Next Gate

**Decision ID:** D-123

**Version:** 0.3.0

**Date:** 2026-07-24

**Status:** Accepted / Implemented

**Authority:** Accepted D-122

## Executive Result

P5.2 is complete at the definition boundary.

The project now has a plain-language service offer and a hard go/no-go pilot
checklist. Together they define:

- who the service is for;
- exactly what package is accepted;
- initial volume and file limits;
- what the evaluator checks;
- what the client and provider each own;
- what the client receives;
- what `automatic_pass` does and does not mean;
- professional-practice, data, security, and retention prerequisites;
- a CAD 1,500 fixed-pilot pricing hypothesis;
- a qualified-human review requirement;
- rejection and stop conditions; and
- a correction-driven improvement loop.

No client artifact was requested, accessed, transferred, or executed. No
evaluator behavior, accepted schema, oracle, authority rule, or protected asset
changed.

## Material Management Finding

The service cannot responsibly be put in front of a client merely because the
software works.

Before client intake, the project must resolve whether the proposed service is
regulated engineering in the delivery jurisdiction and, if applicable, confirm
individual or corporate practice authority, professional responsibility,
insurance, and contract terms. It must also implement and test the promised
secure transfer, encrypted storage, access, incident, retention, and deletion
controls.

The defined service therefore remains an internal offer specification, not a
public or executable client offer.

## Commercial Hypothesis

The recommended first offer is:

- CAD 350 intake preflight, credited if the pilot is accepted;
- CAD 1,500 total for one bounded package;
- one original audit and one corrected-package re-audit;
- all four evidence outputs;
- one 60-minute findings walkthrough;
- five-business-day target after complete accepted intake; and
- CAD 225 per hour only for separately approved additional scope.

This price is intentionally a hypothesis. It is reviewed after three pilots
using actual effort, client value, rework, security cost, liability, and
conversion. The project must not compete on price by removing human review or
evidence controls.

## Improvement Loop

Every client correction is classified as a confirmed issue, suspected false
positive, reported false negative, authority gap, source-data defect, or
usability issue.

The original result remains immutable. Possible high-severity false negatives
or misleading passes stop the service. Product changes are first reproduced
with rights-safe synthetic evidence, then receive a prevention test, regression
proof, governance review, and a separate accepted change.

This converts client review into controlled learning without using confidential
client content as hidden training data.

## Accepted D-123

Accept P5.2 at the service-definition boundary and authorize one provider
readiness and candidate-pilot qualification block.

D-123 authorizes:

1. completion of the provider-side legal, professional-practice, insurance,
   contract, privacy, security, incident, retention, and deletion readiness
   records;
2. creation of non-client-specific agreement and intake templates;
3. identification of one possible pilot client and collection of
   non-confidential fit information only;
4. verification that a client-designated qualified reviewer can be assigned;
5. a dry run of secure transfer and deletion controls using synthetic data;
6. exact readiness evidence and a proposed D-124 execution-entry decision.

D-123 does not authorize:

- requesting, receiving, opening, or storing a client artifact;
- real-world package validation or semantic execution;
- client-data access by AI or external services;
- engineering sign-off, authentication, release, or code-compliance work;
- public marketing claims that the service is available or proven;
- P4.3, v0.3.0 release, or removal of `AIR-003`;
- changes to evaluator rules, schemas, accepted oracles, or protected assets;
- PDF/CAD extraction, API, database, frontend, SaaS, RAG, agent, or hosted
  deployment work; or
- legal-compliance, certification, guaranteed-safety, or independent-assurance
  claims.

## Evidence Basis

- P5.1 integrated through PR #74 at exact main `c400224`;
- owner acceptance of D-122 on 2026-07-24;
- `docs/package_assurance/p5_2_bounded_service_offer_v0.3.0.md`;
- `docs/package_assurance/p5_2_controlled_pilot_entry_checklist_v0.3.0.md`;
- `docs/package_assurance/p5_2_service_definition_evidence_v0.3.0.json`;
- accepted workflow, authority, benchmark, governance, and human-review
  boundaries; and
- public APEGA, Alberta OIPC, Canadian Centre for Cyber Security, CEA, and
  ACEC-BC guidance linked in the defined artifacts.
- focused governance tests: 22/22 passed;
- protected-safe full regression: 364 passed with one expected Windows skip;
- repository validation: 5/5 passed;
- Ruff: passed;
- frozen v0.2.0 baseline replay: 9/9 passed with generated evidence under
  `runs/p52-baseline-evidence/`;
- frozen portfolio demonstration: 2/2 passed with generated evidence under
  `runs/p52-portfolio-demo-report.md`; and
- normal governance: passed with `AIR-003` and D-123 retained; strict
  release-ready validation: correctly blocked; and
- hosted Linux CI: PR #75 initial revision
  `ad96a2a7686c233980404b044ec7de34d1fb5a9d` passed 2/2 jobs in runs
  `30133055414` and `30133070483`; and
- controlling `gantt.xlsx`: 18 sheets, 335,480 bytes, SHA-256
  `c85632608f0b071fc6fcc958c80c3388cde09a4c8d65d77614f4446fd9c51fc9`,
  reopened after export with zero formula errors and all affected views
  visually reviewed.

## Owner Acceptance

The project owner accepted D-123 on 2026-07-24. P5.2 is accepted at the
internal service-definition boundary, and P5.3 provider-readiness work is
authorized exactly as bounded above.

Client artifact intake, real-world execution, P4.3, and release remain
unauthorized. `AIR-003` remains the sole release-risk hold.

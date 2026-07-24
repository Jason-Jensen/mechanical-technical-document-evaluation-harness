"""Terminal-first demonstration of the structured package assurance workflow."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping

from mech_eval_harness.package_assurance.development_benchmark import (
    BENCHMARK_REPORT_JSON,
    DevelopmentBenchmarkError,
    run_development_benchmark,
)


TERMINAL_DEMO_REPORT_VERSION = "0.3.0"
TERMINAL_DEMO_ID = "P5.1-TERMINAL-DEMO-1"
TERMINAL_DEMO_AUTHORITY = "D-121"
TERMINAL_DEMO_REPORT_JSON = "terminal_demo_report.json"
TERMINAL_DEMO_REPORT_MARKDOWN = "terminal_demo_report.md"
TERMINAL_DEMO_EVIDENCE_DIRECTORY = "audit_evidence"


class TerminalDemoError(RuntimeError):
    """Raised when the bounded terminal demonstration cannot be completed."""


@dataclass(frozen=True)
class TerminalDemoCase:
    """One fixed development case and its plain-language interpretation."""

    scenario_id: str
    display_name: str
    review_question: str
    state_reason: str


TERMINAL_DEMO_CASES = (
    TerminalDemoCase(
        scenario_id="SCN-DEV-PUMP-SKID-CLEAN-001",
        display_name="Clean pump-skid package",
        review_question="Is the complete structured package internally consistent?",
        state_reason=(
            "All mandatory gates and relationship checks passed, so the package "
            "has no findings and no release hold."
        ),
    ),
    TerminalDemoCase(
        scenario_id="SCN-DEV-PUMP-SKID-DRAWING-REVISION-001",
        display_name="Drawing revision mismatch",
        review_question=(
            "Does drawing metadata use the revision controlled by the "
            "authoritative drawing register?"
        ),
        state_reason=(
            "Drawing metadata revision A conflicts with authoritative register "
            "revision C, so the deterministic relationship check fails."
        ),
    ),
    TerminalDemoCase(
        scenario_id="SCN-DEV-PUMP-SKID-BOM-DRAWING-001",
        display_name="BOM equipment missing from drawing metadata",
        review_question=(
            "Does every release-required BOM equipment tag appear in drawing "
            "metadata?"
        ),
        state_reason=(
            "Release-required equipment tag M-101A is absent from drawing "
            "metadata, so drawing coverage cannot be demonstrated."
        ),
    ),
    TerminalDemoCase(
        scenario_id="SCN-DEV-PUMP-SKID-DATASHEET-AUTHORITY-001",
        display_name="Authoritative datasheet record missing",
        review_question=(
            "Is there one authoritative datasheet record for each "
            "release-required equipment tag?"
        ),
        state_reason=(
            "The required authoritative datasheet record for P-101A is missing, "
            "so scoring cannot replace the missing authority."
        ),
    ),
    TerminalDemoCase(
        scenario_id="SCN-DEV-PUMP-SKID-MISSING-SOURCE-001",
        display_name="Mandatory source file missing",
        review_question=(
            "Can the evaluator load every mandatory structured source?"
        ),
        state_reason=(
            "The mandatory drawing-metadata source is absent, so the evaluator "
            "cannot extract a complete package input set."
        ),
    ),
)


def run_terminal_demo(
    *,
    repository_root: Path,
    output_root: Path,
) -> dict[str, Any]:
    """Run the fixed five-case demonstration and preserve its evidence."""

    repository_root = repository_root.resolve()
    output_root = output_root.resolve()
    if output_root.exists():
        raise TerminalDemoError(
            f"Demo output already exists and will not be overwritten: {output_root}"
        )

    evidence_root = output_root / TERMINAL_DEMO_EVIDENCE_DIRECTORY
    scenario_ids = tuple(case.scenario_id for case in TERMINAL_DEMO_CASES)
    try:
        benchmark_report = run_development_benchmark(
            repository_root=repository_root,
            output_root=evidence_root,
            compare_oracles=True,
            selected_scenario_ids=scenario_ids,
        )
    except (DevelopmentBenchmarkError, OSError) as exc:
        raise TerminalDemoError(f"{type(exc).__name__}: {exc}") from exc

    try:
        report = _build_terminal_report(
            output_root=output_root,
            evidence_root=evidence_root,
            benchmark_report=benchmark_report,
        )
        _write_json(output_root / TERMINAL_DEMO_REPORT_JSON, report)
        (output_root / TERMINAL_DEMO_REPORT_MARKDOWN).write_text(
            _render_markdown_report(report),
            encoding="utf-8",
            newline="\n",
        )
    except TerminalDemoError:
        raise
    except (KeyError, OSError, TypeError, ValueError) as exc:
        raise TerminalDemoError(
            f"Cannot finalize terminal-demo evidence: {type(exc).__name__}: {exc}"
        ) from exc
    return report


def terminal_demo_exit_code(report: Mapping[str, Any]) -> int:
    """Return zero only when every bounded demonstration case passes."""

    return 0 if report.get("status") == "passed" else 1


def render_terminal_summary(report: Mapping[str, Any]) -> str:
    """Render a concise human-readable terminal summary."""

    lines = [
        "MECHANICAL PACKAGE ASSURANCE - TERMINAL DEMO",
        "Development and synthetic evidence only | Not engineering sign-off",
        "",
    ]
    for index, scenario in enumerate(report["scenarios"], start=1):
        lines.extend(
            [
                f"[{index}/{report['scenario_count']}] {scenario['display_name']}",
                f"  STATE     {scenario['package_state']}",
                (
                    "  RELEASE   "
                    + ("HOLD" if scenario["release_hold"] else "NO HOLD")
                ),
                (
                    "  FINDINGS  "
                    + (
                        ", ".join(scenario["finding_codes"])
                        if scenario["finding_codes"]
                        else "none"
                    )
                ),
                (
                    "  REPEAT    "
                    + (
                        "exact 2/2"
                        if scenario["repetitions_identical"]
                        else "mismatch"
                    )
                ),
                f"  EVIDENCE  {scenario['evidence']['release_readiness_markdown']}",
                (
                    "  VERDICT   "
                    + ("PASS" if scenario["passed"] else "FAIL")
                    + " - "
                    + scenario["state_reason"]
                ),
                "",
            ]
        )

    status = str(report["status"]).upper()
    lines.extend(
        [
            (
                f"DEMO {status}: {report['scenario_pass_count']}/"
                f"{report['scenario_count']} cases matched exact expected outcomes"
            ),
            (
                f"AUDITS: {report['audit_run_count']} | "
                f"OUTPUTS: {report['published_output_count']}"
            ),
            f"REPORT: {TERMINAL_DEMO_REPORT_MARKDOWN}",
        ]
    )
    return "\n".join(lines)


def _build_terminal_report(
    *,
    output_root: Path,
    evidence_root: Path,
    benchmark_report: Mapping[str, Any],
) -> dict[str, Any]:
    raw_scenarios = benchmark_report.get("scenarios")
    if not isinstance(raw_scenarios, list):
        raise TerminalDemoError("Development benchmark omitted its scenario array.")

    expected_ids = tuple(case.scenario_id for case in TERMINAL_DEMO_CASES)
    actual_ids = tuple(
        str(scenario.get("scenario_id"))
        for scenario in raw_scenarios
        if isinstance(scenario, Mapping)
    )
    if actual_ids != expected_ids:
        raise TerminalDemoError(
            "Development benchmark did not preserve the fixed P5.1 case order."
        )

    scenarios = [
        _build_case_report(
            case=case,
            raw_scenario=raw_scenario,
            output_root=output_root,
            evidence_root=evidence_root,
        )
        for case, raw_scenario in zip(
            TERMINAL_DEMO_CASES,
            raw_scenarios,
            strict=True,
        )
    ]
    audit_run_count = sum(len(scenario["audit_runs"]) for scenario in scenarios)
    published_output_count = sum(
        run["output_count"]
        for scenario in scenarios
        for run in scenario["audit_runs"]
    )
    passed = (
        all(scenario["passed"] for scenario in scenarios)
        and audit_run_count == len(TERMINAL_DEMO_CASES) * 2
        and published_output_count == audit_run_count * 4
        and benchmark_report.get("acceptance_claim_eligible") is False
        and benchmark_report.get("split") == "development"
    )

    return {
        "report_version": TERMINAL_DEMO_REPORT_VERSION,
        "demo_id": TERMINAL_DEMO_ID,
        "authority_decision_id": TERMINAL_DEMO_AUTHORITY,
        "status": "passed" if passed else "failed",
        "mode": "development_terminal_demonstration",
        "evaluator_commit": benchmark_report.get("evaluator_commit"),
        "source_benchmark_id": benchmark_report.get("benchmark_id"),
        "source_benchmark_revision": benchmark_report.get("benchmark_revision"),
        "source_benchmark_mode": benchmark_report.get("mode"),
        "source_benchmark_status": benchmark_report.get("status"),
        "source_benchmark_report": _relative_posix(
            output_root,
            evidence_root / BENCHMARK_REPORT_JSON,
        ),
        "scenario_count": len(scenarios),
        "fault_scenario_count": sum(
            scenario["scenario_type"] != "clean" for scenario in scenarios
        ),
        "scenario_pass_count": sum(scenario["passed"] for scenario in scenarios),
        "repeat_count": benchmark_report.get("repeat_count"),
        "audit_run_count": audit_run_count,
        "published_output_count": published_output_count,
        "all_repetitions_identical": all(
            scenario["repetitions_identical"] for scenario in scenarios
        ),
        "all_exact_oracles_matched": all(
            scenario["exact_oracle_matches"] for scenario in scenarios
        ),
        "scenarios": scenarios,
        "boundary": {
            "development_split_only": True,
            "protected_or_held_out_inputs_used": False,
            "benchmark_acceptance_claim_eligible": False,
            "engineering_signoff": False,
            "release_authorized": False,
            "real_world_accuracy_claim": False,
            "independent_external_assurance_claim": False,
        },
    }


def _build_case_report(
    *,
    case: TerminalDemoCase,
    raw_scenario: Mapping[str, Any],
    output_root: Path,
    evidence_root: Path,
) -> dict[str, Any]:
    runs = raw_scenario.get("runs")
    if not isinstance(runs, list) or not runs:
        return {
            "scenario_id": case.scenario_id,
            "display_name": case.display_name,
            "review_question": case.review_question,
            "state_reason": case.state_reason,
            "scenario_type": raw_scenario.get("scenario_type"),
            "fault_summary": raw_scenario.get("mutation_note"),
            "package_state": None,
            "release_hold": None,
            "cli_exit_code": None,
            "finding_codes": [],
            "failed_gates": [],
            "failed_checks": [],
            "repetitions_identical": False,
            "exact_oracle_matches": False,
            "passed": False,
            "audit_runs": [],
            "findings": [],
            "evidence": {},
            "execution_error": raw_scenario.get("execution_error"),
        }

    first_run = runs[0]
    first_run_root = evidence_root / str(first_run["run_directory"])
    result_path = first_run_root / "package_result.json"
    try:
        result = json.loads(result_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise TerminalDemoError(
            f"Cannot read preserved package result for {case.scenario_id}: {exc}"
        ) from exc

    checks = raw_scenario.get("checks")
    if not isinstance(checks, Mapping):
        checks = {}
    audit_runs = [
        {
            "repetition": run["repetition"],
            "run_id": run["run_id"],
            "run_directory": _relative_posix(
                output_root,
                evidence_root / str(run["run_directory"]),
            ),
            "package_result": _relative_posix(
                output_root,
                evidence_root / str(run["run_directory"]) / "package_result.json",
            ),
            "publication_sha256": run["publication_sha256"],
            "output_count": len(run["output_names"]),
            "output_names": list(run["output_names"]),
        }
        for run in runs
    ]
    evidence = {
        "package_result_json": _relative_posix(
            output_root,
            first_run_root / "package_result.json",
        ),
        "issue_register_csv": _relative_posix(
            output_root,
            first_run_root / "issue_register.csv",
        ),
        "issue_register_markdown": _relative_posix(
            output_root,
            first_run_root / "issue_register.md",
        ),
        "release_readiness_markdown": _relative_posix(
            output_root,
            first_run_root / "release_readiness.md",
        ),
    }

    return {
        "scenario_id": case.scenario_id,
        "display_name": case.display_name,
        "review_question": case.review_question,
        "state_reason": case.state_reason,
        "scenario_type": raw_scenario.get("scenario_type"),
        "fault_summary": raw_scenario.get("mutation_note"),
        "package_state": first_run.get("package_state"),
        "release_hold": first_run.get("release_hold"),
        "cli_exit_code": first_run.get("cli_exit_code"),
        "finding_codes": list(first_run.get("finding_codes", [])),
        "failed_gates": list(first_run.get("failed_gates", [])),
        "failed_checks": list(first_run.get("failed_checks", [])),
        "repetitions_identical": bool(checks.get("repetitions_identical")),
        "exact_oracle_matches": bool(checks.get("exact_oracle_matches")),
        "passed": bool(raw_scenario.get("passed")),
        "audit_runs": audit_runs,
        "findings": [
            {
                "code": finding["code"],
                "result_state": finding["result_state"],
                "message": finding["message"],
                "affected_identifiers": finding["affected_identifiers"],
                "expected_value": finding["expected_value"],
                "actual_value": finding["actual_value"],
                "authority_rule_id": finding["authority_rule_id"],
                "governing_control_id": finding["governing_control_id"],
                "review_owner": finding["review_owner"],
                "evidence": finding["evidence"],
            }
            for finding in result["findings"]
        ],
        "evidence": evidence,
    }


def _render_markdown_report(report: Mapping[str, Any]) -> str:
    lines = [
        "# Package Assurance Terminal Demonstration",
        "",
        f"- Demo: `{report['demo_id']}`",
        f"- Authority: `{report['authority_decision_id']}`",
        f"- Evaluator commit: `{report['evaluator_commit']}`",
        f"- Source benchmark: `{report['source_benchmark_revision']}`",
        f"- Demonstration status: `{report['status']}`",
        (
            f"- Cases: {report['scenario_pass_count']}/"
            f"{report['scenario_count']} matched"
        ),
        f"- Audit publications: {report['audit_run_count']}",
        f"- Published outputs: {report['published_output_count']}",
        "",
        "## Results",
        "",
        "| Case | State | Hold | Findings | Repeat | Result |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for scenario in report["scenarios"]:
        findings = (
            ", ".join(f"`{code}`" for code in scenario["finding_codes"])
            if scenario["finding_codes"]
            else "none"
        )
        lines.append(
            f"| {scenario['display_name']} | `{scenario['package_state']}` | "
            f"{'yes' if scenario['release_hold'] else 'no'} | {findings} | "
            f"{'exact 2/2' if scenario['repetitions_identical'] else 'mismatch'} | "
            f"{'pass' if scenario['passed'] else 'fail'} |"
        )

    for index, scenario in enumerate(report["scenarios"], start=1):
        lines.extend(
            [
                "",
                f"## {index}. {scenario['display_name']}",
                "",
                f"**Review question:** {scenario['review_question']}",
                "",
                f"**Synthetic condition:** {scenario['fault_summary']}",
                "",
                f"**Why this state:** {scenario['state_reason']}",
                "",
                f"**Assigned state:** `{scenario['package_state']}`",
                "",
                (
                    "**Release hold:** "
                    + ("yes" if scenario["release_hold"] else "no")
                ),
                "",
                "**Findings**",
                "",
            ]
        )
        if scenario["findings"]:
            for finding in scenario["findings"]:
                affected = ", ".join(
                    f"`{identifier}`"
                    for identifier in finding["affected_identifiers"]
                )
                lines.extend(
                    [
                        f"- `{finding['code']}`: {finding['message']}",
                        f"  Affected identifiers: {affected or 'none'}",
                        (
                            "  Expected: "
                            f"`{_inline_json(finding['expected_value'])}`"
                        ),
                        f"  Actual: `{_inline_json(finding['actual_value'])}`",
                        (
                            "  Source evidence: "
                            + "; ".join(
                                f"`{_format_evidence_locator(locator)}`"
                                for locator in finding["evidence"]
                            )
                        ),
                    ]
                )
        else:
            lines.append("- None.")
        lines.extend(
            [
                "",
                "**Preserved evidence**",
                "",
                f"- Package result: `{scenario['evidence']['package_result_json']}`",
                (
                    "- Issue register: "
                    f"`{scenario['evidence']['issue_register_markdown']}`"
                ),
                (
                    "- Release summary: "
                    f"`{scenario['evidence']['release_readiness_markdown']}`"
                ),
            ]
        )

    lines.extend(
        [
            "",
            "## Boundary",
            "",
            "This demonstration uses the approved development split and synthetic "
            "faults only. It does not access protected or held-out semantics, "
            "approve engineering work, authorize release, or establish real-world "
            "accuracy, independent assurance, conformity, or certification.",
            "",
            "The source benchmark runs in subset mode, so this demonstration does "
            "not create or replace a benchmark acceptance claim.",
            "",
        ]
    )
    return "\n".join(lines)


def _relative_posix(root: Path, path: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError as exc:
        raise TerminalDemoError(
            f"Demo evidence path escaped the output root: {path}"
        ) from exc


def _inline_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":"))


def _format_evidence_locator(locator: Mapping[str, Any]) -> str:
    source_file = str(locator["source_file"])
    if locator.get("json_pointer") is not None:
        return source_file + "#" + str(locator["json_pointer"])
    details = []
    if locator.get("row_number") is not None:
        details.append(f"row {locator['row_number']}")
    if locator.get("column_name") is not None:
        details.append(f"column {locator['column_name']}")
    return source_file + (", " + ", ".join(details) if details else "")


def _write_json(path: Path, document: Mapping[str, Any]) -> None:
    path.write_text(
        json.dumps(document, indent=2, ensure_ascii=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )

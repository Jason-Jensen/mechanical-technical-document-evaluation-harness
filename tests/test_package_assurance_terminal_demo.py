from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

from mech_eval_harness.package_assurance.terminal_demo import (
    TERMINAL_DEMO_CASES,
    TERMINAL_DEMO_REPORT_JSON,
    TERMINAL_DEMO_REPORT_MARKDOWN,
    TerminalDemoError,
    render_terminal_summary,
    run_terminal_demo,
    terminal_demo_exit_code,
)


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def completed_demo(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, dict]:
    output_root = tmp_path_factory.mktemp("terminal-demo") / "result"
    report = run_terminal_demo(
        repository_root=ROOT,
        output_root=output_root,
    )
    return output_root, report


def test_terminal_demo_case_set_is_fixed_and_development_only() -> None:
    assert [case.scenario_id for case in TERMINAL_DEMO_CASES] == [
        "SCN-DEV-PUMP-SKID-CLEAN-001",
        "SCN-DEV-PUMP-SKID-DRAWING-REVISION-001",
        "SCN-DEV-PUMP-SKID-BOM-DRAWING-001",
        "SCN-DEV-PUMP-SKID-DATASHEET-AUTHORITY-001",
        "SCN-DEV-PUMP-SKID-MISSING-SOURCE-001",
    ]
    assert all(
        "held_out" not in case.scenario_id.lower() for case in TERMINAL_DEMO_CASES
    )


def test_terminal_demo_preserves_exact_evidence_and_plain_language_report(
    completed_demo: tuple[Path, dict],
) -> None:
    output_root, report = completed_demo

    assert report["status"] == "passed"
    assert report["authority_decision_id"] == "D-121"
    assert report["scenario_count"] == report["scenario_pass_count"] == 5
    assert report["fault_scenario_count"] == 4
    assert report["repeat_count"] == 2
    assert report["audit_run_count"] == 10
    assert report["published_output_count"] == 40
    assert report["all_repetitions_identical"] is True
    assert report["all_exact_oracles_matched"] is True
    assert report["boundary"] == {
        "development_split_only": True,
        "protected_or_held_out_inputs_used": False,
        "benchmark_acceptance_claim_eligible": False,
        "engineering_signoff": False,
        "release_authorized": False,
        "real_world_accuracy_claim": False,
        "independent_external_assurance_claim": False,
    }
    assert [scenario["package_state"] for scenario in report["scenarios"]] == [
        "automatic_pass",
        "automatic_fail",
        "automatic_fail",
        "missing_authoritative_information",
        "extraction_or_tool_failure",
    ]

    stored = json.loads(
        (output_root / TERMINAL_DEMO_REPORT_JSON).read_text(encoding="utf-8")
    )
    assert stored == report
    markdown = (output_root / TERMINAL_DEMO_REPORT_MARKDOWN).read_text(
        encoding="utf-8"
    )
    assert "## 1. Clean pump-skid package" in markdown
    assert "## 5. Mandatory source file missing" in markdown
    assert "Expected: `\"C\"`" in markdown
    assert "Actual: `\"A\"`" in markdown
    assert (
        "Source evidence: `inputs/drawing_register.csv, row 2, "
        "column revision_id`"
    ) in markdown
    assert "does not create or replace a benchmark acceptance claim" in markdown

    for scenario in report["scenarios"]:
        assert scenario["passed"] is True
        assert scenario["repetitions_identical"] is True
        assert scenario["exact_oracle_matches"] is True
        for evidence_path in scenario["evidence"].values():
            assert "\\" not in evidence_path
            assert "held_out" not in evidence_path
            assert (output_root / evidence_path).is_file()
        assert len(scenario["audit_runs"]) == 2
        for run in scenario["audit_runs"]:
            assert run["output_count"] == 4
            assert len(run["output_names"]) == 4
            assert (output_root / run["run_directory"]).is_dir()


def test_terminal_summary_exposes_state_hold_findings_and_evidence(
    completed_demo: tuple[Path, dict],
) -> None:
    _, report = completed_demo

    summary = render_terminal_summary(report)

    assert "MECHANICAL PACKAGE ASSURANCE - TERMINAL DEMO" in summary
    assert "[1/5] Clean pump-skid package" in summary
    assert "STATE     automatic_pass" in summary
    assert "RELEASE   HOLD" in summary
    assert "DRAWING_REVISION_MISMATCH" in summary
    assert "DEMO PASSED: 5/5 cases matched exact expected outcomes" in summary
    assert "AUDITS: 10 | OUTPUTS: 40" in summary
    assert terminal_demo_exit_code(report) == 0

    failed = copy.deepcopy(report)
    failed["status"] = "failed"
    assert terminal_demo_exit_code(failed) == 1


def test_terminal_demo_never_overwrites_existing_evidence(tmp_path: Path) -> None:
    output_root = tmp_path / "existing"
    output_root.mkdir()
    marker = output_root / "preserve.txt"
    marker.write_text("preserve", encoding="utf-8")

    with pytest.raises(TerminalDemoError, match="will not be overwritten"):
        run_terminal_demo(
            repository_root=ROOT,
            output_root=output_root,
        )

    assert marker.read_text(encoding="utf-8") == "preserve"

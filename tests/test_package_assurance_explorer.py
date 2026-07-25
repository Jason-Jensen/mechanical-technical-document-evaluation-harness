from __future__ import annotations

import http.client
import json
import threading
from pathlib import Path
from uuid import uuid4

import pytest

import mech_eval_harness.package_assurance.explorer as explorer_module
from mech_eval_harness.package_assurance.development_benchmark import (
    DevelopmentBenchmarkError,
)
from mech_eval_harness.package_assurance.explorer import (
    AUDIT_EXPLORER_AUTHORITY,
    AUDIT_EXPLORER_ID,
    DEFAULT_EXPLORER_HOST,
    MAX_VIEWABLE_FILE_BYTES,
    AuditExplorerAccessError,
    AuditExplorerBusyError,
    AuditExplorerError,
    AuditExplorerNotFoundError,
    LocalAuditExplorer,
    create_audit_explorer_server,
)
from mech_eval_harness.package_assurance.publication import (
    AUDIT_PACKAGE_OUTPUT_FILENAMES,
)
from mech_eval_harness.package_assurance.terminal_demo import (
    TERMINAL_DEMO_CASES,
)


ROOT = Path(__file__).resolve().parents[1]
CLEAN_SCENARIO_ID = "SCN-DEV-PUMP-SKID-CLEAN-001"


def _short_output_root(tmp_path: Path) -> Path:
    del tmp_path
    return ROOT / "runs" / f"e{uuid4().hex[:8]}"


def test_explorer_catalog_is_exactly_the_accepted_p51_scenarios(
    tmp_path: Path,
) -> None:
    explorer = LocalAuditExplorer(
        repository_root=ROOT,
        output_root=_short_output_root(tmp_path),
    )

    catalog = explorer.catalog()

    assert catalog["explorer_id"] == AUDIT_EXPLORER_ID
    assert catalog["authority_decision_id"] == AUDIT_EXPLORER_AUTHORITY
    assert [item["scenario_id"] for item in catalog["scenarios"]] == [
        case.scenario_id for case in TERMINAL_DEMO_CASES
    ]
    assert len(catalog["scenarios"]) == 5
    assert all(
        "held_out" not in item["scenario_id"].lower()
        for item in catalog["scenarios"]
    )
    assert catalog["boundary"] == {
        "mode": "local_development_synthetic_only",
        "loopback_only": True,
        "fixed_scenarios_only": True,
        "inputs_read_only": True,
        "immutable_outputs": True,
        "protected_or_held_out_inputs_used": False,
        "client_artifacts_accepted": False,
        "external_transmission": False,
        "engineering_signoff": False,
        "release_authorized": False,
        "qualified_human_decision_required": True,
        "statement": (
            "Development and synthetic evidence only. Results support a "
            "qualified human review; they do not approve engineering work "
            "or authorize release."
        ),
    }


def test_explorer_runs_clean_scenario_and_registers_exact_evidence(
    tmp_path: Path,
) -> None:
    explorer = LocalAuditExplorer(
        repository_root=ROOT,
        output_root=_short_output_root(tmp_path),
    )

    run = explorer.run_scenario(CLEAN_SCENARIO_ID)
    payload = run.to_dict()

    assert payload["scenario"]["scenario_id"] == CLEAN_SCENARIO_ID
    assert payload["summary"]["package_state"] == "automatic_pass"
    assert payload["summary"]["release_hold"] is False
    assert payload["summary"]["finding_count"] == 0
    assert payload["summary"]["gate_status_counts"] == {"passed": 8}
    assert payload["summary"]["check_status_counts"] == {"passed": 11}
    assert payload["summary"]["repeatability"] == "exact_2_of_2"
    assert payload["summary"]["oracle_comparison"] == "exact_match"
    assert len(payload["controls"]["gates"]) == 8
    assert len(payload["controls"]["relationship_checks"]) == 11
    assert len(payload["files"]["inputs"]) == 16
    assert {item["path"] for item in payload["files"]["outputs"]} == set(
        AUDIT_PACKAGE_OUTPUT_FILENAMES
    )
    assert all(
        "expected" not in item["path"].lower()
        for item in payload["files"]["inputs"]
    )
    assert str(ROOT) not in json.dumps(payload)

    manifest = explorer.read_file(
        explorer_run_id=run.explorer_run_id,
        scope="input",
        relative_path="package_manifest.json",
    )
    assert manifest["media_type"] == "application/json"
    assert "PKG-DEV-PUMP-SKID-001" in manifest["content"]
    assert len(manifest["sha256"]) == 64

    readiness = explorer.read_file(
        explorer_run_id=run.explorer_run_id,
        scope="output",
        relative_path="release_readiness.md",
    )
    assert readiness["media_type"] == "text/markdown"
    assert "automatic_pass" in readiness["content"]
    assert "qualified human" in readiness["content"].lower()


def test_explorer_file_access_fails_closed(
    tmp_path: Path,
) -> None:
    explorer = LocalAuditExplorer(
        repository_root=ROOT,
        output_root=_short_output_root(tmp_path),
    )
    run = explorer.run_scenario(CLEAN_SCENARIO_ID)

    denied_requests = (
        ("input", "../package_result.json"),
        ("input", r"inputs\drawing_register.csv"),
        ("input", "expected/expected_findings.json"),
        ("output", "benchmark_report.json"),
        ("other", "package_result.json"),
    )
    for scope, relative_path in denied_requests:
        with pytest.raises(AuditExplorerAccessError):
            explorer.read_file(
                explorer_run_id=run.explorer_run_id,
                scope=scope,
                relative_path=relative_path,
            )

    with pytest.raises(AuditExplorerNotFoundError):
        explorer.read_file(
            explorer_run_id="EXP-20260724T010203000000Z-deadbeef",
            scope="output",
            relative_path="package_result.json",
        )

    registered_manifest = run.input_files["package_manifest.json"].absolute_path
    registered_manifest.write_text(
        "x" * (MAX_VIEWABLE_FILE_BYTES + 1),
        encoding="utf-8",
    )
    with pytest.raises(AuditExplorerAccessError, match="size limit"):
        explorer.read_file(
            explorer_run_id=run.explorer_run_id,
            scope="input",
            relative_path="package_manifest.json",
        )


def test_explorer_rejects_concurrent_run(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    explorer = LocalAuditExplorer(
        repository_root=ROOT,
        output_root=_short_output_root(tmp_path),
    )
    started = threading.Event()
    release = threading.Event()
    first_errors: list[Exception] = []

    def blocked_benchmark(**_: object) -> dict[str, object]:
        started.set()
        release.wait(timeout=5)
        raise DevelopmentBenchmarkError("controlled test stop")

    monkeypatch.setattr(
        explorer_module,
        "run_development_benchmark",
        blocked_benchmark,
    )

    def first_request() -> None:
        try:
            explorer.run_scenario(CLEAN_SCENARIO_ID)
        except AuditExplorerError as exc:
            first_errors.append(exc)

    thread = threading.Thread(target=first_request)
    thread.start()
    assert started.wait(timeout=5)
    try:
        with pytest.raises(AuditExplorerBusyError):
            explorer.run_scenario(CLEAN_SCENARIO_ID)
    finally:
        release.set()
        thread.join(timeout=5)

    assert len(first_errors) == 1
    assert not thread.is_alive()


def test_server_is_loopback_only_and_serves_same_origin_api(
    tmp_path: Path,
) -> None:
    with pytest.raises(ValueError, match="under the repository runs"):
        LocalAuditExplorer(
            repository_root=ROOT,
            output_root=ROOT.parent / "mewa-explorer-outside-runs-test",
        )

    with pytest.raises(ValueError, match="must bind"):
        create_audit_explorer_server(
            repository_root=ROOT,
            output_root=_short_output_root(tmp_path),
            host="0.0.0.0",
            port=0,
        )

    server = create_audit_explorer_server(
        repository_root=ROOT,
        output_root=_short_output_root(tmp_path),
        host=DEFAULT_EXPLORER_HOST,
        port=0,
    )
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address
    try:
        connection = http.client.HTTPConnection(host, port, timeout=5)
        connection.request("GET", "/api/scenarios")
        response = connection.getresponse()
        payload = json.loads(response.read())
        assert response.status == 200
        assert len(payload["scenarios"]) == 5
        assert response.getheader("Cache-Control") == "no-store"
        assert response.getheader("X-Frame-Options") == "DENY"
        assert "frame-ancestors 'none'" in response.getheader(
            "Content-Security-Policy"
        )
        assert response.getheader("Access-Control-Allow-Origin") is None
        connection.close()

        connection = http.client.HTTPConnection(host, port, timeout=5)
        connection.putrequest("GET", "/api/scenarios", skip_host=True)
        connection.putheader("Host", "example.invalid")
        connection.endheaders()
        response = connection.getresponse()
        error = json.loads(response.read())
        assert response.status == 421
        assert error["error"] == "Misdirected Request"
        connection.close()

        connection = http.client.HTTPConnection(host, port, timeout=5)
        body = json.dumps({"scenario_id": "UNAUTHORIZED"})
        connection.request(
            "POST",
            "/api/audits",
            body=body,
            headers={"Content-Type": "application/json"},
        )
        response = connection.getresponse()
        error = json.loads(response.read())
        assert response.status == 400
        assert "unauthorized" in error["message"].lower()
        connection.close()

        connection = http.client.HTTPConnection(host, port, timeout=5)
        connection.request(
            "POST",
            "/api/audits",
            body="not-json",
            headers={"Content-Type": "text/plain"},
        )
        response = connection.getresponse()
        error = json.loads(response.read())
        assert response.status == 400
        assert "content-type" in error["message"].lower()
        connection.close()
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def test_static_application_has_no_inline_execution_surface(
    tmp_path: Path,
) -> None:
    server = create_audit_explorer_server(
        repository_root=ROOT,
        output_root=_short_output_root(tmp_path),
        port=0,
    )
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address
    try:
        connection = http.client.HTTPConnection(host, port, timeout=5)
        connection.request("GET", "/")
        response = connection.getresponse()
        body = response.read().decode("utf-8")
        assert response.status == 200
        assert "<script src=\"/app.js\" defer></script>" in body
        assert "<script>" not in body
        assert "Audit Explorer" in body
        connection.close()

        connection = http.client.HTTPConnection(host, port, timeout=5)
        connection.request("GET", "/app.js")
        response = connection.getresponse()
        script = response.read().decode("utf-8")
        assert response.status == 200
        assert "state.run.explorer_run_id !== runId" in script
        connection.close()
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)

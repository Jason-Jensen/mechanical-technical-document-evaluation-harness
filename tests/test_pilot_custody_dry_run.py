import json
from pathlib import Path
from typing import Any

import pytest

from scripts.run_pilot_custody_dry_run import (
    PilotCustodyDryRunError,
    _aggregate_inventory_sha256,
    _ensure_outside_repository,
    _ensure_separate_trees,
    _inventory,
    _validate_run_id,
    run_custody_dry_run,
)


class PassingHostProbe:
    def restrict_workspace(self, path: Path) -> dict[str, Any]:
        assert path.is_dir()
        return {"status": "pass", "detail": "Test ACL restricted."}

    def antivirus_status(self) -> dict[str, Any]:
        return {"status": "pass", "detail": "Test antivirus active."}

    def scan(self, path: Path) -> dict[str, Any]:
        assert path.is_dir()
        return {"status": "pass", "detail": "Test scan completed."}

    def storage_encryption(self, path: Path) -> dict[str, Any]:
        assert path.is_dir()
        return {"status": "pass", "detail": "Test storage encrypted."}


class FailingScanProbe(PassingHostProbe):
    def scan(self, path: Path) -> dict[str, Any]:
        assert path.is_dir()
        return {"status": "fail", "detail": "Injected scan failure."}


def test_workspace_must_be_outside_repository(tmp_path: Path) -> None:
    repository = tmp_path / "repo"
    repository.mkdir()

    with pytest.raises(
        PilotCustodyDryRunError,
        match="outside the repository",
    ):
        _ensure_outside_repository(repository / "runs", repository)


@pytest.mark.parametrize(
    "run_id",
    (
        "../CUSTODY-ESCAPE",
        "CUSTODY/path",
        "CUSTODY-..\\escape",
        "WRONG-PREFIX",
    ),
)
def test_run_id_rejects_unsafe_paths(run_id: str) -> None:
    with pytest.raises(PilotCustodyDryRunError, match="run ID"):
        _validate_run_id(run_id)


def test_workspace_and_evidence_trees_must_not_overlap(
    tmp_path: Path,
) -> None:
    workspace = tmp_path / "workspace" / "CUSTODY-TEST"

    with pytest.raises(PilotCustodyDryRunError, match="must not overlap"):
        _ensure_separate_trees(workspace, workspace / "evidence")


def test_existing_workspace_is_preserved(tmp_path: Path) -> None:
    repository = tmp_path / "repo"
    workspace_root = tmp_path / "external-workspace"
    existing_workspace = workspace_root / "CUSTODY-EXISTING"
    sentinel = existing_workspace / "sentinel.txt"
    repository.mkdir()
    existing_workspace.mkdir(parents=True)
    sentinel.write_text("preserve", encoding="utf-8")

    with pytest.raises(PilotCustodyDryRunError, match="Refusing to reuse"):
        run_custody_dry_run(
            workspace_root=workspace_root,
            evidence_root=repository / "runs",
            repository_root=repository,
            host_probe=PassingHostProbe(),
            run_id="CUSTODY-EXISTING",
        )

    assert sentinel.read_text(encoding="utf-8") == "preserve"


def test_inventory_uses_stable_posix_paths_and_hashes(tmp_path: Path) -> None:
    nested = tmp_path / "folder"
    nested.mkdir()
    (nested / "b.txt").write_text("b", encoding="utf-8")
    (tmp_path / "a.txt").write_text("a", encoding="utf-8")

    records = _inventory(tmp_path)

    assert [record["path"] for record in records] == [
        "a.txt",
        "folder/b.txt",
    ]
    assert _aggregate_inventory_sha256(records) == (
        _aggregate_inventory_sha256(_inventory(tmp_path))
    )


def test_dry_run_preserves_evidence_and_deletes_workspace(
    tmp_path: Path,
) -> None:
    repository = tmp_path / "repo"
    workspace_root = tmp_path / "external-workspace"
    evidence_root = repository / "runs"
    repository.mkdir()

    summary_path, summary = run_custody_dry_run(
        workspace_root=workspace_root,
        evidence_root=evidence_root,
        repository_root=repository,
        host_probe=PassingHostProbe(),
        run_id="CUSTODY-TEST-PASS",
    )

    assert summary["dry_run_status"] == "passed_with_holds"
    assert summary["provider_readiness"] == "not_ready"
    assert summary["client_or_protected_data_used"] is False
    assert summary["inventory"]["file_count"] == 2
    assert summary["inventory"]["readonly_execution_file_count"] == 2
    assert summary["controls"]["copy_integrity"]["status"] == "pass"
    assert summary["controls"]["workspace_deletion"]["status"] == "pass"
    assert not (workspace_root / "CUSTODY-TEST-PASS").exists()
    assert summary_path.is_file()
    assert summary_path.with_name("custody_report.md").is_file()
    assert json.loads(summary_path.read_text(encoding="utf-8")) == summary


def test_control_failure_is_preserved_without_leaving_workspace(
    tmp_path: Path,
) -> None:
    repository = tmp_path / "repo"
    workspace_root = tmp_path / "external-workspace"
    repository.mkdir()

    _, summary = run_custody_dry_run(
        workspace_root=workspace_root,
        evidence_root=repository / "runs",
        repository_root=repository,
        host_probe=FailingScanProbe(),
        run_id="CUSTODY-TEST-FAIL",
    )

    assert summary["dry_run_status"] == "failed_controls"
    assert summary["operational_failures"] == ["malware_scan"]
    assert summary["controls"]["workspace_deletion"]["status"] == "pass"
    assert not (workspace_root / "CUSTODY-TEST-FAIL").exists()

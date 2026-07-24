"""Exercise the controlled pilot custody process using synthetic data only."""

from __future__ import annotations

import argparse
import csv
import getpass
import hashlib
import json
import os
import platform
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Protocol
from uuid import uuid4


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_WORKSPACE_ROOT = Path(tempfile.gettempdir()) / "mewa-pilot-custody"
DEFAULT_EVIDENCE_ROOT = ROOT / "runs" / "p53-pilot-custody-dry-run"
RUN_ID_PATTERN = re.compile(r"CUSTODY-[A-Za-z0-9][A-Za-z0-9._-]{0,79}\Z")


class PilotCustodyDryRunError(RuntimeError):
    """Raised when the synthetic custody rehearsal cannot complete."""


class HostSecurityProbe(Protocol):
    """Host-specific controls used by the custody rehearsal."""

    def restrict_workspace(self, path: Path) -> dict[str, Any]:
        """Restrict access to the generated workspace."""

    def antivirus_status(self) -> dict[str, Any]:
        """Return the host antivirus status."""

    def scan(self, path: Path) -> dict[str, Any]:
        """Scan the generated incoming directory."""

    def storage_encryption(self, path: Path) -> dict[str, Any]:
        """Return evidence about encryption at rest."""


class LocalHostSecurityProbe:
    """Best-effort local probes with conservative unsupported states."""

    def restrict_workspace(self, path: Path) -> dict[str, Any]:
        if os.name != "nt":
            return {
                "status": "unavailable",
                "detail": "Private ACL rehearsal is currently implemented for Windows.",
            }

        sid_command = (
            "[System.Security.Principal.WindowsIdentity]::GetCurrent()"
            ".User.Value"
        )
        sid_result = _run_command(
            [
                "powershell.exe",
                "-NoProfile",
                "-NonInteractive",
                "-Command",
                sid_command,
            ]
        )
        if sid_result.returncode != 0 or not sid_result.stdout.strip():
            return {
                "status": "fail",
                "detail": "The current Windows user SID could not be resolved.",
                "diagnostic": _bounded_diagnostic(sid_result),
            }

        current_sid = sid_result.stdout.strip().splitlines()[-1]
        acl_result = _run_command(
            [
                "icacls.exe",
                str(path),
                "/inheritance:r",
                "/grant:r",
                f"*{current_sid}:(OI)(CI)F",
                "*S-1-5-18:(OI)(CI)F",
                "*S-1-5-32-544:(OI)(CI)F",
            ]
        )
        return {
            "status": "pass" if acl_result.returncode == 0 else "fail",
            "detail": (
                "Inheritance was removed and access was limited to the current "
                "user, SYSTEM, and local administrators."
                if acl_result.returncode == 0
                else "The generated workspace ACL could not be restricted."
            ),
            "diagnostic": _bounded_diagnostic(acl_result),
        }

    def antivirus_status(self) -> dict[str, Any]:
        if os.name != "nt":
            return {
                "status": "unavailable",
                "detail": "Microsoft Defender status is only queried on Windows.",
            }

        command = (
            "$s=Get-MpComputerStatus;"
            "[pscustomobject]@{"
            "AMServiceEnabled=$s.AMServiceEnabled;"
            "AntivirusEnabled=$s.AntivirusEnabled;"
            "RealTimeProtectionEnabled=$s.RealTimeProtectionEnabled;"
            "IoavProtectionEnabled=$s.IoavProtectionEnabled;"
            "NISEnabled=$s.NISEnabled;"
            "SignatureLastUpdated=[string]$s.AntivirusSignatureLastUpdated"
            "}|ConvertTo-Json -Compress"
        )
        result = _run_command(
            [
                "powershell.exe",
                "-NoProfile",
                "-NonInteractive",
                "-Command",
                command,
            ]
        )
        if result.returncode != 0:
            return {
                "status": "fail",
                "detail": "Microsoft Defender status could not be queried.",
                "diagnostic": _bounded_diagnostic(result),
            }

        try:
            observed = json.loads(result.stdout)
        except json.JSONDecodeError:
            return {
                "status": "fail",
                "detail": "Microsoft Defender returned unreadable status output.",
                "diagnostic": _bounded_diagnostic(result),
            }

        required = (
            "AMServiceEnabled",
            "AntivirusEnabled",
            "RealTimeProtectionEnabled",
            "IoavProtectionEnabled",
            "NISEnabled",
        )
        enabled = all(observed.get(key) is True for key in required)
        return {
            "status": "pass" if enabled else "fail",
            "detail": (
                "Microsoft Defender service, antivirus, real-time, downloaded-"
                "file, and network inspection protections are enabled."
                if enabled
                else "One or more required Microsoft Defender protections are off."
            ),
            "observed": observed,
        }

    def scan(self, path: Path) -> dict[str, Any]:
        if os.name != "nt":
            return {
                "status": "unavailable",
                "detail": "Microsoft Defender custom scan is only run on Windows.",
            }

        escaped_path = str(path).replace("'", "''")
        result = _run_command(
            [
                "powershell.exe",
                "-NoProfile",
                "-NonInteractive",
                "-Command",
                (
                    "Start-MpScan -ScanType CustomScan "
                    f"-ScanPath '{escaped_path}'"
                ),
            ],
            timeout=120,
        )
        return {
            "status": "pass" if result.returncode == 0 else "fail",
            "detail": (
                "Microsoft Defender completed a custom scan of the synthetic "
                "incoming directory."
                if result.returncode == 0
                else "Microsoft Defender did not complete the custom scan."
            ),
            "diagnostic": _bounded_diagnostic(result),
        }

    def storage_encryption(self, path: Path) -> dict[str, Any]:
        if os.name != "nt":
            return {
                "status": "unverified",
                "detail": "Storage encryption was not verified on this platform.",
            }

        drive = path.resolve().drive
        result = _run_command(["manage-bde.exe", "-status", drive])
        combined = f"{result.stdout}\n{result.stderr}".lower()
        protected = (
            result.returncode == 0
            and "protection status" in combined
            and "protection on" in combined
            and "percentage encrypted" in combined
            and re.search(
                r"percentage encrypted:\s*100(?:\.0+)?%",
                combined,
            )
            is not None
        )
        return {
            "status": "pass" if protected else "unverified",
            "detail": (
                "BitLocker reports full encryption with protection on."
                if protected
                else "Encryption at rest could not be verified with current access."
            ),
            "diagnostic": _bounded_diagnostic(result),
        }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Run a synthetic-only rehearsal of pilot workspace isolation, "
            "malware scanning, immutable copying, hashing, and deletion."
        )
    )
    parser.add_argument(
        "--workspace-root",
        type=Path,
        default=DEFAULT_WORKSPACE_ROOT,
        help="External temporary workspace root. It must be outside the repository.",
    )
    parser.add_argument(
        "--evidence-dir",
        type=Path,
        default=DEFAULT_EVIDENCE_ROOT,
        help="Directory for generated synthetic rehearsal evidence.",
    )
    args = parser.parse_args(argv)

    try:
        summary_path, summary = run_custody_dry_run(
            workspace_root=args.workspace_root,
            evidence_root=args.evidence_dir,
            repository_root=ROOT,
        )
    except PilotCustodyDryRunError as exc:
        print(f"FAIL pilot custody dry run: {exc}", file=sys.stderr)
        return 1

    print(
        f"{'PASS' if summary['dry_run_status'] == 'passed_with_holds' else 'FAIL'} "
        "pilot custody dry run | "
        f"provider_readiness={summary['provider_readiness']} | "
        f"holds={len(summary['readiness_holds'])} | "
        f"evidence={summary_path}"
    )
    return 0 if summary["dry_run_status"] == "passed_with_holds" else 1


def run_custody_dry_run(
    *,
    workspace_root: Path,
    evidence_root: Path,
    repository_root: Path,
    host_probe: HostSecurityProbe | None = None,
    run_id: str | None = None,
) -> tuple[Path, dict[str, Any]]:
    repository_root = repository_root.resolve()
    workspace_root = workspace_root.resolve()
    evidence_root = evidence_root.resolve()
    _ensure_outside_repository(workspace_root, repository_root)

    run_id = run_id or (
        datetime.now(timezone.utc).strftime("CUSTODY-%Y%m%dT%H%M%SZ-")
        + uuid4().hex[:8]
    )
    _validate_run_id(run_id)
    workspace = workspace_root / run_id
    incoming = workspace / "incoming"
    execution = workspace / "execution" / "package"
    evidence_dir = evidence_root / run_id
    _ensure_separate_trees(workspace, evidence_dir)
    if workspace.exists():
        raise PilotCustodyDryRunError(
            f"Refusing to reuse existing custody workspace: {workspace}"
        )
    try:
        evidence_dir.mkdir(parents=True, exist_ok=False)
    except FileExistsError as exc:
        raise PilotCustodyDryRunError(
            f"Refusing to overwrite existing custody evidence: {evidence_dir}"
        ) from exc
    summary_path = evidence_dir / "custody_summary.json"
    report_path = evidence_dir / "custody_report.md"
    probe = host_probe or LocalHostSecurityProbe()

    summary: dict[str, Any] = {
        "schema_version": "0.3.0",
        "run_id": run_id,
        "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
        "purpose": "Synthetic-only controlled pilot custody rehearsal.",
        "client_or_protected_data_used": False,
        "repository_input_used": False,
        "dry_run_status": "failed",
        "provider_readiness": "not_ready",
        "host": {
            "platform": platform.system(),
            "release": platform.release(),
            "python": platform.python_version(),
            "user": getpass.getuser(),
        },
        "boundaries": {
            "workspace_outside_repository": True,
            "semantic_evaluator_execution": False,
            "network_transfer": False,
            "client_artifact_access": False,
        },
    }

    operational_failures: list[str] = []
    workspace_created = False
    deletion: dict[str, Any] = {
        "status": "fail",
        "detail": "No workspace created by this run was available for deletion.",
        "logical_deletion_only": True,
        "physical_erasure_proven": False,
    }

    try:
        workspace.mkdir(parents=True, exist_ok=False)
        workspace_created = True
        acl = probe.restrict_workspace(workspace)
        if acl["status"] != "pass":
            operational_failures.append("private_workspace_acl")

        _write_synthetic_transfer(incoming)
        incoming_inventory = _inventory(incoming)
        antivirus = probe.antivirus_status()
        if antivirus["status"] != "pass":
            operational_failures.append("active_antivirus")
        malware_scan = probe.scan(incoming)
        if malware_scan["status"] != "pass":
            operational_failures.append("malware_scan")
        encryption = probe.storage_encryption(workspace)

        shutil.copytree(incoming, execution)
        readonly_file_count = _make_files_read_only(execution)
        execution_inventory = _inventory(execution)
        integrity_match = incoming_inventory == execution_inventory
        if not integrity_match:
            operational_failures.append("copy_integrity")

        summary.update(
            {
                "controls": {
                    "private_workspace_acl": acl,
                    "active_antivirus": antivirus,
                    "malware_scan": malware_scan,
                    "storage_encryption": encryption,
                    "copy_integrity": {
                        "status": "pass" if integrity_match else "fail",
                        "detail": (
                            "Incoming and read-only execution inventories match."
                            if integrity_match
                            else "Incoming and execution inventories differ."
                        ),
                    },
                    "approved_secure_transfer": {
                        "status": "not_configured",
                        "detail": (
                            "The rehearsal generated data locally and did not prove "
                            "an approved encrypted transfer channel."
                        ),
                    },
                    "backup_and_restore": {
                        "status": "not_tested",
                        "detail": "No approved encrypted backup was configured or tested.",
                    },
                    "incident_process": {
                        "status": "not_tested",
                        "detail": (
                            "No named client/provider incident contacts or notification "
                            "exercise were available."
                        ),
                    },
                },
                "inventory": {
                    "file_count": len(incoming_inventory),
                    "aggregate_sha256": _aggregate_inventory_sha256(
                        incoming_inventory
                    ),
                    "files": incoming_inventory,
                    "readonly_execution_file_count": readonly_file_count,
                },
            }
        )
    except Exception as exc:
        operational_failures.append("rehearsal_exception")
        summary["exception"] = f"{type(exc).__name__}: {exc}"
    finally:
        if workspace_created:
            try:
                _remove_tree(workspace)
                deleted = not workspace.exists()
                deletion = {
                    "status": "pass" if deleted else "fail",
                    "detail": (
                        "The generated incoming and execution workspaces no longer "
                        "exist."
                        if deleted
                        else "The generated workspace remains present."
                    ),
                    "logical_deletion_only": True,
                    "physical_erasure_proven": False,
                }
                if not deleted:
                    operational_failures.append("logical_deletion")
            except Exception as exc:
                operational_failures.append("logical_deletion")
                deletion = {
                    "status": "fail",
                    "detail": (
                        f"Workspace deletion raised {type(exc).__name__}: {exc}"
                    ),
                    "logical_deletion_only": True,
                    "physical_erasure_proven": False,
                }

    summary["controls"] = {
        **summary.get("controls", {}),
        "workspace_deletion": deletion,
    }
    summary["operational_failures"] = sorted(set(operational_failures))
    summary["readiness_holds"] = [
        "PE-02 professional-practice classification",
        "PE-03 licence, business, permit, and responsible-member position",
        "PE-04 insurance and contractual liability",
        "PE-05 competent review and approval of agreements",
        "PE-06 named security, incident, and custody roles",
        "PE-07 approved encrypted transfer and verified encrypted storage",
        "PE-07 tested backup, restoration, retention, and deletion process",
        "CR-01 through CR-10 named candidate and rights qualification",
        "TF-01 through TF-10 named candidate technical fit",
    ]
    summary["dry_run_status"] = (
        "passed_with_holds" if not operational_failures else "failed_controls"
    )

    _write_json(summary_path, summary)
    report_path.write_text(
        _render_markdown(summary),
        encoding="utf-8",
        newline="\n",
    )
    return summary_path, summary


def _ensure_outside_repository(path: Path, repository_root: Path) -> None:
    if path == repository_root or path.is_relative_to(repository_root):
        raise PilotCustodyDryRunError(
            "The custody workspace must be outside the repository."
        )


def _validate_run_id(run_id: str) -> None:
    if RUN_ID_PATTERN.fullmatch(run_id) is None:
        raise PilotCustodyDryRunError(
            "The custody run ID must start with 'CUSTODY-' and contain only "
            "letters, numbers, periods, underscores, or hyphens."
        )


def _ensure_separate_trees(workspace: Path, evidence_dir: Path) -> None:
    resolved_workspace = workspace.resolve()
    resolved_evidence = evidence_dir.resolve()
    if (
        resolved_workspace == resolved_evidence
        or resolved_workspace.is_relative_to(resolved_evidence)
        or resolved_evidence.is_relative_to(resolved_workspace)
    ):
        raise PilotCustodyDryRunError(
            "The custody workspace and preserved evidence directories must not "
            "overlap."
        )


def _write_synthetic_transfer(incoming: Path) -> None:
    incoming.mkdir(parents=True, exist_ok=False)
    _write_json(
        incoming / "package_manifest.json",
        {
            "schema_version": "0.3.0",
            "package_id": "SYNTHETIC-PILOT-CUSTODY",
            "revision": "A",
            "synthetic": True,
        },
    )
    with (incoming / "drawing_register.csv").open(
        "w",
        encoding="utf-8",
        newline="",
    ) as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(("drawing_id", "revision"))
        writer.writerow(("DRY-001", "A"))


def _inventory(root: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for path in sorted(
        (candidate for candidate in root.rglob("*") if candidate.is_file()),
        key=lambda candidate: candidate.relative_to(root).as_posix().encode(
            "utf-8"
        ),
    ):
        relative_path = path.relative_to(root).as_posix()
        records.append(
            {
                "path": relative_path,
                "bytes": path.stat().st_size,
                "sha256": _file_sha256(path),
            }
        )
    return records


def _aggregate_inventory_sha256(records: list[dict[str, Any]]) -> str:
    encoded = json.dumps(
        records,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _make_files_read_only(root: Path) -> int:
    count = 0
    for path in root.rglob("*"):
        if path.is_file():
            path.chmod(stat.S_IREAD)
            count += 1
    return count


def _remove_tree(path: Path) -> None:
    if not path.exists():
        return

    def clear_readonly(
        _function: Any,
        failed_path: str,
        _excinfo: Any,
    ) -> None:
        target = Path(failed_path)
        target.chmod(stat.S_IWRITE)
        if target.is_dir():
            target.rmdir()
        else:
            target.unlink()

    shutil.rmtree(path, onexc=clear_readonly)


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def _file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _run_command(
    command: list[str],
    *,
    timeout: int = 30,
) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False,
            timeout=timeout,
        )
    except (FileNotFoundError, subprocess.TimeoutExpired) as exc:
        return subprocess.CompletedProcess(
            command,
            returncode=127,
            stdout="",
            stderr=f"{type(exc).__name__}: {exc}",
        )


def _bounded_diagnostic(
    result: subprocess.CompletedProcess[str],
) -> dict[str, Any]:
    return {
        "returncode": result.returncode,
        "stdout": result.stdout.strip()[-500:],
        "stderr": result.stderr.strip()[-500:],
    }


def _render_markdown(summary: dict[str, Any]) -> str:
    controls = summary["controls"]
    rows = [
        (
            control_id,
            value["status"],
            value["detail"],
        )
        for control_id, value in controls.items()
    ]
    lines = [
        "# P5.3 Synthetic Pilot Custody Dry Run",
        "",
        f"- Run ID: `{summary['run_id']}`",
        f"- Dry-run status: `{summary['dry_run_status']}`",
        f"- Provider readiness: `{summary['provider_readiness']}`",
        "- Client or protected data used: `false`",
        "- Semantic evaluator execution: `false`",
        "",
        "## Control Results",
        "",
        "| Control | Status | Evidence |",
        "| --- | --- | --- |",
    ]
    lines.extend(
        f"| `{control_id}` | `{status}` | {detail} |"
        for control_id, status, detail in rows
    )
    lines.extend(
        [
            "",
            "## Readiness Holds",
            "",
            *(
                f"- {hold}"
                for hold in summary["readiness_holds"]
            ),
            "",
            "This rehearsal proves only the recorded synthetic custody "
            "mechanics. It does not authorize client artifact access or claim "
            "legal, privacy, security, or professional-practice compliance.",
            "",
        ]
    )
    return "\n".join(lines)


if __name__ == "__main__":
    sys.exit(main())

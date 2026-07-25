"""Loopback-only presentation adapter for the accepted package audit."""

from __future__ import annotations

import hashlib
import json
import re
import threading
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path, PurePosixPath
from typing import Any, Mapping, Sequence, cast
from urllib.parse import parse_qs, unquote, urlsplit
from uuid import uuid4

from mech_eval_harness.package_assurance.development_benchmark import (
    DevelopmentBenchmarkError,
    run_development_benchmark,
)
from mech_eval_harness.package_assurance.publication import (
    AUDIT_PACKAGE_OUTPUT_FILENAMES,
)
from mech_eval_harness.package_assurance.terminal_demo import TERMINAL_DEMO_CASES


AUDIT_EXPLORER_VERSION = "0.3.0"
AUDIT_EXPLORER_ID = "P5.4-LOCAL-AUDIT-EXPLORER-1"
AUDIT_EXPLORER_AUTHORITY = "D-125"
DEFAULT_EXPLORER_HOST = "127.0.0.1"
DEFAULT_EXPLORER_PORT = 8765
DEFAULT_EXPLORER_OUTPUT_ROOT = Path("runs/package-assurance-audit-explorer")
MAX_REQUEST_BYTES = 4096
MAX_VIEWABLE_FILE_BYTES = 1_000_000

_INPUT_SUFFIXES = frozenset({".csv", ".json", ".md", ".txt"})
_OUTPUT_SUFFIXES = frozenset({".csv", ".json", ".md"})
_DENIED_PATH_PARTS = frozenset(
    {
        ".git",
        "expected",
        "golden",
        "held_out",
        "oracle",
        "oracles",
        "protected",
    }
)
_EXPLORER_RUN_ID_PATTERN = re.compile(
    r"^EXP-\d{8}T\d{12}Z-[0-9a-f]{8}$"
)
_STATIC_FILES = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/index.html": ("index.html", "text/html; charset=utf-8"),
    "/styles.css": ("styles.css", "text/css; charset=utf-8"),
    "/app.js": ("app.js", "text/javascript; charset=utf-8"),
}
_SECURITY_HEADERS = {
    "Cache-Control": "no-store",
    "Content-Security-Policy": (
        "default-src 'self'; base-uri 'none'; connect-src 'self'; "
        "font-src 'self'; form-action 'none'; frame-ancestors 'none'; "
        "img-src 'self' data:; object-src 'none'; script-src 'self'; "
        "style-src 'self'"
    ),
    "Cross-Origin-Opener-Policy": "same-origin",
    "Referrer-Policy": "no-referrer",
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
}


class AuditExplorerError(RuntimeError):
    """Base error for the bounded local explorer."""


class AuditExplorerBusyError(AuditExplorerError):
    """Raised when a second audit is requested while one is running."""


class AuditExplorerAccessError(AuditExplorerError):
    """Raised when a requested evidence file is outside the registered run."""


class AuditExplorerNotFoundError(AuditExplorerError):
    """Raised when a requested run is not registered in this process."""


@dataclass(frozen=True)
class ExplorerScenario:
    """One fixed P5.1 scenario exposed by the local adapter."""

    scenario_id: str
    display_name: str
    review_question: str
    state_reason: str

    def to_dict(self) -> dict[str, str]:
        return {
            "scenario_id": self.scenario_id,
            "display_name": self.display_name,
            "review_question": self.review_question,
            "state_reason": self.state_reason,
        }


@dataclass(frozen=True)
class ExplorerFile:
    """One explicitly registered, viewable evidence file."""

    relative_path: str
    absolute_path: Path
    registered_root: Path
    size_bytes: int
    media_type: str
    sha256: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "path": self.relative_path,
            "size_bytes": self.size_bytes,
            "media_type": self.media_type,
            "sha256": self.sha256,
        }


@dataclass(frozen=True)
class ExplorerRun:
    """One newly generated scenario run registered for read-only browsing."""

    explorer_run_id: str
    created_at: str
    scenario: ExplorerScenario
    evaluator_commit: str
    result: Mapping[str, Any]
    scenario_report: Mapping[str, Any]
    input_files: Mapping[str, ExplorerFile]
    output_files: Mapping[str, ExplorerFile]

    def to_dict(self) -> dict[str, Any]:
        gate_results = _mapping_list(self.result.get("gate_results"))
        relationship_results = _mapping_list(
            self.result.get("relationship_results")
        )
        findings = _mapping_list(self.result.get("findings"))
        versions = _mapping(self.result.get("versions"))
        run_metadata = _mapping(self.result.get("run_metadata"))
        checks = _mapping(self.scenario_report.get("checks"))
        return {
            "explorer_run_id": self.explorer_run_id,
            "created_at": self.created_at,
            "scenario": self.scenario.to_dict(),
            "summary": {
                "audit_run_id": self.result.get("run_id"),
                "package_id": self.result.get("package_id"),
                "package_state": self.result.get("package_state"),
                "release_hold": self.result.get("release_hold"),
                "blocking_states": list(
                    _string_sequence(self.result.get("blocking_states"))
                ),
                "finding_count": len(findings),
                "gate_status_counts": dict(
                    sorted(_status_counts(gate_results).items())
                ),
                "check_status_counts": dict(
                    sorted(_status_counts(relationship_results).items())
                ),
                "evaluator_version": versions.get("evaluator"),
                "router_version": versions.get("router"),
                "result_schema_version": versions.get(
                    "package_result_schema"
                ),
                "workflow_contract_version": versions.get(
                    "workflow_contract"
                ),
                "evaluator_commit": self.evaluator_commit,
                "started_at": run_metadata.get("started_at"),
                "completed_at": run_metadata.get("completed_at"),
                "duration_ms": run_metadata.get("duration_ms"),
                "repeatability": (
                    "exact_2_of_2"
                    if checks.get("repetitions_identical") is True
                    else "mismatch"
                ),
                "oracle_comparison": (
                    "exact_match"
                    if checks.get("exact_oracle_matches") is True
                    else "mismatch"
                ),
            },
            "controls": {
                "gates": gate_results,
                "relationship_checks": relationship_results,
            },
            "findings": findings,
            "files": {
                "inputs": [
                    item.to_dict()
                    for item in sorted(
                        self.input_files.values(),
                        key=lambda item: item.relative_path,
                    )
                ],
                "outputs": [
                    item.to_dict()
                    for item in sorted(
                        self.output_files.values(),
                        key=lambda item: item.relative_path,
                    )
                ],
            },
            "boundary": _boundary(),
        }


class LocalAuditExplorer:
    """Run and register fixed synthetic audits without accepting paths."""

    def __init__(self, *, repository_root: Path, output_root: Path) -> None:
        self.repository_root = repository_root.resolve()
        self.output_root = output_root.resolve()
        self._scenarios = tuple(
            ExplorerScenario(
                scenario_id=case.scenario_id,
                display_name=case.display_name,
                review_question=case.review_question,
                state_reason=case.state_reason,
            )
            for case in TERMINAL_DEMO_CASES
        )
        self._scenario_by_id = {
            scenario.scenario_id: scenario for scenario in self._scenarios
        }
        self._runs: dict[str, ExplorerRun] = {}
        self._run_lock = threading.Lock()
        self._registry_lock = threading.RLock()
        self._validate_roots()

    def catalog(self) -> dict[str, Any]:
        """Return the fixed scenario catalog and product boundary."""

        return {
            "explorer_id": AUDIT_EXPLORER_ID,
            "version": AUDIT_EXPLORER_VERSION,
            "authority_decision_id": AUDIT_EXPLORER_AUTHORITY,
            "scenarios": [
                scenario.to_dict() for scenario in self._scenarios
            ],
            "boundary": _boundary(),
        }

    def run_scenario(self, scenario_id: str) -> ExplorerRun:
        """Run one fixed scenario twice and register its first audit output."""

        scenario = self._scenario_by_id.get(scenario_id)
        if scenario is None:
            raise ValueError("Unknown or unauthorized scenario_id.")
        if not self._run_lock.acquire(blocking=False):
            raise AuditExplorerBusyError(
                "Another local audit is already running."
            )

        try:
            explorer_run_id = _new_explorer_run_id()
            evidence_root = self.output_root / explorer_run_id
            report = run_development_benchmark(
                repository_root=self.repository_root,
                output_root=evidence_root,
                compare_oracles=True,
                selected_scenario_ids=(scenario_id,),
            )
            run = self._register_completed_run(
                explorer_run_id=explorer_run_id,
                scenario=scenario,
                evidence_root=evidence_root,
                report=report,
            )
            with self._registry_lock:
                self._runs[explorer_run_id] = run
            return run
        except (DevelopmentBenchmarkError, OSError) as exc:
            raise AuditExplorerError(
                f"Local audit execution failed: {type(exc).__name__}"
            ) from exc
        finally:
            self._run_lock.release()

    def get_run(self, explorer_run_id: str) -> ExplorerRun:
        """Return one run created during this server process."""

        if not _EXPLORER_RUN_ID_PATTERN.fullmatch(explorer_run_id):
            raise AuditExplorerNotFoundError("Explorer run was not found.")
        with self._registry_lock:
            run = self._runs.get(explorer_run_id)
        if run is None:
            raise AuditExplorerNotFoundError("Explorer run was not found.")
        return run

    def read_file(
        self,
        *,
        explorer_run_id: str,
        scope: str,
        relative_path: str,
    ) -> dict[str, Any]:
        """Read only a file registered to a newly generated run."""

        run = self.get_run(explorer_run_id)
        if scope == "input":
            registry = run.input_files
        elif scope == "output":
            registry = run.output_files
        else:
            raise AuditExplorerAccessError("File scope is not permitted.")

        normalized = _normalize_relative_path(relative_path)
        item = registry.get(normalized)
        if item is None:
            raise AuditExplorerAccessError(
                "File is not registered for this explorer run."
            )
        if item.absolute_path.is_symlink():
            raise AuditExplorerAccessError(
                "Registered file became a symbolic link."
            )
        current_path = item.absolute_path.resolve()
        if (
            current_path != item.absolute_path
            or not _is_relative_to(current_path, item.registered_root)
            or not current_path.is_file()
        ):
            raise AuditExplorerAccessError(
                "Registered file no longer belongs to its evidence root."
            )
        data = current_path.read_bytes()
        if len(data) > MAX_VIEWABLE_FILE_BYTES:
            raise AuditExplorerAccessError(
                "File exceeds the local viewer size limit."
            )
        digest = hashlib.sha256(data).hexdigest()
        if len(data) != item.size_bytes or digest != item.sha256:
            raise AuditExplorerAccessError(
                "Registered file changed after the audit completed."
            )
        try:
            content = data.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise AuditExplorerAccessError(
                "File is not viewable UTF-8 text."
            ) from exc
        return {
            **item.to_dict(),
            "scope": scope,
            "content": content,
        }

    def _validate_roots(self) -> None:
        if not self.repository_root.is_dir():
            raise ValueError("repository_root must be an existing directory.")
        runs_root = (self.repository_root / "runs").resolve()
        if not _is_relative_to(self.output_root, runs_root):
            raise ValueError(
                "Explorer output_root must remain under the repository runs directory."
            )

    def _register_completed_run(
        self,
        *,
        explorer_run_id: str,
        scenario: ExplorerScenario,
        evidence_root: Path,
        report: Mapping[str, Any],
    ) -> ExplorerRun:
        if report.get("split") != "development":
            raise AuditExplorerError(
                "Explorer execution did not use the development split."
            )
        if report.get("acceptance_claim_eligible") is not False:
            raise AuditExplorerError(
                "Explorer subset cannot create a benchmark acceptance claim."
            )
        raw_scenarios = report.get("scenarios")
        if not isinstance(raw_scenarios, list) or len(raw_scenarios) != 1:
            raise AuditExplorerError(
                "Explorer execution returned an unexpected scenario set."
            )
        scenario_report = _mapping(raw_scenarios[0])
        if (
            scenario_report.get("scenario_id") != scenario.scenario_id
            or scenario_report.get("passed") is not True
        ):
            raise AuditExplorerError(
                "Explorer scenario did not match its reviewed outcome."
            )
        checks = _mapping(scenario_report.get("checks"))
        if checks.get("producer_hidden_assets_excluded") is not True:
            raise AuditExplorerError(
                "Producer-hidden assets entered the staged package."
            )
        raw_runs = scenario_report.get("runs")
        if not isinstance(raw_runs, list) or len(raw_runs) != 2:
            raise AuditExplorerError(
                "Explorer scenario did not preserve two audit repetitions."
            )
        first_run = _mapping(raw_runs[0])
        run_directory_value = first_run.get("run_directory")
        if not isinstance(run_directory_value, str):
            raise AuditExplorerError(
                "Explorer scenario omitted its run directory."
            )

        scenario_root = evidence_root / "scenarios" / scenario.scenario_id
        package_root = (scenario_root / "package").resolve()
        run_directory = _resolve_registered_path(
            evidence_root.resolve(),
            run_directory_value,
        )
        result_path = run_directory / "package_result.json"
        result = _read_json_mapping(result_path)
        input_files = _register_files(
            root=package_root,
            allowed_suffixes=_INPUT_SUFFIXES,
        )
        output_files = _register_output_files(run_directory)
        return ExplorerRun(
            explorer_run_id=explorer_run_id,
            created_at=datetime.now(timezone.utc).isoformat(),
            scenario=scenario,
            evaluator_commit=str(report.get("evaluator_commit", "unavailable")),
            result=result,
            scenario_report=scenario_report,
            input_files=input_files,
            output_files=output_files,
        )


class AuditExplorerHTTPServer(ThreadingHTTPServer):
    """Threaded local server carrying its bounded explorer service."""

    daemon_threads = True
    allow_reuse_address = True

    def __init__(
        self,
        server_address: tuple[str, int],
        service: LocalAuditExplorer,
        static_root: Path,
    ) -> None:
        self.explorer_service = service
        self.static_root = static_root.resolve()
        super().__init__(server_address, AuditExplorerRequestHandler)


class AuditExplorerRequestHandler(BaseHTTPRequestHandler):
    """Serve static UI files and a minimal same-origin JSON API."""

    protocol_version = "HTTP/1.1"
    server_version = "MEWA-Audit-Explorer/0.3"
    sys_version = ""

    def do_GET(self) -> None:  # noqa: N802
        if not self._host_is_allowed():
            self._send_error(
                HTTPStatus.MISDIRECTED_REQUEST,
                "Request host is not permitted.",
            )
            return

        parsed = urlsplit(self.path)
        if parsed.path in _STATIC_FILES and not parsed.query:
            self._send_static(parsed.path)
            return
        if parsed.path == "/api/scenarios" and not parsed.query:
            self._send_json(
                HTTPStatus.OK,
                self._service.catalog(),
            )
            return

        run_match = re.fullmatch(
            r"/api/runs/([^/]+)(/file)?",
            parsed.path,
        )
        if run_match:
            explorer_run_id = unquote(run_match.group(1))
            try:
                if run_match.group(2):
                    query = parse_qs(
                        parsed.query,
                        keep_blank_values=True,
                        strict_parsing=True,
                    )
                    if set(query) != {"scope", "path"}:
                        raise ValueError(
                            "File request requires scope and path only."
                        )
                    scope = _single_query_value(query, "scope")
                    relative_path = _single_query_value(query, "path")
                    payload = self._service.read_file(
                        explorer_run_id=explorer_run_id,
                        scope=scope,
                        relative_path=relative_path,
                    )
                elif parsed.query:
                    raise ValueError(
                        "Run request does not accept query parameters."
                    )
                else:
                    payload = self._service.get_run(
                        explorer_run_id
                    ).to_dict()
            except ValueError as exc:
                self._send_error(HTTPStatus.BAD_REQUEST, str(exc))
            except AuditExplorerNotFoundError as exc:
                self._send_error(HTTPStatus.NOT_FOUND, str(exc))
            except AuditExplorerAccessError as exc:
                self._send_error(HTTPStatus.FORBIDDEN, str(exc))
            else:
                self._send_json(HTTPStatus.OK, payload)
            return

        self._send_error(HTTPStatus.NOT_FOUND, "Resource was not found.")

    def do_POST(self) -> None:  # noqa: N802
        if not self._host_is_allowed():
            self._send_error(
                HTTPStatus.MISDIRECTED_REQUEST,
                "Request host is not permitted.",
            )
            return
        parsed = urlsplit(self.path)
        if parsed.path != "/api/audits" or parsed.query:
            self._send_error(HTTPStatus.NOT_FOUND, "Resource was not found.")
            return
        try:
            payload = self._read_json_body()
            if set(payload) != {"scenario_id"}:
                raise ValueError(
                    "Request body must contain scenario_id only."
                )
            scenario_id = payload.get("scenario_id")
            if not isinstance(scenario_id, str) or not scenario_id:
                raise ValueError("scenario_id must be a non-empty string.")
            run = self._service.run_scenario(scenario_id)
        except ValueError as exc:
            self._send_error(HTTPStatus.BAD_REQUEST, str(exc))
        except AuditExplorerBusyError as exc:
            self._send_error(HTTPStatus.CONFLICT, str(exc))
        except AuditExplorerError:
            self._send_error(
                HTTPStatus.INTERNAL_SERVER_ERROR,
                "Local audit execution failed. Review the server terminal.",
            )
        else:
            self._send_json(HTTPStatus.CREATED, run.to_dict())

    def do_OPTIONS(self) -> None:  # noqa: N802
        self._send_error(
            HTTPStatus.METHOD_NOT_ALLOWED,
            "Cross-origin requests are not supported.",
        )

    def log_message(self, format: str, *args: object) -> None:
        message = format % args
        print(f"[audit-explorer] {self.address_string()} {message}")

    @property
    def _service(self) -> LocalAuditExplorer:
        server = cast(AuditExplorerHTTPServer, self.server)
        return server.explorer_service

    def _host_is_allowed(self) -> bool:
        host = self.headers.get("Host", "")
        return _is_allowed_host_header(host)

    def _read_json_body(self) -> dict[str, Any]:
        media_type = self.headers.get("Content-Type", "").split(";", 1)[0]
        if media_type.strip().lower() != "application/json":
            raise ValueError("Content-Type must be application/json.")
        raw_length = self.headers.get("Content-Length")
        if raw_length is None:
            raise ValueError("Content-Length is required.")
        try:
            length = int(raw_length)
        except ValueError as exc:
            raise ValueError("Content-Length must be numeric.") from exc
        if length < 1 or length > MAX_REQUEST_BYTES:
            raise ValueError("Request body size is not permitted.")
        data = self.rfile.read(length)
        try:
            value = json.loads(data.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ValueError("Request body must be valid UTF-8 JSON.") from exc
        if not isinstance(value, dict):
            raise ValueError("Request body must be a JSON object.")
        return value

    def _send_static(self, request_path: str) -> None:
        server = cast(AuditExplorerHTTPServer, self.server)
        filename, media_type = _STATIC_FILES[request_path]
        path = (server.static_root / filename).resolve()
        if path.parent != server.static_root or not path.is_file():
            self._send_error(
                HTTPStatus.NOT_FOUND,
                "Static resource was not found.",
            )
            return
        body = path.read_bytes()
        self._send_bytes(HTTPStatus.OK, body, media_type)

    def _send_json(
        self,
        status: HTTPStatus,
        payload: Mapping[str, Any],
    ) -> None:
        body = json.dumps(
            payload,
            ensure_ascii=True,
            allow_nan=False,
            separators=(",", ":"),
        ).encode("ascii")
        self._send_bytes(status, body, "application/json; charset=utf-8")

    def _send_error(self, status: HTTPStatus, message: str) -> None:
        self._send_json(
            status,
            {
                "error": status.phrase,
                "message": message,
            },
        )

    def _send_bytes(
        self,
        status: HTTPStatus,
        body: bytes,
        media_type: str,
    ) -> None:
        self.send_response(status)
        self.send_header("Content-Type", media_type)
        self.send_header("Content-Length", str(len(body)))
        for name, value in _SECURITY_HEADERS.items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)


def create_audit_explorer_server(
    *,
    repository_root: Path,
    output_root: Path,
    host: str = DEFAULT_EXPLORER_HOST,
    port: int = DEFAULT_EXPLORER_PORT,
) -> AuditExplorerHTTPServer:
    """Create a loopback-only local explorer server."""

    if host != DEFAULT_EXPLORER_HOST:
        raise ValueError(
            f"Audit Explorer must bind to {DEFAULT_EXPLORER_HOST}."
        )
    if not 0 <= port <= 65535:
        raise ValueError("port must be between 0 and 65535.")
    service = LocalAuditExplorer(
        repository_root=repository_root,
        output_root=output_root,
    )
    static_root = Path(__file__).with_name("explorer_static")
    if not static_root.is_dir():
        raise AuditExplorerError("Explorer static assets are missing.")
    return AuditExplorerHTTPServer((host, port), service, static_root)


def _new_explorer_run_id() -> str:
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    return f"EXP-{timestamp}-{uuid4().hex[:8]}"


def _boundary() -> dict[str, Any]:
    return {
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


def _register_files(
    *,
    root: Path,
    allowed_suffixes: frozenset[str],
) -> dict[str, ExplorerFile]:
    root = root.resolve()
    if not root.is_dir():
        raise AuditExplorerError("Registered evidence root is missing.")
    registered: dict[str, ExplorerFile] = {}
    for path in sorted(
        (candidate for candidate in root.rglob("*") if candidate.is_file()),
        key=lambda candidate: candidate.relative_to(root).as_posix(),
    ):
        resolved = path.resolve()
        if not _is_relative_to(resolved, root):
            raise AuditExplorerError(
                "Registered evidence resolved outside its run."
            )
        relative_path = resolved.relative_to(root).as_posix()
        normalized = _normalize_relative_path(relative_path)
        if resolved.suffix.lower() not in allowed_suffixes:
            raise AuditExplorerError(
                "Staged package contains an unsupported viewer file type."
            )
        size = resolved.stat().st_size
        if size > MAX_VIEWABLE_FILE_BYTES:
            raise AuditExplorerError(
                "Staged package contains a file above the viewer size limit."
            )
        digest = hashlib.sha256(resolved.read_bytes()).hexdigest()
        registered[normalized] = ExplorerFile(
            relative_path=normalized,
            absolute_path=resolved,
            registered_root=root,
            size_bytes=size,
            media_type=_media_type(resolved),
            sha256=digest,
        )
    if not registered:
        raise AuditExplorerError("Registered evidence root contains no files.")
    return registered


def _register_output_files(root: Path) -> dict[str, ExplorerFile]:
    root = root.resolve()
    actual_names = tuple(
        sorted(path.name for path in root.iterdir() if path.is_file())
    )
    if actual_names != tuple(sorted(AUDIT_PACKAGE_OUTPUT_FILENAMES)):
        raise AuditExplorerError(
            "Audit run does not contain exactly the four accepted outputs."
        )
    registered = _register_files(
        root=root,
        allowed_suffixes=_OUTPUT_SUFFIXES,
    )
    if set(registered) != set(AUDIT_PACKAGE_OUTPUT_FILENAMES):
        raise AuditExplorerError(
            "Audit output registry differs from the accepted output set."
        )
    return registered


def _normalize_relative_path(value: str) -> str:
    if not isinstance(value, str) or not value:
        raise AuditExplorerAccessError(
            "A non-empty repository-relative path is required."
        )
    if "\\" in value:
        raise AuditExplorerAccessError("Evidence paths must use POSIX separators.")
    candidate = PurePosixPath(value)
    if candidate.is_absolute() or any(
        part in {"", ".", ".."} for part in candidate.parts
    ):
        raise AuditExplorerAccessError("Evidence path is not permitted.")
    if any(part.lower() in _DENIED_PATH_PARTS for part in candidate.parts):
        raise AuditExplorerAccessError("Evidence path is protected.")
    return candidate.as_posix()


def _resolve_registered_path(root: Path, value: str) -> Path:
    normalized = _normalize_relative_path(value)
    resolved = (root / Path(*PurePosixPath(normalized).parts)).resolve()
    if not _is_relative_to(resolved, root):
        raise AuditExplorerAccessError("Evidence path left its registered run.")
    return resolved


def _read_json_mapping(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise AuditExplorerError(
            "Published package result could not be read."
        ) from exc
    if not isinstance(value, dict):
        raise AuditExplorerError("Published package result is not an object.")
    return value


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _mapping_list(value: Any) -> list[Mapping[str, Any]]:
    if not isinstance(value, Sequence) or isinstance(value, (str, bytes)):
        return []
    return [item for item in value if isinstance(item, Mapping)]


def _string_sequence(value: Any) -> tuple[str, ...]:
    if not isinstance(value, Sequence) or isinstance(value, (str, bytes)):
        return ()
    return tuple(item for item in value if isinstance(item, str))


def _status_counts(
    results: Sequence[Mapping[str, Any]],
) -> Counter[str]:
    return Counter(
        str(result.get("status", "unknown")) for result in results
    )


def _single_query_value(
    query: Mapping[str, list[str]],
    name: str,
) -> str:
    values = query.get(name)
    if values is None or len(values) != 1 or not values[0]:
        raise ValueError(f"Query parameter {name} must occur exactly once.")
    return values[0]


def _is_allowed_host_header(value: str) -> bool:
    host = value.strip().lower()
    if not host:
        return False
    if host in {"127.0.0.1", "localhost"}:
        return True
    name, separator, port = host.rpartition(":")
    return (
        separator == ":"
        and name in {"127.0.0.1", "localhost"}
        and port.isdigit()
        and 0 <= int(port) <= 65535
    )


def _media_type(path: Path) -> str:
    suffix = path.suffix.lower()
    return {
        ".csv": "text/csv",
        ".json": "application/json",
        ".md": "text/markdown",
        ".txt": "text/plain",
    }.get(suffix, "text/plain")


def _is_relative_to(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
    except ValueError:
        return False
    return True

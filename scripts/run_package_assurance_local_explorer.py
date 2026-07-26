"""Launch the loopback-only P5.4 package assurance Audit Explorer."""

from __future__ import annotations

import argparse
import sys
import webbrowser
from pathlib import Path

from mech_eval_harness.package_assurance.explorer import (
    DEFAULT_EXPLORER_HOST,
    DEFAULT_EXPLORER_OUTPUT_ROOT,
    DEFAULT_EXPLORER_PORT,
    AuditExplorerError,
    create_audit_explorer_server,
)


ROOT = Path(__file__).resolve().parents[1]


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Launch the local, synthetic-only Mechanical Package Audit Explorer."
        )
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="Repository root. Defaults to the script's repository.",
    )
    parser.add_argument(
        "--output-root",
        type=Path,
        default=ROOT / DEFAULT_EXPLORER_OUTPUT_ROOT,
        help="Parent directory for new immutable explorer evidence.",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=DEFAULT_EXPLORER_PORT,
        help="Loopback port. Use 0 to select an available port.",
    )
    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="Do not open the local URL in the default browser.",
    )
    return parser.parse_args()


def main() -> int:
    args = _parse_args()
    try:
        server = create_audit_explorer_server(
            repository_root=args.root,
            output_root=args.output_root,
            host=DEFAULT_EXPLORER_HOST,
            port=args.port,
        )
    except (AuditExplorerError, OSError, ValueError) as exc:
        print(f"EXPLORER ERROR: {exc}", file=sys.stderr)
        return 2

    host, port = server.server_address
    url = f"http://{host}:{port}/"
    print("MECHANICAL PACKAGE ASSURANCE - LOCAL AUDIT EXPLORER")
    print("Development and synthetic evidence only | Not engineering sign-off")
    print(f"URL: {url}")
    print(f"EVIDENCE ROOT: {args.output_root.resolve()}")
    print("Press Ctrl+C to stop the local server.")
    if not args.no_browser:
        webbrowser.open(url)

    try:
        server.serve_forever(poll_interval=0.25)
    except KeyboardInterrupt:
        print("\nStopping Audit Explorer.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

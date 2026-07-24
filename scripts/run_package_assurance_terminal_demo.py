"""Run the P5.1 terminal-first package assurance demonstration."""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

from mech_eval_harness.package_assurance.terminal_demo import (
    TERMINAL_DEMO_REPORT_JSON,
    TERMINAL_DEMO_REPORT_MARKDOWN,
    TerminalDemoError,
    render_terminal_summary,
    run_terminal_demo,
    terminal_demo_exit_code,
)


ROOT = Path(__file__).resolve().parents[1]


def _parse_args() -> argparse.Namespace:
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    parser = argparse.ArgumentParser(
        description=(
            "Run one clean structured package and four realistic synthetic "
            "faults twice, then write evidence-linked terminal-demo reports."
        )
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="Repository root. Defaults to the script's repository.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "runs/package-assurance-terminal-demo" / timestamp,
        help="New output directory. Existing directories are never overwritten.",
    )
    return parser.parse_args()


def main() -> int:
    args = _parse_args()
    try:
        report = run_terminal_demo(
            repository_root=args.root,
            output_root=args.output,
        )
    except TerminalDemoError as exc:
        print(f"DEMO ERROR: {exc}", file=sys.stderr)
        return 2

    print(render_terminal_summary(report))
    print(f"JSON: {args.output.resolve() / TERMINAL_DEMO_REPORT_JSON}")
    print(f"MARKDOWN: {args.output.resolve() / TERMINAL_DEMO_REPORT_MARKDOWN}")
    return terminal_demo_exit_code(report)


if __name__ == "__main__":
    raise SystemExit(main())

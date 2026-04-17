from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import run_orchestration_closeout_gate as gate
import validate_orchestration_artifact as validator


ROUND_RE = re.compile(r"CURRENT_ROUND:\s*(R\d{4})", re.IGNORECASE)


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def current_round(manifest_path: Path) -> str:
    text = manifest_path.read_text(encoding="utf-8")
    match = ROUND_RE.search(text)
    if not match:
        raise ValueError(f"Could not resolve CURRENT_ROUND from {manifest_path}")
    return match.group(1).upper()


def is_candidate(path: Path, round_token: str) -> bool:
    if round_token not in path.name.upper():
        return False
    artifact_type = validator.infer_artifact_type(path)
    return artifact_type in gate.CRITIC_REQUIRED_TYPES


def discover_handoff_packet(target_path: Path, round_token: str) -> str:
    candidates = sorted(
        [
            item.resolve()
            for item in target_path.parent.glob("HANDOFF_PACKET_*.md")
            if round_token in item.name.upper() and target_path.stem.upper() in item.name.upper()
        ],
        key=lambda item: item.stat().st_mtime,
        reverse=True,
    )
    return str(candidates[0]) if candidates else "NONE"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default=str(repo_root() / "Governance" / "GOVERNANCE_MANIFEST.md"))
    parser.add_argument("--output")
    args = parser.parse_args()

    manifest_path = Path(args.manifest).resolve()
    round_token = current_round(manifest_path)
    root = repo_root()

    candidates = sorted(
        [
            path.resolve()
            for path in root.rglob("*.md")
            if ".git" not in path.parts and "__pycache__" not in path.parts and is_candidate(path.resolve(), round_token)
        ]
    )

    checked: list[dict[str, object]] = []
    blocking: list[dict[str, object]] = []
    warnings_only: list[dict[str, object]] = []

    for candidate in candidates:
        result = gate.run_gate(
            target_path=candidate,
            default_capture=False,
            auto_discover_sidecars=True,
        )
        entry = {
            "file": str(candidate),
            "artifact_type": result["artifact_type"],
            "status": result["status"],
            "critique_report_reference": result["critique_report_reference"],
            "critique_response_reference": result["critique_response_reference"],
            "critique_response_assessment": result["critique_response_assessment"],
            "reentry_route": result["reentry_route"],
            "override_status": result["override_status"],
            "handoff_packet_reference": discover_handoff_packet(candidate, round_token),
            "errors": result["errors"],
            "warnings": result["warnings"],
        }
        checked.append(entry)
        if result["status"] == "FAIL":
            blocking.append(entry)
        elif result["status"] == "WARN":
            warnings_only.append(entry)

    status = "FAIL" if blocking else "WARN" if warnings_only else "PASS"
    summary = {
        "current_round": round_token,
        "status": status,
        "checked_count": len(checked),
        "blocking_count": len(blocking),
        "warning_count": len(warnings_only),
        "checked": checked,
        "blocking": blocking,
        "warnings_only": warnings_only,
    }

    rendered = json.dumps(summary, indent=2)
    if args.output:
        output_path = Path(args.output).resolve()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 1 if status == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())

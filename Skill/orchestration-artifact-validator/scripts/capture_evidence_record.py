from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def find_repo_root(base: Path) -> Path:
    for candidate in [base, *base.parents]:
        if (candidate / "Governance").is_dir() and (candidate / "Orchestration").is_dir():
            return candidate
    return Path.cwd().resolve()


def default_append_ledger(args: argparse.Namespace) -> Path:
    if getattr(args, "path", None):
        base = Path(args.path).resolve().parent
    else:
        base = Path.cwd().resolve()
    return find_repo_root(base) / "Governance" / "EVIDENCE_RECORDS.jsonl"


def append_manual_observation(
    *,
    ledger_path: Path,
    record_id: str,
    surface_id: str,
    surface_type: str,
    why_inspected: str,
    observation_text: str,
    reference: str = "MANUAL",
) -> dict[str, object]:
    args = argparse.Namespace(
        record_id=record_id,
        surface_id=surface_id,
        surface_type=surface_type,
        why_inspected=why_inspected,
        reference=reference,
        observation_text=observation_text,
    )
    record = build_manual_record(args)
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    append_jsonl(ledger_path, record)
    return record


def append_file_snapshot(
    *,
    ledger_path: Path,
    record_id: str,
    surface_id: str,
    surface_type: str,
    why_inspected: str,
    path: Path,
    reference: str | None = None,
    max_excerpt_lines: int = 20,
) -> dict[str, object]:
    args = argparse.Namespace(
        record_id=record_id,
        surface_id=surface_id,
        surface_type=surface_type,
        why_inspected=why_inspected,
        reference=reference or str(path),
        path=str(path),
        max_excerpt_lines=max_excerpt_lines,
    )
    record = build_file_record(args)
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    append_jsonl(ledger_path, record)
    return record


def build_manual_record(args: argparse.Namespace) -> dict[str, object]:
    observation = args.observation_text or ""
    content_sha256 = sha256_text(observation) if observation else "NONE"
    return {
        "record_id": args.record_id,
        "captured_at": utc_now(),
        "surface_id": args.surface_id,
        "surface_type": args.surface_type,
        "reference": args.reference or "MANUAL",
        "capture_mode": "MANUAL_OBSERVATION",
        "observation": observation,
        "why_inspected": args.why_inspected,
        "content_sha256": content_sha256,
        "exit_code": "NONE",
    }


def build_file_record(args: argparse.Namespace) -> dict[str, object]:
    path = Path(args.path).resolve()
    text = path.read_text(encoding="utf-8")
    excerpt_lines = text.splitlines()[: args.max_excerpt_lines]
    observation = "\n".join(excerpt_lines)
    return {
        "record_id": args.record_id,
        "captured_at": utc_now(),
        "surface_id": args.surface_id,
        "surface_type": args.surface_type,
        "reference": str(path),
        "capture_mode": "FILE_SNAPSHOT",
        "observation": observation,
        "why_inspected": args.why_inspected,
        "content_sha256": sha256_file(path),
        "exit_code": "NONE",
    }


def build_command_record(args: argparse.Namespace) -> dict[str, object]:
    completed = subprocess.run(
        args.command,
        shell=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    observation = completed.stdout
    if completed.stderr:
        observation = f"{observation}\n[stderr]\n{completed.stderr}".strip()
    return {
        "record_id": args.record_id,
        "captured_at": utc_now(),
        "surface_id": args.surface_id,
        "surface_type": args.surface_type,
        "reference": args.reference or args.command,
        "capture_mode": "COMMAND_EXECUTION",
        "observation": observation,
        "why_inspected": args.why_inspected,
        "content_sha256": sha256_text(observation),
        "exit_code": completed.returncode,
    }


def append_jsonl(path: Path, record: dict[str, object]) -> None:
    with path.open("a", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(record, ensure_ascii=False))
        handle.write("\n")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--record-id", required=True)
    parser.add_argument("--surface-id", required=True)
    parser.add_argument("--surface-type", required=True)
    parser.add_argument("--why-inspected", required=True)
    parser.add_argument("--reference")
    parser.add_argument("--output")
    parser.add_argument("--append-jsonl")
    parser.add_argument("--no-default-ledger", action="store_true")
    parser.add_argument("--max-excerpt-lines", type=int, default=20)

    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--observation-text")
    mode.add_argument("--path")
    mode.add_argument("--command")

    args = parser.parse_args()

    if args.path:
        record = build_file_record(args)
    elif args.command:
        record = build_command_record(args)
    else:
        record = build_manual_record(args)

    if args.output:
        output_path = Path(args.output).resolve()
        output_path.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if args.append_jsonl:
        append_jsonl(Path(args.append_jsonl).resolve(), record)
    elif not args.no_default_ledger:
        ledger_path = default_append_ledger(args)
        ledger_path.parent.mkdir(parents=True, exist_ok=True)
        append_jsonl(ledger_path, record)

    print(json.dumps(record, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import validate_orchestration_artifact as validator


def scalar_to_text(value: Any) -> str:
    if value is None:
        return "NONE"
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def render_value(value: Any, indent: int = 0) -> list[str]:
    prefix = "  " * indent
    if isinstance(value, str):
        return value.splitlines() or [""]
    if isinstance(value, list):
        lines: list[str] = []
        for item in value:
            if isinstance(item, (dict, list)):
                rendered = render_value(item, indent + 1)
                if rendered:
                    first, *rest = rendered
                    lines.append(f"{prefix}- {first}")
                    lines.extend(rest)
            else:
                lines.append(f"{prefix}- {scalar_to_text(item)}")
        return lines or ["NONE"]
    if isinstance(value, dict):
        lines: list[str] = []
        for key, item in value.items():
            key_text = str(key)
            if isinstance(item, (dict, list)):
                lines.append(f"{prefix}- {key_text}:")
                lines.extend(render_value(item, indent + 1))
            else:
                lines.append(f"{prefix}- {key_text}: {scalar_to_text(item)}")
        return lines or ["NONE"]
    return [scalar_to_text(value)]


def section_order(artifact_type: str, payload: dict[str, Any]) -> list[str]:
    ordered = list(validator.BASE_REQUIREMENTS.get(artifact_type, []))
    for key in payload.keys():
        normalized = str(key).upper()
        if normalized not in ordered:
            ordered.append(normalized)
    return ordered


def compile_markdown(artifact_type: str, title: str, payload: dict[str, Any]) -> str:
    lines = [f"# {title}".rstrip(), ""]
    for section in section_order(artifact_type, payload):
        lines.append(f"## {section}")
        lines.append("")
        value = payload.get(section)
        lines.extend(render_value(value))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact-type", required=True)
    parser.add_argument("--input-json", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--title")
    parser.add_argument(
        "--output-json-sidecar",
        action="store_true",
        help="Also emit a normalized JSON sidecar next to the compiled markdown output.",
    )
    args = parser.parse_args()

    input_path = Path(args.input_json).resolve()
    output_path = Path(args.output).resolve()
    payload = json.loads(input_path.read_text(encoding="utf-8"))

    artifact_type = args.artifact_type.upper()
    title = args.title or artifact_type
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(compile_markdown(artifact_type, title, payload), encoding="utf-8")
    if args.output_json_sidecar:
        output_path.with_suffix(".json").write_text(json.dumps(payload, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

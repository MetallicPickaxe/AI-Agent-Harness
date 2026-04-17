from __future__ import annotations

import argparse
import json
from pathlib import Path


def lines_for_list(entries: list[str], none_literal: str = "NONE") -> list[str]:
    if not entries:
        return ["> NONE"] if none_literal == "NONE" else [none_literal]
    return [f"- {entry}" for entry in entries]


def render_surface_entries(entries: list[dict[str, object]]) -> list[str]:
    lines: list[str] = []
    for entry in entries:
        lines.extend(
            [
                f"- SURFACE_ID: {entry['surface_id']}",
                f"  - TYPE: {entry['surface_type']}",
                f"  - REFERENCE: {entry['reference']}",
                f"  - WHY_INSPECTED: {entry['why_inspected']}",
            ]
        )
        if entry.get("captured_at"):
            lines.append(f"  - CAPTURED_AT: {entry['captured_at']}")
        if entry.get("content_sha256"):
            lines.append(f"  - CONTENT_SHA256: {entry['content_sha256']}")
        if entry.get("source_record_ref"):
            lines.append(f"  - SOURCE_RECORD_REF: {entry['source_record_ref']}")
    return lines


def render_claim_entries(entries: list[dict[str, object]]) -> list[str]:
    lines: list[str] = []
    for entry in entries:
        lines.extend(
            [
                f"- CLAIM_ID: {entry['claim_id']}",
                f"  - CLAIM_TEXT: {entry['claim_text']}",
                f"  - DISPOSITION: {entry['disposition']}",
            ]
        )
    return lines


def render_binding_entries(entries: list[dict[str, object]]) -> list[str]:
    lines: list[str] = []
    for entry in entries:
        surfaces = ", ".join(entry["surface_ids"])
        lines.extend(
            [
                f"- CLAIM_ID: {entry['claim_id']}",
                f"  - SURFACE_IDS: {surfaces}",
                f"  - OBSERVATION: {entry['observation']}",
                f"  - PROVES: {entry['proves']}",
                f"  - NOT_YET_PROVEN: {entry['not_yet_proven']}",
            ]
        )
    return lines


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--object", required=True, dest="object_path")
    args = parser.parse_args()

    path = Path(args.object_path).resolve()
    payload = json.loads(path.read_text(encoding="utf-8"))

    sections: list[tuple[str, list[str]]] = [
        ("EVIDENCE_BINDING_BLOCK", []),
        ("SURFACES_INSPECTED", render_surface_entries(payload["surfaces_inspected"])),
        ("DECISIVE_CLAIMS", render_claim_entries(payload["decisive_claims"])),
        ("CLAIM_TO_EVIDENCE_BINDINGS", render_binding_entries(payload["claim_to_evidence_bindings"])),
        ("MATERIAL_DELTA", lines_for_list(payload["material_delta"])),
        ("LIVE_UNCERTAINTIES", lines_for_list(payload["live_uncertainties"])),
        ("NEXT_EVIDENCE_NEEDED", lines_for_list(payload["next_evidence_needed"])),
        ("OUT_OF_SCOPE_OR_NOT_CHECKED", lines_for_list(payload["out_of_scope_or_not_checked"])),
    ]

    rendered: list[str] = []
    for heading, body_lines in sections:
        rendered.append(f"## {heading}")
        rendered.append("")
        rendered.extend(body_lines or [])
        rendered.append("")

    print("\n".join(rendered).rstrip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

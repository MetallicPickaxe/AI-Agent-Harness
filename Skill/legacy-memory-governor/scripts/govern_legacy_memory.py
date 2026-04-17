#!/usr/bin/env python

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_MODE = "memory"
DEFAULT_MAX_BYTES = 32768
DEFAULT_MEMORY_MAX_BYTES = DEFAULT_MAX_BYTES // 2
DEFAULT_MEMORY_MAX_LINES = 500
DEFAULT_RETAIN_ENTRIES = 24
DEFAULT_DIGEST_CHARS = 220
GOVERNANCE_HISTORY_INDEX_FILE = "Archived Governance History Index.md"
DEFAULT_DB_FILE_NAME = "legacy-memory.sqlite3"
GOVERNANCE_ARTIFACTS_DIR_NAME = "Artifacts"
UNSUPPORTED_LEGACY_DB_DIR_NAMES = {".lancedb-legacy-memory"}
ARCHIVABLE_GOVERNANCE_ARTIFACT_EXTENSIONS = {
    ".json",
    ".log",
    ".txt",
    ".csv",
    ".tsv",
    ".xml",
    ".yml",
    ".yaml",
    ".trx",
}
DATE_PATTERN = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")
DATE_HEADING_PATTERN = re.compile(r"^(20\d{2}-\d{2}-\d{2})\b")
ARTIFACT_ROUND_PATTERN = re.compile(r"^R\d+$", flags=re.IGNORECASE)
ROUND_IN_NAME_PATTERN = re.compile(r"(?:^|_)(R\d+)(?:_|$)", flags=re.IGNORECASE)

GENERATED_MEMORY_TITLES = {
    "Archived Legacy Memory Index",
    "Concise Historical Digest",
    "Legacy Memory Digest",
}

MEMORY_PROTECTED_TITLE_PREFIXES = [
    "Context",
    "Active Context",
    "Metadata",
    "Lessons Learned",
    "Carried-Forward State",
    "Handoff",
    "Environment",
    "Current L2 Assessment",
    "Reproduced Technical Findings",
    "Latest L2 Output State",
    "Current Legal Status",
    "Rework Scope",
    "Close-Out Packet Delivered",
]

MEMORY_COMPRESSIBLE_FAMILIES = {
    "active_intent",
    "rolling_result",
    "rolling_review",
    "rolling_analysis",
    "rolling_feedback",
    "rolling_root_cause",
    "rolling_adjudication",
    "historical_task_log",
    "historical_artifacts",
    "historical_history",
}

GOVERNANCE_PROTECTED_NAMES = {
    "Version-Manifest.md",
    "Environment.md",
    "DEFERRED_ISSUES.md",
    "ARCH_STATE.md",
    "CHANGE_BRIEF.md",
    "COMPATIBILITY_CHECK.md",
    "TASK_SPLIT_STRATEGY.md",
    "TASK_TREE.md",
    GOVERNANCE_HISTORY_INDEX_FILE,
}

COARSE_GOVERNANCE_FAMILY_PREFIXES = (
    ("Version-Manifest", "VERSION_MANIFEST"),
    ("DIAGNOSTIC_REPORT", "DIAGNOSTIC_REPORT"),
    ("REPORT", "REPORT_FEEDBACK"),
    ("FEEDBACK", "REPORT_FEEDBACK"),
    ("L1_HANDOFF", "L1_HANDOFF"),
    ("L1_REWORK_BRIEF", "L1_REWORK"),
    ("L1_REWORK", "L1_REWORK"),
    ("HANDOVER", "HANDOVER"),
    ("L3_REPORT", "L3_REPORT"),
    ("L3_EXECUTION_SUMMARY", "L3_EXECUTION_SUMMARY"),
    ("L3_EXECUTION_EVIDENCE", "L3_EXECUTION_EVIDENCE"),
    ("TASK_TREE", "TASK_TREE"),
)

FAMILY_BOUNDARY_PATTERNS = [
    re.compile(r"_v\d+(?:\.\d+)*", re.IGNORECASE),
    re.compile(r"_TASK-[^_]+", re.IGNORECASE),
    re.compile(r"_SCOPE-[^_]+", re.IGNORECASE),
    re.compile(r"_R\d+(?:_|$)", re.IGNORECASE),
    re.compile(r"_20\d{2}-\d{2}-\d{2}(?:_|$)"),
]

BLOCK_PATTERN = re.compile(r"^##\s+(.+)$", re.MULTILINE)
ROLE_PATTERN = re.compile(r"(?:^|[_\-.])(L[123])(?:[_\-.]|$)", re.IGNORECASE)
ENTRY_START_PATTERN = re.compile(r"(?m)^ENTRY_DATE:\s+")


def extract_entry_field(entry_text: str, field_name: str) -> str:
    match = re.search(rf"(?m)^{re.escape(field_name)}:\s*(.+)$", entry_text)
    return match.group(1).strip() if match else ""


def synthesize_memory_entry_title(entry_text: str) -> str:
    entry_date = extract_entry_field(entry_text, "ENTRY_DATE")
    atom_kind = extract_entry_field(entry_text, "ACTIVE_ATOM_KIND") or "UNKNOWN_ATOM"
    atom_id = extract_entry_field(entry_text, "ACTIVE_ATOM_ID") or "UNKNOWN_ID"
    sync_phase = extract_entry_field(entry_text, "MEMORY_SYNC_PHASE").upper()

    meta_parts = [part for part in (entry_date, atom_kind, atom_id) if part]
    meta = ", ".join(meta_parts)

    if sync_phase == "PRE_TASK":
        return f"Current Focus ({meta})" if meta else "Current Focus"
    if sync_phase == "POST_TASK":
        return f"Actual Result ({meta})" if meta else "Actual Result"
    if sync_phase in {"PRE_HANDOFF", "PRE_ESCALATION"}:
        label = sync_phase.replace("_", " ").title()
        return f"History Entry ({label}, {meta})" if meta else f"History Entry ({label})"
    if sync_phase == "INIT_CONFIRMATION":
        return f"History Entry (Init, {meta})" if meta else "History Entry (Init)"
    return f"History Entry ({meta})" if meta else "History Entry"


def split_structured_memory_entries(text: str) -> tuple[str, list[dict[str, str]]] | None:
    matches = list(ENTRY_START_PATTERN.finditer(text))
    if not matches:
        return None

    preamble = text[: matches[0].start()].rstrip() + "\n"
    blocks: list[dict[str, str]] = []
    for index, match in enumerate(matches):
        start = match.start()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        entry_text = text[start:end].strip()
        entry_text = entry_text.strip("-").strip()
        if not entry_text:
            continue
        blocks.append({
            "title": synthesize_memory_entry_title(entry_text),
            "text": entry_text.rstrip() + "\n",
        })
    return preamble, blocks


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def batch_id_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace(":", "-").replace(".", "-").replace("+00:00", "Z")


def slug(text: str) -> str:
    return re.sub(r"(^_+|_+$)", "", re.sub(r"[^a-zA-Z0-9]+", "_", text)).lower()


def compact_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace("\r", "").replace("\n", " ")).strip()


def preview_from_markdown(markdown: str, max_chars: int) -> str:
    without_headings = " ".join(line for line in markdown.splitlines() if not line.startswith("#"))
    compact = compact_whitespace(without_headings)
    if len(compact) <= max_chars:
        return compact
    return compact[: max_chars - 1].rstrip() + "..."


def sha256_utf8(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def infer_role(memory_file_name: str) -> str:
    match = ROLE_PATTERN.search(memory_file_name)
    if not match:
        raise ValueError(f"Cannot infer role from file name: {memory_file_name}")
    return match.group(1).upper()


def infer_project_from_governance_path(target_path: Path) -> str:
    resolved = target_path.resolve()
    parts = list(resolved.parts)
    for index, part in enumerate(parts):
        if part.lower() == "governance" and index > 0:
            return parts[index - 1]
    return resolved.parent.name


def default_db_file_from_governance(governance_dir: Path) -> Path:
    return governance_dir / DEFAULT_DB_FILE_NAME


def find_unsupported_legacy_db_dirs(governance_dir: Path) -> list[Path]:
    found: list[Path] = []
    for name in sorted(UNSUPPORTED_LEGACY_DB_DIR_NAMES):
        candidate = governance_dir / name
        if candidate.exists():
            found.append(candidate)
    return found


def assert_sqlite_only_governance_storage(governance_dir: Path) -> None:
    unsupported_dirs = find_unsupported_legacy_db_dirs(governance_dir)
    if not unsupported_dirs:
        return
    rendered = ", ".join(str(path) for path in unsupported_dirs)
    raise RuntimeError(
        "Unsupported non-SQLite legacy archive directories were found under Governance: "
        f"{rendered}. Remove them before running SQLite-only legacy maintenance."
    )


def split_preamble_and_blocks(text: str) -> tuple[str, list[dict[str, str]]]:
    structured = split_structured_memory_entries(text)
    if structured is not None:
        return structured

    matches = list(BLOCK_PATTERN.finditer(text))
    if not matches:
        return text.rstrip() + "\n", []

    first = matches[0].start()
    preamble = text[:first].rstrip() + "\n"
    blocks: list[dict[str, str]] = []
    for index, match in enumerate(matches):
        start = match.start()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        blocks.append({
            "title": match.group(1).strip(),
            "text": text[start:end].rstrip() + "\n",
        })
    return preamble, blocks


def is_generated_memory_block(title: str) -> bool:
    return title in GENERATED_MEMORY_TITLES


def is_protected_memory_block(title: str) -> bool:
    return any(title == prefix or title.startswith(f"{prefix} (") for prefix in MEMORY_PROTECTED_TITLE_PREFIXES)


def parse_memory_heading(title: str) -> tuple[str, str]:
    match = re.match(r"^(?P<base>.+?)(?:\s+\((?P<meta>.+)\))?$", title.strip())
    if not match:
        return title.strip(), ""
    return match.group("base").strip(), (match.group("meta") or "").strip()


def extract_memory_date_hint(title_base: str, meta: str) -> str:
    for candidate in (meta, title_base):
        match = DATE_PATTERN.search(candidate)
        if match:
            return match.group(1)
    return ""

def classify_memory_block_family(title_base: str, block_text: str) -> str:
    lowered_text = block_text.lower()
    if title_base in {"Context", "Active Context", "Metadata"}:
        return "context_anchor"
    if title_base in {"Status", "Confirmed Inputs"}:
        return "context_anchor"
    if title_base.startswith("Handoff"):
        return "handoff_state"
    if title_base == "Next Handoff":
        return "handoff_state"
    if title_base.startswith("CHECKPOINT"):
        return "historical_history"
    if DATE_HEADING_PATTERN.match(title_base):
        return "historical_history"
    if title_base.startswith("Task Log"):
        return "historical_task_log"
    if title_base in {"Active Packet Execution", "Active Summary Execution"}:
        return "historical_task_log"
    if title_base.startswith("Artifacts Produced"):
        return "historical_artifacts"
    if title_base.startswith("Lessons Learned") or title_base.startswith("Carried-Forward State"):
        return "retained_legacy_state"
    if title_base.startswith("History") or title_base.startswith("Most Recent Prior Completed"):
        return "historical_history"
    if title_base.endswith("Entry") or title_base == "Subsequent Inspection":
        return "historical_history"
    if title_base.startswith("Current Focus") or title_base.startswith("Intended "):
        return "active_intent"
    if title_base == "Next Intended Action":
        return "active_intent"
    if title_base.startswith("Current Legal Status") or title_base.startswith("Current "):
        return "active_state"
    if title_base.startswith("Reproduced Technical Findings"):
        return "active_state"
    if title_base.startswith("Latest L2 Output State") or title_base.startswith("Rework Scope"):
        return "active_state"
    if title_base.startswith("Close-Out Packet Delivered"):
        return "active_state"
    if title_base == "Actual Result" or title_base == "Packet Close-Out" or title_base == "Summary Close-Out" or title_base.endswith("Close-Out"):
        return "rolling_result"
    if title_base.endswith("Recheck"):
        return "rolling_analysis"
    if title_base.startswith("Latest ") and "Review Result" in title_base:
        return "rolling_review"
    if title_base.startswith("Latest ") and "Log Analysis Result" in title_base:
        return "rolling_analysis"
    if title_base.startswith("Latest ") and "Test Feedback Assessment" in title_base:
        return "rolling_feedback"
    if title_base.startswith("Latest ") and "Root-Cause" in title_base:
        return "rolling_root_cause"
    if title_base.startswith("Latest ") and "Adjudication" in title_base:
        return "rolling_adjudication"
    if title_base.startswith("Latest "):
        return "rolling_result"
    if "### actual result" in lowered_text or "### next intended action" in lowered_text:
        return "historical_history"
    if "- active packet:" in lowered_text:
        return "historical_task_log"
    if "- closed packet:" in lowered_text or "- closed summary:" in lowered_text:
        return "rolling_result"
    return "retained_legacy_state"


def normalize_memory_lineage(title_base: str, title_meta: str, block_family: str) -> str:
    if block_family not in MEMORY_COMPRESSIBLE_FAMILIES:
        return "root"

    if block_family in {
        "active_intent",
        "rolling_result",
        "rolling_review",
        "rolling_analysis",
        "rolling_feedback",
        "rolling_root_cause",
        "rolling_adjudication",
    }:
        return "root"

    if block_family == "historical_task_log":
        return "task_log"
    if block_family == "historical_artifacts":
        return "artifacts_produced"
    if block_family == "historical_history":
        return "history"

    candidate = title_meta.strip()
    if candidate:
        meta_parts = [part.strip() for part in candidate.split(",") if part.strip()]
        if meta_parts and DATE_PATTERN.fullmatch(meta_parts[0]):
            meta_parts = meta_parts[1:]
        candidate = ", ".join(meta_parts).strip()

    if not candidate:
        candidate = title_base
        for prefix in ("Latest ", "Intended "):
            if candidate.startswith(prefix):
                candidate = candidate[len(prefix) :].strip()
                break

    if " / " in candidate:
        candidate = candidate.split(" / ", 1)[0].strip()

    candidate = re.sub(r"\bv\d+(?:\.\d+)*\b", "", candidate, flags=re.IGNORECASE).strip(" ,")
    candidate = re.sub(r"\bR\d+\b", "", candidate, flags=re.IGNORECASE).strip(" ,")

    if not candidate or DATE_PATTERN.fullmatch(candidate):
        return "root"
    return slug(candidate) or "root"


def build_memory_blocks(blocks: list[dict[str, str]]) -> list[dict[str, object]]:
    items: list[dict[str, object]] = []
    for order, block in enumerate(blocks, start=1):
        title = block["title"]
        if is_generated_memory_block(title):
            continue
        title_base, title_meta = parse_memory_heading(title)
        block_family = classify_memory_block_family(title_base, block["text"])
        lineage_key = normalize_memory_lineage(title_base, title_meta, block_family)
        compactible = block_family in MEMORY_COMPRESSIBLE_FAMILIES
        items.append({
            "order": order,
            "title": title,
            "titleBase": title_base,
            "titleMeta": title_meta,
            "blockFamily": block_family,
            "lineageKey": lineage_key,
            "text": block["text"],
            "protected": is_protected_memory_block(title) or not compactible,
            "compactible": compactible,
            "dateHint": extract_memory_date_hint(title_base, title_meta),
        })
    return items


def partition_memory_blocks(blocks: list[dict[str, object]]) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    retained_orders: set[int] = set()
    archived_blocks: list[dict[str, object]] = []

    groups: dict[tuple[str, str], list[dict[str, object]]] = {}
    for block in blocks:
        if not bool(block["compactible"]):
            retained_orders.add(int(block["order"]))
            continue
        key = (str(block["blockFamily"]), str(block["lineageKey"]))
        groups.setdefault(key, []).append(block)

    for group_blocks in groups.values():
        sorted_group = sorted(group_blocks, key=lambda item: int(item["order"]))
        retained_orders.add(int(sorted_group[-1]["order"]))
        archived_blocks.extend(sorted_group[:-1])

    retained_blocks = [block for block in blocks if int(block["order"]) in retained_orders]
    archived_blocks.sort(key=lambda item: int(item["order"]))
    return retained_blocks, archived_blocks


def build_memory_archive_rows(
    project: str,
    role: str,
    memory_file: Path,
    batch_id: str,
    archived_entries: list[dict[str, object]],
    digest_chars: int,
) -> list[dict[str, object]]:
    rows = []
    for index, entry in enumerate(archived_entries, start=1):
        content_md = str(entry["text"]).rstrip()
        digest_md = preview_from_markdown(content_md, digest_chars)
        sha = sha256_utf8(content_md)
        rows.append({
            "id": f"{slug(project)}:{slug(role)}:{slug(str(entry['blockFamily']))}:{slug(str(entry['lineageKey']))}:{batch_id}:{index:04d}:{sha[:12]}",
            "project": project,
            "role": role,
            "source_file": str(memory_file),
            "source_basename": memory_file.name,
            "batch_id": batch_id,
            "block_order": int(entry["order"]),
            "block_family": entry["blockFamily"],
            "lineage_key": entry["lineageKey"],
            "heading_title": entry["title"],
            "heading_base": entry["titleBase"],
            "heading_meta": entry["titleMeta"],
            "date_hint": entry["dateHint"],
            "digest_md": digest_md,
            "content_md": content_md,
            "content_sha256": sha,
            "char_count": len(content_md),
            "byte_count": len(content_md.encode("utf-8")),
            "archived_at_utc": utc_now_iso(),
        })
    return rows


def build_memory_archive_index(
    db_file: Path,
    table_name: str,
    batch_id: str,
    archived_rows: list[dict[str, object]],
    retained_entries: int,
) -> str:
    if not archived_rows:
        return ""

    family_counts: dict[str, int] = {}
    family_lineages: dict[str, set[str]] = {}
    for row in archived_rows:
        family = str(row["block_family"])
        lineage = str(row["lineage_key"])
        family_counts[family] = family_counts.get(family, 0) + 1
        family_lineages.setdefault(family, set()).add(lineage)

    return "\n".join([
        "## Archived Legacy Memory Index",
        "- archive_store: `SQLite`",
        f"- db_file: `{db_file}`",
        f"- table: `{table_name}`",
        f"- latest_batch_id: `{batch_id}`",
        f"- archived_blocks_visible: `{len(archived_rows)}`",
        f"- archived_group_count_visible: `{len(family_counts)}`",
        f"- retained_full_blocks_in_markdown: `{retained_entries}`",
        "- lookup_hint: query by `source_file`, `block_family`, `lineage_key`, `batch_id`, or `content_sha256`.",
        "- note: visible counts summarize all archived rows currently recorded for this memory file in SQLite, not only the latest compaction pass.",
        "",
        "### Archived Family Summary",
        *[
            f"- family=`{family}` archived_blocks=`{family_counts[family]}` archived_lineages=`{len(family_lineages.get(family, set()))}`"
            for family in sorted(family_counts)
        ],
        "",
    ])


def build_memory_digest_section(
    db_file: Path,
    table_name: str,
    batch_id: str,
    archived_rows: list[dict[str, object]],
) -> str:
    if not archived_rows:
        return ""

    groups: dict[str, list[dict[str, object]]] = {}
    for row in archived_rows:
        key = str(row["block_family"])
        groups.setdefault(key, []).append(row)

    lines = ["## Concise Historical Digest"]
    for family, rows in sorted(groups.items()):
        sorted_rows = sorted(
            rows,
            key=lambda item: (
                str(item.get("archived_at_utc") or ""),
                int(item["block_order"]),
            ),
        )
        first_title = str(sorted_rows[0]["heading_title"])
        last_title = str(sorted_rows[-1]["heading_title"])
        date_hints = [str(row["date_hint"]) for row in sorted_rows if str(row["date_hint"])]
        lineages = sorted({str(row["lineage_key"]) for row in sorted_rows})
        preview_rows = sorted_rows[-min(2, len(sorted_rows)) :]
        lines.append(f"### {family}")
        lines.append(f"- covered_blocks: `{len(sorted_rows)}`")
        lines.append(f"- covered_lineages: `{len(lineages)}`")
        if date_hints:
            lines.append(f"- covered_dates: `{date_hints[0]}` -> `{date_hints[-1]}`")
        lines.append(f"- covered_titles: `{first_title}` -> `{last_title}`")
        if lineages and lineages != ["root"]:
            visible_lineages = ", ".join(f"`{lineage}`" for lineage in lineages[:4])
            lines.append(f"- lineages: {visible_lineages}")
            if len(lineages) > 4:
                lines.append(f"- additional_lineages_not_listed: `{len(lineages) - 4}`")
        lines.append(f"- archive_ref: `db_file={db_file}; table={table_name}; batch_id={batch_id}; family={family}`")
        for index, row in enumerate(preview_rows, start=1):
            preview = str(row["digest_md"]).replace("`", "'")
            lines.append(f"- key_snapshot_{index}: `{row['heading_title']}` -> `{preview}`")
        hidden_count = len(sorted_rows) - len(preview_rows)
        if hidden_count > 0:
            lines.append(f"- additional_archived_blocks_not_listed: `{hidden_count}`")
        lines.append("")
    lines.append("")
    return "\n".join(lines)


def rewrite_memory(
    preamble: str,
    retained_blocks: list[dict[str, object]],
    digest_section: str,
    archive_index: str,
) -> str:
    parts: list[str] = []
    trimmed_preamble = preamble.rstrip()
    if trimmed_preamble:
        parts.append(trimmed_preamble)
    parts.extend(str(entry["text"]).rstrip() for entry in retained_blocks)
    if digest_section:
        parts.append(digest_section.rstrip())
    if archive_index:
        parts.append(archive_index.rstrip())
    return "\n\n".join(part for part in parts if part) + "\n"


def parse_version_hint(name: str) -> str:
    match = re.search(r"_v(\d+(?:\.\d+)*)", name, re.IGNORECASE)
    return match.group(1) if match else ""


def parse_revision_hint(name: str) -> int:
    match = re.search(r"_R(\d+)(?:_|$)", name, re.IGNORECASE)
    return int(match.group(1)) if match else 0


def parse_date_hint(name: str) -> str:
    match = re.search(r"_(20\d{2}-\d{2}-\d{2})(?:_|$)", name)
    return match.group(1) if match else ""


def split_version(version: str) -> list[int]:
    return [int(part) for part in version.split(".")] if version else []


def compare_version_desc(left: str, right: str) -> int:
    lv = split_version(left)
    rv = split_version(right)
    max_len = max(len(lv), len(rv))
    for index in range(max_len):
        lval = lv[index] if index < len(lv) else -1
        rval = rv[index] if index < len(rv) else -1
        if lval != rval:
            return rval - lval
    return 0


def compare_date_desc(left: str, right: str) -> int:
    if left == right:
        return 0
    if not left:
        return 1
    if not right:
        return -1
    return 1 if left < right else -1


def is_historical_governance_candidate(name: str) -> bool:
    if not name.endswith(".md"):
        return False
    if name.endswith(".memory.md"):
        return False
    if name in GOVERNANCE_PROTECTED_NAMES:
        return False
    stem = name[:-3]
    return any(pattern.search(f"_{stem}") or pattern.search(stem) for pattern in FAMILY_BOUNDARY_PATTERNS)


def extract_round_from_name(name: str) -> str:
    match = ROUND_IN_NAME_PATTERN.search(Path(name).stem)
    return match.group(1).upper() if match else ""


def load_manifest_current_round(governance_dir: Path) -> str:
    manifest_path = governance_dir / "GOVERNANCE_MANIFEST.md"
    if not manifest_path.exists():
        return ""

    text = manifest_path.read_text(encoding="utf-8")
    match = re.search(r"(?m)^-\s*`?CURRENT_ROUND:\s*(R\d+)`?\s*$", text)
    return match.group(1).upper() if match else ""


def load_manifest_round_status(governance_dir: Path) -> str:
    manifest_path = governance_dir / "GOVERNANCE_MANIFEST.md"
    if not manifest_path.exists():
        return ""

    text = manifest_path.read_text(encoding="utf-8")
    match = re.search(r"(?m)^-\s*`?ROUND_STATUS:\s*([A-Z_]+)`?\s*$", text)
    return match.group(1).upper() if match else ""


def load_manifest_active_artifact_names(governance_dir: Path) -> set[str]:
    manifest_path = governance_dir / "GOVERNANCE_MANIFEST.md"
    if not manifest_path.exists():
        return set()

    text = manifest_path.read_text(encoding="utf-8")
    match = re.search(
        r"^## ACTIVE_ARTIFACTS\s*(.*?)^\s*##\s+",
        text + "\n## END_SECTION",
        flags=re.MULTILINE | re.DOTALL,
    )
    if not match:
        return set()

    section = match.group(1)
    names: set[str] = set()
    for value_text in re.findall(r"(?m)^-\s*`?[^:`\r\n]+:\s*([^`\r\n]+?)`?\s*$", section):
        normalized = value_text.strip().replace("\\", "/")
        if not normalized or normalized.upper() == "NONE" or not normalized.lower().endswith(".md"):
            continue
        if normalized.startswith("Governance/"):
            normalized = normalized[len("Governance/") :]
        names.add(Path(normalized).name)
    return names


def read_text_with_fallback(path: Path) -> str:
    for encoding in ("utf-8", "utf-8-sig"):
        try:
            return path.read_text(encoding=encoding)
        except UnicodeDecodeError:
            continue
    return path.read_text(encoding="utf-8", errors="replace")


def is_archivable_governance_artifact(path: Path, governance_dir: Path) -> bool:
    artifacts_root = (governance_dir / GOVERNANCE_ARTIFACTS_DIR_NAME).resolve()
    try:
        path.resolve().relative_to(artifacts_root)
    except ValueError:
        return False
    if not path.is_file():
        return False
    return path.suffix.lower() in ARCHIVABLE_GOVERNANCE_ARTIFACT_EXTENSIONS


def derive_artifact_round(relative_path: Path) -> str:
    for part in relative_path.parts:
        if ARTIFACT_ROUND_PATTERN.match(part):
            return part.upper()
    return ""


def derive_artifact_kind(extension: str) -> str:
    ext = extension.lower()
    if ext == ".json":
        return "json"
    if ext == ".log":
        return "log"
    return "text"


def extract_governance_family(stem: str) -> tuple[str, str]:
    for prefix, family in COARSE_GOVERNANCE_FAMILY_PREFIXES:
        if stem == prefix:
            return family, ""
        prefix_with_sep = f"{prefix}_"
        if stem.startswith(prefix_with_sep):
            return family, stem[len(prefix_with_sep) :]

    best_index = -1
    for pattern in FAMILY_BOUNDARY_PATTERNS:
        match = pattern.search(stem)
        if not match:
            continue
        if best_index == -1 or match.start() < best_index:
            best_index = match.start()
    if best_index == -1:
        return stem, ""
    return stem[:best_index], stem[best_index + 1 :]


def derive_governance_signal_kind(full_path: Path) -> str:
    parent_name = full_path.parent.name.strip().lower()
    if parent_name == "report":
        return "report"
    if parent_name == "feedback":
        return "feedback"
    stem = full_path.stem
    if stem.startswith("REPORT_"):
        return "report"
    if stem.startswith("FEEDBACK_"):
        return "feedback"
    return ""


def derive_governance_reporter(full_path: Path) -> str:
    stem = full_path.stem
    match = re.search(r"\s+by\s+([A-Za-z0-9_\-]+)$", stem, flags=re.IGNORECASE)
    if match:
        return match.group(1)
    lower_name = full_path.name.lower()
    if "user" in lower_name:
        return "user"
    if "operator" in lower_name:
        return "operator"
    return ""


def normalize_report_feedback_suffix(stem: str, signal_kind: str) -> str:
    normalized = stem
    if signal_kind == "report" and normalized.startswith("REPORT_"):
        normalized = normalized[len("REPORT_") :]
    elif signal_kind == "feedback" and normalized.startswith("FEEDBACK_"):
        normalized = normalized[len("FEEDBACK_") :]
    normalized = re.sub(r"\s+by\s+[A-Za-z0-9_\-]+$", "", normalized, flags=re.IGNORECASE)
    return normalized


def normalize_governance_lineage(suffix: str) -> str:
    if not suffix:
        return "root"
    normalized = suffix.strip("_")
    preserved_range_patterns = [
        r"^R\d+_(TASK-[^_]+)(?:_|$)",
        r"^R\d+_(SCOPE-[^_]+)(?:_|$)",
        r"^R\d+_(TASK-[^_]+_to_TASK-[^_]+)(?:_|$)",
        r"^R\d+_(SCOPE-[^_]+_to_SCOPE-[^_]+)(?:_|$)",
        r"^R\d+_(TASK-[^_]+_to_SCOPE-[^_]+)(?:_|$)",
        r"^R\d+_(SCOPE-[^_]+_to_TASK-[^_]+)(?:_|$)",
        r"^(TASK-[^_]+)(?:_|$)",
        r"^(SCOPE-[^_]+)(?:_|$)",
        r"^(TASK-[^_]+_to_TASK-[^_]+)(?:_|$)",
        r"^(SCOPE-[^_]+_to_SCOPE-[^_]+)(?:_|$)",
        r"^(TASK-[^_]+_to_SCOPE-[^_]+)(?:_|$)",
        r"^(SCOPE-[^_]+_to_TASK-[^_]+)(?:_|$)",
    ]
    for pattern in preserved_range_patterns:
        match = re.match(pattern, normalized, flags=re.IGNORECASE)
        if match:
            return match.group(1)
    replacement_patterns = [
        r"(?:^|_)v\d+(?:\.\d+)*(?=_|$)",
        r"(?:^|_)TASK-[^_]+(?=_|$)",
        r"(?:^|_)SCOPE-[^_]+(?=_|$)",
        r"(?:^|_)R\d+(?=_|$)",
        r"(?:^|_)20\d{2}-\d{2}-\d{2}(?=_|$)",
    ]
    for pattern in replacement_patterns:
        normalized = re.sub(pattern, "_", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"_+", "_", normalized).strip("_")
    return normalized or "root"


def governance_doc_sort_key(doc: dict[str, object]) -> tuple[object, ...]:
    date_hint = str(doc["dateHint"])
    has_date = 1 if date_hint else 0
    version_tuple = tuple(split_version(str(doc["versionHint"])))
    revision_key = int(doc["revisionHint"])
    mtime_key = int(float(doc["mtimeMs"]))
    name_key = str(doc["name"])
    return (has_date, date_hint, version_tuple, revision_key, mtime_key, name_key)

def collect_governance_docs(governance_dir: Path) -> list[dict[str, object]]:
    docs: list[dict[str, object]] = []
    active_pointer_names = load_manifest_active_artifact_names(governance_dir)
    current_round = load_manifest_current_round(governance_dir)
    round_status = load_manifest_round_status(governance_dir)
    protect_current_round_latest = bool(current_round and round_status and round_status != "CLOSED")
    for root, dirs, files in os.walk(governance_dir):
        dirs[:] = [name for name in dirs if name not in UNSUPPORTED_LEGACY_DB_DIR_NAMES]
        current_dir = Path(root)
        for file_name in files:
            if not is_historical_governance_candidate(file_name):
                continue
            file_round = extract_round_from_name(file_name)
            if file_name in active_pointer_names:
                continue
            full_path = current_dir / file_name
            stat = full_path.stat()
            content = full_path.read_text(encoding="utf-8")
            stem = full_path.stem
            signal_kind = derive_governance_signal_kind(full_path)
            reporter = derive_governance_reporter(full_path)
            if signal_kind in {"report", "feedback"}:
                family = "REPORT_FEEDBACK"
                suffix = normalize_report_feedback_suffix(stem, signal_kind)
            else:
                family, suffix = extract_governance_family(stem)
            docs.append({
                "name": file_name,
                "fullPath": full_path,
                "content": content,
                "family": family,
                "suffix": suffix,
                "lineageKey": normalize_governance_lineage(suffix),
                "signalKind": signal_kind,
                "reporter": reporter,
                "versionHint": parse_version_hint(stem),
                "revisionHint": parse_revision_hint(stem),
                "dateHint": parse_date_hint(stem),
                "mtimeMs": stat.st_mtime * 1000,
                "artifactRound": file_round,
                "protectCurrentRoundLatest": protect_current_round_latest and file_round == current_round,
            })
    return docs


def collect_governance_artifact_docs(governance_dir: Path) -> list[dict[str, object]]:
    artifacts_root = governance_dir / GOVERNANCE_ARTIFACTS_DIR_NAME
    if not artifacts_root.is_dir():
        return []

    docs: list[dict[str, object]] = []
    artifacts_root_resolved = artifacts_root.resolve()
    current_round = load_manifest_current_round(governance_dir)
    round_status = load_manifest_round_status(governance_dir)
    protect_current_round_artifacts = bool(current_round and round_status and round_status != "CLOSED")
    for root, dirs, files in os.walk(artifacts_root):
        dirs[:] = [name for name in dirs if name not in UNSUPPORTED_LEGACY_DB_DIR_NAMES]
        current_dir = Path(root)
        for file_name in files:
            full_path = current_dir / file_name
            if not is_archivable_governance_artifact(full_path, governance_dir):
                continue
            relative_path = full_path.resolve().relative_to(artifacts_root_resolved)
            relative_text = str(relative_path).replace('\\', '/')
            parent_dir = str(relative_path.parent).replace('\\', '/') if relative_path.parent != Path('.') else '.'
            artifact_round = derive_artifact_round(relative_path)
            if protect_current_round_artifacts and artifact_round == current_round:
                continue
            extension = full_path.suffix.lower()
            stat = full_path.stat()
            docs.append({
                "name": relative_text,
                "fullPath": full_path,
                "content": read_text_with_fallback(full_path),
                "family": "ARTIFACTS",
                "suffix": artifact_round or parent_dir,
                "lineageKey": artifact_round or parent_dir or "root",
                "signalKind": "artifact",
                "reporter": "",
                "versionHint": parse_version_hint(full_path.stem),
                "revisionHint": parse_revision_hint(full_path.stem),
                "dateHint": parse_date_hint(full_path.name),
                "mtimeMs": stat.st_mtime * 1000,
                "artifact_round": artifact_round,
                "artifact_relative_path": relative_text,
                "artifact_parent_dir": parent_dir,
                "artifact_extension": extension,
                "artifact_kind": derive_artifact_kind(extension),
                "archivedReason": "governance_artifact_archived",
            })
    return docs


def collect_explicit_governance_docs(governance_files: list[Path], governance_dir: Path) -> list[dict[str, object]]:
    docs: list[dict[str, object]] = []
    governance_root = governance_dir.resolve()
    seen: set[Path] = set()

    for raw_path in governance_files:
        resolved = raw_path.resolve()
        if resolved in seen:
            continue
        seen.add(resolved)

        if not resolved.exists() or not resolved.is_file():
            raise FileNotFoundError(f"Explicit governance file not found: {resolved}")
        if resolved.suffix.lower() != ".md":
            raise ValueError(f"Explicit governance file must be markdown: {resolved}")
        if resolved.name.endswith(".memory.md"):
            raise ValueError(f"Explicit governance file may not be a role-local memory file: {resolved}")
        if governance_root not in resolved.parents:
            raise ValueError(f"Explicit governance file must stay inside governance root {governance_root}: {resolved}")

        stat = resolved.stat()
        content = resolved.read_text(encoding="utf-8")
        stem = resolved.stem
        signal_kind = derive_governance_signal_kind(resolved)
        reporter = derive_governance_reporter(resolved)
        if signal_kind in {"report", "feedback"}:
            family = "REPORT_FEEDBACK"
            suffix = normalize_report_feedback_suffix(stem, signal_kind)
        else:
            family, suffix = extract_governance_family(stem)
        docs.append({
            "name": resolved.name,
            "fullPath": resolved,
            "content": content,
            "family": family,
            "suffix": suffix,
            "lineageKey": normalize_governance_lineage(suffix),
            "signalKind": signal_kind,
            "reporter": reporter,
            "versionHint": parse_version_hint(stem),
            "revisionHint": parse_revision_hint(stem),
            "dateHint": parse_date_hint(stem),
            "mtimeMs": stat.st_mtime * 1000,
        })

    return docs


def partition_governance_docs(docs: list[dict[str, object]]) -> tuple[list[dict[str, object]], list[dict[str, object]], list[dict[str, object]]]:
    family_groups: dict[str, dict[str, list[dict[str, object]]]] = {}
    for doc in docs:
        family = str(doc["family"])
        lineage = str(doc["lineageKey"])
        family_groups.setdefault(family, {}).setdefault(lineage, []).append(doc)

    kept_docs: list[dict[str, object]] = []
    archived_docs: list[dict[str, object]] = []
    family_summaries: list[dict[str, object]] = []

    for family, lineage_groups in family_groups.items():
        family_docs = [doc for lineage_docs in lineage_groups.values() for doc in lineage_docs]
        archived_for_family: list[dict[str, object]] = []
        kept_for_family: list[dict[str, object]] = []
        lineage_summaries: list[dict[str, object]] = []

        for lineage, lineage_docs in sorted(lineage_groups.items()):
            protected_docs = [
                doc
                for doc in lineage_docs
                if bool(doc.get("protectCurrentRoundLatest"))
            ]
            latest_protected = max(protected_docs, key=governance_doc_sort_key) if protected_docs else None

            archived = sorted(
                [
                    doc
                    for doc in lineage_docs
                    if latest_protected is None or doc["name"] != latest_protected["name"]
                ],
                key=governance_doc_sort_key,
            )
            kept = [latest_protected] if latest_protected is not None else []

            archived_for_family.extend(archived)
            kept_for_family.extend(kept)
            lineage_summaries.append({
                "lineage": lineage,
                "kept_files": [str(doc["name"]) for doc in kept],
                "archived_files": [str(doc["name"]) for doc in archived],
            })

        kept_docs.extend(sorted(kept_for_family, key=governance_doc_sort_key))
        archived_docs.extend(archived_for_family)
        family_summaries.append({
            "family": family,
            "lineage_count": len(lineage_groups),
            "kept_files": [str(doc["name"]) for doc in sorted(kept_for_family, key=governance_doc_sort_key)],
            "archived_files": [str(doc["name"]) for doc in archived_for_family],
            "lineage_summaries": lineage_summaries,
            "retention_policy": "archive_all_except_current_round_latest_lineage_doc_when_round_is_not_closed",
        })

    family_summaries.sort(key=lambda item: str(item["family"]))
    return kept_docs, archived_docs, family_summaries


def partition_explicit_governance_docs(docs: list[dict[str, object]]) -> tuple[list[dict[str, object]], list[dict[str, object]], list[dict[str, object]]]:
    family_groups: dict[str, list[dict[str, object]]] = {}
    for doc in docs:
        family = str(doc["family"])
        family_groups.setdefault(family, []).append(doc)

    archived_docs = sorted(docs, key=governance_doc_sort_key)
    family_summaries: list[dict[str, object]] = []
    for family, family_docs in sorted(family_groups.items(), key=lambda item: item[0]):
        lineage_groups: dict[str, list[dict[str, object]]] = {}
        for doc in family_docs:
            lineage_groups.setdefault(str(doc["lineageKey"]), []).append(doc)
        lineage_summaries = []
        for lineage, lineage_docs in sorted(lineage_groups.items()):
            lineage_archived = sorted(lineage_docs, key=governance_doc_sort_key)
            lineage_summaries.append({
                "lineage": lineage,
                "kept_files": [],
                "archived_files": [str(doc["name"]) for doc in lineage_archived],
            })
        family_summaries.append({
            "family": family,
            "lineage_count": len(lineage_groups),
            "kept_files": [],
            "archived_files": [str(doc["name"]) for doc in sorted(family_docs, key=governance_doc_sort_key)],
            "lineage_summaries": lineage_summaries,
            "retention_policy": "archive_all",
        })

    return [], archived_docs, family_summaries


def build_governance_archive_rows(
    project: str,
    batch_id: str,
    archived_docs: list[dict[str, object]],
    digest_chars: int,
    archived_reason: str = "historical_governance_superseded",
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for index, doc in enumerate(archived_docs, start=1):
        content_md = str(doc["content"]).rstrip()
        sha = sha256_utf8(content_md)
        row = {
            "id": f"{slug(project)}:{slug(str(doc['family']))}:{batch_id}:{index:04d}:{sha[:12]}",
            "project": project,
            "family": doc["family"],
            "lineage_key": doc["lineageKey"],
            "source_file": str(doc["fullPath"]),
            "source_basename": doc["name"],
            "batch_id": batch_id,
            "version_hint": doc["versionHint"],
            "revision_hint": doc["revisionHint"],
            "date_hint": doc["dateHint"],
            "signal_kind": doc.get("signalKind", ""),
            "reporter": doc.get("reporter", ""),
            "digest_md": preview_from_markdown(content_md, digest_chars),
            "content_md": content_md,
            "content_sha256": sha,
            "char_count": len(content_md),
            "byte_count": len(content_md.encode("utf-8")),
            "archived_reason": str(doc.get("archivedReason", archived_reason)),
            "archived_at_utc": utc_now_iso(),
        }
        for extra_key in (
            "artifact_round",
            "artifact_relative_path",
            "artifact_parent_dir",
            "artifact_extension",
            "artifact_kind",
        ):
            if extra_key in doc:
                row[extra_key] = doc[extra_key]
        rows.append({
            "table": f"{slug(project)}__governance__{slug(str(doc['family']))}",
            "row": row,
        })
    return rows


def build_governance_table_map(archive_rows: list[dict[str, object]]) -> dict[str, list[dict[str, object]]]:
    table_rows_map: dict[str, list[dict[str, object]]] = {}
    for item in archive_rows:
        table_rows_map.setdefault(str(item["table"]), []).append(item["row"])
    return table_rows_map


def build_governance_history_index(
    project: str,
    db_file: Path,
    family_summaries: list[dict[str, object]],
    batch_id: str,
) -> str:
    archived_counts = get_sqlite_table_counts(db_file) if db_file.exists() else {}
    lines = [
        "# Archived Governance History Index",
        "- archive_store: `SQLite`",
        f"- db_file: `{db_file}`",
        f"- batch_id: `{batch_id}`",
        f"- refreshed_at_utc: `{utc_now_iso()}`",
        "- note: older governance files and Governance/Artifacts evidence files were archived into per-family SQLite tables; canonical unversioned anchors remain on disk.",
        "",
        "## Family Summary",
    ]

    for summary in family_summaries:
        family = str(summary["family"])
        table_name = f"{slug(project)}__governance__{slug(family)}"
        kept_files = summary["kept_files"]
        lineage_summaries = summary.get("lineage_summaries", [])
        lineage_latest_parts: list[str] = []
        for lineage_summary in lineage_summaries:
            lineage_name = str(lineage_summary["lineage"])
            lineage_kept = lineage_summary["kept_files"]
            latest_name = lineage_kept[0] if lineage_kept else "(none)"
            lineage_latest_parts.append(f"{lineage_name}=>{latest_name}")
        latest = ", ".join(lineage_latest_parts) if lineage_latest_parts else "(none)"
        retention_policy = str(summary.get("retention_policy", "retain_latest_per_lineage"))
        if retention_policy == "archive_all":
            lines.append(
                f"- family=`{family}` table=`{table_name}` lineages=`{summary.get('lineage_count', 0)}` kept=`0` archived=`{archived_counts.get(table_name, 0)}` retention=`archive_all`"
            )
            continue
        lines.append(
            f"- family=`{family}` table=`{table_name}` lineages=`{summary.get('lineage_count', 0)}` kept=`{len(kept_files)}` archived=`{archived_counts.get(table_name, 0)}` latest_per_lineage=`{latest}`"
        )

    lines.append("")
    return "\n".join(lines)


def sqlite_identifier(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def sqlite_type_for_value(value: object) -> str:
    if isinstance(value, bool):
        return "INTEGER"
    if isinstance(value, int):
        return "INTEGER"
    if isinstance(value, float):
        return "REAL"
    return "TEXT"


def normalize_cell_value(value: object) -> object:
    if value is None:
        return None
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, (int, float, str)):
        return value
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, (list, dict, tuple)):
        return json.dumps(value, ensure_ascii=False)
    return str(value)


def sqlite_connect(db_file: Path) -> sqlite3.Connection:
    db_file.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(str(db_file))
    connection.row_factory = sqlite3.Row
    return connection


def sqlite_list_tables(connection: sqlite3.Connection) -> set[str]:
    cursor = connection.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'"
    )
    return {str(row[0]) for row in cursor.fetchall()}


def sqlite_table_columns(connection: sqlite3.Connection, table_name: str) -> set[str]:
    cursor = connection.execute(f"PRAGMA table_info({sqlite_identifier(table_name)})")
    return {str(row[1]) for row in cursor.fetchall()}


def ensure_sqlite_table(connection: sqlite3.Connection, table_name: str, sample_row: dict[str, object]) -> None:
    existing_tables = sqlite_list_tables(connection)
    if table_name not in existing_tables:
        column_defs = []
        for key, value in sample_row.items():
            column_type = sqlite_type_for_value(value)
            suffix = " PRIMARY KEY" if key == "id" else ""
            column_defs.append(f"{sqlite_identifier(key)} {column_type}{suffix}")
        connection.execute(f"CREATE TABLE {sqlite_identifier(table_name)} ({', '.join(column_defs)})")
    else:
        existing_columns = sqlite_table_columns(connection, table_name)
        for key, value in sample_row.items():
            if key in existing_columns:
                continue
            column_type = sqlite_type_for_value(value)
            connection.execute(
                f"ALTER TABLE {sqlite_identifier(table_name)} ADD COLUMN {sqlite_identifier(key)} {column_type}"
            )

    if "content_sha256" in sample_row:
        connection.execute(
            f"CREATE UNIQUE INDEX IF NOT EXISTS {sqlite_identifier(f'{table_name}__content_sha256_uq')} "
            f"ON {sqlite_identifier(table_name)} ({sqlite_identifier('content_sha256')})"
        )
    for index_column in ("batch_id", "source_file", "archived_at_utc", "family", "role", "lineage_key", "block_family", "artifact_round", "artifact_extension", "artifact_kind"):
        if index_column in sample_row:
            connection.execute(
                f"CREATE INDEX IF NOT EXISTS {sqlite_identifier(f'{table_name}__{index_column}_idx')} "
                f"ON {sqlite_identifier(table_name)} ({sqlite_identifier(index_column)})"
            )


def get_sqlite_existing_hashes(connection: sqlite3.Connection, table_name: str) -> set[str]:
    existing_columns = sqlite_table_columns(connection, table_name)
    if "content_sha256" not in existing_columns:
        return set()
    cursor = connection.execute(
        f"SELECT {sqlite_identifier('content_sha256')} FROM {sqlite_identifier(table_name)} "
        f"WHERE {sqlite_identifier('content_sha256')} IS NOT NULL"
    )
    return {str(row[0]) for row in cursor.fetchall()}


def get_sqlite_table_counts(db_file: Path) -> dict[str, int]:
    connection = sqlite_connect(db_file)
    try:
        counts: dict[str, int] = {}
        for table_name in sqlite_list_tables(connection):
            cursor = connection.execute(f"SELECT COUNT(*) FROM {sqlite_identifier(table_name)}")
            counts[table_name] = int(cursor.fetchone()[0])
        return counts
    finally:
        connection.close()


def dedupe_archive_rows_by_content_sha(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    deduped: list[dict[str, object]] = []
    seen_hashes: set[str] = set()
    seen_ids: set[str] = set()
    for row in rows:
        row_hash = str(row.get("content_sha256") or "")
        row_id = str(row.get("id") or "")
        if row_hash:
            if row_hash in seen_hashes:
                continue
            seen_hashes.add(row_hash)
        elif row_id:
            if row_id in seen_ids:
                continue
            seen_ids.add(row_id)
        deduped.append(row)
    return deduped


def get_memory_archive_rows_for_source(
    db_file: Path,
    table_name: str,
    source_file: Path,
) -> list[dict[str, object]]:
    if not db_file.exists():
        return []

    connection = sqlite_connect(db_file)
    try:
        if table_name not in sqlite_list_tables(connection):
            return []
        existing_columns = sqlite_table_columns(connection, table_name)
        if "source_file" not in existing_columns:
            return []
        cursor = connection.execute(
            f"SELECT * FROM {sqlite_identifier(table_name)} "
            f"WHERE {sqlite_identifier('source_file')} = ? "
            f"ORDER BY {sqlite_identifier('archived_at_utc')} ASC, {sqlite_identifier('block_order')} ASC",
            (str(source_file),),
        )
        return [{str(key): normalize_cell_value(value) for key, value in dict(row).items()} for row in cursor.fetchall()]
    finally:
        connection.close()


def merge_governance_subtables_into_coarse_family(db_file: Path, project: str, family: str) -> list[dict[str, object]]:
    if not db_file.exists():
        return []

    coarse_table = f"{slug(project)}__governance__{slug(family)}"
    connection = sqlite_connect(db_file)
    try:
        existing_tables = sorted(
            table_name
            for table_name in sqlite_list_tables(connection)
            if table_name.startswith(f"{coarse_table}_")
        )
        if not existing_tables:
            return []

        rows_to_merge: list[dict[str, object]] = []
        old_table_row_counts: dict[str, int] = {}

        for table_name in existing_tables:
            cursor = connection.execute(f"SELECT * FROM {sqlite_identifier(table_name)}")
            fetched_rows = [{str(key): normalize_cell_value(value) for key, value in dict(row).items()} for row in cursor.fetchall()]
            old_table_row_counts[table_name] = len(fetched_rows)
            for row in fetched_rows:
                row["family"] = family
                source_basename = str(row.get("source_basename") or "")
                if source_basename.endswith(".md"):
                    stem = Path(source_basename).stem
                    parsed_family, suffix = extract_governance_family(stem)
                    if parsed_family == family:
                        row["lineage_key"] = normalize_governance_lineage(suffix)
                rows_to_merge.append(row)
        if not rows_to_merge:
            return []
    finally:
        connection.close()

    summary = upsert_rows_by_table(db_file, {coarse_table: rows_to_merge})

    connection = sqlite_connect(db_file)
    try:
        for table_name in existing_tables:
            connection.execute(f"DROP TABLE IF EXISTS {sqlite_identifier(table_name)}")
        connection.commit()
    finally:
        connection.close()

    dropped_summary = [
        {
            "table": table_name,
            "dropped_after_merge": True,
            "total_rows": old_table_row_counts.get(table_name, 0),
        }
        for table_name in existing_tables
    ]
    return summary + dropped_summary


def upsert_rows_by_table(db_file: Path, table_rows_map: dict[str, list[dict[str, object]]]) -> list[dict[str, object]]:
    connection = sqlite_connect(db_file)
    summary: list[dict[str, object]] = []
    try:
        for table_name, rows in table_rows_map.items():
            if not rows:
                summary.append({
                    "table": table_name,
                    "added": 0,
                    "skipped": 0,
                    "total_rows": 0,
                })
                continue

            normalized_rows = [{str(key): normalize_cell_value(value) for key, value in row.items()} for row in rows]
            ensure_sqlite_table(connection, table_name, normalized_rows[0])
            hashes = get_sqlite_existing_hashes(connection, table_name)
            seen_hashes = set(hashes)
            new_rows = []
            skipped = 0
            for row in normalized_rows:
                row_hash = row.get("content_sha256")
                if row_hash is not None and str(row_hash) in seen_hashes:
                    skipped += 1
                    continue
                if row_hash is not None:
                    seen_hashes.add(str(row_hash))
                new_rows.append(row)

            added = 0
            if new_rows:
                columns = list(new_rows[0].keys())
                placeholders = ", ".join("?" for _ in columns)
                quoted_columns = ", ".join(sqlite_identifier(column) for column in columns)
                connection.executemany(
                    f"INSERT INTO {sqlite_identifier(table_name)} ({quoted_columns}) VALUES ({placeholders})",
                    [[row.get(column) for column in columns] for row in new_rows],
                )
                added = len(new_rows)

            summary.append({
                "table": table_name,
                "added": added,
                "skipped": skipped,
                "total_rows": len(rows),
            })

        connection.commit()
        return summary
    finally:
        connection.close()


def run_memory_mode(args: argparse.Namespace) -> dict[str, object]:
    memory_file = Path(args.memory_file).resolve()
    if not str(memory_file).endswith(".memory.md"):
        raise ValueError(f"Target is not a *.memory.md file: {memory_file}")

    text = memory_file.read_text(encoding="utf-8")
    original_bytes = len(text.encode("utf-8"))
    original_lines = len(text.splitlines())
    role = infer_role(memory_file.name)
    project = infer_project_from_governance_path(memory_file)
    governance_dir = memory_file.parent
    assert_sqlite_only_governance_storage(governance_dir)
    db_input = args.db_path
    db_file = Path(db_input).resolve() if db_input else default_db_file_from_governance(governance_dir)
    table_name = f"{slug(project)}__{slug(role)}__memory_blocks"

    preamble, blocks = split_preamble_and_blocks(text)
    memory_blocks = build_memory_blocks(blocks)
    retained_blocks, archived_blocks = partition_memory_blocks(memory_blocks)
    compactible_blocks = [block for block in memory_blocks if bool(block["compactible"])]

    bytes_exceeded = original_bytes > args.memory_max_bytes
    lines_exceeded = original_lines > args.memory_max_lines

    if not bytes_exceeded and not lines_exceeded:
        return {
            "status": "noop",
            "reason": "below-threshold",
            "mode": "memory",
            "original_bytes": original_bytes,
            "original_lines": original_lines,
            "memory_max_bytes": args.memory_max_bytes,
            "memory_max_lines": args.memory_max_lines,
            "bytes_exceeded": bytes_exceeded,
            "lines_exceeded": lines_exceeded,
            "compactible_blocks": len(compactible_blocks),
            "table": table_name,
            "db_file": str(db_file),
        }

    if not archived_blocks:
        return {
            "status": "noop",
            "reason": "no-archivable-blocks-after-family-retention",
            "mode": "memory",
            "original_bytes": original_bytes,
            "original_lines": original_lines,
            "memory_max_bytes": args.memory_max_bytes,
            "memory_max_lines": args.memory_max_lines,
            "bytes_exceeded": bytes_exceeded,
            "lines_exceeded": lines_exceeded,
            "compactible_blocks": len(compactible_blocks),
            "retain_entries": args.retain_entries,
            "table": table_name,
            "db_file": str(db_file),
        }

    batch_id = batch_id_now()
    archive_rows = build_memory_archive_rows(
        project=project,
        role=role,
        memory_file=memory_file,
        batch_id=batch_id,
        archived_entries=archived_blocks,
        digest_chars=args.digest_chars,
    )

    table_summary: list[dict[str, object]] = []
    if args.apply:
        table_summary = upsert_rows_by_table(db_file, {table_name: archive_rows})

    archived_rows_visible = dedupe_archive_rows_by_content_sha(
        get_memory_archive_rows_for_source(db_file, table_name, memory_file) + archive_rows
    )
    archive_index = build_memory_archive_index(db_file, table_name, batch_id, archived_rows_visible, len(retained_blocks))
    digest_section = build_memory_digest_section(db_file, table_name, batch_id, archived_rows_visible)
    rewritten = rewrite_memory(preamble, retained_blocks, digest_section, archive_index)

    if args.apply:
        memory_file.write_text(rewritten, encoding="utf-8")

    return {
        "status": "applied" if args.apply else "dry-run",
        "mode": "memory",
        "project": project,
        "role": role,
        "table": table_name,
        "db_file": str(db_file),
        "original_bytes": original_bytes,
        "original_lines": original_lines,
        "memory_max_bytes": args.memory_max_bytes,
        "memory_max_lines": args.memory_max_lines,
        "bytes_exceeded": bytes_exceeded,
        "lines_exceeded": lines_exceeded,
        "rewritten_bytes": len(rewritten.encode("utf-8")),
        "rewritten_lines": len(rewritten.splitlines()),
        "compactible_blocks": len(compactible_blocks),
        "archived_entries": len(archive_rows),
        "retained_entries": len(retained_blocks),
        "table_summary": table_summary,
        "memory_file": str(memory_file),
        "batch_id": batch_id,
    }


def prune_empty_directories(root: Path) -> None:
    if not root.exists() or not root.is_dir():
        return
    for current_root, dirs, files in os.walk(root, topdown=False):
        current_path = Path(current_root)
        entries = list(current_path.iterdir())
        if entries:
            continue
        try:
            os.chmod(current_path, 0o777)
        except OSError:
            pass
        if os.name == "nt":
            try:
                os.system(f'attrib -r "{current_path}" >nul 2>nul')
            except OSError:
                pass
        current_path.rmdir()


def run_governance_history_mode(args: argparse.Namespace) -> dict[str, object]:
    governance_dir = Path(args.governance_dir).resolve()
    if not governance_dir.is_dir():
        raise ValueError(f"Target is not a directory: {governance_dir}")
    if governance_dir.name.lower() != "governance":
        raise ValueError(f"Target directory must be a Governance root: {governance_dir}")

    project = infer_project_from_governance_path(governance_dir)
    assert_sqlite_only_governance_storage(governance_dir)
    db_input = args.db_path
    db_file = Path(db_input).resolve() if db_input else default_db_file_from_governance(governance_dir)

    maintenance_summary: list[dict[str, object]] = []
    if args.apply:
        maintenance_summary.extend(merge_governance_subtables_into_coarse_family(db_file, project, "L1_HANDOFF"))
        maintenance_summary.extend(merge_governance_subtables_into_coarse_family(db_file, project, "L1_REWORK"))

    explicit_governance_files = [Path(path).resolve() for path in getattr(args, "governance_files", [])]
    explicit_mode = bool(explicit_governance_files)
    docs = collect_explicit_governance_docs(explicit_governance_files, governance_dir) if explicit_mode else collect_governance_docs(governance_dir)
    if not explicit_mode:
        docs.extend(collect_governance_artifact_docs(governance_dir))
    archived_reason = "explicit_legacy_selection" if explicit_mode else "historical_governance_superseded"

    if not docs:
        if args.apply:
            prune_empty_directories(governance_dir / GOVERNANCE_ARTIFACTS_DIR_NAME)
        return {
            "status": "applied" if args.apply and db_file.exists() else "noop",
            "reason": "no-historical-governance-candidates",
            "mode": "governance-history",
            "selection_mode": "explicit-files" if explicit_mode else "automatic-scan",
            "governance_dir": str(governance_dir),
            "db_file": str(db_file),
            "maintenance_summary": maintenance_summary,
        }

    kept_docs, archived_docs, family_summaries = partition_explicit_governance_docs(docs) if explicit_mode else partition_governance_docs(docs)
    if not archived_docs:
        batch_id = batch_id_now()
        if args.apply and (db_file.exists() or maintenance_summary):
            history_index = build_governance_history_index(project, db_file, family_summaries, batch_id)
            (governance_dir / GOVERNANCE_HISTORY_INDEX_FILE).write_text(history_index, encoding="utf-8")
        return {
            "status": "applied" if args.apply and (db_file.exists() or maintenance_summary) else "noop",
            "reason": "nothing-to-archive-after-latest-retention",
            "mode": "governance-history",
            "selection_mode": "explicit-files" if explicit_mode else "automatic-scan",
            "governance_dir": str(governance_dir),
            "db_file": str(db_file),
            "candidate_docs": len(docs),
            "kept_docs": len(kept_docs),
            "maintenance_summary": maintenance_summary,
            "batch_id": batch_id,
            "index_file": str(governance_dir / GOVERNANCE_HISTORY_INDEX_FILE),
        }

    total_bytes = sum(len(str(doc["content"]).encode("utf-8")) for doc in archived_docs)
    batch_id = batch_id_now()
    archive_rows = build_governance_archive_rows(project, batch_id, archived_docs, args.digest_chars, archived_reason=archived_reason)
    table_rows_map = build_governance_table_map(archive_rows)
    history_index = build_governance_history_index(project, db_file, family_summaries, batch_id)

    table_summary: list[dict[str, object]] = list(maintenance_summary)
    if args.apply:
        table_summary.extend(upsert_rows_by_table(db_file, table_rows_map))
        for doc in archived_docs:
            Path(str(doc["fullPath"])).unlink()
        prune_empty_directories(governance_dir / GOVERNANCE_ARTIFACTS_DIR_NAME)
        history_index = build_governance_history_index(project, db_file, family_summaries, batch_id)
        (governance_dir / GOVERNANCE_HISTORY_INDEX_FILE).write_text(history_index, encoding="utf-8")

    return {
        "status": "applied" if args.apply else "dry-run",
        "mode": "governance-history",
        "selection_mode": "explicit-files" if explicit_mode else "automatic-scan",
        "project": project,
        "governance_dir": str(governance_dir),
        "db_file": str(db_file),
        "candidate_docs": len(docs),
        "kept_docs": len(kept_docs),
        "archived_docs": len(archived_docs),
        "archived_candidate_bytes": total_bytes,
        "families": family_summaries,
        "table_summary": table_summary,
        "batch_id": batch_id,
        "index_file": str(governance_dir / GOVERNANCE_HISTORY_INDEX_FILE),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="govern_legacy_memory.py")
    parser.add_argument("--mode", choices=["memory", "governance-history"], default=DEFAULT_MODE)
    parser.add_argument("--memory-file", dest="memory_file", default="")
    parser.add_argument("--governance-dir", dest="governance_dir", default="")
    parser.add_argument("--governance-file", dest="governance_files", action="append", default=[])
    parser.add_argument("--db-path", dest="db_path", default="")
    parser.add_argument("--max-bytes", dest="max_bytes", type=int, default=DEFAULT_MAX_BYTES)
    parser.add_argument("--memory-max-bytes", dest="memory_max_bytes", type=int, default=DEFAULT_MEMORY_MAX_BYTES)
    parser.add_argument("--memory-max-lines", dest="memory_max_lines", type=int, default=DEFAULT_MEMORY_MAX_LINES)
    parser.add_argument("--retain-entries", dest="retain_entries", type=int, default=DEFAULT_RETAIN_ENTRIES)
    parser.add_argument("--digest-chars", dest="digest_chars", type=int, default=DEFAULT_DIGEST_CHARS)
    parser.add_argument("--apply", action="store_true")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.mode == "memory" and not args.memory_file:
        raise ValueError("Mode=memory requires --memory-file")
    if args.mode == "governance-history" and not args.governance_dir:
        raise ValueError("Mode=governance-history requires --governance-dir")
    if args.max_bytes <= 0:
        raise ValueError("--max-bytes must be a positive integer")
    if args.memory_max_bytes <= 0:
        raise ValueError("--memory-max-bytes must be a positive integer")
    if args.memory_max_lines <= 0:
        raise ValueError("--memory-max-lines must be a positive integer")
    if args.retain_entries < 1:
        raise ValueError("--retain-entries must be >= 1")
    if args.digest_chars < 80:
        raise ValueError("--digest-chars must be >= 80")

    result = run_memory_mode(args) if args.mode == "memory" else run_governance_history_mode(args)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:  # noqa: BLE001
        print(json.dumps({"status": "error", "error": str(exc)}, ensure_ascii=False, indent=2), file=sys.stderr)
        raise SystemExit(1)

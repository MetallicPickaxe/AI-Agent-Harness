from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import capture_evidence_record as capture_mod

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
LIST_ITEM_RE = re.compile(r"^\s*(?:- |\d+\.\s+|\* )", re.MULTILINE)
LEADING_LIST_MARKER_RE = re.compile(r"^\s*(?:- |\* |\d+\.\s+)")
LABEL_VALUE_RE = re.compile(r"^\s*(?:- |\* |\d+\.\s+)?([A-Z0-9_]+):\s*(.+?)\s*$", re.MULTILINE)
VAGUE_BREADTH_RE = re.compile(
    r"\b(multiple|several|various|a few|many places|broadly|across files|across multiple files)\b",
    re.IGNORECASE,
)
CONFIDENCE_RE = re.compile(
    r"\b(verified|confirmed|root cause found|root[- ]cause confirmed|issue is fixed|resolved|correct answer identified|ready for phase[_ ]?8 review)\b",
    re.IGNORECASE,
)
ALLOWED_MATERIAL_DELTAS = {
    "NEW_FACT_ESTABLISHED",
    "PLANNING_OR_PACKET_DELTA_LANDED",
    "CODE_OR_TEST_DELTA_LANDED",
    "BLOCKER_CONFIRMED_WITH_EVIDENCE",
    "HYPOTHESIS_REJECTED_WITH_EVIDENCE",
}
DIAGNOSTIC_REPRODUCTION_STATUSES = {
    "REPRODUCED_IN_SCOPE",
    "PARTIALLY_REPRODUCED_IN_SCOPE",
    "NOT_REPRODUCED_IN_SCOPE",
    "REPRODUCTION_NOT_POSSIBLE_IN_SCOPE",
}
PRE_FIX_REPRODUCTION_STATUSES = {
    "REPRODUCED",
    "NOT_REPRODUCED",
    "UNKNOWN",
    "NOT_APPLICABLE",
}
POST_FIX_REPRODUCTION_STATUSES = {
    "NOT_REPRODUCED",
    "STILL_REPRODUCED",
    "NOT_RETESTED",
    "UNKNOWN",
    "NOT_APPLICABLE",
}
FIX_VERDICT_TIERS = {
    "ROOT_CAUSE_FIXED",
    "SYMPTOM_MITIGATED",
    "WORKAROUND_ONLY",
    "INCONCLUSIVE",
}
ALTERNATIVE_HYPOTHESIS_DISPOSITIONS = {
    "REJECTED_WITH_EVIDENCE",
    "STILL_LIVE",
    "OUT_OF_SCOPE",
}
CRITIQUE_ADJUDICATION_DISPOSITIONS = {
    "CLEARED",
    "LIVE_RISK_CONTINUED",
    "PRESERVED",
    "OVERRIDE_REQUIRED",
}
CRITIQUE_ADJUDICATION_VERDICTS = {
    "BLOCKER_CLEARED",
    "CONTINUE_WITH_LIVE_RISK",
    "BLOCKER_PRESERVED",
    "OVERRIDE_ONLY",
}
CRITIQUE_ADJUDICATION_ROUTES = {
    "ALLOW_ORDINARY_CONTINUATION",
    "ALLOW_CONTINUATION_WITH_LIVE_RISK",
    "RETURN_TO_OWNER_FOR_REWORK",
    "REQUIRE_OVERRIDE",
    "OPERATOR_ESCALATION",
}
CRITIQUE_ADJUDICATING_ROLES = {
    "L2",
    "L1",
    "OPERATOR_OR_HIGHER_AUTHORITY",
}
PLANNING_REQUEST_CORE_STATUSES = {
    "PRESERVED",
    "UNCLEAR",
    "NOT_PRESERVED",
}
WORKLOAD_PRESERVATION_STATUSES = {
    "PRESERVED",
    "REDUCED_WITH_EXPLICIT_FREEZE",
    "REDUCED_WITHOUT_EXPLICIT_FREEZE",
    "UNCLEAR",
}
TASK_SPLIT_COVERAGE_STATUSES = {
    "COVERED_IN_ROUND",
    "DEFERRED_WITH_FREEZE",
    "OUT_OF_ROUND_BY_FREEZE",
    "REOPEN_VIA_FRESH_ROUND",
}
TASK_TREE_COVERAGE_STATUSES = {
    "COVERED_IN_THIS_TREE",
    "DEFERRED_WITH_FROZEN_CARRY_FORWARD",
    "OUT_OF_ROUND_BY_FREEZE",
    "REOPEN_VIA_FRESH_ROUND",
}
ROUND_COMPLETENESS_CONDITIONS = {
    "FULL_REQUEST_COVERAGE",
    "PARTIAL_REQUEST_SEGMENT",
    "SEGMENTED_EXECUTION_TRANCHE",
}
REQUEST_CORE_REVIEW_STATUSES = {
    "PRESERVED",
    "NARROWED",
    "SUBSTITUTED",
    "UNCLEAR",
}
REQUEST_COVERAGE_CLOSURE_STATUSES = {
    "FULLY_ACCOUNTED",
    "PARTIAL_WITH_FROZEN_CARRY_FORWARD",
    "INADEQUATE_ACCOUNTING",
}
REQUEST_COMPLETION_DECLARATIONS = {
    "FULL_ROUND_REQUEST_CLOSED",
    "PARTIAL_REQUEST_FULFILLMENT",
}

EVIDENCE_SUBSECTIONS = [
    "SURFACES_INSPECTED",
    "DECISIVE_CLAIMS",
    "CLAIM_TO_EVIDENCE_BINDINGS",
    "MATERIAL_DELTA",
    "LIVE_UNCERTAINTIES",
    "NEXT_EVIDENCE_NEEDED",
    "OUT_OF_SCOPE_OR_NOT_CHECKED",
]

ALLOW_EMPTY_CONTAINER_SECTIONS = {
    "ARCHITECTURAL_OBSERVATIONS",
    "EVIDENCE_BINDING_BLOCK",
    "FILE_CHANGES",
    "TASK_PACKETS",
}

BASE_REQUIREMENTS = {
    "COMPATIBILITY_CHECK": [
        "ROUND_REFERENCE",
        "INPUT_BASELINE_REFERENCE",
        "COMPATIBILITY_SCOPE",
        "ITEMIZED_COMPATIBILITY_MATRIX",
        "HARD_CONFLICT_AND_ADR_CANDIDATES",
        "SOFT_CONFLICT_AND_EXTENSION_NOTES",
        "L1_REVIEW_HANDOFF",
        "EVIDENCE_BINDING_BLOCK",
    ],
    "TASK_SPLIT_STRATEGY": [
        "ROUND_REFERENCE",
        "INPUT_BASELINE_REFERENCE",
        "REQUEST_CORE_REFERENCE",
        "REQUEST_CORE_PRESERVATION_TEST",
        "REQUEST_COVERAGE_INDEX",
        "UNMAPPED_REQUEST_ITEMS",
        "SPLIT_OBJECTIVE",
        "SPLIT_PRINCIPLES",
        "TASK_GROUPING_AND_ORDERING",
        "RISK_AND_DEPENDENCY_MODEL",
        "HANDOFF_IMPLICATIONS",
        "L1_REVIEW_HANDOFF",
        "EVIDENCE_BINDING_BLOCK",
    ],
    "TASK_TREE": [
        "ROUND_REFERENCE",
        "CHANGE_REFERENCE",
        "REQUEST_CORE_REFERENCE",
        "REQUEST_CORE_PRESERVATION_TEST",
        "REQUEST_COVERAGE_INDEX",
        "TASK_PACKET_INDEX",
        "PLANNING_REVIEW_GATE",
        "ROUND_COMPLETENESS_CONDITION",
        "UNMAPPED_REQUEST_ITEMS",
        "EVIDENCE_BINDING_BLOCK",
        "TASK_PACKETS",
    ],
    "ATOMIC_WORK_SCOPE": [
        "ROUND_REFERENCE",
        "ROLE_ID",
        "ATOM_INDEX",
        "REQUEST_CORE_REFERENCE",
        "REQUEST_CORE_PRESERVATION_TEST",
    ],
    "TASK_DEFINITION": [
        "TASK_ID",
        "DESCRIPTION",
        "SCOPE",
        "READ_REQUIRED",
        "EXECUTION_PRECONDITIONS",
        "PRECONDITION_OWNER",
        "REQUIRED_TESTS",
        "TEST_VERIFICATION_TIER",
        "TEST_EXECUTION_BUDGET",
        "PACKET_EVIDENCE_BASIS",
        "DEFINITION_OF_DONE",
        "ESCALATION_CONDITIONS",
    ],
    "INITIAL_RECON_REQUEST": [
        "ROUND_REFERENCE",
        "REQUEST_ID",
        "ENTRY_CONTEXT",
        "TARGET_SLICE",
        "STARTING_QUESTIONS",
        "MINIMUM_EXPECTED_OUTPUT",
        "STOP_LINE",
        "FORBIDDEN_EXPANSION",
        "ROUTING_NOTE",
        "EVIDENCE_BINDING_BLOCK",
    ],
    "RECON_SCOPE": [
        "ROUND_REFERENCE",
        "RECON_UNIT_INDEX",
        "EVIDENCE_BINDING_BLOCK",
    ],
    "DIAGNOSTIC_REPORT": [
        "ROUND_REFERENCE",
        "INVESTIGATION_SCOPE_REFERENCE",
        "HYPOTHESIS_UNDER_TEST",
        "REPRODUCTION_STATUS",
        "INVESTIGATION_METHOD",
        "EVIDENCE_CHAIN",
        "HYPOTHESIS_DISPOSITION",
        "ALTERNATIVE_HYPOTHESIS_DISPOSITION",
        "FIX_DIRECTION_VIABILITY",
        "RECOMMENDED_CORRECTION_OR_NEXT_SCOPE",
        "EVIDENCE_BINDING_BLOCK",
        "REPLAYABLE_VERIFICATION_PACK",
    ],
    "TEST_EVIDENCE_REPORT": [
        "ROUND_REFERENCE",
        "TASK_REFERENCE",
        "EXECUTION_CONTEXT",
        "REPRODUCTION_STATUS",
        "TEST_SELECTION_PROOF",
        "RESULT_COUNTS",
        "FAILED_TEST_INVENTORY",
        "EQUIVALENCE_OR_SCOPE_MARKER",
        "OPEN_LIMITATIONS_OR_NONRUNS",
        "FIX_VERDICT_TIER",
        "EVIDENCE_BINDING_BLOCK",
        "REPLAYABLE_VERIFICATION_PACK",
    ],
    "DIFF_INTERPRETATION": [
        "ROUND_REFERENCE",
        "TASK_REFERENCE",
        "FILE_CHANGES",
        "MODULE_IMPACT",
        "PUBLIC_CONTRACT_ANALYSIS",
        "ARCHITECTURAL_IMPACT",
        "BEHAVIORAL_IMPACT",
        "TEST_SYNC_STATUS",
        "RISK_LEVEL",
        "GOVERNANCE_RECOMMENDATION",
        "EVIDENCE_BINDING_BLOCK",
    ],
    "L3_EXECUTION_SUMMARY": [
        "ROUND_REFERENCE",
        "SUMMARY_SCOPE_REFERENCE",
        "COVERED_TASK_SET",
        "COMPLETION_STATUS",
        "PER_TASK_ARTIFACT_INVENTORY",
        "CHANGED_FILE_INVENTORY",
        "AGGREGATE_TEST_RESULT_ROLLUP",
        "OPEN_BLOCKERS_OR_UNRESOLVED_EXCEPTIONS",
        "VERIFICATION_PACK_INVENTORY",
        "FINAL_HANDOFF_MARKER",
        "EVIDENCE_BINDING_BLOCK",
    ],
    "L1_INTEGRATION_REVIEW": [
        "ROUND_REFERENCE",
        "REVIEW_SCOPE",
        "INPUT_EVIDENCE_INVENTORY",
        "VALIDATOR_STATUS",
        "DECISION_OUTPUT",
        "FINDING_INDEX",
        "REVIEW_CHECKLIST_SUMMARY",
        "MATERIAL_DELTA_INVENTORY",
        "FOLLOW_UP_ARTIFACTS",
        "UNRESOLVED_ALTERNATIVES",
        "REQUEST_CORE_PRESERVATION_STATUS",
        "REQUEST_COVERAGE_CLOSURE_STATUS",
        "CLAIM_BINDING_ADEQUACY",
        "APPROVAL_BASIS",
        "EVIDENCE_BINDING_BLOCK",
        "DECISION_RATIONALE",
    ],
    "L1_REWORK_BRIEF": [
        "ROUND_REFERENCE",
        "REWORK_ID",
        "REVIEW_REFERENCE",
        "TARGET_ROLE_AND_SCOPE",
        "FINDING_REFERENCE",
        "REWORK_CLASS",
        "REWORK_OBJECTIVE",
        "REQUIRED_CORRECTIONS",
        "FORBIDDEN_INTERPRETATIONS",
        "REQUIRED_EVIDENCE_ON_RETURN",
        "RETURN_VALIDATOR_EXPECTATION",
        "RE_REVIEW_GATE",
        "ROUTING_NOTE",
        "EVIDENCE_BINDING_BLOCK",
    ],
    "L1_WORK_SUMMARY": [
        "ROUND_REFERENCE",
        "ROLE_REFERENCE",
        "REQUEST_CORE_REFERENCE",
        "SUMMARY_SCOPE_REFERENCE",
        "COVERED_ATOM_SET",
        "COMPLETION_STATUS",
        "REQUEST_CORE_PRESERVATION_STATUS",
        "REQUEST_COMPLETION_DECLARATION",
        "UNCOVERED_REQUEST_ITEMS",
        "PER_ATOM_ARTIFACT_INVENTORY",
        "MATERIAL_DELTA_INVENTORY",
        "OPEN_BLOCKERS_OR_UNRESOLVED_EXCEPTIONS",
        "FINAL_HANDOFF_MARKER",
        "EVIDENCE_BINDING_BLOCK",
    ],
    "L2_WORK_SUMMARY": [
        "ROUND_REFERENCE",
        "ROLE_REFERENCE",
        "REQUEST_CORE_REFERENCE",
        "SUMMARY_SCOPE_REFERENCE",
        "COVERED_ATOM_SET",
        "COMPLETION_STATUS",
        "REQUEST_CORE_PRESERVATION_STATUS",
        "REQUEST_COMPLETION_DECLARATION",
        "UNCOVERED_REQUEST_ITEMS",
        "PER_ATOM_ARTIFACT_INVENTORY",
        "MATERIAL_DELTA_INVENTORY",
        "OPEN_BLOCKERS_OR_UNRESOLVED_EXCEPTIONS",
        "FINAL_HANDOFF_MARKER",
        "EVIDENCE_BINDING_BLOCK",
    ],
    "RECON_ARTIFACT": [
        "ROUND_REFERENCE",
        "PROJECT_METADATA",
        "DIRECTORY_STRUCTURE_MAP",
        "MODULE_INDEX",
        "DOMAIN_MODEL_MAP",
        "EXECUTION_FLOW_GRAPH",
        "UNKNOWN_AREAS",
        "EVIDENCE_BINDING_BLOCK",
    ],
    "REPLAYABLE_VERIFICATION_PACK": [
        "PACK_REFERENCE",
        "VERIFICATION_TARGET",
        "INPUT_SAMPLE_OR_SELECTOR",
        "REPRODUCTION_COMMAND",
        "EXPECTED_OBSERVATION",
        "ACTUAL_OBSERVATION",
        "ENVIRONMENT_OR_PRECONDITION",
        "LIMITATIONS",
    ],
    "CRITIQUE_REPORT": [
        "ROUND_REFERENCE",
        "TARGET_REFERENCE",
        "INPUT_SURFACE_INVENTORY",
        "DECISIVE_CLAIMS_UNDER_CHALLENGE",
        "FINDING_INDEX",
        "ALTERNATIVE_HYPOTHESES",
        "CROSS_SURFACE_CONTRADICTIONS",
        "MINIMUM_FALSIFICATION_TESTS",
        "RISK_RANKING",
        "OWNER_RETURN_ROUTE",
        "CRITIC_VERDICT",
        "EVIDENCE_BINDING_BLOCK",
        "CONCISE_RATIONALE",
    ],
    "CRITIQUE_RESPONSE": [
        "ROUND_REFERENCE",
        "CRITIQUE_REFERENCE",
        "TARGET_ARTIFACT_REFERENCE",
        "OWNER_RESPONSE_POSITION",
        "FINDING_RESPONSE_INDEX",
        "REVISED_SURFACE_INVENTORY",
        "COUNTER_EVIDENCE_BINDINGS",
        "ALTERNATIVE_HYPOTHESIS_DISPOSITION",
        "OWNER_RETURN_ACTION",
        "REQUESTED_NEXT_ROUTE",
        "EVIDENCE_BINDING_BLOCK",
        "CONCISE_RATIONALE",
    ],
    "CRITIQUE_ADJUDICATION": [
        "ROUND_REFERENCE",
        "CRITIQUE_REFERENCE",
        "CRITIQUE_RESPONSE_REFERENCE",
        "TARGET_ARTIFACT_REFERENCE",
        "ADJUDICATING_ROLE",
        "FINDING_ADJUDICATION_INDEX",
        "LIVE_RISK_CARRY_FORWARD",
        "AUTHORIZED_NEXT_ROUTE",
        "CRITIQUE_ADJUDICATION_VERDICT",
        "EVIDENCE_BINDING_BLOCK",
        "CONCISE_RATIONALE",
    ],
    "OVERRIDE_RECORD": [
        "ROUND_REFERENCE",
        "OVERRIDE_REFERENCE",
        "TARGET_ARTIFACT_REFERENCE",
        "GATE_OR_CRITIQUE_REFERENCE",
        "OVERRIDDEN_SIGNALS",
        "OVERRIDDEN_FINDING_REFERENCE",
        "OVERRIDE_AUTHORITY",
        "JUSTIFICATION",
        "RISK_ACCEPTANCE",
        "NEXT_ROUTE",
        "OVERRIDE_STATUS",
        "EVIDENCE_BINDING_BLOCK",
        "CONCISE_RATIONALE",
    ],
    "HANDOFF_PACKET": [
        "ROUND_REFERENCE",
        "TARGET_ARTIFACT_REFERENCE",
        "TARGET_ARTIFACT_TYPE",
        "HANDOFF_STATUS",
        "NEXT_OWNER_OR_REVIEWER",
        "GATE_RESULT_SUMMARY",
        "ARTIFACT_BUNDLE_INVENTORY",
        "REENTRY_ROUTE_STATUS",
        "AUTO_RETURN_ACTIONS",
        "AUTO_CAPTURED_RECORDS",
        "BUNDLE_COMPLETENESS_STATUS",
        "REQUIRED_ACTIONS",
        "BLOCKING_ITEMS",
        "EVIDENCE_BINDING_BLOCK",
        "CONCISE_HANDOFF_NOTE",
    ],
}


def normalize_heading(raw: str) -> str:
    text = raw.strip()
    text = re.sub(r"^[0-9]+(?:\.[0-9]+)*\.\s*", "", text)
    text = re.sub(r"`", "", text)
    text = re.sub(r"[^A-Za-z0-9]+", "_", text)
    text = re.sub(r"_+", "_", text).strip("_")
    return text.upper()


def parse_sections(text: str) -> dict[str, list[str]]:
    lines = text.splitlines()
    matches: list[tuple[int, str]] = []
    for index, line in enumerate(lines):
        match = HEADING_RE.match(line)
        if match:
            matches.append((index, normalize_heading(match.group(2))))
    sections: dict[str, list[str]] = {}
    for pos, (start, heading) in enumerate(matches):
        end = matches[pos + 1][0] if pos + 1 < len(matches) else len(lines)
        body = "\n".join(lines[start + 1 : end]).strip()
        sections.setdefault(heading, []).append(body)
    return sections


def infer_artifact_type(path: Path) -> str | None:
    name = path.name.upper()
    if name.startswith("COMPATIBILITY_CHECK_"):
        return "COMPATIBILITY_CHECK"
    if name.startswith("TASK_SPLIT_STRATEGY_"):
        return "TASK_SPLIT_STRATEGY"
    if name.startswith("TASK_TREE_"):
        return "TASK_TREE"
    if name.startswith("ATOMIC_WORK_SCOPE_"):
        return "ATOMIC_WORK_SCOPE"
    if name.startswith("INITIAL_RECON_REQUEST_"):
        return "INITIAL_RECON_REQUEST"
    if name.startswith("RECON_SCOPE_"):
        return "RECON_SCOPE"
    if name.startswith("DIAGNOSTIC_REPORT_"):
        return "DIAGNOSTIC_REPORT"
    if name.startswith("TEST_EVIDENCE_REPORT_"):
        return "TEST_EVIDENCE_REPORT"
    if name.startswith("L3_DIFF_INTERPRETATION_"):
        return "DIFF_INTERPRETATION"
    if name.startswith("L3_EXECUTION_SUMMARY_"):
        return "L3_EXECUTION_SUMMARY"
    if name.startswith("L1_INTEGRATION_REVIEW_"):
        return "L1_INTEGRATION_REVIEW"
    if name.startswith("L1_REWORK_BRIEF_"):
        return "L1_REWORK_BRIEF"
    if name.startswith("L1_WORK_SUMMARY_"):
        return "L1_WORK_SUMMARY"
    if name.startswith("L2_WORK_SUMMARY_"):
        return "L2_WORK_SUMMARY"
    if name.startswith("L3_RECON_UNIT_") or name.startswith("GLOBAL_RECON_"):
        return "RECON_ARTIFACT"
    if name.startswith("REPLAYABLE_VERIFICATION_PACK_"):
        return "REPLAYABLE_VERIFICATION_PACK"
    if name.startswith("CRITIQUE_REPORT_"):
        return "CRITIQUE_REPORT"
    if name.startswith("CRITIQUE_RESPONSE_"):
        return "CRITIQUE_RESPONSE"
    if name.startswith("CRITIQUE_ADJUDICATION_"):
        return "CRITIQUE_ADJUDICATION"
    if name.startswith("OVERRIDE_RECORD_"):
        return "OVERRIDE_RECORD"
    if name.startswith("HANDOFF_PACKET_"):
        return "HANDOFF_PACKET"
    return None


def first_content(sections: dict[str, list[str]], key: str) -> str:
    values = sections.get(key, [])
    if not values:
        return ""
    content = values[0]
    stripped = content.strip()
    if "\n" not in stripped:
        return LEADING_LIST_MARKER_RE.sub("", stripped)
    return content


def labeled_values(content: str) -> dict[str, list[str]]:
    values: dict[str, list[str]] = {}
    for label, value in LABEL_VALUE_RE.findall(content):
        values.setdefault(label.upper(), []).append(value.strip())
    return values


def first_labeled_value(content: str, label: str) -> str:
    items = labeled_values(content).get(label.upper(), [])
    return items[0] if items else ""


def contains_list_structure(content: str) -> bool:
    return bool(LIST_ITEM_RE.search(content))


def contains_literal_none(content: str) -> bool:
    return content.strip().upper() in {"NONE", "N/A"}


def contains_label(content: str, label: str) -> bool:
    return label.upper() in content.upper()


def artifact_fingerprint(path: Path) -> str:
    digest = hashlib.sha256(path.read_bytes()).hexdigest().upper()
    return f"SHA256:{digest}"


def material_delta_tokens(content: str) -> set[str]:
    tokens = set(re.findall(r"[A-Z_]{3,}", content.upper()))
    return tokens & ALLOWED_MATERIAL_DELTAS


def validate_evidence_block(sections: dict[str, list[str]], errors: list[str], warnings: list[str], text: str) -> None:
    for key in EVIDENCE_SUBSECTIONS:
        if key not in sections:
            errors.append(f"Missing evidence subsection: {key}")
        elif not first_content(sections, key).strip():
            errors.append(f"Empty evidence subsection: {key}")

    surfaces = first_content(sections, "SURFACES_INSPECTED")
    claims = first_content(sections, "DECISIVE_CLAIMS")
    bindings = first_content(sections, "CLAIM_TO_EVIDENCE_BINDINGS")
    material_delta = first_content(sections, "MATERIAL_DELTA")
    live_uncertainties = first_content(sections, "LIVE_UNCERTAINTIES").strip()
    next_evidence = first_content(sections, "NEXT_EVIDENCE_NEEDED").strip()

    if surfaces:
        if not contains_label(surfaces, "SURFACE_ID"):
            errors.append("SURFACES_INSPECTED must enumerate explicit SURFACE_ID values")
        if VAGUE_BREADTH_RE.search(surfaces):
            warnings.append("SURFACES_INSPECTED contains vague breadth wording; enumerate exact surfaces")
        if not contains_list_structure(surfaces) and surfaces.upper().count("SURFACE_ID") > 1:
            warnings.append("SURFACES_INSPECTED has no obvious list structure")

    if claims:
        if not contains_label(claims, "CLAIM_ID"):
            errors.append("DECISIVE_CLAIMS must enumerate explicit CLAIM_ID values")
        if not contains_list_structure(claims) and claims.upper().count("CLAIM_ID") > 1:
            warnings.append("DECISIVE_CLAIMS has no obvious list structure")

    if bindings:
        if not contains_label(bindings, "CLAIM_ID"):
            errors.append("CLAIM_TO_EVIDENCE_BINDINGS must label CLAIM_ID values")
        if not contains_label(bindings, "SURFACE_ID"):
            errors.append("CLAIM_TO_EVIDENCE_BINDINGS must label SURFACE_ID values")
        if "PROVES" not in bindings.upper() and "WHAT_THIS_PROVES" not in bindings.upper():
            warnings.append("CLAIM_TO_EVIDENCE_BINDINGS does not visibly label what each observation proves")
        if "NOT_YET_PROVEN" not in bindings.upper() and "PROOF_BOUNDARY" not in bindings.upper():
            warnings.append("CLAIM_TO_EVIDENCE_BINDINGS does not visibly label proof boundary")

    delta_tokens = material_delta_tokens(material_delta)
    if not delta_tokens:
        errors.append("MATERIAL_DELTA must include at least one allowed canonical delta value")
    elif material_delta.strip() in delta_tokens:
        warnings.append("MATERIAL_DELTA records only the status token and lacks supporting detail")
    if contains_literal_none(material_delta):
        errors.append("MATERIAL_DELTA may not be NONE")

    if live_uncertainties == "NONE" and next_evidence not in {"NONE", ""}:
        warnings.append("NEXT_EVIDENCE_NEEDED is populated while LIVE_UNCERTAINTIES is NONE")
    if live_uncertainties not in {"NONE", ""} and next_evidence in {"NONE", ""}:
        warnings.append("LIVE_UNCERTAINTIES exists but NEXT_EVIDENCE_NEEDED is empty/NONE")

    if CONFIDENCE_RE.search(text) and ("CLAIM_ID" not in bindings.upper() or "SURFACE_ID" not in bindings.upper()):
        warnings.append("High-confidence language appears without strong structured claim-to-evidence bindings")


def validate_replayable_pack_reference(sections: dict[str, list[str]], artifact_type: str, warnings: list[str]) -> None:
    if artifact_type not in {"DIAGNOSTIC_REPORT", "TEST_EVIDENCE_REPORT"}:
        return
    pack_ref = first_content(sections, "REPLAYABLE_VERIFICATION_PACK").strip()
    if pack_ref in {"", "NONE"}:
        warnings.append("REPLAYABLE_VERIFICATION_PACK is absent; ensure the conclusion is truly non-replayable")


def validate_replayable_pack(sections: dict[str, list[str]], warnings: list[str]) -> None:
    command = first_content(sections, "REPRODUCTION_COMMAND").strip()
    expected = first_content(sections, "EXPECTED_OBSERVATION").strip()
    actual = first_content(sections, "ACTUAL_OBSERVATION").strip()
    if command in {"", "NONE"}:
        warnings.append("REPRODUCTION_COMMAND should be rerunnable as written")
    if expected in {"", "NONE"}:
        warnings.append("EXPECTED_OBSERVATION is missing/empty")
    if actual in {"", "NONE"}:
        warnings.append("ACTUAL_OBSERVATION is missing/empty")


def section_mentions_any_token(text: str, allowed: set[str]) -> bool:
    upper = text.upper()
    return any(token in upper for token in allowed)


def validate_diagnostic_report(sections: dict[str, list[str]], errors: list[str], warnings: list[str]) -> None:
    reproduction = first_content(sections, "REPRODUCTION_STATUS").strip()
    reproduction_upper = reproduction.upper()
    if "IN_SCOPE_REPRODUCTION_STATUS" not in reproduction_upper:
        errors.append("REPRODUCTION_STATUS must include IN_SCOPE_REPRODUCTION_STATUS")
    if "REPRODUCTION_LIMITATION" not in reproduction_upper:
        errors.append("REPRODUCTION_STATUS must include REPRODUCTION_LIMITATION")
    if not section_mentions_any_token(reproduction, DIAGNOSTIC_REPRODUCTION_STATUSES):
        errors.append("REPRODUCTION_STATUS must use one allowed IN_SCOPE_REPRODUCTION_STATUS value")

    disposition = first_content(sections, "HYPOTHESIS_DISPOSITION").strip().upper()
    if disposition not in {"CONFIRMED", "REJECTED", "INCONCLUSIVE"}:
        errors.append("HYPOTHESIS_DISPOSITION must be CONFIRMED / REJECTED / INCONCLUSIVE")

    alternatives = first_content(sections, "ALTERNATIVE_HYPOTHESIS_DISPOSITION").strip()
    if alternatives not in {"", "NONE"}:
        alternatives_upper = alternatives.upper()
        if "DISPOSITION" not in alternatives_upper:
            errors.append("ALTERNATIVE_HYPOTHESIS_DISPOSITION should visibly enumerate DISPOSITION values")
        if not section_mentions_any_token(alternatives, ALTERNATIVE_HYPOTHESIS_DISPOSITIONS):
            errors.append("ALTERNATIVE_HYPOTHESIS_DISPOSITION must use REJECTED_WITH_EVIDENCE / STILL_LIVE / OUT_OF_SCOPE")
        if "HYPOTHESIS_SUMMARY" not in alternatives_upper:
            warnings.append("ALTERNATIVE_HYPOTHESIS_DISPOSITION should visibly enumerate HYPOTHESIS_SUMMARY items")

    viability = first_content(sections, "FIX_DIRECTION_VIABILITY").strip().upper()
    if viability not in {"VIABLE", "PARTIALLY_VIABLE", "INFEASIBLE"}:
        errors.append("FIX_DIRECTION_VIABILITY must be VIABLE / PARTIALLY_VIABLE / INFEASIBLE")

    if disposition == "CONFIRMED" and section_mentions_any_token(alternatives, {"STILL_LIVE"}):
        warnings.append("HYPOTHESIS_DISPOSITION is CONFIRMED while ALTERNATIVE_HYPOTHESIS_DISPOSITION still preserves STILL_LIVE alternatives")
    if disposition == "CONFIRMED" and section_mentions_any_token(reproduction, {"NOT_REPRODUCED_IN_SCOPE", "REPRODUCTION_NOT_POSSIBLE_IN_SCOPE"}):
        warnings.append("Confirmed diagnostic result should explain why certainty stands despite missing in-scope reproduction")


def validate_test_evidence_report(sections: dict[str, list[str]], errors: list[str], warnings: list[str]) -> None:
    reproduction = first_content(sections, "REPRODUCTION_STATUS").strip()
    reproduction_upper = reproduction.upper()
    if "PRE_FIX_STATUS" not in reproduction_upper:
        errors.append("REPRODUCTION_STATUS must include PRE_FIX_STATUS")
    if "POST_FIX_STATUS" not in reproduction_upper:
        errors.append("REPRODUCTION_STATUS must include POST_FIX_STATUS")
    if "REPRODUCTION_LIMITATION" not in reproduction_upper:
        errors.append("REPRODUCTION_STATUS must include REPRODUCTION_LIMITATION")
    if not section_mentions_any_token(reproduction, PRE_FIX_REPRODUCTION_STATUSES):
        errors.append("REPRODUCTION_STATUS must use one allowed PRE_FIX_STATUS value")
    if not section_mentions_any_token(reproduction, POST_FIX_REPRODUCTION_STATUSES):
        errors.append("REPRODUCTION_STATUS must use one allowed POST_FIX_STATUS value")

    verdict_text = first_content(sections, "FIX_VERDICT_TIER").strip().upper()
    verdict = next((token for token in FIX_VERDICT_TIERS if token in verdict_text), "")
    if verdict not in FIX_VERDICT_TIERS:
        errors.append("FIX_VERDICT_TIER must be ROOT_CAUSE_FIXED / SYMPTOM_MITIGATED / WORKAROUND_ONLY / INCONCLUSIVE")

    if verdict == "ROOT_CAUSE_FIXED" and "STILL_REPRODUCED" in reproduction_upper:
        errors.append("ROOT_CAUSE_FIXED is invalid when POST_FIX_STATUS still shows STILL_REPRODUCED")
    if verdict == "ROOT_CAUSE_FIXED" and any(token in reproduction_upper for token in {"PRE_FIX_STATUS: NOT_REPRODUCED", "PRE_FIX_STATUS: UNKNOWN"}):
        warnings.append("ROOT_CAUSE_FIXED should be used cautiously when the pre-fix symptom was not directly reproduced")
    if verdict != "INCONCLUSIVE" and "POST_FIX_STATUS: NOT_RETESTED" in reproduction_upper:
        warnings.append("A non-INCONCLUSIVE FIX_VERDICT_TIER with POST_FIX_STATUS = NOT_RETESTED should be justified carefully")
    if verdict in {"SYMPTOM_MITIGATED", "WORKAROUND_ONLY"} and first_content(sections, "OPEN_LIMITATIONS_OR_NONRUNS").strip().upper() in {"", "NONE"}:
        warnings.append("SYMPTOM_MITIGATED / WORKAROUND_ONLY should usually preserve OPEN_LIMITATIONS_OR_NONRUNS or explain why none remain")


def validate_critique_report(sections: dict[str, list[str]], errors: list[str], warnings: list[str]) -> None:
    target_reference = first_content(sections, "TARGET_REFERENCE")
    target_fingerprint = first_labeled_value(target_reference, "TARGET_ARTIFACT_FINGERPRINT").strip().upper()
    if not target_fingerprint:
        errors.append("TARGET_REFERENCE must include TARGET_ARTIFACT_FINGERPRINT")
    elif not target_fingerprint.startswith("SHA256:"):
        errors.append("TARGET_ARTIFACT_FINGERPRINT must use SHA256:<HEX> form")
    verdict = first_content(sections, "CRITIC_VERDICT").strip().upper()
    if verdict not in {"NO_MATERIAL_OBJECTION", "NON_BLOCKING_RISK", "REWORK_REQUIRED", "ESCALATE"}:
        errors.append("CRITIC_VERDICT must be NO_MATERIAL_OBJECTION / NON_BLOCKING_RISK / REWORK_REQUIRED / ESCALATE")
    findings = first_content(sections, "FINDING_INDEX")
    if verdict == "NO_MATERIAL_OBJECTION" and findings not in {"", "NONE"} and "FINDING_ID" in findings.upper():
        warnings.append("NO_MATERIAL_OBJECTION critique still lists material findings")
    alternatives = first_content(sections, "ALTERNATIVE_HYPOTHESES").strip()
    contradictions = first_content(sections, "CROSS_SURFACE_CONTRADICTIONS").strip()
    falsification = first_content(sections, "MINIMUM_FALSIFICATION_TESTS").strip()
    risk_ranking = first_content(sections, "RISK_RANKING").strip().upper()
    if verdict == "NON_BLOCKING_RISK" and findings in {"", "NONE"}:
        warnings.append("NON_BLOCKING_RISK critique should visibly preserve at least one bounded non-blocking finding")
    if verdict == "NON_BLOCKING_RISK" and alternatives in {"", "NONE"} and contradictions in {"", "NONE"}:
        warnings.append("NON_BLOCKING_RISK critique should usually preserve one live alternative, bounded uncertainty, or exact carry-forward pressure point")
    if verdict in {"REWORK_REQUIRED", "ESCALATE"} and alternatives in {"", "NONE"}:
        warnings.append("Blocking critique should usually preserve at least one explicit alternative hypothesis")
    if verdict in {"REWORK_REQUIRED", "ESCALATE"} and falsification in {"", "NONE"}:
        warnings.append("Blocking critique should usually propose at least one minimum falsification test")
    if "FINDING_ID" in findings.upper() and "RISK_LEVEL" not in findings.upper():
        warnings.append("FINDING_INDEX should visibly rank each finding with RISK_LEVEL")
    if contradictions not in {"", "NONE"} and "CONTRADICTION" not in contradictions.upper():
        warnings.append("CROSS_SURFACE_CONTRADICTIONS should state exact contradiction language rather than generic prose")
    if risk_ranking not in {"", "NONE"} and "RANK" not in risk_ranking:
        warnings.append("RISK_RANKING should visibly enumerate ranked critique pressure points")


def validate_critique_response(sections: dict[str, list[str]], errors: list[str], warnings: list[str]) -> None:
    target_reference = first_content(sections, "TARGET_ARTIFACT_REFERENCE")
    critique_target_fingerprint = first_labeled_value(target_reference, "CRITIQUE_TARGET_ARTIFACT_FINGERPRINT").strip().upper()
    current_target_fingerprint = first_labeled_value(target_reference, "CURRENT_TARGET_ARTIFACT_FINGERPRINT").strip().upper()
    if not critique_target_fingerprint:
        errors.append("TARGET_ARTIFACT_REFERENCE must include CRITIQUE_TARGET_ARTIFACT_FINGERPRINT")
    elif not critique_target_fingerprint.startswith("SHA256:"):
        errors.append("CRITIQUE_TARGET_ARTIFACT_FINGERPRINT must use SHA256:<HEX> form")
    if not current_target_fingerprint:
        errors.append("TARGET_ARTIFACT_REFERENCE must include CURRENT_TARGET_ARTIFACT_FINGERPRINT")
    elif not current_target_fingerprint.startswith("SHA256:"):
        errors.append("CURRENT_TARGET_ARTIFACT_FINGERPRINT must use SHA256:<HEX> form")
    position = first_content(sections, "OWNER_RESPONSE_POSITION").strip().upper()
    if position not in {"ACCEPT_AND_REVISE", "REBUT_WITH_BOUND_EVIDENCE", "REQUEST_ESCALATION"}:
        errors.append("OWNER_RESPONSE_POSITION must be ACCEPT_AND_REVISE / REBUT_WITH_BOUND_EVIDENCE / REQUEST_ESCALATION")
    next_route = first_content(sections, "REQUESTED_NEXT_ROUTE").strip().upper()
    if next_route not in {"RETURN_FOR_FRESH_CRITIQUE", "RETURN_TO_REVIEWER", "OPERATOR_ESCALATION"}:
        errors.append("REQUESTED_NEXT_ROUTE must be RETURN_FOR_FRESH_CRITIQUE / RETURN_TO_REVIEWER / OPERATOR_ESCALATION")
    findings = first_content(sections, "FINDING_RESPONSE_INDEX")
    if "FINDING_ID" not in findings.upper():
        warnings.append("FINDING_RESPONSE_INDEX should cite exact FINDING_ID values")
    revised_surfaces = first_content(sections, "REVISED_SURFACE_INVENTORY").strip()
    counter_evidence = first_content(sections, "COUNTER_EVIDENCE_BINDINGS").strip()
    alternatives = first_content(sections, "ALTERNATIVE_HYPOTHESIS_DISPOSITION").strip()
    if position == "ACCEPT_AND_REVISE" and revised_surfaces in {"", "NONE"}:
        errors.append("ACCEPT_AND_REVISE response must enumerate REVISED_SURFACE_INVENTORY")
    if position == "REBUT_WITH_BOUND_EVIDENCE":
        if "CLAIM_ID" not in counter_evidence.upper() or "SURFACE_ID" not in counter_evidence.upper():
            errors.append("REBUT_WITH_BOUND_EVIDENCE response must enumerate exact COUNTER_EVIDENCE_BINDINGS with CLAIM_ID and SURFACE_ID")
    if position == "REQUEST_ESCALATION" and next_route != "OPERATOR_ESCALATION":
        errors.append("REQUEST_ESCALATION response must route to OPERATOR_ESCALATION")
    if (
        position != "REQUEST_ESCALATION"
        and critique_target_fingerprint
        and current_target_fingerprint
        and critique_target_fingerprint != current_target_fingerprint
        and next_route not in {"RETURN_FOR_FRESH_CRITIQUE", "RETURN_TO_REVIEWER"}
    ):
        errors.append("Revision drift between critique target and current target requires REQUESTED_NEXT_ROUTE = RETURN_FOR_FRESH_CRITIQUE or RETURN_TO_REVIEWER")
    if alternatives not in {"", "NONE"}:
        alternatives_upper = alternatives.upper()
        if "DISPOSITION" not in alternatives_upper:
            errors.append("ALTERNATIVE_HYPOTHESIS_DISPOSITION should visibly enumerate DISPOSITION values")
        if not section_mentions_any_token(alternatives, ALTERNATIVE_HYPOTHESIS_DISPOSITIONS):
            errors.append("ALTERNATIVE_HYPOTHESIS_DISPOSITION must use REJECTED_WITH_EVIDENCE / STILL_LIVE / OUT_OF_SCOPE")
        if "HYPOTHESIS_SUMMARY" not in alternatives_upper:
            warnings.append("ALTERNATIVE_HYPOTHESIS_DISPOSITION should visibly enumerate HYPOTHESIS_SUMMARY items")


def validate_critique_adjudication(sections: dict[str, list[str]], errors: list[str], warnings: list[str]) -> None:
    target_reference = first_content(sections, "TARGET_ARTIFACT_REFERENCE")
    critique_target_fingerprint = first_labeled_value(target_reference, "CRITIQUE_TARGET_ARTIFACT_FINGERPRINT").strip().upper()
    current_target_fingerprint = first_labeled_value(target_reference, "CURRENT_TARGET_ARTIFACT_FINGERPRINT").strip().upper()
    if not critique_target_fingerprint:
        errors.append("TARGET_ARTIFACT_REFERENCE must include CRITIQUE_TARGET_ARTIFACT_FINGERPRINT")
    elif not critique_target_fingerprint.startswith("SHA256:"):
        errors.append("CRITIQUE_TARGET_ARTIFACT_FINGERPRINT must use SHA256:<HEX> form")
    if not current_target_fingerprint:
        errors.append("TARGET_ARTIFACT_REFERENCE must include CURRENT_TARGET_ARTIFACT_FINGERPRINT")
    elif not current_target_fingerprint.startswith("SHA256:"):
        errors.append("CURRENT_TARGET_ARTIFACT_FINGERPRINT must use SHA256:<HEX> form")

    role = first_content(sections, "ADJUDICATING_ROLE").strip().upper()
    if role not in CRITIQUE_ADJUDICATING_ROLES:
        errors.append("ADJUDICATING_ROLE must be L2 / L1 / OPERATOR_OR_HIGHER_AUTHORITY")

    critique_response_reference = first_content(sections, "CRITIQUE_RESPONSE_REFERENCE").strip().upper()
    if "RESPONSE_ACCEPTABLE" not in critique_response_reference and "ESCALATION_REQUESTED" not in critique_response_reference:
        warnings.append("CRITIQUE_RESPONSE_REFERENCE should visibly record the critique-response assessment status")

    finding_index = first_content(sections, "FINDING_ADJUDICATION_INDEX").strip()
    finding_upper = finding_index.upper()
    if "FINDING_ID" not in finding_upper:
        errors.append("FINDING_ADJUDICATION_INDEX must enumerate exact FINDING_ID values")
    if not section_mentions_any_token(finding_index, CRITIQUE_ADJUDICATION_DISPOSITIONS):
        errors.append("FINDING_ADJUDICATION_INDEX must use CLEARED / LIVE_RISK_CONTINUED / PRESERVED / OVERRIDE_REQUIRED")

    verdict = first_content(sections, "CRITIQUE_ADJUDICATION_VERDICT").strip().upper()
    if verdict not in CRITIQUE_ADJUDICATION_VERDICTS:
        errors.append("CRITIQUE_ADJUDICATION_VERDICT must be BLOCKER_CLEARED / CONTINUE_WITH_LIVE_RISK / BLOCKER_PRESERVED / OVERRIDE_ONLY")

    next_route = first_content(sections, "AUTHORIZED_NEXT_ROUTE").strip().upper()
    if next_route not in CRITIQUE_ADJUDICATION_ROUTES:
        errors.append("AUTHORIZED_NEXT_ROUTE must be ALLOW_ORDINARY_CONTINUATION / ALLOW_CONTINUATION_WITH_LIVE_RISK / RETURN_TO_OWNER_FOR_REWORK / REQUIRE_OVERRIDE / OPERATOR_ESCALATION")

    live_risk = first_content(sections, "LIVE_RISK_CARRY_FORWARD").strip()
    if verdict == "CONTINUE_WITH_LIVE_RISK" and live_risk in {"", "NONE"}:
        errors.append("CONTINUE_WITH_LIVE_RISK adjudication must enumerate LIVE_RISK_CARRY_FORWARD")
    if verdict == "BLOCKER_CLEARED" and next_route != "ALLOW_ORDINARY_CONTINUATION":
        errors.append("BLOCKER_CLEARED requires AUTHORIZED_NEXT_ROUTE = ALLOW_ORDINARY_CONTINUATION")
    if verdict == "CONTINUE_WITH_LIVE_RISK" and next_route != "ALLOW_CONTINUATION_WITH_LIVE_RISK":
        errors.append("CONTINUE_WITH_LIVE_RISK requires AUTHORIZED_NEXT_ROUTE = ALLOW_CONTINUATION_WITH_LIVE_RISK")
    if verdict == "BLOCKER_PRESERVED" and next_route not in {"RETURN_TO_OWNER_FOR_REWORK", "OPERATOR_ESCALATION"}:
        errors.append("BLOCKER_PRESERVED requires AUTHORIZED_NEXT_ROUTE = RETURN_TO_OWNER_FOR_REWORK or OPERATOR_ESCALATION")
    if verdict == "OVERRIDE_ONLY" and next_route not in {"REQUIRE_OVERRIDE", "OPERATOR_ESCALATION"}:
        errors.append("OVERRIDE_ONLY requires AUTHORIZED_NEXT_ROUTE = REQUIRE_OVERRIDE or OPERATOR_ESCALATION")
    if verdict != "CONTINUE_WITH_LIVE_RISK" and live_risk not in {"", "NONE"}:
        warnings.append("LIVE_RISK_CARRY_FORWARD is populated even though the adjudication verdict is not CONTINUE_WITH_LIVE_RISK")


def validate_override_record(sections: dict[str, list[str]], errors: list[str], warnings: list[str]) -> None:
    target_reference = first_content(sections, "TARGET_ARTIFACT_REFERENCE")
    target_fingerprint = first_labeled_value(target_reference, "TARGET_ARTIFACT_FINGERPRINT").strip().upper()
    if not target_fingerprint:
        errors.append("TARGET_ARTIFACT_REFERENCE must include TARGET_ARTIFACT_FINGERPRINT")
    elif not target_fingerprint.startswith("SHA256:"):
        errors.append("TARGET_ARTIFACT_FINGERPRINT must use SHA256:<HEX> form")
    status = first_content(sections, "OVERRIDE_STATUS").strip().upper()
    if status not in {"APPROVED_OVERRIDE", "DENIED_OVERRIDE", "EXPIRED_OVERRIDE"}:
        errors.append("OVERRIDE_STATUS must be APPROVED_OVERRIDE / DENIED_OVERRIDE / EXPIRED_OVERRIDE")
    next_route = first_content(sections, "NEXT_ROUTE").strip().upper()
    if next_route not in {"ALLOW_ONE_STEP_CONTINUATION", "ALLOW_REVIEW_CONTINUATION", "FORCE_ESCALATED_TRACKING"}:
        errors.append("NEXT_ROUTE must be ALLOW_ONE_STEP_CONTINUATION / ALLOW_REVIEW_CONTINUATION / FORCE_ESCALATED_TRACKING")
    signals = first_content(sections, "OVERRIDDEN_SIGNALS")
    finding_reference = first_content(sections, "OVERRIDDEN_FINDING_REFERENCE").strip()
    if not contains_list_structure(signals) and "," in signals:
        warnings.append("OVERRIDDEN_SIGNALS should enumerate exact overridden gate signals")
    if "VALIDATOR" not in signals.upper() and "CRITIC" not in signals.upper() and "MISSING_CRITIQUE_REPORT" not in signals.upper():
        warnings.append("OVERRIDDEN_SIGNALS does not visibly name the concrete blocking signal")
    if "CRITIC" in signals.upper():
        if finding_reference in {"", "NONE"}:
            errors.append("Critique-based override must enumerate OVERRIDDEN_FINDING_REFERENCE")
        elif "FINDING_ID" not in finding_reference.upper():
            errors.append("OVERRIDDEN_FINDING_REFERENCE must enumerate exact FINDING_ID values")


def validate_l1_rework_brief(sections: dict[str, list[str]], errors: list[str], warnings: list[str]) -> None:
    rework_class = first_content(sections, "REWORK_CLASS").strip().upper()
    allowed = {
        "ARTIFACT_FORMAT_ONLY",
        "SUMMARY_FORMAT_ONLY",
        "CLAIM_BOUNDARY_ONLY",
        "EVIDENCE_SUFFICIENCY_ONLY",
        "EXECUTION_REOPEN_REQUIRED",
        "L2_REPLAN_REQUIRED",
    }
    if rework_class not in allowed:
        errors.append("REWORK_CLASS must be ARTIFACT_FORMAT_ONLY / SUMMARY_FORMAT_ONLY / CLAIM_BOUNDARY_ONLY / EVIDENCE_SUFFICIENCY_ONLY / EXECUTION_REOPEN_REQUIRED / L2_REPLAN_REQUIRED")

    if rework_class == "CLAIM_BOUNDARY_ONLY":
        target_reference = first_content(sections, "TARGET_CLAIM_OR_SURFACE_REFERENCE").strip()
        allowed_boundary = first_content(sections, "ALLOWED_ASSERTION_BOUNDARY").strip()
        forbidden_overstatements = first_content(sections, "FORBIDDEN_OVERSTATEMENTS").strip()
        unchanged_requirement = first_content(sections, "UNCHANGED_SURFACE_REQUIREMENT").strip()
        if target_reference in {"", "NONE"}:
            errors.append("CLAIM_BOUNDARY_ONLY rework must enumerate TARGET_CLAIM_OR_SURFACE_REFERENCE")
        elif "CLAIM_ID" not in target_reference.upper() and "SURFACE" not in target_reference.upper():
            errors.append("TARGET_CLAIM_OR_SURFACE_REFERENCE must enumerate exact CLAIM_ID and/or surface references")
        if allowed_boundary in {"", "NONE"}:
            errors.append("CLAIM_BOUNDARY_ONLY rework must state ALLOWED_ASSERTION_BOUNDARY")
        if forbidden_overstatements in {"", "NONE"}:
            errors.append("CLAIM_BOUNDARY_ONLY rework must state FORBIDDEN_OVERSTATEMENTS")
        if unchanged_requirement in {"", "NONE"}:
            errors.append("CLAIM_BOUNDARY_ONLY rework must state UNCHANGED_SURFACE_REQUIREMENT")
    else:
        for key in {
            "TARGET_CLAIM_OR_SURFACE_REFERENCE",
            "ALLOWED_ASSERTION_BOUNDARY",
            "FORBIDDEN_OVERSTATEMENTS",
            "UNCHANGED_SURFACE_REQUIREMENT",
        }:
            content = first_content(sections, key).strip()
            if content not in {"", "NONE"}:
                warnings.append(f"{key} is populated even though REWORK_CLASS is not CLAIM_BOUNDARY_ONLY")


def validate_task_split_strategy(sections: dict[str, list[str]], errors: list[str], warnings: list[str]) -> None:
    preservation = first_content(sections, "REQUEST_CORE_PRESERVATION_TEST").strip()
    core_status = first_labeled_value(preservation, "CORE_REQUEST_STATUS").strip().upper()
    if not core_status:
        errors.append("REQUEST_CORE_PRESERVATION_TEST must include CORE_REQUEST_STATUS")
    elif core_status not in PLANNING_REQUEST_CORE_STATUSES:
        errors.append("CORE_REQUEST_STATUS must be PRESERVED / UNCLEAR / NOT_PRESERVED")
    elif core_status != "PRESERVED":
        errors.append("TASK_SPLIT_STRATEGY is invalid unless REQUEST_CORE_PRESERVATION_TEST records CORE_REQUEST_STATUS = PRESERVED")

    workload_status = first_labeled_value(preservation, "WORKLOAD_STATUS").strip().upper()
    preservation_upper = preservation.upper()
    if not workload_status:
        errors.append("REQUEST_CORE_PRESERVATION_TEST must include WORKLOAD_STATUS")
    elif workload_status not in WORKLOAD_PRESERVATION_STATUSES:
        errors.append("WORKLOAD_STATUS must be PRESERVED / REDUCED_WITH_EXPLICIT_FREEZE / REDUCED_WITHOUT_EXPLICIT_FREEZE / UNCLEAR")
    elif workload_status not in {"PRESERVED", "REDUCED_WITH_EXPLICIT_FREEZE"}:
        errors.append("TASK_SPLIT_STRATEGY is invalid unless REQUEST_CORE_PRESERVATION_TEST records WORKLOAD_STATUS = PRESERVED or REDUCED_WITH_EXPLICIT_FREEZE")
    if workload_status in {"REDUCED_WITH_EXPLICIT_FREEZE", "REDUCED_WITHOUT_EXPLICIT_FREEZE"}:
        for label in {"REQUEST_ITEM_ID", "REDUCTION_KIND"}:
            if label not in preservation_upper:
                errors.append(f"REQUEST_CORE_PRESERVATION_TEST must include {label} when WORKLOAD_STATUS is {workload_status}")
    if workload_status == "REDUCED_WITH_EXPLICIT_FREEZE" and "FREEZE_REFERENCE" not in preservation_upper:
        errors.append("REQUEST_CORE_PRESERVATION_TEST must include FREEZE_REFERENCE when WORKLOAD_STATUS is REDUCED_WITH_EXPLICIT_FREEZE")

    coverage = first_content(sections, "REQUEST_COVERAGE_INDEX").strip()
    coverage_upper = coverage.upper()
    if "REQUEST_ITEM_ID" not in coverage_upper:
        errors.append("REQUEST_COVERAGE_INDEX must enumerate exact REQUEST_ITEM_ID values")
    if "SPLIT_GROUP_ID" not in coverage_upper:
        errors.append("REQUEST_COVERAGE_INDEX must enumerate exact SPLIT_GROUP_ID values")
    if not section_mentions_any_token(coverage, TASK_SPLIT_COVERAGE_STATUSES):
        errors.append("REQUEST_COVERAGE_INDEX must use COVERED_IN_ROUND / DEFERRED_WITH_FREEZE / OUT_OF_ROUND_BY_FREEZE / REOPEN_VIA_FRESH_ROUND")

    unmapped = first_content(sections, "UNMAPPED_REQUEST_ITEMS").strip()
    if unmapped not in {"", "NONE"}:
        unmapped_upper = unmapped.upper()
        if "REQUEST_ITEM_ID" not in unmapped_upper:
            errors.append("UNMAPPED_REQUEST_ITEMS must enumerate exact REQUEST_ITEM_ID values when not NONE")
        if "NEXT_ROUTE" not in unmapped_upper:
            errors.append("UNMAPPED_REQUEST_ITEMS must enumerate NEXT_ROUTE when not NONE")


def validate_task_tree(sections: dict[str, list[str]], errors: list[str], warnings: list[str]) -> None:
    preservation = first_content(sections, "REQUEST_CORE_PRESERVATION_TEST").strip()
    core_status = first_labeled_value(preservation, "CORE_REQUEST_STATUS").strip().upper()
    if not core_status:
        errors.append("REQUEST_CORE_PRESERVATION_TEST must include CORE_REQUEST_STATUS")
    elif core_status not in PLANNING_REQUEST_CORE_STATUSES:
        errors.append("CORE_REQUEST_STATUS must be PRESERVED / UNCLEAR / NOT_PRESERVED")
    elif core_status != "PRESERVED":
        errors.append("TASK_TREE is invalid unless REQUEST_CORE_PRESERVATION_TEST records CORE_REQUEST_STATUS = PRESERVED")

    workload_status = first_labeled_value(preservation, "WORKLOAD_STATUS").strip().upper()
    preservation_upper = preservation.upper()
    if not workload_status:
        errors.append("REQUEST_CORE_PRESERVATION_TEST must include WORKLOAD_STATUS")
    elif workload_status not in WORKLOAD_PRESERVATION_STATUSES:
        errors.append("WORKLOAD_STATUS must be PRESERVED / REDUCED_WITH_EXPLICIT_FREEZE / REDUCED_WITHOUT_EXPLICIT_FREEZE / UNCLEAR")
    elif workload_status not in {"PRESERVED", "REDUCED_WITH_EXPLICIT_FREEZE"}:
        errors.append("TASK_TREE is invalid unless REQUEST_CORE_PRESERVATION_TEST records WORKLOAD_STATUS = PRESERVED or REDUCED_WITH_EXPLICIT_FREEZE")
    if workload_status in {"REDUCED_WITH_EXPLICIT_FREEZE", "REDUCED_WITHOUT_EXPLICIT_FREEZE"}:
        for label in {"REQUEST_ITEM_ID", "REDUCTION_KIND"}:
            if label not in preservation_upper:
                errors.append(f"REQUEST_CORE_PRESERVATION_TEST must include {label} when WORKLOAD_STATUS is {workload_status}")
    if workload_status == "REDUCED_WITH_EXPLICIT_FREEZE" and "FREEZE_REFERENCE" not in preservation_upper:
        errors.append("REQUEST_CORE_PRESERVATION_TEST must include FREEZE_REFERENCE when WORKLOAD_STATUS is REDUCED_WITH_EXPLICIT_FREEZE")

    coverage = first_content(sections, "REQUEST_COVERAGE_INDEX").strip()
    coverage_upper = coverage.upper()
    if "REQUEST_ITEM_ID" not in coverage_upper:
        errors.append("REQUEST_COVERAGE_INDEX must enumerate exact REQUEST_ITEM_ID values")
    if "TASK_ID" not in coverage_upper and "EXECUTION_SCOPE_ID" not in coverage_upper:
        errors.append("REQUEST_COVERAGE_INDEX must enumerate exact TASK_ID and/or EXECUTION_SCOPE_ID mappings")
    if not section_mentions_any_token(coverage, TASK_TREE_COVERAGE_STATUSES):
        errors.append("REQUEST_COVERAGE_INDEX must use COVERED_IN_THIS_TREE / DEFERRED_WITH_FROZEN_CARRY_FORWARD / OUT_OF_ROUND_BY_FREEZE / REOPEN_VIA_FRESH_ROUND")

    completeness = first_content(sections, "ROUND_COMPLETENESS_CONDITION").strip()
    completeness_upper = completeness.upper()
    completeness_token = next((token for token in ROUND_COMPLETENESS_CONDITIONS if token in completeness_upper), "")
    if completeness_token not in ROUND_COMPLETENESS_CONDITIONS:
        errors.append("ROUND_COMPLETENESS_CONDITION must be FULL_REQUEST_COVERAGE / PARTIAL_REQUEST_SEGMENT / SEGMENTED_EXECUTION_TRANCHE")
    elif completeness_token != "FULL_REQUEST_COVERAGE":
        for label in {"REQUEST_ITEM_ID", "NEXT_ROUTE", "NEXT_OWNER", "CARRY_FORWARD_OBLIGATION", "NOT_FULLY_CLOSED_REASON"}:
            if label not in completeness_upper:
                errors.append(f"ROUND_COMPLETENESS_CONDITION must include {label} when the tree is not FULL_REQUEST_COVERAGE")

    unmapped = first_content(sections, "UNMAPPED_REQUEST_ITEMS").strip()
    if unmapped not in {"", "NONE"}:
        unmapped_upper = unmapped.upper()
        if "REQUEST_ITEM_ID" not in unmapped_upper:
            errors.append("UNMAPPED_REQUEST_ITEMS must enumerate exact REQUEST_ITEM_ID values when not NONE")
        if "NEXT_ROUTE" not in unmapped_upper:
            errors.append("UNMAPPED_REQUEST_ITEMS must enumerate NEXT_ROUTE when not NONE")
    if completeness_token == "FULL_REQUEST_COVERAGE" and unmapped not in {"", "NONE"}:
        errors.append("UNMAPPED_REQUEST_ITEMS must be NONE when ROUND_COMPLETENESS_CONDITION is FULL_REQUEST_COVERAGE")


def validate_atomic_work_scope(sections: dict[str, list[str]], errors: list[str], warnings: list[str]) -> None:
    role_id = first_content(sections, "ROLE_ID").strip().upper()
    if role_id not in {"L1", "L2"}:
        errors.append("ROLE_ID must be L1 or L2")

    preservation = first_content(sections, "REQUEST_CORE_PRESERVATION_TEST").strip()
    preservation_upper = preservation.upper()
    core_status = first_labeled_value(preservation, "CORE_REQUEST_STATUS").strip().upper()
    if not core_status:
        errors.append("REQUEST_CORE_PRESERVATION_TEST must include CORE_REQUEST_STATUS")
    elif core_status not in PLANNING_REQUEST_CORE_STATUSES:
        errors.append("CORE_REQUEST_STATUS must be PRESERVED / UNCLEAR / NOT_PRESERVED")
    elif core_status != "PRESERVED":
        errors.append("ATOMIC_WORK_SCOPE is invalid unless REQUEST_CORE_PRESERVATION_TEST records CORE_REQUEST_STATUS = PRESERVED")

    workload_status = first_labeled_value(preservation, "WORKLOAD_STATUS").strip().upper()
    if not workload_status:
        errors.append("REQUEST_CORE_PRESERVATION_TEST must include WORKLOAD_STATUS")
    elif workload_status not in WORKLOAD_PRESERVATION_STATUSES:
        errors.append("WORKLOAD_STATUS must be PRESERVED / REDUCED_WITH_EXPLICIT_FREEZE / REDUCED_WITHOUT_EXPLICIT_FREEZE / UNCLEAR")
    elif workload_status not in {"PRESERVED", "REDUCED_WITH_EXPLICIT_FREEZE"}:
        errors.append("ATOMIC_WORK_SCOPE is invalid unless REQUEST_CORE_PRESERVATION_TEST records WORKLOAD_STATUS = PRESERVED or REDUCED_WITH_EXPLICIT_FREEZE")

    if workload_status in {"REDUCED_WITH_EXPLICIT_FREEZE", "REDUCED_WITHOUT_EXPLICIT_FREEZE"} and "REQUEST_ITEM_ID" not in preservation_upper:
        errors.append(f"REQUEST_CORE_PRESERVATION_TEST must include REQUEST_ITEM_ID when WORKLOAD_STATUS is {workload_status}")
    if workload_status == "REDUCED_WITH_EXPLICIT_FREEZE" and "FREEZE_REFERENCE" not in preservation_upper:
        errors.append("REQUEST_CORE_PRESERVATION_TEST must include FREEZE_REFERENCE when WORKLOAD_STATUS is REDUCED_WITH_EXPLICIT_FREEZE")

    work_scopes = first_content(sections, "APPROVED_WORK_SCOPES").strip()
    if not work_scopes or contains_literal_none(work_scopes):
        return

    work_scopes_upper = work_scopes.upper()
    for label in {
        "WORK_SCOPE_ID",
        "COVERED_ATOM_IDS",
        "COVERED_REQUEST_ITEM_IDS",
        "WORK_ORDER",
        "ROUND_COMPLETENESS_CONDITION",
        "CONTINUATION_RULE",
        "VALID_STOP_CONDITIONS",
        "REQUIRED_SCOPE_CLOSE_OUT",
    }:
        if label not in work_scopes_upper:
            errors.append(f"APPROVED_WORK_SCOPES must include {label}")

    completeness = first_labeled_value(work_scopes, "ROUND_COMPLETENESS_CONDITION").strip().upper()
    if completeness and completeness not in ROUND_COMPLETENESS_CONDITIONS:
        errors.append("ROUND_COMPLETENESS_CONDITION must be FULL_REQUEST_COVERAGE / PARTIAL_REQUEST_SEGMENT / SEGMENTED_EXECUTION_TRANCHE")
    if completeness in {"PARTIAL_REQUEST_SEGMENT", "SEGMENTED_EXECUTION_TRANCHE"}:
        for label in {
            "REQUEST_ITEM_ID",
            "NEXT_ROUTE",
            "NEXT_OWNER",
            "CARRY_FORWARD_OBLIGATION",
            "NOT_FULLY_CLOSED_REASON",
        }:
            if label not in work_scopes_upper:
                errors.append(f"APPROVED_WORK_SCOPES must include {label} when ROUND_COMPLETENESS_CONDITION is {completeness}")

    required_scope_close_out = first_labeled_value(work_scopes, "REQUIRED_SCOPE_CLOSE_OUT").strip().upper()
    expected_close_out = "L1_WORK_SUMMARY_REQUIRED" if role_id == "L1" else "L2_WORK_SUMMARY_REQUIRED"
    if required_scope_close_out and expected_close_out not in required_scope_close_out:
        errors.append(f"REQUIRED_SCOPE_CLOSE_OUT must visibly identify {expected_close_out} when ROLE_ID is {role_id}")

    if "ATOMIC_WORK_SUMMARY_SCHEMA" not in work_scopes_upper:
        warnings.append("APPROVED_WORK_SCOPES should visibly reference ATOMIC_WORK_SUMMARY_SCHEMA in REQUIRED_SCOPE_CLOSE_OUT")


def validate_l1_integration_review(sections: dict[str, list[str]], errors: list[str], warnings: list[str]) -> None:
    preservation = first_content(sections, "REQUEST_CORE_PRESERVATION_STATUS").strip()
    core_status = first_labeled_value(preservation, "CORE_REQUEST_STATUS").strip().upper()
    preservation_upper = preservation.upper()
    if not core_status:
        errors.append("REQUEST_CORE_PRESERVATION_STATUS must include CORE_REQUEST_STATUS")
    elif core_status not in REQUEST_CORE_REVIEW_STATUSES:
        errors.append("CORE_REQUEST_STATUS must be PRESERVED / NARROWED / SUBSTITUTED / UNCLEAR")

    workload_status = first_labeled_value(preservation, "WORKLOAD_STATUS").strip().upper()
    if not workload_status:
        errors.append("REQUEST_CORE_PRESERVATION_STATUS must include WORKLOAD_STATUS")
    elif workload_status not in WORKLOAD_PRESERVATION_STATUSES:
        errors.append("WORKLOAD_STATUS must be PRESERVED / REDUCED_WITH_EXPLICIT_FREEZE / REDUCED_WITHOUT_EXPLICIT_FREEZE / UNCLEAR")
    if workload_status in {"REDUCED_WITH_EXPLICIT_FREEZE", "REDUCED_WITHOUT_EXPLICIT_FREEZE"} and "REQUEST_ITEM_ID" not in preservation_upper:
        errors.append(f"REQUEST_CORE_PRESERVATION_STATUS must include REQUEST_ITEM_ID when WORKLOAD_STATUS is {workload_status}")
    if workload_status == "REDUCED_WITH_EXPLICIT_FREEZE" and "FREEZE_REFERENCE" not in preservation_upper:
        errors.append("REQUEST_CORE_PRESERVATION_STATUS must include FREEZE_REFERENCE when WORKLOAD_STATUS is REDUCED_WITH_EXPLICIT_FREEZE")

    coverage = first_content(sections, "REQUEST_COVERAGE_CLOSURE_STATUS").strip().upper()
    if coverage not in REQUEST_COVERAGE_CLOSURE_STATUSES:
        errors.append("REQUEST_COVERAGE_CLOSURE_STATUS must be FULLY_ACCOUNTED / PARTIAL_WITH_FROZEN_CARRY_FORWARD / INADEQUATE_ACCOUNTING")

    decision = first_content(sections, "DECISION_OUTPUT").strip().upper()
    if decision == "APPROVED" and core_status != "PRESERVED":
        errors.append("APPROVED L1 review is invalid when REQUEST_CORE_PRESERVATION_STATUS is not PRESERVED")
    if decision == "APPROVED" and workload_status in {"REDUCED_WITHOUT_EXPLICIT_FREEZE", "UNCLEAR"}:
        errors.append("APPROVED L1 review is invalid when REQUEST_CORE_PRESERVATION_STATUS records WORKLOAD_STATUS = REDUCED_WITHOUT_EXPLICIT_FREEZE or UNCLEAR")
    if decision == "APPROVED" and coverage == "INADEQUATE_ACCOUNTING":
        errors.append("APPROVED L1 review is invalid when REQUEST_COVERAGE_CLOSURE_STATUS is INADEQUATE_ACCOUNTING")
    if coverage == "PARTIAL_WITH_FROZEN_CARRY_FORWARD" and first_content(sections, "FOLLOW_UP_ARTIFACTS").strip().upper() in {"", "NONE"}:
        warnings.append("PARTIAL_WITH_FROZEN_CARRY_FORWARD should normally cite one follow-up artifact or explicit next route")


def validate_work_summary(artifact_type: str, sections: dict[str, list[str]], errors: list[str], warnings: list[str]) -> None:
    role_reference = first_content(sections, "ROLE_REFERENCE").strip().upper()
    expected_role = "L1" if artifact_type == "L1_WORK_SUMMARY" else "L2"
    if expected_role not in role_reference:
        errors.append(f"ROLE_REFERENCE must visibly identify {expected_role} for {artifact_type}")

    completion_status = first_content(sections, "COMPLETION_STATUS").strip().upper()
    blockers = first_content(sections, "OPEN_BLOCKERS_OR_UNRESOLVED_EXCEPTIONS").strip().upper()
    if completion_status == "COMPLETE" and blockers not in {"", "NONE"}:
        warnings.append("COMPLETION_STATUS is COMPLETE while OPEN_BLOCKERS_OR_UNRESOLVED_EXCEPTIONS is not NONE")
    if completion_status in {"BLOCKED", "INCOMPLETE"} and blockers in {"", "NONE"}:
        warnings.append("Blocked/incomplete work summary should name exact blockers or unresolved exceptions")

    preservation = first_content(sections, "REQUEST_CORE_PRESERVATION_STATUS").strip()
    core_status = first_labeled_value(preservation, "CORE_REQUEST_STATUS").strip().upper()
    preservation_upper = preservation.upper()
    if not core_status:
        errors.append("REQUEST_CORE_PRESERVATION_STATUS must include CORE_REQUEST_STATUS")
    elif core_status not in REQUEST_CORE_REVIEW_STATUSES:
        errors.append("CORE_REQUEST_STATUS must be PRESERVED / NARROWED / SUBSTITUTED / UNCLEAR")

    workload_status = first_labeled_value(preservation, "WORKLOAD_STATUS").strip().upper()
    if not workload_status:
        errors.append("REQUEST_CORE_PRESERVATION_STATUS must include WORKLOAD_STATUS")
    elif workload_status not in WORKLOAD_PRESERVATION_STATUSES:
        errors.append("WORKLOAD_STATUS must be PRESERVED / REDUCED_WITH_EXPLICIT_FREEZE / REDUCED_WITHOUT_EXPLICIT_FREEZE / UNCLEAR")
    if workload_status in {"REDUCED_WITH_EXPLICIT_FREEZE", "REDUCED_WITHOUT_EXPLICIT_FREEZE"} and "REQUEST_ITEM_ID" not in preservation_upper:
        errors.append(f"REQUEST_CORE_PRESERVATION_STATUS must include REQUEST_ITEM_ID when WORKLOAD_STATUS is {workload_status}")
    if workload_status == "REDUCED_WITH_EXPLICIT_FREEZE" and "FREEZE_REFERENCE" not in preservation_upper:
        errors.append("REQUEST_CORE_PRESERVATION_STATUS must include FREEZE_REFERENCE when WORKLOAD_STATUS is REDUCED_WITH_EXPLICIT_FREEZE")

    completion_declaration = first_content(sections, "REQUEST_COMPLETION_DECLARATION").strip().upper()
    if completion_declaration not in REQUEST_COMPLETION_DECLARATIONS:
        errors.append("REQUEST_COMPLETION_DECLARATION must be FULL_ROUND_REQUEST_CLOSED / PARTIAL_REQUEST_FULFILLMENT")

    uncovered = first_content(sections, "UNCOVERED_REQUEST_ITEMS").strip()
    if completion_declaration == "FULL_ROUND_REQUEST_CLOSED":
        if uncovered not in {"", "NONE"}:
            errors.append("UNCOVERED_REQUEST_ITEMS must be NONE when REQUEST_COMPLETION_DECLARATION is FULL_ROUND_REQUEST_CLOSED")
        if core_status != "PRESERVED":
            errors.append("FULL_ROUND_REQUEST_CLOSED is invalid when REQUEST_CORE_PRESERVATION_STATUS is not PRESERVED")
        if workload_status in {"REDUCED_WITHOUT_EXPLICIT_FREEZE", "UNCLEAR"}:
            errors.append("FULL_ROUND_REQUEST_CLOSED is invalid when REQUEST_CORE_PRESERVATION_STATUS records WORKLOAD_STATUS = REDUCED_WITHOUT_EXPLICIT_FREEZE or UNCLEAR")
    elif completion_declaration == "PARTIAL_REQUEST_FULFILLMENT":
        uncovered_upper = uncovered.upper()
        if uncovered in {"", "NONE"}:
            errors.append("PARTIAL_REQUEST_FULFILLMENT requires UNCOVERED_REQUEST_ITEMS")
        else:
            for label in {"REQUEST_ITEM_ID", "NEXT_ROUTE", "NEXT_OWNER", "NOT_FULLY_CLOSED_REASON"}:
                if label not in uncovered_upper:
                    errors.append(f"UNCOVERED_REQUEST_ITEMS must include {label} when REQUEST_COMPLETION_DECLARATION is PARTIAL_REQUEST_FULFILLMENT")

    delta_inventory = first_content(sections, "MATERIAL_DELTA_INVENTORY").strip()
    if delta_inventory in {"", "NONE"}:
        warnings.append("MATERIAL_DELTA_INVENTORY should enumerate what changed across the covered scope")


def validate_handoff_packet(sections: dict[str, list[str]], errors: list[str], warnings: list[str]) -> None:
    handoff_status = first_content(sections, "HANDOFF_STATUS").strip().upper()
    allowed_status = {
        "READY_FOR_ORDINARY_HANDOFF",
        "READY_WITH_EXPLICIT_WARNING",
        "BLOCKED_PENDING_REWORK",
        "BLOCKED_PENDING_INPUT",
        "BLOCKED_PENDING_PACKET_REPAIR",
        "BLOCKED_PENDING_OVERRIDE",
        "ESCALATED",
    }
    if handoff_status not in allowed_status:
        errors.append("HANDOFF_STATUS must be READY_FOR_ORDINARY_HANDOFF / READY_WITH_EXPLICIT_WARNING / BLOCKED_PENDING_REWORK / BLOCKED_PENDING_INPUT / BLOCKED_PENDING_PACKET_REPAIR / BLOCKED_PENDING_OVERRIDE / ESCALATED")

    target_type = first_content(sections, "TARGET_ARTIFACT_TYPE").strip().upper()
    if not target_type:
        errors.append("TARGET_ARTIFACT_TYPE must not be empty")

    gate_summary = first_content(sections, "GATE_RESULT_SUMMARY").upper()
    if "GATE_STATUS" not in gate_summary:
        warnings.append("GATE_RESULT_SUMMARY should visibly record GATE_STATUS")
    if "CONTENT_LAYER_STATUS" not in gate_summary:
        warnings.append("GATE_RESULT_SUMMARY should visibly record CONTENT_LAYER_STATUS")
    if "BUNDLE_LAYER_STATUS" not in gate_summary:
        warnings.append("GATE_RESULT_SUMMARY should visibly record BUNDLE_LAYER_STATUS")
    if "DOMINANT_WORKFLOW_TRUTH" not in gate_summary:
        warnings.append("GATE_RESULT_SUMMARY should visibly record DOMINANT_WORKFLOW_TRUTH")
    if "CRITIQUE_ADJUDICATION_VERDICT" not in gate_summary:
        warnings.append("GATE_RESULT_SUMMARY should visibly record CRITIQUE_ADJUDICATION_VERDICT")
    if handoff_status.startswith("BLOCKED") and first_content(sections, "BLOCKING_ITEMS").strip().upper() in {"", "NONE"}:
        warnings.append("Blocked handoff packet should enumerate blocking items")
    if handoff_status.startswith("READY") and "FAIL" in gate_summary:
        warnings.append("Ready handoff packet still cites validator/gate FAIL in GATE_RESULT_SUMMARY")
    reentry_route = first_content(sections, "REENTRY_ROUTE_STATUS").strip().upper()
    if reentry_route not in {
        "NONE",
        "RETURN_TO_OWNER_FOR_REWORK",
        "RETURN_FOR_FRESH_CRITIQUE",
        "RETURN_TO_REVIEWER",
        "OPERATOR_ESCALATION",
    }:
        errors.append("REENTRY_ROUTE_STATUS must be NONE / RETURN_TO_OWNER_FOR_REWORK / RETURN_FOR_FRESH_CRITIQUE / RETURN_TO_REVIEWER / OPERATOR_ESCALATION")
    auto_return = first_content(sections, "AUTO_RETURN_ACTIONS").strip()
    if handoff_status.startswith("BLOCKED") and auto_return in {"", "NONE"}:
        warnings.append("Blocked handoff packet should provide AUTO_RETURN_ACTIONS")
    auto_captured = first_content(sections, "AUTO_CAPTURED_RECORDS").strip()
    if auto_captured in {"", "NONE"}:
        warnings.append("AUTO_CAPTURED_RECORDS should list the captured ledger references when available")
    bundle_status = first_content(sections, "BUNDLE_COMPLETENESS_STATUS").strip().upper()
    if bundle_status not in {"COMPLETE", "INCOMPLETE"}:
        errors.append("BUNDLE_COMPLETENESS_STATUS must be COMPLETE / INCOMPLETE")


def find_repo_root(path: Path) -> Path:
    for candidate in [path.parent, *path.parents]:
        if (candidate / "Governance").is_dir() and (candidate / "Orchestration").is_dir():
            return candidate
    return Path.cwd().resolve()


def default_evidence_ledger(path: Path) -> Path:
    return find_repo_root(path) / "Governance" / "EVIDENCE_RECORDS.jsonl"


def capture_target_snapshot(path: Path, ledger_path: Path) -> dict[str, object]:
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    args = argparse.Namespace(
        path=str(path),
        record_id=f"VALIDATION_TARGET_{path.stem}_{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}",
        surface_id="VALIDATION_TARGET_ARTIFACT",
        surface_type="ARTIFACT",
        why_inspected="validator target snapshot",
        reference=str(path),
        output=None,
        append_jsonl=str(ledger_path),
        max_excerpt_lines=20,
    )
    record = capture_mod.build_file_record(args)
    capture_mod.append_jsonl(ledger_path, record)
    return record


def validate(path: Path, artifact_type: str) -> dict[str, object]:
    text = path.read_text(encoding="utf-8")
    sections = parse_sections(text)
    errors: list[str] = []
    warnings: list[str] = []
    required = BASE_REQUIREMENTS[artifact_type]

    for key in required:
        if key not in sections:
            errors.append(f"Missing required section: {key}")
        elif key not in ALLOW_EMPTY_CONTAINER_SECTIONS and not first_content(sections, key).strip():
            errors.append(f"Empty required section: {key}")

    if "EVIDENCE_BINDING_BLOCK" in required and "EVIDENCE_BINDING_BLOCK" in sections:
        validate_evidence_block(sections, errors, warnings, text)

    if artifact_type == "L1_INTEGRATION_REVIEW":
        validator_status = first_content(sections, "VALIDATOR_STATUS")
        if validator_status and not re.search(r"\b(PASS|WARN|FAIL)\b", validator_status, re.IGNORECASE):
            warnings.append("VALIDATOR_STATUS does not visibly record PASS/WARN/FAIL")
        validate_l1_integration_review(sections, errors, warnings)

    if artifact_type == "TASK_SPLIT_STRATEGY":
        validate_task_split_strategy(sections, errors, warnings)

    if artifact_type == "TASK_TREE":
        validate_task_tree(sections, errors, warnings)

    if artifact_type == "ATOMIC_WORK_SCOPE":
        validate_atomic_work_scope(sections, errors, warnings)

    if artifact_type == "L1_REWORK_BRIEF":
        expectation = first_content(sections, "RETURN_VALIDATOR_EXPECTATION")
        if expectation and not re.search(r"\b(PASS_REQUIRED|PASS|OVERRIDE|NOT_REQUIRED)\b", expectation, re.IGNORECASE):
            warnings.append("RETURN_VALIDATOR_EXPECTATION does not visibly state pass/override/not-required logic")
        validate_l1_rework_brief(sections, errors, warnings)

    validate_replayable_pack_reference(sections, artifact_type, warnings)
    if artifact_type == "REPLAYABLE_VERIFICATION_PACK":
        validate_replayable_pack(sections, warnings)
    if artifact_type == "DIAGNOSTIC_REPORT":
        validate_diagnostic_report(sections, errors, warnings)
    if artifact_type == "TEST_EVIDENCE_REPORT":
        validate_test_evidence_report(sections, errors, warnings)
    if artifact_type == "CRITIQUE_REPORT":
        validate_critique_report(sections, errors, warnings)
    if artifact_type == "CRITIQUE_RESPONSE":
        validate_critique_response(sections, errors, warnings)
    if artifact_type == "CRITIQUE_ADJUDICATION":
        validate_critique_adjudication(sections, errors, warnings)
    if artifact_type == "OVERRIDE_RECORD":
        validate_override_record(sections, errors, warnings)
    if artifact_type in {"L1_WORK_SUMMARY", "L2_WORK_SUMMARY"}:
        validate_work_summary(artifact_type, sections, errors, warnings)
    if artifact_type == "HANDOFF_PACKET":
        validate_handoff_packet(sections, errors, warnings)

    status = "FAIL" if errors else "WARN" if warnings else "PASS"
    return {
        "artifact_type": artifact_type,
        "status": status,
        "errors": errors,
        "warnings": warnings,
        "checked_sections": required + (EVIDENCE_SUBSECTIONS if "EVIDENCE_BINDING_BLOCK" in required else []),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True, help="Absolute or cwd-relative artifact path")
    parser.add_argument("--artifact-type", help="Explicit artifact type override")
    parser.add_argument("--evidence-ledger", help="Explicit JSONL evidence ledger path")
    parser.add_argument("--no-default-capture", action="store_true")
    args = parser.parse_args()

    path = Path(args.file).resolve()
    if not path.exists():
        print(json.dumps({"status": "FAIL", "errors": [f"File not found: {path}"]}, indent=2))
        return 1

    artifact_type = args.artifact_type or infer_artifact_type(path)
    if not artifact_type:
        print(json.dumps({"status": "FAIL", "errors": [f"Could not infer artifact type for: {path.name}"]}, indent=2))
        return 1
    if artifact_type not in BASE_REQUIREMENTS:
        print(json.dumps({"status": "FAIL", "errors": [f"Unsupported artifact type: {artifact_type}"]}, indent=2))
        return 1

    result = validate(path, artifact_type)
    if not args.no_default_capture:
        ledger_path = Path(args.evidence_ledger).resolve() if args.evidence_ledger else default_evidence_ledger(path)
        record = capture_target_snapshot(path, ledger_path)
        result["evidence_ledger"] = str(ledger_path)
        result["captured_record_ref"] = record["record_id"]
    print(json.dumps(result, indent=2))
    return 1 if result["status"] == "FAIL" else 0


if __name__ == "__main__":
    sys.exit(main())

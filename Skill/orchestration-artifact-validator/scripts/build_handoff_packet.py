from __future__ import annotations

import argparse
import json
import re
from datetime import datetime
from pathlib import Path

import compile_governed_artifact as compiler
import run_orchestration_closeout_gate as gate
import validate_orchestration_artifact as validator


ROUND_RE = re.compile(r"\bR\d{4}\b", re.IGNORECASE)
RUNTIME_VALIDATION_RE = re.compile(r"\bRUNTIME\b.*\bVALIDATION\b|\bVALIDATION\b.*\bRUNTIME\b", re.IGNORECASE | re.DOTALL)


def normalize_hint(value: str) -> str:
    text = re.sub(r"[^A-Za-z0-9]+", "_", value.upper()).strip("_")
    return text[:48] or "ARTIFACT"


def infer_round_reference(target_path: Path, sections: dict[str, list[str]]) -> str:
    match = ROUND_RE.search(target_path.name.upper())
    if match:
        return match.group(0)
    round_reference = " ".join(sections.get("ROUND_REFERENCE", []))
    match = ROUND_RE.search(round_reference.upper())
    if match:
        return match.group(0)
    return "NONE"


def map_next_owner(artifact_type: str, sections: dict[str, list[str]]) -> str:
    if artifact_type in {"COMPATIBILITY_CHECK", "TASK_SPLIT_STRATEGY", "TASK_TREE", "L2_WORK_SUMMARY"}:
        return "L1_REVIEW_OR_RELEASE"
    if artifact_type in {
        "RECON_SCOPE",
        "RECON_ARTIFACT",
        "DIAGNOSTIC_REPORT",
        "TEST_EVIDENCE_REPORT",
        "DIFF_INTERPRETATION",
        "L3_EXECUTION_SUMMARY",
    }:
        return "L1_OR_L2_REVIEW_ROUTE"
    if artifact_type == "L1_REWORK_BRIEF":
        target_scope = " ".join(sections.get("TARGET_ROLE_AND_SCOPE", []))
        if "L3" in target_scope.upper():
            return "L3_REWORK_ROUTE"
        if "L2" in target_scope.upper():
            return "L2_REWORK_ROUTE"
        return "DOWNSTREAM_ROLE_ROUTE"
    if artifact_type in {"L1_INTEGRATION_REVIEW", "L1_WORK_SUMMARY"}:
        return "OPERATOR_OR_HIGHER_REVIEW"
    return "DECLARED_DOWNSTREAM_ROUTE"


def review_decision_output(artifact_type: str, sections: dict[str, list[str]]) -> str:
    if artifact_type != "L1_INTEGRATION_REVIEW":
        return "NONE"
    return validator.first_content(sections, "DECISION_OUTPUT").strip().upper() or "NONE"


def has_runtime_validation_block_marker(artifact_type: str, sections: dict[str, list[str]]) -> bool:
    if artifact_type != "L1_INTEGRATION_REVIEW":
        return False
    if review_decision_output(artifact_type, sections) != "REVIEW_BLOCKED_MISSING_INPUT":
        return False
    surfaces = "\n".join(
        [
            validator.first_content(sections, "FINDING_INDEX"),
            validator.first_content(sections, "FOLLOW_UP_ARTIFACTS"),
            validator.first_content(sections, "APPROVAL_BASIS"),
            validator.first_content(sections, "DECISION_RATIONALE"),
        ]
    )
    return bool(RUNTIME_VALIDATION_RE.search(surfaces))


def dominant_workflow_truth(
    artifact_type: str,
    sections: dict[str, list[str]],
    gate_result: dict[str, object],
    *,
    bundle_layer_status: str | None = None,
) -> str:
    content_layer_status = str(gate_result.get("content_layer_status", gate_result.get("status", "PASS"))).upper()
    review_output = review_decision_output(artifact_type, sections)
    override_status = str(gate_result.get("override_status", "NONE")).upper()
    critique_adjudication_verdict = str(gate_result.get("critique_adjudication_verdict", "NONE")).upper()
    effective_bundle_status = str(bundle_layer_status or gate_result.get("bundle_layer_status", "PASS")).upper()

    if artifact_type == "L1_INTEGRATION_REVIEW" and review_output == "REVIEW_BLOCKED_MISSING_INPUT":
        if has_runtime_validation_block_marker(artifact_type, sections):
            return "REVIEW_BLOCKED_MISSING_RUNTIME_VALIDATION"
        return "REVIEW_BLOCKED_MISSING_INPUT"
    if content_layer_status == "FAIL":
        return "CONTENT_LAYER_FAIL"
    if effective_bundle_status == "FAIL":
        return "BUNDLE_LAYER_FAIL"
    if str(gate_result.get("critique_verdict", "NONE")).upper() == "NON_BLOCKING_RISK":
        return "CRITIQUE_NON_BLOCKING_RISK"
    if critique_adjudication_verdict == "CONTINUE_WITH_LIVE_RISK":
        return "CONTINUE_WITH_LIVE_RISK"
    if override_status == "APPROVED_OVERRIDE":
        return "OVERRIDE_CONTINUATION_ACTIVE"
    if content_layer_status == "WARN":
        return "CONTENT_LAYER_WARN"
    return "ORDINARY_CONTINUATION_READY"


def wrapper_status_from_truth(dominant_truth: str, content_layer_status: str, bundle_layer_status: str) -> str:
    truth = dominant_truth.upper()
    if truth in {"CONTENT_LAYER_FAIL", "BUNDLE_LAYER_FAIL"}:
        return "FAIL"
    if truth in {
        "REVIEW_BLOCKED_MISSING_RUNTIME_VALIDATION",
        "REVIEW_BLOCKED_MISSING_INPUT",
        "OVERRIDE_CONTINUATION_ACTIVE",
        "CONTINUE_WITH_LIVE_RISK",
        "CRITIQUE_NON_BLOCKING_RISK",
    }:
        return "WARN"
    if content_layer_status == "WARN" or bundle_layer_status == "WARN":
        return "WARN"
    return content_layer_status


def handoff_status_from_gate(result: dict[str, object], artifact_type: str, sections: dict[str, list[str]]) -> str:
    dominant_truth = str(
        result.get("dominant_workflow_truth")
        or dominant_workflow_truth(
            artifact_type,
            sections,
            result,
            bundle_layer_status=str(result.get("bundle_layer_status", "PASS")),
        )
    ).upper()
    status = str(result["status"]).upper()
    if dominant_truth in {"REVIEW_BLOCKED_MISSING_RUNTIME_VALIDATION", "REVIEW_BLOCKED_MISSING_INPUT"}:
        return "BLOCKED_PENDING_INPUT"
    if dominant_truth == "BUNDLE_LAYER_FAIL":
        return "BLOCKED_PENDING_PACKET_REPAIR"
    if status == "PASS":
        return "READY_FOR_ORDINARY_HANDOFF"
    if status == "WARN":
        return "READY_WITH_EXPLICIT_WARNING"
    if str(result.get("reentry_route", "NONE")).upper() == "OPERATOR_ESCALATION":
        return "ESCALATED"
    critique_verdict = str(result.get("critique_verdict", "NOT_REQUIRED")).upper()
    if critique_verdict == "ESCALATE":
        return "ESCALATED"
    if "APPROVED_OVERRIDE" in str(result.get("override_status", "")).upper():
        return "READY_WITH_EXPLICIT_WARNING"
    return "BLOCKED_PENDING_OVERRIDE" if "OVERRIDE" in " ".join(result.get("errors", [])) else "BLOCKED_PENDING_REWORK"


def default_output_path(target_path: Path, artifact_type: str, round_reference: str) -> Path:
    today = datetime.now().strftime("%Y-%m-%d")
    round_token = round_reference if round_reference != "NONE" else "R0000"
    hint = normalize_hint(target_path.stem.replace(round_token, ""))
    return target_path.with_name(f"HANDOFF_PACKET_{round_token}_{artifact_type}_{hint}_{today}.md")


def should_persist_handoff(gate_result: dict[str, object], *, explicit_output: bool = False) -> bool:
    if explicit_output:
        return True
    status = str(gate_result.get("status", "PASS")).upper()
    if status != "PASS":
        return True
    if str(gate_result.get("reentry_route", "NONE")).upper() != "NONE":
        return True
    if str(gate_result.get("override_status", "NONE")).upper() not in {"", "NONE"}:
        return True
    return False


def list_or_none(items: list[str]) -> list[str] | str:
    return items if items else "NONE"


def auto_captured_records_from_gate(gate_result: dict[str, object]) -> list[str] | str:
    records = [str(item) for item in gate_result.get("captured_record_refs", []) if str(item).strip()]
    if records:
        return records
    if str(gate_result.get("evidence_ledger", "NONE")).upper() == "NONE":
        return ["AUTO_CAPTURE_DISABLED"]
    return "NONE"


def next_route_from_gate(default_next_owner: str, gate_result: dict[str, object]) -> str:
    reentry_route = str(gate_result.get("reentry_route", "NONE")).upper()
    if reentry_route == "RETURN_TO_OWNER_FOR_REWORK":
        return "ORIGINAL_OWNER_REWORK_ROUTE"
    if reentry_route == "RETURN_FOR_FRESH_CRITIQUE":
        return "FRESH_CRITIQUE_ROUTE"
    if reentry_route == "RETURN_TO_REVIEWER":
        return "CURRENT_REVIEWER_ROUTE"
    if reentry_route == "OPERATOR_ESCALATION":
        return "OPERATOR_ESCALATION"
    return default_next_owner


def bundle_completeness_from_gate(gate_result: dict[str, object]) -> str:
    if str(gate_result.get("critic_required", False)).lower() == "true":
        if str(gate_result.get("critique_report_reference", "NONE")).upper() == "NONE":
            return "INCOMPLETE"
    return "COMPLETE"


def build_payload(target_path: Path, artifact_type: str, sections: dict[str, list[str]], gate_result: dict[str, object]) -> dict[str, object]:
    round_reference = infer_round_reference(target_path, sections)
    review_output = review_decision_output(artifact_type, sections)
    content_layer_status = str(gate_result.get("content_layer_status", gate_result.get("status", "PASS"))).upper()
    bundle_layer_status = str(gate_result.get("bundle_layer_status", "PASS")).upper()
    dominant_truth = str(
        gate_result.get("dominant_workflow_truth")
        or dominant_workflow_truth(
            artifact_type,
            sections,
            gate_result,
            bundle_layer_status=bundle_layer_status,
        )
    ).upper()
    handoff_status = handoff_status_from_gate(gate_result, artifact_type, sections)
    next_owner = next_route_from_gate(map_next_owner(artifact_type, sections), gate_result)
    warnings = [str(item) for item in gate_result.get("warnings", [])]
    errors = [str(item) for item in gate_result.get("errors", [])]
    live_uncertainties_source = warnings + errors
    artifact_bundle = [
        f"TARGET_ARTIFACT: {target_path}",
        f"CRITIQUE_REPORT: {gate_result.get('critique_report_reference', 'NONE')}",
        f"CRITIQUE_RESPONSE: {gate_result.get('critique_response_reference', 'NONE')}",
        f"CRITIQUE_ADJUDICATION: {gate_result.get('critique_adjudication_reference', 'NONE')}",
        f"OVERRIDE_RECORD: {gate_result.get('override_record_reference', 'NONE')}",
    ]
    required_actions: list[str] = []
    blocking_items = list(errors)
    if dominant_truth == "REVIEW_BLOCKED_MISSING_RUNTIME_VALIDATION":
        required_actions.append("REQUEST_NEW_RUNTIME_VALIDATION_INPUT")
        blocking_items.append("REVIEW_BLOCKED_MISSING_RUNTIME_VALIDATION")
    elif dominant_truth == "REVIEW_BLOCKED_MISSING_INPUT":
        required_actions.append("REQUEST_MISSING_REVIEW_INPUT")
        blocking_items.append("REVIEW_BLOCKED_MISSING_INPUT")
    elif dominant_truth == "BUNDLE_LAYER_FAIL":
        required_actions.append("REPAIR_OR_REGENERATE_CLOSEOUT_BUNDLE")
        blocking_items.append("BUNDLE_LAYER_FAIL")
    elif dominant_truth == "CONTINUE_WITH_LIVE_RISK":
        required_actions.append("CARRY_FORWARD_ADJUDICATED_LIVE_RISK")
    elif dominant_truth == "CRITIQUE_NON_BLOCKING_RISK":
        required_actions.append("CARRY_FORWARD_NON_BLOCKING_CRITIQUE_RISK")
    if errors:
        required_actions.extend([f"RESOLVE: {item}" for item in errors])
    elif warnings and not required_actions:
        required_actions.extend([f"CARRY_FORWARD_WARNING: {item}" for item in warnings])
    if not required_actions:
        required_actions.append("NONE")

    return {
        "ROUND_REFERENCE": [
            f"GRN: {round_reference}",
            f"MANIFEST_REFERENCE: {validator.find_repo_root(target_path) / 'Governance' / 'GOVERNANCE_MANIFEST.md'}",
        ],
        "TARGET_ARTIFACT_REFERENCE": [
            f"TARGET_PATH: {target_path}",
            f"TARGET_NAME: {target_path.name}",
        ],
        "TARGET_ARTIFACT_TYPE": [artifact_type],
        "HANDOFF_STATUS": [handoff_status],
        "NEXT_OWNER_OR_REVIEWER": [next_owner],
        "GATE_RESULT_SUMMARY": [
            f"GATE_STATUS: {gate_result['status']}",
            f"CONTENT_LAYER_STATUS: {content_layer_status}",
            f"BUNDLE_LAYER_STATUS: {bundle_layer_status}",
            f"VALIDATOR_STATUS: {gate_result['validator_status']}",
            f"CRITIC_REQUIRED: {gate_result['critic_required']}",
            f"CRITIQUE_VERDICT: {gate_result['critique_verdict']}",
            f"CRITIQUE_RESPONSE_ASSESSMENT: {gate_result.get('critique_response_assessment', 'NONE')}",
            f"CRITIQUE_ADJUDICATION_VERDICT: {gate_result.get('critique_adjudication_verdict', 'NONE')}",
            f"OVERRIDE_STATUS: {gate_result['override_status']}",
            f"REVIEW_DECISION_OUTPUT: {review_output}",
            f"DOMINANT_WORKFLOW_TRUTH: {dominant_truth}",
        ],
        "ARTIFACT_BUNDLE_INVENTORY": artifact_bundle,
        "REENTRY_ROUTE_STATUS": [str(gate_result.get("reentry_route", "NONE")).upper()],
        "AUTO_RETURN_ACTIONS": list_or_none([str(item) for item in gate_result.get("auto_return_actions", []) if str(item).strip()]),
        "AUTO_CAPTURED_RECORDS": auto_captured_records_from_gate(gate_result),
        "BUNDLE_COMPLETENESS_STATUS": [bundle_completeness_from_gate(gate_result)],
        "REQUIRED_ACTIONS": required_actions,
        "BLOCKING_ITEMS": list_or_none(blocking_items),
        "EVIDENCE_BINDING_BLOCK": "This block binds the handoff status to the target artifact and the close-out gate result.",
        "SURFACES_INSPECTED": [
            f"SURFACE_ID: HANDOFF_TARGET | {target_path}",
            f"SURFACE_ID: HANDOFF_GATE_RESULT | {gate_result['status']}",
            f"SURFACE_ID: HANDOFF_CRITIQUE_REPORT | {gate_result.get('critique_report_reference', 'NONE')}",
        ],
        "DECISIVE_CLAIMS": [
            "CLAIM_ID: HANDOFF_STATUS_IS_SUPPORTED | the packet status accurately reflects whether ordinary handoff may continue",
            "CLAIM_ID: NEXT_OWNER_IS_EXPLICIT | the next reviewer/owner route is explicit rather than implied",
        ],
        "CLAIM_TO_EVIDENCE_BINDINGS": [
            f"CLAIM_ID: HANDOFF_STATUS_IS_SUPPORTED | SURFACE_ID: HANDOFF_GATE_RESULT | PROVES: gate status and blocker set are carried into packet status | NOT_YET_PROVEN: substantive correctness beyond gated surfaces",
            f"CLAIM_ID: NEXT_OWNER_IS_EXPLICIT | SURFACE_ID: HANDOFF_TARGET | PROVES: target family is routed to an explicit next owner/reviewer | NOT_YET_PROVEN: downstream acceptance",
        ],
        "MATERIAL_DELTA": [
            "PLANNING_OR_PACKET_DELTA_LANDED | one governed handoff packet was compiled from the target artifact and current close-out gate state"
        ],
        "LIVE_UNCERTAINTIES": ["NONE"] if not live_uncertainties_source else [f"- {item}" for item in live_uncertainties_source[:5]],
        "NEXT_EVIDENCE_NEEDED": ["NONE"] if not errors else [f"- {item}" for item in errors[:5]],
        "OUT_OF_SCOPE_OR_NOT_CHECKED": [
            "NONE" if gate_result["status"] == "PASS" else "Downstream substantive correctness beyond validator/critic/gate surfaces remains out of scope for this packet"
        ],
        "CONCISE_HANDOFF_NOTE": [
            f"The packet was generated from {artifact_type} and reflects dominant workflow truth `{dominant_truth}` with content-layer status `{content_layer_status}` and bundle-layer status `{bundle_layer_status}`.",
        ],
    }


def write_outputs(
    *,
    payload: dict[str, object],
    output_path: Path,
    output_json_sidecar: bool = False,
) -> dict[str, str]:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    rendered = compiler.compile_markdown("HANDOFF_PACKET", "HANDOFF_PACKET", payload)
    output_path.write_text(rendered, encoding="utf-8")
    refs = {"markdown_output": str(output_path), "json_sidecar": "NONE"}
    if output_json_sidecar:
        json_sidecar = output_path.with_suffix(".json")
        json_sidecar.write_text(json.dumps(payload, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
        refs["json_sidecar"] = str(json_sidecar)
    return refs


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True)
    parser.add_argument("--artifact-type")
    parser.add_argument("--output")
    parser.add_argument("--output-json-sidecar", action="store_true")
    parser.add_argument("--auto-discover-sidecars", action="store_true")
    parser.add_argument("--no-default-capture", action="store_true")
    args = parser.parse_args()

    target_path = Path(args.file).resolve()
    artifact_type = args.artifact_type or validator.infer_artifact_type(target_path)
    if not artifact_type:
        raise SystemExit(f"Could not infer artifact type for: {target_path.name}")
    sections = validator.parse_sections(target_path.read_text(encoding="utf-8"))
    gate_result = gate.run_gate(
        target_path=target_path,
        artifact_type_override=artifact_type,
        default_capture=not args.no_default_capture,
        auto_discover_sidecars=args.auto_discover_sidecars,
    )
    round_reference = infer_round_reference(target_path, sections)
    output_path = Path(args.output).resolve() if args.output else default_output_path(target_path, artifact_type, round_reference)
    payload = build_payload(target_path, artifact_type, sections, gate_result)
    output_refs = write_outputs(payload=payload, output_path=output_path, output_json_sidecar=args.output_json_sidecar)

    print(json.dumps({
        "status": gate_result["status"],
        "artifact_type": artifact_type,
        "output": output_refs["markdown_output"],
        "json_sidecar": output_refs["json_sidecar"],
        "gate_result": gate_result,
    }, indent=2))
    return 1 if gate_result["status"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())

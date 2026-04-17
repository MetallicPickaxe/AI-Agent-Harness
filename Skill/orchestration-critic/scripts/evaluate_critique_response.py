from __future__ import annotations

import argparse
import importlib.util
import json
import re
from pathlib import Path
import sys


FINDING_ID_RE = re.compile(r"FINDING_ID:\s*([A-Z0-9_-]+)", re.IGNORECASE)
ALTERNATIVE_DISPOSITION_RE = re.compile(r"\b(REJECTED_WITH_EVIDENCE|STILL_LIVE|OUT_OF_SCOPE)\b", re.IGNORECASE)


def load_module(module_name: str, path: Path) -> object:
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load module from {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


HERE = Path(__file__).resolve()
VALIDATOR_DIR = HERE.parents[2] / "orchestration-artifact-validator" / "scripts"
if str(VALIDATOR_DIR) not in sys.path:
    sys.path.insert(0, str(VALIDATOR_DIR))

validator = load_module("orchestration_validator", VALIDATOR_DIR / "validate_orchestration_artifact.py")


def extract_finding_ids(text: str) -> list[str]:
    ordered: list[str] = []
    for match in FINDING_ID_RE.findall(text):
        token = match.upper()
        if token not in ordered:
            ordered.append(token)
    return ordered


def build_assessment(critique_report_path: Path, critique_response_path: Path, target_path: Path | None = None) -> dict[str, object]:
    critique_sections = validator.parse_sections(critique_report_path.read_text(encoding="utf-8"))
    response_sections = validator.parse_sections(critique_response_path.read_text(encoding="utf-8"))
    critique_findings = extract_finding_ids(validator.first_content(critique_sections, "FINDING_INDEX"))
    response_findings = extract_finding_ids(validator.first_content(response_sections, "FINDING_RESPONSE_INDEX"))
    missing_findings = [item for item in critique_findings if item not in response_findings]

    response_position = validator.first_content(response_sections, "OWNER_RESPONSE_POSITION").strip().upper() or "UNKNOWN"
    requested_next_route = validator.first_content(response_sections, "REQUESTED_NEXT_ROUTE").strip().upper() or "UNKNOWN"
    revised_surfaces = validator.first_content(response_sections, "REVISED_SURFACE_INVENTORY").strip()
    counter_evidence = validator.first_content(response_sections, "COUNTER_EVIDENCE_BINDINGS").strip()
    critique_alternatives = validator.first_content(critique_sections, "ALTERNATIVE_HYPOTHESES").strip()
    alternative_disposition = validator.first_content(response_sections, "ALTERNATIVE_HYPOTHESIS_DISPOSITION").strip()
    owner_return_action = validator.first_content(response_sections, "OWNER_RETURN_ACTION").strip() or "NONE"
    critique_target_reference = validator.first_content(critique_sections, "TARGET_REFERENCE")
    response_target_reference = validator.first_content(response_sections, "TARGET_ARTIFACT_REFERENCE")
    critique_target_fingerprint = validator.first_labeled_value(critique_target_reference, "TARGET_ARTIFACT_FINGERPRINT").strip().upper()
    response_critique_target_fingerprint = validator.first_labeled_value(response_target_reference, "CRITIQUE_TARGET_ARTIFACT_FINGERPRINT").strip().upper()
    response_current_target_fingerprint = validator.first_labeled_value(response_target_reference, "CURRENT_TARGET_ARTIFACT_FINGERPRINT").strip().upper()
    actual_current_target_fingerprint = (
        validator.artifact_fingerprint(target_path).upper() if target_path is not None and target_path.exists() else ""
    )

    issues: list[str] = []
    if missing_findings:
        issues.append(f"Missing response coverage for finding(s): {', '.join(missing_findings)}")
    if response_position == "ACCEPT_AND_REVISE" and revised_surfaces in {"", "NONE"}:
        issues.append("ACCEPT_AND_REVISE response must enumerate REVISED_SURFACE_INVENTORY")
    if response_position == "REBUT_WITH_BOUND_EVIDENCE":
        if "CLAIM_ID" not in counter_evidence.upper() or "SURFACE_ID" not in counter_evidence.upper():
            issues.append("REBUT_WITH_BOUND_EVIDENCE response must supply exact COUNTER_EVIDENCE_BINDINGS with CLAIM_ID and SURFACE_ID")
    if response_position == "REQUEST_ESCALATION" and requested_next_route != "OPERATOR_ESCALATION":
        issues.append("REQUEST_ESCALATION response must route to OPERATOR_ESCALATION")
    if response_position in {"ACCEPT_AND_REVISE", "REBUT_WITH_BOUND_EVIDENCE"} and requested_next_route not in {
        "RETURN_FOR_FRESH_CRITIQUE",
        "RETURN_TO_REVIEWER",
    }:
        issues.append("Non-escalation response must route to RETURN_FOR_FRESH_CRITIQUE or RETURN_TO_REVIEWER")
    if critique_alternatives not in {"", "NONE"} and response_position != "REQUEST_ESCALATION":
        if alternative_disposition in {"", "NONE"}:
            issues.append("Blocking critique preserved alternative hypotheses but the response omitted ALTERNATIVE_HYPOTHESIS_DISPOSITION")
        elif not ALTERNATIVE_DISPOSITION_RE.search(alternative_disposition):
            issues.append("ALTERNATIVE_HYPOTHESIS_DISPOSITION must visibly use REJECTED_WITH_EVIDENCE / STILL_LIVE / OUT_OF_SCOPE")
    if critique_target_fingerprint and response_critique_target_fingerprint and critique_target_fingerprint != response_critique_target_fingerprint:
        issues.append("CRITIQUE_TARGET_ARTIFACT_FINGERPRINT in the response does not match the source critique report")
    if actual_current_target_fingerprint and response_current_target_fingerprint and actual_current_target_fingerprint != response_current_target_fingerprint:
        issues.append("CURRENT_TARGET_ARTIFACT_FINGERPRINT in the response does not match the current target artifact revision")
    if (
        response_position != "REQUEST_ESCALATION"
        and critique_target_fingerprint
        and actual_current_target_fingerprint
        and critique_target_fingerprint != actual_current_target_fingerprint
        and requested_next_route not in {"RETURN_FOR_FRESH_CRITIQUE", "RETURN_TO_REVIEWER"}
    ):
        issues.append("Target artifact fingerprint drift requires REQUESTED_NEXT_ROUTE = RETURN_FOR_FRESH_CRITIQUE or RETURN_TO_REVIEWER")

    if response_position == "REQUEST_ESCALATION":
        assessment_status = "ESCALATION_REQUESTED"
        reentry_route = "OPERATOR_ESCALATION"
        auto_return_actions = [
            "Stop ordinary downstream flow.",
            "Escalate the critique disagreement with exact cited surfaces.",
        ]
    elif issues:
        assessment_status = "RESPONSE_INSUFFICIENT"
        reentry_route = "RETURN_TO_OWNER_FOR_REWORK"
        auto_return_actions = [
            "Return to the original owner role.",
            "Address the missing critique coverage or add exact revised/counter-evidence surfaces.",
        ]
    else:
        assessment_status = "RESPONSE_ACCEPTABLE"
        reentry_route = requested_next_route
        auto_return_actions = [
            "Use the declared requested next route.",
            "Do not resume ordinary flow until a fresh critique pass, one reviewer-side CRITIQUE_ADJUDICATION, or one explicit override resolves the blocking verdict.",
        ]

    target_reference = validator.first_content(response_sections, "TARGET_ARTIFACT_REFERENCE").strip() or "NONE"
    return {
        "status": assessment_status,
        "critique_report_reference": str(critique_report_path),
        "critique_response_reference": str(critique_response_path),
        "target_reference": str(target_path) if target_path else target_reference,
        "response_position": response_position,
        "requested_next_route": requested_next_route,
        "reentry_route": reentry_route,
        "owner_return_action": owner_return_action,
        "critique_target_artifact_fingerprint": critique_target_fingerprint or "NONE",
        "response_critique_target_artifact_fingerprint": response_critique_target_fingerprint or "NONE",
        "response_current_target_artifact_fingerprint": response_current_target_fingerprint or "NONE",
        "actual_current_target_artifact_fingerprint": actual_current_target_fingerprint or "NONE",
        "missing_findings": missing_findings,
        "issues": issues,
        "auto_return_actions": auto_return_actions,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--critique-report", required=True)
    parser.add_argument("--critique-response", required=True)
    parser.add_argument("--target")
    parser.add_argument("--output")
    args = parser.parse_args()

    result = build_assessment(
        Path(args.critique_report).resolve(),
        Path(args.critique_response).resolve(),
        Path(args.target).resolve() if args.target else None,
    )
    rendered = json.dumps(result, indent=2, ensure_ascii=True)
    if args.output:
        output_path = Path(args.output).resolve()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 1 if result["status"] == "RESPONSE_INSUFFICIENT" else 0


if __name__ == "__main__":
    raise SystemExit(main())

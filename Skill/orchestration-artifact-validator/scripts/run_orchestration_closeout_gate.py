from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
import re
import sys

import capture_evidence_record as capture_mod
import validate_orchestration_artifact as validator

CRITIC_REQUIRED_TYPES = {
    "COMPATIBILITY_CHECK",
    "TASK_SPLIT_STRATEGY",
    "TASK_TREE",
    "L1_WORK_SUMMARY",
    "L2_WORK_SUMMARY",
    "RECON_SCOPE",
    "RECON_ARTIFACT",
    "DIAGNOSTIC_REPORT",
    "DIFF_INTERPRETATION",
    "TEST_EVIDENCE_REPORT",
    "L3_EXECUTION_SUMMARY",
    "L1_INTEGRATION_REVIEW",
    "L1_REWORK_BRIEF",
}


LEADING_LIST_MARKER_RE = re.compile(r"^\s*(?:- |\* |\d+\.\s+)")


def load_response_evaluator() -> object:
    here = Path(__file__).resolve()
    critic_dir = here.parents[2] / "orchestration-critic" / "scripts"
    critic_dir_str = str(critic_dir)
    if critic_dir_str not in sys.path:
        sys.path.insert(0, critic_dir_str)
    import evaluate_critique_response

    return evaluate_critique_response


response_evaluator = load_response_evaluator()


def first_text(sections: dict[str, list[str]], key: str) -> str:
    values = sections.get(key, [])
    if not values:
        return ""
    stripped = values[0].strip()
    if "\n" not in stripped:
        return LEADING_LIST_MARKER_RE.sub("", stripped)
    return stripped


def mentions_target(text: str, target_path: Path) -> bool:
    hay = text.replace("\\", "/").upper()
    needles = {
        str(target_path).replace("\\", "/").upper(),
        target_path.name.upper(),
        target_path.stem.upper(),
    }
    return any(needle and needle in hay for needle in needles)


def discover_sidecar(target_path: Path, sidecar_type: str, critique_path: Path | None = None) -> Path | None:
    prefix_map = {
        "CRITIQUE_REPORT": "CRITIQUE_REPORT_",
        "CRITIQUE_RESPONSE": "CRITIQUE_RESPONSE_",
        "CRITIQUE_ADJUDICATION": "CRITIQUE_ADJUDICATION_",
        "OVERRIDE_RECORD": "OVERRIDE_RECORD_",
    }
    prefix = prefix_map[sidecar_type]
    exact_matches: list[Path] = []
    loose_candidates: list[Path] = []
    for candidate in sorted(target_path.parent.glob("*.md"), key=lambda item: item.stat().st_mtime, reverse=True):
        if candidate == target_path:
            continue
        if critique_path is not None and candidate == critique_path:
            continue
        if not candidate.name.upper().startswith(prefix):
            continue
        loose_candidates.append(candidate)
        try:
            _, _, sections = validate_one(candidate, sidecar_type)
        except Exception:
            continue
        if sidecar_type == "CRITIQUE_REPORT":
            target_reference = first_text(sections, "TARGET_REFERENCE")
            if mentions_target(target_reference, target_path):
                exact_matches.append(candidate)
        elif sidecar_type in {"CRITIQUE_RESPONSE", "CRITIQUE_ADJUDICATION", "OVERRIDE_RECORD"}:
            target_reference = first_text(sections, "TARGET_ARTIFACT_REFERENCE")
            if mentions_target(target_reference, target_path):
                exact_matches.append(candidate)
    if exact_matches:
        return exact_matches[0]
    if sidecar_type == "CRITIQUE_REPORT" and len(loose_candidates) == 1:
        return loose_candidates[0]
    return None


def capture_snapshot(path: Path, surface_id: str, why_inspected: str, ledger_path: Path) -> dict[str, object]:
    return capture_mod.append_file_snapshot(
        ledger_path=ledger_path,
        record_id=f"{surface_id}_{path.stem}_{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}",
        surface_id=surface_id,
        surface_type="ARTIFACT",
        why_inspected=why_inspected,
        path=path,
        reference=str(path),
        max_excerpt_lines=20,
    )


def capture_observation(surface_id: str, why_inspected: str, observation: dict[str, object], ledger_path: Path) -> dict[str, object]:
    return capture_mod.append_manual_observation(
        ledger_path=ledger_path,
        record_id=f"{surface_id}_{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}",
        surface_id=surface_id,
        surface_type="GATE_OBSERVATION",
        why_inspected=why_inspected,
        observation_text=json.dumps(observation, ensure_ascii=False),
        reference="INLINE_GATE_SUMMARY",
    )


def critique_verdict_from_payload(payload: dict[str, object] | None) -> str:
    if not payload:
        return "UNKNOWN"
    verdict = payload.get("CRITIC_VERDICT", [])
    if isinstance(verdict, list):
        verdict = verdict[0] if verdict else "UNKNOWN"
    text = str(verdict).strip().upper()
    return text or "UNKNOWN"


def validate_one(path: Path, explicit_type: str | None = None) -> tuple[str, dict[str, object], dict[str, list[str]]]:
    artifact_type = explicit_type or validator.infer_artifact_type(path)
    if not artifact_type:
        raise ValueError(f"Could not infer artifact type for: {path.name}")
    result = validator.validate(path, artifact_type)
    sections = validator.parse_sections(path.read_text(encoding="utf-8"))
    return artifact_type, result, sections


def run_gate(
    *,
    target_path: Path,
    artifact_type_override: str | None = None,
    critique_report: Path | None = None,
    critique_payload: dict[str, object] | None = None,
    critique_response: Path | None = None,
    critique_adjudication: Path | None = None,
    override_record: Path | None = None,
    evidence_ledger: Path | None = None,
    default_capture: bool = True,
    auto_discover_sidecars: bool = False,
) -> dict[str, object]:
    artifact_type, validator_result, _ = validate_one(target_path, artifact_type_override)
    critic_required = artifact_type in CRITIC_REQUIRED_TYPES
    current_target_fingerprint = validator.artifact_fingerprint(target_path)

    errors = [f"TARGET_VALIDATOR: {entry}" for entry in validator_result["errors"]]
    warnings = [f"TARGET_VALIDATOR: {entry}" for entry in validator_result["warnings"]]
    captured_records: list[str] = []

    ledger_path = None
    if default_capture:
        ledger_path = evidence_ledger.resolve() if evidence_ledger else validator.default_evidence_ledger(target_path)
        captured_records.append(capture_snapshot(target_path, "GATE_TARGET_ARTIFACT", "close-out gate target snapshot", ledger_path)["record_id"])

    critique_verdict = "NOT_REQUIRED"
    critique_target_fingerprint = "NONE"
    critique_revision_status = "NOT_APPLICABLE"
    critique_response_position = "NONE"
    critique_response_revision_status = "NOT_APPLICABLE"
    critique_adjudication_verdict = "NONE"
    critique_adjudication_revision_status = "NOT_APPLICABLE"
    critique_adjudication_next_route = "NONE"
    override_status = "NONE"
    override_target_fingerprint = "NONE"
    override_revision_status = "NOT_APPLICABLE"
    response_assessment: dict[str, object] = {
        "status": "NONE",
        "reentry_route": "NONE",
        "auto_return_actions": ["NONE"],
        "issues": [],
    }

    critique_input_path = critique_report.resolve() if critique_report else None
    if critique_input_path is None and critique_payload is None and auto_discover_sidecars:
        critique_input_path = discover_sidecar(target_path, "CRITIQUE_REPORT")

    if critic_required:
        if critique_input_path is None and critique_payload is None:
            errors.append("CRITIQUE_REQUIRED: critique report is missing for a critic-required artifact family")
        elif critique_input_path is None:
            critique_verdict = critique_verdict_from_payload(critique_payload)
            target_reference_lines = critique_payload.get("TARGET_REFERENCE", []) if isinstance(critique_payload, dict) else []
            critique_target_fingerprint = (
                validator.first_labeled_value("\n".join(str(item) for item in target_reference_lines), "TARGET_ARTIFACT_FINGERPRINT").strip().upper()
                or "NONE"
            )
            if critique_target_fingerprint not in {"", "NONE"} and critique_target_fingerprint != current_target_fingerprint:
                critique_revision_status = "STALE_FOR_CURRENT_TARGET"
            else:
                critique_revision_status = "CURRENT_TARGET_MATCH"
            if default_capture and ledger_path is not None:
                captured_records.append(
                    capture_observation(
                        "GATE_INLINE_CRITIQUE_SUMMARY",
                        "close-out gate inline critique summary",
                        {
                            "artifact_type": artifact_type,
                            "critique_verdict": critique_verdict,
                            "critique_reference": "INLINE_CRITIQUE_REPORT",
                        },
                        ledger_path,
                    )["record_id"]
                )
        else:
            critique_path = critique_input_path
            if not critique_path.exists():
                errors.append(f"CRITIQUE_REQUIRED: critique report not found: {critique_path}")
            else:
                _, critique_result, critique_sections = validate_one(critique_path, "CRITIQUE_REPORT")
                errors.extend([f"CRITIQUE_REPORT: {entry}" for entry in critique_result["errors"]])
                warnings.extend([f"CRITIQUE_REPORT: {entry}" for entry in critique_result["warnings"]])
                critique_target_fingerprint = (
                    validator.first_labeled_value(first_text(critique_sections, "TARGET_REFERENCE"), "TARGET_ARTIFACT_FINGERPRINT").strip().upper()
                    or "NONE"
                )
                if critique_target_fingerprint not in {"", "NONE"} and critique_target_fingerprint != current_target_fingerprint:
                    critique_revision_status = "STALE_FOR_CURRENT_TARGET"
                else:
                    critique_revision_status = "CURRENT_TARGET_MATCH"
                critique_verdict = first_text(critique_sections, "CRITIC_VERDICT").upper() or "UNKNOWN"
                if default_capture and ledger_path is not None:
                    captured_records.append(capture_snapshot(critique_path, "GATE_CRITIQUE_REPORT", "close-out gate critique snapshot", ledger_path)["record_id"])

    response_input_path = critique_response.resolve() if critique_response else None
    if response_input_path is None and auto_discover_sidecars and critique_input_path is not None:
        response_input_path = discover_sidecar(target_path, "CRITIQUE_RESPONSE", critique_input_path)

    if response_input_path is not None:
        response_path = response_input_path
        if not response_path.exists():
            errors.append(f"CRITIQUE_RESPONSE: file not found: {response_path}")
        else:
            _, response_result, response_sections = validate_one(response_path, "CRITIQUE_RESPONSE")
            errors.extend([f"CRITIQUE_RESPONSE: {entry}" for entry in response_result["errors"]])
            warnings.extend([f"CRITIQUE_RESPONSE: {entry}" for entry in response_result["warnings"]])
            response_critique_fingerprint = (
                validator.first_labeled_value(first_text(response_sections, "TARGET_ARTIFACT_REFERENCE"), "CRITIQUE_TARGET_ARTIFACT_FINGERPRINT").strip().upper()
                or "NONE"
            )
            response_current_fingerprint = (
                validator.first_labeled_value(first_text(response_sections, "TARGET_ARTIFACT_REFERENCE"), "CURRENT_TARGET_ARTIFACT_FINGERPRINT").strip().upper()
                or "NONE"
            )
            if response_current_fingerprint not in {"", "NONE"} and response_current_fingerprint != current_target_fingerprint:
                critique_response_revision_status = "STALE_FOR_CURRENT_TARGET"
                errors.append("CRITIQUE_RESPONSE: current target artifact fingerprint does not match the current target revision")
            elif critique_target_fingerprint not in {"", "NONE"} and response_critique_fingerprint not in {"", "NONE"} and response_critique_fingerprint != critique_target_fingerprint:
                critique_response_revision_status = "CRITIQUE_FINGERPRINT_MISMATCH"
                errors.append("CRITIQUE_RESPONSE: critique-target fingerprint does not match the persisted critique report")
            elif critique_target_fingerprint not in {"", "NONE"} and critique_target_fingerprint != current_target_fingerprint:
                critique_response_revision_status = "WAITING_FOR_FRESH_CRITIQUE"
            else:
                critique_response_revision_status = "CURRENT_TARGET_MATCH"
            critique_response_position = first_text(response_sections, "OWNER_RESPONSE_POSITION").upper() or "UNKNOWN"
            if default_capture and ledger_path is not None:
                captured_records.append(capture_snapshot(response_path, "GATE_CRITIQUE_RESPONSE", "close-out gate critique-response snapshot", ledger_path)["record_id"])
            if critique_input_path is not None:
                response_assessment = response_evaluator.build_assessment(critique_input_path, response_path, target_path)
                if default_capture and ledger_path is not None:
                    captured_records.append(
                        capture_observation(
                            "GATE_CRITIQUE_RESPONSE_ASSESSMENT",
                            "close-out gate critique-response assessment",
                            response_assessment,
                            ledger_path,
                        )["record_id"]
                    )
                if response_assessment["status"] == "RESPONSE_INSUFFICIENT":
                    errors.extend([f"CRITIQUE_RESPONSE_ASSESSMENT: {item}" for item in response_assessment["issues"]])
                elif response_assessment["status"] == "ESCALATION_REQUESTED":
                    critique_response_position = "REQUEST_ESCALATION"
            else:
                errors.append("CRITIQUE_RESPONSE: persisted critique report is required before one formal critique response may be assessed")

    adjudication_input_path = critique_adjudication.resolve() if critique_adjudication else None
    if adjudication_input_path is None and auto_discover_sidecars and critique_input_path is not None:
        adjudication_input_path = discover_sidecar(target_path, "CRITIQUE_ADJUDICATION", critique_input_path)

    if adjudication_input_path is not None:
        adjudication_path = adjudication_input_path
        if not adjudication_path.exists():
            errors.append(f"CRITIQUE_ADJUDICATION: file not found: {adjudication_path}")
        else:
            _, adjudication_result, adjudication_sections = validate_one(adjudication_path, "CRITIQUE_ADJUDICATION")
            errors.extend([f"CRITIQUE_ADJUDICATION: {entry}" for entry in adjudication_result["errors"]])
            warnings.extend([f"CRITIQUE_ADJUDICATION: {entry}" for entry in adjudication_result["warnings"]])
            adjudication_critique_target_fingerprint = (
                validator.first_labeled_value(first_text(adjudication_sections, "TARGET_ARTIFACT_REFERENCE"), "CRITIQUE_TARGET_ARTIFACT_FINGERPRINT").strip().upper()
                or "NONE"
            )
            adjudication_current_target_fingerprint = (
                validator.first_labeled_value(first_text(adjudication_sections, "TARGET_ARTIFACT_REFERENCE"), "CURRENT_TARGET_ARTIFACT_FINGERPRINT").strip().upper()
                or "NONE"
            )
            if adjudication_current_target_fingerprint not in {"", "NONE"} and adjudication_current_target_fingerprint != current_target_fingerprint:
                critique_adjudication_revision_status = "STALE_FOR_CURRENT_TARGET"
                errors.append("CRITIQUE_ADJUDICATION: current target artifact fingerprint does not match the current target revision")
            elif critique_target_fingerprint not in {"", "NONE"} and adjudication_critique_target_fingerprint not in {"", "NONE"} and adjudication_critique_target_fingerprint != critique_target_fingerprint:
                critique_adjudication_revision_status = "CRITIQUE_FINGERPRINT_MISMATCH"
                errors.append("CRITIQUE_ADJUDICATION: critique-target fingerprint does not match the source critique report")
            else:
                critique_adjudication_revision_status = "CURRENT_TARGET_MATCH"
            critique_adjudication_verdict = first_text(adjudication_sections, "CRITIQUE_ADJUDICATION_VERDICT").upper() or "UNKNOWN"
            critique_adjudication_next_route = first_text(adjudication_sections, "AUTHORIZED_NEXT_ROUTE").upper() or "UNKNOWN"
            if critique_response_position == "NONE":
                errors.append("CRITIQUE_ADJUDICATION: critique adjudication requires one formal CRITIQUE_RESPONSE")
            if response_assessment["status"] == "RESPONSE_INSUFFICIENT":
                errors.append("CRITIQUE_ADJUDICATION: critique adjudication may not proceed while critique-response assessment is RESPONSE_INSUFFICIENT")
            if default_capture and ledger_path is not None:
                captured_records.append(capture_snapshot(adjudication_path, "GATE_CRITIQUE_ADJUDICATION", "close-out gate critique-adjudication snapshot", ledger_path)["record_id"])

    override_input_path = override_record.resolve() if override_record else None
    if override_input_path is None and auto_discover_sidecars and critique_input_path is not None:
        override_input_path = discover_sidecar(target_path, "OVERRIDE_RECORD", critique_input_path)

    if override_input_path is not None:
        override_path = override_input_path
        if not override_path.exists():
            errors.append(f"OVERRIDE_RECORD: file not found: {override_path}")
        else:
            _, override_result, override_sections = validate_one(override_path, "OVERRIDE_RECORD")
            errors.extend([f"OVERRIDE_RECORD: {entry}" for entry in override_result["errors"]])
            warnings.extend([f"OVERRIDE_RECORD: {entry}" for entry in override_result["warnings"]])
            override_target_fingerprint = (
                validator.first_labeled_value(first_text(override_sections, "TARGET_ARTIFACT_REFERENCE"), "TARGET_ARTIFACT_FINGERPRINT").strip().upper()
                or "NONE"
            )
            if override_target_fingerprint not in {"", "NONE"} and override_target_fingerprint != current_target_fingerprint:
                override_revision_status = "STALE_FOR_CURRENT_TARGET"
                errors.append("OVERRIDE_RECORD: target artifact fingerprint no longer matches the current target revision; override is stale")
            else:
                override_revision_status = "CURRENT_TARGET_MATCH"
            override_status = first_text(override_sections, "OVERRIDE_STATUS").upper() or "UNKNOWN"
            if default_capture and ledger_path is not None:
                captured_records.append(capture_snapshot(override_path, "GATE_OVERRIDE_RECORD", "close-out gate override snapshot", ledger_path)["record_id"])

    override_approved = override_status == "APPROVED_OVERRIDE" and override_revision_status == "CURRENT_TARGET_MATCH"
    target_failed = validator_result["status"] == "FAIL"
    critique_blocking = critique_verdict in {"REWORK_REQUIRED", "ESCALATE"}
    critique_non_blocking_risk = critique_verdict == "NON_BLOCKING_RISK"
    adjudication_current = critique_adjudication_revision_status == "CURRENT_TARGET_MATCH"
    adjudication_allows_continuation = adjudication_current and critique_adjudication_verdict in {"BLOCKER_CLEARED", "CONTINUE_WITH_LIVE_RISK"}
    adjudication_preserves_blocker = adjudication_current and critique_adjudication_verdict == "BLOCKER_PRESERVED"
    adjudication_requires_override = adjudication_current and critique_adjudication_verdict == "OVERRIDE_ONLY"

    if critique_blocking and response_input_path is None and not override_approved:
        errors.append(f"CRITIQUE_REQUIRED: critique verdict is {critique_verdict} but no CRITIQUE_RESPONSE or approved override is present")

    if target_failed and not override_approved:
        errors.append("GATE_BLOCK: validator failure has no approved override")
    if critic_required and critique_verdict == "UNKNOWN":
        errors.append("GATE_BLOCK: critic-required artifact has no resolvable critique verdict")
    if critique_blocking and not override_approved:
        if adjudication_allows_continuation:
            if critique_adjudication_verdict == "CONTINUE_WITH_LIVE_RISK":
                warnings.append("CRITIQUE_ADJUDICATION: reviewer authorized continuation with explicit live risk carry-forward")
        elif adjudication_preserves_blocker:
            errors.append(f"GATE_BLOCK: critique verdict {critique_verdict} remains preserved after reviewer adjudication")
        elif adjudication_requires_override:
            errors.append("GATE_BLOCK: reviewer adjudication requires explicit override before ordinary continuation")
        else:
            errors.append(f"GATE_BLOCK: critique verdict {critique_verdict} blocks ordinary continuation without reviewer adjudication or approved override")
    if override_status in {"DENIED_OVERRIDE", "EXPIRED_OVERRIDE"}:
        errors.append(f"GATE_BLOCK: override record status is {override_status}")
    if critique_non_blocking_risk:
        warnings.append("CRITIQUE_REPORT: non-blocking critique risk remains live and must be carried forward explicitly in downstream handoff")

    reentry_route = str(response_assessment.get("reentry_route", "NONE")).upper()
    if adjudication_current:
        if critique_adjudication_verdict in {"BLOCKER_CLEARED", "CONTINUE_WITH_LIVE_RISK"}:
            reentry_route = "NONE"
        elif critique_adjudication_verdict == "BLOCKER_PRESERVED":
            reentry_route = "RETURN_TO_OWNER_FOR_REWORK"
        elif critique_adjudication_verdict == "OVERRIDE_ONLY":
            reentry_route = "OPERATOR_ESCALATION"
    if reentry_route == "NONE" and not adjudication_allows_continuation:
        if critique_verdict == "ESCALATE":
            reentry_route = "OPERATOR_ESCALATION"
        elif critique_blocking:
            reentry_route = "RETURN_TO_OWNER_FOR_REWORK"

    auto_return_actions = list(response_assessment.get("auto_return_actions", []))
    if adjudication_current and critique_adjudication_verdict == "CONTINUE_WITH_LIVE_RISK":
        auto_return_actions = [
            "Continue ordinary downstream flow with explicit live-risk carry-forward.",
            "Do not narrate the original critique blocker as erased; preserve the adjudicated live risk in downstream handoff.",
        ]
    elif adjudication_current and critique_adjudication_verdict == "BLOCKER_CLEARED":
        auto_return_actions = [
            "Resume ordinary downstream flow on the current target fingerprint.",
            "Preserve the adjudication record as the reviewer-side clearance carrier for this blocker.",
        ]
    elif adjudication_current and critique_adjudication_verdict == "OVERRIDE_ONLY":
        auto_return_actions = [
            "Stop ordinary downstream flow.",
            "Request one explicit higher-authority override for the exact blocked signal or finding set.",
        ]
    elif adjudication_current and critique_adjudication_verdict == "BLOCKER_PRESERVED":
        auto_return_actions = [
            "Return to the original owner role.",
            "The reviewer preserved the blocker; further owner-side rework is still required before ordinary flow may continue.",
        ]
    elif not auto_return_actions or auto_return_actions == ["NONE"]:
        if critique_verdict == "ESCALATE":
            auto_return_actions = [
                "Stop ordinary downstream flow.",
                "Escalate the bounded critique conflict to the operator or higher reviewer.",
            ]
        elif critique_non_blocking_risk:
            auto_return_actions = [
                "Continue ordinary downstream flow with explicit critique-risk carry-forward.",
                "Do not narrate the current warning pressure as if the critique disappeared or the target was fully cleared.",
            ]
        elif critique_blocking:
            auto_return_actions = [
                "Return to the original owner role.",
                "Address the critique findings or submit one bounded CRITIQUE_RESPONSE before ordinary flow resumes.",
            ]
        else:
            auto_return_actions = ["NONE"]

    status = "FAIL" if errors else "WARN" if warnings or override_approved or critique_non_blocking_risk else "PASS"
    result = {
        "artifact_type": artifact_type,
        "status": status,
        "current_target_artifact_fingerprint": current_target_fingerprint,
        "critic_required": critic_required,
        "validator_status": validator_result["status"],
        "critique_report_reference": str(critique_input_path) if critique_input_path is not None else "INLINE_CRITIQUE_REPORT" if critique_payload is not None else "NONE",
        "critique_verdict": critique_verdict,
        "critique_target_artifact_fingerprint": critique_target_fingerprint,
        "critique_revision_status": critique_revision_status,
        "critique_response_reference": str(response_input_path) if response_input_path is not None else "NONE",
        "critique_response_position": critique_response_position,
        "critique_response_revision_status": critique_response_revision_status,
        "critique_adjudication_reference": str(adjudication_input_path) if adjudication_input_path is not None else "NONE",
        "critique_adjudication_verdict": critique_adjudication_verdict,
        "critique_adjudication_revision_status": critique_adjudication_revision_status,
        "critique_adjudication_next_route": critique_adjudication_next_route,
        "override_record_reference": str(override_input_path) if override_input_path is not None else "NONE",
        "override_status": override_status,
        "override_target_artifact_fingerprint": override_target_fingerprint,
        "override_revision_status": override_revision_status,
        "critique_response_assessment": response_assessment["status"],
        "critique_response_assessment_issues": list(response_assessment.get("issues", [])),
        "reentry_route": reentry_route,
        "auto_return_actions": auto_return_actions,
        "errors": errors,
        "warnings": warnings,
        "evidence_ledger": str(ledger_path) if ledger_path is not None else "NONE",
        "captured_record_refs": captured_records,
    }
    if default_capture and ledger_path is not None:
        captured_records.append(
            capture_observation(
                "GATE_RESULT_SUMMARY",
                "close-out gate result summary",
                {
                    "artifact_type": artifact_type,
                    "status": status,
                    "critique_verdict": critique_verdict,
                    "critique_adjudication_verdict": critique_adjudication_verdict,
                    "reentry_route": reentry_route,
                    "override_status": override_status,
                },
                ledger_path,
            )["record_id"]
        )
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True, help="Target governed artifact path")
    parser.add_argument("--artifact-type", help="Explicit artifact type override")
    parser.add_argument("--critique-report", help="Optional critique report path")
    parser.add_argument("--critique-response", help="Optional critique response path")
    parser.add_argument("--critique-adjudication", help="Optional critique adjudication path")
    parser.add_argument("--override-record", help="Optional override record path")
    parser.add_argument("--evidence-ledger", help="Explicit evidence-ledger JSONL path")
    parser.add_argument("--no-default-capture", action="store_true")
    parser.add_argument("--auto-discover-sidecars", action="store_true")
    args = parser.parse_args()

    target_path = Path(args.file).resolve()
    if not target_path.exists():
        print(json.dumps({"status": "FAIL", "errors": [f"File not found: {target_path}"]}, indent=2))
        return 1

    result = run_gate(
        target_path=target_path,
        artifact_type_override=args.artifact_type,
        critique_report=Path(args.critique_report).resolve() if args.critique_report else None,
        critique_response=Path(args.critique_response).resolve() if args.critique_response else None,
        critique_adjudication=Path(args.critique_adjudication).resolve() if args.critique_adjudication else None,
        override_record=Path(args.override_record).resolve() if args.override_record else None,
        evidence_ledger=Path(args.evidence_ledger).resolve() if args.evidence_ledger else None,
        default_capture=not args.no_default_capture,
        auto_discover_sidecars=args.auto_discover_sidecars,
    )
    print(json.dumps(result, indent=2))
    return 1 if result["status"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())

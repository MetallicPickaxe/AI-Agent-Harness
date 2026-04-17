from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
import sys

import build_handoff_packet as handoff
import capture_evidence_record as capture_mod
import run_orchestration_closeout_gate as gate
import validate_orchestration_artifact as validator


def load_critique_packet_module() -> object:
    here = Path(__file__).resolve()
    critic_dir = here.parents[2] / "orchestration-critic" / "scripts"
    critic_dir_str = str(critic_dir)
    if critic_dir_str not in sys.path:
        sys.path.insert(0, critic_dir_str)
    import build_critique_packet

    return build_critique_packet


critique_packet = load_critique_packet_module()


def load_critique_report_module() -> object:
    here = Path(__file__).resolve()
    critic_dir = here.parents[2] / "orchestration-critic" / "scripts"
    critic_dir_str = str(critic_dir)
    if critic_dir_str not in sys.path:
        sys.path.insert(0, critic_dir_str)
    import generate_critique_report

    return generate_critique_report


critique_report_builder = load_critique_report_module()


ROLE_ALLOWED_TYPES = {
    "L1": {
        "L1_INTEGRATION_REVIEW",
        "L1_REWORK_BRIEF",
        "L1_WORK_SUMMARY",
    },
    "L2": {
        "COMPATIBILITY_CHECK",
        "TASK_SPLIT_STRATEGY",
        "TASK_TREE",
        "L2_WORK_SUMMARY",
    },
    "L3": {
        "RECON_SCOPE",
        "RECON_ARTIFACT",
        "DIAGNOSTIC_REPORT",
        "TEST_EVIDENCE_REPORT",
        "DIFF_INTERPRETATION",
        "L3_EXECUTION_SUMMARY",
    },
}


def capture_generated_file(path: Path, surface_id: str, why_inspected: str, ledger_path: Path | None, refs: list[str]) -> None:
    if ledger_path is None:
        return
    refs.append(
        capture_mod.append_file_snapshot(
            ledger_path=ledger_path,
            record_id=f"{surface_id}_{path.stem}_{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}",
            surface_id=surface_id,
            surface_type="GENERATED_ARTIFACT",
            why_inspected=why_inspected,
            path=path,
            reference=str(path),
        )["record_id"]
    )


def should_persist_critique_report(
    critique_output: dict[str, object] | None,
    *,
    explicit_output: bool = False,
) -> bool:
    if critique_output is None:
        return False
    return critique_report_builder.should_persist_report(critique_output, explicit_output=explicit_output)


def resolved_sidecar_path(reference: object) -> Path | None:
    text = str(reference).strip()
    if text in {
        "",
        "NONE",
        "INLINE_ONLY",
        "INLINE_CRITIQUE_REPORT",
        "INLINE_CRITIQUE_PACKET",
    }:
        return None
    candidate = Path(text).resolve()
    return candidate if candidate.exists() else None


def status_rank(status: str) -> int:
    ranks = {"PASS": 0, "WARN": 1, "FAIL": 2}
    return ranks.get(str(status).upper(), 0)


def merge_status(left: str, right: str) -> str:
    return left if status_rank(left) >= status_rank(right) else right


def scan_generated_bundle(
    *,
    target_path: Path,
    artifact_type: str,
    critique_report_path: Path | None,
    critique_payload: dict[str, object] | None,
    critique_response_path: Path | None,
    critique_adjudication_path: Path | None,
    override_record_path: Path | None,
    handoff_path: Path | None,
) -> dict[str, object]:
    artifact_checks: list[dict[str, object]] = []
    if critique_report_path is not None and critique_report_path.exists():
        critique_validation = validator.validate(critique_report_path, "CRITIQUE_REPORT")
        artifact_checks.append(
            {
                "file": str(critique_report_path),
                "artifact_type": "CRITIQUE_REPORT",
                "status": critique_validation["status"],
                "errors": critique_validation["errors"],
                "warnings": critique_validation["warnings"],
            }
        )
    if handoff_path is not None and handoff_path.exists():
        handoff_validation = validator.validate(handoff_path, "HANDOFF_PACKET")
        artifact_checks.append(
            {
                "file": str(handoff_path),
                "artifact_type": "HANDOFF_PACKET",
                "status": handoff_validation["status"],
                "errors": handoff_validation["errors"],
                "warnings": handoff_validation["warnings"],
            }
        )
    bundle_gate_result = gate.run_gate(
        target_path=target_path,
        artifact_type_override=artifact_type,
        critique_report=critique_report_path,
        critique_payload=critique_payload if critique_report_path is None else None,
        critique_response=critique_response_path,
        critique_adjudication=critique_adjudication_path,
        override_record=override_record_path,
        default_capture=False,
        auto_discover_sidecars=False,
    )
    blocking = [entry for entry in artifact_checks if entry["status"] == "FAIL"]
    warnings_only = [entry for entry in artifact_checks if entry["status"] == "WARN"]
    status = bundle_gate_result["status"]
    if blocking:
        status = "FAIL"
    elif warnings_only and status != "FAIL":
        status = "WARN"
    return {
        "status": status,
        "artifact_checks": artifact_checks,
        "bundle_gate_result": bundle_gate_result,
    }


def run_role_closeout(
    *,
    role: str,
    target_path: Path,
    artifact_type_override: str | None = None,
    critique_packet_output: Path | None = None,
    critique_report_output: Path | None = None,
    handoff_output: Path | None = None,
    auto_discover_sidecars: bool = True,
    default_capture: bool = True,
    persist_critique_packet: bool = False,
    persist_passing_critique: bool = False,
    persist_passing_handoff: bool = False,
    persist_json_sidecars: bool = False,
) -> dict[str, object]:
    artifact_type = artifact_type_override or critique_packet.infer_artifact_type(target_path)
    if not artifact_type:
        raise ValueError(f"Could not infer artifact type for: {target_path.name}")
    if artifact_type not in ROLE_ALLOWED_TYPES[role]:
        raise ValueError(f"{role} close-out wrapper does not own artifact type: {artifact_type}")

    target_sections = validator.parse_sections(target_path.read_text(encoding="utf-8"))
    ledger_path = validator.default_evidence_ledger(target_path) if default_capture else None
    generated_capture_refs: list[str] = []
    persisted_outputs: list[str] = []

    packet = critique_packet.build_packet(target_path, artifact_type)
    critique_packet_reference = "INLINE_CRITIQUE_PACKET"
    if critique_packet_output is not None or persist_critique_packet:
        critique_packet_path = critique_packet_output or target_path.with_suffix(".critique-packet.json")
        critique_packet_path.parent.mkdir(parents=True, exist_ok=True)
        critique_packet_path.write_text(json.dumps(packet, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
        critique_packet_reference = str(critique_packet_path)
        persisted_outputs.append(str(critique_packet_path))
        capture_generated_file(
            critique_packet_path,
            "ROLE_CLOSEOUT_CRITIQUE_PACKET",
            "role-local one-key close-out critique packet",
            ledger_path,
            generated_capture_refs,
        )

    critique_output: dict[str, object] | None = None
    critique_report_path: Path | None = None
    if artifact_type in gate.CRITIC_REQUIRED_TYPES:
        critique_output = critique_report_builder.build_payload(
            target_path=target_path,
            artifact_type=artifact_type,
            owner_role=role,
            target_sections=target_sections,
            packet=packet,
            packet_reference=critique_packet_reference,
        )
        if should_persist_critique_report(
            critique_output,
            explicit_output=critique_report_output is not None or persist_passing_critique,
        ):
            critique_report_path = critique_report_output or critique_report_builder.default_output_path(
                target_path,
                role,
                critique_report_builder.infer_round_reference(
                    target_path,
                    target_sections,
                ),
            )
            critique_report_builder.write_outputs(
                payload=critique_output,
                output_path=critique_report_path,
                output_json_sidecar=persist_json_sidecars,
            )
            persisted_outputs.append(str(critique_report_path))
            capture_generated_file(
                critique_report_path,
                "ROLE_CLOSEOUT_CRITIQUE_REPORT",
                "role-local one-key close-out generated critique report",
                ledger_path,
                generated_capture_refs,
            )

    gate_result = gate.run_gate(
        target_path=target_path,
        artifact_type_override=artifact_type,
        critique_report=critique_report_path,
        critique_payload=critique_output if critique_report_path is None else None,
        default_capture=default_capture,
        auto_discover_sidecars=auto_discover_sidecars,
    )

    content_gate_result = {
        **gate_result,
        "captured_record_refs": list(gate_result.get("captured_record_refs", [])) + list(generated_capture_refs),
    }
    resolved_critique_response = resolved_sidecar_path(content_gate_result.get("critique_response_reference"))
    resolved_critique_adjudication = resolved_sidecar_path(content_gate_result.get("critique_adjudication_reference"))
    resolved_override_record = resolved_sidecar_path(content_gate_result.get("override_record_reference"))
    round_reference = handoff.infer_round_reference(target_path, target_sections)

    def synthesize_wrapper_result(
        *,
        bundle_layer_status: str,
        bundle_diagnostics: list[tuple[str, str]],
    ) -> dict[str, object]:
        content_layer_status = str(content_gate_result.get("status", "PASS")).upper()
        dominant_truth = handoff.dominant_workflow_truth(
            artifact_type,
            target_sections,
            content_gate_result,
            bundle_layer_status=bundle_layer_status,
        )
        review_output = handoff.review_decision_output(artifact_type, target_sections)
        final_status = handoff.wrapper_status_from_truth(
            dominant_truth,
            content_layer_status,
            bundle_layer_status,
        )
        errors = list(content_gate_result.get("errors", []))
        warnings = list(content_gate_result.get("warnings", []))
        for diagnostic_level, message in bundle_diagnostics:
            if diagnostic_level == "FAIL" and dominant_truth == "BUNDLE_LAYER_FAIL":
                errors.append(message)
            else:
                warnings.append(f"{message}; dominant workflow truth preserved as {dominant_truth}")
        return {
            **content_gate_result,
            "status": final_status,
            "content_layer_status": content_layer_status,
            "bundle_layer_status": bundle_layer_status,
            "review_decision_output": review_output,
            "dominant_workflow_truth": dominant_truth,
            "errors": errors,
            "warnings": warnings,
        }

    handoff_path: Path | None = None
    bundle_scan = scan_generated_bundle(
        target_path=target_path,
        artifact_type=artifact_type,
        critique_report_path=critique_report_path,
        critique_payload=critique_output if critique_report_path is None else None,
        critique_response_path=resolved_critique_response,
        critique_adjudication_path=resolved_critique_adjudication,
        override_record_path=resolved_override_record,
        handoff_path=handoff_path,
    )
    if ledger_path is not None:
        generated_capture_refs.append(
            capture_mod.append_manual_observation(
                ledger_path=ledger_path,
                record_id=f"ROLE_CLOSEOUT_BUNDLE_SCAN_{target_path.stem}_{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}",
                surface_id="ROLE_CLOSEOUT_BUNDLE_SCAN",
                surface_type="BUNDLE_SCAN",
                why_inspected="role-local one-key close-out post-write bundle scan",
                observation_text=json.dumps(bundle_scan, ensure_ascii=False),
                reference=str(target_path),
            )["record_id"]
        )

    bundle_layer_status = str(bundle_scan["status"]).upper()
    bundle_diagnostics: list[tuple[str, str]] = []
    if bundle_layer_status == "FAIL":
        bundle_diagnostics.append(("FAIL", "BUNDLE_SCAN: generated close-out bundle failed post-write validation"))
    elif bundle_layer_status == "WARN":
        bundle_diagnostics.append(("WARN", "BUNDLE_SCAN: generated close-out bundle emitted warnings"))

    final_gate_result = synthesize_wrapper_result(
        bundle_layer_status=bundle_layer_status,
        bundle_diagnostics=bundle_diagnostics,
    )
    final_payload = handoff.build_payload(target_path, artifact_type, target_sections, final_gate_result)
    if handoff.should_persist_handoff(
        final_gate_result,
        explicit_output=handoff_output is not None or persist_passing_handoff,
    ):
        handoff_path = handoff_output or handoff.default_output_path(target_path, artifact_type, round_reference)
        handoff.write_outputs(
            payload=final_payload,
            output_path=handoff_path,
            output_json_sidecar=persist_json_sidecars,
        )
        persisted_outputs.append(str(handoff_path))
        capture_generated_file(
            handoff_path,
            "ROLE_CLOSEOUT_HANDOFF_PACKET",
            "role-local one-key close-out generated handoff packet",
            ledger_path,
            generated_capture_refs,
        )

    if handoff_path is not None:
        handoff.write_outputs(
            payload=final_payload,
            output_path=handoff_path,
            output_json_sidecar=persist_json_sidecars,
        )
        written_handoff_status = str(final_payload["GATE_RESULT_SUMMARY"][0]).split(":", 1)[-1].strip().upper()
        final_handoff_validation = validator.validate(handoff_path, "HANDOFF_PACKET")
        bundle_layer_status = merge_status(bundle_layer_status, str(final_handoff_validation["status"]).upper())
        if final_handoff_validation["status"] == "FAIL":
            bundle_diagnostics.append(("FAIL", "HANDOFF_PACKET: final handoff packet failed post-write validation"))
        elif final_handoff_validation["status"] == "WARN":
            bundle_diagnostics.append(("WARN", "HANDOFF_PACKET: final handoff packet emitted warnings"))
        final_gate_result = synthesize_wrapper_result(
            bundle_layer_status=bundle_layer_status,
            bundle_diagnostics=bundle_diagnostics,
        )
        final_payload = handoff.build_payload(target_path, artifact_type, target_sections, final_gate_result)
        handoff.write_outputs(
            payload=final_payload,
            output_path=handoff_path,
            output_json_sidecar=persist_json_sidecars,
        )

    critique_reference = str(critique_report_path) if critique_report_path is not None else "INLINE_ONLY" if critique_output is not None else "NONE"
    handoff_reference = str(handoff_path) if handoff_path is not None else "INLINE_ONLY"

    return {
        "role": role,
        "artifact_type": artifact_type,
        "status": final_gate_result["status"],
        "target": str(target_path),
        "critique_packet": critique_packet_reference,
        "critique_report": critique_reference,
        "handoff_packet": handoff_reference,
        "gate_result": final_gate_result,
        "generated_capture_refs": generated_capture_refs,
        "persisted_outputs": persisted_outputs,
        "bundle_scan": bundle_scan,
        "handoff_status": final_payload["HANDOFF_STATUS"][0],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--role", required=True, choices=sorted(ROLE_ALLOWED_TYPES.keys()))
    parser.add_argument("--file", required=True)
    parser.add_argument("--artifact-type")
    parser.add_argument("--critique-packet-output")
    parser.add_argument("--critique-report-output")
    parser.add_argument("--handoff-output")
    parser.add_argument("--persist-critique-packet", action="store_true")
    parser.add_argument("--persist-passing-critique", action="store_true")
    parser.add_argument("--persist-passing-handoff", action="store_true")
    parser.add_argument("--persist-json-sidecars", action="store_true")
    parser.add_argument("--no-auto-discover-sidecars", action="store_true")
    parser.add_argument("--no-default-capture", action="store_true")
    args = parser.parse_args()

    result = run_role_closeout(
        role=args.role,
        target_path=Path(args.file).resolve(),
        artifact_type_override=args.artifact_type,
        critique_packet_output=Path(args.critique_packet_output).resolve() if args.critique_packet_output else None,
        critique_report_output=Path(args.critique_report_output).resolve() if args.critique_report_output else None,
        handoff_output=Path(args.handoff_output).resolve() if args.handoff_output else None,
        auto_discover_sidecars=not args.no_auto_discover_sidecars,
        default_capture=not args.no_default_capture,
        persist_critique_packet=args.persist_critique_packet,
        persist_passing_critique=args.persist_passing_critique,
        persist_passing_handoff=args.persist_passing_handoff,
        persist_json_sidecars=args.persist_json_sidecars,
    )
    print(json.dumps(result, indent=2))
    return 1 if result["status"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())

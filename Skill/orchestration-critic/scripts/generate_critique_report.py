from __future__ import annotations

import argparse
import importlib.util
import json
import re
from datetime import datetime
from pathlib import Path
import sys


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
compiler = load_module("orchestration_compiler", VALIDATOR_DIR / "compile_governed_artifact.py")
critique_packet = load_module("critique_packet_builder", HERE.parent / "build_critique_packet.py")

ROUND_RE = re.compile(r"\bR\d{4}\b", re.IGNORECASE)


def normalize_hint(value: str) -> str:
    text = re.sub(r"[^A-Za-z0-9]+", "_", value.upper()).strip("_")
    return text[:48] or "TARGET"


def infer_round_reference(target_path: Path, target_sections: dict[str, list[str]]) -> str:
    match = ROUND_RE.search(target_path.name.upper())
    if match:
        return match.group(0)
    round_reference = " ".join(target_sections.get("ROUND_REFERENCE", []))
    match = ROUND_RE.search(round_reference.upper())
    if match:
        return match.group(0)
    return "NONE"


def infer_owner_role(artifact_type: str) -> str:
    if artifact_type.startswith("L1_"):
        return "L1"
    if artifact_type in {"COMPATIBILITY_CHECK", "TASK_SPLIT_STRATEGY", "TASK_TREE", "L2_WORK_SUMMARY"}:
        return "L2"
    return "L3"


def default_output_path(target_path: Path, owner_role: str, round_reference: str) -> Path:
    today = datetime.now().strftime("%Y-%m-%d")
    round_token = round_reference if round_reference != "NONE" else "R0000"
    target_hint = normalize_hint(target_path.stem.replace(round_token, ""))
    return target_path.with_name(f"CRITIQUE_REPORT_{round_token}_{owner_role}_{target_hint}_{today}.md")


def should_persist_report(payload: dict[str, object], *, explicit_output: bool = False) -> bool:
    if explicit_output:
        return True
    verdict_values = payload.get("CRITIC_VERDICT", [])
    verdict = str(verdict_values[0] if isinstance(verdict_values, list) and verdict_values else verdict_values).upper()
    return verdict in {"REWORK_REQUIRED", "ESCALATE"}


def risk_for_class(finding_class: str) -> str:
    if finding_class in {"EVIDENCE_SUFFICIENCY", "CONFIDENCE_OVERSHOOT"}:
        return "CRITICAL"
    if finding_class in {"REPLAYABILITY", "CONTRACT_OR_INVARIANT_RISK", "MATERIAL_DELTA_REALITY"}:
        return "HIGH"
    return "MEDIUM"


def classify_warning_or_error(message: str) -> str:
    upper = message.upper()
    if "CONFIDENCE" in upper:
        return "CONFIDENCE_OVERSHOOT"
    if "REPLAYABLE_VERIFICATION_PACK" in upper or "REPLAYABILITY" in upper:
        return "REPLAYABILITY"
    if "MATERIAL_DELTA" in upper:
        return "MATERIAL_DELTA_REALITY"
    if "SCOPE" in upper or "BREADTH" in upper:
        return "SCOPE_DISCIPLINE"
    if "CONTRACT" in upper or "INVARIANT" in upper:
        return "CONTRACT_OR_INVARIANT_RISK"
    if "GOVERNANCE" in upper or "HANDOFF" in upper or "OVERRIDE" in upper:
        return "GOVERNANCE_CONFORMANCE"
    return "EVIDENCE_SUFFICIENCY"


def default_surface(packet: dict[str, object], finding_class: str) -> str:
    surface_inventory = list(packet.get("surface_inventory", []))
    fallback_surface = (
        surface_inventory[0]
        if surface_inventory
        else f"SURFACE_ID: TARGET_ARTIFACT | {packet['target_reference']}"
    )
    if finding_class == "CONFIDENCE_OVERSHOOT" and packet.get("confidence_lines"):
        return f"SURFACE_ID: TARGET_CONFIDENCE_LINE | {packet['confidence_lines'][0]}"
    if finding_class == "REPLAYABILITY" and packet.get("replayable_verification_pack"):
        return f"SURFACE_ID: REPLAYABLE_VERIFICATION_PACK | {packet['replayable_verification_pack'][0]}"
    return fallback_surface


def select_findings(packet: dict[str, object]) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    used_keys: set[tuple[str, str]] = set()

    for ranked in list(packet.get("risk_ranked_challenges", []))[:5]:
        finding_class = str(ranked.get("FINDING_CLASS", "EVIDENCE_SUFFICIENCY"))
        challenge = str(ranked.get("SUMMARY", "Bounded adversarial challenge required."))
        key = (finding_class, challenge)
        if key in used_keys:
            continue
        used_keys.add(key)
        findings.append(
            {
                "FINDING_ID": f"F{len(findings) + 1:02d}",
                "FINDING_CLASS": finding_class,
                "RISK_LEVEL": str(ranked.get("RISK_LEVEL", risk_for_class(finding_class))),
                "SURFACE": default_surface(packet, finding_class),
                "CHALLENGE": challenge,
                "GAP": "The current target still leaves this point under-proven, overstated, or contradictory.",
                "FALSIFICATION": (
                    list(packet.get("minimum_falsification_tests", []))[0]
                    if packet.get("minimum_falsification_tests")
                    else "Rerun the bounded target after tightening evidence bindings or lowering the claim."
                ),
            }
        )

    combined = [("ERROR", item) for item in packet.get("validator_errors", [])]
    combined.extend(("WARN", item) for item in packet.get("validator_warnings", []))
    for level, message in combined:
        if len(findings) >= 5:
            break
        finding_class = classify_warning_or_error(str(message))
        key = (finding_class, str(message))
        if key in used_keys:
            continue
        used_keys.add(key)
        findings.append(
            {
                "FINDING_ID": f"F{len(findings) + 1:02d}",
                "FINDING_CLASS": finding_class,
                "RISK_LEVEL": "HIGH" if level == "ERROR" else risk_for_class(finding_class),
                "SURFACE": default_surface(packet, finding_class),
                "CHALLENGE": str(message),
                "GAP": "The target still carries this unresolved structural or evidential weakness.",
                "FALSIFICATION": (
                    list(packet.get("minimum_falsification_tests", []))[0]
                    if packet.get("minimum_falsification_tests")
                    else "Provide one narrower rerun or revised evidence surface that answers this challenge directly."
                ),
            }
        )
    return findings


def meaningful_items(values: list[object] | None) -> list[str]:
    items: list[str] = []
    for value in values or []:
        text = str(value).strip()
        if not text or text.upper() == "NONE":
            continue
        items.append(text)
    return items


def warning_indicates_blocking_overclaim(message: str) -> bool:
    upper = str(message).upper()
    blocking_fragments = (
        "HIGH-CONFIDENCE LANGUAGE APPEARS",
        "CONFIRMED DIAGNOSTIC RESULT",
        "ROOT_CAUSE_FIXED SHOULD BE USED CAUTIOUSLY",
        "POST_FIX_STATUS = NOT_RETESTED",
        "CLAIM-TO-EVIDENCE",
    )
    return any(fragment in upper for fragment in blocking_fragments)


def has_any_critique_signal(packet: dict[str, object]) -> bool:
    if packet.get("validator_errors") or packet.get("validator_warnings"):
        return True
    if meaningful_items(packet.get("cross_surface_contradictions")):
        return True
    if meaningful_items(packet.get("live_uncertainties")):
        return True
    if meaningful_items(packet.get("alternative_hypotheses")):
        return True
    return False


def derive_verdict(packet: dict[str, object], findings: list[dict[str, str]]) -> tuple[str, str]:
    validator_errors = meaningful_items(packet.get("validator_errors"))
    validator_warnings = meaningful_items(packet.get("validator_warnings"))
    contradictions = meaningful_items(packet.get("cross_surface_contradictions"))
    live_uncertainties = meaningful_items(packet.get("live_uncertainties"))
    alternative_hypotheses = meaningful_items(packet.get("alternative_hypotheses"))
    blocking_warning_messages = [item for item in validator_warnings if warning_indicates_blocking_overclaim(item)]

    if validator_errors or contradictions or blocking_warning_messages:
        return (
            "REWORK_REQUIRED",
            "One or more blocker-qualified critique signals remain open on the inspected target surface, so ordinary handoff must return to the original owner role or follow one explicit escalation/override route.",
        )
    if findings or validator_warnings or live_uncertainties or alternative_hypotheses:
        return (
            "NON_BLOCKING_RISK",
            "One or more bounded critique pressure points remain live, but they currently qualify as explicit carry-forward risk rather than blocker-qualified rework.",
        )
    return (
        "NO_MATERIAL_OBJECTION",
        "No material challenge was established within the bounded target artifact and direct evidence surfaces inspected by this critique pass.",
    )


def build_payload(
    *,
    target_path: Path,
    artifact_type: str,
    owner_role: str,
    target_sections: dict[str, list[str]],
    packet: dict[str, object],
    packet_reference: str | None = None,
) -> dict[str, object]:
    round_reference = infer_round_reference(target_path, target_sections)
    manifest_reference = validator.find_repo_root(target_path) / "Governance" / "GOVERNANCE_MANIFEST.md"
    target_fingerprint = validator.artifact_fingerprint(target_path)
    critique_signal = has_any_critique_signal(packet)
    findings = select_findings(packet) if critique_signal else []
    top_risk = findings[0]["RISK_LEVEL"] if findings else "NONE"
    verdict, rationale = derive_verdict(packet, findings)
    decisive_claims = list(packet.get("decisive_claims", [])) or list(packet.get("decisive_claim_candidates", []))
    if not decisive_claims:
        decisive_claims = [
            "CLAIM_ID: TARGET_HANDOFF_OR_COMPLETION | the target artifact claims ordinary handoff, completion, or release readiness",
        ]

    if findings:
        finding_lines: list[str] = []
        for finding in findings:
            finding_lines.extend(
                [
                    f"FINDING_ID: {finding['FINDING_ID']}",
                    f"FINDING_CLASS: {finding['FINDING_CLASS']}",
                    f"RISK_LEVEL: {finding['RISK_LEVEL']}",
                    f"EXACT_SURFACE: {finding['SURFACE']}",
                    f"CHALLENGE: {finding['CHALLENGE']}",
                    f"UNPROVEN_OR_OVERSTATED: {finding['GAP']}",
                    f"MINIMUM_FALSIFICATION_TEST: {finding['FALSIFICATION']}",
                ]
            )
    else:
        finding_lines = ["NONE"]

    inspected_surfaces = [
        f"SURFACE_ID: TARGET_ARTIFACT | {target_path}",
        f"SURFACE_ID: CRITIQUE_PACKET | {packet_reference or 'INLINE_CRITIQUE_PACKET'}",
        f"SURFACE_ID: OWNING_SCHEMA | {packet.get('owning_schema', 'UNKNOWN')}",
        f"SURFACE_ID: OWNING_CONSTRAINT | {packet.get('owning_constraint', 'UNKNOWN')}",
    ]

    bindings = [
        "CLAIM_ID: CRITIQUE_VERDICT_IS_SUPPORTED | SURFACE_ID: TARGET_ARTIFACT | PROVES: the target's decisive claims and current close-out posture were inspected | NOT_YET_PROVEN: full-repo behavior outside the bounded target surface",
        "CLAIM_ID: CRITIQUE_VERDICT_IS_SUPPORTED | SURFACE_ID: CRITIQUE_PACKET | PROVES: validator findings, extracted claims, risk ranking, and bounded attack lenses were available to the critique pass | NOT_YET_PROVEN: broader evidence beyond direct target inputs",
    ]

    alternative_hypotheses = meaningful_items(packet.get("alternative_hypotheses"))
    cross_surface_contradictions = meaningful_items(packet.get("cross_surface_contradictions"))
    minimum_falsification_tests = meaningful_items(packet.get("minimum_falsification_tests"))
    risk_ranking = []
    for ranked in list(packet.get("risk_ranked_challenges", []))[:5]:
        risk_ranking.append(
            f"RANK {ranked['RANK']} | {ranked['RISK_LEVEL']} | {ranked['FINDING_CLASS']} | {ranked['SUMMARY']}"
        )
    if not critique_signal:
        alternative_hypotheses = []
        cross_surface_contradictions = []
        minimum_falsification_tests = []
        risk_ranking = []
    elif not risk_ranking:
        risk_ranking = ["NONE"]

    if verdict == "NO_MATERIAL_OBJECTION":
        material_delta = [
            "NEW_FACT_ESTABLISHED | one bounded critique pass established that no material objection was proven within the inspected surface set"
        ]
        next_needed = ["NONE"]
        live_uncertainties = ["NONE"]
        alternative_hypotheses = ["NONE"]
        cross_surface_contradictions = ["NONE"]
        minimum_falsification_tests = ["NONE"]
        risk_ranking = ["NONE"]
        owner_return = [
            f"OWNER_ROLE: {owner_role}",
            "RETURN_TO_OWNER: false",
            "MINIMAL_CORRECTIVE_DIRECTION: NONE",
        ]
    elif verdict == "NON_BLOCKING_RISK":
        material_delta = [
            "NEW_FACT_ESTABLISHED | one bounded critique pass established one explicit carry-forward risk that does not currently justify blocker preservation"
        ]
        if not minimum_falsification_tests:
            minimum_falsification_tests = [finding["FALSIFICATION"] for finding in findings[:5] if finding.get("FALSIFICATION")]
        next_needed = ["NONE"] if not minimum_falsification_tests else [f"- {item}" for item in minimum_falsification_tests[:5]]
        live_uncertainties = [f"- {item}" for item in (alternative_hypotheses[:5] or ["One or more bounded critique pressure points remain live and must be carried forward explicitly."])]
        owner_return = [
            f"OWNER_ROLE: {owner_role}",
            "RETURN_TO_OWNER: false",
            "MINIMAL_CORRECTIVE_DIRECTION: carry the preserved risk forward explicitly; do not narrate it away as if the critique disappeared",
        ]
    else:
        material_delta = [
            "BLOCKER_CONFIRMED_WITH_EVIDENCE | the critique pass established at least one material blocker within the inspected target surface"
        ]
        if not minimum_falsification_tests:
            minimum_falsification_tests = [finding["FALSIFICATION"] for finding in findings[:5] if finding.get("FALSIFICATION")]
        next_needed = [f"- {item}" for item in minimum_falsification_tests[:5]]
        live_uncertainties = [f"- {item}" for item in (alternative_hypotheses[:5] or ["One or more bounded critique findings remain unresolved."])]
        owner_return = [
            f"OWNER_ROLE: {owner_role}",
            "RETURN_TO_OWNER: true",
            "MINIMAL_CORRECTIVE_DIRECTION: answer the highest-risk findings, resolve contradictions, and satisfy the minimum falsification test before ordinary flow resumes",
        ]

    return {
        "ROUND_REFERENCE": [
            f"GRN: {round_reference}",
            f"MANIFEST_REFERENCE: {manifest_reference}",
        ],
        "TARGET_REFERENCE": [
            f"CRITIQUE_ARTIFACT_ID: AUTO_CRITIQUE_{artifact_type}",
            f"TARGET_ARTIFACT_PATH: {target_path}",
            f"TARGET_ARTIFACT_FINGERPRINT: {target_fingerprint}",
            f"TARGET_OWNER_ROLE: {owner_role}",
            f"CRITIQUE_DATE: {datetime.now().strftime('%Y-%m-%d')}",
        ],
        "INPUT_SURFACE_INVENTORY": inspected_surfaces,
        "DECISIVE_CLAIMS_UNDER_CHALLENGE": decisive_claims,
        "FINDING_INDEX": finding_lines,
        "ALTERNATIVE_HYPOTHESES": alternative_hypotheses,
        "CROSS_SURFACE_CONTRADICTIONS": cross_surface_contradictions,
        "MINIMUM_FALSIFICATION_TESTS": minimum_falsification_tests,
        "RISK_RANKING": risk_ranking,
        "OWNER_RETURN_ROUTE": owner_return,
        "CRITIC_VERDICT": [verdict],
        "EVIDENCE_BINDING_BLOCK": (
            "This block binds the critique verdict to the bounded target artifact, critique packet, "
            "and owning rule surfaces actually inspected."
        ),
        "SURFACES_INSPECTED": inspected_surfaces,
        "DECISIVE_CLAIMS": decisive_claims,
        "CLAIM_TO_EVIDENCE_BINDINGS": bindings,
        "MATERIAL_DELTA": material_delta,
        "LIVE_UNCERTAINTIES": live_uncertainties,
        "NEXT_EVIDENCE_NEEDED": next_needed,
        "OUT_OF_SCOPE_OR_NOT_CHECKED": [
            "No repo-wide re-review was performed; this critique pass was bounded to the target artifact, its compiled critique packet, and the direct owning rule surfaces.",
        ],
        "CONCISE_RATIONALE": [
            f"{rationale} TOP_RISK: {top_risk}.",
        ],
    }


def write_outputs(
    *,
    payload: dict[str, object],
    output_path: Path,
    output_json_sidecar: bool = False,
) -> dict[str, str]:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(compiler.compile_markdown("CRITIQUE_REPORT", "CRITIQUE_REPORT", payload), encoding="utf-8")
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
    parser.add_argument("--owner-role")
    parser.add_argument("--packet-input")
    parser.add_argument("--output")
    parser.add_argument("--output-json-sidecar", action="store_true")
    args = parser.parse_args()

    target_path = Path(args.file).resolve()
    if not target_path.exists():
        raise SystemExit(f"Target artifact not found: {target_path}")

    artifact_type = args.artifact_type or critique_packet.infer_artifact_type(target_path)
    if not artifact_type:
        raise SystemExit(f"Could not infer artifact type for: {target_path.name}")
    owner_role = args.owner_role or infer_owner_role(artifact_type)

    target_text = target_path.read_text(encoding="utf-8")
    target_sections = validator.parse_sections(target_text)

    packet_input = Path(args.packet_input).resolve() if args.packet_input else None
    if packet_input and packet_input.exists():
        packet = json.loads(packet_input.read_text(encoding="utf-8"))
    else:
        packet = critique_packet.build_packet(target_path, artifact_type)

    payload = build_payload(
        target_path=target_path,
        artifact_type=artifact_type,
        owner_role=owner_role,
        target_sections=target_sections,
        packet=packet,
        packet_reference=str(packet_input) if packet_input else "INLINE_CRITIQUE_PACKET",
    )

    round_reference = infer_round_reference(target_path, target_sections)
    output_path = Path(args.output).resolve() if args.output else default_output_path(target_path, owner_role, round_reference)
    output_refs = write_outputs(payload=payload, output_path=output_path, output_json_sidecar=args.output_json_sidecar)
    print(
        json.dumps(
            {
                "status": "OK",
                "artifact_type": artifact_type,
                "owner_role": owner_role,
                "output": output_refs["markdown_output"],
                "json_sidecar": output_refs["json_sidecar"],
                "verdict": payload["CRITIC_VERDICT"][0],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

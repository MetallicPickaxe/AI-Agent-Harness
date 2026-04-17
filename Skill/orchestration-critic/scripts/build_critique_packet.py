from __future__ import annotations

import argparse
import importlib.util
import json
import re
from pathlib import Path
import sys


LIST_PREFIX_RE = re.compile(r"^\s*(?:- |\* |\d+\.\s+)")
CLAIM_CUE_RE = re.compile(
    r"\b("
    r"verified|confirmed|resolved|issue is fixed|fixed|"
    r"ready(?: for [A-Za-z0-9_ -]+)?|approval(?:-|\s)?ready|handoff(?:-|\s)?ready|"
    r"root cause(?: found| confirmed)?|complete(?:d)?|blocked|viable|safe"
    r")\b",
    re.IGNORECASE,
)
STATUS_CUE_RE = re.compile(
    r"\b("
    r"READY_FOR_[A-Z_]+|READY_WITH_[A-Z_]+|BLOCKED_[A-Z_]+|"
    r"NO_MATERIAL_OBJECTION|REWORK_REQUIRED|ESCALATE|"
    r"COMPLETE|INCOMPLETE|BLOCKED"
    r")\b"
)


def load_validator_module() -> object:
    here = Path(__file__).resolve()
    validator_dir = here.parents[2] / "orchestration-artifact-validator" / "scripts"
    validator_path = validator_dir / "validate_orchestration_artifact.py"
    validator_dir_str = str(validator_dir)
    if validator_dir_str not in sys.path:
        sys.path.insert(0, validator_dir_str)
    spec = importlib.util.spec_from_file_location("orchestration_validator", validator_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load validator module from {validator_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


validator = load_validator_module()


def clean_item(line: str) -> str:
    return LIST_PREFIX_RE.sub("", line.strip()).strip()


def flatten_section_items(sections: dict[str, list[str]], key: str) -> list[str]:
    items: list[str] = []
    for block in sections.get(key, []):
        for raw_line in block.splitlines():
            cleaned = clean_item(raw_line)
            if cleaned:
                items.append(cleaned)
    return items


def owning_schema_for(artifact_type: str) -> str:
    mapping = {
        "COMPATIBILITY_CHECK": "Schema-Compatibility Check.md",
        "TASK_SPLIT_STRATEGY": "Schema-Task Split Strategy.md",
        "TASK_TREE": "Schema-Task Tree.md",
        "L1_WORK_SUMMARY": "Schema-Atomic Work Summary.md",
        "L2_WORK_SUMMARY": "Schema-Atomic Work Summary.md",
        "RECON_SCOPE": "Schema-Recon Scope.md",
        "RECON_ARTIFACT": "Spec-System Recon.md",
        "DIAGNOSTIC_REPORT": "Schema-Diagnostic Report.md",
        "TEST_EVIDENCE_REPORT": "Schema-Test Evidence Report.md",
        "DIFF_INTERPRETATION": "Schema-Diff Interpretation.md",
        "L3_EXECUTION_SUMMARY": "Schema-L3 Execution Summary.md",
        "L1_INTEGRATION_REVIEW": "Schema-L1 Integration Review.md",
        "L1_REWORK_BRIEF": "Schema-L1 Rework Brief.md",
    }
    return mapping.get(artifact_type, "UNKNOWN")


def owning_constraint_for(artifact_type: str) -> str:
    mapping = {
        "COMPATIBILITY_CHECK": "Constraint-L2.md",
        "TASK_SPLIT_STRATEGY": "Constraint-L2.md",
        "TASK_TREE": "Constraint-L2.md",
        "L1_WORK_SUMMARY": "Constraint-L1.md",
        "L2_WORK_SUMMARY": "Constraint-L2.md",
        "RECON_SCOPE": "Constraint-L3.md",
        "RECON_ARTIFACT": "Constraint-L3.md",
        "DIAGNOSTIC_REPORT": "Constraint-L3.md",
        "TEST_EVIDENCE_REPORT": "Constraint-L3.md",
        "DIFF_INTERPRETATION": "Constraint-L3.md",
        "L3_EXECUTION_SUMMARY": "Constraint-L3.md",
        "L1_INTEGRATION_REVIEW": "Constraint-L1.md",
        "L1_REWORK_BRIEF": "Constraint-L1.md",
    }
    return mapping.get(artifact_type, "UNKNOWN")


def infer_artifact_type(target: Path) -> str | None:
    inferred = validator.infer_artifact_type(target)
    if inferred:
        return inferred
    name = target.name.upper()
    contains_map = [
        ("COMPATIBILITY_CHECK", "COMPATIBILITY_CHECK"),
        ("TASK_SPLIT_STRATEGY", "TASK_SPLIT_STRATEGY"),
        ("TASK_TREE", "TASK_TREE"),
        ("L1_WORK_SUMMARY", "L1_WORK_SUMMARY"),
        ("L2_WORK_SUMMARY", "L2_WORK_SUMMARY"),
        ("INITIAL_RECON_REQUEST", "INITIAL_RECON_REQUEST"),
        ("RECON_SCOPE", "RECON_SCOPE"),
        ("DIAGNOSTIC_REPORT", "DIAGNOSTIC_REPORT"),
        ("TEST_EVIDENCE_REPORT", "TEST_EVIDENCE_REPORT"),
        ("DIFF_INTERPRETATION", "DIFF_INTERPRETATION"),
        ("L3_EXECUTION_SUMMARY", "L3_EXECUTION_SUMMARY"),
        ("L1_INTEGRATION_REVIEW", "L1_INTEGRATION_REVIEW"),
        ("L1_REWORK_BRIEF", "L1_REWORK_BRIEF"),
        ("GLOBAL_RECON", "RECON_ARTIFACT"),
        ("L3_RECON_UNIT", "RECON_ARTIFACT"),
        ("CRITIQUE_REPORT", "CRITIQUE_REPORT"),
        ("CRITIQUE_RESPONSE", "CRITIQUE_RESPONSE"),
        ("OVERRIDE_RECORD", "OVERRIDE_RECORD"),
        ("REPLAYABLE_VERIFICATION_PACK", "REPLAYABLE_VERIFICATION_PACK"),
    ]
    for token, artifact_type in contains_map:
        if token in name:
            return artifact_type
    return None


def choose_attack_lenses(artifact_type: str, validator_result: dict[str, object], text: str) -> list[str]:
    lenses: list[str] = []
    joined = " ".join(list(validator_result.get("errors", [])) + list(validator_result.get("warnings", [])))
    upper = joined.upper()
    if "CLAIM" in upper or "SURFACE" in upper:
        lenses.append("EVIDENCE_SUFFICIENCY")
    if "REPLAYABLE_VERIFICATION_PACK" in upper:
        lenses.append("REPLAYABILITY")
    if "MATERIAL_DELTA" in upper:
        lenses.append("MATERIAL_DELTA_REALITY")
    if "CONFIDENCE" in upper or validator.CONFIDENCE_RE.search(text):
        lenses.append("CONFIDENCE_OVERSHOOT")
    if artifact_type in {"DIFF_INTERPRETATION", "L1_INTEGRATION_REVIEW", "L1_REWORK_BRIEF"}:
        lenses.append("GOVERNANCE_CONFORMANCE")
    if artifact_type in {"L1_WORK_SUMMARY", "L2_WORK_SUMMARY"}:
        lenses.extend(["MATERIAL_DELTA_REALITY", "GOVERNANCE_CONFORMANCE"])
    if artifact_type in {"DIFF_INTERPRETATION", "TEST_EVIDENCE_REPORT"}:
        lenses.append("SCOPE_DISCIPLINE")
    if artifact_type in {"COMPATIBILITY_CHECK", "TASK_SPLIT_STRATEGY", "TASK_TREE"}:
        lenses.append("ALTERNATIVE_HYPOTHESES")
    if artifact_type in {"DIFF_INTERPRETATION", "L1_INTEGRATION_REVIEW"}:
        lenses.append("CONTRACT_OR_INVARIANT_RISK")
    ordered: list[str] = []
    for lens in lenses:
        if lens not in ordered:
            ordered.append(lens)
    if not ordered:
        ordered = ["EVIDENCE_SUFFICIENCY", "CONFIDENCE_OVERSHOOT", "GOVERNANCE_CONFORMANCE"]
    return ordered[:5]


def extract_confidence_lines(text: str) -> list[str]:
    hits: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped and validator.CONFIDENCE_RE.search(stripped):
            hits.append(stripped)
    return hits[:10]


def extract_decisive_claim_candidates(text: str, sections: dict[str, list[str]]) -> list[str]:
    claims: list[str] = []
    claims.extend(flatten_section_items(sections, "DECISIVE_CLAIMS"))
    for raw_line in text.splitlines():
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if CLAIM_CUE_RE.search(stripped) or STATUS_CUE_RE.search(stripped):
            claims.append(clean_item(stripped))
    ordered: list[str] = []
    for claim in claims:
        if claim and claim not in ordered:
            ordered.append(claim)
    return ordered[:10]


def build_alternative_hypotheses(
    artifact_type: str,
    sections: dict[str, list[str]],
    validator_result: dict[str, object],
    text: str,
) -> list[str]:
    hypotheses: list[str] = []
    errors = " ".join(validator_result.get("errors", []))
    warnings = " ".join(validator_result.get("warnings", []))
    if "SURFACES_INSPECTED" in errors or "CLAIM_TO_EVIDENCE_BINDINGS" in errors:
        hypotheses.append(
            "The current target may be directionally plausible but still under-bound to exact evidence surfaces, so certainty could be overstated."
        )
    if validator.CONFIDENCE_RE.search(text):
        hypotheses.append(
            "The current wording may have promoted one plausible explanation into a confirmed conclusion before competing explanations were fully eliminated."
        )
    if artifact_type in {"DIAGNOSTIC_REPORT", "DIFF_INTERPRETATION", "TEST_EVIDENCE_REPORT"}:
        hypotheses.append(
            "The current conclusion may be describing a symptom or nearest fix site rather than the actual underlying cause or full behavioral impact."
        )
    if artifact_type in {"COMPATIBILITY_CHECK", "TASK_SPLIT_STRATEGY", "TASK_TREE"}:
        hypotheses.append(
            "The current planning surface may hide one unresolved dependency or coupling point that would break the claimed split or compatibility story."
        )
    if first_section := " ".join(sections.get("LIVE_UNCERTAINTIES", [])):
        if first_section.strip().upper() not in {"", "NONE"}:
            hypotheses.append(
                "One or more live uncertainties remain open, so the current target may still require narrower wording or fresh evidence before ordinary handoff."
            )
    if "REPLAYABLE_VERIFICATION_PACK" in warnings:
        hypotheses.append(
            "The current target may rely on non-replayable confidence, so the apparent result could fail when rerun under the stated selector or command."
        )
    ordered: list[str] = []
    for item in hypotheses:
        if item not in ordered:
            ordered.append(item)
    return ordered[:5]


def build_cross_surface_contradictions(
    artifact_type: str,
    sections: dict[str, list[str]],
    validator_result: dict[str, object],
    confidence_lines: list[str],
) -> list[str]:
    contradictions: list[str] = []
    completion_status = validator.first_content(sections, "COMPLETION_STATUS").strip().upper()
    blockers = validator.first_content(sections, "OPEN_BLOCKERS_OR_UNRESOLVED_EXCEPTIONS").strip().upper()
    handoff_status = validator.first_content(sections, "HANDOFF_STATUS").strip().upper()
    blocking_items = validator.first_content(sections, "BLOCKING_ITEMS").strip().upper()
    live_uncertainties = validator.first_content(sections, "LIVE_UNCERTAINTIES").strip().upper()
    next_evidence = validator.first_content(sections, "NEXT_EVIDENCE_NEEDED").strip().upper()
    replay_pack = validator.first_content(sections, "REPLAYABLE_VERIFICATION_PACK").strip().upper()
    bindings = validator.first_content(sections, "CLAIM_TO_EVIDENCE_BINDINGS").strip()
    validator_failed = str(validator_result.get("status", "")).upper() == "FAIL"

    if completion_status == "COMPLETE" and blockers not in {"", "NONE"}:
        contradictions.append("COMPLETION_STATUS says COMPLETE while blocker inventory is still non-empty.")
    if handoff_status.startswith("READY") and blocking_items not in {"", "NONE"}:
        contradictions.append("HANDOFF_STATUS says READY while BLOCKING_ITEMS is still populated.")
    if live_uncertainties == "NONE" and next_evidence not in {"", "NONE"}:
        contradictions.append("LIVE_UNCERTAINTIES is NONE while NEXT_EVIDENCE_NEEDED still asks for more evidence.")
    if confidence_lines and replay_pack in {"", "NONE"} and artifact_type in {"DIAGNOSTIC_REPORT", "TEST_EVIDENCE_REPORT"}:
        contradictions.append("High-confidence outcome language appears without a replayable verification pack on a replay-sensitive artifact.")
    if confidence_lines and not bindings:
        contradictions.append("High-confidence outcome language appears while claim-to-evidence bindings are empty.")
    if validator_failed and confidence_lines:
        contradictions.append("The validator still fails while the target text speaks with high confidence.")
    ordered: list[str] = []
    for item in contradictions:
        if item not in ordered:
            ordered.append(item)
    return ordered[:5]


def build_minimum_falsification_tests(
    artifact_type: str,
    validator_result: dict[str, object],
    contradictions: list[str],
    confidence_lines: list[str],
) -> list[str]:
    suggestions: list[str] = []
    joined = " ".join(validator_result.get("errors", []) + validator_result.get("warnings", [])).upper()
    if "REPLAYABLE_VERIFICATION_PACK" in joined or artifact_type in {"DIAGNOSTIC_REPORT", "TEST_EVIDENCE_REPORT"}:
        suggestions.append(
            "Add or rerun one replayable verification pack over the exact target selector and compare expected versus actual observation."
        )
    if "SURFACES_INSPECTED" in joined or "CLAIM_TO_EVIDENCE_BINDINGS" in joined:
        suggestions.append(
            "Enumerate exact SURFACE_ID and CLAIM_ID bindings, then rerun close-out to see whether the same conclusion still holds."
        )
    if contradictions:
        suggestions.append(
            "Resolve the contradictory status fields first, then rerun the shared close-out gate over the revised target."
        )
    if confidence_lines:
        suggestions.append(
            "Downgrade or re-prove the strongest confidence claim and check whether the target can still justify ordinary handoff."
        )
    if "MATERIAL_DELTA" in joined:
        suggestions.append(
            "Show one concrete material delta tied to a changed surface, or leave the artifact open instead of certifying completion."
        )
    ordered: list[str] = []
    for item in suggestions:
        if item not in ordered:
            ordered.append(item)
    return ordered[:5]


def build_risk_ranked_challenges(
    suggested_attack_lenses: list[str],
    validator_result: dict[str, object],
    confidence_lines: list[str],
    contradictions: list[str],
    alternatives: list[str],
) -> list[dict[str, str]]:
    entries: list[tuple[int, str, str, str]] = []
    validator_failed = str(validator_result.get("status", "")).upper() == "FAIL"
    for lens in suggested_attack_lenses:
        score = 40
        summary = "Bounded adversarial challenge required."
        if lens == "EVIDENCE_SUFFICIENCY":
            score = 95 if validator_failed else 70
            summary = "The target may be asserting more than the cited surfaces can currently prove."
        elif lens == "CONFIDENCE_OVERSHOOT":
            score = 90 if confidence_lines else 55
            summary = "The target may be speaking more confidently than the current evidence warrants."
        elif lens == "REPLAYABILITY":
            score = 85
            summary = "The target may rely on a result that cannot yet be replayed on demand."
        elif lens == "MATERIAL_DELTA_REALITY":
            score = 82
            summary = "The target may be closing a step without a real new fact or code/test delta."
        elif lens == "SCOPE_DISCIPLINE":
            score = 75
            summary = "The target may be widening its conclusion beyond the actually inspected slice."
        elif lens == "ALTERNATIVE_HYPOTHESES":
            score = 72 if alternatives else 50
            summary = alternatives[0] if alternatives else "A competing explanation may still fit the observed surfaces."
        elif lens == "CONTRACT_OR_INVARIANT_RISK":
            score = 78
            summary = "The target may be underestimating contract or invariant break risk."
        elif lens == "GOVERNANCE_CONFORMANCE":
            score = 80 if contradictions else 60
            summary = contradictions[0] if contradictions else "The target may be structurally compliant while still semantically hollow."
        risk_level = "CRITICAL" if score >= 90 else "HIGH" if score >= 75 else "MEDIUM"
        entries.append((score, lens, risk_level, summary))
    entries.sort(key=lambda item: item[0], reverse=True)
    ranked: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for index, (_, lens, risk_level, summary) in enumerate(entries, start=1):
        key = (lens, summary)
        if key in seen:
            continue
        seen.add(key)
        ranked.append(
            {
                "RANK": str(index),
                "FINDING_CLASS": lens,
                "RISK_LEVEL": risk_level,
                "SUMMARY": summary,
            }
        )
    return ranked[:5]


def build_response_rechallenge_hints(
    risk_ranked_challenges: list[dict[str, str]],
    contradictions: list[str],
) -> list[str]:
    hints = [
        "If the owner rebuts a critique, the response must cite exact FINDING_ID values and exact revised or counter-evidence surfaces.",
        "If the owner requests escalation, the response must say why silent owner-side correction is not sufficient.",
    ]
    if contradictions:
        hints.append("Do not accept a response that leaves contradictory status fields unresolved.")
    if risk_ranked_challenges:
        top = risk_ranked_challenges[0]
        hints.append(
            f"Treat the top-ranked challenge ({top['FINDING_CLASS']} / {top['RISK_LEVEL']}) as the first response checkpoint."
        )
    return hints[:4]


def build_packet(target: Path, artifact_type: str) -> dict[str, object]:
    text = target.read_text(encoding="utf-8")
    sections = validator.parse_sections(text)
    validator_result = validator.validate(target, artifact_type)
    confidence_lines = extract_confidence_lines(text)
    decisive_claim_candidates = extract_decisive_claim_candidates(text, sections)
    alternative_hypotheses = build_alternative_hypotheses(artifact_type, sections, validator_result, text)
    cross_surface_contradictions = build_cross_surface_contradictions(
        artifact_type,
        sections,
        validator_result,
        confidence_lines,
    )
    suggested_attack_lenses = choose_attack_lenses(artifact_type, validator_result, text)
    risk_ranked_challenges = build_risk_ranked_challenges(
        suggested_attack_lenses,
        validator_result,
        confidence_lines,
        cross_surface_contradictions,
        alternative_hypotheses,
    )
    minimum_falsification_tests = build_minimum_falsification_tests(
        artifact_type,
        validator_result,
        cross_surface_contradictions,
        confidence_lines,
    )

    return {
        "target_reference": str(target),
        "artifact_type": artifact_type,
        "owning_schema": owning_schema_for(artifact_type),
        "owning_constraint": owning_constraint_for(artifact_type),
        "section_inventory": sorted(sections.keys()),
        "surface_inventory": flatten_section_items(sections, "SURFACES_INSPECTED"),
        "decisive_claims": flatten_section_items(sections, "DECISIVE_CLAIMS"),
        "claim_to_evidence_bindings": flatten_section_items(sections, "CLAIM_TO_EVIDENCE_BINDINGS"),
        "material_delta": flatten_section_items(sections, "MATERIAL_DELTA"),
        "live_uncertainties": flatten_section_items(sections, "LIVE_UNCERTAINTIES"),
        "replayable_verification_pack": flatten_section_items(sections, "REPLAYABLE_VERIFICATION_PACK"),
        "confidence_lines": confidence_lines,
        "decisive_claim_candidates": decisive_claim_candidates,
        "alternative_hypotheses": alternative_hypotheses,
        "cross_surface_contradictions": cross_surface_contradictions,
        "minimum_falsification_tests": minimum_falsification_tests,
        "risk_ranked_challenges": risk_ranked_challenges,
        "response_rechallenge_hints": build_response_rechallenge_hints(
            risk_ranked_challenges,
            cross_surface_contradictions,
        ),
        "validator_status": validator_result["status"],
        "validator_errors": validator_result["errors"],
        "validator_warnings": validator_result["warnings"],
        "suggested_attack_lenses": suggested_attack_lenses,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True, help="Target artifact path")
    parser.add_argument("--artifact-type", help="Explicit artifact type override")
    parser.add_argument("--output", help="Optional JSON output path")
    args = parser.parse_args()

    target = Path(args.file).resolve()
    if not target.exists():
        raise SystemExit(f"Target artifact not found: {target}")
    artifact_type = args.artifact_type or infer_artifact_type(target)
    if not artifact_type:
        raise SystemExit(f"Could not infer artifact type for: {target.name}")

    packet = build_packet(target, artifact_type)
    rendered = json.dumps(packet, indent=2, ensure_ascii=True)
    if args.output:
        output_path = Path(args.output).resolve()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

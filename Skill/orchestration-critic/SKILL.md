---
name: orchestration-critic
description: Perform one bounded adversarial critique pass over a target L1, L2, or L3 artifact before ordinary handoff or approval. Use when a governed artifact may be structurally complete but still overconfident, under-evidenced, weakly replayable, materially delta-free, or otherwise vulnerable to false completion.
---

# Orchestration Critic

Use this skill as a bounded adversarial overlay over one target artifact.

This skill is not a main orchestration layer and not an approval authority.
It reads the target artifact, its direct evidence, and the owning rule surface, then issues one `CRITIQUE_REPORT`.

## Stability Backend

Before the bounded critique pass, compile one deterministic critique packet from the target artifact:

- `python Skill/orchestration-critic/scripts/build_critique_packet.py --file <ABSOLUTE_PATH>`
- `python Skill/orchestration-critic/scripts/generate_critique_report.py --file <ABSOLUTE_PATH>` when one bounded baseline `CRITIQUE_REPORT` should be generated directly from the compiled packet rather than drafted manually
- `python Skill/orchestration-critic/scripts/evaluate_critique_response.py --critique-report <ABSOLUTE_PATH> --critique-response <ABSOLUTE_PATH>` when one owner response needs mechanical re-challenge rather than tone-based acceptance

Use that compiled packet as the default starting surface for critique.
Freeform re-reading of the target artifact is allowed only to clarify one exact challenge point; it is not the default entry shape.

## Canonical Rule Source

Treat the repository-local `Orchestration/` directory as the only reusable rule source.

Start with:

- `Version-Manifest.md`
- `0. Pipeline-AI Agentic Coding.md`
- `Guidance-Orchestration Critique.md`
- `Schema-Critique Report.md`
- the target artifact's owning schema
- the target artifact owner's role constraint

## Supported Target Families

- `COMPATIBILITY_CHECK`
- `TASK_SPLIT_STRATEGY`
- `TASK_TREE`
- `L1_WORK_SUMMARY`
- `L2_WORK_SUMMARY`
- `RECON_SCOPE`
- scoped recon artifacts and `GLOBAL_RECON`
- `DIAGNOSTIC_REPORT`
- `TEST_EVIDENCE_REPORT`
- `DIFF_INTERPRETATION`
- `L3_EXECUTION_SUMMARY`
- `L1_INTEGRATION_REVIEW`
- `L1_REWORK_BRIEF`
- other explicitly operator-designated high-risk governed artifacts

## Workflow

1. Build one critique packet from the target artifact.
2. Read the target artifact and only the direct evidence needed to challenge its decisive claims.
3. Extract the decisive claims that drive readiness, completion, blocker status, or approval.
4. Select the weakest 1 to 5 challenge points.
5. Attack those points through the critic lenses:
   - evidence sufficiency
   - alternative hypotheses
   - confidence overshoot
   - material delta reality
   - scope discipline
   - replayability
   - contract or invariant risk
   - governance conformance
6. Emit one bounded `CRITIQUE_REPORT` with decisive claims, alternative hypotheses, contradictions, minimum falsification tests, and risk ranking when those are materially available from the bounded surface.
7. If the verdict blocks ordinary continuation, expect the original owner to answer through one formal `CRITIQUE_RESPONSE`; any bypass remains separate and explicit through one `OVERRIDE_RECORD`.
8. Where a `CRITIQUE_RESPONSE` already exists, re-challenge that response mechanically rather than accepting rhetorical reassurance on tone alone.

## Verdict Semantics

- `NO_MATERIAL_OBJECTION`: no material challenge established within the inspected surface set
- `REWORK_REQUIRED`: return to the original owner role for correction or rebuttal
- `ESCALATE`: stop ordinary flow and popup the operator or higher reviewer

## Guardrails

- Do not review the entire repo by default.
- Do not skip the compiled critique packet when the packet builder is available.
- Do not rewrite the target artifact inside the critique pass.
- Do not produce more than 5 findings.
- Do not convert a narrow challenge surface into fake broad certainty.
- Do not treat critique as approval.
- Do not treat owner rebuttal as automatic clearance; rebuttal still needs fresh critique or explicit override before ordinary flow resumes.

## Output Expectations

The output should conform to `Schema-Critique Report.md`.

The critique must identify:

- the target
- the exact surfaces actually read
- the decisive claims under challenge
- the material findings
- the owner return route
- the verdict

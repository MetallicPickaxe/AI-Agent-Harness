---
name: orchestration-artifact-validator
description: Mechanically validate governed orchestration artifacts for required sections, shared evidence-binding structure, material-delta presence, replayable verification references, and obvious anti-performative gaps before handoff or approval. Use when an artifact such as COMPATIBILITY_CHECK, TASK_SPLIT_STRATEGY, TASK_TREE, WORK_SUMMARY, DIAGNOSTIC_REPORT, TEST_EVIDENCE_REPORT, DIFF_INTERPRETATION, L3_EXECUTION_SUMMARY, replayable verification packs, recon outputs, handoff packets, or L1 review artifacts must pass a fast structural evidence gate.
---

# Orchestration Artifact Validator

Use this skill as the shared mechanical gate and close-out gate backend for governed orchestration artifacts.

This skill is not a governance role. It does not approve, reject, or reinterpret business intent. It checks whether an artifact meets the minimum structural and anti-performative evidence requirements frozen in the canonical orchestration documents.

## Canonical Rule Source

Treat the repository-local `Orchestration/` directory as the only reusable rule source.

Read only what is needed:

- `Version-Manifest.md`
- `Guidance-Anti-Performative Evidence.md`
- `Guidance-Anti-Performative Failure Patterns.md`
- `Schema-Evidence Binding Block.md`
- `Schema-Evidence Object Model.md`
- `Schema-Evidence Record.md`
- `Schema-Critique Response.md`
- `Schema-Handoff Packet.md`
- `Schema-Override Record.md`
- the active schema/spec for the artifact being checked

## Supported Artifact Families

- `COMPATIBILITY_CHECK`
- `TASK_SPLIT_STRATEGY`
- `TASK_TREE`
- `TASK_DEFINITION`
- `INITIAL_RECON_REQUEST`
- `RECON_SCOPE`
- `DIAGNOSTIC_REPORT`
- `TEST_EVIDENCE_REPORT`
- `DIFF_INTERPRETATION`
- `L3_EXECUTION_SUMMARY`
- `L1_INTEGRATION_REVIEW`
- `L1_REWORK_BRIEF`
- `L1_WORK_SUMMARY`
- `L2_WORK_SUMMARY`
- `REPLAYABLE_VERIFICATION_PACK`
- `CRITIQUE_REPORT`
- `CRITIQUE_RESPONSE`
- `OVERRIDE_RECORD`
- `HANDOFF_PACKET`
- scoped recon artifacts and `GLOBAL_RECON`

## Workflow

1. Determine the target artifact file.
2. Infer artifact type from filename when possible, or pass it explicitly.
3. Run the validator script:
   - `python Skill/orchestration-artifact-validator/scripts/validate_orchestration_artifact.py --file <ABSOLUTE_PATH>`
   - or `python Skill/orchestration-artifact-validator/scripts/validate_orchestration_artifact.py --file <ABSOLUTE_PATH> --artifact-type <TYPE>`
4. For ordinary handoff / approval on gate-required artifact families, prefer the unified close-out gate:
   - `python Skill/orchestration-artifact-validator/scripts/run_orchestration_closeout_gate.py --file <ABSOLUTE_PATH> --auto-discover-sidecars`
   - add:
     - `--critique-report <ABSOLUTE_PATH>` when the family is critic-required
     - `--critique-response <ABSOLUTE_PATH>` when owner-side critique response exists
     - `--override-record <ABSOLUTE_PATH>` when explicit override exists
   - `--auto-discover-sidecars` should be the default role-local path for ordinary handoff so the gate discovers adjacent `CRITIQUE_REPORT`, `CRITIQUE_RESPONSE`, and `OVERRIDE_RECORD` files automatically before falling back to explicit paths.
5. Optional support helpers:
   - capture one evidence record:
     - `python Skill/orchestration-artifact-validator/scripts/capture_evidence_record.py ...`
   - render one markdown evidence-binding block from a structured object:
     - `python Skill/orchestration-artifact-validator/scripts/render_evidence_binding_block.py --object <ABSOLUTE_PATH>`
   - compile one governed markdown artifact from structured JSON:
     - `python Skill/orchestration-artifact-validator/scripts/compile_governed_artifact.py --artifact-type <TYPE> --input-json <ABSOLUTE_PATH> --output <ABSOLUTE_PATH>`
   - build one governed handoff packet from a target artifact plus the current gate state:
     - `python Skill/orchestration-artifact-validator/scripts/build_handoff_packet.py --file <ABSOLUTE_PATH> --auto-discover-sidecars`
   - run one role-local one-key close-out wrapper through the shared backend:
     - `python Skill/orchestration-artifact-validator/scripts/run_role_closeout.py --role <L1|L2|L3> --file <ABSOLUTE_PATH>`
     - the role-local wrapper now compiles one critique packet in working memory by default, persists `CRITIQUE_REPORT` for critic-required families only when the verdict is blocking or explicit audit retention was requested, assesses one `CRITIQUE_RESPONSE` when present, runs the shared close-out gate, appends generated close-out surfaces to the default evidence ledger, persists `HANDOFF_PACKET` only when one real downstream package is needed, and runs one minimal post-write bundle scan over the persisted bundle
   - check current-round close-out completeness:
     - `python Skill/orchestration-artifact-validator/scripts/check_round_closeout_completeness.py`
6. Read the JSON result.
7. Treat:
   - `PASS` as structurally acceptable,
   - `WARN` as structurally acceptable but still needing human review attention,
   - `FAIL` as not legally handoff-ready under the current anti-performative rules unless the operator explicitly overrides.

The unified close-out gate adds:

- critic-required-family enforcement,
- critique-response awareness,
- override-record awareness,
- default evidence-ledger capture.
- handoff-packet generation support.

## What It Checks

- required artifact sections by artifact type
- presence of `EVIDENCE_BINDING_BLOCK`
- presence of all shared evidence sub-sections
- explicit `SURFACE_ID` / `CLAIM_ID` structure
- non-empty `MATERIAL_DELTA`
- confidence-inflated wording without strong enough structured bindings
- replayable verification-pack structure where applicable
- obvious mismatch between `LIVE_UNCERTAINTIES` and `NEXT_EVIDENCE_NEEDED`
- obvious vague breadth wording in `SURFACES_INSPECTED`
- obvious no-progress closure attempts
- missing or empty review-side validator fields where required
- direct structure checks for `CRITIQUE_REPORT`, `CRITIQUE_RESPONSE`, and `OVERRIDE_RECORD` when those artifacts are validated directly

## Default Evidence Ledger

Unless explicitly suppressed, validation-side and capture-side evidence records should append to:

- `Governance/EVIDENCE_RECORDS.jsonl`

The unified close-out gate also appends target / critique / response / override snapshots there by default.

## Guardrails

- Do not treat validator pass as a substitute for L1/L2/L3 judgment.
- Do not downgrade a validator failure to success by prose explanation alone.
- Do not invent missing headings locally just to satisfy the script; fix the artifact properly.
- Do not use this skill to rewrite governed artifacts automatically unless the active task explicitly includes that rewrite.

## Output Expectations

The script returns one JSON object with:

- `artifact_type`
- `status`
- `errors`
- `warnings`
- `checked_sections`

Use the result as a gate signal, not as a replacement for review reasoning.

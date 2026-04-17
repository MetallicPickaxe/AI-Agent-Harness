# L3_EXECUTION_SUMMARY_SCHEMA v1.4

## PURPOSE

Define the structured output format for `L3_EXECUTION_SUMMARY`.

This document governs the execution-scope close-out artifact produced after all covered Phase 7 packets already close.

It does NOT replace per-task `TEST_EVIDENCE_REPORT` or per-task `DIFF_INTERPRETATION`.

---

# INPUT

- current `GRN`
- covered execution scope ID or covered task range
- covered per-task `TEST_EVIDENCE_REPORT`
- covered per-task `DIFF_INTERPRETATION`
- relevant `CHANGE_BRIEF` reference

---

# OUTPUT STRUCTURE

## 1. ROUND_REFERENCE

Must include:

- `GRN`
- manifest reference

## 2. SUMMARY_SCOPE_REFERENCE

Include:

- summary artifact ID
- covered scope ID or covered task range
- summary date

## 3. COVERED_TASK_SET

List every covered task ID included in this summary.

## 4. COMPLETION_STATUS

State whether the covered task set is:

- `COMPLETE`
- `INCOMPLETE`
- `BLOCKED`

## 5. PER_TASK_ARTIFACT_INVENTORY

For each covered task, reference:

- `TEST_EVIDENCE_REPORT`
- `DIFF_INTERPRETATION`

## 6. CHANGED_FILE_INVENTORY

List changed files across the covered scope.

## 7. AGGREGATE_TEST_RESULT_ROLLUP

Summarize the covered test commands and results.

## 8. OPEN_BLOCKERS_OR_UNRESOLVED_EXCEPTIONS

State `NONE` or the exact blocker set.

## 9. VERIFICATION_PACK_INVENTORY

List any replayable verification packs referenced by the covered task set.

If none:

> NONE

## 10. FINAL_HANDOFF_MARKER

Allowed values:

- `READY_FOR_PHASE_8_REVIEW`
- `BLOCKED_PENDING_REWORK`
- `BLOCKED_PENDING_REPLAN`
- `BLOCKED_PENDING_RUNTIME_PRECONDITION`
- `BLOCKED_PENDING_GOVERNANCE_REENTRY`
- another explicit blocking reason already frozen upstream

## 11. EVIDENCE_BINDING_BLOCK

Must conform to `Schema-Evidence Binding Block.md`.

---

# RULES

1. Produce exactly one `L3_EXECUTION_SUMMARY` per covered execution scope or covered task range.
2. Deliver the summary as `L3_EXECUTION_SUMMARY_R####_<TASK_RANGE_OR_SCOPE_ID>_YYYY-MM-DD.md`.
3. The summary must inherit the current `GRN` from `GOVERNANCE_MANIFEST.md`.
4. `READY_FOR_PHASE_8_REVIEW` is invalid if the covered task set is incomplete, blockers remain open, required per-task artifacts are missing, or the evidence-binding block is missing/inadequate.
5. The summary must stay factual and must not add redesign recommendations or requirement-layer reinterpretation.

---

New clarification added in v1.2:

| Section | Source |
|---|---|
| Section ROUND_REFERENCE / Section RULES governance-round naming | Formalized that `L3_EXECUTION_SUMMARY` is a round-tracked dated evidence artifact and must carry the active Governance Round Number in filename and content |

---

New clarification added in v1.3:

| Section | Source |
|---|---|
| Section EVIDENCE_BINDING_BLOCK / Section RULES anti-performative scope close-out | Formalized that execution-scope close-out requires exact evidence binding for summary claims and may not rely on inventory prose alone |

---

New clarification added in v1.4:

| Section | Source |
|---|---|
| Section VERIFICATION_PACK_INVENTORY replayable verification traceability | Formalized that execution-scope close-out should expose the covered replayable verification pack set when such packs exist, so downstream review does not rely on prose-only testing claims |

---

# END OF DOCUMENT

# TEST_EVIDENCE_REPORT_SCHEMA v1.4

## PURPOSE

Define the structured output format for `TEST_EVIDENCE_REPORT`, the per-task Phase 7 verification artifact produced by L3.

This schema governs the test evidence artifact itself.

It does not replace the task packet or downstream review.

---

## REQUIRED STRUCTURE

### 1. `ROUND_REFERENCE`

Must include:

- `GRN`
- manifest reference

### 2. `TASK_REFERENCE`

Include:

- `TASK_ID`
- related execution packet or scope reference

### 3. `EXECUTION_CONTEXT`

State at minimum:

- test command
- execution date
- relevant environment or runner note when needed

### 4. `REPRODUCTION_STATUS`

State the concrete reproduction state across the fix-verification boundary.

Must include:

- `PRE_FIX_STATUS`
- `POST_FIX_STATUS`
- `REPRODUCTION_LIMITATION`

Allowed `PRE_FIX_STATUS` values:

- `REPRODUCED`
- `NOT_REPRODUCED`
- `UNKNOWN`
- `NOT_APPLICABLE`

Allowed `POST_FIX_STATUS` values:

- `NOT_REPRODUCED`
- `STILL_REPRODUCED`
- `NOT_RETESTED`
- `UNKNOWN`
- `NOT_APPLICABLE`

### 5. `TEST_SELECTION_PROOF`

State how the intended target was selected.

Include when applicable:

- selector mechanism
- matched-test count or equivalent proof
- exact named suite / corpus / fixture slice if frozen upstream

If targeted selection is not required:

> NONE

### 6. `RESULT_COUNTS`

Must include:

- passed count
- failed count
- duration

### 7. `FAILED_TEST_INVENTORY`

List failed test IDs or explicitly state:

> NONE

If failure volume is too large for the main body, reference a complete sidecar artifact rather than examples-only subsets.

### 8. `EQUIVALENCE_OR_SCOPE_MARKER`

State the equivalence marker when applicable, or:

> NONE

### 9. `OPEN_LIMITATIONS_OR_NONRUNS`

State any required-but-not-executed path, known limitation, or bounded non-run.

If none:

> NONE

### 10. `FIX_VERDICT_TIER`

State the strongest bounded conclusion the current evidence supports.

Allowed values:

- `ROOT_CAUSE_FIXED`
- `SYMPTOM_MITIGATED`
- `WORKAROUND_ONLY`
- `INCONCLUSIVE`

Add one concise explanation when the verdict is not self-evident from the command/result pair alone.

### 11. `EVIDENCE_BINDING_BLOCK`

Must conform to `Schema-Evidence Binding Block.md`.

### 12. `REPLAYABLE_VERIFICATION_PACK`

Reference one replayable verification pack when the test result depends on a bounded command, selector, fixture slice, or explicit rerunnable sample.

If not separately emitted:

> NONE

---

## RULES

1. Deliver the artifact as `TEST_EVIDENCE_REPORT_R####_<TASK_ID>_YYYY-MM-DD.md`.
2. The artifact must inherit the active `GRN` from `Governance/GOVERNANCE_MANIFEST.md`.
3. The reported command must be rerunnable as written.
4. A targeted command that matches zero tests is invalid evidence and must trigger escalation rather than selector substitution.
5. Enumeration of pass/fail counts alone is insufficient; the artifact must still bind its decisive claims to exact evidence.
6. When the verification is materially rerunnable, the report should reference one `REPLAYABLE_VERIFICATION_PACK` or explicitly state why no separate pack exists.
7. `ROOT_CAUSE_FIXED` should not be used when `POST_FIX_STATUS` is still reproduced, and should be used cautiously when `PRE_FIX_STATUS` was never reproduced directly in the bounded verification surface.
8. If the current evidence shows only narrowed symptoms, guarded survival, or bounded workaround behavior, use `SYMPTOM_MITIGATED` or `WORKAROUND_ONLY` instead of inflating the verdict to root-cause removal.
9. When the supported backend exists, prefer semi-compiled generation from structured test-result data rather than freehand markdown retelling.
10. Under the stronger-critic and deeper-automation baseline, the preferred ordinary close-out path is the role-local one-key wrapper so `TEST_EVIDENCE_REPORT` closes together with one auto-generated `CRITIQUE_REPORT`, shared gate execution, critique-response assessment when present, one governed `HANDOFF_PACKET`, and default evidence-ledger capture unless capture was explicitly disabled.

---

New clarification added in v1.4:

| Section | Source |
|---|---|
| Section REPRODUCTION_STATUS / Section FIX_VERDICT_TIER / Section RULES verdict throttling | Formalized that fix-verification artifacts must expose pre-fix and post-fix reproduction state and classify the current result as root-cause fixed, symptom-mitigated, workaround-only, or inconclusive rather than hiding the distinction in prose |
| Section RULES one-key wrapper close-out preference | Formalized that `TEST_EVIDENCE_REPORT` should prefer the role-local one-key wrapper so critique, gate, handoff packet, evidence capture, and bundle scan stay aligned |

---

# END OF DOCUMENT

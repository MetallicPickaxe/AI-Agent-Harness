# DIAGNOSTIC_REPORT_SCHEMA v1.4

## PURPOSE

Define the structured output format for `DIAGNOSTIC_REPORT`, the Phase 5.5 investigation artifact produced by L3 under L1-directed diagnostic scope.

This document governs the investigation artifact itself.

It does not authorize implementation changes.

---

## REQUIRED STRUCTURE

### 1. `ROUND_REFERENCE`

Must include:

- `GRN`
- manifest reference

### 2. `INVESTIGATION_SCOPE_REFERENCE`

Include:

- diagnostic artifact ID
- relevant `CHANGE_BRIEF` reference
- bounded diagnostic scope
- investigation date

### 3. `HYPOTHESIS_UNDER_TEST`

State the root-cause or fix-direction hypothesis being investigated.

### 4. `REPRODUCTION_STATUS`

State the bounded reproduction status inside the diagnostic scope.

Must include:

- `IN_SCOPE_REPRODUCTION_STATUS`
- `REPRODUCTION_LIMITATION`

Allowed `IN_SCOPE_REPRODUCTION_STATUS` values:

- `REPRODUCED_IN_SCOPE`
- `PARTIALLY_REPRODUCED_IN_SCOPE`
- `NOT_REPRODUCED_IN_SCOPE`
- `REPRODUCTION_NOT_POSSIBLE_IN_SCOPE`

### 5. `INVESTIGATION_METHOD`

State the exact investigation methods used.

Examples:

- entry-to-effect trace
- platform API semantic check
- callback/state initialization audit
- concrete-value data-flow simulation

### 6. `EVIDENCE_CHAIN`

List the traced evidence chain.

Include exact files, APIs, logs, or command outputs inspected.

### 7. `HYPOTHESIS_DISPOSITION`

Allowed values:

- `CONFIRMED`
- `REJECTED`
- `INCONCLUSIVE`

Provide concise explanation.

### 8. `ALTERNATIVE_HYPOTHESIS_DISPOSITION`

When the investigation leaves any meaningful competing explanation alive, preserve it explicitly.

Each item should include:

- `HYPOTHESIS_SUMMARY`
- `DISPOSITION`
- exact supporting evidence or scope note

Allowed `DISPOSITION` values:

- `REJECTED_WITH_EVIDENCE`
- `STILL_LIVE`
- `OUT_OF_SCOPE`

If no meaningful alternatives remain:

> NONE

### 9. `FIX_DIRECTION_VIABILITY`

Allowed values:

- `VIABLE`
- `PARTIALLY_VIABLE`
- `INFEASIBLE`

### 10. `RECOMMENDED_CORRECTION_OR_NEXT_SCOPE`

State:

- the recommended correction when the original direction is infeasible or partially viable, or
- the exact next evidence / scope needed when the result is inconclusive

### 11. `EVIDENCE_BINDING_BLOCK`

Must conform to `Schema-Evidence Binding Block.md`.

### 12. `REPLAYABLE_VERIFICATION_PACK`

Reference one replayable verification pack when the investigation result can be replayed through a bounded command, selector, input sample, or deterministic step sequence.

If no bounded replay path exists:

> NONE

---

## RULES

1. Deliver the artifact as `DIAGNOSTIC_REPORT_R####_<SCOPE_HINT>_YYYY-MM-DD.md`.
2. The artifact must inherit the active `GRN` from `Governance/GOVERNANCE_MANIFEST.md`.
3. This is an investigation artifact, not a fix artifact. Do not include code changes.
4. Evidence must be concrete and challengeable: exact paths, exact observations, and exact proof boundaries.
5. If the hypothesis cannot be confirmed or rejected within the diagnostic scope, report `INCONCLUSIVE` and state the exact next evidence needed.
6. If the investigation reaches `CONFIRMED` or `REJECTED` through a replayable path, the artifact should reference one `REPLAYABLE_VERIFICATION_PACK` rather than relying only on prose.
7. A diagnostic report must not silently collapse meaningful competing explanations; `ALTERNATIVE_HYPOTHESIS_DISPOSITION` should preserve whether each one was rejected, remains live, or is outside the bounded scope.
8. If `IN_SCOPE_REPRODUCTION_STATUS` is `NOT_REPRODUCED_IN_SCOPE` or `REPRODUCTION_NOT_POSSIBLE_IN_SCOPE`, the artifact must throttle certainty accordingly or explain exactly why confirmation still stands.
9. When the supported backend exists, prefer semi-compiled generation from structured investigation data rather than freehand markdown retelling.
10. Under the stronger-critic and deeper-automation baseline, the preferred ordinary close-out path is the role-local one-key wrapper so `DIAGNOSTIC_REPORT` closes together with one auto-generated `CRITIQUE_REPORT`, shared gate execution, critique-response assessment when present, one governed `HANDOFF_PACKET`, and default evidence-ledger capture unless capture was explicitly disabled.

---

New clarification added in v1.4:

| Section | Source |
|---|---|
| Section REPRODUCTION_STATUS / Section ALTERNATIVE_HYPOTHESIS_DISPOSITION / Section RULES certainty throttling | Formalized that diagnostic artifacts must expose whether the symptom was actually reproduced in scope and must preserve the fate of meaningful alternative hypotheses rather than polishing everything into one confirmed answer |
| Section RULES one-key wrapper close-out preference | Formalized that `DIAGNOSTIC_REPORT` should prefer the role-local one-key wrapper so critique, gate, handoff packet, evidence capture, and bundle scan stay aligned |

---

# END OF DOCUMENT

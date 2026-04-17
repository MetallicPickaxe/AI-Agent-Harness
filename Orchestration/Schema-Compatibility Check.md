# COMPATIBILITY_CHECK_SCHEMA v1.0

## PURPOSE

Define the authoritative structure for `COMPATIBILITY_CHECK`, the Phase 3 compatibility analysis artifact produced by L2.

This schema governs the artifact itself and the minimum evidence required for each compatibility conclusion.

It does not replace L1 review authority over the conclusion set.

---

## REQUIRED STRUCTURE

### 1. `ROUND_REFERENCE`

Must include:

- `GRN`
- manifest reference

### 2. `INPUT_BASELINE_REFERENCE`

Reference the exact upstream inputs used for compatibility analysis.

Include at minimum:

- relevant PRD or requirement slice
- relevant intent or requirement-refresh packet when applicable
- active `ARCH_STATE`

### 3. `COMPATIBILITY_SCOPE`

State:

- the bounded requested change surface being evaluated
- any explicit exclusions

### 4. `ITEMIZED_COMPATIBILITY_MATRIX`

For each requested item or bounded requested behavior, include:

- item identifier or short label
- affected architectural rule IDs, or explicit no-impact reasoning
- classification:
  - `EXTENSION`
  - `SOFT_CONFLICT`
  - `HARD_CONFLICT`
- ambiguity note when evidence is incomplete

### 5. `HARD_CONFLICT_AND_ADR_CANDIDATES`

List any item that may require ADR or hard-boundary review.

If none:

> NONE

### 6. `SOFT_CONFLICT_AND_EXTENSION_NOTES`

Summarize non-hard compatibility outcomes and any bounded follow-up note L1 should see.

If none:

> NONE

### 7. `L1_REVIEW_HANDOFF`

State the exact points L1 must adjudicate, including any under-evidenced ambiguity that L2 must not smooth over.

If no special adjudication is needed beyond the matrix:

> MATRIX_IS_SUFFICIENT_FOR_L1_REVIEW

### 8. `EVIDENCE_BINDING_BLOCK`

Must conform to `Schema-Evidence Binding Block.md`.

---

## RULES

1. Deliver the artifact as `COMPATIBILITY_CHECK_R####.md`.
2. The artifact must inherit the active `GRN` from `Governance/GOVERNANCE_MANIFEST.md`.
3. Every compatibility conclusion must cite impacted rule IDs or explicit no-impact reasoning.
4. If the evidence does not support a decisive classification, preserve the ambiguity explicitly instead of polishing it away.
5. Enumeration quality alone does not make the package sufficient; it must still add a material delta and exact evidence bindings.
6. L2 may classify items, but must not use this artifact to self-approve ADR entry or final compatibility sufficiency.

---

# END OF DOCUMENT


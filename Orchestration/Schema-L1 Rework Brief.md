# L1_REWORK_BRIEF_SCHEMA v1.8

## PURPOSE

Define the actionable downstream rework handoff emitted by L1 after review.

This document translates review findings into precise corrective work for a downstream role.

It does NOT replace the formal review output.

---

# INPUT

- one `L1_INTEGRATION_REVIEW`
- the referenced blocking finding set
- current `GRN`

---

# OUTPUT STRUCTURE

## 1. ROUND_REFERENCE

- `GRN`
- manifest reference

## 2. REWORK_ID

Unique identifier.

## 3. REVIEW_REFERENCE

Reference the source `L1_INTEGRATION_REVIEW`.

## 4. TARGET_ROLE_AND_SCOPE

State:

- target role (`L2` or `L3`)
- affected task IDs, task range, or reviewed execution scope

## 5. FINDING_REFERENCE

List the exact `FINDING_ID` values from the source review that this brief addresses.

## 6. REWORK_CLASS

Allowed values:

- `ARTIFACT_FORMAT_ONLY`
- `SUMMARY_FORMAT_ONLY`
- `CLAIM_BOUNDARY_ONLY`
- `EVIDENCE_SUFFICIENCY_ONLY`
- `EXECUTION_REOPEN_REQUIRED`
- `L2_REPLAN_REQUIRED`

## 7. REWORK_OBJECTIVE

State the dominant corrective objective.

## 8. REQUIRED_CORRECTIONS

List the concrete corrections that must occur.

## 9. TARGET_CLAIM_OR_SURFACE_REFERENCE

When `REWORK_CLASS = CLAIM_BOUNDARY_ONLY`, enumerate the exact `CLAIM_ID` and/or exact target surface references that may be corrected.

Otherwise:

> `NONE`

## 10. ALLOWED_ASSERTION_BOUNDARY

When `REWORK_CLASS = CLAIM_BOUNDARY_ONLY`, state the strongest allowed replacement boundary.

Otherwise:

> `NONE`

## 11. FORBIDDEN_OVERSTATEMENTS

When `REWORK_CLASS = CLAIM_BOUNDARY_ONLY`, list the exact overstatements, phrases, or claim shapes that must not reappear.

Otherwise:

> `NONE`

## 12. UNCHANGED_SURFACE_REQUIREMENT

When `REWORK_CLASS = CLAIM_BOUNDARY_ONLY`, state which non-target claims / surfaces must remain unchanged so the downstream role does not broaden the rewrite.

Otherwise:

> `NONE`

## 13. FORBIDDEN_INTERPRETATIONS

List what the downstream role must NOT do while correcting the issue.

## 14. REQUIRED_EVIDENCE_ON_RETURN

State what must be updated or produced before re-review.

## 15. RETURN_VALIDATOR_EXPECTATION

State whether validator pass is mandatory on return, or what explicit operator override condition applies.

## 16. RE-REVIEW_GATE

State what L1 must be able to verify on the return pass.

## 17. ROUTING_NOTE

State whether this brief returns to:

- L2 replanning
- L3 execution correction

## 18. EVIDENCE_BINDING_BLOCK

Must conform to `Schema-Evidence Binding Block.md`.

---

# RULES

1. Deliver the brief as `L1_REWORK_BRIEF_R####_<TARGET_ROLE>_<SCOPE_ID_OR_FINDING_GROUP>_YYYY-MM-DD.md`.
2. The brief must inherit the active `GRN` from `GOVERNANCE_MANIFEST.md`.
3. One rework brief must target one dominant corrective objective.
4. Every rework brief must cite exact `FINDING_ID` values from the source review.
5. Every rework brief must declare exactly one `REWORK_CLASS`.
6. Rendering corrective instructions only in a screen-facing report, popup, or chat response does not satisfy handoff; each required rework brief must be written as its own markdown artifact.
7. If downstream correction depends on refreshed environment governance, say so explicitly and reference the active `ENVIRONMENT` artifact.
8. A rework brief that demands stricter evidence on return but does not state the validator or evidence-binding expectation is nonconformant.
9. Under the current baseline, `L1_REWORK_BRIEF` is a shared-close-out-gate-required artifact before ordinary downstream handoff.
10. If that gate is blocking, the brief must be revised, answered through formal critique-response handling, or explicitly overridden; chat-only clarification is insufficient.
11. When the supported backend exists, prefer semi-compiled generation from structured rework findings rather than freehand markdown retelling.
12. When `REWORK_CLASS = CLAIM_BOUNDARY_ONLY`, the brief must freeze the correction at claim/surface granularity and must not be written as a broad rewrite request.

---

New clarification added in v1.3:

| Section | Source |
|---|---|
| Section ROUND_REFERENCE / Section RULES governance-round naming | Formalized that `L1_REWORK_BRIEF` is a round-tracked dated governance artifact and must keep the source review's Governance Round Number instead of inventing document-local semantic versions |

---

New clarification added in v1.4:

| Section | Source |
|---|---|
| Section RULES screen-report substitution ban | Formalized that actionable downstream rework handoff is satisfied only by writing the separate `L1_REWORK_BRIEF` markdown artifact rather than by chat-only instructions |

---

New clarification added in v1.5:

| Section | Source |
|---|---|
| Section RETURN_VALIDATOR_EXPECTATION / Section EVIDENCE_BINDING_BLOCK | Formalized that rework handoff must now freeze the exact validator/evidence bar for return rather than relying on inferred reviewer intent |

---

New clarification added in v1.6:

| Section | Source |
|---|---|
| Section RULES shared close-out gate coverage | Formalized that actionable downstream rework briefs now belong to the current shared close-out gate coverage set before ordinary downstream handoff |

---

New clarification added in v1.7:

| Section | Source |
|---|---|
| Section RULES semi-compiled generation preference | Formalized that `L1_REWORK_BRIEF` should prefer structured-input rendering when the supported backend exists, reducing drift in downstream corrective handoff wording |

---

New clarification added in v1.8:

| Section | Source |
|---|---|
| Section REWORK_CLASS / Section TARGET_CLAIM_OR_SURFACE_REFERENCE / Section ALLOWED_ASSERTION_BOUNDARY / Section FORBIDDEN_OVERSTATEMENTS / Section UNCHANGED_SURFACE_REQUIREMENT | Formalized a dedicated claim-boundary-only corrective carrier so narrow wording / claim-scope defects can be frozen into one surgical downstream request instead of repeating broad rework loops |

---

# END OF DOCUMENT

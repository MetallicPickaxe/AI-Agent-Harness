# L1_INTEGRATION_REVIEW_SCHEMA v1.7

## PURPOSE

Define the structured output format for L1 Phase 8 integration review.

This document governs the governance review artifact itself.

It does NOT replace a downstream rework handoff.

---

# INPUT

- current `GRN`
- `CHANGE_BRIEF`
- relevant PRD or requirement reference
- active `ARCH_STATE`
- `L3_EXECUTION_SUMMARY`
- covered `DIFF_INTERPRETATION`
- covered test evidence
- ADR reference if applicable
- active `ENVIRONMENT` artifact when project-level environment policy is relevant to the reviewed work

---

# OUTPUT STRUCTURE

## 1. ROUND_REFERENCE

- `GRN`
- manifest reference

## 2. REVIEW_SCOPE

Include:

- review artifact ID
- reviewed scope ID or reviewed task IDs
- review date

## 3. INPUT_EVIDENCE_INVENTORY

Reference every reviewed input artifact.

## 4. VALIDATOR_STATUS

Record the validator result for each validator-required upstream artifact, or state why validator was not required.

## 5. DECISION_OUTPUT

Exactly one:

- `APPROVED`
- `REWORK_REQUIRED`
- `REQUIRE_ADR`
- `REVIEW_BLOCKED_MISSING_INPUT`

## 6. FINDING_INDEX

List every blocking finding or governance flag as structured entries.

## 7. REVIEW_CHECKLIST_SUMMARY

Summarize each checklist dimension with:

- `PASS`
- `FAIL`
- `UNCLEAR`

## 8. MATERIAL_DELTA_INVENTORY

Inventory the material delta delivered by the reviewed scope.

If none:

> NONE

## 9. RAW_CONTEXT_READ_NOTE

State:

- `NOT_PERFORMED`, or
- reason for targeted raw read and what was read

## 10. RETROACTIVE_VIOLATION_FLAGS

Record any retroactive role-boundary violations.

## 11. CASCADE_SCOPE_DECLARATION

Declare downstream cascade scope if validity is affected.

## 12. FOLLOW_UP_ARTIFACTS

List any required follow-up artifacts.

## 13. UNRESOLVED_ALTERNATIVES

List remaining alternatives that the reviewed evidence does not yet eliminate.

If none:

> NONE

## 14. REQUEST_CORE_PRESERVATION_STATUS

State whether the reviewed package preserved both the original accepted request core and the effective workload burden of the covered request items.

Must include:

- `CORE_REQUEST_STATUS`
- `WORKLOAD_STATUS`
- concise justification
- exact `REQUEST_ITEM_ID` values when the effective workload burden of any preserved request item was reduced
- `FREEZE_REFERENCE` when any workload reduction was explicitly authorized upstream

Allowed `CORE_REQUEST_STATUS` values:

- `PRESERVED`
- `NARROWED`
- `SUBSTITUTED`
- `UNCLEAR`

Allowed `WORKLOAD_STATUS` values:

- `PRESERVED`
- `REDUCED_WITH_EXPLICIT_FREEZE`
- `REDUCED_WITHOUT_EXPLICIT_FREEZE`
- `UNCLEAR`

## 15. REQUEST_COVERAGE_CLOSURE_STATUS

State whether the reviewed package fully accounted for the original accepted request.

Allowed values:

- `FULLY_ACCOUNTED`
- `PARTIAL_WITH_FROZEN_CARRY_FORWARD`
- `INADEQUATE_ACCOUNTING`

Provide concise justification.

## 16. CLAIM_BINDING_ADEQUACY

State whether decisive reviewed claims are:

- `ADEQUATE`
- `PARTIAL`
- `INADEQUATE`

Provide concise justification.

## 17. APPROVAL_BASIS

State the exact evidence basis for the decision output.

## 18. EVIDENCE_BINDING_BLOCK

Must conform to `Schema-Evidence Binding Block.md`.

## 19. DECISION_RATIONALE

Concise explanation of why the decision output was issued.

---

# RULES

1. Deliver the review as `L1_INTEGRATION_REVIEW_R####_<SCOPE_ID_OR_TASK_RANGE>_YYYY-MM-DD.md`.
2. The review must inherit the active `GRN` from `GOVERNANCE_MANIFEST.md`.
3. The review must contain exactly one decision output.
4. Any blocking issue must appear in `FINDING_INDEX` with a stable `FINDING_ID`.
5. If concrete downstream corrective work is required, issue separate `L1_REWORK_BRIEF` artifacts and reference them from `FOLLOW_UP_ARTIFACTS`.
6. Rendering the review only as a screen-facing report, popup, or chat response does not satisfy delivery; the markdown artifact itself must be written to the governed path.
7. If follow-up rework artifacts are required, the review handoff is incomplete until those `L1_REWORK_BRIEF` artifacts are also written and referenced from `FOLLOW_UP_ARTIFACTS`.
8. If reviewed work materially depends on project-level environment governance, the review must record the relevant active `ENVIRONMENT` artifact in `INPUT_EVIDENCE_INVENTORY`.
9. If the decision is terminal for the round, `GOVERNANCE_MANIFEST.md` must be refreshed in the same change by an allowed role.
10. A review that approves validator-failing or evidence-binding-inadequate upstream artifacts without explicit operator override is nonconformant.
11. The governing test is not literal wording equality with the initial request; the governing test is whether the original request core remained preserved and whether the reviewed package fully accounted for the request or truthfully froze partial carry-forward obligations.
12. A later downstream contract becoming more concrete does not by itself prove request violation, but any reviewed package that silently narrows, substitutes, delays, dilutes, displaces, or workload-reduces the original request core must not be approved as if it were request-complete.

---

New clarification added in v1.3:

| Section | Source |
|---|---|
| Section ROUND_REFERENCE / Section RULES governance-round naming and terminal-state linkage | Formalized that `L1_INTEGRATION_REVIEW` is a round-tracked dated governance artifact and that its decision output is the normal source for final round-status updates in `GOVERNANCE_MANIFEST.md` |

---

New clarification added in v1.4:

| Section | Source |
|---|---|
| Section RULES screen-report substitution ban | Formalized that Phase 8 review delivery requires the actual `L1_INTEGRATION_REVIEW` markdown artifact, and that any required downstream rework briefs must also be written before the handoff is complete |

---

New clarification added in v1.5:

| Section | Source |
|---|---|
| Section VALIDATOR_STATUS / Section MATERIAL_DELTA_INVENTORY / Section CLAIM_BINDING_ADEQUACY / Section APPROVAL_BASIS / Section EVIDENCE_BINDING_BLOCK | Formalized review-side proof fields so L1 approval can no longer rest on polished prose or artifact presence alone |

---

New clarification added in v1.6:

| Section | Source |
|---|---|
| Section REQUEST_CORE_PRESERVATION_STATUS / Section REQUEST_COVERAGE_CLOSURE_STATUS / Section RULES request-core preservation and anti-fragmentation review gate | Formalized that Phase 8 review must now explicitly judge whether the original request core remained preserved and whether full request accounting or only frozen partial fulfillment was actually achieved |

---

New clarification added in v1.7:

| Section | Source |
|---|---|
| Section REQUEST_CORE_PRESERVATION_STATUS / Section RULES silent workload reduction hardening | Formalized that Phase 8 review must now explicitly judge whether preserved request items also kept their effective workload burden, and treat unauthorized workload reduction as a non-approvable violation |

---

# END OF DOCUMENT

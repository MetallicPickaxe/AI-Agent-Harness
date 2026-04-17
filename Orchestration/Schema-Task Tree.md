# TASK_TREE_SCHEMA v1.10

## PURPOSE

Define the authoritative top-level structure for `TASK_TREE`.

This schema governs:

- the `TASK_TREE` envelope,
- governance-round inheritance for planning outputs,
- approved execution-scope declaration,
- task-packet inventory structure,
- shared evidence structure for planning claims.

This schema does NOT replace the per-task packet schema.

---

# DOCUMENT STRUCTURE

## 1. ROUND_REFERENCE

Must include:

- `GRN`
- manifest reference

## 2. CHANGE_REFERENCE

Reference the active upstream package:

- `CHANGE_BRIEF`
- active `ARCH_STATE`
- active `COMPATIBILITY_CHECK`
- `TASK_SPLIT_STRATEGY`
- active `ENVIRONMENT` artifact when environment governance is in scope
- relevant PRD or requirement slice

## 3. REQUEST_CORE_REFERENCE

Reference the accepted request core inherited from upstream planning.

Include at minimum:

- the accepted request artifact or canonical intake surface
- one concise frozen statement of the original request core
- the exact request items or request-item groups that remain the dominant closure target for this tree

## 4. REQUEST_CORE_PRESERVATION_TEST

State whether this tree preserves the original request core.

Must include:

- `CORE_REQUEST_STATUS`
- `WORKLOAD_STATUS`
- concise justification
- exact `REQUEST_ITEM_ID` values when the effective workload burden of any preserved request item is reduced
- `FREEZE_REFERENCE` when any workload reduction is explicitly authorized upstream
- explicit note when downstream contract concretization exists but does not displace the original request core or silently reduce the effective workload burden

Allowed `CORE_REQUEST_STATUS` values:

- `PRESERVED`
- `UNCLEAR`
- `NOT_PRESERVED`

Allowed `WORKLOAD_STATUS` values:

- `PRESERVED`
- `REDUCED_WITH_EXPLICIT_FREEZE`
- `UNCLEAR`
- `REDUCED_WITHOUT_EXPLICIT_FREEZE`

## 5. REQUEST_COVERAGE_INDEX

Enumerate how each original request item is carried through packetization.

For each entry, include at minimum:

- `REQUEST_ITEM_ID`
- `TASK_ID` or `EXECUTION_SCOPE_ID`
- `COVERAGE_STATUS`

Allowed `COVERAGE_STATUS` values:

- `COVERED_IN_THIS_TREE`
- `DEFERRED_WITH_FROZEN_CARRY_FORWARD`
- `OUT_OF_ROUND_BY_FREEZE`
- `REOPEN_VIA_FRESH_ROUND`

## 6. TASK_PACKET_INDEX

List every task packet included in this `TASK_TREE`.

For each packet, include at minimum:

- `TASK_ID`
- short description
- packet class or tag
- mapped `REQUEST_ITEM_ID` values
- dependency note if any

## 7. PLANNING_REVIEW_GATE

Must include:

- `STATUS`
- `REVIEW_AUTHORITY`

Allowed `STATUS` values:

- `PENDING_L1_REVIEW`
- `APPROVED_FOR_PHASE_7`
- `RETURN_TO_L2_REPLAN`

Optional but recommended when review is complete:

- `DECISION_DATE`
- `RETURN_REASONS`
- `PHASE_7_RELEASE_NOTE`

## 8. APPROVED_EXECUTION_SCOPES

Optional.

Declare this section only when uninterrupted serial L3 execution across multiple already-approved implementation packets is intended.

If this section is absent, L3 defaults to single-packet execution entry.

For each approved execution scope, include:

- `SCOPE_ID`
- `COVERED_TASK_IDS`
- `EXECUTION_ORDER`
- `CONTINUATION_RULE`
- `VALID_STOP_CONDITIONS`
- `REQUIRED_SCOPE_CLOSE_OUT`
- `PHASE_8_HANDOFF_GATE`

`CONTINUATION_RULE` must explicitly state:

- the approved execution scope itself is the active L3 work commitment, not the first covered packet only
- after one covered packet closes, L3 must continue immediately to the next covered packet in declared order
- packet close-out is not a discretionary pause point
- fresh routing or approval is not required between already-approved adjacent packets in the same scope

`VALID_STOP_CONDITIONS` must enumerate only:

- scope completion
- escalation trigger
- dependency or execution-precondition block
- upstream invalidation
- operator interruption
- loss of continuous context

If execution halts before scope completion, the executor must report at minimum:

- the triggered valid stop condition
- the last closed covered task
- the interrupted current task if any
- the next unclosed covered task for resume

`REQUIRED_SCOPE_CLOSE_OUT` must state:

- `L3_EXECUTION_SUMMARY_REQUIRED`
- conformance to `Schema-L3 Execution Summary.md`

## 9. ROUND_COMPLETENESS_CONDITION

Declare whether this tree is intended to close the full accepted request or only one explicitly frozen subset.

Allowed values:

- `FULL_REQUEST_COVERAGE`
- `PARTIAL_REQUEST_SEGMENT`
- `SEGMENTED_EXECUTION_TRANCHE`

If the value is not `FULL_REQUEST_COVERAGE`, the section must also enumerate:

- exact uncovered `REQUEST_ITEM_ID` values
- `NEXT_ROUTE`
- `NEXT_OWNER`
- `CARRY_FORWARD_OBLIGATION`
- `NOT_FULLY_CLOSED_REASON`

## 10. UNMAPPED_REQUEST_ITEMS

State `NONE` only when every accepted request item is accounted for by `REQUEST_COVERAGE_INDEX` and the chosen round-completeness condition.

If any request item remains unmapped, enumerate at minimum:

- `REQUEST_ITEM_ID`
- exact reason it is still unmapped
- exact route required before Phase 7 should be treated as coverage-complete

## 11. EVIDENCE_BINDING_BLOCK

Must conform to `Schema-Evidence Binding Block.md`.

The block must justify:

- which exact surfaces drove the split and ordering decisions,
- why the declared packet boundaries are evidence-supported,
- what planning uncertainty still remains live.

## 12. TASK_PACKETS

Embed or reference the full task packets.

Each task packet must conform to `Schema-Task Definition.md`.

---

# RULES

1. Deliver the artifact as `TASK_TREE_R####.md`.
2. `TASK_TREE` must inherit the current `GRN` from the governing `CHANGE_BRIEF` and `GOVERNANCE_MANIFEST.md`.
3. If `APPROVED_EXECUTION_SCOPES` is absent, L3 defaults to single-packet execution entry.
4. Document order, adjacency, or full-tree completeness alone are insufficient to imply approved execution scope.
5. Every task mentioned in an approved execution scope must already exist in `TASK_PACKET_INDEX`.
6. Approved execution scopes authorize serial continuation only; they must not collapse multiple packets into one shared compile/test/close-out loop.
7. If project-level environment governance is relevant to covered packets, the tree or the covered packets must explicitly reference the active `ENVIRONMENT` artifact rather than leaving those assumptions implicit.
8. `PLANNING_REVIEW_GATE` must be initialized before the tree is handed to L1 for the Phase 6.3 review gate.
9. Phase 7 must not begin from this tree until `PLANNING_REVIEW_GATE.STATUS` is `APPROVED_FOR_PHASE_7`.
10. If the tree is revised again within the same open round, overwrite the same round-tracked path.
11. Any approved execution scope whose `CONTINUATION_RULE` omits the active-commitment / immediate-continuation / no-discretionary-pause semantics, or whose `VALID_STOP_CONDITIONS` set is broader than the allowed list above, is invalid and not Phase-7-ready.
12. If downstream behavior is intentionally segmented for convenience, token budgeting, or planned human pause, split that work into separate approved execution scopes instead of encoding a discretionary mid-scope stop inside one scope.
13. A `TASK_TREE` without `EVIDENCE_BINDING_BLOCK` is anti-performative and not Phase-7-ready, even if the packet inventory itself looks complete.
14. The governing test is not literal wording equality with the initial request; the governing test is whether the original request core remains preserved, explicitly mapped, and not falsely narrated as complete when only one partial slice is actually being released.
15. A later downstream contract becoming more concrete does not by itself prove request violation, but any tree that silently narrows, substitutes, delays, dilutes, displaces, or workload-reduces the original request core is invalid and not Phase-7-ready.
16. A tree must not appear Phase-7-ready unless `REQUEST_COVERAGE_INDEX`, `ROUND_COMPLETENESS_CONDITION`, and `UNMAPPED_REQUEST_ITEMS` make the carry-forward obligations explicit.

---

New clarification added in v1.5:

| Section | Source |
|---|---|
| Section ROUND_REFERENCE / Section CHANGE_REFERENCE / Section RULES governance-round inheritance | Formalized that `TASK_TREE` is a round-tracked planning artifact which inherits the active Governance Round Number from `GOVERNANCE_MANIFEST.md` and the current `CHANGE_BRIEF` baseline |

---

New clarification added in v1.6:

| Section | Source |
|---|---|
| Section PLANNING_REVIEW_GATE / Section RULES Phase 6.3 release gating | Added an explicit Planning Review Gate section so L2 planning output can be reviewed by L1 before Phase 7, without relying on adjacency or implicit release of the active `TASK_TREE` |

---

New clarification added in v1.7:

| Section | Source |
|---|---|
| Section APPROVED_EXECUTION_SCOPES / Section RULES bundle-scope no-pause contract | Formalized that every approved execution scope must explicitly encode active-commitment and no-discretionary-pause semantics, freeze the allowed stop-condition set, and require explicit halt-state reporting whenever execution stops before the covered scope completes |

---

New clarification added in v1.8:

| Section | Source |
|---|---|
| Section EVIDENCE_BINDING_BLOCK / Section RULES anti-performative planning gate | Formalized that `TASK_TREE` must now carry shared evidence binding for split/order claims, and that structural completeness alone is no longer Phase-7-ready |

---

New clarification added in v1.9:

| Section | Source |
|---|---|
| Section REQUEST_CORE_REFERENCE / Section REQUEST_CORE_PRESERVATION_TEST / Section REQUEST_COVERAGE_INDEX / Section ROUND_COMPLETENESS_CONDITION / Section UNMAPPED_REQUEST_ITEMS / Section RULES request-core preservation and anti-fragmentation closure | Formalized that `TASK_TREE` must preserve the accepted request core explicitly, declare whether the tree covers the full request or one frozen partial segment, and expose exact carry-forward obligations instead of allowing legally partial execution to masquerade as practical round completion |

---

New clarification added in v1.10:

| Section | Source |
|---|---|
| Section REQUEST_CORE_PRESERVATION_TEST / Section RULES silent workload reduction hardening | Formalized that `TASK_TREE` must now state whether any preserved request item had its effective workload burden reduced, and that Phase 7 readiness is invalid unless such reduction is either absent or explicitly frozen upstream |

---

# END OF DOCUMENT

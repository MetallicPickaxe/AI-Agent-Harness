# TASK_SPLIT_STRATEGY_SCHEMA v1.2

## PURPOSE

Define the authoritative structure for `TASK_SPLIT_STRATEGY`, the Phase 6.1 planning artifact produced by L2 before task-tree expansion.

This schema governs the bounded planning logic that explains why the work is being split the way it is.

It does not replace `TASK_TREE_SCHEMA` or per-task packet structure.

---

## REQUIRED STRUCTURE

### 1. `ROUND_REFERENCE`

Must include:

- `GRN`
- manifest reference

### 2. `INPUT_BASELINE_REFERENCE`

Reference the exact upstream planning baseline.

Include at minimum:

- active `CHANGE_BRIEF`
- active `ARCH_STATE`
- active `COMPATIBILITY_CHECK`
- active `ENVIRONMENT` artifact when environment governance is in scope

### 3. `REQUEST_CORE_REFERENCE`

Reference the accepted round-request surface whose core intent must remain the dominant downstream closure target.

Include at minimum:

- the accepted request artifact or canonical intake surface
- one concise frozen statement of the original request core
- the exact request items or request-item groups that must not be silently narrowed, substituted, or displaced downstream

### 4. `REQUEST_CORE_PRESERVATION_TEST`

State whether the split preserves the original request core.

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

### 5. `REQUEST_COVERAGE_INDEX`

Enumerate how each original request item is accounted for by this split.

For each entry, include at minimum:

- `REQUEST_ITEM_ID`
- `SPLIT_GROUP_ID`
- `COVERAGE_STATUS`

Allowed `COVERAGE_STATUS` values:

- `COVERED_IN_ROUND`
- `DEFERRED_WITH_FREEZE`
- `OUT_OF_ROUND_BY_FREEZE`
- `REOPEN_VIA_FRESH_ROUND`

### 6. `UNMAPPED_REQUEST_ITEMS`

State `NONE` only when the full accepted request has been explicitly accounted for inside `REQUEST_COVERAGE_INDEX`.

If any request item remains unmapped, enumerate at minimum:

- `REQUEST_ITEM_ID`
- exact reason it is still unmapped
- exact next route required to freeze it legally

### 7. `SPLIT_OBJECTIVE`

State the dominant planning objective for the split.

Examples:

- reduce contract risk
- isolate environment setup from behavior change
- isolate selector mechanics from behavior verification
- separate scaffold from execution

### 8. `SPLIT_PRINCIPLES`

List the governing split rules used for this strategy.

Examples:

- one dominant behavior per packet
- same-packet close-out artifacts remain inside the atom
- no mid-task handoff dependency
- low-context executability

### 9. `TASK_GROUPING_AND_ORDERING`

Describe the intended task groups, ordering logic, and why that ordering is necessary.

### 10. `RISK_AND_DEPENDENCY_MODEL`

State:

- the dominant dependency edges
- the primary risk concentrations
- any packet that must stay isolated for review or rollback clarity

### 11. `HANDOFF_IMPLICATIONS`

State the planning implications L2 is freezing for downstream packetization.

Include when relevant:

- verification depth implications
- environment/setup implications
- scope-end validation implications
- explicit reasons for split-first decomposition

### 12. `L1_REVIEW_HANDOFF`

State what L1 should verify during the Phase 6.3 planning review gate.

### 13. `EVIDENCE_BINDING_BLOCK`

Must conform to `Schema-Evidence Binding Block.md`.

---

## RULES

1. Deliver the artifact as `TASK_SPLIT_STRATEGY_R####.md`.
2. The artifact must inherit the active `GRN` from `Governance/GOVERNANCE_MANIFEST.md`.
3. Do not present guessed downstream feasibility, guessed test breadth, or guessed packet confidence as if already confirmed.
4. The governing test is not literal wording equality with the initial request; the governing test is whether the original request core remains preserved and fully accounted for.
5. A downstream contract becoming more concrete does not by itself prove request violation, but the split must not silently displace, delay, dilute, or substitute the original request core, and must not silently reduce the effective workload burden of preserved request items.
6. If critical split logic depends on unresolved ambiguity, preserve that ambiguity explicitly and route it to L1 rather than hiding it inside prose.
7. `TASK_TREE` generation must consume this artifact rather than silently inventing a different split logic downstream.

---

New clarification added in v1.1:

| Section | Source |
|---|---|
| Section REQUEST_CORE_REFERENCE / Section REQUEST_CORE_PRESERVATION_TEST / Section REQUEST_COVERAGE_INDEX / Section UNMAPPED_REQUEST_ITEMS / Section RULES request-core preservation and anti-fragmentation closure | Formalized that `TASK_SPLIT_STRATEGY` must now preserve the accepted request core explicitly, account for every original request item through one coverage ledger, and distinguish downstream concretization from silent narrowing / substitution / false completion |

---

New clarification added in v1.2:

| Section | Source |
|---|---|
| Section REQUEST_CORE_PRESERVATION_TEST / Section RULES silent workload reduction hardening | Formalized that `TASK_SPLIT_STRATEGY` must now state whether any preserved request item had its effective workload burden reduced, and that any such reduction is invalid unless one explicit upstream freeze authorizes it |

---

# END OF DOCUMENT

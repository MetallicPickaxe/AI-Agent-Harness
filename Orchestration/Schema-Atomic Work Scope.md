# ATOMIC_WORK_SCOPE_SCHEMA v1.6

## PURPOSE

Define the role-generic scope-continuation structure for L1/L2 work when one role must execute multiple already-approved atomic work items serially before producing one final scope close-out summary.

It is intended for L1 governance-document atoms and L2 planning-document or packet-regeneration atoms.

---

## REQUIRED STRUCTURE

### 1. `ROUND_REFERENCE`

Must include:

- `GRN`
- manifest reference

### 2. `ROLE_ID`

Allowed values:

- `L1`
- `L2`

### 3. `ATOM_INDEX`

For each approved atom, declare:

- `ATOM_ID`
- `TARGET_ARTIFACT`
- `OUTPUT_ARTIFACT`

### 4. `REQUEST_CORE_REFERENCE`

Reference the accepted request core that the approved work scope must preserve.

Include at minimum:

- the accepted request artifact or canonical intake surface
- one concise frozen statement of the original request core
- the exact request items or request-item groups that remain in scope for this work-scope continuation

### 5. `REQUEST_CORE_PRESERVATION_TEST`

State whether this approved work scope preserves both the original request core and the effective workload burden of the covered request items.

Must include:

- `CORE_REQUEST_STATUS`
- `WORKLOAD_STATUS`
- concise justification
- exact `REQUEST_ITEM_ID` values when the effective workload burden of any preserved request item is reduced
- `FREEZE_REFERENCE` when any workload reduction is explicitly authorized upstream

Allowed `CORE_REQUEST_STATUS` values:

- `PRESERVED`
- `UNCLEAR`
- `NOT_PRESERVED`

Allowed `WORKLOAD_STATUS` values:

- `PRESERVED`
- `REDUCED_WITH_EXPLICIT_FREEZE`
- `UNCLEAR`
- `REDUCED_WITHOUT_EXPLICIT_FREEZE`

### 6. `APPROVED_WORK_SCOPES`

Optional.

Declare this section only when uninterrupted serial continuation across multiple already-approved L1/L2 atoms is intended.

If this section is absent, the role defaults to single-atom entry.

For each approved work scope, declare:

- `WORK_SCOPE_ID`
- `COVERED_ATOM_IDS`
- `COVERED_REQUEST_ITEM_IDS`
- `WORK_ORDER`
- `ROUND_COMPLETENESS_CONDITION`
- `CONTINUATION_RULE`
- `VALID_STOP_CONDITIONS`
- `REQUIRED_SCOPE_CLOSE_OUT`

`ROUND_COMPLETENESS_CONDITION` must be one of:

- `FULL_REQUEST_COVERAGE`
- `PARTIAL_REQUEST_SEGMENT`
- `SEGMENTED_EXECUTION_TRANCHE`

If the value is not `FULL_REQUEST_COVERAGE`, the approved work scope must also enumerate:

- exact uncovered `REQUEST_ITEM_ID` values
- `NEXT_ROUTE`
- `NEXT_OWNER`
- `CARRY_FORWARD_OBLIGATION`
- `NOT_FULLY_CLOSED_REASON`

`CONTINUATION_RULE` must explicitly state:

- the approved work scope itself is the active role-local work commitment, not the first covered atom only
- after one covered atom closes, the role must continue immediately to the next covered atom in declared order
- atom close-out is not a discretionary pause point
- fresh routing or approval is not required between already-approved adjacent atoms in the same scope

`VALID_STOP_CONDITIONS` must enumerate only:

- scope completion
- escalation trigger
- upstream invalidation
- operator interruption
- loss of continuous context

If execution halts before scope completion, the role must report at minimum:

- the triggered valid stop condition
- the last closed covered atom
- the interrupted current atom if any
- the next unclosed covered atom for resume

`REQUIRED_SCOPE_CLOSE_OUT` must state:

- `L1_WORK_SUMMARY_REQUIRED` when `ROLE_ID` is `L1`, or `L2_WORK_SUMMARY_REQUIRED` when `ROLE_ID` is `L2`
- conformance to `ATOMIC_WORK_SUMMARY_SCHEMA`

---

## RULES

1. Approved work scopes inherit the active `GRN`.
2. If `APPROVED_WORK_SCOPES` is absent, the role defaults to single-atom entry.
3. Document order or adjacency alone is insufficient to imply approved work scope.
4. Every atom mentioned in an approved work scope must already exist in `ATOM_INDEX`.
5. Approved work scopes authorize serial continuation only.
6. The governing test is not literal wording equality with the initial request; the governing test is whether the approved work scope still preserves the original request core and makes any partial-fulfillment boundary explicit.
7. After the last covered atom closes, the role must execute one separate work-summary close-out loop.
8. A covered work scope is not complete until every covered atom closes and the required role-local work summary exists.
9. Any approved work scope whose `CONTINUATION_RULE` omits the active-commitment / immediate-continuation / no-discretionary-pause semantics, or whose `VALID_STOP_CONDITIONS` set is broader than the allowed list above, is invalid.
10. If downstream behavior is intentionally segmented for convenience, token budgeting, or planned human pause, split that work into separate approved work scopes instead of encoding a discretionary mid-scope stop inside one scope.
11. A later downstream contract becoming more concrete does not by itself prove request violation, but an approved work scope must not silently narrow, substitute, delay, dilute, displace, or workload-reduce the original request core without explicit upstream freeze.

---

New clarification added in v1.3:

| Section | Source |
|---|---|
| Section ROUND_REFERENCE governance-round inheritance | Formalized that approved L1/L2 work scopes inherit the active Governance Round Number and must keep that round identity across all covered atoms and their summary close-out |

---

New clarification added in v1.4:

| Section | Source |
|---|---|
| Section APPROVED_WORK_SCOPES / Section RULES bundle-scope no-pause contract | Formalized that approved L1/L2 work scopes must explicitly encode active-commitment and no-discretionary-pause semantics, freeze the allowed stop-condition set, and require halt-state / resume-pointer reporting whenever work stops before the covered scope completes |

---

New clarification added in v1.5:

| Section | Source |
|---|---|
| Section REQUEST_CORE_REFERENCE / Section APPROVED_WORK_SCOPES request-core preservation and round-completeness linkage | Formalized that approved L1/L2 work scopes must now preserve the accepted request core explicitly, declare covered request items, and freeze whether the scope is full-round or partial-round fulfillment before continuation begins |

---

New clarification added in v1.6:

| Section | Source |
|---|---|
| Section REQUEST_CORE_PRESERVATION_TEST / Section RULES silent workload reduction hardening | Formalized that approved L1/L2 work scopes must now state whether the effective workload burden of preserved request items remains intact, and must not shrink that burden without one explicit upstream freeze |

---

# END OF DOCUMENT

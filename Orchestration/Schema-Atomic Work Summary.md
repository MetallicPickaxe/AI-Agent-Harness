# ATOMIC_WORK_SUMMARY_SCHEMA v1.5

## PURPOSE

Define the common close-out summary structure for approved `L1` / `L2` work scopes.

It governs only the final role-local scope summary artifact and does not replace the authoritative artifact for each covered atom.

---

## REQUIRED STRUCTURE

### 1. `ROUND_REFERENCE`

Must include:

- `GRN`
- manifest reference

### 2. `ROLE_REFERENCE`

State the producing role:

- `L1`
- `L2`

### 3. `REQUEST_CORE_REFERENCE`

Reference the accepted request core that this summary is closing against.

Include at minimum:

- the accepted request artifact or canonical intake surface
- one concise frozen statement of the original request core
- the exact request items or request-item groups that this summary claims to have covered or partially carried forward

### 4. `SUMMARY_SCOPE_REFERENCE`

State the covered work-scope ID and one concise summary artifact ID.

### 5. `COVERED_ATOM_SET`

List the covered atom IDs in the declared order.

### 6. `COMPLETION_STATUS`

State whether the covered atom set is:

- `COMPLETE`
- `INCOMPLETE`
- `BLOCKED`

### 7. `REQUEST_CORE_PRESERVATION_STATUS`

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

### 8. `REQUEST_COMPLETION_DECLARATION`

Allowed values:

- `FULL_ROUND_REQUEST_CLOSED`
- `PARTIAL_REQUEST_FULFILLMENT`

### 9. `UNCOVERED_REQUEST_ITEMS`

State `NONE` only when `REQUEST_COMPLETION_DECLARATION` is `FULL_ROUND_REQUEST_CLOSED`.

If `REQUEST_COMPLETION_DECLARATION` is `PARTIAL_REQUEST_FULFILLMENT`, enumerate at minimum:

- `REQUEST_ITEM_ID`
- `NEXT_ROUTE`
- `NEXT_OWNER`
- `NOT_FULLY_CLOSED_REASON`

### 10. `PER_ATOM_ARTIFACT_INVENTORY`

List the authoritative artifact produced or updated by each covered atom.

### 11. `MATERIAL_DELTA_INVENTORY`

State what materially changed across the covered scope.

This must not collapse to administrative prose only.

### 12. `OPEN_BLOCKERS_OR_UNRESOLVED_EXCEPTIONS`

State `NONE` if none remain.

### 13. `FINAL_HANDOFF_MARKER`

State whether the scope is:

- `READY_FOR_ORDINARY_HANDOFF`
- `BLOCKED_PENDING_REWORK`
- `BLOCKED_PENDING_OVERRIDE`
- `ESCALATED`
- another explicit blocking route already frozen upstream

### 14. `EVIDENCE_BINDING_BLOCK`

Must conform to `Schema-Evidence Binding Block.md`.

---

## RULES

1. Produce exactly one work summary per covered approved work scope.
2. The summary is its own atomic close-out task and must run its own pre-task and post-task memory sync.
3. The summary must not replace the requirement that every covered atom already has its own authoritative artifact outcome.
4. Deliver the summary as `L1_WORK_SUMMARY_R####_<SCOPE_ID>_YYYY-MM-DD.md` or `L2_WORK_SUMMARY_R####_<SCOPE_ID>_YYYY-MM-DD.md`.
5. `L1_WORK_SUMMARY` and `L2_WORK_SUMMARY` are shared-close-out-gate-required artifact families under the current anti-performative baseline.
6. A work summary that reports completion without a material-scope delta or explicit evidence binding is structurally incomplete.
7. The governing test is not whether one covered scope looks locally complete in isolation; the governing test is whether the summary truthfully preserves the original request core and truthfully declares whether the full round request is closed or only partially fulfilled.
8. A later downstream contract becoming more concrete does not by itself prove request violation, but a work summary must not narrate partial fulfillment as if the original request core had already been fully taken down, and must not hide one workload reduction behind unchanged request-item labels.
9. Under the stronger-critic and deeper-automation baseline, the preferred ordinary close-out path for `L1_WORK_SUMMARY` / `L2_WORK_SUMMARY` is the role-local one-key wrapper so the summary closes together with:

- one auto-generated `CRITIQUE_REPORT`,
- shared gate execution,
- critique-response assessment when present,
- one governed `HANDOFF_PACKET`,
- post-write bundle scanning,
- and default evidence-ledger capture unless capture was explicitly disabled.

---

New clarification added in v1.1:

| Section | Source |
|---|---|
| Section ROUND_REFERENCE / Section RULES governance-round naming | Formalized that role-local work-scope summaries are round-tracked dated governance artifacts and must carry the active Governance Round Number in filename and content |

---

New clarification added in v1.2:

| Section | Source |
|---|---|
| Section MATERIAL_DELTA_INVENTORY / Section FINAL_HANDOFF_MARKER / Section EVIDENCE_BINDING_BLOCK / Section RULES close-out-gate coverage | Formalized that `L1_WORK_SUMMARY` / `L2_WORK_SUMMARY` are anti-performative handoff artifacts, must expose material delta plus explicit final handoff status, and now participate in the shared close-out gate rather than closing as ungated summary prose |

---

New clarification added in v1.3:

| Section | Source |
|---|---|
| Section RULES one-key wrapper close-out preference | Formalized that governed work-summary close-out should prefer the role-local one-key wrapper so critique, gate, handoff packet, evidence capture, and bundle scan stay aligned |

---

New clarification added in v1.4:

| Section | Source |
|---|---|
| Section REQUEST_CORE_REFERENCE / Section REQUEST_CORE_PRESERVATION_STATUS / Section REQUEST_COMPLETION_DECLARATION / Section UNCOVERED_REQUEST_ITEMS / Section RULES anti-fragmentation close-out truthfulness | Formalized that `L1_WORK_SUMMARY` / `L2_WORK_SUMMARY` must now declare whether the original round request was fully closed or only partially fulfilled, and must enumerate exact uncovered request items whenever the round is not actually closed |

---

New clarification added in v1.5:

| Section | Source |
|---|---|
| Section REQUEST_CORE_PRESERVATION_STATUS / Section RULES silent workload reduction hardening | Formalized that `L1_WORK_SUMMARY` / `L2_WORK_SUMMARY` must now declare whether any preserved request item had its effective workload burden reduced, and must cite explicit freeze authority whenever that reduction is treated as legitimate |

---

# END OF DOCUMENT

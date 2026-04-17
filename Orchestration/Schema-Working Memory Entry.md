# WORKING_MEMORY_ENTRY_SCHEMA v1.3

## PURPOSE

Define the minimal per-entry structure for role-local working-memory sync.

This schema applies to every normal appended entry in:

- `L1_WORKING_MEMORY.memory.md`
- `L2_WORKING_MEMORY.memory.md`
- `L3_WORKING_MEMORY.memory.md`

It exists to prevent bundle-level memory summaries from replacing per-atom progress tracking.

---

# GENERAL RULES

1. Every normal pre-task, post-task, handoff, escalation, or session-exit sync must append one new entry conforming to this schema.
2. Every entry must bind exactly one active atom.
3. A multi-atom scope may be reflected through `ACTIVE_SCOPE_ID`, but it must not replace `ACTIVE_ATOM_KIND` plus `ACTIVE_ATOM_ID`.
4. Scope-level progress summaries are optional supporting detail only; they must not substitute for per-atom entries.
5. If the work belongs to an active governed round, include the current `GRN`; otherwise write `NONE`.
6. If a closed atom immediately hands off or escalates, append a normal `POST_TASK` entry first and then append a separate `PRE_HANDOFF` or `PRE_ESCALATION` entry; do not collapse those phases into one entry.
7. If entry-gate validation itself produces a new route-back or escalation decision before a normal artifact/task loop begins, bind that result to one entry-gate decision atom rather than letting it escape as an untracked boundary event.
8. Every normal sync entry must include one minimal `MEMORY_FRAGMENT` that preserves the correct atom-relevant fragment of carried-forward state, actual result, routed-forward content, or interrupted state.
9. Adjacent entries must not restate unchanged whole fragments verbatim; carry forward only the still-live fragment plus any new delta relevant to the bound atom.

---

# REQUIRED ENTRY STRUCTURE

## 1. ENTRY_DATE

Date of this sync entry.

Format:
`YYYY-MM-DD`

---

## 2. ROLE

Role that owns this memory file.

Allowed values:

- `L1`
- `L2`
- `L3`

---

## 3. GRN

Governance Round Number when applicable.

Examples:

- `R0007`
- `NONE`

---

## 4. ACTIVE_SCOPE_ID

Current approved scope identifier when the atom belongs to an approved ordered scope.

Examples:

- `NONE`
- `L1_SCOPE_R0007_REVIEW_SET_A`
- `L2_SCOPE_R0007_PLANNING_SET_B`
- `EXEC_SCOPE_R0007_PAYMENT_FIX`
- `RECON_SCOPE_R0007_ROUTING_AUDIT`

Rules:

- Use `NONE` when no approved multi-atom scope exists.
- This field may remain stable across adjacent entries inside the same approved scope.

---

## 5. ACTIVE_ATOM_KIND

Kind of the one active atom bound to this entry.

Examples:

- `L1_ENTRY_GATE_DECISION`
- `L2_ENTRY_GATE_DECISION`
- `L3_ENTRY_GATE_DECISION`
- `L1_DOCUMENT_ATOM`
- `L1_GOVERNANCE_DECISION_ATOM`
- `L1_WORK_SUMMARY`
- `L2_REQUIREMENT_REFRESH_PACKET`
- `L2_PLANNING_ATOM`
- `L2_WORK_SUMMARY`
- `L3_RECON_UNIT`
- `GLOBAL_RECON`
- `L3_DIAGNOSTIC_TASK`
- `L3_TASK_PACKET`
- `L3_EXECUTION_SUMMARY`

---

## 6. ACTIVE_ATOM_ID

Identity of the one active atom bound to this entry.

Examples:

- `L1_ENTRY_GATE_MISSING_REQUIREMENT_BASELINE`
- `L2_ENTRY_GATE_MISSING_UPSTREAM_PACKAGE`
- `L3_ENTRY_GATE_MISSING_APPROVED_SCOPE`
- `CHANGE_BRIEF_R0007.md`
- `L1_INTEGRATION_REVIEW_R0007_SCOPE-payment_2026-03-23.md`
- `TASK-payment-03`
- `TASK_TREE_R0007.md`
- `RECON_UNIT-routing-map-02`
- `L3_EXECUTION_SUMMARY_R0007_SCOPE-payment_2026-03-23.md`

Rules:

- This field must change when execution moves from one covered atom to the next.
- A bundle or scope identifier alone is insufficient here.

---

## 7. MEMORY_SYNC_PHASE

Stage of the current sync.

Allowed values:

- `INIT_CONFIRMATION`
- `PRE_TASK`
- `POST_TASK`
- `PRE_HANDOFF`
- `PRE_ESCALATION`
- `PRE_SESSION_EXIT`

---

## 8. ATOM_STATUS

Current state of the bound atom at the time of sync.

Allowed values:

- `PLANNED`
- `IN_PROGRESS`
- `CLOSED`
- `BLOCKED`
- `INTERRUPTED`

---

## 9. STATE_SNAPSHOT

Short role-local state snapshot tied to the bound atom.

Rules:

- For `PRE_TASK` and `INIT_CONFIRMATION`, include the carried-forward so-far state relevant to the upcoming atom.
- For `POST_TASK`, include the actual result of that atom.
- For `PRE_HANDOFF` or `PRE_ESCALATION`, include the routed-forward or escalation-ready state after any required `POST_TASK` entry has already been appended for the same closed atom.
- For `PRE_SESSION_EXIT`, include the current incomplete or blocked state when the atom has not closed.

---

## 10. ACTION_POINTER

Short next-step pointer tied to the bound atom.

Rules:

- For `PRE_TASK`, state the intended next task or execution plan for this atom.
- For `POST_TASK`, state the next handoff or next intended action after this atom.
- For `PRE_HANDOFF` or `PRE_ESCALATION`, state the immediate routed target or escalation target from the already-closed or blocked atom.
- For incomplete exit states, state the immediate next required action for safe resume or escalation.

---

## 11. MEMORY_FRAGMENT

Short fragment-preserving payload tied to the bound atom.

Rules:

- Preserve the smallest sufficient fragment that would be lost if the entry contained only status-style summary.
- For `PRE_TASK` and `INIT_CONFIRMATION`, include the carried-forward unresolved fragment(s) relevant to the upcoming atom.
- For `POST_TASK`, include the actual produced, observed, or decided fragment for that atom.
- For `PRE_HANDOFF` or `PRE_ESCALATION`, include the routed-forward fragment that the receiver or operator actually needs next.
- For `PRE_SESSION_EXIT`, include the interrupted fragment plus the immediate local resume hook.
- Keep this field compact: one short paragraph or one to three short bullets is usually enough.
- Do not replace this field with a broad session recap, bundle-level summary, or generic status prose.
- Do not copy unchanged adjacent fragments wholesale; if only a small delta changed, preserve only the minimal still-live fragment and the new delta.

---

## 12. STOP_CONDITION

Stop reason when the current atom or scope has not cleanly completed.

Allowed values:

- `NONE`
- `SCOPE_COMPLETE`
- `ESCALATION_TRIGGER`
- `DEPENDENCY_BLOCK`
- `UPSTREAM_INVALIDATION`
- `OPERATOR_INTERRUPTION`
- `LOSS_OF_CONTINUOUS_CONTEXT`

Rules:

- Use `NONE` for ordinary pre-task and ordinary post-task entries.
- Do not invent a convenience stop reason.

---

## 13. RESUME_POINTER

Required resume metadata whenever a sync records an incomplete stop before approved scope completion.

If not applicable:
`NONE`

If applicable, include at least:

- `LAST_CLOSED_ATOM_ID`
- `INTERRUPTED_ATOM_ID`
- `NEXT_UNCLOSED_ATOM_ID`

Rules:

- If the interrupted atom had not started, `INTERRUPTED_ATOM_ID` may be `NONE`.
- If the scope completed cleanly, use `NONE`.

---

## 14. ARTIFACT_POINTERS

Outputs or evidence artifacts produced or updated by the bound atom.

Examples:

- `NONE`
- `CHANGE_BRIEF_R0007.md`
- `TEST_EVIDENCE_REPORT_R0007_TASK-payment-03_2026-03-23.md`
- `DIFF_INTERPRETATION_R0007_TASK-payment-03_2026-03-23.md`

Rules:

- For atoms that close with required artifacts, cite them here.
- For pre-task entries, `NONE` is allowed.

---

# PHASE-SPECIFIC RULES

1. A normal Phase 7 implementation packet usually remains one atomic task that includes:
   - the scoped implementation,
   - the same-packet required local verification,
   - the same-packet close-out artifacts.
2. Separate code-only and test-only execution atoms are allowed only when upstream packetization already split them into distinct `TASK_ID`s.
3. When an approved multi-atom scope continues serially, each covered atom still requires its own entry pair or entry sequence under this schema.
4. A summary or close-out atom such as `L1_WORK_SUMMARY`, `L2_WORK_SUMMARY`, `GLOBAL_RECON`, or `L3_EXECUTION_SUMMARY` is its own distinct atom and must not piggyback on the last covered atom's identity.
5. If initialization or entry validation produces a route-back or escalation before a normal artifact/task loop begins, use an entry-gate decision atom and record it through the same schema rather than skipping memory because "real work" has not started yet.
6. Fragment continuity matters more than rhetorical smoothness. The entry must preserve the correct atom-relevant fragment even when the role writes in compact form.

---

# MINIMAL EXAMPLE

```md
ENTRY_DATE: 2026-03-23
ROLE: L3
GRN: R0007
ACTIVE_SCOPE_ID: EXEC_SCOPE_R0007_PAYMENT_FIX
ACTIVE_ATOM_KIND: L3_TASK_PACKET
ACTIVE_ATOM_ID: TASK-payment-03
MEMORY_SYNC_PHASE: PRE_TASK
ATOM_STATUS: IN_PROGRESS
STATE_SNAPSHOT: Prior packets in EXEC_SCOPE_R0007_PAYMENT_FIX are closed; current packet has not started in this session.
ACTION_POINTER: Implement TASK-payment-03 and complete same-packet required tests plus close-out artifacts.
MEMORY_FRAGMENT: Prior scope packets are already closed. The still-live fragment is the pending implementation plus required local verification for TASK-payment-03.
STOP_CONDITION: NONE
RESUME_POINTER: NONE
ARTIFACT_POINTERS: NONE
```

---

# END OF DOCUMENT

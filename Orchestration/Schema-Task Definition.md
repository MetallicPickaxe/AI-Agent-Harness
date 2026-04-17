# TASK_DEFINITION_SCHEMA v1.14

## PURPOSE

Define the minimal required structure for a Task in AI agentic coding.

A Task is the smallest independently implementable and explainable unit of change.

This schema defines the minimum required per-task packet structure.
L2 planning constraints may impose stricter content requirements, but task packets must not omit any schema-required section.

Task-tree envelope structure and approved execution-scope declaration are defined separately in `Schema-Task Tree.md`.

Each Task must be:

- Single-responsibility
- One dominant behavior
- Independently testable
- Clearly scoped
- Diff-friendly
- Low-context executable

---

# TASK STRUCTURE

Each Task must contain the following sections:

---

## 1. TASK_ID

Unique identifier.

Format:
TASK-<feature>-<number>

Example:
TASK-multitenancy-01

---

## 2. DESCRIPTION

Concise description of:

- What is being implemented
- Why it exists (reference PRD section)

No implementation detail here.

---

## 3. SCOPE

Explicit boundaries:

- Included functionality
- Excluded functionality

Prevent scope creep.

---

## 4. AFFECTED_FILES (Expected)

List:

- Files to modify
- Files to create
- Files to delete (if any)

If unknown:
> TO_BE_DETERMINED_BY_IMPLEMENTATION

If more than one primary module is expected:
> JUSTIFY_WHY_STILL_ATOMIC

---

## 5. READ_REQUIRED

List the minimum files the executor must read.

This must be a bounded set.

If the task depends on the active `ENVIRONMENT` artifact, this section must cite the relevant section(s) rather than leaving framework/toolchain/package-manager assumptions implicit.

---

## 6. DO_NOT_READ

List files or areas the executor must not expand into for this task.

This exists to prevent scope drift and unnecessary reconstruction.

---

## 7. EXECUTION_PRECONDITIONS

List any preconditions that must already be true before the task can be executed.

Examples:

- dependency installed in canonical environment
- canonical command surface defined by the active `ENVIRONMENT` artifact
- local staged artifact path exists
- feature flag or contract value already frozen upstream

If none:
> NONE

---

## 8. PRECONDITION_OWNER

State who owns satisfying the declared execution preconditions.

Examples:

- `L1_FROZEN`
- `L2_PACKET`
- `L3_EXECUTION`
- `EXTERNAL_OPERATOR`

If no precondition exists:
> NONE

L2 must not invent a precondition owner that was not authorized upstream.
`EXTERNAL_OPERATOR` may cover setup or environment-preparation prerequisites, but it must not be used to encode user-operated real-machine final validation or manual acceptance as an ordinary Phase 7 task-close condition.

---

## 9. FROZEN_VALUES_RELIED_ON

List exact frozen values this task depends on.

Examples:

- CLI activation shape
- accepted asset filename/shape
- canonical local source root
- exact exit command

If none:
> NONE

---

## 10. COMPLIANCE_ORACLE

If the task enforces a bounded policy, state the exact conditions that count as compliant.

Examples:

- exact flags / environment variables
- exact accepted folder shape
- exact rejection behavior

If the task is not a policy-enforcement task:
> NONE

---

## 11. PUBLIC_CONTRACT_IMPACT

Does this task modify:

- Public method signatures?
- Return structures?
- Error codes?
- State transitions?

Options:
- NO_CONTRACT_CHANGE
- CONTRACT_EXTENDED
- CONTRACT_MODIFIED

If modified, describe explicitly.

---

## 12. ARCHITECTURAL_IMPACT

Does this task affect:

- HARD_INVARIANT?
- SOFT_PATTERN?

Options:
- NONE
- SOFT_PATTERN_IMPACT
- HARD_INVARIANT_IMPACT (requires ADR reference)

---

## 13. REQUIRED_TESTS

Must specify:

- Behavior test required? (Yes/No)
- Edge case required? (Yes/No)
- Failure case required? (Yes/No)

If No:
Provide justification.

---

## 14. TARGETED_TEST_EXECUTION_PLAN

Must specify only when targeted verification remains inside the same atomic task after proper decomposition and is part of the compliance oracle, required tests, named suite/corpus reference, or done gate.

Include:

- Selection mechanism type (`NONE`, `TEST_FILTER`, `DEDICATED_WRAPPER_TEST`, `EXPLICIT_TEST_LIST`, `EXTERNAL_SUITE_HARNESS`, or equivalent project-local mechanism already frozen upstream)
- Exact targeted command or command template
- Expected matched-test count, or explicit non-zero-match requirement when exact count cannot be frozen upstream
- Named suite / corpus / fixture slice reference when applicable
- Selection-proof note describing how L3 confirms the intended target was actually selected
- Escalation instruction if no reproducible targeting method exists

Rules:

- If targeted verification is not required, state `NONE`.
- Split-first default: if selector or harness mechanics can be explained or verified separately from runtime behavior, decompose the task instead of carrying those mechanics in this section.
- A human-readable suite or corpus name alone is insufficient; when this section is present, the packet must freeze a runnable targeting method.
- This section is a fallback for inseparable same-behavior close-out, not a substitute for missing task decomposition.
- L3 must not invent or improvise a new targeting method at execution time.

---

## 15. TEST_VERIFICATION_TIER

Must specify the required local verification depth for this task.

Allowed values:

- `NONE`
- `TASK_LOCAL_TARGETED_ONLY`
- `TASK_LOCAL_TARGETED_PLUS_AFFECTED`
- `TASK_LOCAL_TARGETED_PLUS_SCOPE_END_REGRESSION`

Meaning:

- `NONE`: no runtime test execution is required inside this task packet.
- `TASK_LOCAL_TARGETED_ONLY`: task-local close-out requires targeted verification only.
- `TASK_LOCAL_TARGETED_PLUS_AFFECTED`: task-local close-out requires both targeted verification and affected-project verification inside the same packet loop.
- `TASK_LOCAL_TARGETED_PLUS_SCOPE_END_REGRESSION`: task-local close-out requires targeted verification inside this packet loop, while broader regression is explicitly deferred to an already-declared later scope-end validation path.

Rules:

- If `REQUIRED_TESTS` indicates runtime test execution is required, this section must not be omitted.
- L3 must not invent, relax, widen, or narrow this tier at execution time.
- If the correct tier would materially change review sufficiency or risk acceptance beyond active L1 policy, L2 must route back rather than invent policy locally.
- This section governs machine-executable local verification only. It must not encode user-operated real-machine final validation, manual acceptance, hardware-bound walkthroughs, or comparable non-machine-executable final testing as ordinary L3-local required verification.

---

## 16. TEST_EXECUTION_BUDGET

Must specify whenever `TEST_VERIFICATION_TIER` is not `NONE`.

Include:

- `MAX_TARGETED_DURATION_SEC`
- `MAX_AFFECTED_DURATION_SEC` (`NONE` when the frozen tier does not require task-local affected-project verification)
- `NO_OUTPUT_TIMEOUT_SEC`
- `MAX_TEST_FIX_LOOP_ROUNDS`
- `BUDGET_BREACH_INSTRUCTION`

Rules:

- Per-task concrete budget values are planned by L2 under the active L1 governance boundary.
- L3 must not invent or revise these values at execution time.
- Budget fields must be credible for the declared verification tier; if they cannot be credibly defined, the task is under-planned and must not be handed to L3.
- `BUDGET_BREACH_INSTRUCTION` must route to escalation or another already-frozen upstream path; it must not tell L3 to improvise a weaker verification route.
- If credible completion would require repeated user-operated real-machine runs, manual acceptance, or another non-machine-executable final test, the task must not be packaged as an ordinary L3-local verification packet and must instead route back for governance re-entry.

---

## 17. PACKET_EVIDENCE_BASIS

State the exact planning evidence that justifies this packet boundary.

Must include at minimum:

- the exact upstream surfaces that justify this packet's scope
- the exact uncertainty that remains intentionally live
- any explicit out-of-scope surface the executor must not silently absorb

This section does not replace the tree-level `EVIDENCE_BINDING_BLOCK`; it freezes the packet-local evidence basis for low-context execution.

---

## 18. DEFINITION_OF_DONE

A Task is complete only if:

- Code compiles
- Required local verification for the frozen `TEST_VERIFICATION_TIER` passes
- No unintended test failures
- No architectural invariant violated
- Required `TEST_EVIDENCE_REPORT` is produced with test command, passed / failed counts, duration, and failed test IDs
- When `TARGETED_TEST_EXECUTION_PLAN` is not `NONE`, the reported targeted command is rerunnable and the evidence shows the frozen matched-test expectation or explicit non-zero match
- No frozen `TEST_EXECUTION_BUDGET` or `NO_OUTPUT_TIMEOUT_SEC` boundary is breached for any required local verification path
- Required `DIFF_INTERPRETATION` is produced
- Diff is self-contained

---

## 19. ESCALATION_CONDITIONS

List the exact conditions under which the executor must stop and popup the operator instead of continuing execution.

Examples:

- public contract drift required but undeclared
- `HARD_INVARIANT` impact is possible or unclear
- required fix crosses allowed scope
- missing precondition owner / source root / compliance oracle
- no reproducible targeted execution method exists for required targeted verification
- frozen targeted command matches zero tests or cannot prove it selected the intended target
- `TEST_VERIFICATION_TIER` or `TEST_EXECUTION_BUDGET` is missing, contradictory, or impossible to execute as frozen
- frozen test execution budget or no-output timeout is breached and the packet does not already authorize another upstream-approved recovery path
- completion depends on user-operated real-machine final validation, manual acceptance, or another non-machine-executable final test that has not already been reframed as a separate governance loop

If the task has no packet-specific additions beyond the standard operator-popup contract:
> STANDARD_L3_ESCALATION_RULES_APPLY

---

# RULES

1. A Task must not exceed reasonable implementation size.
2. A Task must lock one dominant behavior only; if the description contains multiple independent actions, it must be decomposed further.
3. A Task should be understandable by a low-context executor from the task packet plus declared read set alone.
4. Prefer one primary implementation file plus directly associated test files; if multiple primary modules are required, justify why the task remains atomic.
5. If Task cannot be unit-tested in isolation, it must be decomposed further.
6. If a Task mixes setup/preflight, core behavior, and optional trace/output concerns, it must be decomposed further unless the behavior is trivial.
7. One commit per Task is recommended.
8. No silent contract change allowed.
9. No silent narrowing of an L1-approved generic contract term into a stricter shape, filename, root, or behavior.
10. If a task depends on an execution precondition, that precondition and its owner must be explicit.
11. If a task enforces a bounded policy, it must carry a compliance oracle.
12. If a low-context executor would need to infer missing owner, root, shape, or oracle details, the task is under-specified and must not be handed to L3.
13. A Task atom must be closable by one executor in one full execution loop; if normal execution would require mid-task handoff or batched verification with neighboring tasks, it must be decomposed further.
14. A Task must not externalize its own required Phase 7 close-out artifacts (`TEST_EVIDENCE_REPORT`, `DIFF_INTERPRETATION`) into a separate later task or packet.
15. If task validation depends on non-trivial test selection or harness mechanics, the default route is to decompose those mechanics into a separate task; explicit freezing is allowed only when they are inseparable from the same dominant behavior.
16. A task packet does not by itself authorize multi-packet L3 continuation; any approved execution scope must be declared explicitly in `TASK_TREE`.
17. If runtime verification depth or latency would materially affect review sufficiency, the packet must carry an explicit `TEST_VERIFICATION_TIER` rather than leaving L3 to infer whether affected-project verification is required locally.
18. If runtime test execution is required inside the packet, the packet must carry an explicit `TEST_EXECUTION_BUDGET`; L3 must not decide its own stop line.
19. If task-local verification cannot be bounded by a credible `TEST_EXECUTION_BUDGET`, the task must be decomposed further or routed back for upstream policy clarification.
20. A task packet must not treat user-operated real-machine final validation or manual acceptance as an ordinary Phase 7 local verification requirement; that condition starts governance re-entry instead.
21. If a task depends on project-level environment/framework/toolchain/package-manager policy, the packet must cite the relevant active `ENVIRONMENT` artifact section or equivalent frozen upstream values; L3 must not be left to infer or substitute that policy.
22. `PACKET_EVIDENCE_BASIS` is mandatory. A packet that sounds plausible but does not freeze the exact evidence basis for its boundary is under-planned.

---

New clarification added in v1.12:

| Section | Source |
|---|---|
| Section READ_REQUIRED / Section EXECUTION_PRECONDITIONS / Section RULES environment-governance citation requirement | Formalized that task packets must cite relevant environment-baseline sections when project-level environment/framework policy is required for legal downstream execution |

---

New clarification added in v1.13:

| Section | Source |
|---|---|
| Section READ_REQUIRED / Section EXECUTION_PRECONDITIONS / Section RULES environment baseline | Updated task-packet environment citations so they resolve the active `ENVIRONMENT` artifact selected by `Governance/GOVERNANCE_MANIFEST.md` |

---

New clarification added in v1.14:

| Section | Source |
|---|---|
| Section PACKET_EVIDENCE_BASIS / Section RULES anti-performative packetization | Formalized that each task packet must freeze the exact evidence basis for its scope boundary rather than relying on persuasive packet prose alone |

---

# END OF DOCUMENT

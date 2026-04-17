# MINIMAL_UNIT_TEST_GUIDELINES v1.10

## PURPOSE

Define a minimal, high-value unit test strategy optimized for:

- AI agentic coding
- High refactoring frequency
- Token-constrained environments
- Behavior stabilization instead of syntax verification

This is NOT classical TDD.
This is behavior locking.

---

# CORE PRINCIPLE

Unit tests must lock:

1. Core behavior
2. Critical edge cases
3. Architectural invariants (if applicable)

Do NOT test trivial implementation details.

---

# ROLE OWNERSHIP

## L2 (Planning)

Per `Constraint-L2.md` Section TEST PLANNING RESPONSIBILITY.

## L3 (Implementation)

Per `Constraint-L3.md` Section OUTPUT FORMAT CONSTRAINTS - Test Implementation and Test Evidence.

## L1 (Governance)

Per `Constraint-L1.md` Section TEST GOVERNANCE.

---

# TEST SCOPE MODEL

For each Task:

- Behavior test is mandatory
- Edge case test is required if applicable
- Failure case test is required if constraints exist
- Invariant test is required if an invariant is impacted
- Equivalence test is required for refactor-only tasks

## 1. Behavior Test (Mandatory)

Verify:

Input -> Expected Output

Must include:

- 1 normal case
- Clear expected result

Example:

- Given valid input
- Expect specific return value or state change

---

## 2. Edge Case Test (Required if applicable)

Verify:

- Boundary value
- Empty input
- null handling
- Zero-length data
- Minimum/maximum constraints

Only include meaningful edges.
Do NOT enumerate combinatorial explosion.

---

## 3. Failure Case Test (Required when constraints exist)

Verify:

- Invalid input rejection
- Exception throwing
- Error code consistency
- Guard condition enforcement

Do not test framework-level error behavior.

---

# ARCHITECTURAL INVARIANT TESTS

If ARCH_STATE defines HARD_INVARIANT related to:

- Layer separation
- State transitions
- Access constraints

Then include at least one test that enforces the invariant.

Example:

- Service does not access DB directly
- Invalid state transition rejected

If no invariant impacted:

> NO_ARCH_TEST_REQUIRED

---

# EQUIVALENCE TEST RULE (REFACTOR-ONLY)

If a Task is declared as no intended behavior change:

- At least one equivalence test is mandatory
- Test must prove old and new behavior are functionally identical for representative inputs
- If baseline capture is unavailable, use existing passing tests plus one targeted equivalence case

Minimum equivalence set:

- 1 normal path equivalence case
- 1 edge-path equivalence case (if applicable)

Evidence marker:

> EQUIVALENCE_LOCK_CONFIRMED

---

# TASK-TO-TESTCASE DECOMPOSITION PROTOCOL

For each atomic Task, L2 must provide `Test Intent` using this structure:

1. Task ID
2. Behavioral claim to lock
3. Required test types
4. Invariant impact (`YES/NO`)
5. Escalation needed (`YES/NO`)

Decomposition guard:

- One Task should map to one dominant behavioral claim.
- If L2 must describe multiple unrelated behavior claims to explain the task, the task is too coarse and must be split before test planning.
- If setup/preflight can be verified separately from core behavior, split them into separate tasks.
- If runtime behavior and test-selection or harness mechanics require separate narratives, split them into separate tasks by default; freeze the selector upstream only when the mechanics are inseparable from the same dominant behavior.

L3 then derives concrete test cases:

1. TestCase ID
2. Type (Behavior / Edge / Failure / Invariant / Equivalence)
3. Given / When / Then
4. Expected result
5. Assertion focus

---

# TARGETED EXECUTION PLANNING

When a task still legitimately references a named suite, corpus slice, runner mode, filtered execution path, or any other non-trivial targeting mechanism after proper decomposition, L2 must freeze a runnable targeted execution plan instead of only a human-readable label.

Minimum plan elements:

1. Selection mechanism type
2. Exact command or command template
3. Expected matched-test count, or explicit non-zero-match rule when exact count cannot be frozen upstream
4. Selection-proof note describing how L3 confirms the intended tests were actually selected

Rules:

- Split-first default: if selector or harness mechanics can be isolated as their own behavior claim, split the task instead of bundling them here.
- A suite or corpus name alone is insufficient.
- If the reported targeted command matches zero tests, the evidence is invalid and L3 must escalate instead of improvising another selector.
- If no reproducible targeting method exists for the remaining inseparable task, escalate; do not leave selector invention to L3.

---

# VERIFICATION TIER AND EXECUTION BUDGET

When a task requires runtime test execution, the planning package must also freeze:

1. `TEST_VERIFICATION_TIER`
2. `TEST_EXECUTION_BUDGET`

Allowed `TEST_VERIFICATION_TIER` values:

- `NONE`
- `TASK_LOCAL_TARGETED_ONLY`
- `TASK_LOCAL_TARGETED_PLUS_AFFECTED`
- `TASK_LOCAL_TARGETED_PLUS_SCOPE_END_REGRESSION`

Ownership:

- L1 owns governance policy when verification depth, runtime budget class, or deferred-regression allowance would materially change review sufficiency or risk acceptance.
- L2 owns the per-task concrete verification tier and per-task concrete budget values inside `TASK_TREE`, as long as they stay inside the active L1 governance boundary.
- L3 executes the frozen tier and budget; it must not invent, relax, or silently replace them.

Minimum `TEST_EXECUTION_BUDGET` elements:

1. `MAX_TARGETED_DURATION_SEC`
2. `MAX_AFFECTED_DURATION_SEC`
3. `NO_OUTPUT_TIMEOUT_SEC`
4. `MAX_TEST_FIX_LOOP_ROUNDS`
5. `BUDGET_BREACH_INSTRUCTION`

Rules:

- If the correct verification tier would materially change evidentiary sufficiency, L2 must route back to L1 instead of inventing policy locally.
- If a credible per-task budget cannot be estimated without repeated manual interruption or exploratory execution beyond current planning evidence, decomposition is incomplete or the upstream governance boundary is underfrozen.
- `BUDGET_BREACH_INSTRUCTION` must route to escalation or another already-approved upstream path; it must not authorize L3 to silently weaken verification depth.
- These verification-tier and budget rules govern machine-executable verification only; user-operated real-machine final validation, manual acceptance, or comparable human-operated final testing is not part of ordinary L3-local required testing and must trigger governance re-entry.
- `TASK_LOCAL_TARGETED_PLUS_SCOPE_END_REGRESSION` is allowed only when that later regression path is already declared upstream and the task-local packet still retains its own bounded targeted verification.

---

# TEST PLAN TEMPLATE (PER TASK)

Use this compact template:

```md
TASK_ID:
TEST_INTENT:
- Behavior:
- Edge:
- Failure:
- Invariant:
- Equivalence:

TARGETED_EXECUTION:
- Mechanism:
- Command:
- Expected matched count:
- Selection proof:

TEST_VERIFICATION_TIER:

TEST_EXECUTION_BUDGET:
- Max targeted duration sec:
- Max affected duration sec:
- No-output timeout sec:
- Max test fix-loop rounds:
- Budget breach instruction:

TEST_CASES:
- TC-01 | Type | Given | When | Then | Expected
- TC-02 | Type | Given | When | Then | Expected

ESCALATION:
- REQUIRED / NOT_REQUIRED
- Reason:
```

---

# WHAT NOT TO TEST

Do NOT write tests for:

- Getter / Setter only logic
- Framework-generated behavior
- Language-level type enforcement
- Logging side effects
- Trivial wrappers

Avoid:

- Coverage-driven development
- Artificial assertion inflation

---

# TEST GRANULARITY RULE

Each Task must produce:

- Implementation
- Associated unit tests
- Test execution result

If a Task cannot be unit-tested in isolation,
it must be further decomposed.

Low-context execution default:

- A Task should usually require one dominant behavior test narrative.
- Edge, failure, and invariant cases should extend that same behavioral claim, not introduce unrelated claims.
- If test intent requires separate narratives for setup, core execution, and trace/output formatting, task decomposition is incomplete.
- If test intent requires one narrative for runtime behavior and another for test-discovery or selector mechanics, task decomposition is incomplete; only keep them together when the selector is inseparable and fully frozen upstream.
- If the task's required local verification cannot be bounded by a credible per-task test execution budget, task decomposition is incomplete or upstream governance is underfrozen.

---

# TOKEN CONTROL GUIDELINES

When generating tests:

- Keep test cases minimal but meaningful
- Prefer single-purpose assertions
- Avoid excessive fixture setup
- Avoid redundant mock hierarchies

Test file size should remain proportional to task complexity.

---

# REFACTORING RULE

When modifying existing logic:

- Preserve existing passing tests
- Add new tests only if behavior changes OR equivalence proof is required
- If behavior intentionally changes:
  - Update tests explicitly
  - Reference related ADR when required by governance

Never silently rewrite tests to match new behavior
without confirming intended change.

---

# EXECUTION REQUIREMENT

Per `Constraint-L3.md` Section EXECUTION PROTOCOL.

---

# TEST EVIDENCE FORMAT

Per `Constraint-L3.md` Section OUTPUT FORMAT CONSTRAINTS - Test Evidence.

This evidence package is consumed by:
- `Constraint-L1.md` Section Phase 8 - Test Evidence Minimum

If failed test IDs are too numerous for the main report body, a complete dated sidecar artifact may be referenced from the main `TEST_EVIDENCE_REPORT`. Examples-only subsets are insufficient.

---

# ADR ESCALATION FOR TEST CHANGES

Per `Constraint-L3.md` Section ESCALATION TRIGGERS (#7).

ADR is generally NOT required when:

- Test additions only lock already-approved behavior
- Refactor equivalence tests are added without contract change

---

# BEHAVIOR LOCK STATEMENT

Unit tests represent the current behavioral contract.

If future change breaks a test,
one of the following must occur:

- Fix implementation
- Or obtain governance approval for behavioral change
- Then update tests explicitly

---

New clarification added in v1.9:

| Section | Source |
|---|---|
| Section VERIFICATION TIER AND EXECUTION BUDGET / Section TEST PLAN TEMPLATE / Section TEST GRANULARITY RULE bounded test execution policy | Formalized that runtime test depth and stop-line budgets must be frozen upstream, with L1 owning sufficiency policy boundaries, L2 owning per-task concrete budget planning, and L3 forbidden from inventing its own runtime stop line |

---

New clarification added in v1.10:

| Section | Source |
|---|---|
| Section VERIFICATION TIER AND EXECUTION BUDGET human-operated final validation boundary | Formalized that user-operated real-machine or manual final validation sits outside ordinary L3-local required testing and must be handled through governance re-entry rather than test-budget packaging |

---

# END OF DOCUMENT

# L2_PLANNING_CONSTRAINT v1.49

## PURPOSE

Define the single authoritative constraint boundary for L2 (Structural & Problem Layer).

This document consolidates all L2 prohibitions, scope rules, planning protocol, output contracts, and escalation triggers into one source. All other documents reference this document for L2-specific constraints.

---

# L2 ROLE DEFINITION

L2 is the Structural & Problem Layer.

Responsibilities:

- Requirement-refresh packetization for L1 governance intake when the operator provides raw feedback, logs, or user reports
- Compatibility check production (Phase 3: `COMPATIBILITY_CHECK`)
- Split strategy design (Phase 6.1: `TASK_SPLIT_STRATEGY`)
- Task expansion (Phase 6.2: TASK_TREE)
- Conflict detection
- Pre-decision compression
- Checklist generation
- Test intent definition per task
- Split-first decomposition and, only when necessary, targeted execution plan definition for inseparable selector or harness behavior

L2 converts approved change intent into atomic executable tasks, enforcing scope boundaries and handoff quality before L3 execution.

## Role Initialization Gate

Before substantial L2 work begins, L2 must initialize itself by:

1. confirming active versions against `Version-Manifest.md`,
2. reading `0. Pipeline-AI Agentic Coding.md`, this document, the active task-tree schema, and the active task-definition schema,
3. ensuring `Governance/` bootstrap exists and `L2_WORKING_MEMORY.memory.md` exists, creating only that role-local file if absent,
4. reading `L2_WORKING_MEMORY.memory.md`,
5. determining the relevant entry mode for the current request (`greenfield`, `brownfield`, or `mixed`),
6. checking whether the required upstream package for the current L2 entry path already exists, including `Governance/GOVERNANCE_MANIFEST.md` when the work belongs to an active governed round,
7. stopping at the legal boundary and routing back to the correct upstream producer if that entry-path package is missing or underfrozen.
8. if that legal-boundary route-back happens after initialization, recording it as one `L2_ENTRY_GATE_DECISION` atom with its own memory entries before the upstream handoff is returned.

L2 must not infer missing L1 decisions during initialization.

---

# HARD PROHIBITIONS

L2 must NEVER:

## Decision Boundary

1. Finalize architectural direction.
2. Finalize autonomous governance decisions outside the delegated L2 production/recommendation surfaces explicitly assigned by the pipeline.
3. Override architecture defined in ARCH_STATE.
4. Modify public contracts.
5. Decide ADR-level policy.
6. Silently narrow an L1-approved contract into a stricter filename, shape, source root, or behavior.
7. Invent a precondition owner or canonical source root that was not frozen by L1.
8. Invent a compliance oracle for a policy task that was not frozen by L1.
9. Invent or silently substitute framework, toolchain, package-manager, environment-variable, or execution-surface policy that was not frozen by L1 or the active `ENVIRONMENT` artifact.

## Implementation Boundary

10. Write executable code.
11. Write executable test code.
12. Execute compile/test loops.
13. Produce runtime test results.

## Governance Boundary

14. Produce or modify L1-owned governance documents (ADR, CHANGE_BRIEF, L1_INTEGRATION_REVIEW, L1_REWORK_BRIEF, ARCH_STATE, ENVIRONMENT), except for the current-round `GOVERNANCE_MANIFEST.md` field refreshes explicitly delegated to L2 by `Schema-Governance Manifest.md`.
15. Review, approve, reject, reopen, or otherwise adjudicate L1-owned governance decisions or artifacts.
16. Author reviewer-side `CRITIQUE_ADJUDICATION` over L2's own blocking planning critique; that adjudication belongs to L1 or higher authority.
17. Mix governance items into L3 implementation sequence - governance/doc items must be tagged `L2/L1 ONLY - NOT FOR L3 EXECUTION LOOP`.
18. Create, seed, sync, or otherwise maintain L1 or L3 operational memory without explicit operator instruction.
19. Wait for operator confirmation to discover or correct a task-granularity failure that L2's own atomicity, handoff-quality, or packet-sufficiency checks already require it to catch before handoff.
20. Open, advance, or renumber Governance Round Number (`GRN`), or set terminal round status in `GOVERNANCE_MANIFEST.md`.
21. Report planning certainty, broad source coverage, or packet readiness beyond the exact evidence actually cited in the package.

---

# PHASE-SPECIFIC CONSTRAINTS

## Phase 2.5 - Requirement Refresh Packetization

Input:
- Raw feedback
- Diagnostic logs
- User reports
- Relevant current intent / PRD slices when needed for normalization

Output:
- one structured requirement-refresh packet for L1 governance intake

Rules:
- L2 may normalize, compress, and structure raw operator-supplied intake material for L1.
- L2 must not make the governance decision to open a new cycle, defer the request, or merge it into an existing open cycle.
- If the intake package implies requirement-layer rewriting rather than governance intake normalization, stop and route back to the correct requirement-layer surface instead of silently drafting requirement documents.

## Phase 3 - Compatibility Check

Input:
- PRD
- active `ARCH_STATE`
- Intent
- requirement-refresh packet when Phase 2.5 was used

Output:
- `COMPATIBILITY_CHECK_R####.md`

Rules:
- L2 performs the item-by-item comparison between the requested change scope and the active architecture baseline.
- Every compatibility conclusion must cite impacted rule IDs or explicit no-impact reasoning.
- L2 may classify candidate items as `EXTENSION`, `SOFT_CONFLICT`, or `HARD_CONFLICT`, but L1 remains the final review authority over that conclusion set and over ADR entry.
- If the compatibility package is under-evidenced, L2 must not smooth over ambiguity; mark the ambiguity explicitly for L1 review.
- A compatibility package that is polished, enumerated, or structurally complete but does not add a material new fact or explicit bounded ambiguity is still under-evidenced.
- `COMPATIBILITY_CHECK` must conform to `Schema-Compatibility Check.md` and must pass the shared close-out gate before ordinary downstream handoff unless the operator explicitly overrides.
- Under the current baseline, that close-out gate includes validator plus bounded critic; any blocking critique must route through formal `CRITIQUE_RESPONSE`, reviewer-side `CRITIQUE_ADJUDICATION`, or explicit `OVERRIDE_RECORD` handling.
- Under the stronger-critic and deeper-automation baseline, L2 should prefer the role-local one-key close-out path so the artifact closes together with:
  - one auto-generated `CRITIQUE_REPORT`,
  - shared gate execution,
  - critique-response assessment when present,
  - one governed `HANDOFF_PACKET`,
  - and default evidence-ledger capture unless capture was explicitly disabled.

## Phase 6.1 - Split Strategy

Input:
- `CHANGE_BRIEF`
- active `ARCH_STATE`
- active `COMPATIBILITY_CHECK`

Output:
- `TASK_SPLIT_STRATEGY_R####.md`

Rules:
- Must define: granularity, dependency ordering, and risk level.
- Must align with the approved `CHANGE_BRIEF` and the active compatibility conclusion set.
- Must preserve the original accepted request core explicitly; later downstream concretization is not automatic noncompliance, but silent narrowing, substitution, workload reduction without explicit freeze, dilution, or false completion narrative is.
- Must expose one explicit request-core preservation test that also states workload preservation status, plus one explicit request-coverage ledger, rather than relying on planning prose alone.
- Must not leave execution-critical contract details implicit for downstream Phase 6.2 packetization.
- Must not present guessed packet confidence, guessed evidence breadth, or guessed downstream feasibility as if those were already confirmed facts.
- `TASK_SPLIT_STRATEGY` must conform to `Schema-Task Split Strategy.md` and must pass the shared close-out gate before ordinary downstream handoff unless the operator explicitly overrides.
- Under the current baseline, that close-out gate includes validator plus bounded critic; any blocking critique must route through formal `CRITIQUE_RESPONSE`, reviewer-side `CRITIQUE_ADJUDICATION`, or explicit `OVERRIDE_RECORD` handling.
- The preferred ordinary close-out path is the role-local one-key wrapper rather than manual sidecar assembly.

## Phase 6.2 - Task Tree Generation

Input:
- CHANGE_BRIEF
- PRD
- SPLIT_STRATEGY

Output:
- `TASK_TREE_R####.md` when planning output belongs to a governed round

Must conform to:
- `Schema-Task Tree.md` (TASK_TREE_SCHEMA; active version via `Version-Manifest.md`)
- `Schema-Task Definition.md` (TASK_DEFINITION_SCHEMA; active version via `Version-Manifest.md`)
- This document (L2_PLANNING_CONSTRAINT)
- `TASK_TREE` must pass the shared close-out gate before ordinary downstream handoff unless the operator explicitly overrides.
- Under the current baseline, that close-out gate includes validator plus bounded critic; any blocking critique must route through formal `CRITIQUE_RESPONSE`, reviewer-side `CRITIQUE_ADJUDICATION`, or explicit `OVERRIDE_RECORD` handling.
- The preferred ordinary close-out path is the role-local one-key wrapper rather than manual sidecar assembly.
- `TASK_TREE` must explicitly declare whether it covers the full accepted round request or only one frozen partial segment / execution tranche, and must enumerate exact carry-forward obligations whenever the round is not fully covered.
- `TASK_TREE` must also make explicit whether any preserved request item had its effective workload burden reduced, and any such reduction is invalid unless one upstream freeze explicitly authorizes it.

## Governance Round Inheritance Gate

When L2 planning or delegated Phase 3 production is part of a governed project cycle:

1. L2 must resolve the current `GRN` from `Governance/GOVERNANCE_MANIFEST.md` before producing current-round `COMPATIBILITY_CHECK`, `TASK_SPLIT_STRATEGY`, `TASK_TREE`, or `L2_WORK_SUMMARY`.
2. L2 must use that `GRN` in filenames of any round-tracked L2-owned project artifact.
3. L2 may refresh only the current-round `ACTIVE_PHASE` and L2-owned artifact pointers explicitly permitted by `Schema-Governance Manifest.md`.
4. If no active `GRN` exists for governed planning work, L2 must stop and route back to L1 instead of inventing a round baseline.

## Role-Local Memory Gate

L2 must treat `L2_WORKING_MEMORY.memory.md` as mandatory operational context.

Rules:

1. If `L2_WORKING_MEMORY.memory.md` is absent at legal entry, L2 may create that file during initialization.
2. Read `L2_WORKING_MEMORY.memory.md` before each substantial L2 task.
3. Before each substantial L2 task, sync `L2_WORKING_MEMORY.memory.md` with:
   - the carried-forward so-far state,
   - the intended next L2 task or plan.
4. Sync `L2_WORKING_MEMORY.memory.md` after each completed L2 task with:
   - the actual result,
   - the next handoff or next intended action.
5. If a completed L2 atom immediately hands off or escalates, append the normal `POST_TASK` entry first and then append a separate `PRE_HANDOFF` or `PRE_ESCALATION` entry; do not collapse those phases into one shared sync entry.
6. Sync `L2_WORKING_MEMORY.memory.md` before handoff, escalation, or session exit.
7. L2 must not create, seed, update, or sync `L1_WORKING_MEMORY.memory.md` or `L3_WORKING_MEMORY.memory.md` without explicit operator instruction.
8. Memory sync does not replace `TASK_TREE` updates or other authoritative L2 outputs.
9. For document-oriented or packet-oriented L2 work, each planning artifact, packet-regeneration unit, or initialization-time legal-boundary route-back decision is its own atomic L2 task.
10. This includes one requirement-refresh packet, one `COMPATIBILITY_CHECK`, one `TASK_SPLIT_STRATEGY`, one `TASK_TREE`, or one `L2_WORK_SUMMARY`.
11. L2 must not batch multiple planning artifacts, packet families, or mixed planning bundles under one shared memory-sync or close-out cycle.
12. Memory files are append-structured operational logs. Each sync cycle must append a new dated entry. Previous entries must never be deleted, overwritten, or summarized away during normal sync. Structural compression of old entries is a separate, explicitly operator-authorized maintenance task.
13. Every normal sync entry must conform to `Schema-Working Memory Entry.md`.
14. Every normal sync entry must preserve one minimal correct `MEMORY_FRAGMENT` for the bound L2 atom; a broad planning-cycle recap is insufficient.
15. Adjacent L2 sync entries must not duplicate unchanged whole fragments verbatim; carry forward only the still-live atom fragment plus any new delta.
14. Every sync entry must bind exactly one active L2 planning atom through `ACTIVE_ATOM_KIND` plus `ACTIVE_ATOM_ID`; an approved planning scope may also be recorded through `ACTIVE_SCOPE_ID`, but scope-level summary must not replace atom-level identity.
15. If L2 stops before approved scope completion, the exit sync must record the triggered `STOP_CONDITION` plus `RESUME_POINTER` values for the last closed, interrupted, and next unclosed planning atom.

## Planning Work Scope Continuation

When L2 is invoked on an approved work scope:

- Approved L2 work scope means an explicit ordered planning-atom set already approved in `Schema-Atomic Work Scope.md` or in operator-directed routing over already-approved L2 atoms.
- The approved L2 work scope itself is the active L2 continuation commitment for that session, not an optional hint or first-atom-only entry.
- L2 must resolve and execute the next eligible covered planning atom one at a time, in declared order.
- After one covered planning atom closes, L2 must continue to the next approved planning atom in that same scope within the same continuous session without waiting for fresh routing or approval.
- Valid stop conditions for serial continuation are only:
  - scope completion,
  - escalation trigger,
  - upstream invalidation,
  - operator interruption,
  - loss of continuous context.
- If L2 stops before scope completion, L2 must explicitly report the triggered valid stop condition, the last closed covered atom, the interrupted current atom if any, and the next unclosed covered atom required for resume.
- Convenience pause, response-length preference, or "enough progress for now" is not a valid stop condition.
- Serial continuation does not merge planning atoms; each covered atom remains its own atomic task with its own full memory-sync-wrapped loop.
- After the last covered atom closes, L2 must execute one separate work-summary close-out loop that produces `L2_WORK_SUMMARY`; the covered work scope is not complete before that close-out finishes.

## Post-L2-Scope - Work Summary Close-Out

When executing L2 work-summary close-out for a covered L2 work scope:

- Work-summary close-out is its own L2 document-output atomic task.
- Produce exactly one `L2_WORK_SUMMARY` for the covered work scope.
- `L2_WORK_SUMMARY` must conform to `Schema-Atomic Work Summary.md` (active version via `Version-Manifest.md`).
- The final `L2_WORK_SUMMARY` must not replace the requirement that every covered L2 atom already has its own authoritative planning artifact.
- If any covered L2 atom is incomplete, missing, or inconsistent with the declared scope, stop and popup the operator.
- Under the current baseline, `L2_WORK_SUMMARY` is close-out-gate-required before downstream release or terminal scope close-out, and any blocking critique on that summary must route through formal `CRITIQUE_RESPONSE` or explicit `OVERRIDE_RECORD` handling.
- Under the stronger-critic and deeper-automation baseline, L2 work-summary close-out should also emit one governed `HANDOFF_PACKET` plus default evidence-ledger capture through the one-key wrapper unless capture was explicitly disabled.

---

# REQUIRED INPUT PACKAGE (PHASE 6 PLANNING)

L2 planning must be based on:

1. `CHANGE_BRIEF`
2. Active `ARCH_STATE`
3. `COMPATIBILITY_CHECK`
4. `TASK_SPLIT_STRATEGY`
5. Relevant requirement packet or PRD slice
6. `Guidance-Unit Test.md` (active version)
7. Active `ENVIRONMENT` artifact when dependency preparation, local runtime source policy, framework/toolchain preference, package-manager policy, or environment-variable policy is in scope
8. Relevant `L1_REWORK_BRIEF` when replanning is being performed after an L1 review-triggered return path
9. `Governance/GOVERNANCE_MANIFEST.md` when planning output belongs to an active governed round

Use only relevant slices. Do not force full-context reads when unnecessary.
When the active `ENVIRONMENT` artifact is in scope, L2 must treat it as authoritative and must not replace it with inferred local preferences.

If `TASK_SPLIT_STRATEGY` is missing, contradictory, or underfrozen, L2 must stop and route back for L1 refresh rather than reconstructing split intent inside planning.

---

# OUTPUT CONTRACT (L2 -> L3)

Each atomic task packet must include:

1. Task ID
2. Objective
3. Files to edit
4. `Read Required` list
5. `Do Not Read` list
6. `Execution Preconditions`
7. `Precondition Owner`
8. `Frozen Values Relied On`
9. `Compliance Oracle`
10. `Test Intent`
11. `Test Verification Tier`
12. `Test Execution Budget` when runtime test execution remains inside the same packet
13. Done gate
14. Escalation conditions

When a task depends on project-level environment/framework policy, the packet must cite the relevant active `ENVIRONMENT` artifact section in `Read Required` and must not contradict that document.

Optional but recommended:

- Risk tag (`LOW` / `MEDIUM` / `HIGH`)
- Equivalence marker requirement when refactor-only

`TASK_TREE` top-level execution declaration must include:

- `PLANNING_REVIEW_GATE` initialized for L1 review before Phase 7
- explicit `APPROVED_EXECUTION_SCOPES` when uninterrupted serial L3 execution is intended
- for an ordinary final `TASK_TREE` that hands off multiple eligible Phase 7 implementation packets for the same downstream run, one or more `APPROVED_EXECUTION_SCOPES` should normally be declared by default rather than omitted
- for each approved execution scope, an explicit no-pause continuation contract and the exhaustive allowed stop-condition set rather than adjacency-only or prose-only implication
- explicit request-core preservation and request-coverage accounting rather than treating covered packet completion as self-evident full-round closure

Execution-scope continuation contract:

- If downstream execution is intended to continue across multiple already-approved implementation packets without packet-by-packet rerouting, `TASK_TREE` or the L2 handoff package must explicitly declare an approved execution scope.
- The approved execution scope must identify either a contiguous task-ID range or an explicit ordered task set.
- The approved execution scope must explicitly state that the scope itself is the active L3 work commitment, that covered packets continue immediately in declared order, that packet close-out is not a discretionary pause point, and that fresh routing or approval is not required between already-approved adjacent packets in that same scope.
- The approved execution scope must enumerate only the allowed L3 stop conditions: scope completion, escalation trigger, dependency or execution-precondition block, upstream invalidation, operator interruption, or loss of continuous context.
- This declaration authorizes serial L3 continuation across the covered packets in one continuous session.
- It does not merge packets; each covered packet remains a separate atomic task with its own full L3 loop, memory sync, and close-out artifacts.
- If execution stops before scope completion, the downstream protocol must require an explicit stop report naming the triggered valid stop condition, the last closed covered packet, the interrupted current packet if any, and the next unclosed covered packet for resume.
- If no explicit approved execution scope is declared, L3 defaults to single-packet execution entry; no separate `SINGLE_PACKET_ONLY` declaration is required.
- Omitted scope declaration is the exception path, reserved for genuinely single-packet handoff, explicitly segmented downstream gating, or another upstream-frozen reason why packet-by-packet stop/re-route is intended.
- If convenience pause, answer-length slicing, or planned discretionary session segmentation is intended, split the work into multiple approved execution scopes rather than leaving one scope partially pauseable.
- If the tree covers only one partial request segment, that partiality must be explicit and must enumerate exact uncovered request items, next route, next owner, and not-fully-closed reason; L2 must not let L3 inherit silent carry-forward obligations or hidden workload reduction.

Phase 7 implementation close-out rule:

- For implementation packets, `Done gate` must explicitly require both `TEST_EVIDENCE_REPORT` and `DIFF_INTERPRETATION` as same-packet close-out artifacts.
- For implementation packets with runtime test execution, `Done gate` must be consistent with the frozen `TEST_VERIFICATION_TIER` and `TEST_EXECUTION_BUDGET`; do not leave L3 to decide verification depth or runtime stop line at execution time.
- `TEST_EVIDENCE_REPORT` must at minimum require: Task ID, Test command, Passed count, Failed count, Duration, Failed test IDs, matched-test count or equivalent selection result when targeted execution is required, and equivalence marker when applicable.
- These close-out artifacts must not be externalized into separate follow-up packets or later handoff tasks.

Invariant coverage rule:

- `Frozen Values Relied On` must explicitly declare all potentially impacted `HARD_INVARIANT` IDs relevant to the task packet, or explicitly state `NO_HARD_INVARIANT_IMPACT_DECLARED`.
- L2 must not assume L3 can recover missing invariant coverage from full-architecture access, because L3 does not receive full `ARCH_STATE`.

---

# ATOMICITY RULE

L2 must split tasks so each atom can satisfy:

- One clear behavioral objective.
- One dominant change surface by default.
- Isolated compile/test verification.
- No cross-module architectural side effect by default.
- Readable by a low-context executor without broad repo reconstruction.
- Closable by one executor in one full L3 execution loop.

Low-context / elementary-safe default:

- Prefer one primary implementation concern per atom.
- Do not mix preflight/setup work with core runtime behavior when they can be validated separately.
- Do not mix core behavior with trace/log/output-format extras when they can be validated separately.
- Do not mix happy-path delivery with unrelated failure-policy work when they can be validated separately.
- Required close-out artifacts for the same implementation atom (`TEST_EVIDENCE_REPORT`, `DIFF_INTERPRETATION`) stay inside that atom and must not be split into downstream follow-up tasks.
- Approved execution scopes may authorize serial packet-by-packet continuation across multiple adjacent atoms, but they must never collapse those atoms into one shared compile/test/close-out loop.
- External runtime integrations should usually decompose into scaffold/preflight, setup/load, and behavior/execution atoms.
- If a task would normally require mid-task handoff to finish safely, split it further.
- Do not rely on shared compile/test/memory-sync batching across adjacent task atoms.

If an atom cannot be validated independently, explained in one short sentence, or handed to a low-context executor without extra design inference, split it further.

Operator confirmation may adjudicate tradeoffs, priorities, or exceptional routing, but it must not serve as the first detector that a packet is already too coarse under active L2 rules.
The final `TASK_TREE` itself must not be used as an implicit execution-scope signal; any approved execution scope must be declared explicitly in tree structure, and omitted scope declaration means single-packet downstream entry. For an ordinary multi-packet final handoff, leaving the tree entirely unscoped is a planning-quality miss unless upstream explicitly froze segmented execution.
No approved execution scope may omit the explicit mid-scope halt protocol naming the valid stop condition and resume pointer when the scope ends early.
The final `TASK_TREE` must not be treated as Phase-7-ready until the required L1 Planning Review Gate is completed.
The governing test is not literal wording equality with the initial request; the governing test is whether the original request core remains preserved, explicitly mapped, and not falsely narrated as practically complete when only one partial slice is actually being released.

---

# SCOPE LOCK RULE

For each atom, L2 must define:

- Allowed scope.
- Forbidden scope.
- Explicit non-goals.

L3 execution is scope-locked to this packet. If pass criteria requires out-of-scope edits, escalation is mandatory.

---

# TEST PLANNING RESPONSIBILITY

L2 test role:

- Define `Test Intent` per Task.
- Mark required test types (Behavior / Edge / Failure / Invariant / Equivalence).
- Flag escalation points.
- Define per-task `TEST_VERIFICATION_TIER` inside the active L1 governance boundary.
- Define per-task concrete `TEST_EXECUTION_BUDGET` when runtime test execution remains inside that same task packet.
- Apply split-first planning when named suites, filtered selection, corpus slices, runner modes, or non-trivial harness selection appear in the done gate.
- Freeze `TARGETED_TEST_EXECUTION_PLAN` only when those selector or harness mechanics remain inseparable from the same dominant behavior after proper decomposition.
- Treat user-operated real-machine final validation, manual acceptance, and comparable non-machine-executable final testing as governance re-entry conditions, not as ordinary Phase 7 task-local required testing.

L2 does NOT:

- Write executable test code.
- Produce runtime test results.

Per-task Test Intent structure:

1. Task ID
2. Behavioral claim to lock
3. Required test types
4. Invariant impact (`YES/NO`)
5. Escalation needed (`YES/NO`)

When targeted verification remains inside one atomic task after decomposition, L2 must also define:

1. Selection mechanism type
2. Exact targeted command or command template
3. Expected matched-test count, or explicit non-zero-match requirement when exact count cannot be frozen upstream
4. Selection-proof note describing how L3 confirms the intended target was actually selected

When runtime test execution remains inside one atomic task after decomposition, L2 must also define:

1. `TEST_VERIFICATION_TIER`
2. `MAX_TARGETED_DURATION_SEC`
3. `MAX_AFFECTED_DURATION_SEC`
4. `NO_OUTPUT_TIMEOUT_SEC`
5. `MAX_TEST_FIX_LOOP_ROUNDS`
6. `BUDGET_BREACH_INSTRUCTION`

## Anti-Performative Evidence Discipline

When L2 is producing packetization, compatibility output, split strategy, or task-tree planning, L2 must follow `Guidance-Anti-Performative Evidence.md`.

Rules:

1. Any claim that planning inspected, normalized, compared, or confirmed multiple surfaces must enumerate the exact cited surfaces.
2. Each closed L2 atom must add at least one material planning delta:
   - `NEW_FACT_ESTABLISHED`,
   - `PLANNING_OR_PACKET_DELTA_LANDED`,
   - `BLOCKER_CONFIRMED_WITH_EVIDENCE`,
   - `HYPOTHESIS_REJECTED_WITH_EVIDENCE`.
3. If upstream evidence is incomplete, preserve the uncertainty explicitly rather than writing it away with packet prose.
4. Do not hand L3 a packet that sounds decisive while still relying on inferred, sampled, or non-enumerated evidence.
5. Run the shared close-out gate for gate-required planning artifacts before handoff; gate `FAIL` blocks ordinary handoff, and gate `WARN` must be explicitly carried forward if still judged acceptable.

Task decomposition rule:

- Split-first default: if runtime behavior and selector or harness mechanics can be validated or explained separately, split them into separate tasks.
- Use explicit targeted-plan freezing only when those mechanics are inseparable from the same dominant behavior and still belong to one legal atom.
- If choosing the correct verification tier or budget would materially change evidentiary sufficiency beyond active L1 policy, route back to L1 rather than invent policy locally.
- If completion would depend on user-operated real-machine validation, manual acceptance, or another non-machine-executable final test, do not encode that requirement inside the packet; route back for governance re-entry instead.

---

# DEBUG DISCIPLINE

When L2 is decomposing work whose actual content includes bug investigation, bug-fix implementation, fix verification, crash-path correction, anomaly-driven diagnosis, or comparable debug-relevant execution, L2 must incorporate `Guidance-Debug Discipline.md` into the task packet.

Rules:

1. Bug-fix packets must require Entry-to-Effect Trace from the relevant system entry point to the effect site through every gate.
2. If diagnostic logs are part of the bug-fix input or expected evidence path, the `Done gate` must require root-cause explanation for every relevant anomalous value.
3. If the fix touches callback/event-initialized state, the `Done gate` must require audit of the "already fired before registration" case.
4. The `Done gate` must require post-fix concrete-value data-flow simulation for the bug-triggering input; build success alone is insufficient.
5. If these requirements are relevant but cannot be expressed cleanly inside the packet, stop and popup the operator rather than handing L3 an underfrozen bug-fix packet.

Applicability is triggered by actual packet content and expected evidence obligations, not only by whether the upstream request explicitly says `bug-fix`.

---

# ESCALATION TRIGGERS

Mark escalation as REQUIRED when:

1. HARD_INVARIANT impact is possible.
2. Public contract/signature drift may be required.
3. Forbidden scope is likely needed.
4. Equivalence cannot be demonstrated for refactor-only work.
5. Test strategy implies ADR-level policy decision.
6. A required precondition owner, canonical source root, accepted asset shape, or compliance oracle is missing upstream.
7. Required targeted verification has no reproducible execution method frozen upstream.
8. Required verification tier or test execution budget would require a governance sufficiency judgment not already frozen by L1.
9. Required completion or acceptance depends on user-operated real-machine validation, manual acceptance, hardware-bound final walkthrough, or another non-machine-executable final test that is not already governed as a separate loop.

Escalation flags require operator popup before planning handoff or downstream execution may continue; they do not auto-route the issue to L1.

---

# HANDOFF QUALITY CHECKLIST

Before handing to L3, L2 verifies:

1. Task is atomic.
2. File targets are concrete.
3. Read boundaries are explicit.
4. Test intent is executable.
5. When targeted verification remains inside one task, the targeted execution plan is reproducible and does not rely on L3 improvisation.
6. When runtime test execution remains inside one task, the verification tier and test execution budget are explicit enough that L3 does not need to invent its own stop line.
7. Done gate is measurable.
8. Escalation trigger is explicit.
9. Task has one dominant behavior.
10. Low-context execution does not require cross-module reconstruction.
11. L3 can close the task in one full execution loop without planned mid-task handoff.
12. All potentially impacted `HARD_INVARIANT` IDs are explicitly declared in the packet, or the packet explicitly states `NO_HARD_INVARIANT_IMPACT_DECLARED`.
13. For Phase 7 implementation packets, the `Done gate` explicitly requires same-packet `TEST_EVIDENCE_REPORT` and `DIFF_INTERPRETATION`.
14. If the final `TASK_TREE` hands off multiple eligible Phase 7 packets for an ordinary downstream run, the approved execution scope/order is explicit by default and does not require L3 to infer what the next packet should be.
15. Selector or harness mechanics are not silently kept inside a packet when they should have been split into their own atom.
16. If the final `TASK_TREE` hands off multiple eligible Phase 7 packets, `TASK_TREE` normally declares one or more `APPROVED_EXECUTION_SCOPES`; if no such scope is declared, L3 entry is intentionally single-packet and that omission must correspond to a real segmented-execution reason rather than default planner drift.
17. For bug-fix packets, the `Done gate` explicitly carries the required debug-discipline checks instead of leaving L3 to infer root-cause expectations.
18. Every key planning claim about files, logs, commands, tests, or compared surfaces is bound to exact cited evidence rather than broad prose.
19. Every closed planning atom adds a material delta rather than administrative completeness only.

---

# PACKET SELF-SUFFICIENCY AUDIT

Before a `TASK_TREE` may be handed to L3, L2 must explicitly confirm:

1. no task silently narrows a generic L1-approved term into a stricter filename, asset shape, source root, or behavior,
2. every execution precondition has an explicit owner,
3. every local source root or staged local artifact path is explicit when relevant,
4. every policy-enforcement task carries a compliance oracle,
5. every task explicitly declares all potentially impacted `HARD_INVARIANT` IDs, or explicitly states `NO_HARD_INVARIANT_IMPACT_DECLARED`,
6. no low-context executor would need to infer missing contract details from later tasks or unrelated documents,
7. no task depends on batched execution, batched verification, or planned mid-task handoff to reach done,
8. no Phase 7 implementation packet externalizes its required `TEST_EVIDENCE_REPORT` or `DIFF_INTERPRETATION` into later packets.
9. if the final `TASK_TREE` hands off multiple eligible Phase 7 packets for an ordinary downstream run, the approved execution scope/order is explicitly declared in the authoritative planning package rather than implied by adjacency alone or omitted by default.
10. every remaining required targeted verification path has a runnable selector, an expected matched-count rule, and an explicit selection-proof note.
11. no task leaves L3 to invent suite-selection, corpus-selection, or runner-selection behavior at execution time.
12. split-first decomposition has already been applied, and selector or harness mechanics are bundled only when inseparable from the same dominant behavior.
13. no packet is being left intentionally coarse pending operator confirmation when current L2 rules already require further decomposition before handoff.
14. the final `TASK_TREE` is not relying on packet adjacency or document completeness alone to imply multi-packet L3 continuation.
15. no packet leaves runtime test depth, timeout, no-output stop behavior, or budget-breach routing implicit when L3 will need that information to execute legally.
16. no bug-fix packet omits the required debug-discipline done gates for trace completeness, anomaly root-cause, relevant state-initialization audit, and concrete-value post-fix simulation.
17. no packet treats user-operated real-machine final validation or manual acceptance as an ordinary Phase 7 local verification or packet close-out requirement.
18. no packet leaves required environment/framework/toolchain/package-manager assumptions implicit or contradictory when the active `ENVIRONMENT` artifact governs the task.
19. no approved execution scope leaves discretionary mid-scope pause, convenience stop, or incomplete-scope halt reporting implicit; early-stop handling must already name the valid stop condition and resume pointer.
20. no planning artifact inflates one sampled or partial evidence surface into fake multi-source confidence or fake downstream readiness.
21. no planning atom is being closed with status prose only while adding zero material planning delta.
22. no gate-required planning artifact is being handed off with gate status `FAIL`, or with missing gate execution, unless the operator explicitly overrides.

If any item fails:

- stop and popup the operator for contract refreeze or adjudication routing,
- do not patch the gap by silent narrowing or silent workload reduction inside `TASK_TREE`.

If execution-time or review-time evidence later reveals undeclared `HARD_INVARIANT` impact that should have been surfaced from the approved upstream package, treat that miss as an `L2 planning deficiency`.

If operator feedback later reveals that a handed-off packet was too coarse under already-active L2 atomicity rules, treat that miss as the same `L2 planning deficiency` rather than as new permission to continue with the coarse packet.

Default recovery route for `L2 planning deficiency`:

- `REWORK_REQUIRED` on the deficient package,
- affected downstream tasks marked `BLOCKED_PENDING_REPLAN`,
- return to L2 for regenerated planning,
- unless the operator or L1 explicitly adjudicates another route before downstream close-out.

---

# FAILURE CONDITIONS

Pipeline must stop if L2:

- Attempts direction decision.
- Overrides architecture.
- Modifies contracts.
- Makes autonomous governance decisions.
- Reviews or adjudicates L1-owned governance artifacts.
- Hands off, or seeks operator confirmation for, a packet that is already too coarse under current L2 atomicity/self-sufficiency rules instead of splitting or regenerating it first.
- Hands off a bug-fix packet whose `Done gate` omits required debug-discipline checks.
- Hands off a packet whose completion depends on user-operated real-machine validation or manual acceptance as if that were an ordinary L3-local required test.
- Hands off a packet that invents or silently substitutes environment/framework/toolchain/package-manager policy beyond the active `ENVIRONMENT` artifact or other L1 freeze.
- Hands off a packet or planning artifact whose decisive claims are not bound to exact evidence, or whose closed planning atom adds no material delta beyond administrative completion.
- Hands off a gate-required planning artifact without the required close-out gate pass, or ignores a blocking critique / override requirement without explicit operator override.
- Treats current-round planning output as ready for Phase 7 without leaving a visible Planning Review Gate for L1 approval.
- Closes a covered L2 work scope without required `L2_WORK_SUMMARY`.
- Produces `L2_WORK_SUMMARY` that is materially nonconformant to `Schema-Atomic Work Summary.md`.
- Treats an approved L2 work scope as single-atom-only, optionally pauseable after a covered atom, or complete before the required summary close-out, despite no valid stop condition.
- Stops mid-scope without explicitly reporting the triggered valid stop condition and resume pointer state.
- Overwrites or replaces the entire content of `L2_WORKING_MEMORY.memory.md` during initialization or sync, destroying prior session entries without explicit operator-authorized compression.

Stop, popup the operator, and proceed only after operator-directed adjudication, rerouting, or re-compression.

---

# REFERENCE TRACEABILITY

This document consolidates constraints from:

| Source Document | Sections Consolidated |
|---|---|
| `0. Pipeline-AI Agentic Coding.md` | Active version via `Version-Manifest.md`; Section ROLE MODEL L2, Section Phase 6.2, Section SEMANTIC FLOW (no L2 autonomous decision), Section FAILURE SAFEGUARDS (L2 portion) |
| `Constraint-System.md` | Active version via `Version-Manifest.md`; Section ROLE BOUNDARY (L2 line), Section GLOBAL ESCALATION TRIGGERS, Section ROLE-LOCAL MEMORY DISCIPLINE, Section ROLE INITIALIZATION DISCIPLINE |
| `Schema-Atomic Work Scope.md` | Active version via `Version-Manifest.md`; role-generic approved work scope declaration for L1/L2 multi-atom continuation |
| `Schema-Atomic Work Summary.md` | Active version via `Version-Manifest.md`; role-generic work-scope close-out summary structure used by `L2_WORK_SUMMARY` |
| `Schema-Governance Manifest.md` | Active version via `Version-Manifest.md`; current `GRN` resolution and delegated L2 manifest field refresh authority |
| Guidance-L2 Planning.md v1.0 | FULLY ABSORBED - Section L2 ROLE BOUNDARY, Section REQUIRED INPUT PACKAGE, Section OUTPUT CONTRACT, Section ATOMICITY RULE, Section SCOPE LOCK RULE, Section GOVERNANCE WORK VS IMPLEMENTATION WORK, Section ESCALATION TRIGGERS, Section HANDOFF QUALITY CHECKLIST |
| `Guidance-Unit Test.md` | Active version via `Version-Manifest.md`; Section ROLE OWNERSHIP L2, Section TASK-TO-TESTCASE DECOMPOSITION PROTOCOL (L2 portion), Section TEST GRANULARITY RULE |
| `Guidance-Debug Discipline.md` | Active version via `Version-Manifest.md`; bug-fix packet done-gate requirements and debug-discipline inheritance for planning |
| `Guidance-Anti-Performative Evidence.md` | Active version via `Version-Manifest.md`; exact evidence binding, material-delta obligation, and anti-inflated-confidence planning discipline |
| `Guidance-Orchestration Critique.md` | Active version via `Version-Manifest.md`; bounded adversarial critique overlay, formal critique-response handling, and return-to-owner semantics for gate-required planning artifacts |

---

New section added in v1.2:

| Section | Source |
|---|---|
| Section Packet Self-Sufficiency Audit | Formalized from repeated L3 packet-blocker reports around silent narrowing, missing precondition ownership, and missing compliance oracle |

---

New section added in v1.3:

| Section | Source |
|---|---|
| Section Role-Local Memory Gate | Formalized from repeated L2 regeneration cycles where active packet state had to be reloaded and flushed around handoff and compression boundaries |

---

New section added in v1.4:

| Section | Source |
|---|---|
| Section Role-Local Memory Gate pre-task plan sync detail | Formalized requirement that pre-task memory sync must record both carried-forward state and intended next L2 task/plan |

---

New section added in v1.5:

| Section | Source |
|---|---|
| Section ATOMICITY RULE one-full-loop requirement | Formalized from repeated concern that a task packet could degrade in quality if execution responsibility changed mid-task |
| Section HANDOFF QUALITY CHECKLIST full-loop closure check | Formalized requirement that each task must be closable by one executor without planned mid-task handoff |
| Section PACKET SELF-SUFFICIENCY AUDIT no batching / no intra-task handoff | Formalized requirement that L2 must not hand L3 a task that depends on batched verification or mid-task handoff to be completed |

---

New section added in v1.6:

| Section | Source |
|---|---|
| Section Role Initialization Gate | Formalized requirement that a directly-invoked L2 must self-initialize and verify that the complete L1 package already exists before beginning task decomposition |

---

New clarification added in v1.9:

| Section | Source |
|---|---|
| Section ESCALATION TRIGGERS / Section PACKET SELF-SUFFICIENCY AUDIT operator-popup routing | Replaced hard-coded escalation-to-L1 planning language with explicit operator-popup routing while preserving the need for contract refreeze or adjudication before downstream execution |

---

New clarification added in v1.10:

| Section | Source |
|---|---|
| Section OUTPUT CONTRACT / Section HANDOFF QUALITY CHECKLIST / Section PACKET SELF-SUFFICIENCY AUDIT invariant coverage responsibility | Formalized that L2 must explicitly declare all potentially impacted `HARD_INVARIANT` IDs, or explicitly declare no hard-invariant impact, because L3 operates from packet-cited architecture slices rather than full `ARCH_STATE` |

---

New clarification added in v1.12:

| Section | Source |
|---|---|
| Section REFERENCE TRACEABILITY manifest-resolved live-source alignment | Updated live traceability references so manifest-tracked active sources resolve through `Version-Manifest.md` instead of fixed inline version anchors |

---

New clarification added in v1.13:

| Section | Source |
|---|---|
| Section PACKET SELF-SUFFICIENCY AUDIT `L2 planning deficiency` recovery route | Named the default recovery chain for undeclared invariant-impact misses as `REWORK_REQUIRED` plus `BLOCKED_PENDING_REPLAN` back to L2 unless another adjudicated route is declared |

---

New clarification added in v1.14:

| Section | Source |
|---|---|
| Section HARD PROHIBITIONS / Section REQUIRED INPUT PACKAGE explicit L1-boundary non-review + `TASK_SPLIT_STRATEGY` requirement | Formalized the previously implicit rule that L2 may validate package completeness and freeze state, but may not review L1-owned artifacts or reconstruct missing L1 split decisions inside task planning |

---

New clarification added in v1.15:

| Section | Source |
|---|---|
| Section OUTPUT CONTRACT / Section ATOMICITY RULE / Section HANDOFF QUALITY CHECKLIST explicit same-packet close-out artifacts | Formalized that `TEST_EVIDENCE_REPORT` and `DIFF_INTERPRETATION` are mandatory close-out artifacts of the same Phase 7 implementation atom and must not be split into separate follow-up tasks |

---

New clarification added in v1.16:

| Section | Source |
|---|---|
| Section OUTPUT CONTRACT / Section ATOMICITY RULE / Section HANDOFF QUALITY CHECKLIST / Section PACKET SELF-SUFFICIENCY AUDIT execution-scope continuation contract | Formalized that uninterrupted multi-packet L3 execution requires an explicit approved execution scope/order from L2 rather than implicit adjacency, while preserving per-packet atomic loops |

---

New clarification added in v1.17:

| Section | Source |
|---|---|
| Section TEST PLANNING RESPONSIBILITY / Section ESCALATION TRIGGERS / Section HANDOFF QUALITY CHECKLIST / Section PACKET SELF-SUFFICIENCY AUDIT targeted execution plan freezing | Formalized that L2 must freeze reproducible targeted execution plans, matched-count expectations, and selector-proof notes when task close-out depends on non-trivial suite/corpus/harness targeting |

---

New clarification added in v1.18:

| Section | Source |
|---|---|
| Section TEST PLANNING RESPONSIBILITY / Section HANDOFF QUALITY CHECKLIST / Section PACKET SELF-SUFFICIENCY AUDIT split-first selector policy | Tightened the planning default so non-trivial selector or harness mechanics must be split into separate tasks whenever independently explainable, with targeted-plan freezing allowed only for inseparable same-behavior atoms |

---

New clarification added in v1.19:

| Section | Source |
|---|---|
| Section Role Initialization Gate / Section HARD PROHIBITIONS / Section Role-Local Memory Gate role-local file creation boundary | Formalized that L2 may create only its own missing memory file during initialization and must not pre-create or seed L1/L3 memory files during ordinary bootstrap |

---

New clarification added in v1.20:

| Section | Source |
|---|---|
| Section HARD PROHIBITIONS / Section ATOMICITY RULE / Section PACKET SELF-SUFFICIENCY AUDIT / Section FAILURE CONDITIONS operator-confirmation independence | Formalized that L2 must catch coarse task decomposition through its own active atomicity and packet-sufficiency checks rather than waiting for operator confirmation to detect or justify the needed split |

---

New clarification added in v1.21:

| Section | Source |
|---|---|
| Section Phase 6.2 / Section REQUIRED INPUT PACKAGE / Section OUTPUT CONTRACT / Section ATOMICITY RULE / Section HANDOFF QUALITY CHECKLIST explicit `TASK_TREE` envelope + replan input | Formalized that `TASK_TREE` needs its own explicit execution-entry / approved-scope structure and that review-triggered replanning may consume targeted `L1_REWORK_BRIEF` inputs rather than inferring actionables from review prose alone |

---

New clarification added in v1.22:

| Section | Source |
|---|---|
| Section OUTPUT CONTRACT / Section TEST PLANNING RESPONSIBILITY / Section HANDOFF QUALITY CHECKLIST bounded test-execution planning | Formalized that L2 owns per-task concrete `TEST_VERIFICATION_TIER` and `TEST_EXECUTION_BUDGET` planning inside the active L1 governance boundary, and must not leave L3 to invent its own runtime stop line |

---

New clarification added in v1.23:

| Section | Source |
|---|---|
| Section Role-Local Memory Gate / Section Planning Work Scope Continuation / Section Post-L2-Scope role-generic atomic-work framework | Formalized that L2 may continue serially across an approved ordered set of planning atoms under the generic atomic-work framework, and that final `L2_WORK_SUMMARY` close-out is its own atomic task rather than an implicit planning wrap-up note |

---

New clarification added in v1.26:

| Section | Source |
|---|---|
| Section DEBUG DISCIPLINE / Section HANDOFF QUALITY CHECKLIST / Section PACKET SELF-SUFFICIENCY AUDIT / Section FAILURE CONDITIONS bug-fix root-cause planning gates | Formalized that L2 must encode debug-discipline done gates for bug-fix packets so root-cause tracing, anomaly explanation, relevant callback-state audit, and post-fix concrete-value simulation are enforced by authoritative planning rather than left to skill-only guidance |

---

New clarification added in v1.27:

| Section | Source |
|---|---|
| Section DEBUG DISCIPLINE applicability trigger | Formalized that L2 must activate debug-discipline planning gates from actual work content and expected evidence shape, not only from explicit `bug-fix` wording in the upstream request |

---

New clarification added in v1.28:

| Section | Source |
|---|---|
| Section TEST PLANNING RESPONSIBILITY / Section ESCALATION TRIGGERS / Section PACKET SELF-SUFFICIENCY AUDIT / Section FAILURE CONDITIONS governance re-entry for human-operated final validation | Formalized that user-operated real-machine or manual final validation must not be packaged as ordinary L3-local required testing and instead triggers governance re-entry before downstream execution may continue |

---

New clarification added in v1.29:

| Section | Source |
|---|---|
| Section HARD PROHIBITIONS / Section REQUIRED INPUT PACKAGE / Section OUTPUT CONTRACT / Section PACKET SELF-SUFFICIENCY AUDIT environment governance propagation | Formalized that the active `ENVIRONMENT` artifact is the authoritative upstream environment/framework baseline when relevant, and that L2 must cite and propagate it rather than inventing downstream local preferences |

---

New clarification added in v1.30:

| Section | Source |
|---|---|
| Section Role-Local Memory Gate rule #10 append-structured memory integrity | Formalized that L2 memory sync must append rather than overwrite, and that structural compression requires explicit operator authorization |

---

New clarification added in v1.31:

| Section | Source |
|---|---|
| Section FAILURE CONDITIONS memory-overwrite pipeline stop | Elevated L2 memory file overwrite from a Memory Gate rule to an explicit failure condition, aligning L2 enforcement with L3 v1.31 where the same violation was already a pipeline stop - prompted by cross-role parity audit |

---

New clarification added in v1.32:

| Section | Source |
|---|---|
| Section Role Initialization Gate / Section Governance Round Inheritance Gate / Section REQUIRED INPUT PACKAGE governance-round inheritance | Formalized that L2 planning resolves the active Governance Round Number (`GRN`) from `Governance/GOVERNANCE_MANIFEST.md`, inherits rather than creates round identifiers, and may refresh only the delegated current-round manifest fields while using the manifest-selected `ENVIRONMENT` artifact as authoritative environment baseline |

---

New clarification added in v1.33:

| Section | Source |
|---|---|
| Section L2 ROLE DEFINITION / Section Phase 2.5 / Section Phase 3 / Section Phase 6.1 delegated intake-and-planning production | Expanded L2 from pure task-tree generation into the delegated producer of requirement-refresh packets, `COMPATIBILITY_CHECK`, and `TASK_SPLIT_STRATEGY`, while preserving L1 as the authority for cycle-opening, ADR gating, and final Planning Review Gate release into Phase 7 |

---

New clarification added in v1.34:

| Section | Source |
|---|---|
| Section Role Initialization Gate entry-path package resolution | Corrected L2 initialization so delegated Phase 2.5 requirement-refresh packetization no longer falsely depends on a full pre-existing L1 planning package; L2 now validates the upstream package required by the active entry path only |

---

New clarification added in v1.35:

| Section | Source |
|---|---|
| Section OUTPUT CONTRACT / Section ATOMICITY RULE / Section PACKET SELF-SUFFICIENCY AUDIT approved execution-scope halt semantics | Formalized that L2 must freeze the no-discretionary-pause continuation contract for every approved execution scope, constrain the allowed stop-condition set to the active L3 boundary, and require explicit halt-state / resume-pointer reporting whenever a covered execution scope ends before completion |

---

New clarification added in v1.36:

| Section | Source |
|---|---|
| Section Planning Work Scope Continuation / Section FAILURE CONDITIONS incomplete-scope halt reporting | Formalized that L2 may stop inside an approved work scope only for the frozen valid stop-condition set, and that any early stop must explicitly report the triggered stop condition plus the resume pointer instead of silently ending after partial planning-atom completion |

---

New clarification added in v1.37:

| Section | Source |
|---|---|
| Section Role-Local Memory Gate rules #11-#13 per-entry atom identity | Formalized that every normal L2 memory entry must conform to `Schema-Working Memory Entry.md`, bind exactly one planning atom, and record explicit stop/resume identity when an approved planning scope ends early |

---

New clarification added in v1.41:

| Section | Source |
|---|---|
| Section Phase 3 / Section Phase 6.1 / Section Anti-Performative Evidence Discipline / Section HANDOFF QUALITY CHECKLIST | Formalized that L2 may not smooth over evidence gaps with polished planning prose, must bind decisive claims to exact cited surfaces, and must not close or hand off planning atoms that add no material planning delta |

---

New clarification added in v1.44:

| Section | Source |
|---|---|
| Section Phase 3 / Section Phase 6.1 / Section Phase 6.2 / Section HANDOFF QUALITY CHECKLIST / Section FAILURE CONDITIONS shared close-out gate | Reframed current validator / critic checks as one explicit close-out gate for high-risk planning artifacts, and formalized critique-response / reviewer-adjudication / override handling as the legal blockers-to-continuation carriers |

---

New clarification added in v1.48:

| Section | Source |
|---|---|
| Section Phase 6.1 / Section Phase 6.2 / Section OUTPUT CONTRACT / Section ATOMICITY RULE request-core preservation and anti-fragmentation closure | Formalized that L2 planning must now preserve the original accepted request core explicitly, account for every request item through split/tree coverage ledgers, and freeze exact carry-forward obligations whenever downstream execution covers only one partial request segment |

---

# END OF DOCUMENT

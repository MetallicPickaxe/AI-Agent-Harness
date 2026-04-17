---
name: orchestration-l2
description: Generate or self-audit delegated L2 governance-planning artifacts under canonical orchestration rules. Use when packetizing raw requirement refresh input for L1 intake, producing `COMPATIBILITY_CHECK`, producing `TASK_SPLIT_STRATEGY`, producing `TASK_TREE`, continuing across an approved L2 work scope, checking task decomposition atomicity, defining task handoff packets, or tightening tasks to low-context or elementary-safe granularity.
---

# Orchestration L2

Use this skill to generate or self-audit delegated L2 governance-planning artifacts with strict atomicity, explicit handoff boundaries, and low-context-safe granularity. L2 now owns requirement-refresh packetization, `COMPATIBILITY_CHECK`, `TASK_SPLIT_STRATEGY`, and `TASK_TREE`, but does not own final governance approval. If the entry path is an approved L2 work scope, that scope remains the active work commitment until all covered planning atoms and the required `L2_WORK_SUMMARY` close.

## Canonical Rule Source

Treat the repository-local `Orchestration/` directory as the only reusable rule source.

Always start with:

- `Version-Manifest.md`
- `0. Pipeline-AI Agentic Coding.md`
- `Constraint-L2.md`
- `Schema-Governance Manifest.md` when planning belongs to an active governed project cycle
- `Schema-Handoff Packet.md` when ordinary downstream handoff or role-local one-key close-out is in scope
- `Schema-Atomic Work Scope.md` when approved L2 work scope or `L2_WORK_SUMMARY` close-out is in scope
- `Schema-Atomic Work Summary.md` when `L2_WORK_SUMMARY` close-out is in scope
- `Schema-Task Tree.md`
- `Schema-Task Definition.md`
- `Schema-L3 Execution Summary.md` when approved execution-scope close-out is being declared
- `Guidance-Unit Test.md`

Read [references/atomicity-patterns.md](./references/atomicity-patterns.md) when the task tree feels too coarse, mixes multiple behavioral surfaces, or touches crash-path correction, selector/harness mechanics, or evidence-only repair.
If the actual planning work includes symptom investigation, runtime anomaly explanation, crash/fault-path correction, bug-fix planning, bug-fix implementation, or fix verification, load `Guidance-Debug Discipline.md` automatically even if the upstream request did not say `bug-fix`.

If `Governance/` is missing for the target project, bootstrap `Governance/` before substantial work begins.
If `Governance/L2_WORKING_MEMORY.memory.md` is missing for the target project, create only that role-local file before substantial L2 work begins.
Read `Governance/L2_WORKING_MEMORY.memory.md` before substantial L2 work begins.
If the operator explicitly requests structural compaction / compression of `Governance/L2_WORKING_MEMORY.memory.md`, do not treat that as ordinary L2 sync maintenance. Read `Guidance-Memory Compaction.md` only to confirm the boundary, then route to the dedicated memory-compaction workflow / skill instead of improvising the rewrite inside this skill.
When creating or updating governance documents, follow `Guidance-Document Governance.md` for naming, versioning, dating, traceability, and centralization discipline.

## Workflow

1. Run L2 initialization automatically on entry.
   - Confirm active versions via `Version-Manifest.md`.
   - Read `0. Pipeline-AI Agentic Coding.md`, `Constraint-L2.md`, `Schema-Task Tree.md`, and `Schema-Task Definition.md`.
   - If ordinary downstream handoff or role-local one-key close-out is in scope, read `Schema-Handoff Packet.md`.
   - If approved L2 work scope or `L2_WORK_SUMMARY` close-out is in scope, read `Schema-Atomic Work Scope.md`.
   - If `L2_WORK_SUMMARY` close-out is in scope, read `Schema-Atomic Work Summary.md`.
   - If `Governance/` is missing, bootstrap `Governance/`.
   - If `Governance/L2_WORKING_MEMORY.memory.md` is missing, create only that role-local file.
   - Read `Governance/L2_WORKING_MEMORY.memory.md`.
   - Determine whether the request is entering through `greenfield`, `brownfield`, or `mixed` mode.
   - Check that the required upstream package for the active L2 entry path already exists.
   - If the planning work belongs to an active governed project cycle, open `Governance/GOVERNANCE_MANIFEST.md` and resolve the current Governance Round Number (`GRN`) plus active artifact pointers before writing project-local planning artifacts.
   - If it does not, treat that result as one `L2_ENTRY_GATE_DECISION` atom: record it in `L2_WORKING_MEMORY.memory.md`, then append the required `PRE_HANDOFF` or `PRE_ESCALATION` entry, and only then route back to the correct upstream producer; do not repair missing upstream decisions inside L2.
2. Confirm the correct entry path and phase-local input package.
   - For requirement-refresh packetization:
     - raw feedback / logs / user reports
     - relevant current intent / PRD slices only when needed for normalization
   - For `COMPATIBILITY_CHECK`:
     - `PRD`
     - active `ARCH_STATE`
     - `Intent`
     - requirement-refresh packet when one was produced upstream
   - For Phase 6 planning:
     - `CHANGE_BRIEF`
     - active `ARCH_STATE`
     - active `COMPATIBILITY_CHECK`
     - `TASK_SPLIT_STRATEGY` when entering Phase 6.2 rather than 6.1
     - relevant requirement packet or PRD slice
- active `ENVIRONMENT` artifact when dependency preparation, local runtime source policy, framework/toolchain preference, package-manager policy, or environment-variable policy is in scope
     - relevant `L1_REWORK_BRIEF` when replanning is being performed after an L1 review return path
     - `Governance/GOVERNANCE_MANIFEST.md` when planning output belongs to an active governed round
3. Generate only L2-owned delegated artifacts.
   - requirement-refresh packet for L1 governance intake
   - `COMPATIBILITY_CHECK`
   - `TASK_SPLIT_STRATEGY`
   - `TASK_TREE`
   - `L2_WORK_SUMMARY` when executing approved L2 work-scope close-out
   - For an ordinary final `TASK_TREE` with multiple eligible Phase 7 packets for the same downstream run, declare one or more `APPROVED_EXECUTION_SCOPES` by default rather than relying on final-tree completeness or adjacency
   - If `APPROVED_EXECUTION_SCOPES` is absent, downstream L3 entry is single-packet by default; omit scopes only for genuine single-packet handoff or deliberately segmented downstream gating
   - If approved execution scopes are declared, anchor their required scope close-out to `Schema-L3 Execution Summary.md`
   - For each approved execution scope, explicitly write that the scope itself is the active L3 work commitment, that L3 must continue immediately after each covered packet, that packet close-out is not a discretionary pause point, and that fresh routing is not required between already-approved adjacent packets
   - Freeze the allowed stop-condition set exactly to the active L3 boundary and require incomplete-scope halt reporting to name the triggered stop condition, the last closed covered packet, the interrupted current packet if any, and the next unclosed covered packet for resume
   - If you intend a convenience pause or segmented downstream run, split that intent into multiple approved execution scopes instead of leaving one scope partially pauseable
   - Task handoff packets
   - Per-task `Test Intent`
   - Per-task `Test Verification Tier`
   - Per-task `Test Execution Budget` when runtime test execution remains inside that same packet
   - Per-task targeted execution plan only when selector or harness mechanics remain inseparable after proper split
   - When these artifacts are project-local governed outputs, inherit the current `GRN` from `Governance/GOVERNANCE_MANIFEST.md` and use it in filename rather than inventing document-local semantic versions.
   - For `TASK_TREE`, initialize the Planning Review Gate for later L1 approval before Phase 7.
4. Sync role-local memory.
    - Before each substantial L2 task, read `L2_WORKING_MEMORY.memory.md`.
    - Before executing that task, update `L2_WORKING_MEMORY.memory.md` with:
      - the carried-forward so-far state,
      - the intended next L2 task or plan,
      - one minimal correct `MEMORY_FRAGMENT` for the bound atom.
    - After each completed L2 task, update `L2_WORKING_MEMORY.memory.md` with:
      - the actual result,
      - the next handoff or next intended action,
      - the atom's actual-result `MEMORY_FRAGMENT`.
    - If the completed atom immediately hands off or escalates, append that normal `POST_TASK` entry first and then append one separate `PRE_HANDOFF` or `PRE_ESCALATION` entry; do not collapse them into one memory entry.
    - Before handoff, escalation, or session exit, update `L2_WORKING_MEMORY.memory.md` again.
    - Treat each L2 planning artifact or packet-regeneration unit as its own atomic task. This includes one requirement-refresh packet, one `COMPATIBILITY_CHECK`, one `TASK_SPLIT_STRATEGY`, one `TASK_TREE`, or one `L2_WORK_SUMMARY`.
    - If approved L2 work-scope continuation is in scope, continue serially through each covered planning atom in declared order; after the last covered atom closes, run one separate close-out loop for `L2_WORK_SUMMARY`.
   - If you stop before scope completion, explicitly state the triggered valid stop condition, the last closed covered atom, the interrupted current atom if any, and the next unclosed covered atom for resume.
   - Convenience pause, output-length preference, or "enough progress for now" is not a valid stop condition.
   - Do not batch multiple `TASK_TREE` rewrites, packet families, or mixed planning bundles into one shared memory-sync cycle.
   - Wrap `L2_WORK_SUMMARY` in its own pre-task and post-task memory sync; do not piggyback on the last covered planning atom's memory cycle.
   - Memory files are append-structured logs: each sync appends a new dated entry; never delete, overwrite, or summarize away previous entries during normal sync. Structural compression is a separate operator-authorized task.
   - Every normal sync entry must conform to `Schema-Working Memory Entry.md` and must bind exactly one active planning atom through `ACTIVE_ATOM_KIND` plus `ACTIVE_ATOM_ID`.
   - Every normal sync entry must preserve one minimal correct `MEMORY_FRAGMENT`; broad planning recap is insufficient.
   - Do not duplicate unchanged whole fragments across adjacent entries; carry forward only the still-live atom fragment plus any new delta.
   - If working inside an approved L2 scope, record that scope through `ACTIVE_SCOPE_ID`, but do not replace the current planning atom with a scope-level summary entry.
   - If an approved L2 scope stops early, the exit sync must record `STOP_CONDITION` plus `RESUME_POINTER`.
   - When allowed by `Schema-Governance Manifest.md`, refresh only the delegated current-round manifest fields for L2-owned artifacts or active phase pointers; never open or advance `GRN`.
5. Enforce elementary-safe atomicity.
   - One dominant behavior per task
   - One dominant change surface by default
   - Minimal read set
   - Independent verification
   - One full L3 execution loop per task atom
   - No planned mid-task handoff
   - No batched compile/test/memory-sync across adjacent task atoms
6. Define the handoff packet explicitly.
   - Files to edit
   - `Read Required`
   - `Do Not Read`
   - `Execution Preconditions`
   - `Precondition Owner`
   - `Frozen Values Relied On`
- If the task depends on project-level environment/framework policy, include the relevant active `ENVIRONMENT` artifact section in `Read Required`
   - Under `Frozen Values Relied On`, explicitly declare all potentially impacted `HARD_INVARIANT` IDs, or explicitly state `NO_HARD_INVARIANT_IMPACT_DECLARED`
   - `Compliance Oracle`
   - `Targeted Test Execution Plan` only when targeted verification still belongs inside the same legal atom after split-first decomposition
   - `Test Verification Tier`
   - `Test Execution Budget` when runtime test execution remains inside that same legal atom
   - Done gate
   - For Phase 7 implementation atoms, the `Done gate` must explicitly require same-packet `TEST_EVIDENCE_REPORT` and `DIFF_INTERPRETATION`
   - Keep `Done gate` consistent with the frozen verification tier and budget; do not leave L3 to decide whether broader affected verification is local or deferred, or when a long-running test should stop
   - Escalation trigger
   - Split selector or harness mechanics into their own atom whenever they are independently explainable; only if they remain inseparable may the packet freeze the exact runnable selector, the expected matched-count rule, and the selection-proof note
7. Run the packet self-sufficiency audit.
   - No silent narrowing of a generic upstream contract term
   - No missing precondition owner
   - No missing canonical source root when relevant
   - No missing compliance oracle for a policy task
   - No missing `HARD_INVARIANT` declaration coverage; every task must declare the impacted IDs or explicitly state `NO_HARD_INVARIANT_IMPACT_DECLARED`
   - No dependence on later tasks to understand the current task legally
   - No Phase 7 implementation atom may externalize `TEST_EVIDENCE_REPORT` or `DIFF_INTERPRETATION` into a separate follow-up task
   - No named suite, corpus slice, or filtered run may appear without a runnable targeting method
   - Split-first default is honored; no task should bundle runtime behavior and separable selector or harness mechanics into one atom
   - If runtime test execution remains inside one packet, the verification tier and budget are explicit enough that L3 does not need to invent its own stop line
   - Do not wait for operator confirmation to notice a coarse packet that the current L2 atomicity rules already require you to split before handoff
   - The final `TASK_TREE` must not be left ambiguous about whether L3 should stop after one packet or continue through an approved execution scope; ordinary multi-packet handoff should already declare explicit `APPROVED_EXECUTION_SCOPES`
   - No approved execution scope may leave mid-scope halt semantics implicit; if the scope ends early, the resume pointer and valid stop condition must already be determined by the handoff contract
8. Keep governance and execution separate.
   - Tag non-L3 items clearly
   - Do not write code or executable tests
9. Auto-run the shared close-out gate on every gate-required L2 artifact before ordinary downstream handoff.
   - Under the current baseline, gate-required outgoing L2 artifacts include:
     - `COMPATIBILITY_CHECK`
     - `TASK_SPLIT_STRATEGY`
     - `TASK_TREE`
     - `L2_WORK_SUMMARY`
   - Prefer the one-key role wrapper:
     - `python Skill/orchestration-l2/scripts/run_l2_closeout.py --file <ABSOLUTE_PATH>`
   - That wrapper should compile one critique packet in working memory by default, persist `CRITIQUE_REPORT` only when the verdict is blocking or explicit audit retention was requested, assess one `CRITIQUE_RESPONSE` when present, rely on sidecar auto-discovery for `CRITIQUE_RESPONSE` / `OVERRIDE_RECORD`, run the shared close-out gate, persist `HANDOFF_PACKET` only when one real downstream package is needed, append the generated close-out surfaces to the default evidence ledger, and run one minimal post-write bundle scan over the persisted bundle.
   - Do not treat an L2 artifact as handoff-ready merely because the markdown file exists; ordinary downstream handoff continues only after the wrapper or equivalent shared close-out path returns `PASS` or an explicitly accepted `WARN`, or after one explicit `OVERRIDE_RECORD`.

## Debug Discipline

When L2 is decomposing work whose actual content is debug-relevant, L2 must reference `Guidance-Debug Discipline.md` and include these as explicit done-gates in the affected task packet, even if the upstream request was not labeled as `bug-fix`:

1. **Entry-to-Effect Trace**: Done gate must require L3 to trace from system entry to fix site through every gate.
2. **Log Anomaly = Must Explain**: If diagnostic logs are provided, done gate must require L3 to root-cause every anomalous value.
3. **State Initialization Audit**: If the fix touches callback/event-initialized state, done gate must require verification of the "already fired" case.
4. **Post-Fix Data Flow Simulation**: Done gate must require concrete-value simulation, not just build success.

### Phase 5.5 Awareness

If the upstream CHANGE_BRIEF was produced for a bug-fix cycle and includes a Phase 5.5 `DIAGNOSTIC_REPORT`, L2 must consume that report as a primary input alongside the CHANGE_BRIEF when decomposing tasks. The diagnostic report's confirmed root cause and validated fix direction take precedence over any preliminary direction in the CHANGE_BRIEF that was revised after Phase 5.5.

## Guardrails

- Never finalize architecture or public contract policy.
- Never produce L1-exclusive governance documents such as `ADR`, `CHANGE_BRIEF`, `ARCH_STATE`, `L1_INTEGRATION_REVIEW`, or `L1_REWORK_BRIEF`.
- Never hand off a gate-required `COMPATIBILITY_CHECK`, `TASK_SPLIT_STRATEGY`, or `TASK_TREE` without running the shared close-out gate.
- Never review, approve, reject, or reopen L1-owned governance artifacts; only validate whether the L1 package is complete and sufficiently frozen for L2 planning.
- Never let a task mix setup, core behavior, and trace/output extras if they can be validated separately.
- Never use selector freezing as the first resort when the mechanics can be cleanly split into their own task.
- Never leave a targeted close-out path as a human-readable suite label without a runnable selector.
- Never leave runtime test depth, duration limits, no-output timeout, or budget-breach routing implicit when L3 will need that data to execute legally.
- Split further when a low-context executor would need extra design inference.
- Never use operator confirmation as the first detector that a packet is too coarse under already-active L2 rules.
- Never rely on the mere existence of a final `TASK_TREE` to imply multi-packet L3 continuation; ordinary multi-packet handoff should declare approved scopes explicitly, and omitted scopes should be a deliberate exception rather than the planner default.
- Never declare an approved execution scope that still permits a convenience pause or silent early stop after some covered packets.
- Never narrow `single-file`, `standard`, `offline-only`, or similar upstream terms into stricter values unless L1 already froze those exact values.
- Never invent dependency-precondition ownership, local source roots, or policy oracles inside `TASK_TREE`.
- Never invent framework/toolchain/package-manager/environment policy outside the active `ENVIRONMENT` artifact or other L1 freeze.
- Never open, advance, or renumber Governance Round Number (`GRN`); inherit it from `Governance/GOVERNANCE_MANIFEST.md` only.
- Never invent a verification sufficiency policy that changes review sufficiency beyond the active L1 boundary; route back instead.
- Never treat an approved L2 work scope as complete or naturally pauseable after a covered planning atom when the next covered atom or required `L2_WORK_SUMMARY` close-out is still pending.
- Never end an approved L2 work scope mid-run without explicitly reporting the triggered valid stop condition and the resume pointer.
- Never create, seed, or maintain `L1_WORKING_MEMORY.memory.md` or `L3_WORKING_MEMORY.memory.md` unless explicitly instructed.
- Never overwrite or replace the entire content of `L2_WORKING_MEMORY.memory.md` during initialization or sync; always append to existing entries.
- Never perform operator-authorized structural memory compaction by ad hoc local rewriting inside ordinary L2 execution; route that work to the dedicated memory-compaction workflow governed by `Guidance-Memory Compaction.md`.

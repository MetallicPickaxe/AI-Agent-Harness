# SYSTEM_CONSTRAINT v1.64

## PURPOSE

Define non-negotiable, system-level constraints for AI-driven evolution.

This document governs boundary safety and review discipline.
It does not define project task packets.

---

# GLOBAL HARD CONSTRAINTS

1. No silent architectural change.
2. No implicit public contract modification.
3. No out-of-scope change without explicit escalation.
4. No test rewrite to mask incorrect behavior.
5. No integration close-out without L1 review decision.
6. No silent narrowing, substitution, workload reduction without explicit freeze, deferral, or false-completion narrative against the accepted round request core.

---

# ROLE BOUNDARY CONSTRAINTS

- L1: Full constraint boundary defined in `Constraint-L1.md`.
- L2: Full constraint boundary defined in `Constraint-L2.md`.
- L3: Full constraint boundary defined in `Constraint-L3.md`.

No role may override its boundary.

---

# CROSS-CUTTING DISCIPLINE INHERITANCE

`Guidance-Debug Discipline.md` is a system-level mandatory discipline for code-level debugging work.

Rules:

1. Any current or future role that performs code-level bug investigation, bug-fix implementation, fix verification, fix-adequacy review, or bug-fix task decomposition must treat `Guidance-Debug Discipline.md` as part of its effective boundary.
2. This inheritance applies regardless of whether the active role is `L1`, `L2`, `L3`, an operator-designated administrative/meta-governance role, or a future role added later.
3. Role-specific constraint documents may tighten this discipline for that role, but must not weaken or omit it when that role touches debug work.
4. When a new role, role template, or role-specific constraint document is introduced, it must explicitly reference this inherited debug discipline or explicitly state that the role does not perform code-level debug work.
5. Applicability is determined by actual work characteristics, observed evidence, and expected output obligations, not by operator wording, task labels, or a manual instruction to "turn on" debug discipline.
6. If debug-relevant work is discovered only after the role has already started, the role must activate this discipline immediately from that point forward and treat missing debug evidence as a blocker rather than an optional later add-on.

---

# SHARED CRITIC OVERLAY AUTHORITY

The shared critic is a bounded overlay role used for adversarial challenge of one target artifact before ordinary handoff or approval continues.

Rules:

1. The critic is not a new main semantic layer and does not replace `L3 -> L2 -> L1`.
2. The critic has no approval, implementation, or architecture authority.
3. The critic may read only the target artifact, its direct evidence surfaces, the target schema, and the target owner's role constraint unless a narrower challenge cannot be made without one additional bounded surface.
4. When the supported backend exists, the critic should begin from one compiled critique packet generated from the target artifact and use direct artifact rereads only to clarify exact challenge points.
5. The critic must output one `CRITIQUE_REPORT` rather than rewriting the target artifact in place.
6. If the critic verdict is `REWORK_REQUIRED`, the artifact returns first to the original owner role.
7. If the critic verdict is `ESCALATE`, ordinary flow stops and the operator or higher reviewer must adjudicate the conflict.
8. `NO_MATERIAL_OBJECTION` is not approval; it only means the bounded adversarial challenge did not establish a material objection within the inspected surface set.
9. `NON_BLOCKING_RISK` is not approval and not blocker clearance; it means one bounded critique pressure point remains live but may continue as explicit warning / carry-forward risk rather than forced owner rework.

---

# SHARED CLOSE-OUT GATE AUTHORITY

The shared close-out gate is the unified pre-handoff / pre-approval gate for artifact families marked gate-required by the active pipeline or role constraints.

Rules:

1. The close-out gate composes validator status, critic requirement when applicable, critique-response state when applicable, reviewer-side critique-adjudication state when applicable, and override state when present.
2. A gate-required artifact must not bypass this gate through ad hoc local prose, informal self-certification, or partial local checking.
3. `CRITIQUE_RESPONSE` is the formal owner-side carrier for accepting, rebutting, or escalating a blocking critique, but rebuttal alone does not clear ordinary continuation.
4. `CRITIQUE_ADJUDICATION` is the formal reviewer-side carrier for deciding whether one blocking critique is now cleared, may continue with explicit live risk, remains preserved, or still requires override.
5. `OVERRIDE_RECORD` is the explicit carrier for bypassing a blocking validator or critique result under higher authority.
6. If the close-out gate is blocking and no approved override or reviewer-side continuation adjudication exists, ordinary handoff or approval must stop.
7. Where the shared backend exists, role-local workflows should auto-run it immediately after writing a gate-required artifact and should prefer sidecar auto-discovery over ad hoc manual path assembly.
8. Where a role-local one-key close-out wrapper exists, roles should prefer that wrapper so the same close-out path compiles one critique packet in working memory by default, persists `CRITIQUE_REPORT` only when the verdict blocks ordinary flow or explicit audit retention was requested, assesses one `CRITIQUE_RESPONSE` where present, resolves one `CRITIQUE_ADJUDICATION` where present, appends generated close-out surfaces to the default evidence ledger, runs the shared gate, persists `HANDOFF_PACKET` only when one real downstream package is needed, and performs one minimal post-write bundle scan over the persisted bundle.
9. `L1_WORK_SUMMARY` and `L2_WORK_SUMMARY` are gate-required artifact families under the current anti-performative baseline.
10. `CRITIQUE_REPORT`, `CRITIQUE_RESPONSE`, `CRITIQUE_ADJUDICATION`, and `OVERRIDE_RECORD` are bound to one exact target-artifact fingerprint rather than to a loose filename-only target reference.
11. If the target artifact changes after a blocking critique, the old critique / response / override remain historical evidence but do not qualify as the live continuation carrier unless one reviewer-side `CRITIQUE_ADJUDICATION` or a fresh override explicitly binds that blocker to the named current fingerprint.
12. A critique-based override may bypass only the exact blocked signal or finding set it names; it must not be narrated as if the original fail disappeared.
13. The shared critic does not self-author `CRITIQUE_ADJUDICATION`; blocker clearance or live-risk continuation remains reviewer-owned rather than critic-owned.

---

# DEFAULT EVIDENCE LEDGER

When governed work captures evidence records automatically or semi-automatically and no stronger explicit carrier is frozen upstream, the default project-local append ledger is:

`Governance/EVIDENCE_RECORDS.jsonl`

Rules:

1. Validator-side and close-out-gate-side automatic evidence capture should append there by default.
2. Standalone JSON sidecars may still be emitted for transport or inspection, but they do not replace the project-local append ledger by default.
3. Silence about the ledger does not excuse missing durable capture when the active tool path already supports it.

---

# GOVERNANCE ROUND AUTHORITY

`Governance/GOVERNANCE_MANIFEST.md` is the fixed project-local authoritative pointer to the active Governance Round Number (`GRN`), active phase, active round-tracked governance artifacts, and round terminal status.

Rules:

1. Only `L1` or higher governance roles may create `GOVERNANCE_MANIFEST.md`, open a new `GRN`, advance `CURRENT_ROUND`, or set terminal round status.
2. `L2` and `L3` must inherit the current `GRN` from `GOVERNANCE_MANIFEST.md` and must not silently create ad hoc round identifiers.
3. When a role produces or refreshes a governed project-local artifact, it must update `GOVERNANCE_MANIFEST.md` if that role is permitted to refresh the affected pointer or phase field under `Schema-Governance Manifest.md`.
4. Other modules must resolve active project-governance state from `GOVERNANCE_MANIFEST.md` first; directory scanning is fallback only.

---

# ENVIRONMENT GOVERNANCE AUTHORITY

The active `ENVIRONMENT` artifact referenced by `Governance/GOVERNANCE_MANIFEST.md` is the authoritative project-local document for environment, framework, toolchain, package-manager, and execution-context preferences when such policy is intentionally frozen for a project.

Rules:

1. Only L1 or higher governance roles may create or modify the active `ENVIRONMENT` artifact.
2. Any current or future role that touches dependency preparation, local runtime source policy, framework or toolchain selection/use, package-manager assumptions, environment-variable policy, staged-artifact policy, or canonical execution-surface assumptions must treat the active `ENVIRONMENT` artifact as part of its effective boundary.
3. Applicability is determined by actual work characteristics, not by manual operator wording or task labels.
4. If such work requires durable project-level environment/framework policy and the active `ENVIRONMENT` artifact is missing, contradictory, or underfrozen, stop and popup the operator for L1-or-higher governance refresh instead of inventing a local preference.
5. Role-specific constraints may tighten how a role consumes the active `ENVIRONMENT` artifact, but must not authorize contradiction or silent substitution of frozen environment/framework policy.

---

# OPERATING MODEL CLARIFIERS

1. This constraint system is normative. The shared artifact validator is a mechanical compliance gate and never authorizes skipping a mandatory gate, memory sync, review requirement, or hard prohibition; validator pass does not substitute for role judgment, and validator fail blocks ordinary handoff or approval unless the operator explicitly overrides.
2. Where the active schema set exposes machine-readable evidence objects, evidence records, replayable verification packs, or the shared close-out gate, roles should prefer those stronger carriers and gates over prose-only retelling or local ad hoc self-certification; silence about a missing stronger carrier does not upgrade weak evidence into strong evidence.
2.5. Where the active backend exposes semi-compiled artifact output from structured input, high-risk handoff artifacts should prefer that path over freehand markdown retelling.
3. The current orchestration model assumes serialized execution of one active approved task/document atom per role loop unless a future parallel-execution protocol is explicitly adopted. This does not forbid one continuous role session from running multiple sequential loops across an already-approved ordered execution scope or task range; the prohibition is against concurrent or batched closure, not serial continuation across separately closed atoms.
4. The operator sits outside role-local constraint boundaries and may explicitly direct routing, adjudication, role switching, administrative-role assignment, or exceptional meta-governance handling. Within ordinary project operation, such direction does not dissolve the receiving role's boundary.
5. Same-agent role switching is not itself a boundary override. When an agent is re-invoked as another role, the newly active role must initialize, read its own memory, and continue only within its own boundary.
6. True boundary overrides or hard-constraint exceptions are exceptional meta-governance actions, not routine L1/L2/L3 project execution. When available, route such work to an operator-designated administrative role (for example `A1`); otherwise treat it as explicit operator-directed meta-governance and record it.
7. When operator direction changes normal orchestration flow or artifact validity, the receiving role must record it in the relevant artifact or working memory.
8. Loss of continuous role context is a forced sync/handoff boundary. Examples include session exit, context-window overflow, agent restart, thread reset, or comparable interruption.
9. After loss of continuous context, the interrupted atom remains incomplete. The role must re-initialize, re-read its own memory, and resume only through the documented restart path rather than by assumption.
10. Manifest-tracked orchestration-rule editing must occur only in quiescent mode. While `Pipeline`, `Constraint-*`, `Guidance-*`, `Schema-*`, `Rule-*`, or `Version-Manifest.md` are being modified as live canonical governance documents, no active worker-role execution loop may remain in flight under those rules.
11. After quiescent-mode rule editing closes, any later L1/L2/L3 execution must begin as a fresh initialized session against the updated manifest baseline. Runtime version-mismatch recovery is therefore intentionally out of scope under the current model.

---

# SUBSTANTIAL WORK THRESHOLD

For initialization gates, memory gates, bootstrap prerequisites, and role-entry checks, `substantial work` means any role-owned activity that can influence downstream execution, governance, routing, or artifact validity.

`Substantial work` includes:

1. reading a governance or execution artifact in order to make or confirm a role-owned judgment, plan, review result, routing decision, scope decision, contract decision, invariant assessment, test decision, or escalation decision,
2. producing, modifying, reviewing, routing, compressing, or regenerating any governance artifact, task packet, recon artifact, code artifact, test artifact, diff interpretation, review output, or report,
3. beginning recon, planning, implementation, testing, review, adjudication preparation, packet regeneration, or any other task/document execution loop,
4. any activity that starts or advances an atomic task, packet, document, or review-output loop,
5. any operator-facing answer that does more than quote existing rules and instead supplies new role-owned judgment, routing, approval, or rejection.

`Substantial work` does not include, by itself:

1. locating a file, path, line reference, or version string without making a role-owned judgment,
2. confirming whether a file, directory, or named document exists,
3. answering a standalone factual question about existing pipeline rules without producing or modifying artifacts and without adding new routing, review, scope, or approval judgment,
4. other purely clerical lookup that does not influence what the current role, another role, or the operator may do next.

Decision rule:

- If the activity can influence what the role does next, what another role may do next, whether an artifact is valid, or whether execution/governance may proceed, treat it as `substantial work`.
- When uncertain, treat the activity as `substantial work` and run the required initialization and memory steps first.

---

# ROLE-LOCAL MEMORY DISCIPLINE

Operational memory is role-local, not global.

Approved operational memory files are:

- `L1_WORKING_MEMORY.memory.md`
- `L2_WORKING_MEMORY.memory.md`
- `L3_WORKING_MEMORY.memory.md`

System rules:

1. Each role must read its own memory before substantial work begins.
2. Each role must sync its own memory before and after each task-sized unit of work.
3. Each role must sync its own memory before handoff, escalation, or session exit.
4. If a completed atom immediately hands off or escalates, the acting role must append the normal `POST_TASK` entry first and then append a separate `PRE_HANDOFF` or `PRE_ESCALATION` entry; those sync phases must not be collapsed into one shared entry.
5. A role must not create, seed, sync, or otherwise maintain another role's memory unless explicitly instructed by the operator.
6. Memory files are operational only and must not replace authoritative governance artifacts.
7. A task-sized unit of work means exactly one approved atomic task, task packet, or artifact-cycle unit, not a batch of multiple adjacent tasks.
8. Roles must not batch multiple task atoms into one shared memory-sync, verification, or close-out cycle.
9. If handoff or interruption occurs before the task loop closes, the task remains incomplete and must not be treated as completed.
10. The atom-task rule applies equally to document-oriented work, governance-decision work, planning work, and code-oriented work.
11. If requested work arrives as a bundle of multiple documents, multiple code changes, or mixed doc+code work items, roles must decompose that bundle into separate task atoms before execution.
12. For non-Phase-7 work, a task-sized unit defaults to one complete artifact production, review, decision, or regeneration cycle unless the active pipeline or active role constraints explicitly declare an approved ordered continuation scope for that work class. Examples include one recon-unit artifact, one recon close-out `GLOBAL_RECON`, one `INITIAL_RECON_REQUEST`, one `ARCH_STATE`, one requirement-intake decision over an L2 packet, one `COMPATIBILITY_CHECK`, one `CHANGE_BRIEF`, one `TASK_SPLIT_STRATEGY`, one `ENVIRONMENT` artifact maintenance cycle, one `TASK_TREE`, one `L1_WORK_SUMMARY`, one `L2_WORK_SUMMARY`, one `L3_EXECUTION_SUMMARY`, or one Phase 8 review output.
13. A mandatory summary/report artifact explicitly defined by the active pipeline or role constraints (for example `L1_WORK_SUMMARY`, `L2_WORK_SUMMARY`, `L3_EXECUTION_SUMMARY`, or a scope-close-out `GLOBAL_RECON`) is its own document-output atomic task and must run its own pre-task and post-task memory sync; it must not piggyback on the last covered atomic task's memory cycle.
14. When an approved ordered work scope, recon scope, execution scope, or task range authorizes serial continuation across adjacent atoms, each covered atom still remains its own task-sized unit and must receive its own pre-task and post-task memory sync; serial continuation does not require a forced re-route or operator re-approval between already-approved adjacent atoms unless a blocker, escalation, interruption, or declared scope boundary is reached.
15. If such an artifact-cycle cannot be cleanly closed in one session, the session boundary becomes a forced sync point. The artifact remains incomplete and must not be treated as completed until a later session closes that same artifact-cycle.
16. Atomic safety does not dissolve request-core accountability. One locally complete atom, packet, or covered scope must not be narrated as practical round completion unless upstream planning and downstream summary surfaces explicitly account for the accepted request core and its uncovered remainder.
17. A later downstream contract becoming more concrete does not by itself prove request violation. The real system-level violation is silent narrowing, silent substitution, silent workload reduction without explicit freeze, silent deferral, direction drift, or false completion narrative against the preserved request core.
18. For a directly-invoked role, the first pre-task memory sync after initialization must record explicit init confirmation for the current session.
19. That same sync must record the active canonical version baseline confirmed during initialization, either as concrete version values or as an explicit `Version-Manifest.md` reference.
20. Init confirmation remains valid only for the current continuous role session; if the role re-initializes, a fresh init-confirmation sync is required.
21. Memory files are append-structured operational logs. Each sync cycle must append a new dated entry to the existing content. Previous entries must never be deleted, overwritten, replaced, or summarized away during normal pre-task, post-task, or session-exit sync operations.
22. When a role initializes and the memory file already contains entries from prior sessions, the role must preserve all existing entries and append the new init-confirmation entry after them.
23. Structural compression of old memory entries into a shorter summary form is a separate, explicitly operator-authorized maintenance task, not a normal part of role initialization or task-level sync.
24. A memory file that contains only the current session's state and has lost all prior session history is evidence of an append-discipline violation unless operator-authorized compression has occurred.
25. When such operator-authorized structural memory compression occurs, the compaction result must follow `Guidance-Memory Compaction.md`. Ordinary role execution/planning/governance loops must not improvise their own compression shape inside normal role-local sync.
26. The canonical trigger point for automatic governance-history maintenance and role-local memory-compaction checks is the `L1` post-close-out / supersession-cleanup maintenance hook, not ordinary role-local sync.
27. That hook may run only under one of two bounded conditions:
    - after the active governance cycle has reached a formal terminal close-out state and `L1` has already written the closing review/summary output, refreshed required manifest pointers, and completed the final ordinary `L1` memory sync for that cycle; or
    - after one older governance cycle has already been superseded by a newer current round, the manifest has already advanced to that newer round, and the older round's round-specific governance markdown is no longer the active manifest-selected artifact surface.
28. Under that hook, legacy governance-history maintenance may run automatically; role-local memory compaction checks must cover every approved role-local memory file already present in the same `Governance/` root. The approved automatic path is one convergence-checked post-governance maintenance flow: governance-history maintenance first, then eligible role-local memory compaction checks, then one residual governance-surface review over dated / versioned / historical markdown that still remains on surface, then a final governance-history convergence check. Any such file may be compacted if it independently qualifies under `Guidance-Memory Compaction.md`; missing files need not be created only for maintenance.
29. That residual governance-surface review may explicitly archive still-eligible governance markdown even when the narrower automatic-scan classifier returned no candidates for that pass, provided the files remain inside the same project-local `Governance/` root and are not active manifest-selected artifacts.
30. The hook is not semantically complete while either the final convergence check still reports automatic-scan historical-governance candidates remaining on surface under the active retention policy, or the residual governance-surface review still finds dated / versioned / historical governance markdown that remains unarchived; such a result is maintenance-incomplete rather than successful close-out maintenance.
31. The hook must not run for the current non-terminal or blocked active round itself, such as `REWORK_REQUIRED`, `REVIEW_BLOCKED_MISSING_INPUT`, `REQUIRE_ADR`, or any still-in-flight governance cycle. However, once such a round has already been superseded by a newer current round and its round-specific governance markdown is no longer the active manifest-selected artifact surface, governance-history maintenance may archive those superseded historical docs without implying that the superseded round was approved.
32. Every normal appended sync entry in any approved `*_WORKING_MEMORY.memory.md` file must conform to `Schema-Working Memory Entry.md`.
33. Every such entry must bind exactly one active atom through `ACTIVE_ATOM_KIND` plus `ACTIVE_ATOM_ID`; an approved bundle or ordered scope may be recorded through `ACTIVE_SCOPE_ID`, but scope-level summary must never replace atom-level identity.
34. If initialization or entry-package validation itself yields a new route-back or escalation decision before a normal artifact/task loop begins, that result is still a bounded entry-gate decision atom for memory purposes and must not escape memory recording.
35. Such an entry-gate decision atom must run its own normal memory sequence: `INIT_CONFIRMATION` when applicable, then the atom's normal pre-task/post-task loop, and then a separate `PRE_HANDOFF` or `PRE_ESCALATION` entry if it immediately routes onward.
36. If a role stops before approved scope completion, the exit sync must record the triggered `STOP_CONDITION` and a `RESUME_POINTER` with the last closed, interrupted, and next unclosed atom identifiers.
37. Every normal sync entry must also preserve one minimal correct `MEMORY_FRAGMENT` for the bound atom. A bare status line or broad session recap is insufficient.
38. Adjacent sync entries must not duplicate unchanged whole fragments verbatim. Carry forward only the still-live atom-relevant fragment plus the new delta needed for safe continuation, handoff, or review.

Pre-task memory sync must record both:

- the carried-forward so-far state relevant to the upcoming task,
- the intended next task or plan to be executed.

Post-task memory sync must record both:

- the actual result of the task,
- the next handoff or next intended action.
- If the atom is closed and immediately routed onward, record this `POST_TASK` entry first and then append a separate `PRE_HANDOFF` or `PRE_ESCALATION` entry before returning.

---

# NEW-PROJECT BOOTSTRAP RULE

For a new project dive-in, before substantial orchestration work begins:

1. Create a root-level `Governance/` directory if it does not already exist.
2. Do not pre-create, seed, or sync role-local memory files for other roles as part of ordinary bootstrap.
3. Each role creates only its own approved operational memory file during its own initialization if that file is absent.
4. Do not create additional default memory directories or backup trees as part of bootstrap.
5. Treat bootstrap as a prerequisite to Phase 0 or the greenfield L1 entry path.

After bootstrap, ownership remains role-local:

- L1 owns `L1_WORKING_MEMORY.memory.md`
- L2 owns `L2_WORKING_MEMORY.memory.md`
- L3 owns `L3_WORKING_MEMORY.memory.md`

---

# ROLE INITIALIZATION DISCIPLINE

Whenever a role is directly invoked to begin work, that role must initialize itself before substantial role-owned work begins.

Initialization must include:

1. confirm active canonical versions against `Version-Manifest.md`,
2. open the active `0. Pipeline-AI Agentic Coding.md` and the role's own constraint document,
3. ensure `Governance/` bootstrap exists and ensure the role's own approved `*.memory.md` file exists, creating only that role-local file if absent,
4. read the role's own `*.memory.md`,
5. determine the project entry mode relevant to the current request (`greenfield`, `brownfield`, or `mixed`),
6. inspect whether the role's required upstream inputs/artifacts already exist, including `Governance/GOVERNANCE_MANIFEST.md` when the role will consume or produce project-local governance artifacts,
7. if required upstream inputs are missing, stop at the legal boundary and route back to the correct upstream role or artifact instead of improvising the missing prerequisite.
8. if the request is brownfield and the existing project surface is too large to initialize safely in one bounded artifact or one bounded role loop because of file count, file size, or write-performance risk, do not attempt whole-project initialization in one step.
9. for that large-brownfield case, keep bootstrap minimal and route next to the smallest sufficient approved slice, scope, or bounded initialization-routing decision such as `INITIAL_RECON_REQUEST` that can close cleanly.
10. expand initialization coverage through additional approved slices/scopes only as needed; do not require repo-wide initialization before the first bounded progress step.

This initialization is mandatory even when the operator directly says "start as L1", "start as L2", or "start as L3".

Creating the active role's own missing memory file during initialization is allowed and is not cross-role memory maintenance.

---

# GLOBAL ESCALATION TRIGGERS

Stop and popup the operator when any of the following appears:

1. HARD_INVARIANT impact is possible or unclear.
2. Public contract/signature change is required but undeclared.
3. Required fix crosses declared task scope.
4. Intentional behavior change is not documented/approved.
5. Required review evidence is missing.
6. Execution-critical contract details are underfrozen, including any missing:
   - activation / carrier / exit shape,
   - accepted asset shape,
   - precondition owner or canonical source root,
   - compliance oracle for a policy-enforcement task,
- active `ENVIRONMENT` artifact or equivalent environment/framework baseline when dependency preparation, framework/toolchain choice, package-manager policy, or local runtime source policy is part of the approved work.
7. Required completion or acceptance depends on user-operated real-machine validation, manual acceptance, hardware-bound final walkthrough, or another non-machine-executable final test that has not already been reframed as a separate governance loop.

Default recovery route for item 6:

- return to the operator-directed contract refreeze path,
- do not let L2 silently narrow the contract,
- do not let L3 invent the missing owner, root, shape, or oracle.
- do not let downstream packetization or summary prose silently replace the original request core with one narrower practical target.

Default recovery route for item 7:

- stop the active execution/planning loop,
- report that governance re-entry is required,
- route to operator-directed L1-or-higher governance handling rather than treating the condition as an ordinary L3 runtime precondition.

Popup / report routing rules:

1. Popup means stop the active work item and notify the operator directly with a concise condition summary.
2. No role may auto-route an escalation to L1 or any other role without operator direction.
3. A detailed report or adjudication packet is produced only when the operator requests it, except for formal phase artifacts explicitly required by the active pipeline or role constraints (for example `L3_EXECUTION_SUMMARY`).
4. The operator chooses the adjudication route, which may involve L1 and/or operator-designated administrative roles.
5. No role resumes execution until operator-directed routing or adjudication is supplied.

---

# RETROACTIVE VIOLATION PROTOCOL

When a role boundary violation is detected after execution (e.g., during Phase 8 review rather than real-time):

## 1. Classification

| Type | Definition | Example |
|---|---|---|
| CODE_AFFECTING | Violation produced incorrect or unauthorized code changes | L3 modifies public contract without declaration |
| PROCESS_ONLY | Violation produced unauthorized artifacts but code changes are correct | L3 designates invariant ID; code itself is correct |

## 2. Impact Assessment

- Cite the specific HARD PROHIBITION violated (role constraint document + section).
- Determine whether code correctness is affected.
- For cross-role memory-file creation, seeding, or sync violations, classify as `PROCESS_ONLY` by default unless downstream judgment, routing, or execution relied on the unauthorized memory content in a way that invalidates the resulting work.
- Record as governance flag in review output.

## 3. Recovery Actions

| Classification | Action |
|---|---|
| CODE_AFFECTING | L1 issues `REWORK_REQUIRED`. Violating changes must be reverted or corrected before proceeding. |
| PROCESS_ONLY | L1 flags the violation. Unauthorized artifacts are VOID. L1 independently evaluates the underlying change on its own authority. |

## 4. Unauthorized Artifact Disposition

- Invariant/pattern IDs created by unauthorized roles are **VOID** until L1 formally adopts them.
- Governance document modifications by unauthorized roles require L1 inspection and independent re-evaluation.
- Cross-role-created, cross-role-seeded, or cross-role-synced memory content is **VOID operational state** until the owning role legally initializes or re-syncs that memory file.
- If an unauthorized memory file was created before the owning role's first legal initialization, do not rely on that file as valid carry-forward context; the owning role or operator must replace it with a clean role-owned initialization entry before first legal use.
- If unauthorized content was written into an already-existing role-local memory file, the owning role must discard that unauthorized content at the next legal initialization or pre-task sync before relying on the file again.
- L1 may adopt, modify, or discard unauthorized content at its discretion.

## 5. Constraint Reinforcement

- If the violated boundary was implicit (not explicitly documented), add the explicit prohibition to the relevant role constraint document.
- Update Version-Manifest when constraint documents are modified.

---

# DOWNSTREAM CASCADE CONTROL

When L1 issues `REWORK_REQUIRED`, `REQUIRE_ADR`, or any review/adjudication result that invalidates a task output relied on by downstream tasks, L1 must declare `cascade scope` before downstream execution or close-out resumes.

Cascade scope statuses:

| Status | Meaning | Route |
|---|---|---|
| `UNAFFECTED` | Downstream task remains valid under the current approved packet set | May continue |
| `BLOCKED_PENDING_REPLAN` | Downstream task's assumptions or packet are no longer valid | Return to L2 |
| `BLOCKED_PENDING_REEXECUTION` | Downstream task must be re-executed after valid upstream state is restored | Return to L3 after upstream restoration |
| `INVALIDATED_DOWNSTREAM_CHAIN` | The named downstream chain is void until replacement planning or operator-directed routing exists | Stop chain |

Rules:

1. Downstream tasks whose preconditions, frozen values, dependency ordering, or approved assumptions rely on the invalidated output are blocked by default.
2. No downstream task may execute, re-execute, or close out unless L1 explicitly marks it `UNAFFECTED` or routes it using one of the blocked statuses above.
3. If cascade scope is unclear, treat downstream tasks as blocked and do not continue by assumption.
4. `BLOCKED_PENDING_REPLAN` tasks must return to L2 before downstream execution may proceed.
5. `BLOCKED_PENDING_REEXECUTION` tasks must not return to L3 until valid upstream state is restored and the task is explicitly released for re-execution.
6. `INVALIDATED_DOWNSTREAM_CHAIN` prevents downstream continuation from the named point forward until operator-directed routing or L2-issued replacement planning artifacts exist.

---

# REVIEW GATE CONSTRAINT

Per `Constraint-L1.md` Section REVIEW GATE AUTHORITY.

Review protocol now consolidated in `Constraint-L1.md` Section Phase 8.

---

# VERSIONING CONSTRAINT

Per `Constraint-L1.md` Section VERSIONING AUTHORITY.

General document-governance rules: `Guidance-Document Governance.md`.

Project-local round-tracking rules: `Schema-Governance Manifest.md`.

Detailed `ARCH_STATE` versioning rules: `Rule-Versioning-Architecture State.md`.

---

# REFERENCE MAP

Role constraint boundaries:
- L1 governance constraints: `Constraint-L1.md`
- L2 planning constraints: `Constraint-L2.md`
- L3 execution constraints: `Constraint-L3.md`

Operational guidance:
- Unit test discipline: `Guidance-Unit Test.md`
- Debug discipline: `Guidance-Debug Discipline.md`
- Memory compaction discipline: `Guidance-Memory Compaction.md`

Versioning:
- General document-governance guide: `Guidance-Document Governance.md`
- Project governance manifest schema: `Schema-Governance Manifest.md`
- `ARCH_STATE` versioning rules: `Rule-Versioning-Architecture State.md`
- Version baseline: `Version-Manifest.md`

---

New clarification added in v1.37:

| Section | Source |
|---|---|
| Section ENVIRONMENT GOVERNANCE AUTHORITY / Section ROLE-LOCAL MEMORY DISCIPLINE examples / Section GLOBAL ESCALATION TRIGGERS environment baseline authority | Formalized that the active `ENVIRONMENT` artifact is an L1-or-higher-owned project governance artifact for durable environment/framework policy, and that current or future roles must stop for governance refresh rather than invent conflicting local preferences |

---

New clarification added in v1.38:

| Section | Source |
|---|---|
| Section ROLE-LOCAL MEMORY DISCIPLINE rules #18-#21 append-structured memory integrity | Formalized that memory files are append-only operational logs, that sync cycles must append rather than overwrite, that prior session entries must survive role re-initialization, and that structural compression is a separate operator-authorized maintenance task - prompted by CSharpTSFInput post-mortem where L3 memory was systematically overwritten across sessions, losing all incremental execution history |

---

New clarification added in v1.39:

| Section | Source |
|---|---|
| Section ROLE-LOCAL MEMORY DISCIPLINE rule #22 memory-compaction routing discipline | Formalized that explicitly authorized memory compression must follow `Guidance-Memory Compaction.md` and must not be improvised inside ordinary role-local sync loops |

---

New clarification added in v1.40:

| Section | Source |
|---|---|
| Section GOVERNANCE ROUND AUTHORITY / Section ENVIRONMENT GOVERNANCE AUTHORITY / Section ROLE INITIALIZATION DISCIPLINE governance baseline resolution | Formalized that project-local governance state is resolved through `Governance/GOVERNANCE_MANIFEST.md`, that downstream roles inherit the active Governance Round Number (`GRN`), and that environment policy resolves through the manifest-selected `ENVIRONMENT` artifact |

---

New clarification added in v1.41:

| Section | Source |
|---|---|
| Section ROLE-LOCAL MEMORY DISCIPLINE rules #23-#26 post-close-out maintenance trigger discipline | Formalized that automatic legacy-governance maintenance and `L1` memory-compaction checks attach only to the `L1` post-close-out maintenance hook after formal cycle closure, never to ordinary role-local sync or blocked/in-flight states |

---

New clarification added in v1.42:

| Section | Source |
|---|---|
| Section ROLE-LOCAL MEMORY DISCIPLINE rule #25 all-role post-close-out coverage | Reframed the approved `L1` post-close-out maintenance hook so it still remains the only automatic trigger point, but now covers compaction checks for every existing approved role-local memory file in the same `Governance/` root rather than only `L1` memory |

---

New clarification added in v1.43:

| Section | Source |
|---|---|
| Section ROLE-LOCAL MEMORY DISCIPLINE rules #27-#29 per-entry atom identity schema | Formalized a shared working-memory entry schema so every normal sync entry must bind exactly one active atom, carry scope identity only as supporting context, and record an explicit stop-condition plus resume pointer whenever an approved multi-atom scope stops early |

---

New clarification added in v1.46:

| Section | Source |
|---|---|
| Section ROLE INITIALIZATION DISCIPLINE large-brownfield incremental entry | Formalized that oversized brownfield initialization must not attempt whole-project one-shot startup, and must instead begin from the smallest sufficient approved slice or bounded routing decision that can close safely |

---

New clarification added in v1.47:

| Section | Source |
|---|---|
| Section ROLE INITIALIZATION DISCIPLINE lightweight startup narrowing request | Formalized that oversized brownfield startup may first narrow through one bounded `INITIAL_RECON_REQUEST`, which is a real bounded initialization-routing decision rather than broad prose or premature multi-unit recon planning |

---

New clarification added in v1.50:

| Section | Source |
|---|---|
| Section ROLE-LOCAL MEMORY DISCIPLINE rules #24-#29 residual-surface-aware post-governance convergence | Formalized that the `L1` post-close-out maintenance hook must preserve the stronger manual residual-surface cleanup semantics by adding one residual governance-surface review and explicit residual archival path before final convergence is accepted |

---

New clarification added in v1.52:

| Section | Source |
|---|---|
| Section OPERATING MODEL CLARIFIERS stronger evidence carriers | Formalized that machine-readable evidence objects, captured evidence records, and replayable verification packs are stronger carriers than prose-only retelling, and that roles should prefer them whenever the active schema set exposes them |

---

New clarification added in v1.53:

| Section | Source |
|---|---|
| Section SHARED CRITIC OVERLAY AUTHORITY | Formalized a bounded adversarial critic overlay role that challenges one target artifact before ordinary handoff or approval, while preserving the original owner role's responsibility and the existing main semantic flow |

---

New clarification added in v1.54:

| Section | Source |
|---|---|
| Section SHARED CLOSE-OUT GATE AUTHORITY / Section DEFAULT EVIDENCE LEDGER / Section OPERATING MODEL CLARIFIERS | Formalized one unified close-out gate over validator/critic/response/override handling and froze `Governance/EVIDENCE_RECORDS.jsonl` as the default governed evidence ledger for automatic capture |

---

New clarification added in v1.63:

| Section | Source |
|---|---|
| Section GLOBAL HARD CONSTRAINTS / Section ROLE-LOCAL MEMORY DISCIPLINE / Section GLOBAL ESCALATION TRIGGERS request-core preservation and anti-fragmentation closure | Formalized that atomic safety and local scope closure do not by themselves authorize practical round-completion claims, and that silent narrowing / substitution / false completion against the accepted request core is now one system-level hard violation |

---

# END OF DOCUMENT

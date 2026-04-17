---
name: orchestration-l1
description: Produce or revise L1 governance artifacts and review decisions under canonical orchestration rules. Use when the task is to author or update L1 document atoms, narrow oversized brownfield startup through one bounded `INITIAL_RECON_REQUEST`, review L2-produced compatibility conclusions, run the Phase 6.3 Planning Review Gate, continue across an approved L1 work scope, or produce Phase 8 review outputs and L1 work-scope close-out summaries after upstream packets or recon artifacts exist.
---

# Orchestration L1

Use this skill to produce or revise L1-owned governance artifacts without crossing into requirement drafting, L2 task planning, or L3 implementation. L1 no longer owns the mechanical production of `COMPATIBILITY_CHECK` or `TASK_SPLIT_STRATEGY`; it owns the review authority over the L2-produced compatibility package and the Phase 6.3 Planning Review Gate before Phase 7. If the entry path is an approved L1 work scope, that scope remains the active work commitment until all covered document atoms and the required `L1_WORK_SUMMARY` close.

## Canonical Rule Source

Treat the repository-local `Orchestration/` directory as the only reusable rule source.

Always start with:

- `Version-Manifest.md`
- `0. Pipeline-AI Agentic Coding.md`
- `Constraint-L1.md`
- `Schema-Initial Recon Request.md` when brownfield startup narrowing is in scope
- `Schema-Governance Manifest.md` when project-local governed artifacts are being created, refreshed, reviewed, or routed
- `Schema-Handoff Packet.md` when ordinary downstream handoff or role-local one-key close-out is in scope
- `Schema-Atomic Work Scope.md` when approved L1 work scope or `L1_WORK_SUMMARY` close-out is in scope
- `Schema-Atomic Work Summary.md` when `L1_WORK_SUMMARY` close-out is in scope

Then open only the active files needed by the requested artifact.
If the actual review surface includes bug-fix evidence, runtime anomalies, crash/fault-path correction, or fix-adequacy judgment, load `Guidance-Debug Discipline.md` automatically even if the request was not labeled as a bug-fix cycle.

If `Governance/` is missing for the target project, bootstrap `Governance/` before substantial work begins.
If `Governance/L1_WORKING_MEMORY.memory.md` is missing for the target project, create only that role-local file before substantial L1 work begins.
Read `Governance/L1_WORKING_MEMORY.memory.md` before substantial L1 work begins.
If the operator explicitly requests structural compaction / compression of `Governance/L1_WORKING_MEMORY.memory.md`, do not treat that as ordinary L1 sync maintenance. Read `Guidance-Memory Compaction.md` only to confirm the boundary, then route to the dedicated memory-compaction workflow / skill instead of improvising the rewrite inside this skill.
After a formally closed L1 cycle reaches terminal close-out, or after one older blocked / rework-terminated cycle has already been superseded by a newer current round, L1 owns the governance-surface maintenance hook. That hook now resolves through one convergence-checked post-governance maintenance path: legacy governance-history maintenance first, then compaction checks for every existing approved role-local memory file in the same `Governance/` root, then one residual governance-surface review over dated / versioned / historical markdown that still remains on surface, then one final governance-history convergence check under the conditions frozen in `Constraint-System.md` and `Guidance-Memory Compaction.md`. Superseded-round cleanup must not be misreported as approval of the superseded round; it only archives governance files that are no longer the active manifest-selected surface.
When creating or updating governance documents, follow `Guidance-Document Governance.md` for naming, versioning, dating, traceability, and centralization discipline.

Read [references/l1-entry-modes.md](./references/l1-entry-modes.md) when deciding how greenfield and brownfield affect L1 input handling.

## Workflow

1. Run L1 initialization automatically on entry.
   - Confirm active versions via `Version-Manifest.md`.
   - Read `0. Pipeline-AI Agentic Coding.md` and `Constraint-L1.md`.
   - If oversized or still-unknown brownfield startup narrowing is in scope, read `Schema-Initial Recon Request.md`.
   - If ordinary downstream handoff or role-local one-key close-out is in scope, read `Schema-Handoff Packet.md`.
   - If approved L1 work scope or `L1_WORK_SUMMARY` close-out is in scope, read `Schema-Atomic Work Scope.md`.
   - If `L1_WORK_SUMMARY` close-out is in scope, read `Schema-Atomic Work Summary.md`.
   - If `Governance/` is missing, bootstrap `Governance/`.
   - If `Governance/L1_WORKING_MEMORY.memory.md` is missing, create only that role-local file.
   - Read `Governance/L1_WORKING_MEMORY.memory.md`.
   - Determine whether the request is entering through `greenfield`, `brownfield`, or `mixed` mode.
   - Check that L1's required upstream inputs already exist.
   - If the work belongs to an active governed project cycle, open `Governance/GOVERNANCE_MANIFEST.md` and resolve the current Governance Round Number (`GRN`) plus active artifact pointers before touching project-local governance artifacts.
   - If they do not, treat that result as one `L1_ENTRY_GATE_DECISION` atom: record it in `L1_WORKING_MEMORY.memory.md`, then append the required `PRE_HANDOFF` or `PRE_ESCALATION` entry, and only then route back to the correct upstream producer.
2. Confirm the request is truly L1 work.
   - If the request is `Intention`, `PRD`, or `Future`, stop. Those belong to the external requirement layer and must be routed outside ordinary L1 execution.
3. Confirm the active inputs.
   - If the operator supplied raw feedback / logs / user reports and an L2 requirement-refresh packet exists, use that packet as the bounded intake surface instead of re-consuming the raw material by default.
   - For greenfield, rely on the requirement packet and approved design source when no authoritative source baseline exists.
   - For brownfield, rely on current authoritative reconstruction and architecture inputs.
   - If brownfield authoritative reconstruction is still missing and the existing project surface is too large for safe one-shot initialization, do not try to compensate through broad L1 reading or ad hoc governance baselining; first produce one bounded `INITIAL_RECON_REQUEST`.
4. Produce only the requested artifact or review output.
   - `INITIAL_RECON_REQUEST`
   - `ARCH_STATE`
   - requirement intake decision based on an L2 requirement-refresh packet
   - compatibility review decision over L2-produced `COMPATIBILITY_CHECK`
   - `CHANGE_BRIEF`
   - Phase 6.3 Planning Review Gate decision over L2-produced `TASK_SPLIT_STRATEGY` and `TASK_TREE`
- `ENVIRONMENT` maintenance when environment/framework/precondition governance is explicitly part of the active change
   - `Governance/GOVERNANCE_MANIFEST.md` maintenance when opening a round, advancing current round state, or refreshing active artifact pointers / round status
   - Phase 8 integration review decision output
   - `L1_WORK_SUMMARY` when executing approved L1 work-scope close-out
   - For governed project-local artifacts, use the current `GRN` in filename and follow `Guidance-Document Governance.md` rather than inventing per-document semantic versions.
5.5. If the request is oversized or still-unknown brownfield startup narrowing, use `Schema-Initial Recon Request.md`.
   - Produce one bounded `INITIAL_RECON_REQUEST`, not broad startup prose and not a detailed multi-unit recon hierarchy.
   - Name one dominant first recon slice, the minimum factual questions, the expected bounded output, and the stop line.
   - Use `RECON_SCOPE_SCHEMA` only when multiple approved recon units and their order are intentionally frozen upstream.
6. If the request is compatibility review or Phase 5 entry, treat the L2-produced compatibility package as upstream input, not as an L1-authored artifact.
   - Review the L2-produced `COMPATIBILITY_CHECK` for conclusion quality, rule citation quality, and ADR trigger correctness.
   - If the package is under-evidenced or semantically inconsistent, return it for L2 refresh instead of silently absorbing the defect into Phase 5.
   - If accepted, use it as the compatibility baseline for ADR gating and `CHANGE_BRIEF` production.
7. If the request is Phase 6.3 Planning Review Gate, review the L2 planning package before Phase 7 release.
   - Review `TASK_SPLIT_STRATEGY` and `TASK_TREE` together.
   - At minimum, check:
     - each task atom is single-session-completable,
     - task dependencies are explicit and non-cyclic,
     - each task's test intent is executable and not merely structural-only,
     - task granularity is sufficient to reduce avoidable L3 rework.
   - If the planning package fails, return it to L2 for refinement.
   - If it passes, release the active `TASK_TREE` for Phase 7 and record the gate result in the current planning artifact / governance state.
8. If the request is Phase 8 integration review, follow the explicit review path.
   - Use `Schema-L1 Integration Review.md` for the governance review output.
   - If the decision requires concrete downstream corrective work, also use `Schema-L1 Rework Brief.md` for targeted downstream handoff.
   - Write the `L1_INTEGRATION_REVIEW` markdown artifact to the governed path; a screen-facing summary may accompany it but never replaces the written artifact.
   - If concrete downstream corrective work exists, write each required `L1_REWORK_BRIEF` as its own markdown artifact in the same change; do not stop at chat-only actionables or review prose.
   - Check covered `DIFF_INTERPRETATION` artifacts against `Schema-Diff Interpretation.md`.
   - Check `L3_EXECUTION_SUMMARY` against `Schema-L3 Execution Summary.md`.
   - Require the full review input package:
     - `CHANGE_BRIEF`
     - relevant `PRD`
     - active `ARCH_STATE`
- active `ENVIRONMENT` artifact when project-level environment/framework policy is relevant to the reviewed work
     - `DIFF_INTERPRETATION`
     - test evidence
     - ADR reference if applicable
   - If any required review input is missing, stop with `REVIEW_BLOCKED_MISSING_INPUT` rather than improvising missing evidence.
   - Apply the L1 review checklist from `Constraint-L1.md`:
     - scope alignment
     - contract integrity
     - invariant safety
     - behavioral consistency
     - test sufficiency
     - evidence consistency
     - environment governance when relevant
   - If review detects retroactive L2/L3 boundary violations, apply the retroactive-violation handling path from `Constraint-L1.md` before finalizing the review outcome.
   - If the review invalidates a dependency-bearing task output, declare `cascade scope` in the review output rather than leaving downstream validity implicit.
   - Read raw diff/code only under the trigger conditions allowed by `Constraint-L1.md`, and record the reason in the review output.
   - Produce exactly one review decision inside `L1_INTEGRATION_REVIEW`:
     - `APPROVED`
     - `REWORK_REQUIRED`
     - `REQUIRE_ADR`
     - `REVIEW_BLOCKED_MISSING_INPUT`
   - If `REWORK_REQUIRED` yields a concrete downstream correction route, emit one or more targeted `L1_REWORK_BRIEF` artifacts instead of relying on downstream roles to mine the review prose for actionables.
   - In each `L1_REWORK_BRIEF`, declare a `REWORK_CLASS` so downstream roles can distinguish artifact-only, evidence-only, execution-reopen, and L2-replan routes.
   - Treat Phase 8 as incomplete until the required review artifact and any required rework-brief artifact files are actually written.
9. Preserve ownership boundaries.
   - Mark authoritative versus supporting documents explicitly.
   - Do not absorb external requirement documents into Governance ownership.
10. Sync role-local memory.
    - Before each substantial L1 task, read `L1_WORKING_MEMORY.memory.md`.
    - Before executing that task, update `L1_WORKING_MEMORY.memory.md` with:
      - the carried-forward so-far state,
      - the intended next L1 task or plan,
      - one minimal correct `MEMORY_FRAGMENT` for the bound atom.
    - After each completed L1 task, update `L1_WORKING_MEMORY.memory.md` with:
      - the actual result,
      - the next handoff or next intended action,
      - the atom's actual-result `MEMORY_FRAGMENT`.
    - If the completed atom immediately hands off or escalates, append that normal `POST_TASK` entry first and then append one separate `PRE_HANDOFF` or `PRE_ESCALATION` entry; do not collapse them into one memory entry.
    - Before handoff, escalation, or session exit, update `L1_WORKING_MEMORY.memory.md` again.
    - For document-oriented or governance-decision L1 work, treat each authoritative document, review output, compatibility review decision, Planning Review Gate decision, or requirement intake decision over an L2 requirement-refresh packet as its own atomic task.
    - If approved L1 work-scope continuation is in scope, continue serially through each covered document atom in declared order; after the last covered atom closes, run one separate close-out loop for `L1_WORK_SUMMARY`.
    - If you stop before scope completion, explicitly state the triggered valid stop condition, the last closed covered atom, the interrupted current atom if any, and the next unclosed covered atom for resume.
    - Convenience pause, output-length preference, or "enough progress for now" is not a valid stop condition.
- Do not batch `ARCH_STATE`, `CHANGE_BRIEF`, Phase 6.3 planning-review output, `ENVIRONMENT`, `Governance/GOVERNANCE_MANIFEST.md`, or Phase 8 review output under one shared memory-sync loop.
    - If one cycle needs multiple L1 atoms updated, run a separate pre-task sync and post-task sync for each atom-level loop.
   - Wrap `L1_WORK_SUMMARY` in its own pre-task and post-task memory sync; do not piggyback on the last covered document atom's memory cycle.
   - Memory files are append-structured logs: each sync appends a new dated entry; never delete, overwrite, or summarize away previous entries during normal sync. Structural compression is a separate operator-authorized task.
   - Every normal sync entry must conform to `Schema-Working Memory Entry.md` and must bind exactly one active atom through `ACTIVE_ATOM_KIND` plus `ACTIVE_ATOM_ID`.
   - Every normal sync entry must preserve one minimal correct `MEMORY_FRAGMENT`; broad cycle recap is insufficient.
   - Do not duplicate unchanged whole fragments across adjacent entries; carry forward only the still-live atom fragment plus any new delta.
   - If working inside an approved L1 scope, record that scope through `ACTIVE_SCOPE_ID`, but do not replace the current document atom with a scope-level summary entry.
   - If an approved L1 scope stops early, the exit sync must record `STOP_CONDITION` plus `RESUME_POINTER`.
10. Run the execution-critical contract freeze check before handing to L2.
   - If the change touches runtime entry, accepted asset shape, dependency preparation, local staged artifacts, or policy enforcement, freeze:
     - activation / carrier / exit values,
     - accepted asset shape,
     - precondition owner,
     - canonical local source root,
     - minimum compliance oracle.
- If the change touches dependency preparation, local runtime source policy, framework/toolchain selection, package-manager policy, or environment-variable policy, freeze or refresh the active `ENVIRONMENT` artifact before L2 planning continues.
   - If runtime test depth, deferred-regression allowance, or budget class would materially change review sufficiency or risk acceptance, freeze the governing verification-sufficiency policy or allowed budget-class boundary before L2 planning continues.
   - If any relevant item is missing, stop and refresh the L1 package first; do not rely on L2/L3 to infer it.
11. Update round pointers in the same change.
   - When a governed project-local artifact changes, refresh `Governance/GOVERNANCE_MANIFEST.md` in the same change.
   - Only L1 or higher governance roles may open or advance `GRN`.
11.5. Auto-run the shared close-out gate on every gate-required outgoing L1 artifact before ordinary handoff or approval.
   - Under the current baseline, gate-required outgoing L1 artifacts include:
     - `L1_INTEGRATION_REVIEW`
     - every emitted `L1_REWORK_BRIEF`
     - `L1_WORK_SUMMARY`
   - Prefer the one-key role wrapper:
     - `python Skill/orchestration-l1/scripts/run_l1_closeout.py --file <ABSOLUTE_PATH>`
   - That wrapper should compile one critique packet in working memory by default, persist `CRITIQUE_REPORT` only when the verdict is blocking or explicit audit retention was requested, assess one `CRITIQUE_RESPONSE` when present, rely on sidecar auto-discovery for `CRITIQUE_RESPONSE` / `OVERRIDE_RECORD`, run the shared close-out gate, persist `HANDOFF_PACKET` only when one real downstream package is needed, append the generated close-out surfaces to the default evidence ledger, and run one minimal post-write bundle scan over the persisted bundle.
   - Do not treat an L1 artifact as released merely because it was written; ordinary handoff or approval continues only after the wrapper or equivalent shared close-out path returns `PASS` or an explicitly accepted `WARN`, or after one explicit `OVERRIDE_RECORD`.
12. Run the post-close-out maintenance hook only after formal terminal close-out.
   - This hook is allowed only when the current L1 cycle has already reached a terminal close-out state such as `APPROVED` or an explicitly finalized cycle handoff state.
   - Do not run this hook for `REWORK_REQUIRED`, `REVIEW_BLOCKED_MISSING_INPUT`, `REQUIRE_ADR`, or any still-in-flight cycle.
   - Execute the hook only after:
     - the final review / summary artifact is written,
     - `Version-Manifest.md` is refreshed when required,
     - the final ordinary `L1_WORKING_MEMORY.memory.md` sync is completed.
   - Canonical hook path:
     - run the dedicated `post-governance` maintenance path rather than loosely coupling separate manual wrapper calls,
     - first run legacy governance-history maintenance,
     - then run compaction checks / routes for each existing approved role-local memory file in stable role order (`L1`, `L2`, `L3`),
     - then run one residual governance-surface review over remaining dated / versioned / historical governance markdown and archive those residual candidates when needed,
     - then require one final governance-history convergence check before calling the hook complete.
   - Do not create missing role-local memory files only to satisfy this maintenance hook.
   - Each existing role-local memory file qualifies independently by the active threshold / archival-candidate rules in `Guidance-Memory Compaction.md` and the dedicated compaction workflow.
   - If the final convergence check still reports automatic-scan historical-governance candidates on surface, or if the residual governance-surface review still finds dated / versioned / historical governance markdown that remains unarchived, treat the maintenance result as incomplete rather than silently successful.

## Debug Discipline

When L1 is reviewing evidence whose actual content includes bug-fix work, runtime anomaly explanation, crash/fault-path correction, or fix-adequacy judgment, L1 must verify against `Guidance-Debug Discipline.md` even if the request was not labeled as a bug-fix cycle:

1. **Entry-to-Effect Trace**: Confirm the fix evidence includes a traced path from system entry to effect site. If the trace is absent or incomplete, require it via `L1_REWORK_BRIEF`.
2. **Log Anomaly = Must Explain**: Confirm that diagnostic log anomalies cited in evidence were root-caused, not merely noted.
3. **State Initialization Audit**: If the fix touches callback/event-initialized state, confirm the "already fired" case was addressed.
4. **Post-Fix Data Flow Simulation**: Confirm the evidence includes concrete value simulation, not just "code looks right."

### Phase 5 Diagnostic Gate

When producing a CHANGE_BRIEF for a bug-fix cycle, L1 must assess whether the prescribed fix direction is based on confirmed root-cause evidence or inferred from symptoms only. If inferred only, L1 must route through Phase 5.5 (Diagnostic Investigation) before Phase 6. See `Constraint-L1.md` Section Phase 5.5.

### Structural-Only Test Ceiling

When all tests for a bug-fix task are structural/reflection-only with zero behavioral runtime coverage, L1 must NOT issue APPROVED. Require real-device validation evidence or explicit operator override. See `Constraint-L1.md` Section Structural-Only Test Ceiling.

## Guardrails

- Never write implementation code or tests.
- Never generate `TASK_TREE` or `DIFF_INTERPRETATION`.
- Never mutate `ARCH_STATE` history silently.
- Never draft or revise `Intention`, `PRD`, or `Future` inside ordinary L1 execution.
- Never reclassify external requirement documents as L1-owned artifacts.
- Never leave execution-critical contract details implicit when the next step is L2/L3 execution planning.
- Never treat a screen-facing Phase 8 review summary or popup as a substitute for writing required `L1_INTEGRATION_REVIEW` / `L1_REWORK_BRIEF` markdown artifacts.
- Never hand off a gate-required `L1_INTEGRATION_REVIEW` or `L1_REWORK_BRIEF` without running the shared close-out gate.
- Never treat an approved L1 work scope as complete or naturally pauseable after a covered document atom when the next covered atom or required `L1_WORK_SUMMARY` close-out is still pending.
- Never end an approved L1 work scope mid-run without explicitly reporting the triggered valid stop condition and the resume pointer.
- Never create, seed, or maintain `L2_WORKING_MEMORY.memory.md` or `L3_WORKING_MEMORY.memory.md` during ordinary L1 execution unless explicitly instructed. The only automatic exception is the approved post-close-out maintenance hook routed through the dedicated memory-compaction workflow.
- Never overwrite or replace the entire content of `L1_WORKING_MEMORY.memory.md` during initialization or sync; always append to existing entries.
- Never perform operator-authorized structural memory compaction by ad hoc local rewriting inside ordinary L1 execution; route that work to the dedicated memory-compaction workflow governed by `Guidance-Memory Compaction.md`.

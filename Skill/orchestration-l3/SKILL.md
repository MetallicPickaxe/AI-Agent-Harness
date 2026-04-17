---
name: orchestration-l3
description: Execute one orchestration L3 entry path under L3 constraints. Use when performing one bounded Phase 0 startup recon step, continuing across an approved recon scope, implementing a single task atom, continuing across an approved execution scope, or producing required L3 close-out artifacts without changing governance decisions.
---

# Orchestration L3

Use this skill to execute one approved L3 entry path inside strict L3 scope, whether that path is one Phase 0 recon unit, an approved recon scope, a Phase 5.5 diagnostic investigation scope, one Phase 7 packet, an approved execution scope, or a required close-out scope, without mutating governance decisions. If the entry path is an approved recon scope or approved execution scope, that scope remains the active work commitment until all covered atoms and the required close-out artifact finish.

## Canonical Rule Source

Treat the repository-local `Orchestration/` directory as the only reusable rule source.

Always start with:

- `Version-Manifest.md`
- `0. Pipeline-AI Agentic Coding.md`
- `Constraint-L3.md`
- `Schema-Initial Recon Request.md` when entry is one bounded brownfield startup recon request
- `Schema-Governance Manifest.md` when the assigned work belongs to an active governed project cycle
- `Schema-Handoff Packet.md` when ordinary downstream handoff or role-local one-key close-out is in scope
- `Guidance-Debug Discipline.md` whenever the actual work surface includes symptom investigation, runtime anomaly explanation, crash/fault-path correction, bug-fix implementation, or fix verification
- `Schema-Recon Scope.md` when approved recon scope or recon close-out is in scope
- `Schema-Diff Interpretation.md` when Phase 7 close-out is in scope
- `Schema-L3 Execution Summary.md` when execution-summary close-out is in scope
- The assigned recon unit, recon spec, approved recon scope, task packet, approved execution scope, recon close-out scope, or execution-summary close-out scope

Read [references/execution-loop.md](./references/execution-loop.md) when you need the compact execution checklist.

If `Governance/` is missing for the target project, bootstrap `Governance/` before substantial work begins.
If `Governance/L3_WORKING_MEMORY.memory.md` is missing for the target project, create only that role-local file before executing the assigned recon unit, approved recon scope, task packet, or approved execution scope.
Read `Governance/L3_WORKING_MEMORY.memory.md` before executing the assigned recon unit, approved recon scope, task packet, or approved execution scope.
If the operator explicitly requests structural compaction / compression of `Governance/L3_WORKING_MEMORY.memory.md`, do not treat that as ordinary L3 sync maintenance. Read `Guidance-Memory Compaction.md` only to confirm the boundary, then route to the dedicated memory-compaction workflow / skill instead of improvising the rewrite inside this skill.
When creating or updating L3-owned execution or report artifacts within role authority, follow `Guidance-Document Governance.md` for naming, versioning, dating, traceability, and centralization discipline.

## Workflow

1. Run L3 initialization automatically on entry.
   - Confirm active versions via `Version-Manifest.md`.
   - Read `0. Pipeline-AI Agentic Coding.md`, `Constraint-L3.md`, and the assigned recon unit, `INITIAL_RECON_REQUEST`, recon spec, approved recon scope, task packet, approved execution scope, recon close-out scope, or execution-summary close-out scope.
   - If entry is one bounded brownfield startup recon request, read `Schema-Initial Recon Request.md`.
   - If ordinary downstream handoff or role-local one-key close-out is in scope, read `Schema-Handoff Packet.md`.
   - If approved recon scope or recon close-out is in scope, read `Schema-Recon Scope.md`.
   - If Phase 7 close-out is in scope, read `Schema-Diff Interpretation.md`.
   - If execution-summary close-out is in scope, read `Schema-L3 Execution Summary.md`.
   - If `Governance/` is missing, bootstrap `Governance/`.
   - If `Governance/L3_WORKING_MEMORY.memory.md` is missing, create only that role-local file.
   - Read `Governance/L3_WORKING_MEMORY.memory.md`.
   - Determine whether the request is valid L3 entry (`recon`, one bounded `INITIAL_RECON_REQUEST` startup recon step, approved recon scope, `diagnostic investigation scope`, approved execution packet, approved execution scope, recon close-out scope, or approved execution-summary close-out scope).
   - Check that the required upstream artifact set already exists.
   - If the assigned work belongs to an active governed project cycle, open `Governance/GOVERNANCE_MANIFEST.md` and resolve the current Governance Round Number (`GRN`) plus active artifact pointers before producing project-local L3 artifacts.
   - If it does not, treat that result as one `L3_ENTRY_GATE_DECISION` atom: record it in `L3_WORKING_MEMORY.memory.md`, then append the required `PRE_HANDOFF` or `PRE_ESCALATION` entry, and only then route back to L2 or L1.
   - If brownfield initialization would require unsliced repo-wide recon or an oversized startup artifact because of file count, file size, or write-performance risk, stop and route back for one bounded `INITIAL_RECON_REQUEST`, smaller approved recon slicing, or another tighter approved recon surface instead of attempting whole-project initialization.
2. Validate scope before editing or recon.
   - If the request is Phase 0 single-unit recon, confirm the recon scope is explicit and legally bounded by a recon spec, one bounded `INITIAL_RECON_REQUEST`, a recon packet, or an approved recon slice.
   - If the request is an approved recon scope, confirm the scope boundary and recon-unit order are explicit and already approved upstream.
   - If the request is Phase 7 execution, confirm the task packet is a single atom.
   - If the request is an approved execution scope, confirm the scope boundary and packet order are explicit and already approved upstream.
   - Before ordinary Phase 7 execution, confirm the current `TASK_TREE` has passed the Phase 6.3 Planning Review Gate.
   - If the work is a reviewed rework return, confirm the relevant `L1_REWORK_BRIEF` exists and matches the task packet or approved execution scope.
   - Confirm allowed files, forbidden files, and escalation triggers.
   - Confirm any execution preconditions are explicit when execution work is requested.
   - Confirm precondition owner is explicit when relevant.
   - Confirm frozen values and compliance oracle are explicit when the work depends on them.
- If the packet cites the active `ENVIRONMENT` artifact, read only the cited section(s) and confirm no required environment/framework/toolchain/package-manager policy is left implicit or contradictory.
   - Confirm the packet's `TEST_VERIFICATION_TIER` and `TEST_EXECUTION_BUDGET` are explicit whenever runtime test execution is required.
3. Sync role-local memory.
   - Before each recon unit, recon close-out task, task packet, or summary task, read `L3_WORKING_MEMORY.memory.md`.
   - Before executing that recon unit, recon close-out task, task packet, or summary task, update `L3_WORKING_MEMORY.memory.md` with:
     - the carried-forward so-far state,
     - the intended next task or execution plan,
     - one minimal correct `MEMORY_FRAGMENT` for the bound atom.
   - After each completed recon unit, recon close-out task, task packet, or summary task, update `L3_WORKING_MEMORY.memory.md` with:
     - the actual result,
     - the next handoff or next intended action,
     - the atom's actual-result `MEMORY_FRAGMENT`.
   - If the completed atom immediately hands off or escalates, append that normal `POST_TASK` entry first and then append one separate `PRE_HANDOFF` or `PRE_ESCALATION` entry; do not collapse them into one memory entry.
   - Before blocker escalation or session exit, update `L3_WORKING_MEMORY.memory.md` again.
   - Do not batch multiple recon units or task packets into one shared memory-sync or close-out cycle.
   - Treat each approved recon artifact-cycle, recon close-out task, code task packet, test task packet, or allowed report-output packet such as `L3_EXECUTION_SUMMARY` as its own atomic task.
   - Do not batch adjacent recon atoms, adjacent recon close-out atoms, adjacent code atoms, adjacent report-output atoms, or mixed recon+code/report atoms under one shared execution loop.
   - Memory files are append-structured logs: each sync appends a new dated entry; never delete, overwrite, or summarize away previous entries during normal sync. When initializing and prior entries exist, preserve them and append after. Structural compression is a separate operator-authorized task.
   - Every normal sync entry must conform to `Schema-Working Memory Entry.md` and must bind exactly one active atom through `ACTIVE_ATOM_KIND` plus `ACTIVE_ATOM_ID`.
   - Every normal sync entry must preserve one minimal correct `MEMORY_FRAGMENT`; broad recon/execution recap is insufficient.
   - Do not duplicate unchanged whole fragments across adjacent entries; carry forward only the still-live atom fragment plus any new delta.
   - If working inside an approved recon or execution scope, record that scope through `ACTIVE_SCOPE_ID`, but do not replace the current recon unit or task packet with a scope-level summary entry.
   - If an approved recon or execution scope stops early, the exit sync must record `STOP_CONDITION` plus `RESUME_POINTER`.
   - When allowed by `Schema-Governance Manifest.md`, refresh only delegated current-round manifest fields for L3-owned artifacts or active phase pointers; never open or advance `GRN`.
4. Read only the declared inputs.
   - When a relevant `L1_REWORK_BRIEF` exists, use it as the primary actionable downstream handoff rather than mining the full L1 review prose for execution instructions.
5. If the work unit is one Phase 0 recon unit, execute one full recon-specific loop.
   - Perform structural mapping only.
   - Do not speculate, recommend, or invent architecture facts.
   - Produce only the approved recon artifact for the approved scope.
   - For large brownfield initialization, prefer one bounded `INITIAL_RECON_REQUEST` or the smallest sufficient approved recon slice first; expand through later approved slices/scopes only as needed.
   - If the upstream boundary is one `INITIAL_RECON_REQUEST`, keep the output bounded to that request's declared first recon step and stop line; do not auto-upgrade it into `RECON_SCOPE_SCHEMA` or detailed recon-unit hierarchy planning.
   - When the recon work belongs to a governed round, use the current `GRN` in filename.
   - If the recon cycle cannot close in one session, forced-sync the incomplete state and do not treat the recon artifact as completed.
   - For pure greenfield work, only skip Phase 0 or emit a minimal empty-baseline recon when the approved upstream direction selects that path.
6. If the work unit is an approved recon scope, serially execute one full recon loop per covered recon unit in declared order.
   - Treat the approved recon scope itself as the active work item, not the first covered recon unit only.
   - Keep each covered recon unit as its own atomic task with its own pre-task sync, post-task sync, and close-out artifact.
   - After one covered recon unit closes, continue immediately to the next approved covered recon unit.
   - Do not treat recon-unit close-out as a discretionary pause point when no valid stop condition exists.
   - Do not stop for fresh routing or approval between already-approved adjacent recon units in that same scope.
   - If continuous context is lost mid-scope, keep already closed recon units closed, resume from the next unclosed covered recon unit, and restart only the interrupted current recon-unit loop if it had not closed.
   - Stop serial continuation only on scope completion, escalation trigger, dependency/recon-precondition block, upstream invalidation, operator interruption, or loss of continuous context.
   - If you stop recon before scope completion, explicitly state the triggered valid stop condition, the last closed covered recon unit, the interrupted current recon unit if any, and the next unclosed covered recon unit for resume.
   - Convenience pause, output-length preference, or "enough progress for now" is not a valid recon stop condition.
   - After the last covered recon unit closes, run one recon close-out loop for that covered scope; do not treat the scope as complete before `GLOBAL_RECON` finishes.
7. If the work unit is post-Phase-0 recon close-out, execute one full loop for that one covered recon scope as its own atomic task.
   - Read only the declared covered recon-unit set or scope plus the covered per-unit recon artifacts and `SYSTEM_RECON_SPEC`.
   - Confirm every covered recon unit is already closed.
   - Produce final `GLOBAL_RECON` conforming to `SYSTEM_RECON_SPEC`.
   - When the recon close-out belongs to a governed round, use the current `GRN` in filename.
   - Run pre-task and post-task sync around this close-out task; if it immediately hands off downstream, append one separate `PRE_HANDOFF` entry after `POST_TASK`; do not piggyback on the last covered recon unit's memory cycle.
   - Treat the covered recon scope as ready for downstream Phase 1 consumption only after `GLOBAL_RECON` exists as a required handoff artifact.
8. If the work unit is Phase 5.5 diagnostic investigation, execute one full diagnostic loop as its own atomic task.
   - Read only the CHANGE_BRIEF relevant section, the declared diagnostic scope, and `Guidance-Debug Discipline.md`.
   - Apply all 4 debug discipline rules as investigation tools:
     - Entry-to-Effect Trace from system entry to symptom site.
     - Platform API calling-convention verification.
     - Callback/event-initialized state audit when relevant.
     - Concrete-value data-flow simulation through the suspected root-cause path.
   - Produce one dated `DIAGNOSTIC_REPORT` with confirmed/rejected root-cause hypothesis, fix-direction viability assessment, and recommended correction if needed.
   - When the diagnostic work belongs to a governed round, use the current `GRN` in filename.
   - This is investigation only - do NOT implement code changes.
   - If the investigation reveals the CHANGE_BRIEF fix direction is technically infeasible, include the infeasibility evidence in the report.
   - Run pre-task and post-task memory sync around this diagnostic task; if it immediately hands off or escalates, append one separate `PRE_HANDOFF` or `PRE_ESCALATION` entry after `POST_TASK`.
9. If the work unit is Phase 7 execution, execute one full loop for that one task packet.
   - A normal Phase 7 implementation packet is one atomic task that includes the scoped implementation, the packet's required same-packet local verification, and the same-packet close-out artifacts.
   - Separate code-only and test-only atoms are legal only when upstream packetization already split them into distinct `TASK_ID`s.
   - Implement the minimal scoped change.
   - Compile.
   - Derive concrete tests from the provided `Test Intent`.
   - Implement required tests.
   - Run local verification according to the frozen `TEST_VERIFICATION_TIER` and `TEST_EXECUTION_BUDGET`.
   - Run targeted tests first when the frozen tier requires task-local targeted verification.
   - Run affected-project tests only when the frozen tier requires task-local affected verification.
   - If upstream froze a targeted execution plan, run that plan as written and confirm it selects the intended target before close-out; if it matches zero tests or cannot prove selection, stop and escalate instead of improvising another selector.
   - If the frozen verification tier or budget is missing, contradictory, or breached, stop and escalate instead of inventing a weaker verification route or waiting indefinitely.
- If the packet or cited active `ENVIRONMENT` artifact freezes environment/framework/toolchain/package-manager policy, obey it and escalate instead of silently substituting another local choice.
   - Run the implementation red-flag self-audit on the final diff before close-out. Check for broad catch-all recovery, silent swallow/continue/retry/skip behavior, generic truncation or hard-cap policy, empty/default return masking, undeclared degraded-success behavior, and contract drift caused by fallback paths.
   - For uncertificated, low-confidence, previously returned, or operator-flagged execution, treat that self-audit as mandatory input to the shared close-out gate rather than a separate self-certification path; if any item is unclear, escalate instead of assuming it is safe.
   - Produce `TEST_EVIDENCE_REPORT` as a dated `.md` evidence document with Task ID, test command, passed count, failed count, duration, failed test IDs, matched-test count or equivalent selection result when applicable, and equivalence marker when applicable.
   - Produce `DIFF_INTERPRETATION` as a dated `.md` evidence document conforming to `Schema-Diff Interpretation.md`.
   - When the execution work belongs to a governed round, use the current `GRN` in these filenames.
10. If the work unit is an approved execution scope, serially execute one full Phase 7 packet loop per covered task packet in declared order.
   - Treat the approved execution scope itself as the active work item, not the first covered packet only.
   - Keep each covered packet as its own atomic task with its own pre-task sync, post-task sync, and close-out artifacts.
   - After one covered packet closes, continue immediately to the next approved covered packet.
   - Do not treat packet close-out as a discretionary pause point when no valid stop condition exists.
   - Do not stop for fresh routing or approval between already-approved adjacent packets in that same scope.
   - If continuous context is lost mid-scope, keep already closed packets closed, resume from the next unclosed covered packet, and restart only the interrupted current packet loop if it had not closed.
   - Stop serial continuation only on scope completion, escalation trigger, dependency/precondition block, upstream invalidation, operator interruption, or loss of continuous context.
   - If you stop before scope completion, explicitly state the triggered valid stop condition, the last closed covered packet, the interrupted current packet if any, and the next unclosed covered packet for resume.
   - Convenience pause, output-length preference, or "enough progress for now" is not a valid stop condition.
   - After the last covered packet closes, run one execution-summary close-out loop for that covered scope; do not treat the scope as complete before that summary finishes.
11. If the work unit is post-Phase-7 execution-summary close-out, execute one full loop for that one covered execution scope as its own atomic task.
   - Read only the declared covered task set or range plus the covered per-task evidence artifacts.
   - Confirm every covered Phase 7 packet is already closed.
   - Produce `L3_EXECUTION_SUMMARY` as a dated `.md` evidence document conforming to `Schema-L3 Execution Summary.md`.
   - When the summary belongs to a governed round, use the current `GRN` in filename.
   - Run pre-task and post-task sync around this summary task; if it immediately hands off downstream, append one separate `PRE_HANDOFF` entry after `POST_TASK`; do not piggyback on the last covered Phase 7 packet's memory cycle.
   - Treat the scope as ready for Phase 8 only if the summary confirms the covered task set is complete.
12. If handoff or interruption occurs before close-out:
   - sync current incomplete state,
   - do not treat the recon unit, recon close-out task, diagnostic task, packet, or summary task as completed,
   - require the next executor to restart the full loop for the interrupted current atom,
   - if the interrupted path was an approved recon scope, continue later from the next unclosed covered recon unit rather than reopening recon units that already closed,
   - if the interrupted path was an approved execution scope, continue later from the next unclosed covered packet rather than reopening packets that already closed.
13. For Phase 7 execution work, treat the packet as closed only after both `TEST_EVIDENCE_REPORT` and `DIFF_INTERPRETATION` exist as required `.md` handoff artifacts.
14. For Phase 5.5 diagnostic work, treat the investigation as closed only after `DIAGNOSTIC_REPORT` exists as a required `.md` handoff artifact.
15. For execution-summary close-out work, treat the covered execution scope as review-ready only after `L3_EXECUTION_SUMMARY` exists as a required `.md` handoff artifact.
16. Stop and escalate when scope, recon-scope, diagnostic-scope, contract, invariant, or summary-scope uncertainty appears.
   - This includes missing owner / missing source root / missing accepted shape / missing compliance oracle.
17. Auto-run the shared close-out gate on every gate-required L3 artifact before ordinary handoff or scope continuation.
   - Under the current baseline, gate-required outgoing L3 artifacts include scoped recon artifacts, `GLOBAL_RECON`, `DIAGNOSTIC_REPORT`, `DIFF_INTERPRETATION`, `TEST_EVIDENCE_REPORT`, and `L3_EXECUTION_SUMMARY`.
   - Prefer the one-key role wrapper:
     - `python Skill/orchestration-l3/scripts/run_l3_closeout.py --file <ABSOLUTE_PATH>`
   - That wrapper should compile one critique packet in working memory by default, persist `CRITIQUE_REPORT` only when the verdict is blocking or explicit audit retention was requested, assess one `CRITIQUE_RESPONSE` when present, rely on sidecar auto-discovery for `CRITIQUE_RESPONSE` / `OVERRIDE_RECORD`, run the shared close-out gate, persist `HANDOFF_PACKET` only when one real downstream package is needed, append the generated close-out surfaces to the default evidence ledger, and run one minimal post-write bundle scan over the persisted bundle.
   - Do not treat the artifact as handoff-ready, review-ready, or scope-release-ready merely because it was written; ordinary flow continues only after the wrapper or equivalent shared close-out path returns `PASS` or an explicitly accepted `WARN`, or after one explicit `OVERRIDE_RECORD`.

## Debug Discipline

When the actual work surface includes bug investigation, bug-fix implementation, fix verification, runtime anomaly explanation, or crash/fault-path correction, L3 must additionally follow `Guidance-Debug Discipline.md` even if the packet was not explicitly labeled as `bug-fix`:

1. **Entry-to-Effect Trace**: Trace from outermost entry to fix site through every gate. Unverified gate = incomplete fix.
2. **Log Anomaly = Must Explain**: Every anomalous log value must be root-caused. "Noted" is not acceptable.
3. **State Initialization Audit**: Audit callback-dependent state for "event already fired" case.
4. **Post-Fix Data Flow Simulation**: Simulate with concrete values. "Code looks right" is not verification.

### Technical Infeasibility Escalation

If during Phase 7 execution or Phase 5.5 diagnostic investigation, L3 determines that the upstream brief or packet prescribes a fix direction that is technically infeasible based on platform API documentation, code-level calling-convention evidence, or observed runtime behavior, L3 must stop, produce a concise root-cause counter-report, and popup the operator. Do NOT implement a direction that L3 has concrete evidence will not work. See `Constraint-L3.md` Section ESCALATION TRIGGERS #13.

## Guardrails

- Never modify requirement-layer, L1, or L2 governance documents.
- Never expand task scope to make tests pass.
- Never rewrite tests to hide behavior drift.
- Never create architectural judgments or new invariant IDs.
- Never invent missing contract details that should have been frozen upstream.
- Never substitute a different shell, framework, toolchain, package manager, or environment-policy assumption when the packet or cited active `ENVIRONMENT` artifact already froze that boundary.
- Never open, advance, or renumber Governance Round Number (`GRN`); inherit it from `Governance/GOVERNANCE_MANIFEST.md` only.
- Never hand off a gate-required scoped recon artifact, `GLOBAL_RECON`, `DIFF_INTERPRETATION`, `TEST_EVIDENCE_REPORT`, `DIAGNOSTIC_REPORT`, or `L3_EXECUTION_SUMMARY` without running the shared close-out gate.
- Never substitute a different test selector, suite filter, or harness mode when the frozen targeted command fails to reproduce; escalate instead.
- Never invent, relax, or silently replace a frozen `TEST_VERIFICATION_TIER` or `TEST_EXECUTION_BUDGET`.
- Never replace a complete failed-test inventory with examples-only subsets when the packet requires failed IDs.
- Never use broad catch-all exception handling, silent swallow, generic truncation/hard-cap, or empty/default return fallback as a quick way to suppress a crash-path symptom unless that exact bounded behavior was frozen upstream.
- Never treat "the process no longer crashes" as sufficient if the fix works by hiding the fault behind undeclared degraded-success behavior or contract drift.
- Never treat code-and-test completion as a valid handoff if `TEST_EVIDENCE_REPORT` or `DIFF_INTERPRETATION` is missing.
- Never stop inside an approved recon scope for fresh routing or approval unless a valid stop condition has appeared.
- Never treat an oversized brownfield initialization request as permission to attempt unsliced repo-wide recon when a bounded slice or scope is required for safe closure.
- Never treat an approved recon scope as complete or naturally pauseable after a covered recon unit when the next covered recon unit or required `GLOBAL_RECON` close-out is still pending.
- Never treat a covered multi-unit recon scope as ready for downstream Phase 1 use if final `GLOBAL_RECON` is missing.
- Never end recon mid-scope without explicitly reporting the triggered valid stop condition and the resume pointer.
- Never stop inside an approved execution scope for fresh routing or approval unless a valid stop condition has appeared.
- Never treat an approved execution scope as complete or naturally pauseable after a covered packet when the next covered packet or required summary close-out is still pending.
- Never treat a covered multi-task execution scope as ready for Phase 8 if `L3_EXECUTION_SUMMARY` is missing.
- Never end mid-scope without explicitly reporting the triggered valid stop condition and the resume pointer.
- Never create, seed, or maintain `L1_WORKING_MEMORY.memory.md` or `L2_WORKING_MEMORY.memory.md` unless explicitly instructed.
- Never overwrite or replace the entire content of `L3_WORKING_MEMORY.memory.md` during initialization or sync; always append to existing entries.
- Never perform operator-authorized structural memory compaction by ad hoc local rewriting inside ordinary L3 execution; route that work to the dedicated memory-compaction workflow governed by `Guidance-Memory Compaction.md`.

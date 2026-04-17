---
name: orchestration-router
description: Route AI agentic coding work into the correct orchestration path based on role (L1/L2/L3), project state (greenfield/from-scratch vs brownfield/existing code), and current artifact state. Use when starting a project, resuming a paused orchestration workflow, or deciding which governance or execution artifact should be produced next.
---

# Orchestration Router

Use this skill to identify the active orchestration role, the correct entry mode, and the next authoritative artifact to produce.

## Canonical Rule Source

Treat the repository-local `Orchestration/` directory as the only reusable rule source.

Start with:

- `Version-Manifest.md`
- `0. Pipeline-AI Agentic Coding.md`
- `Guidance-Document Governance.md`
- `Schema-Initial Recon Request.md` when oversized brownfield startup narrowing is in scope
- `Schema-Governance Manifest.md` when routing project-local governed artifacts or active governance-round continuation

Load only the role-specific files needed by the routing result.

Do not copy rule text into project governance documents. Do not invent alternate rule sources.

If the target project is new and `Governance/` does not exist yet, bootstrap the governance root first.
When creating or updating governance documents, follow `Guidance-Document Governance.md` for naming, versioning, dating, traceability, and centralization discipline.

## Routing Workflow

1. Classify the requested work by role.
   - Debug discipline: if the actual work characteristics indicate symptom investigation, runtime anomaly explanation, crash/fault-path correction, bug-fix planning, bug-fix implementation, fix verification, or fix-adequacy review, load `Guidance-Debug Discipline.md` automatically alongside the resolved role's constraints. Do not wait for the operator to label the task as `bug-fix`. Debug discipline applies cross-role and does not change role selection.
   - If the work is a localized defect and the root cause is still symptom-inferred rather than evidence-confirmed, prefer the smallest L1-routed diagnostic-first path (`Phase 5.5`) before expanding into broader L2 planning or multi-packet execution design.
   - Anti-performative evidence discipline: for any routed L1/L2/L3 work that will assert facts, verification, completion, blocker status, or search breadth, load `Guidance-Anti-Performative Evidence.md` automatically alongside the resolved role's constraints. Do not wait for the operator to ask for stricter evidence hygiene.
   - Shared close-out gate: if the resolved work is closing or handing off a gate-required artifact under the active pipeline baseline, route through the shared close-out gate. That gate composes validator status, critic requirement when applicable, critique-response state when applicable, response assessment when present, and override state when present.
   - Critic overlay: if the resolved artifact family is critic-required under the active baseline, the shared close-out gate must include one bounded critic pass after validator gating and before ordinary downstream handoff or approval. Critique rework returns first to the original owner role; critique is not a replacement for review authority.
   - External requirement layer: `Intention`, `PRD`, `Future`
- L1: `INITIAL_RECON_REQUEST`, `ARCH_STATE`, compatibility review over L2-produced `COMPATIBILITY_CHECK`, `CHANGE_BRIEF`, Phase 5.5 diagnostic routing decision, Phase 6.3 Planning Review Gate, `ENVIRONMENT`, approved L1 work-scope continuation, `L1_WORK_SUMMARY`, `Governance/GOVERNANCE_MANIFEST.md` maintenance
   - L2: requirement-refresh packetization for L1 intake, `COMPATIBILITY_CHECK`, `TASK_SPLIT_STRATEGY`, `TASK_TREE`, task decomposition atomicity check, handoff packet design, test intent, approved L2 work-scope continuation, `L2_WORK_SUMMARY`
   - L3: scoped recon, approved recon-scope continuation, Phase 5.5 diagnostic investigation, single-task implementation, approved execution-scope continuation, unit tests, `DIFF_INTERPRETATION`, test evidence, `GLOBAL_RECON`, `L3_EXECUTION_SUMMARY`
   - If an existing `L1_REWORK_BRIEF` already declares `REWORK_CLASS`, use that class to avoid over-routing evidence-only or artifact-only redo into unnecessary implementation reopen or L2 replanning.
2. Determine project state.
   - Read [references/mode-selection.md](./references/mode-selection.md) when uncertain.
   - If the project is brownfield and the existing surface is too large for one safe initialization pass, do not default to whole-project startup; prefer the smallest bounded target slice that can legally start recon/governance.
3. Bootstrap governance root when needed.
   - For a new project dive-in, if `Governance/` is absent, create:
     - `Governance/`
   - Do not pre-create or seed role-local memory files for ordinary L1/L2/L3 execution.
   - Each role creates only its own `*_WORKING_MEMORY.memory.md` on first initialization if absent.
   - Do not create extra memory backup directories as part of bootstrap.
4. Identify the active checkpoint.
   - If project-local governed artifacts are in scope, resolve the active governance baseline from `Governance/GOVERNANCE_MANIFEST.md` first.
   - Use the current Governance Round Number (`GRN`) and active artifact pointers from that manifest as the primary source of truth for current project-governance state.
   - Reuse valid authoritative artifacts if they already exist.
   - Ignore ad hoc drafts that are not part of the active governance baseline.
   - If governed work is requested but no active `GRN` exists yet, route to L1 or higher governance role to open the round rather than inventing one in routing.
   - If raw feedback / logs / user reports need normalization before L1 governance judgment, route that intake packetization to L2 before asking L1 to decide cycle entry.
  - If brownfield initialization is oversized and no authoritative reconstruction exists yet, first route to L1 for one bounded `INITIAL_RECON_REQUEST` instead of forcing immediate whole-project `GLOBAL_RECON` or premature multi-unit recon planning.
  - If one bounded `INITIAL_RECON_REQUEST` already exists, route next to one bounded Phase 0 recon step under that request rather than inflating it into `RECON_SCOPE_SCHEMA`.
  - Use `RECON_SCOPE_SCHEMA` only when multiple approved recon units and their continuation order are already intentionally frozen upstream.
  - If the repository is so large that no bounded initial recon request or bounded recon slice has been named yet, stop for scope narrowing instead of routing into repo-wide initialization.
    - If a covered compatibility package already exists but still needs compatibility conclusion review, route to L1 rather than re-running L2 by default.
   - If a gate-required governed artifact already exists but its shared close-out gate result, required critique handling, governed `HANDOFF_PACKET`, or whole-bundle one-key close-out sidecars are missing, route back to the producing role's one-key close-out path instead of advancing by filename presence alone.
    - If an approved L3 recon scope already exists, keep routing within that same recon continuation path instead of forcing fresh recon-unit-by-recon-unit rerouting.
    - If a covered recon scope is otherwise complete but final `GLOBAL_RECON` close-out is still missing, route that close-out back to L3 before Phase 1.
    - If an approved L1 work scope already exists, keep routing within that same L1 continuation path instead of forcing fresh document-atom-by-document-atom rerouting.
    - If a covered L1 work scope is otherwise complete but `L1_WORK_SUMMARY` or its governed `HANDOFF_PACKET` is still missing, route that close-out back to L1 before the next downstream phase.
    - If an approved L2 work scope already exists, keep routing within that same L2 continuation path instead of forcing fresh planning-atom-by-planning-atom rerouting.
    - If a covered L2 work scope is otherwise complete but `L2_WORK_SUMMARY` or its governed `HANDOFF_PACKET` is still missing, route that close-out back to L2 before downstream handoff.
   - If `TASK_SPLIT_STRATEGY` and `TASK_TREE` are complete but the Phase 6.3 Planning Review Gate is still pending, route that gate to L1 before Phase 7.
5. Load the canonical files for the resolved role.
6. Return the next artifact or action, not a full redesign.

## Routing Output

Return a compact routing result with:

- Active role
- Project state
- Current phase
- Current `GRN` when a governed round exists
- Canonical files to open next
- Artifact to produce or update
- Artifacts that remain out of scope

## Sibling Skills

When the route is resolved, prefer using the corresponding role skill:

- `$orchestration-l1`
- `$orchestration-l2`
- `$orchestration-l3`

## Guardrails

- Keep requirement-layer artifacts outside L1/L2/L3 ownership.
- Do not route review, approval, rejection, or revision of L1-owned artifacts to L2; route those to L1 or explicit meta-governance handling.
- Do not interpret every `REWORK_REQUIRED` as full implementation reopen; if the active `L1_REWORK_BRIEF` class is artifact-only, summary-only, or evidence-only, keep routing on the minimal corrective path.
- Do not force a fresh re-route between already-approved adjacent L1 atoms inside the same declared L1 work scope, adjacent L2 atoms inside the same declared L2 work scope, adjacent L3 recon units inside the same declared recon scope, or adjacent L3 packets inside the same declared execution scope, unless a blocker, interruption, invalidation, or scope boundary is reached.
- Treat greenfield and brownfield as entry differences, not separate governance systems.
- Treat oversized brownfield initialization as an incremental routing problem: bootstrap minimally, then start from one bounded `INITIAL_RECON_REQUEST` or the smallest sufficient already-approved recon slice rather than a whole-repo sweep.
- Treat `Governance/` as mandatory bootstrap state for a new project, and treat each role-local `*.memory.md` file as mandatory only when its owning role first initializes.
- Treat `Governance/GOVERNANCE_MANIFEST.md` as the primary current-round checkpoint for project-local governance state; do not route by directory scanning first when a manifest exists.
- Stop and ask for clarification only if the requested artifact cannot be mapped to a role.

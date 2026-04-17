---
name: legacy-memory-governor
description: Compact and govern project-local role memory and historical governance documents into SQLite. Use when oversized `*.memory.md` files need structural compaction under the `new + concise old + archive link` model, or when historical governance documents under one project-local `Governance/` directory should be archived by family while current working state stays on disk.
---

# SQLite Legacy Memory Governor

Use this skill when the user wants to govern:
- oversized role-local memory files such as:
  - `L1_WORKING_MEMORY.memory.md`
  - `L2_WORKING_MEMORY.memory.md`
  - `L3_WORKING_MEMORY.memory.md`
- historical governance documents under one project-local `Governance/` directory
- round-local evidence files under `Governance/Artifacts/` when they are no longer needed on surface

This skill treats legacy governance storage as:
- one project-local database file under `Governance/legacy-memory.sqlite3`
- `Python` as the main script runtime
- one caller-resolved `Python` interpreter
- append-only archival with durable in-file / in-directory lookup hints
- `SQLite` as the only approved archive backend

This skill is an execution-layer maintainer, not a trigger source.

The canonical automatic trigger for this skill is:
- the `L1` post-close-out maintenance hook,
- after a formally closed governance cycle reaches terminal close-out,
- under the conditions frozen in `Constraint-System.md`, `Guidance-Memory Compaction.md`, and `orchestration-l1`.

## What This Skill Does

In `memory` mode it:
- detects the current project from the target memory file path
- detects the current role from the target memory file name
- creates one per-project per-role memory-block archive table
- classifies role-local memory into semantic `block family + lineage` groups using heading plus body content
- incrementally stores all compacted legacy detail blocks into `SQLite`
- rewrites the markdown file into:
  - newer full-fidelity blocks
  - concise historical digest blocks
  - one durable archive index block

In `governance-history` mode it:
- scans one project-local `Governance/` tree
- classifies historical governance documents by coarse document family while preserving meaningful lineage as archive lookup metadata
- creates one per-project per-family archive table
- archives historical governance documents by family under the automatic governance-history policy instead of leaving one latest surface file per lineage by default
- archives older governance files into `SQLite`
- archives text evidence artifacts under `Governance/Artifacts/` into `SQLite`
- refreshes one generated governance-history index file in the same `Governance/` root

In `post-governance` mode it:
- runs the approved `L1` post-close-out maintenance path for one project-local `Governance/` root
- also supports superseded-round governance cleanup after one newer round has already become the manifest-selected current round
- executes `governance-history` first
- then executes one `memory` pass for each existing approved role-local `*.memory.md` file in stable role order (`L1`, `L2`, `L3`)
- then executes one residual governance-surface review over dated / versioned / historical markdown that still remains on surface
- archives those residual governance-surface candidates explicitly when needed
- then executes one final `governance-history` convergence check
- repeats that maintenance pass until both the automatic governance-history surface and the residual governance-surface review converge or the configured convergence-pass limit is reached

## When To Use It

Use this skill when at least one of the following is true:
- the user explicitly wants `legacy memory` governance or compression
- the user wants historical governance documents archived into `SQLite`
- the user wants `Governance/Artifacts/` evidence files archived into `SQLite`
- the user wants current project governance storage normalized under each project-local `Governance/`
- `L1` has already completed formal cycle close-out and is now running the approved post-close-out maintenance hook
- one older blocked / rework-terminated round has already been superseded by a newer current round and its no-longer-active governance markdown should be archived off surface

Do **not** use this skill for:
- cross-project governance merging into one shared database file
- cross-role memory merging into one table
- importing or depending on non-`SQLite` legacy archive backends
- semantic summarization of unrelated project documents
- triggering maintenance from the current in-flight governance cycle that has not reached terminal close-out and has not yet been superseded by a newer current round

## Default Policy

Unless the user says otherwise, use these defaults:
- database file: `<workspace>/Governance/legacy-memory.sqlite3`
- archive mode: append-only with hash deduplication
- main runtime: `Python`
- default interpreter resolution:
  - `-PythonPath`
  - `python` from current environment / `PATH`
  - optional `conda run` only when explicitly requested

Memory mode defaults:
- target file: one role-local `*.memory.md` file at a time
- table name: `<project>__<role>__memory_blocks`
- compaction threshold:
  - file size greater than `16384` bytes
  - or total line count greater than `500`
- retain in markdown:
  - protected anchor sections in full
  - newest full-fidelity block per active `block family`
  - concise historical digest blocks per archived `block family`
- rewrite style:
  - follow `new + concise old + archive link`
  - compact by semantic block family, not by whole-file one-shot summary
  - use coarse family retention so rolling result / intent sections do not keep one full block per tiny route lineage
  - when headings are generic, classify by body semantics rather than treating the heading label as authoritative
  - generic headings such as dated entries, `Active Packet Execution`, `Packet Close-Out`, `Actual Result`, and `Next Intended Action` may still be compactible historical blocks when their bodies describe past execution state rather than current anchors

Governance-history mode defaults:
- target directory: one `Governance/` root at a time
- table name: `<project>__governance__<family>`
- act only on historical / versioned / dated governance documents
- keep canonical unversioned anchors in place
- use coarse families such as `L1_HANDOFF`, `L1_REWORK`, and `TASK_TREE`
- store `Report/` and `Feedback/` evidence in one shared coarse family:
  - `REPORT_FEEDBACK`
  - with row-level fields such as `signal_kind` and `reporter`
- `L1_REWORK` is archival-only: all versioned `L1_REWORK*` files should go into `SQLite`
- archive historical governance documents by family; keep lineage only as an archive lookup key, not as the default surface-retention key
- archive older governance files into `SQLite`
- archive eligible text evidence artifacts under `Governance/Artifacts/` into `SQLite` under the coarse family `ARTIFACTS`
- do not suppress archival-eligible governance-history documents merely because the aggregate candidate bytes are small
- preserve meaningful task / scope lineage when suffixes are prefixed by round markers such as `R000x_SCOPE-...` or `R000x_TASK-...`
- refresh one `Archived Governance History Index.md` file in the `Governance/` root

Post-close-out maintenance defaults:
- if called by the `L1` post-close-out maintenance hook, the canonical automatic path is `post-governance`
- the same `post-governance` path may also be used for superseded-round cleanup after the manifest has already advanced to a newer current round
- that path must execute in this order:
  - first `governance-history`
  - then one `memory` pass for each existing approved role-local memory file in stable role order (`L1`, `L2`, `L3`)
  - then one residual governance-surface review over remaining dated / versioned / historical markdown
  - archive any such residual governance-surface candidates explicitly when needed
  - then one final `governance-history` convergence check
- if `-Apply` is active and the final convergence check still finds automatic-scan historical-governance candidates on surface, the path must continue until convergence or the configured pass cap is reached
- post-close-out maintenance is not semantically complete unless both:
  - the final convergence check reports that no automatic-scan historical-governance candidates remain on surface under the active retention policy
  - the residual governance-surface review finds no remaining dated / versioned / historical governance markdown that still requires explicit archival
- superseded-round cleanup must archive only governance markdown that is no longer the active manifest-selected surface; it must not be misreported as approval of the superseded round
- in that automatic path:
  - skip missing role-local memory files
  - evaluate each existing role-local memory file independently against the threshold / archival-candidate rules
  - apply compaction to every existing role-local memory file that qualifies

See [references/storage-policy.md](./references/storage-policy.md) when you need the exact storage fields, archive index format, or naming rules.

## Workflow

1. Identify the operating mode.
   - `memory` mode:
     - Work on exactly one `*.memory.md` file per run.
     - Infer the role from the file name.
   - `governance-history` mode:
     - Work on exactly one `Governance/` directory per run.
     - Archive only historical governance documents in that tree.
   - `post-governance` mode:
     - Work on exactly one `Governance/` directory per run.
     - Use only for the approved `L1` post-close-out maintenance hook.
     - Run `governance-history`, then the eligible role-local `memory` passes, then one residual governance-surface review, then a final `governance-history` convergence check.
     - Continue until both the automatic governance-history surface and the residual governance-surface review converge or the configured convergence-pass cap is reached.
   - In both modes:
   - infer the project from the workspace path that contains `Governance/`
   - keep the database file inside that same project-local `Governance/`
   - If invoked from the `L1` post-close-out maintenance hook:
     - prefer the wrapper's `post-governance` mode over ad hoc manual sequencing,
     - treat `governance-history` as the first maintenance leg,
     - treat compaction checks for each existing approved role-local `*.memory.md` file as the subsequent maintenance legs in stable role order (`L1`, `L2`, `L3`),
     - run one residual governance-surface review before the final convergence check so operator-obvious residual historical files are not left behind merely because the narrower automatic-scan classifier missed them,
     - finish with a governance-history convergence check rather than assuming one maintenance pass is enough,
     - skip any missing role-local memory file rather than creating it only for maintenance.

2. Run the wrapper.
   - Use:
   - `scripts/run_govern_legacy_memory.ps1`
   - This wrapper resolves a usable `Python` interpreter from the current execution context, unless `-PythonPath` is explicitly provided.

3. Dry-run before apply when inspection is needed.
   - Dry-run will parse and plan the refinement without rewriting the file.
   - Use `-Apply` only when actual rewrite plus database append is intended.
   - Exception:
     - when the caller is the approved `L1` post-close-out maintenance hook, `post-governance -Apply` is the canonical automatic maintenance operation.
   - If the file exceeds threshold but the dry-run result says `no-archivable-blocks-after-family-retention`, do not assume that outcome is correct purely from heading labels.
   - In hybrid files that keep an old `##` heading preamble but append newer `ENTRY_DATE:` entries underneath, treat the append-structured entries as the compaction units rather than one trailing heading-owned block.
   - Inspect whether the body actually contains repeated dated history, packet execution history, close-out history, or result-history blocks.
   - If it does, treat that as a classifier gap and update the classifier before accepting the `no-op`.

4. Verify outcomes.
  - `memory` mode:
     - confirm the markdown file still keeps newer working memory in full-fidelity form
     - confirm a `Concise Historical Digest` block was refreshed
     - confirm an `Archived Legacy Memory Index` block was refreshed
     - confirm archived rows were appended to the correct per-project per-role table in `SQLite`
     - confirm archived rows carry `block_family` and `lineage_key`
     - confirm generic headings were classified by content semantics when needed rather than being blindly retained
     - confirm no cross-role mixing occurred
- `governance-history` mode:
  - confirm only historical governance files were selected
  - confirm automatic scan always protected manifest-selected `ACTIVE_ARTIFACTS`
  - confirm automatic scan did not select the latest same-lineage current-round governance markdown while the manifest `CURRENT_ROUND` was not yet `CLOSED`, even if that markdown was not yet listed in `ACTIVE_ARTIFACTS`
  - confirm older same-lineage current-round governance markdown did not remain protected merely because it belonged to the current round
  - confirm automatic scan did not select current-round `Governance/Artifacts/` evidence while the manifest `CURRENT_ROUND` was not yet `CLOSED`
  - confirm archived files were appended to the correct per-project per-family tables in `SQLite`
     - confirm `Archived Governance History Index.md` was refreshed
     - confirm no cross-project mixing occurred
   - `post-governance` mode:
     - confirm the first governance-history leg and the final convergence check both returned valid JSON
     - confirm the residual governance-surface review reports no remaining candidate files after apply
     - confirm the final convergence check reports no remaining automatic-scan historical-governance candidates on surface
     - confirm the path either converged or reported `applied-needs-followup`
     - confirm each existing approved role-local memory file was evaluated in stable role order
     - confirm no missing role-local memory file was created only for maintenance

## Commands

Dry-run example:

```powershell
& ".\Skill\legacy-memory-governor\scripts\run_govern_legacy_memory.ps1" `
  -Mode memory `
  -MemoryFile ".\Governance\L1_WORKING_MEMORY.memory.md"
```

Apply example:

```powershell
& ".\Skill\legacy-memory-governor\scripts\run_govern_legacy_memory.ps1" `
  -Mode memory `
  -MemoryFile ".\Governance\L1_WORKING_MEMORY.memory.md" `
  -Apply
```

Governance-history dry-run example:

```powershell
& ".\Skill\legacy-memory-governor\scripts\run_govern_legacy_memory.ps1" `
  -Mode governance-history `
  -GovernanceDir ".\Governance"
```

Governance-history apply example:

```powershell
& ".\Skill\legacy-memory-governor\scripts\run_govern_legacy_memory.ps1" `
  -Mode governance-history `
  -GovernanceDir ".\Governance" `
  -Apply
```

Post-governance dry-run example:

```powershell
& ".\Skill\legacy-memory-governor\scripts\run_govern_legacy_memory.ps1" `
  -Mode post-governance `
  -GovernanceDir ".\Governance"
```

Post-governance apply example:

```powershell
& ".\Skill\legacy-memory-governor\scripts\run_govern_legacy_memory.ps1" `
  -Mode post-governance `
  -GovernanceDir ".\Governance" `
  -Apply
```

Explicit Python-path example:

```powershell
& ".\Skill\legacy-memory-governor\scripts\run_govern_legacy_memory.ps1" `
  -Mode memory `
  -PythonPath $env:PYTHON_EXE `
  -MemoryFile ".\Governance\L1_WORKING_MEMORY.memory.md" `
  -Apply
```

## Safety Rules

- Never store data outside the owning project-local `Governance/legacy-memory.sqlite3` file unless the user explicitly overrides it.
- Never mix `L1`, `L2`, and `L3` memory content in one table.
- Never mix different governance document families in one table.
- Never rebuild or replace an existing table for ordinary maintenance.
- Never discard archived details without first persisting them into `SQLite`.
- Never remove all concise historical context from the markdown file.
- Never reduce a compacted memory file to only an archive pointer.
- Never delete canonical unversioned governance anchors in governance-history mode.
- Never treat this skill as a daemon, watcher, or self-triggering automation source.
- Never run automatic maintenance from non-terminal states such as `REWORK_REQUIRED`, `REVIEW_BLOCKED_MISSING_INPUT`, `REQUIRE_ADR`, or any still-in-flight cycle.
- If no usable `Python` interpreter can be resolved, stop and report that the execution environment is not ready. Use `-PythonPath`.
- If a non-`SQLite` legacy archive directory such as `Governance/.lancedb-legacy-memory` still exists, stop and report it as unsupported under the `SQLite`-only policy.
- If the file or directory is below threshold / has no archival candidates, report a no-op instead of forcing compaction unless the user explicitly asks for force behavior.
- In `memory` mode, `below threshold` means:
  - not greater than `16384` bytes,
  - and not greater than `500` lines.

## Resources

- wrapper: [scripts/run_govern_legacy_memory.ps1](./scripts/run_govern_legacy_memory.ps1)
- core logic: [scripts/govern_legacy_memory.py](./scripts/govern_legacy_memory.py)
- storage rules: [references/storage-policy.md](./references/storage-policy.md)

# Storage Policy

## Default Database File

- `<workspace>/Governance/legacy-memory.sqlite3`

## Approved Storage Engine

- `SQLite` only
- non-`SQLite` legacy archive stores under `Governance/` are unsupported for ordinary maintenance

## Table Naming

Memory mode tables:
- `<project>__<role>__memory_blocks`

Governance-history mode tables:
- `<project>__governance__<family>`

Examples:
- `csharptsfinput__l1__memory_blocks`
- `csharptsfinput__l2__memory_blocks`
- `csharptsfinput__governance__change_brief`
- `csharptsfinput__governance__diff_interpretation`

## Default Retention Policy

- compact memory when either condition is true:
  - the source file exceeds `16384` bytes
  - the source file exceeds `500` lines
- preserve protected anchor sections such as `Context`, `Metadata`, `Lessons Learned`, and `Handoff` in full
- allow `Task Log`, `Artifacts Produced`, and historical `History` sections to be compacted into coarse historical families
- classify compactible memory by semantic `block_family`
- classify by content semantics first, not by heading label alone
- generic headings such as dated entries, `Active Packet Execution`, `Packet Close-Out`, `Actual Result`, and `Next Intended Action` may belong to compactible historical families if their bodies record older execution / result / recheck history
- if a `*.memory.md` file mixes legacy `##` headings with later append-structured `ENTRY_DATE:` logs, split compaction blocks from the append-structured entries first; do not let the trailing entry log collapse into one heading-owned mega-block
- retain the newest full-fidelity block for each active `block_family`
- archive all older detail blocks in those families into `SQLite`
- rewrite the markdown file into:
  - protected / current full-fidelity sections
  - `Concise Historical Digest`
  - `Archived Legacy Memory Index`
- if a file is above threshold yet the tool reports no archival candidates while human inspection still finds repeated historical packet/date/result content, treat that as a classifier-gap condition rather than a final no-op

## Governance-History Retention Policy

- operate on one project-local `Governance/` tree
- act only on historical governance files:
  - versioned
  - dated
  - task-local
  - scope-local
  - revisioned
- automatic scan must always protect manifest-selected `ACTIVE_ARTIFACTS`
- automatic scan must not archive the latest same-lineage current-round governance markdown when the manifest `CURRENT_ROUND` is not yet `CLOSED`, even if that markdown is not yet listed in `ACTIVE_ARTIFACTS`
- automatic scan must not treat every current-round revision as protected:
  - older same-lineage current-round governance markdown remains archival-eligible once a newer same-lineage current-round revision exists
- automatic scan must not archive current-round `Governance/Artifacts/` evidence while the manifest `CURRENT_ROUND` is not yet `CLOSED`
- keep canonical unversioned anchors in place
- classify historical governance storage by coarse family, while keeping lineage only as an archive lookup key
- use coarse families such as `L1_HANDOFF`, `L1_REWORK`, and `TASK_TREE`
- `L1_REWORK` is archival-only and does not retain versioned files on disk
- archive historical governance documents by family; do not treat lineage as the default surface-retention key
- archive older documents into per-family tables in `SQLite`
- archive eligible text evidence artifacts under `Governance/Artifacts/` into the coarse family `ARTIFACTS`
- do not keep archival-eligible governance-history documents on surface merely because the aggregate candidate bytes are below a threshold
- preserve meaningful lineage keys for suffixes like `R000x_SCOPE-...` and `R000x_TASK-...` instead of collapsing them to `root`
- refresh one `Archived Governance History Index.md` file in the same `Governance/` root
- after apply, prune empty directories under `Governance/Artifacts/`

## Archive Index Format In `*.memory.md`

Write one generated block:

- `## Archived Legacy Memory Index`
- `db_file`
- `table`
- `batch_id`
- `archived_blocks_this_pass`
- `archived_group_count_this_pass`
- `retained_full_blocks_in_markdown`
- archived family summary bullets
- `lookup_hint`
- `note`

This block is the durable in-file pointer that tells the reader where archived memory now lives in `SQLite`.

## Digest Format In `*.memory.md`

Write one generated block:

- `## Concise Historical Digest`
- one subsection per archived `block_family`
- each subsection includes:
  - covered block count
  - covered lineage count
  - covered date span when available
  - covered title span
  - archive ref
  - compact key snapshots from the archived blocks

This digest keeps concise old state in-file while the detailed old state moves to `SQLite`.

## Row Shape

Memory-mode archived row stores:
- `id`
- `project`
- `role`
- `source_file`
- `source_basename`
- `batch_id`
- `block_order`
- `block_family`
- `lineage_key`
- `heading_title`
- `heading_base`
- `heading_meta`
- `date_hint`
- `digest_md`
- `content_md`
- `content_sha256`
- `char_count`
- `byte_count`
- `archived_at_utc`
- optional artifact fields when the archived row came from `Governance/Artifacts/`:
  - `artifact_round`
  - `artifact_relative_path`
  - `artifact_parent_dir`
  - `artifact_extension`
  - `artifact_kind`

Governance-history archived row stores:
- `id`
- `project`
- `family`
- `lineage_key`
- `signal_kind`
- `reporter`
- `source_file`
- `source_basename`
- `batch_id`
- `version_hint`
- `revision_hint`
- `date_hint`
- `digest_md`
- `content_md`
- `content_sha256`
- `char_count`
- `byte_count`
- `archived_reason`
- `archived_at_utc`

## Incremental Rule

- append only
- deduplicate by `content_sha256`
- never rebuild the whole table for ordinary maintenance
- all compressed details must be preserved in the database before the markdown file is rewritten
- if a non-`SQLite` legacy archive directory such as `Governance/.lancedb-legacy-memory` exists, stop and clean it up before continuing under the `SQLite`-only policy

## Governance-History Index File

Generated file:
- `Governance/Archived Governance History Index.md`

Minimum contents:
- `db_file`
- `refreshed_at_utc`
- one bullet per archived family
- each family bullet records:
  - lineage count
  - table
  - kept file count
  - archived file count
  - retention policy
  - optional lineage summaries when that detail is needed for archive lookup or explicit-file reasoning

## Post-Governance Runtime Expectation

- the approved automatic post-close-out path is one convergence-checked maintenance flow, not one blind single pass
- the same maintenance flow may also be used for superseded-round cleanup after the manifest has already advanced to a newer current round; that cleanup archives no-longer-active historical governance markdown and does not imply that the superseded round was approved
- under automatic scan, the active protection surface is:
  - manifest-selected `ACTIVE_ARTIFACTS`
  - plus the latest same-lineage current-round governance markdown while `CURRENT_ROUND` is not yet `CLOSED`
  - plus current-round `Governance/Artifacts/` evidence while `CURRENT_ROUND` is not yet `CLOSED`
- under automatic scan, older same-lineage current-round markdown does not remain protected merely because it belongs to the current round
- canonical order:
  - `governance-history`
  - each eligible role-local `memory` pass in stable role order
  - one residual governance-surface review over dated / versioned / historical markdown that still remains on surface
  - explicit archival of those residual governance-surface candidates when needed
  - one final `governance-history` convergence check
- if apply mode still leaves automatic-scan historical-governance candidates on surface, or if the residual governance-surface review still finds dated / versioned / historical markdown that should be archived, the maintenance result is incomplete and follow-up is required

## Runtime Rule

- main execution runtime: `Python`
- preferred interpreter source:
  - explicit `-PythonPath`
  - else `python` from current environment / `PATH`
  - optional `conda run` only when explicitly requested by the caller

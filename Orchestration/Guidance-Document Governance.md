# DOCUMENT_GOVERNANCE_GUIDE v2.2

## PURPOSE

Define the canonical guidance for creating and updating governance documents.

This document governs:

- document taxonomy,
- naming,
- round tracking,
- dating,
- structural formatting,
- traceability,
- update procedure,
- centralization of general document-governance rules.

This document does NOT replace document-specific schemas or role constraints.

---

# SCOPE

This guidance applies to:

- canonical orchestration documents under `Orchestration/`,
- role-owned governance artifacts created in project `Governance/`,
- fixed project-local design-baseline documents under `Governance/Design/`,
- governance manifest tracking for project-local execution rounds,
- dated evidence artifacts such as requests, recon outputs, and reports,
- role-local operational memory files.

If a document-specific rule conflicts with this guide:

1. the document-specific schema or rule wins for that document class,
2. this guide remains the fallback for all general authoring and update decisions.

---

# CENTRALIZATION RULE

General document-governance rules must live here.

Other documents must not duplicate general rules about:

- file naming,
- date format,
- governance round number usage,
- traceability footer shape,
- fixed-name vs round-tracked-file policy,
- cross-document baseline synchronization.

Other documents may keep only:

- document-specific rules,
- document-specific exceptions,
- a short reference pointer to this guide when needed.

---

# DOCUMENT TAXONOMY

## 1. Stable Canonical Documents

These are active orchestration source-of-truth documents with fixed filenames.

Examples:

- `0. Pipeline-AI Agentic Coding.md`
- `Constraint-System.md`
- `Constraint-L1.md`
- `Constraint-L2.md`
- `Constraint-L3.md`
- `Schema-*.md`
- `Spec-*.md`
- `Guidance-*.md`
- `Rule-*.md`
- `Version-Manifest.md`

Rules:

- filename is stable,
- active version is shown in the document title,
- active version is tracked in `Version-Manifest.md` when the document is manifest-tracked.

## 2. Governance Manifest

This is the fixed project-local pointer to the current governance baseline.

Canonical file:

- `Governance/GOVERNANCE_MANIFEST.md`

Rules:

- filename is fixed,
- this file tracks the current Governance Round Number (`GRN`),
- this file identifies the currently active project-governance artifacts,
- this file is not itself versioned by filename.

## 3. Fixed Foundational Project Governance Artifacts

These are authoritative project-local governance artifacts that intentionally keep stable filenames because they define long-lived project baselines rather than round-scoped decision snapshots.

Examples:

- `ENVIRONMENT.md`
- `Design/INTENTION.md`
- `Design/FUTURE.md`
- `Design/PRD.md`

Rules:

- filename is fixed,
- the active file is still resolved through `GOVERNANCE_MANIFEST.md`,
- overwrite the same file path when the foundational baseline changes,
- project-local design-baseline carriers under `Governance/Design/` belong to this same fixed-path class,
- their baseline role is authoritative for the current project once they exist,
- do not create `*_R####.md` variants for this class as the normal update path.

## 4. Round-Tracked Project Governance Artifacts

These are authoritative project-local governance artifacts whose filename carries the governance round number instead of a document-local version number.

Examples:

- `ARCH_STATE_R0007.md`
- `COMPATIBILITY_CHECK_R0007.md`
- `CHANGE_BRIEF_R0007.md`
- `TASK_SPLIT_STRATEGY_R0007.md`
- `TASK_TREE_R0007.md`
- `GLOBAL_RECON_R0007.md`

Rules:

- filename includes one `GRN`,
- document-local semantic versions are not used for these files,
- a new file is created only when that artifact is newly produced or refreshed in a later governance round,
- if an artifact remains valid without refresh, `GOVERNANCE_MANIFEST.md` may continue to point to an earlier-round file,
- if the same artifact is revised again within the same open round, overwrite the same file path rather than creating ad hoc suffixes.

## 5. Round-Tracked Dated Evidence Artifacts

These record time-bound observations, scoped reports, review outputs, recon-unit outputs, or other evidence generated within a governance round.

Examples:

- `L3_RECON_UNIT_R0007_module-index_2026-03-21.md`
- `L3_DIFF_INTERPRETATION_R0007_TASK-multitenancy-01_2026-03-21.md`
- `L3_TEST_EVIDENCE_R0007_TASK-multitenancy-01_2026-03-21.md`
- `L3_EXECUTION_SUMMARY_R0007_TASK-multitenancy-01_to_TASK-multitenancy-03_2026-03-21.md`
- `L1_INTEGRATION_REVIEW_R0007_SCOPE-payment-fix_2026-03-21.md`
- `L1_REWORK_BRIEF_R0007_L3_SCOPE-payment-fix_2026-03-21.md`
- `L1_WORK_SUMMARY_R0007_SCOPE-payment-fix_2026-03-21.md`
- `L2_WORK_SUMMARY_R0007_SCOPE-payment-fix_2026-03-21.md`

Rules:

- filename includes both `GRN` and ISO date,
- use them for evidence, requests, recon outputs, reports, or dated review artifacts,
- if the same artifact is regenerated within the same round for the same date and scope, overwrite the same file unless the operator explicitly requires preserving a rejected draft.

## 6. ADR Documents

Examples:

- `ADR_001_stateless_smoke_line_loop_R0007.md`

Rules:

- keep stable numeric identity,
- when ADRs belong to the active project-local design baseline, store them under `Governance/Design/`,
- include a concise slug,
- include the governance round that introduced or refreshed the ADR,
- never renumber existing ADR identities.

## 7. Role-Local Operational Memory

Approved operational memory files are:

- `L1_WORKING_MEMORY.memory.md`
- `L2_WORKING_MEMORY.memory.md`
- `L3_WORKING_MEMORY.memory.md`

Rules:

- fixed filenames,
- role-local ownership only,
- ordinary role initialization may create only the active role's own memory file when it is absent,
- operational only, not authoritative governance artifacts,
- append-structured by default,
- memory revision is tracked in content, not in filename,
- structural compression of old entries is a separate, explicitly operator-authorized maintenance task.

---

# GOVERNANCE ROUND RULES

## 1. Governance Round Number

Governance Round Number (`GRN`) format:

- `R####`

Examples:

- `R0001`
- `R0007`
- `R0421`

## 2. Round Opening Authority

Only `L1` or a higher governance role may:

- create `GOVERNANCE_MANIFEST.md` when absent,
- open a new `GRN`,
- advance `CURRENT_ROUND`,
- declare final round status such as `APPROVED`, `REWORK_REQUIRED`, or `CLOSED`.

## 3. Downstream Inheritance Rule

`L2` and `L3` may not open or advance `GRN`.

They must:

- inherit the current `GRN` from `GOVERNANCE_MANIFEST.md`,
- use that `GRN` in filenames of any new round-tracked artifact they produce,
- update only the manifest fields they are explicitly allowed to refresh by `Schema-Governance Manifest.md`.

## 4. Same-Round Revision Rule

Within one open round:

- do not create per-document semantic versions,
- do not append ad hoc suffixes such as `_v2`, `_draft2`, `_rev3`,
- revise the same artifact by overwriting the same round-tracked path.

## 5. Cross-Round Refresh Rule

When a later round refreshes an artifact:

- create a new file carrying the new `GRN`,
- preserve the older-round file for traceability,
- update `GOVERNANCE_MANIFEST.md` to point to the new active file.

## 6. Active Baseline Resolution Rule

Project-local active governance state is resolved in this order:

1. `Governance/GOVERNANCE_MANIFEST.md`
2. the active artifact path listed there
3. directory scanning only as fallback or recovery, not as the primary contract

---

# NAMING RULES

## 1. Stable Canonical Files

Pattern:

- `<Descriptive Name>.md`

Examples:

- `Constraint-L1.md`
- `Guidance-Unit Test.md`

## 2. Governance Manifest

Pattern:

- `GOVERNANCE_MANIFEST.md`

## 3. Fixed Foundational Project Governance Files

Pattern:

- `<DOC_ID>.md`

Examples:

- `ENVIRONMENT.md`
- `Design/INTENTION.md`
- `Design/FUTURE.md`
- `Design/PRD.md`

## 4. Round-Tracked Governance Files

Pattern:

- `<DOC_ID>_R####.md`

Examples:

- `ARCH_STATE_R0007.md`
- `CHANGE_BRIEF_R0007.md`
- `TASK_TREE_R0007.md`

## 5. Round-Tracked Dated Evidence Files

Pattern:

- `<DOC_ID>_R####_<SCOPE_OR_TASK>_YYYY-MM-DD.md`

Examples:

- `L3_RECON_UNIT_R0007_module-index_2026-03-21.md`
- `L3_DIFF_INTERPRETATION_R0007_TASK-cache-fix_2026-03-21.md`
- `L3_EXECUTION_SUMMARY_R0007_SCOPE-payment-fix_2026-03-21.md`
- `L1_INTEGRATION_REVIEW_R0007_SCOPE-payment-fix_2026-03-21.md`
- `L1_REWORK_BRIEF_R0007_L3_SCOPE-payment-fix_2026-03-21.md`

Keep `<SCOPE_OR_TASK>` traceable to the approved scope, reviewed task range, recon unit, or task packet identity.

## 6. ADR Files

Pattern:

- `ADR_<3-digit>_<short_slug>_R####.md`

Example:

- `ADR_001_stateless_smoke_line_loop_R0007.md`

## 7. Memory Files

Pattern:

- `<ROLE>_WORKING_MEMORY.memory.md`

No round number belongs in the filename.

---

# VERSIONING RULES

## 1. Canonical Orchestration Documents

Manifest-tracked orchestration documents continue to use document-local versions resolved through `Version-Manifest.md`.

## 2. Project Governance Artifacts

Round-tracked project governance artifacts do NOT carry document-local semantic versions in filename or title.

Fixed foundational project governance artifacts such as `Governance/ENVIRONMENT.md`, `Governance/Design/INTENTION.md`, `Governance/Design/FUTURE.md`, and `Governance/Design/PRD.md` keep stable filenames and are refreshed in place.

Their lifecycle is governed by:

- `GRN`,
- `GOVERNANCE_MANIFEST.md`,
- document-specific schema or rule requirements.

## 3. No Mixed Version Model

Do not combine both:

- `CHANGE_BRIEF_R0007.md`, and
- `CHANGE_BRIEF_R0007_v1.2.md`

in the same system.

For round-tracked project artifacts, `GRN` is the only filename-level version signal.

Do not treat both:

- `ENVIRONMENT.md`, and
- `ENVIRONMENT_R0007.md`

as concurrent normal-form active models in the same system.

## 4. Canonical Version Sync

When a manifest-tracked orchestration document changes:

1. update `Version-Manifest.md` in the same change,
2. update any explicit version anchors that remain in live canonical documents.

## 5. Project Baseline Sync

When a round-tracked project governance artifact changes:

1. keep the correct path required by the document class:
   - `Governance/ENVIRONMENT.md` for the fixed foundational environment baseline
   - `*_R####.md` for round-tracked project governance artifacts
2. update `GOVERNANCE_MANIFEST.md` in the same change,
3. do not update `Version-Manifest.md` unless a canonical orchestration document also changed.

---

# DATE RULES

## 1. Date Format

Use ISO date format only:

- `YYYY-MM-DD`

## 2. When Date Belongs in Filename

Put a date in the filename only for:

- evidence artifacts,
- review artifacts,
- recon-unit artifacts,
- requests,
- reports,
- other explicitly time-bound outputs.

## 3. When Date Must Not Be in Filename

Do not put dates in filenames for:

- stable canonical orchestration documents,
- `GOVERNANCE_MANIFEST.md`,
- round-tracked base governance artifacts such as `CHANGE_BRIEF_R0007.md`,
- role-local memory files.

---

# CONTENT STRUCTURE RULES

## 1. Title

Preferred patterns:

- `# <DOC_ID> v<major>.<minor>` for stable canonical orchestration documents,
- `# <DOC_ID>` for round-tracked governance artifacts and dated evidence files,
- `# <DOC_ID>` for `GOVERNANCE_MANIFEST.md`.

## 2. Recommended Round Reference Block

Round-tracked governance artifacts should expose a small machine-readable block near the top:

- `GRN`
- `PRODUCER_ROLE`
- `ARTIFACT_STATUS`
- `SUPERSEDES` when applicable

This is not a document-local version header.

## 3. End Marker

Canonical orchestration documents should end with:

- `# END OF DOCUMENT`

Canonical specs should end with:

- `# END OF SPEC`

## 4. Traceability Footer

If a document consolidates rules from other documents, include a `REFERENCE TRACEABILITY` section.

For manifest-tracked live canonical sources, traceability must resolve the active version through `Version-Manifest.md`.

For project governance artifacts, traceability should resolve the active artifact path through `GOVERNANCE_MANIFEST.md` when applicable.

---

# UPDATE PROCEDURE

When creating or updating a governance document:

1. Classify the document type using `DOCUMENT TAXONOMY`.
2. If the output is a project governance artifact, resolve the current `GRN` from `GOVERNANCE_MANIFEST.md`.
3. If no `GRN` exists yet and the work requires one, stop unless `L1` or higher is opening the round.
4. Apply the correct naming rule.
5. Apply the correct date rule.
6. Check whether a document-specific schema or rule already exists.
7. Update the document body.
8. Update `GOVERNANCE_MANIFEST.md` if a project governance artifact changed.
9. Update `Version-Manifest.md` if a canonical orchestration document changed.
10. Re-scan for stale filenames, stale version anchors, stale manifest pointers, and naming drift.

---

# REFERENCE POINTERS

Use this guide together with:

- `Version-Manifest.md` for active canonical orchestration versions,
- `Schema-Governance Manifest.md` for `GOVERNANCE_MANIFEST.md`,
- `Rule-Versioning-Architecture State.md` for `ARCH_STATE`,
- document-specific schemas such as `Schema-Change Brief.md`, `Schema-Task Tree.md`, and `Schema-L1 Integration Review.md`,
- role constraints for role-specific ownership boundaries.

---

New clarification added in v2.0:

| Section | Source |
|---|---|
| Section Document Taxonomy / Section Governance Round Rules / Section Naming Rules / Section Versioning Rules governance-round migration | Replaced the prior fixed-filename-plus-document-version model for project `Governance/` artifacts with a Governance Round Number (`GRN`) model centered on `GOVERNANCE_MANIFEST.md`, while keeping `Version-Manifest.md` limited to canonical orchestration documents |

---

# END OF DOCUMENT

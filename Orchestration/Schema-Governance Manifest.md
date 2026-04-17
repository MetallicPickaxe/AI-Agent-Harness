# GOVERNANCE_MANIFEST_SCHEMA v1.2

## PURPOSE

Define the authoritative project-local manifest that tracks the active governance round, active phase, and active artifact pointers for one project `Governance/` directory.

This schema governs:

- the fixed `GOVERNANCE_MANIFEST.md` file,
- Governance Round Number (`GRN`) state,
- active artifact pointer rules,
- round ownership boundaries.

It does NOT replace document-specific schemas for the artifacts listed inside the manifest.

---

# DOCUMENT CLASS

Canonical file:

- `Governance/GOVERNANCE_MANIFEST.md`

This file keeps a fixed filename.

It is the primary project-local pointer for active governance state.

---

# REQUIRED STRUCTURE

## 1. DOCUMENT_CONTROL

Must include:

- manifest status,
- owner role,
- last manifest update date.

Allowed owner value:

- `L1_OR_HIGHER`

## 2. CURRENT_ROUND_STATE

Must include:

- `CURRENT_ROUND`
- `OPENED_BY_ROLE`
- `ROUND_STATUS`
- `ACTIVE_PHASE`
- `ROUND_OPEN_DATE`

Allowed `ROUND_STATUS` values:

- `OPEN`
- `IN_PROGRESS`
- `IN_REVIEW`
- `APPROVED`
- `REWORK_REQUIRED`
- `CLOSED`

## 3. ROUND_SUMMARY_POINTERS

Should include when known:

- `LAST_APPROVED_ROUND`
- `LAST_REWORK_ROUND`

## 4. ACTIVE_ARTIFACTS

List the currently active artifact pointer for each relevant doc ID.

Typical examples:

- `INTENTION`
- `FUTURE`
- `PRD`
- `ARCH_STATE`
- `GLOBAL_RECON`
- `COMPATIBILITY_CHECK`
- `CHANGE_BRIEF`
- `TASK_SPLIT_STRATEGY`
- `TASK_TREE`
- `ENVIRONMENT`
- `L3_EXECUTION_SUMMARY`
- `L1_INTEGRATION_REVIEW`
- `L1_REWORK_BRIEF`

Each pointer must include the concrete filename currently treated as active.

## 5. ROUND_HISTORY

Optional but recommended.

May list:

- prior rounds,
- terminal round status,
- successor or superseded round note.

---

# FIELD OWNERSHIP RULES

## 1. L1 or Higher May

- create the manifest when absent,
- open a new `CURRENT_ROUND`,
- advance `CURRENT_ROUND`,
- set terminal round statuses,
- set `LAST_APPROVED_ROUND`,
- set `LAST_REWORK_ROUND`,
- finalize active artifact pointers after L1 review decisions.

## 2. L2 May

Within the current round only:

- refresh `ACTIVE_PHASE` to reflect L2 intake, compatibility, and planning progress,
- register L2-owned outputs such as `COMPATIBILITY_CHECK`, `TASK_SPLIT_STRATEGY`, and `TASK_TREE`,
- refresh `ACTIVE_ARTIFACTS` entries for artifacts L2 legally produced.

L2 may not:

- change `CURRENT_ROUND`,
- change terminal round status,
- rewrite L1-owned active pointers outside its legal output surface.

## 3. L3 May

Within the current round only:

- refresh `ACTIVE_PHASE` to reflect L3 recon, execution, diagnostic, or close-out progress,
- register L3-owned outputs such as recon artifacts, `GLOBAL_RECON`, `DIFF_INTERPRETATION`, `TEST_EVIDENCE_REPORT`, and `L3_EXECUTION_SUMMARY`,
- refresh `ACTIVE_ARTIFACTS` entries for artifacts L3 legally produced.

L3 may not:

- change `CURRENT_ROUND`,
- change terminal round status,
- rewrite L1-owned or L2-owned artifact pointers outside its legal output surface.

---

# RULES

1. `GOVERNANCE_MANIFEST.md` is the primary resolver for current project governance state.
2. If the manifest exists, downstream roles and external modules must resolve the current `GRN` through it before generating or consuming round-tracked project governance artifacts.
3. Every new round-tracked project governance artifact produced in the current round must use the current `GRN`.
4. If an older-round artifact remains active because no refresh was required this round, the manifest must continue to point to that older-round file explicitly.
5. Directory scanning may be used only as fallback or recovery, not as the normal active-state contract.
6. The manifest must be updated in the same change as any governance artifact creation or active-pointer change that affects project-local baseline interpretation.
7. The manifest must not use document-local semantic versions for project governance artifact pointers.
8. If current-round status cannot be determined from available evidence, preserve a non-approval status rather than inventing a progress state.

---

New clarification added in v1.1:

| Section | Source |
|---|---|
| Section FIELD OWNERSHIP RULES L2 delegated Phase 3 / 6 ownership | Expanded L2 manifest refresh authority so delegated L2 outputs such as `COMPATIBILITY_CHECK` and `TASK_SPLIT_STRATEGY` can be registered in the current round without treating them as L1-owned artifacts |

---

New clarification added in v1.2:

| Section | Source |
|---|---|
| Section ACTIVE_ARTIFACTS project-local design-baseline pointers | Formalized that fixed project-local design-baseline carriers such as `INTENTION`, `FUTURE`, and `PRD` may be resolved through `GOVERNANCE_MANIFEST.md` the same way other active project governance artifacts are resolved |

---

# END OF DOCUMENT

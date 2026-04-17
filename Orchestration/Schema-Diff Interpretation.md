# DIFF_INTERPRETATION_SCHEMA v1.5

## PURPOSE

Provide a structured semantic interpretation of git diff for architectural review and governance validation.

This document summarizes change impact.
It does NOT replace git diff.

---

# INPUT

- Git diff of a single task commit
- related `TASK_ID`
- current `GRN`
- related ADR if any

---

# OUTPUT STRUCTURE

## 1. ROUND_REFERENCE

- `GRN`
- manifest reference

## 2. TASK_REFERENCE

- `TASK_ID`
- related ADR if applicable

## 3. FILE_CHANGES

### Modified Files

### Added Files

### Removed Files

## 4. MODULE_IMPACT

List affected logical modules.

## 5. PUBLIC_CONTRACT_ANALYSIS

State contract changes and return/error behavior changes if any.

## 6. ARCHITECTURAL_IMPACT

State impact to hard invariants, soft patterns, or cross-layer dependency.

## 7. BEHAVIORAL_IMPACT

Allowed values:

- `NONE`
- `EXTENSION`
- `MODIFICATION`
- `UNKNOWN`

## 8. TEST_SYNC_STATUS

State whether tests changed and why.

## 9. RISK_LEVEL

- `LOW`
- `MEDIUM`
- `HIGH`

## 10. GOVERNANCE_RECOMMENDATION

- `SAFE_TO_PROCEED`
- `REQUIRE_L1_REVIEW`
- `REQUIRE_ADR`
- `REQUIRE_REWORK`

## 11. EVIDENCE_BINDING_BLOCK

Must conform to `Schema-Evidence Binding Block.md`.

---

# RULES

1. Deliver the artifact as `L3_DIFF_INTERPRETATION_R####_<TASK_ID>_YYYY-MM-DD.md`.
2. The artifact must inherit the active `GRN` from `GOVERNANCE_MANIFEST.md`.
3. Do NOT summarize entire diff textually.
4. Do NOT reprint git diff.
5. Focus only on structural and behavioral impact.
6. Keep concise and structured.
7. A diff interpretation that asserts contract or risk conclusions without exact evidence binding is nonconformant.
8. Under the current baseline, `DIFF_INTERPRETATION` is a shared-close-out-gate-required artifact before ordinary downstream handoff.
9. If the shared close-out gate is blocking, ordinary continuation requires either:
   - revised artifact plus fresh gate pass, or
   - one explicit `OVERRIDE_RECORD`.
10. When the supported backend exists, prefer semi-compiled generation from structured diff-impact data rather than freehand markdown retelling.
11. Under the stronger-critic and deeper-automation baseline, the preferred ordinary close-out path is the role-local one-key wrapper so `DIFF_INTERPRETATION` closes together with one auto-generated `CRITIQUE_REPORT`, shared gate execution, critique-response assessment when present, one governed `HANDOFF_PACKET`, and default evidence-ledger capture unless capture was explicitly disabled.

---

New clarification added in v1.1:

| Section | Source |
|---|---|
| Section ROUND_REFERENCE / Section RULES governance-round naming | Formalized that `DIFF_INTERPRETATION` is a round-tracked dated evidence artifact and must carry the active Governance Round Number in filename and content |

---

New clarification added in v1.2:

| Section | Source |
|---|---|
| Section EVIDENCE_BINDING_BLOCK / Section RULES anti-performative impact analysis | Formalized that `DIFF_INTERPRETATION` must bind its decisive impact claims to exact inspected evidence rather than polished semantic summary alone |

---

New clarification added in v1.3:

| Section | Source |
|---|---|
| Section RULES shared close-out gate coverage | Formalized that `DIFF_INTERPRETATION` now belongs to the current shared close-out gate coverage set before ordinary downstream handoff |

---

New clarification added in v1.4:

| Section | Source |
|---|---|
| Section RULES semi-compiled generation preference | Formalized that `DIFF_INTERPRETATION` should prefer structured-input rendering when the supported backend exists, reducing prose drift in high-risk handoff analysis |

---

New clarification added in v1.5:

| Section | Source |
|---|---|
| Section RULES one-key wrapper close-out preference | Formalized that `DIFF_INTERPRETATION` should prefer the role-local one-key wrapper so critique, gate, handoff packet, evidence capture, and bundle scan stay aligned |

---

# END OF DOCUMENT

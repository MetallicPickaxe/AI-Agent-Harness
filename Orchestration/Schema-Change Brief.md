# CHANGE_BRIEF_SCHEMA v1.3

## PURPOSE

Translate architectural decision, compatibility judgment, and requirement boundary into an executable and bounded change package.

This document defines execution scope,
NOT business vision,
NOT architectural reasoning.

---

# OUTPUT STRUCTURE

## 1. ROUND_REFERENCE

Must include:

- `GRN`
- manifest reference

## 2. CHANGE_TITLE

Short, operational name of this change.

## 3. RELATED_DOCUMENTS

- PRD
- ADR (if any)
- affected rule IDs (if applicable)
- active `ARCH_STATE`
- active `COMPATIBILITY_CHECK`

## 4. OBJECTIVE

State what must exist after this change in execution-level terms.

## 5. ALLOWED_SCOPE

Explicit list of:

- components allowed to modify,
- modules allowed to extend,
- interfaces allowed to change when approved.

## 6. FORBIDDEN_SCOPE

Explicit list of:

- modules that must remain untouched,
- invariants that must remain true,
- dependencies that must not be introduced.

## 7. CONTRACT_STATUS

Allowed values:

- `NO_CONTRACT_CHANGE`
- `CONTRACT_EXTENSION_APPROVED`
- `CONTRACT_MODIFICATION_APPROVED`

## 8. BEHAVIOR_BOUNDARY

Describe:

- existing behavior that must remain unchanged,
- new behavior that is expected.

## 9. ACCEPTANCE_CRITERIA

Concrete validation conditions.

## 10. RISK_CLASSIFICATION

- `LOW`
- `MEDIUM`
- `HIGH`

---

# RULES

1. Deliver the artifact as `CHANGE_BRIEF_R####.md`.
2. The file must inherit the current `GRN` from `GOVERNANCE_MANIFEST.md`.
3. `CHANGE_BRIEF` must not introduce new design ideas.
4. `CHANGE_BRIEF` must not reinterpret ADR.
5. `CHANGE_BRIEF` must not silently change the original request core, effective workload burden, acceptance semantics, or approved compatibility judgment; a later downstream contract becoming more concrete does not by itself prove noncompliance, but downstream concretization must not displace, delay, dilute, substitute, or workload-reduce the original request core without explicit upstream freeze.
6. If the brief is revised again within the same open round, overwrite the same round-tracked path.

---

New clarification added in v1.1:

| Section | Source |
|---|---|
| Section ROUND_REFERENCE / Section RULES governance-round tracking | Formalized that `CHANGE_BRIEF` is a round-tracked governance artifact resolved through `GOVERNANCE_MANIFEST.md` rather than a fixed-name document with its own semantic version |

---

New clarification added in v1.2:

| Section | Source |
|---|---|
| Section RULES request-core preservation vs downstream concretization | Clarified that later downstream contract concretization is not automatic noncompliance by itself, but the original request core and acceptance semantics must not be silently displaced or diluted |

---

New clarification added in v1.3:

| Section | Source |
|---|---|
| Section RULES silent workload reduction hardening | Clarified that later downstream concretization must not be used to shrink the effective workload burden of the approved change unless that reduction is explicitly frozen upstream |

---

# END OF DOCUMENT

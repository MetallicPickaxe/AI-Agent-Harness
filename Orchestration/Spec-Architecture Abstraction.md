# ARCHITECTURE_ABSTRACTION_SPEC v1.1

## PURPOSE

Transform `GLOBAL_RECON` structural observation into `ARCH_STATE` normative architectural constraints.

The goal is to extract:

- structural invariants,
- architectural boundaries,
- dependency constraints,
- evolution rules,

without speculation or design imagination.

---

# GLOBAL RULES

## Rule 1 - No Intent Assumption

Do NOT infer original developer intent.

Only elevate patterns that are strongly evidenced in the active `GLOBAL_RECON` artifact.

If evidence is insufficient:

> DO_NOT_ELEVATE

## Rule 2 - Traceability Mandatory

Every architectural rule must reference:

- module name,
- file path(s),
- structural evidence.

## Rule 3 - Classification Required

Each rule must include one strength level:

- `HARD_INVARIANT`
- `SOFT_PATTERN`
- `WEAK_SIGNAL`

## Rule 4 - No Style Guessing

Do NOT label architecture style unless explicitly derivable from structural evidence.

---

# OUTPUT STRUCTURE

Produce `ARCH_STATE_R####.md` when the current round requires an architecture refresh.

## 0. ROUND_REFERENCE

Must include:

- `GRN`
- manifest reference
- architecture change class

## 1. SYSTEM ROLE SUMMARY

High-level description of what the system does, strictly based on entry points and domain entities.

## 2. STRUCTURAL LAYER MODEL

For each detected layer:

- layer name
- contained modules
- allowed dependencies
- forbidden dependencies when structurally enforced

## 3. HARD INVARIANTS

List all `HARD_INVARIANT` rules with evidence and scope.

## 4. SOFT PATTERNS

List all `SOFT_PATTERN` rules with evidence and coverage.

## 5. DEPENDENCY CONSTRAINT MATRIX

Represent allowed module interactions as a matrix or table.

## 6. DATA OWNERSHIP MODEL

If identifiable, state who owns, mutates, and reads state.

## 7. CROSS-CUTTING ENFORCEMENTS

Detect structural enforcement of logging, transactions, error handling, and authentication flow.

## 8. EVOLUTION BOUNDARIES

Based strictly on `HARD_INVARIANT`, define what must not break and what appears safe to extend.

## 9. ARCHITECTURAL RISK ZONES

Identify highly coupled modules, circular dependencies, and excessive edges.

## 10. UNDETERMINED AREAS

List dynamic or runtime-driven areas that remain structurally uncertain.

---

# OUTPUT CONSTRAINTS

1. Markdown only
2. No conversational text
3. No recommendations
4. No redesign proposals
5. Strict evidence-based abstraction
6. If the current round does not refresh architecture, do not generate a new `ARCH_STATE_R####.md`; keep the manifest pointed at the previously active file

---

# EXECUTION MODE

Input:

- active `GLOBAL_RECON` artifact resolved from `GOVERNANCE_MANIFEST.md`

Do not summarize unless explicitly instructed.

---

New clarification added in v1.1:

| Section | Source |
|---|---|
| Section PURPOSE / Section OUTPUT STRUCTURE / Section EXECUTION MODE governance-round architecture baseline | Formalized that architecture abstraction now resolves active `GLOBAL_RECON` and `ARCH_STATE` through `GOVERNANCE_MANIFEST.md`, and that refreshed architecture outputs use the Governance Round Number (`GRN`) filename model |

---

# END OF SPEC

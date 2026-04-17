# SYSTEM_RECON_SPEC v1.6

## PURPOSE

Define a strict, traceable, machine-digestible system reconnaissance process.

The goal is to reconstruct actual system capability and structure from source code, without speculation, assumption, or architectural imagination.

---

# GLOBAL RULES

## Rule 1 - No Speculation

Do NOT infer intent.

If uncertain, state:

> UNKNOWN_FROM_CODE

## Rule 2 - Traceability Required

Every abstract statement must reference at least one:

- file path,
- class name,
- function signature,
- line number when available.

## Rule 3 - Mechanical Fidelity

Prefer structured extraction over narrative description.

## Rule 4 - Separation of Observation and Interpretation

Each section must have:

- OBSERVED
- DERIVED

No business speculation allowed.

---

# OUTPUT STRUCTURE

Each scoped recon artifact and the final merged `GLOBAL_RECON` must use the following structure as far as the approved recon boundary makes each section applicable.

## 0. ROUND_REFERENCE

State one of:

- `GRN: R####`
- `OUT_OF_GOVERNED_ROUND`

## 1. PROJECT METADATA

- project root path
- detected language(s)
- build system
- entry point(s)
- test framework(s)

## 2. DIRECTORY STRUCTURE MAP

Provide a tree view up to depth 4.

## 3. MODULE INDEX

For each top-level logical module:

- file list
- public interfaces
- inbound dependencies
- outbound dependencies
- primary data structures

## 4. DOMAIN MODEL MAP

List core data structures and relationships.

## 5. EXECUTION FLOW GRAPH

List entry points and trace call chains.

## 6. STATE MACHINES

If detectable, identify state variables, transition points, and side effects.

## 7. EXTERNAL DEPENDENCIES

List third-party libraries, external services, and source locations.

## 8. CROSS-CUTTING CONCERNS

Detect logging, authentication, authorization, transaction handling, and error handling middleware.

## 9. CONFIGURATION SURFACE

List environment variables, config files, and runtime flags.

## 10. TEST COVERAGE STRUCTURE

List test directories and patterns.

## 11. ARCHITECTURAL OBSERVATIONS

Separate OBSERVED structure from DERIVED patterns.

## 12. INVARIANT CANDIDATES

List constraints that appear enforced by structure.

## 13. UNKNOWN AREAS

List ambiguities such as dynamic loading, reflection-heavy logic, generated code, or external runtime configuration.

## 14. EVIDENCE_BINDING_BLOCK

Must conform to `Schema-Evidence Binding Block.md`.

For recon artifacts, the block must bind:

- claimed inspected surfaces,
- decisive structural claims,
- remaining unknown areas,
- exact out-of-scope boundaries.

---

# OUTPUT FORMAT REQUIREMENTS

1. Markdown only
2. No conversational language
3. No suggestions
4. No recommendations
5. Strictly structural reconstruction
6. When recon runs inside an active governed cycle, use `L3_RECON_UNIT_R####_<RECON_UNIT_ID>_YYYY-MM-DD.md` for scoped recon artifacts and `GLOBAL_RECON_R####.md` for final recon close-out
7. Every approved recon unit, including one bounded startup recon step, must close as one scoped recon artifact before any `GLOBAL_RECON` close-out is legal
8. If a section is intentionally outside the approved recon-unit boundary, state `OUT_OF_SCOPE_FOR_THIS_RECON_UNIT`
9. A recon artifact that asserts coverage without `EVIDENCE_BINDING_BLOCK` is nonconformant even if the structural sections appear complete
10. Under the current baseline, each scoped recon artifact and the final `GLOBAL_RECON` are shared-close-out-gate-required before ordinary downstream reuse.
11. If that gate is blocking, the recon artifact must be revised, answered through formal critique-response handling, or explicitly overridden before ordinary continuation.

---

# EXECUTION MODE

When running this spec:

- process only the approved recon boundary for the current recon unit, current `INITIAL_RECON_REQUEST`, or covered recon close-out,
- if upstream declared multiple approved recon units, execute them one unit at a time and merge them only during the final recon close-out loop,
- if upstream provided only one bounded `INITIAL_RECON_REQUEST`, produce one bounded recon artifact and return at that request's declared stop line instead of inflating the work into multi-unit recon planning,
- if upstream provided one single approved recon unit, close that unit as one scoped recon artifact before any later recon close-out is considered,
- do not bypass one bounded startup recon step or one single approved recon unit and emit `GLOBAL_RECON` directly; `GLOBAL_RECON` belongs only to the explicit recon close-out loop over already-closed recon units,
- if context or session limits interrupt one recon unit before close-out, force-sync the incomplete state and restart that same recon unit later,
- do not summarize across separate approved recon units until the explicit recon close-out loop that produces `GLOBAL_RECON`.

---

New clarification added in v1.2:

| Section | Source |
|---|---|
| Section ROUND_REFERENCE / Section OUTPUT FORMAT REQUIREMENTS governance-round naming | Formalized that recon outputs inherit the active Governance Round Number when recon runs inside a governed cycle, while preserving an explicit out-of-round mode for exceptional recon work |

---

New clarification added in v1.3:

| Section | Source |
|---|---|
| Section EXECUTION MODE lightweight initial recon request boundary | Formalized that one bounded `INITIAL_RECON_REQUEST` drives one bounded startup recon step and stop line, rather than authorizing multi-unit recon planning by default |

---

New clarification added in v1.4:

| Section | Source |
|---|---|
| Section OUTPUT FORMAT REQUIREMENTS / Section EXECUTION MODE scoped-recon-before-global-recon gate | Formalized that every approved recon unit, including one bounded startup recon step, must first close as its own scoped recon artifact; `GLOBAL_RECON` belongs only to the separate recon close-out loop |

---

New clarification added in v1.5:

| Section | Source |
|---|---|
| Section OUTPUT STRUCTURE `EVIDENCE_BINDING_BLOCK` / Section OUTPUT FORMAT REQUIREMENTS anti-performative recon fidelity | Formalized that recon coverage, structural claims, and out-of-scope declarations must be tied to exact inspected surfaces rather than inferred breadth |

---

New clarification added in v1.6:

| Section | Source |
|---|---|
| Section OUTPUT FORMAT REQUIREMENTS shared close-out gate coverage | Formalized that scoped recon artifacts and final `GLOBAL_RECON` now belong to the current shared close-out gate coverage set before ordinary downstream reuse |

---

# END OF SPEC

# RECON_SCOPE_SCHEMA v1.8

## PURPOSE

Define the continuation structure for Phase 0 recon when L3 must execute multiple approved recon atoms serially before producing one final `GLOBAL_RECON`.

Do not use this schema for one lightweight brownfield startup narrowing request. That case belongs to `INITIAL_RECON_REQUEST_SCHEMA`.

It governs recon-unit indexing, approved recon-scope declaration, required recon close-out, and shared evidence binding for recon-order claims.

---

## REQUIRED STRUCTURE

### 1. `ROUND_REFERENCE`

Must include one of:

- active `GRN` plus manifest reference, or
- `OUT_OF_GOVERNED_ROUND` when recon is explicitly running outside an active governance round

### 2. `RECON_UNIT_INDEX`

For each approved recon unit, declare:

- `RECON_UNIT_ID`
- `RECON_TARGET`
- `RECON_BOUNDARY`
- `OUTPUT_ARTIFACT`

`OUTPUT_ARTIFACT` must point to one dated scoped recon artifact for that unit. `GLOBAL_RECON` may not substitute for this unit-level artifact, even when only one recon unit is later covered by a recon scope.

### 3. `APPROVED_RECON_SCOPES`

Optional.

Declare this section only when uninterrupted serial L3 recon across multiple already-approved recon units is intended.

If this section is absent, L3 defaults to single-recon-unit entry.

For each approved recon scope, declare:

- `RECON_SCOPE_ID`
- `COVERED_RECON_UNIT_IDS`
- `RECON_ORDER`
- `CONTINUATION_RULE`
- `VALID_STOP_CONDITIONS`
- `REQUIRED_SCOPE_CLOSE_OUT`

`CONTINUATION_RULE` must explicitly state:

- the approved recon scope itself is the active L3 recon commitment, not the first covered recon unit only
- after one covered recon unit closes, L3 must continue immediately to the next covered recon unit in declared order
- recon-unit close-out is not a discretionary pause point
- fresh routing or approval is not required between already-approved adjacent recon units in the same scope

`VALID_STOP_CONDITIONS` must enumerate only:

- scope completion
- escalation trigger
- dependency or recon-precondition block
- upstream invalidation
- operator interruption
- loss of continuous context

If recon halts before scope completion, L3 must report at minimum:

- the triggered valid stop condition
- the last closed covered recon unit
- the interrupted current recon unit if any
- the next unclosed covered recon unit for resume

`REQUIRED_SCOPE_CLOSE_OUT` must state:

- `GLOBAL_RECON_REQUIRED`
- conformance to `SYSTEM_RECON_SPEC`

### 4. `EVIDENCE_BINDING_BLOCK`

Must conform to `Schema-Evidence Binding Block.md`.

The block must justify:

- why multiple recon units are actually needed,
- why the declared order is evidence-supported,
- which remaining uncertainty is intentionally deferred to later units or later close-out.

---

## RULES

1. If recon is running inside an active governed cycle, all new recon artifacts must inherit the current `GRN`.
2. If `APPROVED_RECON_SCOPES` is absent, L3 defaults to single-recon-unit entry.
3. Document order or adjacency alone is insufficient to imply approved recon scope.
4. Every recon unit mentioned in an approved recon scope must already exist in `RECON_UNIT_INDEX`.
5. Approved recon scopes authorize serial continuation only.
6. After the last covered recon unit closes, L3 must execute one separate recon close-out loop that produces the final `GLOBAL_RECON`.
7. A covered recon scope is not complete until every covered recon unit closes and the required `GLOBAL_RECON` exists.
8. `GLOBAL_RECON` may not substitute for a missing scoped recon artifact, even when the covered recon scope contains exactly one recon unit.
9. Any approved recon scope whose `CONTINUATION_RULE` omits the active-commitment / immediate-continuation / no-discretionary-pause semantics, or whose `VALID_STOP_CONDITIONS` set is broader than the allowed list above, is invalid.
10. If downstream recon behavior is intentionally segmented for convenience, token budgeting, or planned human pause, split that work into separate approved recon scopes instead of encoding a discretionary mid-scope stop inside one scope.
11. Do not inflate one bounded `INITIAL_RECON_REQUEST` into `APPROVED_RECON_SCOPES` unless multiple approved recon units and their order are intentionally frozen upstream.
12. A recon scope whose unit-order rationale is not evidence-bound is invalid even if the order sounds reasonable.
13. Under the current baseline, `RECON_SCOPE` is a shared-close-out-gate-required artifact before ordinary L3 serial recon continuation is released from it.
14. If that gate is blocking, multi-unit recon continuation must not proceed from the scope through informal explanation alone.

---

New clarification added in v1.3:

| Section | Source |
|---|---|
| Section ROUND_REFERENCE governance-round compatibility | Formalized that recon scopes may run either inside an active Governance Round Number or under an explicit out-of-round exception, and that governed recon outputs inherit the current round in filename and content |

---

New clarification added in v1.4:

| Section | Source |
|---|---|
| Section APPROVED_RECON_SCOPES / Section RULES bundle-scope no-pause contract | Formalized that approved recon scopes must explicitly encode active-commitment and no-discretionary-pause semantics, freeze the allowed recon stop-condition set, and require halt-state / resume-pointer reporting whenever recon stops before the covered scope completes |

---

New clarification added in v1.5:

| Section | Source |
|---|---|
| Section PURPOSE / Section RULES lightweight initial recon request separation | Formalized that one bounded brownfield startup narrowing request belongs to `INITIAL_RECON_REQUEST_SCHEMA`, and must not be silently inflated into multi-unit recon-scope planning without explicit upstream freezing of multiple units and order |

---

New clarification added in v1.6:

| Section | Source |
|---|---|
| Section RECON_UNIT_INDEX / Section RULES scoped-recon-before-global-recon gate | Formalized that every recon unit must keep its own dated scoped recon artifact and that `GLOBAL_RECON` cannot substitute for a missing unit artifact, even for one-unit recon scopes |

---

New clarification added in v1.7:

| Section | Source |
|---|---|
| Section EVIDENCE_BINDING_BLOCK / Section RULES anti-performative recon ordering | Formalized that multi-unit recon continuation and recon ordering must now cite exact inspected surfaces and preserve remaining uncertainty explicitly |

---

New clarification added in v1.8:

| Section | Source |
|---|---|
| Section RULES shared close-out gate coverage | Formalized that `RECON_SCOPE` now belongs to the current shared close-out gate coverage set before it is used to release ordinary multi-unit L3 recon continuation |

---

# END OF DOCUMENT

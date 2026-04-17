# INITIAL_RECON_REQUEST_SCHEMA v1.1

## PURPOSE

Define a lightweight brownfield-startup narrowing request for Phase 0 recon.

This schema is used when an existing but insufficiently understood project cannot safely begin with whole-project initialization, but the correct first bounded recon step can still be named.

It does not replace `RECON_SCOPE_SCHEMA`. It exists to prevent oversized brownfield startup from collapsing into either:

- broad informal prose with no reusable bounded request surface, or
- premature multi-unit recon planning that is too detailed for the first startup slice.

---

## REQUIRED STRUCTURE

### 1. `ROUND_REFERENCE`

Must include one of:

- active `GRN` plus manifest reference, or
- `OUT_OF_GOVERNED_ROUND` when the startup narrowing request is explicitly outside an active governance round

### 2. `REQUEST_ID`

Provide one bounded startup request identifier.

### 3. `ENTRY_CONTEXT`

State:

- target project or component
- why the current brownfield surface is still unknown or non-authoritative
- why whole-project initialization is unsafe or non-closable

### 4. `TARGET_SLICE`

Define the smallest sufficient first recon surface.

Must include:

- target module, path, service, or boundary
- explicit inclusion boundary
- explicit exclusion boundary

### 5. `STARTING_QUESTIONS`

List only the minimum factual questions this first recon step must answer.

### 6. `MINIMUM_EXPECTED_OUTPUT`

State the bounded recon artifact expected from this request.

### 7. `STOP_LINE`

State what counts as "enough for the first startup recon step."

This is required so the request does not silently expand into a broader recon program.

### 8. `FORBIDDEN_EXPANSION`

Explicitly prohibit:

- repo-wide reconstruction
- multi-module hierarchy planning
- task-tree-like recon decomposition
- self-authored multi-unit recon ordering unless separately approved upstream

### 9. `ROUTING_NOTE`

State the expected next routing consequence after this one bounded recon step closes.

### 10. `EVIDENCE_BINDING_BLOCK`

Must conform to `Schema-Evidence Binding Block.md`.

The block must justify:

- which exact surfaces made this bounded slice the correct first step,
- what remains unknown,
- what was intentionally not checked before freezing this request.

---

## RULES

1. Use this schema when brownfield or mixed startup cannot safely begin with whole-project initialization.
2. One `INITIAL_RECON_REQUEST` names one dominant bounded startup slice only.
3. This schema authorizes one bounded initial recon step, not multi-unit serial continuation.
4. Use `RECON_SCOPE_SCHEMA` only when multiple approved recon units and their continuation order are intentionally frozen upstream.
5. Do not inflate an `INITIAL_RECON_REQUEST` into a detailed module hierarchy, layered recon task list, or task-tree-like plan.
6. If even one safe bounded startup slice still cannot be named, stop for scope narrowing instead of improvising a broader request.
7. When this request belongs to an active governed cycle, it must inherit the current `GRN`.
8. A request whose stop line or slice rationale is not evidence-bound is invalid even if the bounded slice sounds plausible.

---

## FILENAME RULE

When the request is in an active governed cycle:

- `INITIAL_RECON_REQUEST_R####_<TARGET_SLICE_HINT>_YYYY-MM-DD.md`

When the request is explicitly outside an active governed cycle:

- `INITIAL_RECON_REQUEST_<TARGET_SLICE_HINT>_YYYY-MM-DD.md`

---

New clarification added in v1.1:

| Section | Source |
|---|---|
| Section EVIDENCE_BINDING_BLOCK / Section RULES anti-performative startup narrowing | Formalized that bounded startup narrowing must justify its first-slice choice with exact inspected surfaces and preserved unknowns rather than persuasive prose alone |

---

# END OF DOCUMENT

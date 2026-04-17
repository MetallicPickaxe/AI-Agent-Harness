# EVIDENCE_OBJECT_MODEL_SCHEMA v1.0

## PURPOSE

Define one machine-readable evidence object model that can back governed orchestration artifacts.

This schema is the structured companion to `Schema-Evidence Binding Block.md`.
The markdown evidence block remains the human-readable presentation layer.
This schema defines the canonical data model that tooling, validators, and future renderers may consume directly.

---

## TOP-LEVEL OBJECT

The canonical object should contain the following keys:

- `surfaces_inspected`
- `decisive_claims`
- `claim_to_evidence_bindings`
- `material_delta`
- `live_uncertainties`
- `next_evidence_needed`
- `out_of_scope_or_not_checked`

Additional keys are allowed only when they do not weaken or rename the canonical fields above.

---

## REQUIRED FIELD SHAPES

### 1. `surfaces_inspected`

Type:

- array of objects

Each object must include:

- `surface_id`
- `surface_type`
- `reference`
- `why_inspected`

Optional fields:

- `captured_at`
- `content_sha256`
- `observation_excerpt`
- `source_record_ref`

### 2. `decisive_claims`

Type:

- array of objects

Each object must include:

- `claim_id`
- `claim_text`
- `disposition`

Allowed `disposition` values:

- `ESTABLISHED`
- `BLOCKED`
- `REJECTED`
- `INCONCLUSIVE`
- `OUT_OF_SCOPE`

### 3. `claim_to_evidence_bindings`

Type:

- array of objects

Each object must include:

- `claim_id`
- `surface_ids`
- `observation`
- `proves`
- `not_yet_proven`

Rules:

- `surface_ids` must be an array containing one or more `surface_id` values already declared in `surfaces_inspected`
- every `claim_id` must reference one claim already declared in `decisive_claims`

### 4. `material_delta`

Type:

- array of strings

Allowed values:

- `NEW_FACT_ESTABLISHED`
- `PLANNING_OR_PACKET_DELTA_LANDED`
- `CODE_OR_TEST_DELTA_LANDED`
- `BLOCKER_CONFIRMED_WITH_EVIDENCE`
- `HYPOTHESIS_REJECTED_WITH_EVIDENCE`

At least one value is required.

### 5. `live_uncertainties`

Type:

- array of strings

Use an empty array when none remain.

### 6. `next_evidence_needed`

Type:

- array of strings

Use an empty array when none remain.

### 7. `out_of_scope_or_not_checked`

Type:

- array of strings

Use an empty array when none remain.

---

## RELATION TO MARKDOWN ARTIFACTS

1. The human-readable `EVIDENCE_BINDING_BLOCK` in markdown is the projected rendering of this object model.
2. The markdown artifact may embed the same information directly, or may be generated from this object model through a renderer.
3. If both structured and rendered forms exist, they must agree semantically.
4. Validators may check either the markdown rendering, the structured object, or both.

---

## RULES

1. A `claim_id` must not appear in bindings unless it is declared in `decisive_claims`.
2. A `surface_id` must not appear in bindings unless it is declared in `surfaces_inspected`.
3. `material_delta` must not be empty.
4. If `live_uncertainties` is empty, `next_evidence_needed` should also be empty.
5. Vague breadth wording is not a substitute for enumerated `surface_id` values.
6. The object model is additive support for governed artifacts; it does not replace the owning artifact schema.

---

# END OF DOCUMENT

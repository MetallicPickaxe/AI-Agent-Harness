# EVIDENCE_BINDING_BLOCK_SCHEMA v1.1

## PURPOSE

Define the shared evidence-bearing structure that governed planning, recon, diagnostic, execution, and review artifacts must embed when they assert facts, verification, completion, blocker status, or search breadth.

This schema exists to prevent process-complete but evidence-empty artifacts.

It does not replace the owning artifact schema. It defines one reusable block that other schemas consume.
It is also the human-readable projection of `Schema-Evidence Object Model.md`.

---

## REQUIRED STRUCTURE

Embed the block under one section named `EVIDENCE_BINDING_BLOCK`.

Inside that block, include the following subsections.

### 1. `SURFACES_INSPECTED`

Enumerate the exact inspected surfaces.

For each surface, include at minimum:

- `SURFACE_ID`
- surface type (`FILE`, `ARTIFACT`, `COMMAND`, `LOG`, `TEST_OUTPUT`, `DOC`, or another explicit bounded type)
- exact reference (path, artifact name, command, URL, or equivalent exact locator)
- why this surface was inspected

### 2. `DECISIVE_CLAIMS`

List the claims that materially drive the artifact's judgment, handoff, or close-out.

For each claim, include at minimum:

- `CLAIM_ID`
- concise claim text
- current disposition (`ESTABLISHED`, `BLOCKED`, `REJECTED`, `INCONCLUSIVE`, or `OUT_OF_SCOPE`)

### 3. `CLAIM_TO_EVIDENCE_BINDINGS`

For each decisive claim, bind it to exact inspected surfaces.

Each binding entry must include at minimum:

- `CLAIM_ID`
- one or more supporting `SURFACE_ID` values
- exact observation or extracted fact
- what the observation proves
- what the observation does not yet prove

### 4. `MATERIAL_DELTA`

Declare the real delta established by closing the artifact.

Allowed values:

- `NEW_FACT_ESTABLISHED`
- `PLANNING_OR_PACKET_DELTA_LANDED`
- `CODE_OR_TEST_DELTA_LANDED`
- `BLOCKER_CONFIRMED_WITH_EVIDENCE`
- `HYPOTHESIS_REJECTED_WITH_EVIDENCE`

If more than one applies, list all applicable values.

### 5. `LIVE_UNCERTAINTIES`

List the unresolved alternatives or ambiguity that still remains live.

If none:

> NONE

### 6. `NEXT_EVIDENCE_NEEDED`

State the exact next evidence or next bounded inspection needed to resolve the live uncertainty.

If none:

> NONE

### 7. `OUT_OF_SCOPE_OR_NOT_CHECKED`

Enumerate the relevant surfaces or questions that were intentionally not inspected or were outside scope.

If none:

> NONE

---

## RULES

1. Vague breadth claims such as `multiple files`, `several tests`, or `checked broadly` are invalid unless the exact surfaces are enumerated here.
2. Every decisive claim must appear in `CLAIM_TO_EVIDENCE_BINDINGS`.
3. `MATERIAL_DELTA` must not be empty and must not be replaced with prose-only completion language.
4. If `LIVE_UNCERTAINTIES` is `NONE`, then `NEXT_EVIDENCE_NEEDED` must also be `NONE`.
5. If unresolved alternatives remain live, do not hide them in prose outside this block; record them explicitly in `LIVE_UNCERTAINTIES`.
6. `OUT_OF_SCOPE_OR_NOT_CHECKED` is mandatory even when the answer is `NONE`; silence is not acceptable.
7. A governed artifact that is required by its owning schema to include this block is nonconformant if any required subsection is missing.
8. If a machine-readable evidence object exists, this markdown block should preserve the same `SURFACE_ID` and `CLAIM_ID` values rather than inventing a second identifier set.

---

# END OF DOCUMENT

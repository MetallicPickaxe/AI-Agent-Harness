# REPLAYABLE_VERIFICATION_PACK_SCHEMA v1.0

## PURPOSE

Define one minimal replayable verification pack for high-risk diagnostic, verification, and fix-adequacy claims.

This pack exists so a later operator or agent can rerun the same bounded verification rather than trust prose that says "already tested" or "already confirmed."

---

## REQUIRED STRUCTURE

### 1. `PACK_REFERENCE`

Must include:

- `PACK_ID`
- related artifact reference
- date

### 2. `VERIFICATION_TARGET`

State the exact claim, defect surface, fix path, or behavior under verification.

### 3. `INPUT_SAMPLE_OR_SELECTOR`

State the exact input sample, selector, fixture, or target slice.

If no explicit sample is needed:

> NONE

### 4. `REPRODUCTION_COMMAND`

State the exact rerunnable command or reproducible step sequence.

### 5. `EXPECTED_OBSERVATION`

State the expected output, behavior, or decisive observation.

### 6. `ACTUAL_OBSERVATION`

State the actual output or observed result.

### 7. `ENVIRONMENT_OR_PRECONDITION`

State the exact environment, runtime precondition, or dependency assumption needed to replay the verification.

If none:

> NONE

### 8. `LIMITATIONS`

State replay limitations or:

> NONE

---

## RULES

1. Deliver the artifact as `REPLAYABLE_VERIFICATION_PACK_R####_<HINT>_YYYY-MM-DD.md` when it is written as a governed artifact.
2. The command or step sequence must be rerunnable as written, or the pack is invalid.
3. The pack may reference sidecar evidence records or files, but must still be independently understandable.
4. A high-risk claim that cannot be replayed should say so explicitly rather than pretending the verification is stronger than it is.

---

# END OF DOCUMENT

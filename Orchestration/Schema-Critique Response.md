# CRITIQUE_RESPONSE_SCHEMA v1.4

## PURPOSE

Define the formal owner-side response artifact for one bounded `CRITIQUE_REPORT`.

This artifact does not erase the critique.
It records how the original owner role accepts, rebuts, or escalates the critique result.

---

# INPUT

- one `CRITIQUE_REPORT`
- the challenged target artifact
- any revised artifact slice or counter-evidence the owner uses in response

---

# OUTPUT STRUCTURE

## 1. ROUND_REFERENCE

Must include:

- `GRN`
- manifest reference

If the target is not inside a governed round:

> NONE

## 2. CRITIQUE_REFERENCE

Include:

- critique artifact path or ID
- critique verdict
- original owner role

## 3. TARGET_ARTIFACT_REFERENCE

Include:

- target artifact path or ID
- critique target artifact fingerprint
- current target artifact fingerprint
- current owner-side response date

## 4. OWNER_RESPONSE_POSITION

Exactly one:

- `ACCEPT_AND_REVISE`
- `REBUT_WITH_BOUND_EVIDENCE`
- `REQUEST_ESCALATION`

## 5. FINDING_RESPONSE_INDEX

Respond only to the material findings raised by the critique.

Each finding response must include:

- `FINDING_ID`
- response disposition
- exact cited surface or revised artifact reference
- concise owner response

Allowed response disposition values:

- `ACCEPTED`
- `PARTIALLY_ACCEPTED`
- `REBUTTED_WITH_EVIDENCE`
- `ESCALATION_REQUESTED`

## 6. REVISED_SURFACE_INVENTORY

When the owner claims revision, list the exact revised surfaces.

If the response is a pure rebuttal and no revised surface exists:

> `NONE`

## 7. COUNTER_EVIDENCE_BINDINGS

When the owner rebuts with evidence, bind that rebuttal to exact `CLAIM_ID` / `SURFACE_ID` pairs.

If the response is not a rebuttal:

> `NONE`

## 8. ALTERNATIVE_HYPOTHESIS_DISPOSITION

When the critique preserved meaningful alternative hypotheses, respond to them explicitly rather than letting them disappear in prose.

Each item should include:

- `HYPOTHESIS_SUMMARY`
- `DISPOSITION`
- exact cited surface or scope note

Allowed `DISPOSITION` values:

- `REJECTED_WITH_EVIDENCE`
- `STILL_LIVE`
- `OUT_OF_SCOPE`

If the critique raised no meaningful alternative hypotheses:

> `NONE`

## 9. OWNER_RETURN_ACTION

State the immediate next owner-side action.

Examples:

- revised artifact already landed
- revised artifact pending fresh critique
- rebuttal submitted for adjudication
- escalation requested

## 10. REQUESTED_NEXT_ROUTE

Exactly one:

- `RETURN_FOR_FRESH_CRITIQUE`
- `RETURN_TO_REVIEWER`
- `OPERATOR_ESCALATION`

## 11. EVIDENCE_BINDING_BLOCK

Must conform to `Schema-Evidence Binding Block.md`.

## 12. CONCISE_RATIONALE

State why this response position is the correct one.

---

# RULES

1. One `CRITIQUE_RESPONSE` covers one dominant `CRITIQUE_REPORT`.
2. `REBUT_WITH_BOUND_EVIDENCE` does not by itself reopen ordinary downstream handoff; a fresh critique pass, a reviewer-side `CRITIQUE_ADJUDICATION`, or an explicit override is still required.
3. `REQUEST_ESCALATION` is valid when the owner believes the critique cannot be safely resolved through silent owner-side revision alone.
4. The owner must not respond with vague disagreement; rebuttal requires exact bound evidence.
5. `ACCEPT_AND_REVISE` should enumerate exact revised surfaces, and `REBUT_WITH_BOUND_EVIDENCE` should enumerate exact counter-evidence bindings; otherwise the response is structurally weak even if its tone sounds confident.
6. When the critique preserved meaningful alternative hypotheses and the owner wants ordinary flow to resume, the response should disposition those hypotheses explicitly rather than letting them disappear.
7. Deliver the report as `CRITIQUE_RESPONSE_R####_<OWNER_ROLE>_<TARGET_HINT>_YYYY-MM-DD.md` when the target belongs to a governed round.
8. If the current target fingerprint differs from the critique-target fingerprint, the ordinary next route must be `RETURN_FOR_FRESH_CRITIQUE` or `RETURN_TO_REVIEWER` unless the owner is explicitly requesting escalation.

---

New clarification added in v1.3:

| Section | Source |
|---|---|
| Section TARGET_ARTIFACT_REFERENCE / Section RULES revision-drift route | Formalized that the response must bind both the critique-target fingerprint and the current target fingerprint, and that revision drift routes back through fresh critique rather than silently absorbing the old fail |

---

New clarification added in v1.4:

| Section | Source |
|---|---|
| Section RULES reviewer-side adjudication path | Formalized that acceptable owner response may now route into reviewer-side `CRITIQUE_ADJUDICATION` rather than forcing every revision drift case into fresh critique or override only |

---

# END OF DOCUMENT

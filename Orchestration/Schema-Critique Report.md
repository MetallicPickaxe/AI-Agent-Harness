# CRITIQUE_REPORT_SCHEMA v1.4

## PURPOSE

Define the structured output format for one adversarial pre-close critique report.

This artifact does not approve, reject, or implement work on its own.
It records one bounded challenge pass over one target artifact before ordinary handoff or approval continues.

---

# INPUT

- current `GRN` when the target artifact belongs to a governed round
- one target artifact
- the target artifact's direct evidence surfaces
- the target artifact's owning schema
- the target artifact owner's role constraint

---

# OUTPUT STRUCTURE

## 1. ROUND_REFERENCE

Must include:

- `GRN`
- manifest reference

If the critique target is not inside a governed round:

> NONE

## 2. TARGET_REFERENCE

Include:

- critique artifact ID
- target artifact path or ID
- target artifact fingerprint
- target owner role
- critique date

## 3. INPUT_SURFACE_INVENTORY

Enumerate the exact surfaces actually read by the critic.

## 4. DECISIVE_CLAIMS_UNDER_CHALLENGE

List only the decisive target claims that materially drive handoff, approval, blocker status, or completion.

## 5. FINDING_INDEX

List up to 5 critique findings.

Each finding must include at minimum:

- `FINDING_ID`
- `FINDING_CLASS`
- exact cited surface
- concise challenge statement
- what remains unproven, overstated, or contradictory

Allowed `FINDING_CLASS` values:

- `EVIDENCE_SUFFICIENCY`
- `ALTERNATIVE_HYPOTHESES`
- `CONFIDENCE_OVERSHOOT`
- `MATERIAL_DELTA_REALITY`
- `SCOPE_DISCIPLINE`
- `REPLAYABILITY`
- `CONTRACT_OR_INVARIANT_RISK`
- `GOVERNANCE_CONFORMANCE`

## 6. OWNER_RETURN_ROUTE

State:

- the original owner role
- whether the artifact returns to that owner
- the minimal corrective direction

If escalation is required instead of ordinary owner return:

- say so explicitly

## 7. ALTERNATIVE_HYPOTHESES

List the strongest remaining competing explanations or narrower interpretations.

If none were established within the bounded critique surface:

> `NONE`

## 8. CROSS_SURFACE_CONTRADICTIONS

List any exact contradictions discovered across the target artifact's own status surfaces, evidence surfaces, or replayability surfaces.

If none were established:

> `NONE`

## 9. MINIMUM_FALSIFICATION_TESTS

List the smallest bounded reruns or checks that would most directly disprove or narrow the target's current conclusion.

If no falsification test is required for the bounded critique result:

> `NONE`

## 10. RISK_RANKING

List the highest-risk challenge points in descending order.

Each ranked item should visibly state:

- rank
- risk level
- finding class
- concise challenge summary

## 11. CRITIC_VERDICT

Exactly one:

- `NO_MATERIAL_OBJECTION`
- `NON_BLOCKING_RISK`
- `REWORK_REQUIRED`
- `ESCALATE`

## 12. EVIDENCE_BINDING_BLOCK

Must conform to `Schema-Evidence Binding Block.md`.

## 13. CONCISE_RATIONALE

State why the verdict was issued.

---

# RULES

1. Deliver the report as `CRITIQUE_REPORT_R####_<OWNER_ROLE>_<TARGET_HINT>_YYYY-MM-DD.md` when the target belongs to a governed round and the verdict is `REWORK_REQUIRED` or `ESCALATE`, or when one explicit audit / explicit output request requires persistence.
2. One critique report covers one dominant target artifact only.
3. The critic must not review the entire repo when the bounded target artifact and its direct evidence are sufficient.
4. The critic must not rewrite the target artifact inside the same critique output.
5. `NON_BLOCKING_RISK` means one bounded critique pressure point remains live, but that pressure does not by itself justify ordinary-flow rework blocking when the risk is already explicitly preserved rather than narrated away.
6. `NON_BLOCKING_RISK` must continue as explicit downstream warning / risk carry-forward; it must not be paraphrased as if the critique disappeared.
7. `REWORK_REQUIRED` returns first to the original owner role rather than silently skipping to another role.
8. `REWORK_REQUIRED` is reserved for blocker-qualified critique signals such as exact contradictions, materially overstated claims, erased alternatives, replayability failure against a replay-sensitive claim, or other direct evidence-bound reasons ordinary continuation would be unsafe.
9. `ESCALATE` is reserved for boundary conflict, unresolved owner disagreement, or materially dangerous ambiguity that the critic should not adjudicate alone.
10. `NO_MATERIAL_OBJECTION` means no material critique finding was established within the inspected surface set; it is not an approval substitute.
11. `NO_MATERIAL_OBJECTION` may stay inline inside the one-key close-out result and shared gate state; it does not require a persisted governed markdown carrier unless explicit audit retention is requested.
12. `TARGET_ARTIFACT_FINGERPRINT` binds the critique to one exact reviewed revision rather than to a loose filename-only target.
13. If the target artifact changes after the critique was issued, the old critique remains historical evidence only; ordinary continuation requires a fresh critique on the current fingerprint or a fresh override bound to the current fingerprint.
14. `validator warnings`, preserved `LIVE_UNCERTAINTIES`, or generalized planning-risk hypotheses do not alone justify `REWORK_REQUIRED` unless they are tied to one blocker-qualified overstatement, contradiction, erased alternative, or direct evidence-binding failure.

---

New clarification added in v1.4:

| Section | Source |
|---|---|
| Section TARGET_REFERENCE / Section RULES revision binding | Formalized that a critique report is bound to an exact target-artifact fingerprint, and that target revision drift turns the prior critique into historical evidence rather than a live continuation carrier |
| Section CRITIC_VERDICT / Section RULES blocker qualification | Added `NON_BLOCKING_RISK` and narrowed blocker qualification so preserved live risk does not automatically become `REWORK_REQUIRED` |

---

# END OF DOCUMENT

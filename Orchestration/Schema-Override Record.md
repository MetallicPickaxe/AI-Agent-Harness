# OVERRIDE_RECORD_SCHEMA v1.1

## PURPOSE

Define the formal override artifact for bypassing a blocking validator or critique result under explicit higher authority.

This artifact makes the bypass visible, bounded, and reviewable.
It is not a silent permission slip.

---

# INPUT

- one target artifact
- one blocking gate signal, critique result, or both
- explicit override authority

---

# OUTPUT STRUCTURE

## 1. ROUND_REFERENCE

Must include:

- `GRN`
- manifest reference

If the target is not inside a governed round:

> NONE

## 2. OVERRIDE_REFERENCE

Include:

- override record ID
- override date

## 3. TARGET_ARTIFACT_REFERENCE

Include:

- target artifact path or ID
- target artifact fingerprint
- owner role

## 4. GATE_OR_CRITIQUE_REFERENCE

Include the exact blocking reference being overridden.

Examples:

- unified close-out gate result
- validator result
- `CRITIQUE_REPORT`

## 5. OVERRIDDEN_SIGNALS

Enumerate the exact blocking signals being overridden.

Allowed examples:

- `VALIDATOR_FAIL`
- `CRITIC_REWORK_REQUIRED`
- `CRITIC_ESCALATE`
- `MISSING_CRITIQUE_REPORT`

## 6. OVERRIDDEN_FINDING_REFERENCE

When the override bypasses one critique finding or a bounded finding subset, enumerate the exact `FINDING_ID` values.

If the override does not depend on critique findings:

> `NONE`

## 7. OVERRIDE_AUTHORITY

State who is issuing the override.

Examples:

- operator
- higher reviewer
- operator-designated administrative role

## 8. JUSTIFICATION

State why ordinary blocking is being overridden.

## 9. RISK_ACCEPTANCE

State the exact accepted risk and what remains unresolved.

## 10. NEXT_ROUTE

Exactly one:

- `ALLOW_ONE_STEP_CONTINUATION`
- `ALLOW_REVIEW_CONTINUATION`
- `FORCE_ESCALATED_TRACKING`

## 11. OVERRIDE_STATUS

Exactly one:

- `APPROVED_OVERRIDE`
- `DENIED_OVERRIDE`
- `EXPIRED_OVERRIDE`

## 12. EVIDENCE_BINDING_BLOCK

Must conform to `Schema-Evidence Binding Block.md`.

## 13. CONCISE_RATIONALE

State why the override status was issued.

---

# RULES

1. One override record covers one bounded blocking situation.
2. Override is exceptional and must remain explicit.
3. A valid override may allow continuation despite a blocking gate signal, but it does not rewrite the original validator or critique result.
4. Deliver the record as `OVERRIDE_RECORD_R####_<OWNER_ROLE>_<TARGET_HINT>_YYYY-MM-DD.md` when the target belongs to a governed round.
5. A critique-based override should bind the exact `FINDING_ID` values it is bypassing rather than broadly muting the whole critique outcome.
6. An approved override is valid only for the exact target-artifact fingerprint named in the record; if the target changes, the override is stale until reissued.

---

New clarification added in v1.1:

| Section | Source |
|---|---|
| Section TARGET_ARTIFACT_REFERENCE / Section OVERRIDDEN_FINDING_REFERENCE / Section RULES bounded override binding | Formalized that override records bind to an exact target-artifact fingerprint and, for critique-based continuation, should enumerate the exact `FINDING_ID` values being bypassed instead of acting like a broad fail eraser |

---

# END OF DOCUMENT

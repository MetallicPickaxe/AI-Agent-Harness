# CRITIQUE_ADJUDICATION_SCHEMA v1.0

## PURPOSE

Define the formal reviewer-side adjudication artifact used after one blocking `CRITIQUE_REPORT` already received one formal `CRITIQUE_RESPONSE`.

This artifact does not replace the critique, the critique response, or an explicit override.
It records the higher reviewer's bounded judgment about whether the original blocker is now cleared, may continue with explicit live risk, remains preserved, or must route through override.

---

# INPUT

- one blocking `CRITIQUE_REPORT`
- one formal `CRITIQUE_RESPONSE`
- the current target artifact revision
- one higher reviewer role with authority over the target owner role

---

# OUTPUT STRUCTURE

## 1. ROUND_REFERENCE

Must include:

- `GRN`
- manifest reference

If the target is not inside a governed round:

> `NONE`

## 2. CRITIQUE_REFERENCE

Include:

- critique artifact path or ID
- critique verdict
- exact challenged `FINDING_ID` set

## 3. CRITIQUE_RESPONSE_REFERENCE

Include:

- critique-response artifact path or ID
- critique-response assessment status

## 4. TARGET_ARTIFACT_REFERENCE

Include:

- target artifact path or ID
- critique target artifact fingerprint
- current target artifact fingerprint
- current adjudication date

## 5. ADJUDICATING_ROLE

Exactly one:

- `L2`
- `L1`
- `OPERATOR_OR_HIGHER_AUTHORITY`

## 6. FINDING_ADJUDICATION_INDEX

Each material finding disposition must include:

- `FINDING_ID`
- `ADJUDICATION_DISPOSITION`
- exact cited surface or reviewer rationale

Allowed `ADJUDICATION_DISPOSITION` values:

- `CLEARED`
- `LIVE_RISK_CONTINUED`
- `PRESERVED`
- `OVERRIDE_REQUIRED`

## 7. LIVE_RISK_CARRY_FORWARD

When the reviewer allows bounded continuation with live risk, enumerate the exact risk that remains live and how downstream flow must preserve it.

If no live risk is being carried forward:

> `NONE`

## 8. AUTHORIZED_NEXT_ROUTE

Exactly one:

- `ALLOW_ORDINARY_CONTINUATION`
- `ALLOW_CONTINUATION_WITH_LIVE_RISK`
- `RETURN_TO_OWNER_FOR_REWORK`
- `REQUIRE_OVERRIDE`
- `OPERATOR_ESCALATION`

## 9. CRITIQUE_ADJUDICATION_VERDICT

Exactly one:

- `BLOCKER_CLEARED`
- `CONTINUE_WITH_LIVE_RISK`
- `BLOCKER_PRESERVED`
- `OVERRIDE_ONLY`

## 10. EVIDENCE_BINDING_BLOCK

Must conform to `Schema-Evidence Binding Block.md`.

## 11. CONCISE_RATIONALE

State why this adjudication is the correct reviewer-side disposition.

---

# RULES

1. One `CRITIQUE_ADJUDICATION` covers one dominant blocking `CRITIQUE_REPORT` on one current target artifact revision.
2. `CRITIQUE_ADJUDICATION` is reviewer-owned. The target owner must not author it, and the shared critic must not author it for its own blocker.
3. `CRITIQUE_ADJUDICATION` is valid only after one formal `CRITIQUE_RESPONSE` already exists, unless the higher reviewer explicitly routes straight to operator escalation.
4. The artifact must bind both the critique-target fingerprint and the current target fingerprint so the reviewer is adjudicating one exact current revision rather than one stale filename reference.
5. `BLOCKER_CLEARED` allows ordinary continuation only for the current target fingerprint named in the adjudication.
6. `CONTINUE_WITH_LIVE_RISK` allows continuation only when the still-live risk is explicitly preserved in `LIVE_RISK_CARRY_FORWARD`; it must not be narrated as if the original critique concern disappeared.
7. `BLOCKER_PRESERVED` keeps the blocker live and routes the artifact back to owner-side rework rather than silently downgrading the blocker into a warning.
8. `OVERRIDE_ONLY` means reviewer-side adjudication is insufficient to continue; an explicit higher-authority override is still required.
9. Deliver the report as `CRITIQUE_ADJUDICATION_R####_<ADJUDICATING_ROLE>_<TARGET_HINT>_YYYY-MM-DD.md` when the target belongs to a governed round.

---

# END OF DOCUMENT

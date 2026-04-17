# HANDOFF_PACKET_SCHEMA v1.5

## PURPOSE

Define the governed markdown carrier used for one explicit downstream handoff packet after one target artifact already passed or attempted the shared close-out gate.

This packet does not replace the target artifact, critique, response, or override carriers. It packages them into one stable downstream reading surface.

---

## REQUIRED STRUCTURE

### 1. `ROUND_REFERENCE`

Must include:

- `GRN` when the target belongs to a governed round
- manifest reference

If the target is not governed:

> `NONE`

### 2. `TARGET_ARTIFACT_REFERENCE`

State:

- target path or target ID
- target filename

### 3. `TARGET_ARTIFACT_TYPE`

State the exact governed artifact family.

### 4. `HANDOFF_STATUS`

Exactly one:

- `READY_FOR_ORDINARY_HANDOFF`
- `READY_WITH_EXPLICIT_WARNING`
- `BLOCKED_PENDING_REWORK`
- `BLOCKED_PENDING_INPUT`
- `BLOCKED_PENDING_PACKET_REPAIR`
- `BLOCKED_PENDING_OVERRIDE`
- `ESCALATED`

### 5. `NEXT_OWNER_OR_REVIEWER`

State the next bounded route explicitly.

### 6. `GATE_RESULT_SUMMARY`

At minimum include:

- `GATE_STATUS`
- `CONTENT_LAYER_STATUS`
- `BUNDLE_LAYER_STATUS`
- `VALIDATOR_STATUS`
- `CRITIC_REQUIRED`
- `CRITIQUE_VERDICT`
- `CRITIQUE_ADJUDICATION_VERDICT`
- `OVERRIDE_STATUS`
- `REVIEW_DECISION_OUTPUT`
- `DOMINANT_WORKFLOW_TRUTH`

### 7. `ARTIFACT_BUNDLE_INVENTORY`

List the bundled carrier set, including the target artifact and any nearby `CRITIQUE_REPORT`, `CRITIQUE_RESPONSE`, `CRITIQUE_ADJUDICATION`, or `OVERRIDE_RECORD`.

### 8. `REQUIRED_ACTIONS`

State the next concrete downstream action set.

If none:

> `NONE`

### 9. `REENTRY_ROUTE_STATUS`

Exactly one:

- `NONE`
- `RETURN_TO_OWNER_FOR_REWORK`
- `RETURN_FOR_FRESH_CRITIQUE`
- `RETURN_TO_REVIEWER`
- `OPERATOR_ESCALATION`

### 10. `AUTO_RETURN_ACTIONS`

List the automatically derived return or escalation actions implied by the current gate state.

If none:

> `NONE`

### 11. `AUTO_CAPTURED_RECORDS`

List the evidence-ledger record references captured during the current close-out path.

If none were captured:

> `NONE`

### 12. `BUNDLE_COMPLETENESS_STATUS`

Exactly one:

- `COMPLETE`
- `INCOMPLETE`

### 13. `BLOCKING_ITEMS`

State exact blocking signals when the handoff is blocked.

If none:

> `NONE`

### 14. `EVIDENCE_BINDING_BLOCK`

Must conform to `Schema-Evidence Binding Block.md`.

### 15. `CONCISE_HANDOFF_NOTE`

State one concise downstream-oriented explanation of why this packet is ready or blocked.

---

## RULES

1. Produce one `HANDOFF_PACKET` per dominant target artifact only when a real downstream handoff, warning / blocker route, escalation route, or explicit output request exists.
2. The packet must not silently rewrite or absorb the target artifact.
3. The packet should be generated from the current close-out gate state rather than hand-written from memory, including any explicit re-entry route, auto-return actions, and auto-captured close-out records available at generation time.
4. Deliver the packet as `HANDOFF_PACKET_R####_<TARGET_TYPE>_<TARGET_HINT>_YYYY-MM-DD.md` when governed and persistence is actually required by Rule 1.
5. `HANDOFF_STATUS` must not overstate the underlying close-out gate result.
6. If one `L1_INTEGRATION_REVIEW` is blocked on missing external validation input, the packet must preserve that truth as input-blocked rather than rewriting it as ordinary content failure.
7. Packaging-layer diagnostics from one post-write bundle scan must not silently erase the dominant review-layer disposition; carry both `CONTENT_LAYER_STATUS` and `BUNDLE_LAYER_STATUS` explicitly when they differ.
8. A clean `PASS` path with no real downstream packaging need may keep the handoff payload inline inside the one-key close-out result rather than persisting one additional governed markdown carrier.
9. When one blocking critique was resolved through reviewer-side adjudication rather than fresh critique or override, the packet must preserve that fact explicitly instead of rewriting the result as if no blocker ever existed.
10. When `CRITIQUE_VERDICT = NON_BLOCKING_RISK`, the packet must preserve that truth as explicit carry-forward warning rather than rewriting it as `PASS` or ordinary clearance.

---

# END OF DOCUMENT

# DEBUG_DISCIPLINE v1.3

## PURPOSE

Mandatory thinking-step checklist for any current or future role performing code-level bug investigation, bug-fix implementation, fix verification, fix-adequacy review, or bug-fix task decomposition. This is not a governance process - it is a **cognitive discipline** that prevents the class of errors where a fix is written but fails at runtime due to untraced call-path gates, unexamined log anomalies, or unverified state initialization.

Any role touching debug work MUST follow these steps.

---

## ACTIVATION RULE

This discipline is activated by the actual work, not by manual operator wording.

Apply it automatically whenever the current work includes one or more of the following:

- symptom investigation
- runtime anomaly explanation
- crash-path or fault-path correction
- bug-fix planning
- bug-fix implementation
- fix verification
- fix-adequacy review

If debug-relevant work is discovered only after execution has started, activate this discipline immediately and treat missing debug evidence as a blocker rather than an optional follow-up.

---

## RULE 1 - Entry-to-Effect Trace

**Before declaring any fix complete, trace the modified code path from the outermost system entry point through every gate, filter, and dispatch to the final effect site.**

### Procedure

1. Identify the **system entry point** - the first function the runtime calls (e.g., `OnKeyDown` for keyboard input, `WndProc` for window messages, HTTP handler for web requests).
2. Walk forward through every intermediate function, listing each **gate** (conditional branch, whitelist check, ownership test, null guard, state flag) between entry and the fix site.
3. For each gate, answer: **does the target input pass this gate?** Record pass/fail with the concrete value.
4. If ANY gate is unverified or fails, the fix is NOT complete - either fix the gate or document why the gate correctly blocks the input.

### Example (from real failure)

```
Target: F12 key (0x7B) should reach engine's CycleRotationMode handler.

Trace:
  OnKeyDown(vkCode=0x7B)
  -> IsSemanticImeOwnedKey(0x7B) - checks A-Z? NO. Punctuation? NO. Composition ctrl? NO.
  -> Returns FALSE -> key is pass-through, NEVER reaches engine.

Root cause: F12 not in whitelist.
Fix: Add VK_F12 check to IsSemanticImeOwnedKey.
```

Without this trace, the engine handler looks correct and the bug is invisible.

---

## RULE 2 - Log Anomaly = Must Explain

**Every anomalous value in diagnostic logs must be explained to root cause. "Noted" is not acceptable.**

### Procedure

1. When reviewing a diagnostic log, identify every field value that differs from expected.
2. For each anomalous value, ask: **why is this value what it is?**
3. Chain the "why" until you reach a code-level root cause or an external condition you can verify.
4. If you cannot explain an anomaly, flag it as UNRESOLVED - do not proceed as if it is benign.

### Example (from real failure)

```
Log line: HandleFrameReady: CurrentContext=False, LayoutSink=False

Expected: CurrentContext=True (should be set when document has focus)

Why False?
  -> _currentContext is set in OnSetFocus(ITfDocumentMgr pdimFocus, ...)
  -> That OnSetFocus is from ITfThreadMgrEventSink
  -> Log shows "ThreadMgrEventSink registered" but ZERO calls to "OnSetFocus (ThreadMgr)"
  -> Why no calls? -> Sink registered AFTER document already had focus -> no change event fired
  -> Root cause: missing initial focus sync after sink registration
```

Skipping this chain meant the fix for caret positioning was incomplete across two fix cycles.

---

## RULE 3 - State Initialization Audit

**Any state that depends on callbacks or events for initialization must be audited for the "already happened" case.**

### Checklist

For every piece of state that is set inside a callback/event handler:

- [ ] What is the initial value before the callback fires?
- [ ] What happens if the triggering event already occurred before the handler was registered?
- [ ] Is there a manual sync/poll mechanism to capture the current state at registration time?
- [ ] If the callback never fires, does the system degrade gracefully or silently malfunction?

### Common Patterns That Need This Audit

| Pattern | Risk |
|---------|------|
| Event sink registration (COM `AdviseSink`) | Event already fired before registration |
| Observer/listener subscription | State already changed before subscription |
| Callback-based initialization | Callback never invoked in certain app contexts |
| Lazy initialization via first-use trigger | Trigger condition never met in certain paths |

---

## RULE 4 - Post-Fix Data Flow Simulation

**After writing a fix, simulate execution with concrete runtime values. Do not rely on "the code looks right."**

### Procedure

1. Pick the concrete input that triggers the bug (e.g., `vkCode = 0x7B`, `fForeground = 1`).
2. Walk through the FIXED code path with this value, evaluating each expression.
3. At each branch, record which branch is taken and why.
4. At the effect site, confirm the intended behavior occurs with these values.
5. Check the return value and how the caller handles it.

### Anti-Pattern

```
BAD:  "Added F12 to the handler, it should work now."
GOOD: "vkCode=0x7B -> IsSemanticImeOwnedKey: hits new VK_F12 check at line 653 -> returns true
       -> Flag_IsOwnedByIme=true -> passes CanOwnAtBoundary gate
       -> engine.OnKeyDown receives 0x7B -> hits F12 handler at line 96
       -> CycleRotationMode() called -> _pendingNavigationDelta=int.MinValue -> return true
       -> caller: navDelta=int.MinValue -> ForceRepaint() called OK"
```

---

## RULE 5 - Reproduction And Verdict Must Stay Explicit

**Do not let a debug conclusion skip the reproduction state, the real fix tier, or the fate of alternative hypotheses.**

### Minimum output expectation

For any debug-sensitive diagnostic or fix-verification artifact:

1. State whether the symptom was reproduced in the relevant scope.
2. If a fix was tested, state whether the symptom is still reproduced after the change.
3. Classify the current result as one of:
   - `ROOT_CAUSE_FIXED`
   - `SYMPTOM_MITIGATED`
   - `WORKAROUND_ONLY`
   - `INCONCLUSIVE`
4. If another plausible explanation remains live, preserve it explicitly rather than writing as if it has vanished.

### Anti-Pattern

```
BAD:  "Issue fixed."
GOOD: "Pre-fix reproduction: REPRODUCED. Post-fix reproduction: NOT_REPRODUCED.
       Fix verdict tier: SYMPTOM_MITIGATED.
       Alternative hypothesis 'stale state race' remains STILL_LIVE pending wider-session replay."
```

If the bug was never reproduced, do not casually upgrade the verdict to `ROOT_CAUSE_FIXED` without exact bounded evidence explaining why direct reproduction was unavailable.

---

## SCOPE BOUNDARY

This discipline covers **how to debug correctly**. It does NOT:

- Replace or bypass the standard orchestration pipeline for feature work
- Authorize architectural changes (HARD_INVARIANT mutation requires standard ADR process)
- Authorize public contract modifications
- Substitute for test evidence - build verification and test execution remain required

If a bug fix requires changes that cross these boundaries, escalate to the standard pipeline.

---

## INTEGRATION

- **L1 brief generation (Phase 5)**: When producing a CHANGE_BRIEF for a bug-fix cycle, L1 must assess whether the prescribed fix direction is based on confirmed root-cause evidence or inferred from symptoms only. If inferred only, L1 must route through Phase 5.5 (Diagnostic Investigation) before Phase 6 proceeds. This ensures Rules 1-5 are applied BEFORE the fix direction is committed, not only after implementation.
- **L3 diagnostic investigation (Phase 5.5)**: When assigned a diagnostic scope, L3 applies all 5 rules as investigation tools (not fix-verification tools) to confirm or reject the CHANGE_BRIEF's root-cause hypothesis and fix direction.
- **L3 execution (Phase 7)**: Follow all 5 rules during bug-fix implementation. If L3 discovers during execution that the fix direction is technically infeasible based on platform API evidence, L3 must escalate per `Constraint-L3.md` Section ESCALATION TRIGGERS rather than implementing a direction known to be wrong.
- **L2 task decomposition**: When decomposing bug-fix tasks, include "Entry-to-Effect Trace" as an explicit done-gate per task
- **L1 review (Phase 8)**: When reviewing bug-fix evidence, verify that the trace was performed (not just "code changed and it builds"). When all tests are structural-only, apply the structural-only test ceiling rule from `Constraint-L1.md`.
- **Future or nonstandard roles**: If the role's actual work includes debug-relevant behavior, the same 5 rules apply automatically even if the role was not pre-listed when this document was written
- **Log extraction**: Pair with `Guidance-L3 Log Extraction.md` when processing large diagnostic logs; Rule 2 applies to extracted anomalies

---

# END OF DOCUMENT

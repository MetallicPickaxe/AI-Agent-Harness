# Execution Loop

Use this note as a compact checklist for L3 recon or execution task loops.

1. Validate the assigned work unit.
2. If the work unit is one recon unit, read only the approved recon boundary and `SYSTEM_RECON_SPEC`, perform structural mapping only, and produce one dated scoped recon artifact.
3. If the entry path is an approved recon scope, treat that scope as the active work item and repeat the recon-unit loop serially for each covered recon unit in declared order.
4. Keep each covered recon unit as its own atomic loop with its own pre-task and post-task memory sync; do not merge adjacent recon units into one shared loop.
5. Do not pause after a covered recon unit or wait for fresh routing/approval between already-approved adjacent recon units in the same recon scope unless a valid stop condition appears.
6. If recon stops before scope completion, explicitly report the triggered valid stop condition, the last closed covered recon unit, the interrupted current recon unit if any, and the next unclosed covered recon unit for resume.
7. Convenience pause, output-length preference, or "enough progress for now" is not a valid recon stop condition.
8. After the last covered recon unit closes, run one separate recon close-out loop as its own atomic task and produce final `GLOBAL_RECON` conforming to `SYSTEM_RECON_SPEC`; do not treat the covered recon scope as complete before this close-out closes.
9. Wrap that recon close-out task with its own pre-task and post-task memory sync; do not reuse the last covered recon unit's memory cycle.
10. If the work unit is one Phase 7 task packet, implement the smallest scoped change.
11. Compile or run the relevant checks.
12. Write the required tests from `Test Intent`.
13. Run local verification according to the frozen `TEST_VERIFICATION_TIER` and `TEST_EXECUTION_BUDGET`: targeted tests first when required, broader affected tests only when required.
14. If the frozen verification tier or budget is missing, contradictory, or breached, escalate instead of waiting indefinitely or inventing a weaker verification route.
15. Run the implementation red-flag self-audit on the final diff:
   - no broad catch-all recovery unless explicitly bounded upstream
   - no silent swallow / continue / retry / skip path hiding a failure
   - no generic truncation / hard-cap / empty-return / default-return masking
   - no undeclared degraded-success or contract drift from fallback behavior
   - if uncertificated, low-confidence, or rework execution: treat any uncertainty as escalation
16. Produce `TEST_EVIDENCE_REPORT` as a dated `.md` evidence file:
   - Task ID
   - Test command
   - Passed / Failed counts
   - Duration
   - Failed test IDs
   - Matched-test count or equivalent selection result when targeted execution is required
   - Equivalence marker when applicable
17. Produce `DIFF_INTERPRETATION` as a dated `.md` evidence file conforming to `Schema-Diff Interpretation.md`, explicitly disclosing any new fallback/guard/truncation behavior or stating none when relevant.
18. Do not close the task until both `TEST_EVIDENCE_REPORT` and `DIFF_INTERPRETATION` exist as `.md` handoff artifacts.
19. If the entry path is an approved execution scope, treat that scope as the active work item and repeat steps 10-18 serially for each covered packet in declared order.
20. Keep each covered packet as its own atomic loop with its own pre-task and post-task memory sync; do not merge adjacent packets into one shared loop.
21. Do not pause after a covered packet or wait for fresh routing/approval between already-approved adjacent packets in the same scope unless a valid stop condition appears.
22. If continuous context is lost mid-scope, keep already closed packets closed and restart only the interrupted current packet loop on resume.
23. If execution stops before scope completion, explicitly report the triggered valid stop condition, the last closed covered packet, the interrupted current packet if any, and the next unclosed covered packet for resume.
24. Convenience pause, output-length preference, or "enough progress for now" is not a valid stop condition.
25. After the last covered packet closes, run one separate summary close-out loop as its own atomic task and produce `L3_EXECUTION_SUMMARY` as a dated `.md` evidence file conforming to `Schema-L3 Execution Summary.md` for that covered task range or scope; do not treat the scope as complete before this summary closes.
26. Wrap that summary task with its own pre-task and post-task memory sync; do not reuse the last covered Phase 7 packet's memory cycle.
27. Do not treat the covered execution scope as ready for Phase 8 until `L3_EXECUTION_SUMMARY` exists.
28. Memory is append-only: each sync appends a new dated entry to existing content; never delete, overwrite, or summarize away prior entries. Preserve prior session entries on initialization. Structural compression is operator-authorized only.
29. Escalate immediately if invariant, contract, scope, recon-scope, summary-scope, red-flag self-audit, or frozen test-budget uncertainty appears.
30. When the work involves bug investigation or fix implementation, additionally follow `Guidance-Debug Discipline.md`:
   - Entry-to-Effect Trace: trace from outermost entry to fix site through every gate; unverified gate = incomplete fix.
   - Log Anomaly = Must Explain: every anomalous log value must be root-caused.
   - State Initialization Audit: audit callback-dependent state for "event already fired before registration" case.
   - Post-Fix Data Flow Simulation: simulate with concrete runtime values after writing the fix.

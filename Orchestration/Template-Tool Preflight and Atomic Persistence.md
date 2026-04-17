# TOOL_PREFLIGHT_AND_ATOMIC_PERSISTENCE_TEMPLATE v1.0

## PURPOSE

Define the canonical reusable template for tool preflight, minimal smoke tests, atomic persistence, and stalled-operation reporting whenever AI performs documentation, governance, or data writes.

This document is reusable orchestration guidance, not a project-local governance artifact.

---

# APPLICABILITY

Use this template whenever work includes any of the following:

- creating or updating governance documents,
- creating or updating documentation or data files,
- multi-file write plans,
- first-time or low-confidence tool usage before trust is established,
- long-running or stateful tool operations whose success is not instantly observable.

---

# PREWRITE_CAPTURE_TEMPLATE

Before the first real write, explicitly state or fill these fields:

- `TARGET_WRITE_SURFACE`
- `EXCLUDED_SURFACE`
- `CHOSEN_TOOL`
- `TOOL_FIT_REASON`
- `SMOKE_TEST`
- `SUCCESS_ORACLE`
- `FIRST_ATOMIC_WRITE`
- `POST_WRITE_CHECK`

---

# TOOL_SELECTION_TEMPLATE

- Use read-only inspection tools first when confirming current state, file paths, or existing content.
- Use the smallest write-capable tool that can close the next atomic step safely.
- Prefer one file or one tightly coupled file set before wider edit surfaces.
- Use validators, read-back checks, or quick structural checks immediately after each atomic write when available.
- If two tools can both close the step, choose the one with the smaller blast radius and clearer failure surface.

---

# PREWRITE_PREFLIGHT

1. Confirm current state from disk or observed tool output, not from assumption.
2. Confirm the exact target write surface and the excluded surface.
3. Confirm the chosen tool is the smallest one that can safely close the next write step.
4. Name the success oracle before invoking the real write.
5. If tool availability, path resolution, or input shape is still uncertain, do not run the real write yet.

---

# SMOKE_TEST_RULE

- Run the smallest safe call that proves the tool, path, and basic I/O surface behave as expected.
- Prefer read-only, dry-run, single-file, or otherwise low-blast-radius confirmation.
- If the smoke test blocks, errors, or returns ambiguous state, stop and report before continuing.
- Never treat tool invocation by itself as proof that the full write path is safe.

---

# ATOMIC_PERSISTENCE_RULES

- Land one dominant write concern at a time.
- Prefer one file or one tightly coupled file set per write step.
- Read back the changed file or files immediately after each atomic write.
- Report what was just confirmed before starting the next write step.
- Do not batch unrelated governance, template, or skill changes into one opaque persistence pass.
- If a later step depends on an earlier write, validate the earlier write first.

---

# STALL_AND_REPORTING_RULES

- If a command or tool output is delayed, incomplete, or ambiguous, poll only as much as needed to confirm that the state is still unresolved.
- Do not queue more writes behind an unresolved tool state.
- Treat `not yet confirmed` as a blocker, not as silent success.
- When blocked, report:
  - current tool or command,
  - observed state,
  - missing confirmation,
  - safest next action.

---

# CONSUMPTION_RULES

- Any skill or agent that performs persistence-heavy work in this repository should read or cite this template before multi-step writes.
- Skill-local instructions may specialize this template for one narrow workflow, but they must not silently relax the preflight, smoke-test, atomic-write, or stalled-operation reporting requirements.
- If another project-level governance artifact imposes a stricter rule, the stricter rule wins.

---

# REFERENCE TRACEABILITY

- Active version resolved through `Orchestration/Version-Manifest.md`.

---

# END OF DOCUMENT

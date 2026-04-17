# Atomicity Patterns

Use this note when a task packet feels too thick for a low-context executor.

## Elementary-Safe Default

Prefer tasks that have:

- One dominant behavior
- One dominant change surface
- One primary implementation concern
- One independently understandable test intent

## Common Decomposition Patterns

Split these surfaces apart when possible:

- Input loading vs validation gate
- Prompt skeleton vs safety embedding
- Runtime scaffold/preflight vs session setup/load vs execution/generation
- CLI argument parsing vs validate-only flow vs generation flow vs trace/file output
- Happy path delivery vs unrelated failure-policy work
- Crash-path root-cause correction vs test-selector or harness mechanics vs evidence packaging
- Product/runtime behavior vs runner/filter targeting behavior vs report-only inventory repair

## Crash-Path Split Pattern

When a task is framed as "fix a crash" or "stop host abort", do not treat every related action as one atom.

Prefer this split order:

1. Crash-path localization or boundary correction in the product/runtime code
2. Traversal, navigation, or state-transition correction if it is a separate dominant behavior
3. Exit-path normalization only if it is still part of the same bounded correction
4. Targeted test-selection or harness mechanics as a separate atom when they require their own reasoning
5. Evidence-only repair as a separate atom when code is already acceptable but close-out artifacts are not

Do not bundle all of the following into one task unless inseparable:

- crash suppression
- fallback-policy change
- test-runner targeting
- failed-test inventory formatting

## Selector / Harness Split Pattern

If a task needs non-trivial suite selection, corpus slicing, filter construction, runner-mode choice, or wrapper-test mechanics, assume split-first.

Preferred decomposition:

1. Runtime behavior atom
2. Selector or harness atom
3. Evidence close-out atom only when reporting or inventory repair remains after the first two atoms

Keep selector or harness work separate when any of these are true:

- The targeting method cannot be described in one short sentence alongside the runtime behavior
- The targeting method touches different files or a different subsystem than the runtime fix
- The targeting method can fail independently of the runtime behavior
- A low-context executor would need to invent filter syntax, suite mapping, or harness routing logic

## Evidence-Only Repair Pattern

Use a narrow evidence-only repair atom when:

- product code is already accepted or left unchanged
- the remaining problem is missing/invalid `TEST_EVIDENCE_REPORT`, failed-ID inventory, targeted command reproducibility, or summary completeness

Do not reopen product/runtime atoms just because close-out evidence is deficient.
Do not hide an under-specified runtime task inside an evidence-only label.

## Quick Heuristics

Split further when the same proposed task would require any two of these at once:

- modifying product/runtime code
- modifying runner/filter/wrapper-test mechanics
- changing fallback or guard behavior
- rebuilding failed-test inventories or summary-only artifacts

If two of those surfaces are both present, the default assumption is "more than one atom" unless L2 can clearly justify inseparability.

## Split Trigger

Split further when any of the following appears:

- The task description naturally contains multiple independent verbs joined by `and`.
- The test intent would require multiple unrelated behavioral claims.
- The executor would need broad repo reconstruction to understand what to change.
- The task mixes core proof path with optional observability or convenience features.
- The task mixes crash-path correction with selector or evidence-path mechanics.

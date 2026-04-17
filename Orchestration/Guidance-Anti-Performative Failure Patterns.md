# ANTI_PERFORMATIVE_FAILURE_PATTERN_LIBRARY v1.1

## PURPOSE

Provide a shared catalog of canonical anti-patterns for review, validator tuning, and future rule tightening.

This is not a separate phase artifact.
It is a reusable reference surface for identifying failure modes that look orderly but do not materially advance the work.

---

## PATTERN 1 - SINGLE-SURFACE BREADTH INFLATION

Shape:

- one file, one command, or one artifact is inspected
- the result is reported as if multiple surfaces were checked

Typical bad phrasing:

- "checked multiple relevant files"
- "verified across the package"
- "reviewed the outputs"

Correct handling:

- enumerate the exact surfaces
- if only one surface was checked, say one surface

---

## PATTERN 2 - ADMINISTRATIVE COMPLETION WITHOUT MATERIAL DELTA

Shape:

- a document is produced
- headings are complete
- but no new fact, no new elimination, no code delta, and no blocker confirmation exists

Correct handling:

- keep the atom open, or
- mark it blocked / non-substantial, or
- shrink the task

---

## PATTERN 3 - BORROWED ROOT-CAUSE CONFIDENCE

Shape:

- one plausible fix site is found
- the report upgrades that plausibility into confirmed root cause

Correct handling:

- use `INCONCLUSIVE` or equivalent until competing explanations are actually eliminated

---

## PATTERN 4 - TEST CLAIM WITHOUT REPLAYABLE PROOF

Shape:

- the report claims the issue was tested or verified
- but there is no rerunnable command, selector, input sample, or actual observed output

Correct handling:

- attach one replayable verification pack, or
- downgrade the claim strength explicitly

---

## PATTERN 5 - UNCHECKED SURFACE SILENCE

Shape:

- a relevant surface was not checked
- the artifact stays silent
- the silence is then interpreted as confidence

Correct handling:

- record the omission under `OUT_OF_SCOPE_OR_NOT_CHECKED`

---

## PATTERN 6 - TOKEN-SPENDING LOOP WITHOUT PROGRESS

Shape:

- multiple artifacts or replies are generated
- each one restates the problem
- none adds new fact or new elimination

Correct handling:

- treat the loop as stalled
- stop and identify the exact next evidence needed

---

## PATTERN 7 - REPRODUCTION-FREE FIX INFLATION

Shape:

- the artifact claims the issue is fixed
- but `REPRODUCTION_STATUS` does not show a meaningful pre-fix reproduction and post-fix disappearance path
- or the artifact hides behind environment limitation without throttling certainty

Correct handling:

- expose whether the bug was actually reproduced before the fix
- expose whether the symptom actually disappeared after the fix
- if reproduction is not possible in scope, lower the verdict strength explicitly

---

## PATTERN 8 - SYMPTOM MITIGATION SOLD AS ROOT-CAUSE FIX

Shape:

- the observed symptom is narrower, delayed, masked, or guarded
- but the artifact upgrades that narrower improvement into `ROOT_CAUSE_FIXED`

Correct handling:

- use `SYMPTOM_MITIGATED` when the symptom is merely reduced or narrowed
- use `WORKAROUND_ONLY` when survival depends on a guard or workaround
- reserve `ROOT_CAUSE_FIXED` for evidence that actually removes the underlying causal path

---

## PATTERN 9 - ALTERNATIVE HYPOTHESIS DISAPPEARANCE

Shape:

- the critic or diagnostic step raised meaningful competing explanations
- the later response or close-out artifact no longer mentions them
- the silence is then treated as if the alternatives had been disproven

Correct handling:

- preserve each meaningful alternative under `ALTERNATIVE_HYPOTHESIS_DISPOSITION`
- mark each one as `REJECTED_WITH_EVIDENCE`, `STILL_LIVE`, or `OUT_OF_SCOPE`
- never let competing explanations disappear only because the prose became more confident

---

## REVIEWER USE

When review or validator output flags one of these patterns:

1. identify the exact pattern ID,
2. cite the exact surface where it appears,
3. require the minimal corrective action rather than broad restarts by default.

---

# END OF DOCUMENT

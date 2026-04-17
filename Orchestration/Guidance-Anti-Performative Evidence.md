# ANTI_PERFORMATIVE_EVIDENCE_DISCIPLINE v1.5

## PURPOSE

Mandatory evidence and communication discipline for any current or future role performing routing, recon, planning, execution, review, or scope close-out.

This is not a separate governance phase. It is a cross-cutting anti-bureaucratic rule set that prevents the failure mode where an agent:

- consumes tokens without producing new facts,
- closes artifacts because the format looks complete,
- inflates confidence beyond the inspected evidence,
- claims multi-source checking that did not actually happen,
- or turns one sampled observation into a fake "validated answer."

Any role touching governed work MUST follow these rules.

---

## ACTIVATION RULE

This discipline is activated by the actual work, not by operator wording.

Apply it automatically whenever the current work includes one or more of the following:

- route selection,
- brownfield startup narrowing,
- recon,
- compatibility analysis,
- planning,
- implementation,
- test evidence,
- review,
- rework,
- summary close-out,
- any artifact that asserts completion, correctness, validation, or blocker status.

If the work surface becomes evidence-sensitive only after execution starts, activate this discipline immediately and treat missing evidence as a blocker rather than an optional cleanup item.

---

## RULE 1 - CLAIM-TO-EVIDENCE BINDING

Any statement that implies inspection, verification, or search coverage must be bound to exact evidence.

This includes claims such as:

- "checked"
- "verified"
- "searched"
- "confirmed"
- "looked across multiple files"
- "tested"
- "found the correct answer"
- "the issue is fixed"

### Minimum binding requirement

For each such claim, record enough detail for another reviewer to challenge it:

1. exact file, artifact, command, or log surface inspected,
2. exact observation taken from that surface,
3. what that observation proves,
4. what it does NOT yet prove.

If the work claims breadth:

- enumerate the exact surfaces inspected, or
- state the exact count and list them.

Do not replace exact evidence with phrases such as "several places", "multiple tests", "a few files", or "looks right now."

---

## RULE 2 - MATERIAL DELTA OBLIGATION

An atom must not close merely because a document exists or a status field can be filled.

Each closed atom must establish at least one material delta from the immediately previous state:

- `NEW_FACT_ESTABLISHED`
- `PLANNING_OR_PACKET_DELTA_LANDED`
- `CODE_OR_TEST_DELTA_LANDED`
- `BLOCKER_CONFIRMED_WITH_EVIDENCE`
- `HYPOTHESIS_REJECTED_WITH_EVIDENCE`

If none of these occurred, the atom is not complete. It is either:

- still open,
- blocked,
- or non-substantial and should not have been treated as a substantial atom.

Process narration, artifact formatting, and role handoff prose do not count as material delta on their own.

---

## RULE 3 - UNKNOWN PRESERVATION

When evidence is incomplete, preserve the uncertainty explicitly.

Required behavior:

- say `UNVERIFIED`, `INCONCLUSIVE`, or equivalent when appropriate,
- list the remaining live alternatives,
- state the exact next evidence needed to resolve them.

Forbidden behavior:

- converting one plausible explanation into the answer,
- writing around the uncertainty with polished prose,
- implying that a narrow sample proves global correctness,
- hiding unresolved gaps behind generic "looks consistent" language.

---

## RULE 4 - NO INFLATED BREADTH OR BORROWED CONFIDENCE

Do not claim more search breadth, test breadth, or certainty than the work actually earned.

Examples of invalid behavior:

- reading one or two files and reporting "checked multiple relevant files" without listing them,
- finding one plausible fix site and reporting "root cause confirmed",
- sampling one command or one result subset and reporting "tests verified",
- selecting one artifact from a family and reporting "reviewed the package."

If the work inspected one surface, say one surface.
If the work inspected three surfaces, name the three surfaces.
If the work does not eliminate competing explanations, do not speak as if it does.

---

## RULE 5 - REVIEWERS MUST REJECT EVIDENCE-EMPTY COMPLETION

Downstream reviewers must not approve artifacts that are structurally complete but evidentially hollow.

An artifact is review-failing if it is any of the following:

- process-complete but adds no material delta,
- high-confidence but weakly cited,
- claims breadth without exact enumeration,
- hides ambiguity that should remain explicit,
- uses status language as a substitute for proof.

The correct downstream action is not "accept with caveat."
The correct downstream action is to block, rework, or reopen at the minimal necessary layer.

---

## RULE 6 - SHARED STRUCTURE AND VALIDATOR

When an active schema requires `EVIDENCE_BINDING_BLOCK`, roles must use that shared structure rather than inventing local substitutes.

When the active role constraint requires the shared validator:

- a `FAIL` result blocks handoff or approval unless the operator explicitly overrides,
- a `WARN` result may proceed only if the emitting/reviewing role records why the warning is non-blocking,
- a validator pass never replaces role judgment, review authority, or hard constraints.

---

## RULE 7 - PREFER STRUCTURED EVIDENCE OVER RETOLD EVIDENCE

When a current tool or workflow can preserve evidence as structured records or objects, prefer that route over free-text retelling.

Examples:

- captured evidence records
- evidence object payloads
- rendered evidence-binding blocks compiled from structured data

Free-text explanation still matters, but it must not be the only durable carrier when a stronger structured carrier exists.

---

## RULE 8 - HIGH-RISK CLAIMS SHOULD BE REPLAYABLE

When a diagnostic, verification, or fix-adequacy conclusion depends on a rerunnable command, bounded selector, deterministic sample, or reproducible step sequence, the artifact should reference one replayable verification pack.

If the conclusion is not replayable:

- say so explicitly,
- state the limiting condition,
- do not speak as if the conclusion is stronger than the replayability permits.

---

## RULE 9 - CONFIDENCE THROTTLING

High-confidence language must shrink to the evidence actually earned.

If the evidence does not eliminate meaningful alternatives, do not use phrases such as:

- `verified`
- `confirmed`
- `root cause found`
- `issue fixed`
- `checked across multiple files`

Prefer explicit bounded states such as:

- `PARTIALLY_SUPPORTED`
- `SUPPORTED_BY_BOUND_EVIDENCE`
- `INCONCLUSIVE`
- `UNVERIFIED`

---

## RULE 10 - NO-PROGRESS LOOP DETECTION

If consecutive artifacts or replies spend tokens without adding a new fact, a new elimination, a code/test delta, or an evidence-backed blocker confirmation, the work is stalled.

In that state:

- do not keep narrating progress,
- stop the loop,
- name the exact next evidence needed.

---

## RULE 11 - USE THE SHARED CLOSE-OUT GATE FOR GATE-REQUIRED ARTIFACTS

When the active pipeline or role constraint marks an artifact family as close-out-gate-required, do not hand it off or approve it through ad hoc local checks.

Use the shared close-out gate so the following are checked together:

- validator status
- critic requirement and verdict when applicable
- critique response state when applicable
- override state when applicable

If the gate is blocking:

- do not narrate around it
- either revise, rebut through formal response, or override explicitly

---

## RULE 12 - DEFAULT EVIDENCE LEDGER

When governed project-local work captures evidence records automatically or semi-automatically and no stronger route is explicitly required, the default append ledger should be:

`Governance/EVIDENCE_RECORDS.jsonl`

Do not treat scattered temporary JSON files as the durable default carrier when the shared project-local ledger exists.

---

## RULE 13 - ROLE-LOCAL ONE-KEY CLOSE-OUT SHOULD CAPTURE THE WHOLE BUNDLE

Where a role-local one-key close-out wrapper exists, prefer that wrapper over ad hoc local sequencing.

The wrapper should, in one bounded flow:

- compile one critique packet,
- generate one bounded baseline `CRITIQUE_REPORT` where the family is critic-required,
- run the shared close-out gate,
- generate one governed `HANDOFF_PACKET`,
- append the key generated surfaces and gate summary to the default evidence ledger,
- and run one minimal post-write bundle scan so the generated package is not released without checking its own generated carriers.

---

## RULE 14 - OWNER RESPONSES MUST BE STRONGER THAN RHETORIC

When a blocking critique already exists and the owner supplies one `CRITIQUE_RESPONSE`, that response must not be treated as acceptable purely because it sounds cooperative or confident.

At minimum, the response must:

- cover the material `FINDING_ID` values,
- enumerate revised surfaces when revision is claimed,
- bind rebuttal to exact `CLAIM_ID` / `SURFACE_ID` pairs when rebuttal is claimed,
- and route to fresh critique, reviewer return, or explicit escalation rather than silently reopening ordinary flow.

---

## RULE 15 - DEBUG ARTIFACTS MUST EXPOSE REPRODUCTION, VERDICT TIER, AND ALTERNATIVE DISPOSITION

For debug-sensitive work, do not let the strongest claim hide inside prose.

At minimum:

- diagnostic artifacts should state bounded reproduction status inside the diagnostic scope,
- diagnostic or critique-response artifacts should preserve the disposition of meaningful alternative hypotheses rather than letting them disappear,
- fix-verification artifacts should explicitly state whether the result proves root-cause removal, symptom mitigation only, workaround only, or remains inconclusive.

Forbidden behavior:

- reporting "fixed" without saying whether the bug was reproduced before and cleared after,
- reporting "root cause confirmed" while alternative hypotheses remain live but unnamed,
- collapsing workaround-only behavior into root-cause-fixed language.

Where the active schema exposes dedicated fields for reproduction status, fix verdict tier, or alternative-hypothesis disposition, roles must use those fields instead of burying the distinction in narrative prose.

---

## CANONICAL STATUS VOCABULARY

Use the following status vocabulary when applicable instead of improvised prose:

- `NEW_FACT_ESTABLISHED`
- `PLANNING_OR_PACKET_DELTA_LANDED`
- `CODE_OR_TEST_DELTA_LANDED`
- `BLOCKER_CONFIRMED_WITH_EVIDENCE`
- `HYPOTHESIS_REJECTED_WITH_EVIDENCE`
- `UNVERIFIED`
- `INCONCLUSIVE`
- `PARTIALLY_SUPPORTED`
- `SUPPORTED_BY_BOUND_EVIDENCE`
- `EVIDENCE_EMPTY`
- `CONFIDENCE_INFLATED`

Roles may add narrower local statuses only when they do not weaken these meanings.

---

## INTEGRATION

- `L1`: must reject review packages and planning releases that are process-complete but evidence-empty, and must not issue approval based on administrative completeness alone.
- `L2`: must not hand L3 a packet whose key planning claims are unsupported, ambiguity-smoothed, or falsely broad.
- `L3`: must not close recon, diagnostic, execution, or summary artifacts without exact evidence binding and one material delta per atom.
- Reviewers and validators: should use `Guidance-Anti-Performative Failure Patterns.md` as the shared anti-pattern catalog when tuning checks or classifying failure modes.
- Future roles: if the role asserts facts, verification, completion, or blocker status, the same rules apply automatically.

---

## VERSION_NOTE

v1.5 adds explicit anti-misreport structure for debug-sensitive work:

- reproduction-status expectation for diagnostic and verification artifacts,
- explicit fix-verdict tiering,
- explicit alternative-hypothesis disposition rather than silent disappearance.

v1.4 adds deeper automation and response-hardening on top of the first close-out chain:

- whole-bundle one-key close-out expectation,
- automatic evidence capture across generated close-out carriers,
- owner-response anti-rhetoric rule.

v1.3 adds closure and durability strengthening beyond the first critic baseline:

- shared close-out gate expectation,
- formal critique-response / override handling,
- default project-local evidence-ledger path.

v1.2 adds stronger anti-performative control beyond the first validator baseline:

- structured evidence preference,
- replayable verification expectation for high-risk conclusions,
- confidence throttling,
- no-progress loop detection,
- shared anti-pattern library alignment.

---

# END OF DOCUMENT

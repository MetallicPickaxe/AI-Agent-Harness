# ORCHESTRATION_CRITIQUE_DISCIPLINE v1.8

## PURPOSE

Define the shared critic overlay used to challenge evidence-light, confidence-inflated, or weakly reasoned artifact close-out before ordinary handoff or approval continues.

The critic is a bounded adversarial role.
It is not a new main orchestration layer, not a substitute for review authority, and not a second implementation role.

---

## ROLE POSITION

The critic is an overlay role, not a main semantic layer.

The main role chain remains:

- `L3 -> L2 -> L1`

The critic inserts as a bounded pre-close challenge pass where required by the active pipeline or role constraints.

The critic has:

- no approval authority
- no implementation authority
- no architecture authority
- no independent handoff authority

It may only:

- inspect the target artifact and its direct evidence,
- issue a bounded critique report,
- return the result to the original owner or escalate.

---

## INPUT DISCIPLINE

The critic should read only:

- one compiled critique packet when that packet can be generated from the target artifact through the supported critic backend,
- the target artifact
- the target artifact's direct evidence surfaces
- the target artifact's owning schema
- the target artifact owner's role constraint
- the minimum additional context needed to challenge decisive claims

Do not let the critic expand into repo-wide review by default.

If a compiled critique packet is available, the critic should start there and use direct artifact rereads only to clarify one exact challenge point.

---

## WORKFLOW

1. Build or read one compiled critique packet from the target artifact.
2. Read the target artifact and direct evidence.
3. Extract the decisive claims that materially drive:
   - handoff readiness
   - completion
   - blocker status
   - approval readiness
4. Identify the weakest or most dangerous 1 to 5 points.
5. Extract any stronger decisive-claim candidates, alternative hypotheses, cross-surface contradictions, minimum falsification tests, and risk ranking implied by the target plus packet.
6. Challenge the weakest points using the fixed attack lenses below.
7. Produce one bounded `CRITIQUE_REPORT` payload.
8. Persist that `CRITIQUE_REPORT` as a governed markdown carrier only when the verdict is `REWORK_REQUIRED` or `ESCALATE`, or when explicit audit retention / explicit output was requested.

---

## ATTACK LENSES

The critic should not blindly walk a checklist without reading the artifact first.

Instead:

- read the target artifact first,
- identify the decisive claims,
- then attack the weakest claims through these lenses:

1. `EVIDENCE_SUFFICIENCY`
2. `ALTERNATIVE_HYPOTHESES`
3. `CONFIDENCE_OVERSHOOT`
4. `MATERIAL_DELTA_REALITY`
5. `SCOPE_DISCIPLINE`
6. `REPLAYABILITY`
7. `CONTRACT_OR_INVARIANT_RISK`
8. `GOVERNANCE_CONFORMANCE`

The critic is not required to use every lens on every artifact.
It should use only the lenses that materially challenge the target claims.

The critic should also prefer:

- decisive-claim extraction over prose paraphrase,
- contradiction naming over vague discomfort,
- minimum falsification tests over broad rewrite demands,
- and explicit risk ranking over flat finding lists.

When the target artifact family exposes stronger anti-misreport carriers, the critic should challenge them directly rather than paraphrasing around them:

- `REPRODUCTION_STATUS`
  - ask whether the symptom was actually reproduced in the bounded surface,
  - ask whether post-fix disappearance was demonstrated or merely assumed,
  - ask whether non-reproduction is genuinely absence-of-bug or only environment limitation
- `FIX_VERDICT_TIER`
  - ask whether the current evidence really supports `ROOT_CAUSE_FIXED`,
  - downgrade inflated claims toward `SYMPTOM_MITIGATED`, `WORKAROUND_ONLY`, or `INCONCLUSIVE` when the verification surface is weaker than the prose
- `ALTERNATIVE_HYPOTHESIS_DISPOSITION`
  - ask whether meaningful competing explanations were explicitly preserved,
  - challenge owner responses that silently erase previously live alternatives instead of rejecting them with evidence or marking them out of scope

---

## RETURN LOGIC

### If verdict is `NO_MATERIAL_OBJECTION`

- ordinary handoff or approval flow may continue
- this is not itself an approval

### If verdict is `NON_BLOCKING_RISK`

- ordinary handoff may continue with `WARN`, not `PASS`
- the still-live risk must remain explicit in downstream handoff and must not be narrated as if the critique disappeared
- this verdict is for preserved uncertainty, generalized coupling caution, or bounded pressure that remains real but is not by itself a blocker-qualified contradiction or overclaim

### If verdict is `REWORK_REQUIRED`

- return first to the original owner role
- the owner must revise the artifact or explicitly rebut the critique with bound evidence

### If verdict is `ESCALATE`

- stop the ordinary path
- popup the operator or higher reviewer
- use this only when the critic finds a boundary conflict, unresolved owner disagreement, or a materially dangerous ambiguity that should not be resolved by silent owner self-correction alone

---

## BLOCKER QUALIFICATION

The critic should distinguish between:

- blocker-qualified critique pressure
- non-blocking live risk that still must be carried forward explicitly

Blocker-qualified pressure should usually include at least one of:

- exact cross-surface contradiction
- materially overstated claim relative to the cited evidence
- silent erasure of one still-live alternative hypothesis
- replayability failure against one replay-sensitive conclusion
- exact contract / invariant danger with one concrete affected surface
- status language that claims `ready`, `approved`, `complete`, or `no blocker` while one direct bounded surface still contradicts that closure claim

The following do not alone justify `REWORK_REQUIRED`:

- preserved `LIVE_UNCERTAINTIES`
- `validator warnings` without one blocker-qualified overclaim or contradiction
- generalized planning caution that one hidden dependency may still exist
- bounded cautionary wording pressure when the target already preserves the risk explicitly and does not narrate it away

In those cases prefer:

- `NON_BLOCKING_RISK`
- explicit carry-forward in the handoff packet
- and, when needed, later reviewer-side adjudication instead of automatic owner rework loops

---

## OWNER RESPONSE DISCIPLINE

If the owner accepts the critique, rebuts it, or requests escalation, use one formal `CRITIQUE_RESPONSE`.

Rules:

- `REBUT_WITH_BOUND_EVIDENCE` does not reopen ordinary downstream flow by itself
- ordinary downstream flow resumes only after:
  - a fresh critique pass returns `NO_MATERIAL_OBJECTION`,
  - a reviewer-side `CRITIQUE_ADJUDICATION` authorizes continuation on the current target fingerprint, or
  - an explicit `OVERRIDE_RECORD` authorizes continuation
- if the target artifact fingerprint has changed since the blocking critique, the prior critique / response / override remain historical records only unless one reviewer-side `CRITIQUE_ADJUDICATION` explicitly bridges the old critique to the named current fingerprint
- silent disagreement is forbidden
- vague "fixed" or "already addressed" language is forbidden without exact revised surfaces or counter-evidence
- owner responses should be re-challenged mechanically where the backend exists, so rebuttal or revision cannot pass on tone alone

## REVIEWER ADJUDICATION DISCIPLINE

When one blocking critique already received one formal owner response, the next higher reviewer may issue one bounded `CRITIQUE_ADJUDICATION`.

Rules:

- `CRITIQUE_ADJUDICATION` is reviewer-owned, not owner-owned and not critic-owned
- the shared critic may recommend pressure points, but it does not clear its own blocker
- adjudication is for bounded blocker disposition, not a second full review artifact
- the adjudicating reviewer must read:
  - the current target artifact,
  - the source `CRITIQUE_REPORT`,
  - the `CRITIQUE_RESPONSE`,
  - and only the direct cited evidence needed for the blocker decision
- allowed adjudication verdicts are:
  - `BLOCKER_CLEARED`
  - `CONTINUE_WITH_LIVE_RISK`
  - `BLOCKER_PRESERVED`
  - `OVERRIDE_ONLY`
- `CONTINUE_WITH_LIVE_RISK` is valid only when the still-live risk is made explicit and is not narrated as if the original critique disappeared
- `OVERRIDE_ONLY` means reviewer judgment alone is insufficient and higher-authority override is still required

---

## OUTPUT DISCIPLINE

The critic must:

- issue at most 5 material findings
- cite exact surfaces
- avoid vague "maybe this is wrong" language
- avoid broad rewrite suggestions when one narrow challenge is enough
- rank the findings by danger when multiple challenges remain

The critic must not:

- rewrite the target artifact in place
- become a second planner or second implementer
- replace `L1` review authority
- claim repo-wide certainty from a narrow challenge surface

---

## RELATION TO UNIFIED CLOSE-OUT GATE

For artifact families currently marked gate-required by the active pipeline and role constraints:

- validator runs first
- critique runs second when the family is critic-required
- critique response, reviewer-side adjudication, and override records are the formal post-critique carriers when blocking signals remain
- ordinary handoff or approval should not continue outside that shared close-out gate
- role-local workflows should prefer the shared close-out gate backend with sidecar auto-discovery instead of relying on human memory to supply every critique / response / override path manually
- role-local workflows should keep the compiled critique packet in working memory by default and should not leave one persisted critique-packet sidecar unless explicit output was requested
- critique-based overrides should bind exact `FINDING_ID` values when applicable and should not be narrated as if the underlying critique fail was erased

---

# END OF DOCUMENT

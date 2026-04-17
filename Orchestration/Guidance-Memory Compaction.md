# MEMORY_COMPACTION_GUIDE v1.7

## PURPOSE

Define the canonical guidance for structural compacting / compressing role-local operational memory files:

- `L1_WORKING_MEMORY.memory.md`
- `L2_WORKING_MEMORY.memory.md`
- `L3_WORKING_MEMORY.memory.md`
- future role-local `*.memory.md` files that follow the same orchestration model

This guidance governs how old memory content is compacted after explicit operator authorization.

This guidance does NOT replace:

- ordinary pre-task / post-task memory sync rules,
- role-local memory ownership rules,
- role-specific memory content conventions,
- authoritative project governance artifacts.

---

# SCOPE

This document applies to:

- any operator-authorized structural memory compaction task,
- any current or future role that owns a role-local `*.memory.md`,
- the project-local `SQLite` archive used to store compacted memory detail,
- any tooling that rewrites a memory file after authorized compaction.

This document requires `SQLite` as the canonical storage engine for archived compacted detail.

Other database backends are not part of the approved memory-compaction model.

---

# ACTIVATION RULE

Memory compaction is never part of ordinary role initialization or ordinary task-level sync.

It may run only when:

1. the operator explicitly authorizes a structural memory compaction / compression task, or
2. a higher-level governance workflow explicitly approves that maintenance operation.

Canonical automatic-trigger interpretation:

- the default approved automatic trigger is the `L1` post-close-out maintenance hook,
- that hook may run only after formal terminal cycle close-out,
- that hook does not convert compaction into ordinary role sync,
- that hook should run compaction checks for every approved role-local memory file already present in the same project-local `Governance/` root,
- that hook should run through one convergence-checked post-governance maintenance path rather than stopping after one blind single pass,
- that path must include one residual governance-surface review so operator-obvious historical governance markdown is not left behind merely because the narrower automatic-scan classifier missed it,
- any such existing role-local memory file may be compacted under that hook without separate per-role authorization,
- missing role-local memory files do not need to be created only for maintenance.

Without that authorization:

- old entries must remain append-preserved,
- memory files must not be rewritten into shorter form,
- no automated retention cleanup may silently run.

---

# POST-CLOSE-OUT MAINTENANCE POSITION

When a governance workflow wants automatic rather than manually requested compaction, the canonical trigger point is:

- `L1` post-close-out maintenance,
- after final review / final summary output,
- after manifest refresh when required,
- after final ordinary `L1` memory sync.
- then one convergence-checked maintenance path over the same `Governance/` root:
  - governance-history maintenance first,
  - compaction checks over every existing approved role-local memory file in stable role order,
  - one residual governance-surface review over dated / versioned / historical markdown that still remains on surface after those maintenance legs,
  - explicit archival of those residual governance-surface candidates when needed,
  - one final governance-history convergence check before the hook is considered complete.

If that final convergence check still reports automatic-scan historical-governance candidates on surface under the active retention policy, or if the residual governance-surface review still finds dated / versioned / historical governance markdown that remains unarchived, the maintenance result is incomplete and follow-up is required.

This keeps structural compaction outside ordinary append-only role sync while still allowing safe automatic maintenance after a closed governance cycle, with trigger ownership anchored at `L1` close-out and maintenance coverage spanning all existing role-local memory files.

---

# CORE MODEL

The canonical memory compaction model is:

**new + concise old + archive link**

This means:

1. the newest active memory blocks remain in full-fidelity form inside the `*.memory.md` file,
2. older memory blocks are compacted into concise historical digest form inside the same file,
3. the removed fine-grained details are archived externally,
4. the file must still contain enough concise old state to remain human-usable without immediately querying the archive.

The memory file remains the primary human-readable working surface.

Human-world interpretation rule:

- compaction is not a mechanical exercise in preserving one full block for every tiny route or lineage marker,
- compaction should converge toward a memory shape that still makes sense to a real human operator reading the file directly,
- retain structure according to operational meaning first, and according to fine-grained machine lineage only second.

It must not degrade into:

- a near-empty stub,
- an archive pointer with no meaningful carried-forward history,
- a pure database projection that is unreadable without external retrieval.

---

# COMPACTION UNIT

Memory compaction must not operate as one whole-file summary pass.

The canonical compaction unit is:

- **block family**
- optionally refined by **lineage**

Definitions:

- `block family` = the semantic class of a memory block
- `lineage` = the recurring sub-thread inside that family, if the family naturally repeats by topic / workstream / phase

Examples:

| Example heading | Generic block family | Possible lineage |
|---|---|---|
| `## Context` | `context_anchor` | `root` |
| `## Active Context` | `context_anchor` | `root` |
| `## Metadata` | `context_anchor` | `root` |
| `## Intended Next ...` | `active_intent` | task / phase / scope specific |
| `## Current Focus` | `active_intent` | task / phase / scope specific |
| `## Latest ... Task Result ...` | `rolling_result` | topic / scope / workstream specific |
| `## Latest ... Review Result ...` | `rolling_review` | topic / scope / workstream specific |
| `## Lessons Learned` | `retained_legacy_state` | `root` |
| `## Carried Forward` | `retained_legacy_state` | topic / scope specific |
| `## Handoff` | `handoff_state` | `root` or scope specific |

Interpretation rule:

- exact heading text may differ by role,
- family classification is based on semantic function, not literal heading spelling.
- when fine-grained lineage retention would leave too many near-duplicate full blocks in the file, the compactor should collapse retention upward to the coarser family level.

Content-semantic classification rule:

- memory compaction tooling must inspect block content, not only heading prefixes,
- generic headings such as:
  - `## 2026-03-22 - ...`
  - `## Active Packet Execution`
  - `## Packet Close-Out`
  - `## Actual Result`
  - `## Next Intended Action`
  may still be compactible historical content when their bodies show repeated past packet execution, close-out, recheck, or dated history,
- date-led headings are not automatically protected anchors merely because the heading itself is generic,
- if the body clearly records older packet history, past close-out evidence, or dated prior-cycle state, classify by operational meaning and compact it when legal.

Canonical preference rule:

- prefer fewer, more meaningful retained full blocks,
- prefer concise grouped history over many tiny retained route-specific blocks,
- preserve human navigation and carry-forward clarity rather than mechanical route granularity.

---

# RETENTION MODEL

During authorized compaction, retain inside the file:

1. all current anchor blocks in full fidelity,
2. the newest active block for each active lineage in full fidelity,
3. concise historical digest blocks for older content,
4. an explicit archive index block.

Default retention principle:

- newer blocks stay detailed,
- older blocks become concise,
- removed detail moves to archive.
- if a file still remains bloated because too many small route- or phase-specific full blocks survive, retention must be tightened until the in-file result is meaningfully smaller and easier for a human to scan.

Compaction must preserve operator usefulness.

If removing an old full block would make the remaining file ambiguous, that block must either:

- remain in full, or
- be replaced by a sufficiently explicit concise digest entry.

---

# CONCISE-HISTORY REQUIREMENT

Compacted old memory must not be replaced by a one-line placeholder.

For each compacted block family or family+lineage group, the in-file concise digest must preserve:

1. what the block group was about,
2. the key decision or outcome,
3. the key unresolved issue or carry-forward implication, if any,
4. the covered time / version / scope span,
5. the archive pointer needed to retrieve full detail.

Minimum rule:

- concise history must preserve operational meaning,
- not merely the fact that history existed.
- concise history should usually summarize by meaningful section family before it summarizes by tiny lineage markers.

Bad example:

- `Older entries archived.`

Acceptable shape:

- `2026-03-14 to 2026-03-19: candidate-readability governance advanced from Phase 2 to approved v2.10; main carry-forward issue later shifted from width baseline to semantic-card intent mismatch. Archive ref: ...`

---

# ARCHIVE POINTER REQUIREMENT

Every compacted memory file must contain an explicit archive-index block.

This block must give enough information to retrieve archived detail without guessing.

Minimum pointer fields:

1. archive store identifier (`SQLite`),
2. archive location (`db_file`),
3. role,
4. block family,
5. lineage key when applicable,
6. archival batch / group identifier or equivalent retrieval handle.

It is recommended to also include:

- `source_basename`
- `content_sha256`
- archive row identifier

The pointer does not need to be a clickable file link.

A structured retrieval pointer is sufficient.

---

# FILE SHAPE AFTER COMPACTION

After compaction, a healthy `*.memory.md` should usually contain these layers in order:

1. stable anchor blocks
2. newest active full-fidelity blocks
3. concise historical digest blocks
4. archive index block

Recommended conceptual order:

```md
## Context / Active Context / Metadata
...

## Intended Next ...
...

## Latest ... Result ...
...

## Concise Historical Digest
### rolling_result / <lineage>
- covered span:
- key outcomes:
- carry-forward:
- archive_ref:

### rolling_review / <lineage>
- covered span:
- key outcomes:
- carry-forward:
- archive_ref:

## Archived Legacy Memory Index
- archive_store:
- db_file:
- role:
- family:
- lineage:
- batch_id:
```

Exact heading wording may vary by role.

The structural intent above must remain stable.

---

# HUMAN-USABILITY PRIORITY

When mechanical lineage preservation and human readability conflict, human readability wins.

That means:

1. do not keep many near-duplicate full blocks merely because their route labels differ,
2. prefer one retained current full block plus one concise grouped digest for older related material,
3. reduce size and line count enough that the compacted file becomes materially easier for a human to review,
4. treat the external archive as the place where full fine-grained detail is preserved.

Archive fidelity protects detail.

In-file retention should protect:

- current orientation,
- current next action,
- current latest state,
- concise but meaningful historical carry-forward.

---

# PROHIBITED PATTERNS

The following are not allowed:

1. whole-file one-paragraph summarization that destroys block semantics,
2. keeping only the newest blocks and deleting all concise old context,
3. leaving only an archive pointer with no meaningful concise history,
4. compacting another role's memory without explicit operator authorization,
5. rewriting authoritative governance decisions into memory-only form,
6. silently running compaction during ordinary pre-task or post-task sync,
7. treating file size alone as permission to compact without explicit authorization,
8. classifying blocks only by filename instead of block semantics,
9. treating generic headings as non-compactible by default when the body clearly contains repetitive historical packet/date/result content.

---

# MINIMAL COMPACTION PROCEDURE

When an authorized compaction task runs, use this order:

1. Identify semantic memory blocks from the current `*.memory.md`.
2. Classify each block into a generic block family.
3. Identify active lineages whose newest blocks must remain full-fidelity.
4. Preserve anchor blocks and active newest blocks in full form.
5. Group older blocks by family and, when useful, lineage.
6. Generate concise historical digest entries for those grouped older blocks.
7. Archive removed full details to the approved project-local `SQLite` file.
8. Insert or refresh the archive-index block.
9. Validate that the resulting file is still human-readable and operationally useful.

Classifier-gap rule:

- if a file exceeds the compaction threshold but the tool reports no archivable blocks, do not assume the file is truly non-compactible,
- if human inspection shows repeated dated history, packet execution history, close-out history, or repeated operational results, treat that as a classification gap in the tool,
- in that case, update the classification logic or route for tool maintenance before accepting a `no-op` result as final.

---

# VALIDATION CHECKS

A compaction result is acceptable only if all checks pass:

1. the file still clearly states the current context,
2. the file still clearly states the current intended next action,
3. the newest active result blocks remain readable in full,
4. old history is still understandable in concise form,
5. archive lookup can be performed without guesswork,
6. no role ownership boundary was violated,
7. no authoritative governance artifact was silently collapsed into memory-only state.

If any check fails, the compaction result is invalid.

---

# RELATION TO APPEND DISCIPLINE

Ordinary sync remains append-structured.

This document does not weaken that rule.

Instead, it defines the only acceptable shape of an explicitly authorized exception:

- old memory may be structurally compacted,
- but only through a deliberate maintenance task,
- and only if the resulting file still follows the `new + concise old + archive link` model.

---

# REFERENCE TRACEABILITY

| Source document | Resolution path | Relevance |
|---|---|---|
| `Constraint-System.md` | `Version-Manifest.md` -> `SYSTEM_CONSTRAINT` | Defines that structural compression of old memory entries is a separate operator-authorized maintenance task, not normal sync |
| `Guidance-Document Governance.md` | `Version-Manifest.md` -> `DOCUMENT_GOVERNANCE_GUIDE` | Defines stable canonical guidance-document naming/versioning rules and role-local memory document class |

---

# END OF DOCUMENT

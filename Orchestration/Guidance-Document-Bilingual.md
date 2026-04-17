# BILINGUAL_EXAM_REFERENCE_AUTHORING_GUIDE v1.0

## PURPOSE

- Define how to author a bilingual exam-reference document that can be used directly during an open-book exam.
- The target document is not a narrative essay, not a memorisation script, and not an index page that only points to other materials.
- A reader should be able to retrieve the needed answer from the note itself without jumping across multiple files.

## SCOPE

- Applies to collated bilingual notes, worked-question sections, and similar exam-facing reference documents.
- Especially useful when transcripts, slides, notebooks, and mock questions must be merged into one usable reference.
- May include templates, but must also explain the authoring logic rather than providing only output shells.

## CONSUMPTION MODEL

- This guidance defines output rules, not one mandatory execution workflow.
- It may be used directly by an operator or cited by one or more skills.
- If a dedicated skill exists later, that skill should reference this guidance rather than the guidance depending on one mandatory skill.

## MANDATORY CONVENTIONS

- The base language is English.
- All metadata must remain in English, including filenames, control fields, section labels, and structural markers.
- The main body must be organised by section.
- Within each section, English must come first and the paired translation must come second.
- When precision matters, keep the original English technical term rather than replacing it with an ambiguous translation-only label.
- Use consistent Western punctuation throughout the document.

## CONTENT MODEL

- The document must be self-contained enough for direct retrieval during an open-book exam.
- Prefer bullets, compact contrasts, explicit definitions, and exam-usable phrasing over long prose blocks.
- Do not rely on placeholders such as "details omitted", "see transcript", or "refer to the slides".
- When the document already has a reviewed structure, corrections and expansions should be additive whenever possible.
- Optimise for usable correctness, not decorative completeness.

## ANTI-REDUNDANCY ENFORCEMENT

- Keep one canonical section for each concept.
- Mention a concept elsewhere only briefly unless the new location adds a distinct exam-usable fact.
- A new bullet is valid only when it adds at least one new fact, distinction, condition, limitation, or example that is not already recoverable nearby.
- Before adding a bullet, ask whether the document would become materially worse for direct exam answering without it. If not, do not add it.
- Within the same local block or neighbouring lines, do not add quick-summary bullets that merely restate an existing definition, criterion, or implication.
- When a concept already has `definition + criterion + implication`, do not add a second higher-level summary of the same content.
- Prefer concept-name headings over question-angle headings when the content is broad enough to support `what`, `why`, `how`, and `limitation` in one place.
- Default micro-patch budget is at most two ordinary bullets per local edit unless source materials prove a larger gap.

## REDUNDANCY-CHECK WORKFLOW

1. State the exact gap before editing.
2. State the one target location that should own the new content.
3. If the proposed bullet cannot be justified by a clearly new exam-usable fact, stop and do not add it.
4. After writing, reread the local section immediately and check whether the new bullet only paraphrases nearby lines.
5. If the new bullet is only a restatement, remove it instead of keeping a "clearer" duplicate.

## WORKED QUESTION STANDARD

For any worked-question block, preserve this order exactly:

1. Original English question
2. English standard answer
3. English analysis
4. Translated question
5. Translated standard answer
6. Translated analysis

Rules:

- Keep the English question faithful to the source wording whenever that wording is recoverable.
- If the source transcript is noisy, stabilise the intended meaning first, then write a clean recoverable English question without inventing new scope.
- The translated side must be a full mirror of the English side rather than a shortened reminder.

## AUTHORING WORKFLOW

- Work incrementally and persist early.
- Default persistence unit is one logical block at a time.
- For worked questions, use one question per write unless there is a clear reason to batch.
- After each write, reread the modified tail or target section immediately to confirm that the content is on disk.
- Do not trust an unverified in-memory draft when interruptions are possible.
- If a reviewed note already exists, extend it in place rather than rebuilding the whole structure unless a full rewrite is explicitly requested.
- When the authoring path involves tool-driven persistence, follow the active orchestration template for tool preflight and atomic writes rather than assuming the write succeeded.

## SECTION TEMPLATES

Use this template for ordinary knowledge sections:

```md
## Section Title

### English
- Point 1
- Point 2

### Translation
- Point 1
- Point 2
```

Use this template for worked questions:

```md
#### Question N

**English Question**
- Original English question

**Standard Answer**
- English answer point 1
- English answer point 2

**Analysis**
- English analysis point 1
- English analysis point 2

**Translated Question**
- Translated question text

**Translated Standard Answer**
- Translated answer point 1
- Translated answer point 2

**Translated Analysis**
- Translated analysis point 1
- Translated analysis point 2
```

## QUALITY GATES

- Confirm that the English side is complete before translating.
- Confirm that the translated side mirrors the English side in substance, not merely in topic label.
- Confirm that punctuation remains consistent throughout the document.
- Confirm that section order remains stable: English first, translation second.
- Confirm that the document can be used directly for the intended exam task without external jumping.

## REFERENCE TRACEABILITY

- Active version resolved through `Orchestration/Version-Manifest.md`.
- Related reusable persistence template:
  - `Orchestration/Template-Tool Preflight and Atomic Persistence.md`
- Operator-reviewed reference implementations may be tracked separately in the relevant course or project lineage.

---

# END OF DOCUMENT

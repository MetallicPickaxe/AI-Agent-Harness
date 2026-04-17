# Layered AI Agent Collaboration Architecture (Token-Efficiency Oriented)

This document defines a layered multi-agent collaboration strategy for AI writing and long-horizon maintenance work.

The core objective is:

- maximise overall output quality and stability
- under limited token budgets
- while different model tiers with different costs and capabilities coexist

---

## 1. Layer Names And Role Definitions

> Lower layer numbers mean higher intelligence and higher decision authority.

### L1: Highest-Intelligence Layer (Decision Core)

- Typical model class:
  - flagship frontier models such as top cloud reasoning models
- Characteristics:
  - strongest abstraction and reasoning
  - widest usable context
  - highest token cost
- Engineering role:
  - architecture decision-maker
  - direction setter
  - high-level semantic control unit

---

### L2: Mid-Intelligence Layer (Analysis And Coordination)

- Characteristics:
  - can interpret operator intent accurately
  - has moderate strategy and logic ability
  - balances cost and capability
- Engineering role:
  - problem analyser
  - coordinator
  - pre-decision structuring layer

---

### L3: Lower-Intelligence High-Quota Layer (Execution And Processing)

- Characteristics:
  - shorter context
  - limited reasoning
  - cheaper and suitable for frequent use
- Engineering role:
  - data processor
  - junior executor
  - structured transformation layer

---

## 2. Global Core Principle

### Principle 1: Semantics, tokens, and decision authority flow only upward

```text
L3 -> L2 -> L1
```

- no reverse flow
- no layer skipping
- no raw context directly into L1

L1 must be treated as a control unit, not as a data-processing unit.

---

## 3. Legal Behavior Boundaries By Layer

### L3 Handles Volume

Allowed:

- split paragraphs
- reorder structure
- extract summaries and key points
- rewrite while preserving meaning
- convert natural language into structured text

Forbidden:

- derive conclusions
- make value judgments
- introduce new viewpoints
- claim full understanding of the overall direction

Typical outputs:

- bullet summaries
- issue lists
- duplicate markers
- citation-alignment results

Definition:

- convert "long, messy, and numerous" into "short, clear, and aligned"

---

### L2 Handles Disorder

Allowed:

- detect logical conflicts
- analyse functional misalignment across sections
- provide bounded options without making the final call
- explain why the problem exists

Forbidden:

- final adjudication
- heavy stylistic authorship
- making value choices on behalf of the operator or L1

Inputs:

- structured outputs from L3
- short operator goals and constraints

Required outputs:

- decision-ready issue sets
- bounded option comparisons
- explicit escalation points that require L1 intervention

Definition:

- convert "something feels off" into "a decision-ready problem"

---

### L1 Handles Choice

Allowed:

- architecture tradeoffs
- main-theme and direction anchoring
- high-level restructuring guidance
- rejecting bad directions

Forbidden:

- data cleaning
- reading long uncompressed raw context
- handling uncompressed source material directly

Input limits:

- at most one-page summary from L2
- at most three decision questions

Recommended question format:

- yes / no plus reasons
- A / B / C choice plus decision basis

Definition:

- L1 creates value by choosing direction, not by producing long prose

---

## 4. Standard Workflow For AI Writing And Maintenance

1. Daily writing, material supplementation, and drafting
   - use `L3`
   - outputs:
     - structured text
     - paragraph pools
     - key-point sets

2. Section-level or theme-level consolidation
   - use `L2`
   - outputs:
     - mainline drift judgments
     - information-density and redundancy analysis
     - restructure recommendations when needed

3. Critical decision points such as final framing, merge, or rejection
   - use `L1`
   - inputs must be strictly compressed
   - outputs should serve decision-making only

---

## 5. Summary Engineering Rule

> L3 solves volume, L2 solves disorder, L1 solves choice.  
> L1 should never consume raw uncompressed context directly.

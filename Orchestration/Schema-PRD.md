# PRD_SCHEMA v1.1
(For AI_AGENTIC_CODING_FULL_PIPELINE; active version via `Version-Manifest.md`)

---

## PURPOSE

Define a structured, boundary-aware Product Requirement Document (PRD)
that supports:

- Intent alignment
- Architecture compatibility checking
- Controlled evolution
- Task-level breakdown
- Token-efficient review

This document defines **WHAT must exist**, not **HOW to implement**.

---

# PRD - <Feature Name>

---

## 1. Background

Describe:

- Why this change is needed
- Triggering context
- Relation to INTENT.md

Constraints:
- No implementation details
- No architectural suggestions
- No module naming

---

## 2. Objective (Observable Outcome)

Clearly define:

- What must exist after this change
- Observable or testable behavior

Example format:

- User can <action>
- System supports <capability>
- Output must satisfy <condition>

No class names, no internal structure.

---

## 3. Scope Definition

### 3.1 In Scope

Explicitly list:

- Functional behaviors included
- System areas affected (high-level only)

Example:
- Export functionality
- Additional validation rule
- New API endpoint (conceptual only)

---

### 3.2 Out of Scope

Explicitly list:

- Features not included
- Related systems not to be modified
- Performance optimizations (if not core requirement)

This section is mandatory.

---

## 4. Behavior Specification

Define expected behavior in structured form:

### 4.1 Input -> Output

- Given:
- When:
- Then:

---

### 4.2 State Transition (If Applicable)

- Initial state:
- Trigger:
- Resulting state:

---

### 4.3 Error Handling (If Applicable)

- Invalid input behavior:
- Failure mode:
- Expected response:

No implementation logic allowed.

---

## 5. Preliminary Contract Assessment

Author's estimation only (final decision in Compatibility phase):

- NO_CONTRACT_CHANGE
- POSSIBLE_EXTENSION
- POSSIBLE_MODIFICATION

No justification needed here.

---

## 6. Risk Assessment

Self-classification:

- LOW (isolated change)
- MEDIUM (multi-module involvement)
- HIGH (possible invariant impact)

If HIGH:
Flag for detailed compatibility check.

---

## 7. Constraints & Assumptions

List assumptions:

- Existing behavior that must remain
- Known invariants to preserve
- External dependencies

Must not redefine ARCH_STATE.

---

## 8. Open Questions

List unresolved issues requiring clarification before:

- Compatibility Check
- Task Breakdown

If non-empty:
Do not proceed to Task phase.

---

# STRICT PROHIBITIONS

PRD must NOT include:

- Module names
- Class names
- Method signatures
- Refactoring suggestions
- Architectural redesign ideas
- Implementation steps
- Test design details

If any appear:
PRD must be revised.

---

# LENGTH GUIDELINE

- Recommended: 800-1500 tokens
- Maximum: 2 pages
- Must be compressible to 1-page summary for L1 review

If exceeding:
Split into multiple PRDs.

---

# ROLE ALIGNMENT

Chat Agent:
- Drafts PRD
- Clarifies ambiguity
- Ensures scope boundaries

L1:
- Performs Compatibility Check

L2:
- Uses PRD for task expansion (after Change Brief)

L3:
- Must NOT directly interpret PRD without task definition

---

# END OF DOCUMENT

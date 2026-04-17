# VERSION_MANIFEST v2.4

## PURPOSE

Single-source version baseline for all Pipeline governance documents.

All agents (L1/L2/L3) must reference this manifest to confirm active document versions before execution.

---

# GOVERNANCE CORE

| Document ID | File | Version |
|---|---|---|
| PIPELINE | `0. Pipeline-AI Agentic Coding.md` | v2.70 |
| SYSTEM_CONSTRAINT | `Constraint-System.md` | v1.64 |
| L1_GOVERNANCE_CONSTRAINT | `Constraint-L1.md` | v1.52 |
| L2_PLANNING_CONSTRAINT | `Constraint-L2.md` | v1.49 |
| L3_EXECUTION_CONSTRAINT | `Constraint-L3.md` | v1.56 |
| ARCH_STATE_VERSIONING_RULES | `Rule-Versioning-Architecture State.md` | v2.0 |

---

# SCHEMAS

| Document ID | File | Version |
|---|---|---|
| CHANGE_BRIEF_SCHEMA | `Schema-Change Brief.md` | v1.3 |
| ATOMIC_WORK_SCOPE_SCHEMA | `Schema-Atomic Work Scope.md` | v1.6 |
| ATOMIC_WORK_SUMMARY_SCHEMA | `Schema-Atomic Work Summary.md` | v1.5 |
| COMPATIBILITY_CHECK_SCHEMA | `Schema-Compatibility Check.md` | v1.0 |
| CRITIQUE_ADJUDICATION_SCHEMA | `Schema-Critique Adjudication.md` | v1.0 |
| CRITIQUE_REPORT_SCHEMA | `Schema-Critique Report.md` | v1.4 |
| CRITIQUE_RESPONSE_SCHEMA | `Schema-Critique Response.md` | v1.4 |
| DIAGNOSTIC_REPORT_SCHEMA | `Schema-Diagnostic Report.md` | v1.4 |
| DIFF_INTERPRETATION_SCHEMA | `Schema-Diff Interpretation.md` | v1.5 |
| EVIDENCE_BINDING_BLOCK_SCHEMA | `Schema-Evidence Binding Block.md` | v1.1 |
| EVIDENCE_OBJECT_MODEL_SCHEMA | `Schema-Evidence Object Model.md` | v1.0 |
| EVIDENCE_RECORD_SCHEMA | `Schema-Evidence Record.md` | v1.2 |
| ENVIRONMENT_SCHEMA | `Schema-Environment.md` | v2.1 |
| GOVERNANCE_MANIFEST_SCHEMA | `Schema-Governance Manifest.md` | v1.2 |
| HANDOFF_PACKET_SCHEMA | `Schema-Handoff Packet.md` | v1.5 |
| INITIAL_RECON_REQUEST_SCHEMA | `Schema-Initial Recon Request.md` | v1.1 |
| L1_INTEGRATION_REVIEW_SCHEMA | `Schema-L1 Integration Review.md` | v1.7 |
| L1_REWORK_BRIEF_SCHEMA | `Schema-L1 Rework Brief.md` | v1.8 |
| L3_EXECUTION_SUMMARY_SCHEMA | `Schema-L3 Execution Summary.md` | v1.4 |
| OVERRIDE_RECORD_SCHEMA | `Schema-Override Record.md` | v1.1 |
| PRD_SCHEMA | `Schema-PRD.md` | v1.1 |
| RECON_SCOPE_SCHEMA | `Schema-Recon Scope.md` | v1.8 |
| REPLAYABLE_VERIFICATION_PACK_SCHEMA | `Schema-Replayable Verification Pack.md` | v1.0 |
| TASK_DEFINITION_SCHEMA | `Schema-Task Definition.md` | v1.14 |
| TASK_SPLIT_STRATEGY_SCHEMA | `Schema-Task Split Strategy.md` | v1.2 |
| TASK_TREE_SCHEMA | `Schema-Task Tree.md` | v1.10 |
| TEST_EVIDENCE_REPORT_SCHEMA | `Schema-Test Evidence Report.md` | v1.4 |
| WORKING_MEMORY_ENTRY_SCHEMA | `Schema-Working Memory Entry.md` | v1.3 |

---

# SPECS

| Document ID | File | Version |
|---|---|---|
| ARCHITECTURE_ABSTRACTION_SPEC | `Spec-Architecture Abstraction.md` | v1.1 |
| SYSTEM_RECON_SPEC | `Spec-System Recon.md` | v1.6 |

---

# GUIDANCE

| Document ID | File | Version |
|---|---|---|
| DOCUMENT_GOVERNANCE_GUIDE | `Guidance-Document Governance.md` | v2.2 |
| BILINGUAL_EXAM_REFERENCE_AUTHORING_GUIDE | `Guidance-Document-Bilingual.md` | v1.0 |
| MEMORY_COMPACTION_GUIDE | `Guidance-Memory Compaction.md` | v1.7 |
| MINIMAL_UNIT_TEST_GUIDELINES | `Guidance-Unit Test.md` | v1.10 |
| L3_LOG_EXTRACTION_PROTOCOL | `Guidance-L3 Log Extraction.md` | v1.0 |
| DEBUG_DISCIPLINE | `Guidance-Debug Discipline.md` | v1.3 |
| ANTI_PERFORMATIVE_EVIDENCE_DISCIPLINE | `Guidance-Anti-Performative Evidence.md` | v1.5 |
| ANTI_PERFORMATIVE_FAILURE_PATTERN_LIBRARY | `Guidance-Anti-Performative Failure Patterns.md` | v1.1 |
| ORCHESTRATION_CRITIQUE_DISCIPLINE | `Guidance-Orchestration Critique.md` | v1.8 |

---

# TEMPLATES

| Document ID | File | Version |
|---|---|---|
| TOOL_PREFLIGHT_AND_ATOMIC_PERSISTENCE_TEMPLATE | `Template-Tool Preflight and Atomic Persistence.md` | v1.0 |

---

# REFERENCE (UNVERSIONED)

| File | Type |
|---|---|
| `2. Principle.md` | Principle definitions |
| `4. Responsibility.md` | Role responsibility template |
| `Architecture-AI Collaboration.md` | Layered agent collaboration architecture |
| `Sample-Intent.md` | Intent document sample |
| `Sample-Future.md` | Future document sample |

---

# UPDATE RULES

General document-governance rules are centralized in `Guidance-Document Governance.md`; see the `GUIDANCE` table above for the active version.

Manifest-specific rules:

1. When any manifest-tracked governance document version increments, this manifest must be updated in the same commit.
2. Agents must not reference a document version that differs from this manifest without explicit L1 authorization.
3. This manifest is maintained by L1.

---

# END OF DOCUMENT

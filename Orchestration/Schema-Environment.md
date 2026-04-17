# ENVIRONMENT_SCHEMA v2.1

## PURPOSE

Define the authoritative project-local structure for the active `ENVIRONMENT` governance artifact.

This schema governs:

- environment and setup preferences,
- framework and toolchain preferences,
- package-manager and command-surface preferences,
- execution-context assumptions that must be frozen at project-governance level,
- cross-role consumption rules for those preferences.

---

# DOCUMENT CLASS

`ENVIRONMENT` is a fixed-name foundational project governance artifact.

Canonical project-local file:

- `Governance/ENVIRONMENT.md`

It is an L1-or-higher-owned governance artifact.

`GOVERNANCE_MANIFEST.md` should point to this fixed-name file as the active environment baseline.
Normal environment-governance refresh does not create `ENVIRONMENT_R####.md`.

---

# DOCUMENT STRUCTURE

## 1. DOCUMENT_CONTROL

Must include:

- document status
- owner role
- last governance update date
- manifest reference
- related change scope or `NONE`

Allowed owner value:

- `L1_OR_HIGHER`

## 2. APPLICABILITY

State which work automatically activates this document.

## 3. CANONICAL_BASELINE

List durable project-level baseline facts and preferences.

If a subsection has no frozen project-level baseline:

> NONE_FROZEN

## 4. FRAMEWORK_AND_TOOLCHAIN_POLICY

List preferred, allowed, disallowed, or not-yet-frozen choices.

## 5. DEPENDENCY_AND_SETUP_POLICY

List project-level policy for dependency acquisition, staged artifacts, generated files, cache handling, and environment variables.

## 6. EXECUTION_AND_VERIFICATION_CONTEXT

List project-level execution-context assumptions that must be followed when relevant.

## 7. ROLE_CONSUMPTION_RULES

Must define at minimum:

- only L1 or higher may create or authoritatively modify `ENVIRONMENT`,
- L2 and L3 must cite or obey the active `ENVIRONMENT` artifact when relevant,
- if required policy is missing, contradictory, or underfrozen, the role must stop and route back for L1-or-higher refresh.

## 8. CHANGE_CONTROL

Must define when `ENVIRONMENT` must be refreshed.

---

# RULES

1. Deliver the artifact as `Governance/ENVIRONMENT.md`.
2. `ENVIRONMENT` is authoritative only for durable project-level environment/framework/toolchain policy, not for transient per-task details.
3. Any section that is intentionally unfrozen must say `NONE_FROZEN` rather than remaining implicit.
4. L2, L3, and future roles must not invent conflicting environment/framework/toolchain/package-manager preferences when `ENVIRONMENT` is active.
5. If work materially depends on project-level environment/framework policy and the active `ENVIRONMENT` artifact is missing or underfrozen, planning or execution must stop and route back to L1 or higher.
6. If the artifact is revised again, overwrite the same fixed file path and refresh `GOVERNANCE_MANIFEST.md` in the same change.

---

New clarification added in v2.1:

| Section | Source |
|---|---|
| Entire document | Restored `ENVIRONMENT` to a fixed-name foundational project governance artifact resolved through `GOVERNANCE_MANIFEST.md`, because the environment baseline is a project execution bedrock rather than a round-tracked governance output |

---

# END OF DOCUMENT

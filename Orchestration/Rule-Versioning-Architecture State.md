# ARCH_STATE_VERSIONING_RULES v2.0

## PURPOSE

Define how `ARCH_STATE` evolves across architectural changes under the Governance Round Number (`GRN`) model.

General document-governance rules such as naming, dating, governance-round handling, and cross-document synchronization are centralized in `Guidance-Document Governance.md`.

Architecture state must remain traceable.

No silent mutation allowed.

---

# FILE FORMAT

`ARCH_STATE` is a round-tracked project governance artifact.

Pattern:

- `ARCH_STATE_R####.md`

Examples:

- `ARCH_STATE_R0001.md`
- `ARCH_STATE_R0007.md`

`ARCH_STATE` no longer uses document-local semantic versions in filename.

---

# ACTIVE BASELINE RULE

The active architecture baseline is resolved through:

1. `Governance/GOVERNANCE_MANIFEST.md`
2. the active `ARCH_STATE` entry in that manifest

Do not infer the active architecture baseline from directory scanning when the manifest is available.

---

# ARCHITECTURE REFRESH RULES

## 1. No-Refresh Case

If a governance round does not change architecture:

- do not generate a new `ARCH_STATE_R####.md`,
- keep the manifest pointed at the previously active `ARCH_STATE` file.

## 2. Same-Round Revision

If L1 revises `ARCH_STATE` again within the same open round:

- overwrite the same `ARCH_STATE_R####.md` path,
- do not create ad hoc suffixes or semantic mini-versions.

## 3. Cross-Round Refresh

If architecture is refreshed in a later round:

- create the new `ARCH_STATE_R(next).md`,
- preserve the previous-round file,
- update `GOVERNANCE_MANIFEST.md` to point to the new active file.

---

# ARCH_CHANGE_CLASS

Every refreshed `ARCH_STATE` must declare one architecture-change class in content:

- `NO_ARCH_CHANGE`
- `SOFT_ARCH_CHANGE`
- `HARD_ARCH_CHANGE`

Meaning:

- `NO_ARCH_CHANGE`: round exists, but architecture baseline was intentionally not refreshed.
- `SOFT_ARCH_CHANGE`: clarifications, non-breaking structural observations, or soft-pattern refinements.
- `HARD_ARCH_CHANGE`: hard-invariant change, structural boundary change, or dependency-model change.

---

# ADR INTEGRATION

If architecture-affecting work requires ADR:

- the relevant ADR must cite affected rule IDs,
- the refreshed `ARCH_STATE_R####.md` must cite the ADR,
- `GOVERNANCE_MANIFEST.md` must be updated in the same change if the active architecture baseline changes.

---

# REQUIRED TRACEABILITY

When `ARCH_STATE` is refreshed, include:

- `GRN`
- related ADR reference if applicable,
- architecture change class,
- impact summary,
- change log for the refreshed state.

Removed rules must not disappear silently.

Mark them in content as:

> DEPRECATED_IN_ROUND_R####

---

# PROHIBITED ACTIONS

- Directly editing active `ARCH_STATE` content without preserving round traceability
- Inventing semantic file versions such as `ARCH_STATE_R0007_v2.md`
- Removing hard invariants without ADR where ADR is required
- Leaving the manifest pointed at the wrong active `ARCH_STATE`
- Combining unrelated architectural changes without traceability

---

# STATE HIERARCHY

`ARCH_STATE` represents the authoritative architectural contract.

`GLOBAL_RECON` represents structural fact.

If structural fact deviates from `ARCH_STATE`:

- either fix implementation,
- or issue ADR and refresh `ARCH_STATE`,
- or explicitly declare the current round blocked pending architecture governance.

Freshness note:

- `GLOBAL_RECON` freshness remains operator/L1-governed under the current pipeline model.

---

New clarification added in v2.0:

| Section | Source |
|---|---|
| Entire document | Replaced the prior semantic-version `ARCH_STATE` filename model with Governance Round Number (`GRN`) tracking resolved through `GOVERNANCE_MANIFEST.md`, while preserving no-silent-mutation and ADR-backed architecture traceability |

---

# END OF DOCUMENT

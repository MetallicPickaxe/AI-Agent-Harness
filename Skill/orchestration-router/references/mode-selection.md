# Mode Selection

Use this note only to classify entry mode. Do not treat it as a replacement for the canonical orchestration rules.

## Greenfield / From Scratch

Choose this mode when:

- Meaningful implementation for the target component does not exist yet.
- The main inputs are requirement documents, design notes, or architecture proposals.
- There is no authoritative source baseline to reconstruct for the target component.

Typical consequence:

- Do not force a full `GLOBAL_RECON` for the target component.
- Start from requirement alignment and then the relevant L1 artifact flow.

## Brownfield / Existing Code

Choose this mode when:

- The target already has code, configuration, or tests that matter.
- Existing structure is incomplete, uncertain, or requires factual reconstruction.
- A safe change depends on understanding the current implementation state.

Typical consequence:

- Start from current authoritative reconstruction when it already exists.
- If authoritative reconstruction is still missing and the existing project is too large for one safe initialization pass, do not force a whole-project `GLOBAL_RECON` first.
- In that large-brownfield case, first issue one lightweight `INITIAL_RECON_REQUEST` that names the smallest sufficient first recon slice.
- Use `RECON_SCOPE_SCHEMA` only when multiple approved recon units and their execution order are intentionally frozen upstream.
- Expand incrementally only as needed.

## Debug / Bug-Fix Work

When the requested work is bug investigation, bug-fix implementation, or fix verification:

- Debug discipline applies regardless of greenfield/brownfield mode.
- Route to the appropriate role as normal (usually L3 for implementation).
- Additionally load `Guidance-Debug Discipline.md` as a mandatory cross-cutting checklist.
- Debug discipline does not change role selection, phase sequencing, or governance artifact requirements - it adds cognitive quality gates to the executing role.

## Mixed Cases

If the repository exists but the target component is new:

- Treat the repository as brownfield.
- Treat the new component path as greenfield for its local implementation flow.
- Use the stricter mode whenever role boundaries become unclear.

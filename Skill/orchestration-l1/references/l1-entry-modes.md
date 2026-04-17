# L1 Entry Modes

Use this note to adapt L1 inputs to project state. Keep the canonical rule text in the orchestration folder.

## Greenfield

When the target component is from scratch:

- Use the external requirement packet as the primary semantic input.
- Use approved design documents as supporting evidence.
- Establish the first authoritative L1 baseline without inventing fake prior versions.

Typical order:

1. External requirement packet
2. `ARCH_STATE`
3. `COMPATIBILITY_CHECK`
4. `CHANGE_BRIEF`
5. `TASK_SPLIT_STRATEGY`

## Brownfield

When the target already has meaningful code:

- Use authoritative reconstruction and current architecture artifacts as the primary structural input.
- Require rule-based compatibility judgment against the existing state before downstream planning.

Typical order:

1. `INITIAL_RECON_REQUEST` when reconstruction is still missing and startup must first be narrowed
2. One bounded recon output (`L3_RECON_UNIT` or another bounded Phase 0 artifact)
3. `GLOBAL_RECON` when the bounded reconstruction needed for governance is complete
4. `ARCH_STATE`
5. External requirement packet
6. `COMPATIBILITY_CHECK`
7. `CHANGE_BRIEF`
8. `TASK_SPLIT_STRATEGY`

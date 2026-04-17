# AI Agentic Coding

This repository contains a public-facing orchestration and skill framework for governed AI-assisted coding workflows.

## Public Package Boundary

The submitted public project consists of:

- `Orchestration/`
- selected public skills under `Skill/`
- root-level public documentation such as `README.md`

Local working directories that may exist beside the public package are not part of the submitted project.

## Repository Structure

- `Orchestration/`
  Canonical orchestration constraints, schemas, guidance, and versioned rule surfaces.
- `Skill/`
  Public package subset:
  - `legacy-memory-governor`
  - `orchestration-artifact-validator`
  - `orchestration-critic`
  - `orchestration-l1`
  - `orchestration-l2`
  - `orchestration-l3`
  - `orchestration-router`

## Public Surface Rules

- Repository-facing documentation is written in English.
- Absolute machine-local paths must not appear in committed files.
- Environment assumptions must remain portable and caller-configurable.

## Recommended Entry Points

- Read `Orchestration/Version-Manifest.md` first when consuming the orchestration layer.
- Read the relevant `Skill/<name>/SKILL.md` file before using a specific skill.

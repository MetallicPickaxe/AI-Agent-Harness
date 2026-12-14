# AI Agent Harness

AI Agent Harness is a constitution for projects that coding agents run for one person, called the owner.

It describes the roles, the records, and the flow of work for such projects. With them, a new agent can take over a project from its files, do one task, and hand back evidence. It governs a project’s current truth and the right to decide. It says nothing about how a model should think. It is meant to be read by a person or by an agent, and then rebuilt in a project’s own words.

## What This Repository Contains

- `Constitution/CONSTITUTION.md`
  The Preamble and eight Articles: Roles, Authority, The Record, Work and Flow, Handoff, Contracts, Restraint, and Amendment. Each Article gives a principle, a skeleton of what must exist, and the rationale.
- `Constitution/BUILDING.md`
  How an agent grows a harness from the constitution. It covers the minimum to build first, the choices to make locally, the parts to leave empty, and the project’s own amendment record. It ends by following one task through the whole flow.
- `README.md` and `LICENSE`
  Repository overview and licensing.

## Workflow Model At A Glance

- The owner sets the intent and the priorities, corrects course, and gives the final acceptance.
- The Planner is the only role below the owner with the power to decide, and the only role that sends work.
- An Executor carries out one task within its boundaries and gives evidence for every acceptance criterion.
- An optional Investigator supplies findings and options, and an optional Verifier checks claims without fixing them.
- Every handoff is one status line and one self-contained block.
- The project’s current truth lives in files under version control, so a new agent can resume the project cold.

## How To Read This Repository

1. `Constitution/CONSTITUTION.md`, the Preamble
   Read the premise, the two failures a harness has to avoid, and the admission test first.
2. `Constitution/CONSTITUTION.md`, Articles I to VIII
   Read the Articles in order. Later Articles rely on the roles and records that earlier ones define.
3. `Constitution/BUILDING.md`
   Read it once the constitution is familiar. It turns the Articles into a first build.

## Scope And Non-Goals

This repository is a constitution. It is not presented as:

- a set of templates or forms to fill in,
- an installable skill, plugin, or script,
- a runtime or a hosted service,
- or a copy of any working project’s records.

Each project still owns:

- the names of its roles, records, and files,
- its numbers, since every number in the text is a default,
- its host, its tools, and its model routing,
- and the place where its records live.

## Consumption Rules

When using this repository:

- give this README and the `Constitution/` folder to your agent, and ask it to build your own harness along these lines,
- let your agent write your records in its own words,
- and change a rule through Article VIII, keeping the record of why.

## Portability Rules

- Repository text is written in English.
- No file names a machine or a local path.
- Every number is a default that a project may change.

## Versions

- 2.0 is this constitution, in the `Constitution/` folder. It replaces 1.0.
- 1.0 was an orchestration and skill framework. It remains readable in the commit history.
- Each version carries a git tag: `v1.0` and `v2.0`.

## Contributors

Written with Claude Code.

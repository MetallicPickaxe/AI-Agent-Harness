# Building

## The minimum skeleton

1. Write the entry file, INTENTION, ANCHORS and STATE from the questions in [Article III](CONSTITUTION.md#article-iii-the-record). If an instruction file already exists at the project root, add the entry file’s content to it by hand.
2. Assign a Planner and an Executor. The Planner judges, so it runs on the most capable model, with goal mode off. The Executor runs with goal mode on. Add an Investigator or a Verifier only when one is worth its cost.
3. Fix the baseline. For greenfield work, name the first experiment. For brownfield work, dispatch one survey first, then record the authoritative baseline and the behaviour to keep.
4. Run the first task end to end. Commit the governance files together with the code. If they are committed apart, every commit in between leaves the two out of step.
5. After a few tasks, calibrate model routing.

## Choices to make locally

The constitution leaves these choices to each project. Record each choice where the Planner will find it at cold start.

- **Names.** Choose the names of the roles, the artifacts and the files.
- **Thresholds.** Set the tiering minutes, the limits for opening a new session executor, the turn cap, the block sizes, the context threshold and the counts in the circuit breaker. Start from the defaults and adjust them with experience.
- **Tools.** Choose the host and learn its goal mode and its limits. Decide how the project uses subagents, checks and hooks.
- **Model routing.** Decide which model takes which role and which kind of task. Calibrate on tasks with known answers and record the results in an operations note.
- **Where records live.** Decide where the artifacts and the rule files live, and point to them from the entry file.
- **Optional roles.** Decide whether and when the project uses an Investigator or a Verifier.

## What to leave empty

Leave Architecture Decision Records (ADRs), Knowledge, Verification records and every task after the first unwritten until they earn their place. An empty ANCHORS is legal. An empty directory is honest, and a document written for ceremony is not. A stale STATE is worse than none, because everyone trusts it.

## Your own amendment record

Every change to your harness follows the path in [Article VIII](CONSTITUTION.md#article-viii-amendment). At the start, choose a home for proposals and a way for each clause to carry its date and a link back to its proposal. Write a proposal for each incident and for each new requirement from the owner. Mark each proposal’s disposition at the top, and keep rejected proposals with their reasons. Ideas taken from other designs, this constitution included, go through the same path and end up in your own words.

## One task, end to end

The owner tells the Planner that the project’s export should also write a summary file. The Planner reads STATE, compares the request with INTENTION and ANCHORS, and checks the owner’s earlier words for a ruling on summaries. It finds none. The choice of format is reversible and inside the owner’s stated intent, so the Planner makes it and records the reason in STATE. Before any work starts, the Planner writes the Task Contract. It has one objective, the scope and constraints, the required evidence, the escalation conditions and numbered claims for verification. The work looks longer than 20 minutes, so the Planner commits a task book and gives the owner a status line and a short pointer block that ends with a Done-when line. The owner pastes the block into a new session named by role. Working in goal mode, the Executor meets one question that the task book does not answer, takes the most conservative default, and notes it in the report. It commits the report, prints the path, and ends with a line that starts with COMPLETED and lists one handed-back item. The owner relays that one line to the Planner. The Planner reads the report, reruns the commands given as evidence, checks each claim, and accepts the task. It gives the handed-back item the Defer disposition, which records it in FUTURE, and rewrites STATE with the next action.

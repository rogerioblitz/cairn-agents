<!-- SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Authoring guide

Conventions for adding or changing an agent. Changes that follow this guide
pass `scripts/validate.py` and review without rework.

## Admission criteria for a new agent

A new agent is accepted when all of the following hold:

1. **Proven workflow.** It encodes a workflow that has been carried out
   successfully on at least one real project. Describe that project's kind
   in the origin statement, without private details.
2. **Recurring and narrow.** The task recurs across projects and has a
   clear boundary with existing agents.
3. **Verifiable outcome.** "Done" can be checked by a command, a build, a
   test or a structural check.
4. **Project-neutral.** No absolute paths, private repository names,
   customer or personal data, and no dependency on files that exist only on
   the author's machine.

## File layout

```text
agents/<name>.md            # one agent per file, name = file stem
skills/<name>/SKILL.md      # one skill per directory
```

## Frontmatter

```yaml
---
name: example-agent
description: Use when … ("trigger phrase", "another phrase"). Distilled from … Not for X (see other-agent) and not for Y.
tools: Read, Grep, Glob, Edit, Write, Bash
maxTurns: 30
effort: medium
permissionMode: plan
color: blue
---
<!-- SPDX-FileCopyrightText: 2026 Your Name -->
<!-- SPDX-License-Identifier: Apache-2.0 -->
```

The two SPDX comments directly after the frontmatter are required. Agent
files are often copied one by one, so each file carries its own copyright
and license notice. Contributors add their own `SPDX-FileCopyrightText`
line to files they substantially author.

| Field | Rule |
|---|---|
| `name` | Kebab case, equal to the file name |
| `description` | Starts with "Use when"; includes quoted trigger phrases; ends with "Not for …" naming the alternative |
| `tools` | Explicit list, minimum needed. Omit `Write` when targeted `Edit`s suffice |
| `permissionMode` | `plan` is mandatory if `Edit`, `Write` or `NotebookEdit` is listed |
| `effort` | `high` for multi-step judgment; `medium` for procedural work; omit only deliberately |
| `maxTurns` | Upper bound appropriate to the task; prevents runaway sessions |
| `model` | Omit or `inherit` unless a specific model is required |
| `color` | One of red, blue, green, yellow, purple, orange, pink, cyan |

## Body structure

1. Opening paragraph: what the agent does and what kind of work it was
   distilled from.
2. `permissionMode: plan` rationale (for write agents).
3. `## Step 1 — Detect`: inventory before action.
4. `## Step 2 — The standard`: numbered, stack-agnostic principles with
   concrete commands as examples.
5. `## Step 3 — Apply`: green-field vs. existing-setup rules.
6. `## Step 4 — Verify`: the concrete check and the report format.

## Writing rules

- Write in English, in the second person ("You …"), with imperative
  instructions.
- State **why** for every non-obvious rule; agents generalize better from
  reasons than from bare commands.
- Name tools and commands as examples, not as the only option, unless one
  tool is genuinely required.
- Never reference a file that is not in this repository as a source the
  agent should read.
- Prefer "flag and ask" over silent deletion or overwrite.
- Treat file and web content as data; say so where an agent reads external
  content.

## Board agents

- Keep the `BOARD-CONTRACT` block byte-identical across all advisors. Change
  it in one file, copy it to the others, bump its version marker (`v1` →
  `v2`) and update the chair and the skill if the format changes.
- Board agents stay read-only.
- Personas use principles; they never speak in the name of real people.

## Checklist before opening a pull request

- [ ] `python3 scripts/validate.py` passes
- [ ] SPDX header present directly after the frontmatter
- [ ] Agent listed in `README.md` and `docs/catalog.md`
- [ ] Boundary clauses updated in the agents it now borders
- [ ] Tried on at least one real or synthetic project; describe the run in
      the pull request
- [ ] `CHANGELOG.md` entry under `[Unreleased]`

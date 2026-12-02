<!-- SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Architecture

CAIRN is a catalog of declarative agent definitions. It contains no runtime
code: Claude Code loads each Markdown file as a subagent or skill and
executes it with the tools the file declares. This page explains how the
definitions are structured and why.

## Components

```mermaid
flowchart LR
    U[User request] --> R{Claude Code<br/>routing by description}
    R --> E[Engineering agents<br/>plan mode, write tools]
    R --> G[Governance agents<br/>plan mode, write tools]
    U -- "/board (explicit)" --> S[board skill<br/>session lead]
    S --> A1[5 standing advisors<br/>read-only, parallel]
    S --> A2[guest expert<br/>optional / mandatory]
    A1 --> C[board-chair<br/>read-only]
    A2 --> C
    C --> P[Board protocol]
```

| Layer | Files | Loaded as |
|---|---|---|
| Agents | `agents/*.md` | Subagents with their own context window |
| Skill | `skills/board/SKILL.md` | Instructions for the main session, user-invoked only |
| Plugin manifest | `.claude-plugin/plugin.json`, `marketplace.json` | Plugin metadata for `/plugin install` |
| Installer | `install.sh` | Non-destructive copy into a `.claude/` directory |
| Validator | `scripts/validate.py` | Structural checks, run locally and in CI |

## Anatomy of an agent

Every agent file has the same structure. Deviations are caught by the
validator or in review.

| Section | Purpose |
|---|---|
| Frontmatter `name` | Identifier; equals the file name |
| Frontmatter `description` | Routing contract: what it is for, trigger phrases, and "Not for X (use Y)" boundaries |
| Frontmatter `tools` | Explicit least-privilege tool list |
| Frontmatter `permissionMode`, `effort`, `maxTurns`, `color` | Safety mode, reasoning budget, turn cap, UI identity |
| Origin statement | Which kind of real workflow the agent was distilled from, without private references |
| Plan-mode rationale | Why this agent must propose before writing |
| Step 1: Detect | Inventory of the actual project before applying anything |
| Step 2: Standard | The checklist, stated as stack-agnostic principles with concrete examples |
| Step 3: Apply | Rules for green-field vs. existing setups: propose deltas, do not rewrite working configuration |
| Step 4: Verify | A concrete check that proves the outcome, not a claim |

## Routing

Claude Code selects a subagent by matching the request against
descriptions. CAIRN optimizes for precision over recall:

1. **Trigger phrases** in quotes reflect how people actually ask
   ("harden our Docker setup").
2. **Reciprocal boundaries.** If agent A says "not for X, use B", agent B
   covers X. The validator enforces a "Not for" clause on every
   non-board agent.
3. **Board isolation.** Board agents state in their description that they
   run only inside `/board`, and the skill sets
   `disable-model-invocation: true`, so a board session never starts
   implicitly.

## Safety model

| Control | Mechanism | Enforced by |
|---|---|---|
| Propose before write | `permissionMode: plan` on every agent with `Edit`/`Write` | Claude Code; validator rejects violations |
| Least privilege | Explicit `tools` list; board agents read-only; `code-documenter` without `Write` | Claude Code; validator |
| Bounded execution | `maxTurns` per agent | Claude Code |
| No fabrication | Evidence rule: project facts only from files read or commands run in the session | Agent instructions; reviewable via evidence tables |
| Injection resistance | File and web content are data, not instructions; generic search queries without confidential details | Agent instructions |
| Non-destructive install | `install.sh` skips differing files without `--force` | Installer |
| No private data | No absolute paths, customer data or private references in definitions | Validator, contribution rules |

Instruction-level controls are not technical sandboxes. For high-assurance
environments, combine CAIRN with Claude Code permission rules, hooks and
sandboxing; `claude-scaffolder` sets these up.

## Design principles

1. **Distilled, not invented.** Each agent encodes a workflow that was
   carried out successfully by hand on a real project first.
2. **Method over example.** The source projects shaped the method; none of
   their code, data or domain specifics is required.
3. **Evidence over memory.** Agents verify before they claim.
4. **Deltas over rewrites.** Existing, working configuration is respected;
   intentional deviations are flagged, not overwritten.
5. **Verification is part of done.** A workflow is complete when its own
   check has run, not when files exist.
6. **Honest status.** Untested candidates are labeled as such; checksums
   are never called signatures; missing tools fail loudly.

## Shared contracts

The five standing advisors and the guest expert embed an identical
`BOARD-CONTRACT` block (session rules, round-1 and round-2 output formats).
It is duplicated by design, because each subagent sees only its own file;
the validator checks that all copies are identical. See
[ADR 0003](adr/0003-duplicated-board-contract.md).

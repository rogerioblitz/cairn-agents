<!-- SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Getting started

This guide takes you from installation to a first verified result in about
ten minutes.

## 1. Choose an installation method

| Method | Best for | Updates | Names |
|---|---|---|---|
| Plugin | Individuals and teams who want managed updates | Via `/plugin` | Namespaced: `cairn:<agent>`, `/cairn:board` |
| Copy, user scope | Using the agents in every project on one machine | Re-run `install.sh` | Plain: `<agent>`, `/board` |
| Copy, project scope | Pinning a reviewed version into one repository for the whole team | Re-run `install.sh --project`, commit | Plain |

### Plugin

```text
/plugin marketplace add rogerioblitz/cairn-agents
/plugin install cairn@cairn-agents
```

### Copy install

```bash
git clone https://github.com/rogerioblitz/cairn-agents.git
cd cairn-agents
./install.sh --dry-run            # show what would be installed
./install.sh                      # user scope: ~/.claude
./install.sh --project ../app     # project scope: ../app/.claude
```

`install.sh` reports one line per file:

| Status | Meaning |
|---|---|
| `install` | File was new and has been copied |
| `unchanged` | Identical file already present |
| `SKIPPED` | A different local version exists; nothing was changed. Review it, then re-run with `--force` to overwrite. |

Restart Claude Code (or start a new session) after installing so the new
agents and the skill are loaded. `/agents` lists them.

## 2. First runs

You rarely name an agent. Describe the task; Claude routes by each agent's
description. You can also name an agent explicitly ("use structured-audit
to …").

| Try | Routed to | What you should see |
|---|---|---|
| "Audit whether this repository is ready for a 1.0 release." | `structured-audit` | A scope question, then a plan; after approval a timestamped audit folder whose first table is the answer |
| "Harden our Docker setup." | `dockerize-gold-standard` | A stack inventory and a delta plan against a 14-point checklist; after approval, a build and a health-check run |
| "Check this repo for unpinned dependencies and tracked secrets." | `supply-chain-gate` | Findings per ecosystem, then a proposal for a single fail-fast gate script |
| "Add docstrings to `src/`." | `code-documenter` | Detected languages and doc style, then documentation-only edits with a snapshot-based verification |
| `/board Should we migrate CI to self-hosted runners?` | `/board` skill | A board protocol with recommendation, vote picture, dissent and open questions |

### Plan mode in practice

Agents that can change files start in plan mode. The first answer is an
inspection and a plan, not a change. Approve, amend or reject the plan; only
then are files written. This is intentional; see
[architecture](architecture.md#safety-model).

## 3. Update

| Method | Command |
|---|---|
| Plugin | `/plugin marketplace update cairn-agents`, then update the plugin from the `/plugin` menu |
| Copy | `git pull && ./install.sh --dry-run`; review `SKIPPED` lines; then `./install.sh` (add `--force` only for files you have not customized) |

Read the [changelog](../CHANGELOG.md) before updating across a minor
version.

## 4. Uninstall

| Method | Command |
|---|---|
| Plugin | `/plugin uninstall cairn@cairn-agents` |
| Copy | Delete the installed files listed by `./install.sh --dry-run` from `~/.claude/agents/`, `~/.claude/skills/board/` (or the project's `.claude/`) |

## 5. Troubleshooting

| Symptom | Cause and fix |
|---|---|
| An agent does not appear in `/agents` | Session started before installation. Start a new session. |
| `/board` aborts with "board agents are not installed" | The skill is installed without its agents, e.g. a partial copy. Re-run `install.sh` or reinstall the plugin. |
| Claude picks a general agent instead of a CAIRN agent | Phrase the request with the agent's trigger words or name the agent explicitly. If routing is wrong repeatedly, open an issue with the prompt. |
| `install.sh` reports `SKIPPED` | You have a locally modified copy. Compare with `diff`, keep your version or use `--force`. |
| A write agent "does nothing" | It is waiting for plan approval. Approve the plan to proceed. |

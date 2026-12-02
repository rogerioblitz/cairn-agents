<!-- SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# CAIRN

**Composable Agents for Integrity, Reproducibility & Norms**
A curated catalog of [Claude Code](https://docs.claude.com/en/docs/claude-code)
subagents for audits, release gates and documentation governance.

[![Validate](https://github.com/rogerioblitz/cairn-agents/actions/workflows/validate.yml/badge.svg)](https://github.com/rogerioblitz/cairn-agents/actions/workflows/validate.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-0.2.0-informational.svg)](CHANGELOG.md)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-d97757.svg)](docs/getting-started.md)
[![Cite](https://img.shields.io/badge/cite-CITATION.cff-lightgrey.svg)](CITATION.cff)

CAIRN packages engineering workflows that were first carried out by hand on
production systems in health-data engineering, research software and
hardened service operations, then distilled into reusable, project-neutral
instructions. Every agent states what it checks first, what "done" means,
what it must not touch, and where it stops and asks.

A cairn is a stack of stones that marks a trail. These agents mark the path
through audits, gates and governance so that the next engineer, reviewer or
model can follow it, and verify it.

---

## Why CAIRN

| | |
|---|---|
| **Safe by default** | Every agent that can write files runs in plan mode: it inspects, proposes and waits for confirmation. Tool access is least-privilege and declared per agent. |
| **Evidence, not recall** | Agents may only state facts about your project that they verified in the same session by reading a file or running a command. Audits carry an evidence table. |
| **Verified outcomes** | Each workflow ends with a verification step: build the image, reinstall the lock in a clean environment, trip the gate on purpose, re-resolve every link. |
| **Precise routing** | Each description names its triggers and its boundaries ("Not for X, use Y"), so Claude selects the right agent and does not overreach. |
| **Auditable decisions** | The `/board` skill produces a structured protocol with vote picture, dissent and open questions, suitable for decision records. |
| **Continuously validated** | A standard-library validator checks every definition, the shared board contract, manifests, versions and links on each push. |

## Catalog

### Engineering hygiene

| Agent | Purpose | Writes |
|---|---|---|
| [`dockerize-gold-standard`](agents/dockerize-gold-standard.md) | Add Docker to a project or harden an existing setup: multi-stage, non-root, read-only root FS, hash-locked dependencies, real health checks, resource limits. | plan |
| [`python-dependency-locker`](agents/python-dependency-locker.md) | Derive `requirements.in` from real imports, compile a hash-locked lock, verify it in a clean environment, run targeted upgrades. | plan |
| [`supply-chain-gate`](agents/supply-chain-gate.md) | Build a fail-fast release gate: SBOM (CycloneDX + SPDX), signing/attestation, secret detection, vulnerability scan, unpinned-dependency checks. | plan |
| [`code-documenter`](agents/code-documenter.md) | Bring in-source documentation to generator-ready standard across 12 language ecosystems, with a byte-level guarantee that no executable code changes. | plan |
| [`claude-scaffolder`](agents/claude-scaffolder.md) | Give a project a complete, inventory-checked Claude Code configuration, or audit an existing `.claude/` for gaps. | plan |
| [`github-pages-site-builder`](agents/github-pages-site-builder.md) | Scaffold a GitHub Pages / MkDocs Material documentation site with status metadata, filterable tables and accessible fallbacks. | plan |

### Governance and decisions

| Agent | Purpose | Writes |
|---|---|---|
| [`docs-governance-init`](agents/docs-governance-init.md) | Establish one canonical documentation layer, separate it from history, add ADRs and AI-readable reading orders. | plan |
| [`structured-audit`](agents/structured-audit.md) | Run one dated, evidence-grounded audit that ends in a decision: readiness, vendor or venue choice, content review. | plan |
| [`risk-register-extender`](agents/risk-register-extender.md) | Extend an existing risk register with missed current risks and calibrated forward-looking ones, in the register's own format. | plan |

### Advisory board: `/board`

A skill and seven read-only agents that run a structured, multi-perspective
review of a single decision. Five standing advisors judge independently and
in parallel, critique each other anonymously, and a neutral chair writes the
protocol. The method draws on the Delphi technique, pre-mortem analysis and
structured red-teaming; see [docs/advisory-board.md](docs/advisory-board.md).

| Component | Role |
|---|---|
| [`skills/board`](skills/board/SKILL.md) | Session lead; invoked only explicitly |
| [`board-strategist`](agents/board-strategist.md) | Strategy and customer perspective |
| [`board-capital`](agents/board-capital.md) | Capital and economics |
| [`board-red-team`](agents/board-red-team.md) | Red team, inversion, pre-mortem |
| [`board-operations`](agents/board-operations.md) | Execution and operations |
| [`board-legal-ethics`](agents/board-legal-ethics.md) | Law, ethics, reputation (not legal advice) |
| [`board-guest-expert`](agents/board-guest-expert.md) | Rotating specialist, field set per session |
| [`board-chair`](agents/board-chair.md) | Neutral chair, no vote |

```text
/board --quick Should we move the nightly batch to a managed queue?
/board --irreversible --guest security Should we open-source the ingestion service?
/board --save docs/decisions Should we adopt a monorepo?
```

| Mode | Advisors | Critique round | Pre-mortem | Agent runs |
|---|---|---|---|---|
| `--quick` | 3 | no | red team only | 4 |
| standard | 5 | yes | red team only | 11 |
| `--irreversible` | 5 + guest | yes | all advisors | 13 |

## Quick start

**Plugin (recommended)**

```text
/plugin marketplace add rogerioblitz/cairn-agents
/plugin install cairn@cairn-agents
```

Plugin agents are namespaced (`cairn:structured-audit`); the skill is
available as `/cairn:board`.

**Copy install** into your user or project configuration:

```bash
git clone https://github.com/rogerioblitz/cairn-agents.git
cd cairn-agents
./install.sh --dry-run          # preview, changes nothing
./install.sh                    # into ~/.claude
./install.sh --project ../app   # into ../app/.claude
```

`install.sh` never overwrites a locally modified file unless you pass
`--force`.

**First run.** Ask in plain language; Claude routes by description:

```text
> Audit whether this repository is ready for its 1.0 release.
> Harden our Docker setup.
> Add an SBOM and secret scan to our release gate.
```

Full walkthrough: [docs/getting-started.md](docs/getting-started.md).

## Documentation

| Document | Contents |
|---|---|
| [Getting started](docs/getting-started.md) | Installation, first runs, updating, uninstalling |
| [Agent catalog](docs/catalog.md) | Every agent with triggers, boundaries, tools, permission mode and outputs |
| [Architecture](docs/architecture.md) | Agent anatomy, routing, safety model, design principles |
| [Advisory board](docs/advisory-board.md) | Method, protocol, modes, scientific basis and limitations |
| [Use in research](docs/research-use.md) | Reproducibility, provenance and how to cite |
| [Authoring guide](docs/authoring-guide.md) | Conventions for new or changed agents |
| [Quality assurance](docs/quality-assurance.md) | Validation, CI, release process, versioning |
| [Decision records](docs/adr/README.md) | Architecture decisions behind the catalog |

## Compatibility

| Requirement | Notes |
|---|---|
| Claude Code | Current release with subagent, skill and plugin support |
| Models | Agents inherit the session model; `effort` and `maxTurns` are set per agent |
| Shell | `install.sh` requires Bash and POSIX tools (macOS, Linux, WSL) |
| Validation | `scripts/validate.py` requires Python 3.9+, standard library only |

## Project status

CAIRN is in active use on production and research projects. The catalog
follows [Semantic Versioning](https://semver.org); while the major version
is 0, minor releases may change agent behavior and are documented in the
[changelog](CHANGELOG.md).

## Contributing, security and conduct

Contributions are welcome under an inbound = outbound license policy. Read
[CONTRIBUTING.md](CONTRIBUTING.md) and the
[authoring guide](docs/authoring-guide.md) first. Report vulnerabilities
privately as described in [SECURITY.md](SECURITY.md). Participation is
governed by the [Code of Conduct](CODE_OF_CONDUCT.md).

## Citation

If CAIRN supports work you publish, cite it using [CITATION.cff](CITATION.cff)
(GitHub's "Cite this repository" button renders APA and BibTeX).

## License

[Apache License 2.0](LICENSE). Copyright 2026 Dr. Rogério Blitz. Every file
carries an SPDX header (JSON manifests name the author), so attribution
travels with files that are copied individually. Keep the [NOTICE](NOTICE) file when
redistributing.

CAIRN is an independent project and is not affiliated with or endorsed by
Anthropic. "Claude" and "Claude Code" are trademarks of Anthropic, PBC.

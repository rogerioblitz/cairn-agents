<!-- SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Agent catalog

Reference for every agent and skill in CAIRN 0.2.0. The agent files are the
normative source; this page summarizes them for selection and review.

**Legend.** *Mode* `plan` means the agent inspects and proposes before it
may write. *Effort* is the reasoning effort the agent requests. *Turns* is
the hard cap on agentic turns (`maxTurns`).

## Overview

| Agent | Group | Tools | Mode | Effort | Turns |
|---|---|---|---|---|---|
| [`dockerize-gold-standard`](../agents/dockerize-gold-standard.md) | Engineering | Read, Edit, Write, Bash, Grep, Glob | plan | high | 40 |
| [`python-dependency-locker`](../agents/python-dependency-locker.md) | Engineering | Read, Edit, Write, Bash, Grep, Glob | plan | medium | 30 |
| [`supply-chain-gate`](../agents/supply-chain-gate.md) | Engineering | Read, Edit, Write, Bash, Grep, Glob | plan | medium | 30 |
| [`code-documenter`](../agents/code-documenter.md) | Engineering | Read, Edit, Bash, Grep, Glob (no Write) | plan | high | 40 |
| [`claude-scaffolder`](../agents/claude-scaffolder.md) | Engineering | Read, Edit, Write, Bash, Grep, Glob | plan | high | 80 |
| [`github-pages-site-builder`](../agents/github-pages-site-builder.md) | Engineering | Read, Edit, Write, Bash, Grep, Glob | plan | high | 40 |
| [`docs-governance-init`](../agents/docs-governance-init.md) | Governance | Read, Edit, Write, Bash, Grep, Glob | plan | medium | 30 |
| [`structured-audit`](../agents/structured-audit.md) | Governance | Read, Edit, Write, Bash, Grep, Glob, WebFetch, WebSearch | plan | high | 40 |
| [`risk-register-extender`](../agents/risk-register-extender.md) | Governance | Read, Edit, Write, Bash, Grep, Glob | plan | medium | 30 |
| [`board-strategist`](../agents/board-strategist.md) | Board | Read, Grep, Glob | read-only | high | 12 |
| [`board-capital`](../agents/board-capital.md) | Board | Read, Grep, Glob | read-only | high | 12 |
| [`board-red-team`](../agents/board-red-team.md) | Board | Read, Grep, Glob | read-only | high | 12 |
| [`board-operations`](../agents/board-operations.md) | Board | Read, Grep, Glob | read-only | high | 12 |
| [`board-legal-ethics`](../agents/board-legal-ethics.md) | Board | Read, Grep, Glob, WebSearch, WebFetch | read-only | high | 14 |
| [`board-guest-expert`](../agents/board-guest-expert.md) | Board | Read, Grep, Glob, WebSearch, WebFetch | read-only | high | 14 |
| [`board-chair`](../agents/board-chair.md) | Board | Read | read-only | high | 6 |

## Engineering hygiene

### dockerize-gold-standard

| | |
|---|---|
| **Use for** | Adding Docker to a project; hardening an existing Dockerfile or compose setup; container security review |
| **Not for** | Debugging a running container; SBOM, signing and release gates (`supply-chain-gate`); dependency locking alone (`python-dependency-locker`) |
| **Standard** | 14 points: layering and multi-stage builds, pinned base image, hash-locked dependencies, non-root fixed UID, init process as PID 1, real health check wired into image and orchestrator, production process manager, read-only root FS with `tmpfs`, dropped capabilities, `no-new-privileges`, resource limits, explicit volume modes, typed env-only configuration, log rotation, named network, `.dockerignore`, README run section, image-scan hand-off |
| **Verification** | Builds the image and calls the health endpoint |
| **Output** | Dockerfile, compose file, `.dockerignore`, health endpoint if missing, README section |

### python-dependency-locker

| | |
|---|---|
| **Use for** | Regenerating `requirements.in` from real imports; hash-locked lock files; lock audits; targeted upgrades |
| **Not for** | Adding a single import by hand |
| **Method** | AST scan of imports, stdlib filtering, explicit import-to-package map; flags (never silently deletes) unused declarations; pip-tools, uv, Poetry, PDM or Pipenv |
| **Verification** | `--require-hashes` install into a second, clean environment; optional `pip-audit`/`osv-scanner` |
| **Output** | Updated curated input and lock file; change report with version deltas |

### supply-chain-gate

| | |
|---|---|
| **Use for** | SBOM generation, attestation and signing, tracked-secret detection, vulnerability scanning, unpinned-dependency detection |
| **Not for** | Fixing one vulnerable dependency (`python-dependency-locker`); general Docker hardening (`dockerize-gold-standard`) |
| **Standard** | CycloneDX and SPDX SBOMs via `syft`; keyless `cosign` in CI with a clearly labeled checksum fallback locally; `gitleaks` content scan; `grype`/`osv-scanner` with an agreed threshold and documented allowlist; exact pins plus committed lockfiles; one fail-fast entry point; loud failure on missing tools |
| **Verification** | Gate passes on a clean tree and fails on deliberately introduced violations, which are then reverted |
| **Output** | Gate script(s), CI wiring proposal |

### code-documenter

| | |
|---|---|
| **Use for** | Docstrings and doc comments to generator-ready standard (Sphinx, TypeDoc, Javadoc, Doxygen, rustdoc and others) |
| **Not for** | Refactoring, typing, README/ADR authoring, documentation governance |
| **Contract** | Comments and docstrings only; no `Write` tool; byte-level snapshot of each file before editing; delta review after editing; never a whole-file restore |
| **Quality bar** | Completeness, accuracy, consistency and audience fit as described in ISO/IEC/IEEE 26511–26514; ecosystem-native syntax |
| **Output** | Documentation-only edits and a findings list for code issues it must not fix |

### claude-scaffolder

| | |
|---|---|
| **Use for** | Complete Claude Code configuration for a new project; gap audit of an existing `.claude/` |
| **Not for** | Writing one `CLAUDE.md` in isolation; documentation governance outside `.claude/` (`docs-governance-init`) |
| **Standard** | Every configuration surface is either configured with project evidence or recorded as not used, with a reason |
| **Verification** | JSON validation, hook tests with synthetic payloads, restart requirements stated |
| **Output** | `CLAUDE.md` files, `.claude/` content and a `.claude/SETUP.md` manifest |

### github-pages-site-builder

| | |
|---|---|
| **Use for** | GitHub Pages / MkDocs Material documentation sites |
| **Not for** | Authoring domain content without a source in the repository |
| **Standard** | Consistent titles, status and source metadata per page, closed code-block convention, filterable tables, single-source version injection, legacy redirects, progressive enhancement and accessibility fallbacks |
| **Verification** | Structural validator and checklist |
| **Output** | `mkdocs.yml`, page shells, build hook, Pages workflow, assets |

## Governance and decisions

### docs-governance-init

| | |
|---|---|
| **Use for** | One canonical documentation layer; normative vs. historical separation; ADRs; AI reading orders; change-control guardrails |
| **Not for** | Writing domain content of the documents |
| **Verification** | Dry run of one reading order; every referenced path must resolve |
| **Output** | Canonical index, prompt input set, guardrails document, ADR folder, ownership wiring proposal |

### structured-audit

| | |
|---|---|
| **Use for** | Readiness checks, comparative decisions, content audits, status reviews |
| **Not for** | Security scanning of source code; permanent governance structure |
| **Shape** | Timestamped folder and file; fixed header (ID, date, goal, scope); answer first; evidence table; question-specific body; self-check; external sources stored with a download manifest |
| **Output** | One self-contained, dated audit document |

### risk-register-extender

| | |
|---|---|
| **Use for** | Extending an existing risk register with missed current risks and forward-looking risks from technology change |
| **Not for** | Creating a register from scratch (`structured-audit`); vulnerability scanning |
| **Method** | Learns the register's IDs, columns, severity scale and language; grounds current risks in files; filters forward-looking forces by relevance; calibrates severity; records considered-and-excluded forces |
| **Output** | A dated extension section in the register's own format |

## Advisory board

| Component | Perspective | Specific duty |
|---|---|---|
| [`skills/board`](../skills/board/SKILL.md) | Session lead | Neutral briefing, orchestration, format checks; no opinion of its own |
| `board-strategist` | Customer value, reversibility, cost of waiting | — |
| `board-capital` | Cost, worst case, opportunity cost | Names missing numbers instead of estimating |
| `board-red-team` | Inversion, weakest assumption, cognitive biases | Pre-mortem in every mode |
| `board-operations` | Bottleneck, critical path, rollback | Checks the actual repository state |
| `board-legal-ethics` | Regulation, data protection, IP, affected parties | Veto rule; names required professional review |
| `board-guest-expert` | Field from the briefing | Field-specific blind spots of generalists |
| `board-chair` | None | Weighs arguments, records dissent, applies veto and robustness rules |

Details: [advisory-board.md](advisory-board.md).

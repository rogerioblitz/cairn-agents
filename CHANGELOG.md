<!-- SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-11-20

First public release.

### Added

- SPDX copyright and license headers in every file that can hold a
  comment; `scripts/validate.py` enforces them, the copyright holder's name
  and the README version badge.

- Documentation set under `docs/`: getting started, agent catalog,
  architecture, advisory board method, research use, authoring guide,
  quality assurance and four architecture decision records.
- `scripts/validate.py`: structural validation of agents, skill, board
  contract, manifests, versions, catalog and links.
- CI workflow with validation, ShellCheck and gitleaks.
- `CITATION.cff`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, issue and pull
  request templates.
- `dockerize-gold-standard`: multi-stage builds, base-image pinning by
  digest, image-scan hand-off to `supply-chain-gate`.
- `supply-chain-gate`: known-vulnerability scan step (grype, osv-scanner or
  ecosystem audit tools) with threshold and allowlist; gitleaks content scan;
  SLSA provenance as next maturity step.
- `python-dependency-locker`: uv support, stdlib filtering and example
  import-to-package mappings, optional `pip-audit`.

### Changed

- `/board` resolves namespaced agent names (`cairn:board-*`) when installed
  as a plugin and aborts clearly if the board agents are missing.
- `github-pages-site-builder` now runs in plan mode like every other agent
  that writes files, with `effort: high`.
- `claude-scaffolder` writes its `SETUP.md` manifest with English column
  names by default.
- Guest-expert examples use accessibility instead of tokenomics.

- CI actions upgraded to Node 24 releases (`actions/checkout` v7,
  `actions/setup-python` v7, `gitleaks/gitleaks-action` v3) and pinned to
  full commit SHAs.

### Fixed

- Removed references to reference files that do not exist outside the
  source projects (`lock_requirements.sh`, `generate_requirements.in.py`,
  `arc/`, `pipeline-reliability.md`, and others).
- Redundant `-P`/`--upgrade-package` example in `python-dependency-locker`.
- Garbled comment in the `github-pages-site-builder` build hook.

## [0.1.0] - 2026-11-19 (internal, not published)

### Added

- Initial public catalog: nine engineering and governance agents, seven
  advisory-board agents and the `/board` skill.
- Plugin manifest, marketplace entry and non-destructive `install.sh`.

[Unreleased]: https://github.com/rogerioblitz/cairn-agents/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/rogerioblitz/cairn-agents/releases/tag/v0.2.0

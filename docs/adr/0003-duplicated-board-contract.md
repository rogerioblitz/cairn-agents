<!-- SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0003: Duplicated, validated board contract

- **Status:** Accepted
- **Date:** 2026-11-19

## Context

All board advisors must follow identical session rules and output formats,
otherwise the session lead cannot check results and the chair cannot merge
them. A subagent sees only its own definition file and the prompt it
receives; Claude Code offers no include mechanism for agent files.

## Decision

Embed the shared rules as a versioned block between
`<!-- BOARD-CONTRACT:BEGIN v1 -->` and `<!-- BOARD-CONTRACT:END -->` in each
advisor file. `scripts/validate.py` fails if the blocks differ.

## Alternatives considered

- **Contract only in the briefing.** Rejected: the briefing would grow on
  every call and the rules would depend on the session lead copying them
  correctly.
- **Single shared file read at runtime.** Rejected: depends on install
  location and adds a failure mode when the file is missing.

## Consequences

- Changes to the contract touch six files; the validator makes drift
  impossible to merge.
- Each advisor remains self-contained and works in any install layout.

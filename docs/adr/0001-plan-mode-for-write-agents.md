<!-- SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0001: Plan mode for every agent that can write

- **Status:** Accepted
- **Date:** 2026-11-19

## Context

CAIRN agents act on infrastructure, dependency locks, release gates and
documentation structures. Mistakes there are costly: an overwritten,
hand-tuned Dockerfile, a deleted dependency loaded via entry points, a moved
document whose location carried meaning. Subagents run with their own
context, so the user sees their actions only through the result.

## Decision

Every agent whose tool list contains `Edit`, `Write` or `NotebookEdit` runs
with `permissionMode: plan`. It inspects, presents a plan and waits for
approval before changing files. Each agent states in its body why plan mode
is deliberate for its domain. The validator rejects violations.

## Consequences

- One extra confirmation per run. Accepted as the cost of predictable,
  reviewable changes.
- Plans become a natural review artifact and can be attached to change
  records.
- Read-only agents (the board) do not need plan mode and run without
  interruption.

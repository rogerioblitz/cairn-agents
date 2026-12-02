<!-- SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0004: Project-neutral distillation of real workflows

- **Status:** Accepted
- **Date:** 2026-11-19

## Context

The agents originate in workflows carried out on real, partly
confidential projects. Early versions pointed agents at reference files on
the author's machine. Such references do not exist for other users, leak
private context and make behavior depend on files outside the repository.

## Decision

Every agent is self-contained. Origin statements describe the kind of
project a workflow comes from, never its path, name, client or data.
Agents never instruct the model to read files outside the target project
and this repository. The validator rejects absolute local paths; the
publication process additionally scans for private terms and secrets.

## Consequences

- Agents behave identically on every machine.
- Some concrete detail of the original reference implementations is lost;
  it is replaced by explicit principles and examples in the agent text.

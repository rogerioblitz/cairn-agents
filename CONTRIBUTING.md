<!-- SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Contributing

Thank you for helping improve CAIRN.

## Ways to contribute

- **Report a routing or behavior problem:** an agent was picked for the
  wrong task, missed a step, or overstepped a boundary. Use the
  "Agent behavior" issue template and include the prompt.
- **Propose a new agent:** use the "New agent proposal" template. New agents
  must meet the [admission criteria](docs/authoring-guide.md#admission-criteria-for-a-new-agent).
- **Improve documentation:** fixes and clarifications are welcome as direct
  pull requests.

## Pull requests

1. Open an issue first for anything beyond a small fix.
2. Follow the [authoring guide](docs/authoring-guide.md).
3. Run `python3 scripts/validate.py` locally; CI runs the same checks.
4. Add an entry under `[Unreleased]` in [CHANGELOG.md](CHANGELOG.md).
5. Describe at least one trial run for behavioral changes.

## Licensing of contributions

By submitting a pull request you agree that your contribution is licensed
under the Apache License 2.0 of this repository (inbound = outbound,
Apache-2.0 section 5). No contributor license agreement is required.

## Content rules

Keep agents project-neutral: no absolute paths, no references to private
repositories, no customer, patient or personal data, and no secrets, not
even in examples.

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).

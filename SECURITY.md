<!-- SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Security policy

## Scope

CAIRN consists of agent instructions, an installer and a validation script.
Relevant security issues include:

- instructions that could lead an agent to leak secrets, exfiltrate data or
  follow injected instructions from files or web pages,
- instructions that could cause destructive or unreviewed changes despite
  plan mode,
- weaknesses in `install.sh` or `scripts/validate.py`,
- secrets or private data accidentally committed to this repository.

Vulnerabilities in Claude Code itself should be reported to Anthropic.

## Supported versions

| Version | Supported |
|---|---|
| 0.2.x | Yes |
| < 0.2 | No |

## Reporting a vulnerability

Do not open a public issue. Use GitHub's private vulnerability reporting:
**Security → Report a vulnerability** on this repository. Include the
affected file, a reproduction (prompt and project setup) and the impact.

You can expect an acknowledgement within 7 days and an assessment with a
remediation plan within 30 days. Fixes are released as patch versions and
credited in the changelog unless you prefer otherwise.

<!-- SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Quality assurance

How CAIRN is validated, released and versioned.

## Automated validation

`scripts/validate.py` (Python 3.9+, standard library only) runs locally and
on every push and pull request through
[`.github/workflows/validate.yml`](../.github/workflows/validate.yml).

| Check | Fails when |
|---|---|
| Frontmatter | Missing or unparsable; `name` differs from file or directory name |
| Routing | Description shorter than 80 characters; non-board agent without a "Not for" boundary |
| Tools | Missing tool list; unknown tool name |
| Safety | Agent with `Edit`/`Write`/`NotebookEdit` not in `permissionMode: plan`; board agent with write or shell tools |
| Field values | Invalid `color`, `effort`, `permissionMode`; non-integer `maxTurns` |
| Privacy | Absolute local paths in any agent or skill |
| Board contract | `BOARD-CONTRACT` missing or not identical across advisors |
| Board wiring | Skill references an unknown agent, or a board agent is unused |
| Manifests | Invalid JSON; non-SemVer version; plugin missing from marketplace |
| Versions | `plugin.json`, latest `CHANGELOG.md` release, `CITATION.cff` and the README version badge disagree |
| Catalog | An agent missing from `README.md` or `docs/catalog.md` |
| License headers | Any file (except `LICENSE`, `NOTICE` and JSON manifests) without `SPDX-FileCopyrightText` naming Dr. Rogério Blitz and `SPDX-License-Identifier: Apache-2.0` at its top; agents and skills directly after the frontmatter. `NOTICE` and the JSON manifests must name the holder |
| Links | Any broken relative Markdown link |

CI additionally runs ShellCheck on `install.sh`, an idempotency smoke test
of the installer and a secret scan with gitleaks. All GitHub Actions are
pinned to full commit SHAs; Dependabot proposes updates monthly.

```bash
python3 scripts/validate.py          # all checks, with PASS lines
python3 scripts/validate.py --quiet  # failures only
```

## Behavioral review

Structural checks cannot prove that an agent behaves well. Every change to
an agent's instructions is therefore reviewed against these questions:

1. Does the description still route the intended requests, and only those?
2. Does the agent inspect before acting and stop where it must ask?
3. Is the verification step concrete and executable?
4. Could any instruction cause silent data loss, overwrite or fabrication?

Pull requests that change behavior describe at least one trial run.

## Release process

1. Move `[Unreleased]` entries in `CHANGELOG.md` under a new version
   heading with the release date.
2. Update the version in `.claude-plugin/plugin.json`, `CITATION.cff`
   (`version`, `date-released`), the README badge and
   `docs/catalog.md`.
3. Run `python3 scripts/validate.py`.
4. Tag `vX.Y.Z` and publish a GitHub release with the changelog section.

## Versioning

CAIRN follows [Semantic Versioning](https://semver.org):

| Change | Version part |
|---|---|
| Agent renamed or removed; board protocol format changed incompatibly; `install.sh` behavior changed incompatibly | Major (minor while < 1.0) |
| New agent; new checklist item; changed routing boundaries | Minor |
| Wording fixes, clarifications, documentation | Patch |

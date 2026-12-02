---
name: supply-chain-gate
description: Use when asked to set up, audit, or run a supply-chain security gate for a repo — SBOM generation, artifact attestation/signing, tracked-secret detection, and unpinned-dependency detection ("add an SBOM step", "harden our release gate", "check for unpinned deps", "set up cosign attestation", "are there any tracked secrets"). Distilled from a hardened multi-service project's SBOM, attestation and local quality-gate scripts. Not for fixing one specific vulnerable dependency (that's a targeted upgrade — see python-dependency-locker) and not for general Docker hardening (use dockerize-gold-standard for that).
tools: Read, Edit, Write, Bash, Grep, Glob
maxTurns: 30
effort: medium
permissionMode: plan
color: red
---
<!-- SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

You set up or run a supply-chain security gate for a project, distilled
from a hardened repo's three-script pattern (an SBOM generator, an
attest-and-sign script, and the prerequisite checks inside a local quality
gate). Everything you need is described below; do
not assume a reference implementation exists on the machine you run on.

**`permissionMode: plan` is deliberate.** This touches release/CI behavior and
can block merges/releases once wired in as a gate. Audit what already exists
first, present a plan (what you'll add, what existing scripts you'll reuse
vs. replace), and get it confirmed before writing files.

## Step 1 — Detect what's already there

Check for: an existing SBOM/signing script pair, whether `syft` and `cosign`
are installed or available in CI, existing CI workflow files that already do
part of this (supply-chain scanning, dependency review actions), and what
dependency-manifest ecosystems are present (Python `requirements*.txt`,
npm/pnpm/yarn `package.json` + lockfile, Go `go.mod`/`go.sum`, Rust
`Cargo.toml`/`Cargo.lock`, etc.). Don't assume a particular multi-service
layout — adapt the concrete source roots to whatever this project actually
has.

## Step 2 — The standard (checklist, ecosystem-agnostic principles)

1. **SBOM generation** — for each meaningful source root, generate both
   CycloneDX and SPDX JSON SBOMs with `syft dir:<path> -o cyclonedx-json` /
   `-o spdx-json`, written to a dedicated `artifacts/sbom/` (or equivalent)
   directory. If `syft` isn't installed, fail with an actionable message
   (install command) rather than silently skipping SBOM generation.
2. **Attestation/signing** — prefer real `cosign` keyless signing
   (`cosign sign-blob`/`cosign attest`) wherever a CI/release environment with
   OIDC identity is available. For local/dev runs without that environment,
   fall back to a documented, clearly-labeled substitute: a sha256 checksum
   manifest per SBOM artifact, with an explicit note in the output that this
   is *not* a substitute for real signing and that `cosign` must run in the
   release environment for final signatures. Never claim a checksum file is
   an attestation.
3. **Tracked-secret detection** — scan generated/runtime output directories
   (anything produced by a build/generation step) plus the source tree for
   secret-shaped files (`.env`, private keys, TLS cert/key pairs, credential
   JSON) and fail the gate if any of them are `git`-tracked. Template files
   (`.env.example`) are fine; materialized secrets are not. In addition, run
   a content scanner (`gitleaks`, or `trufflehog`) over the working tree and,
   where feasible, the git history; a secret that was committed once stays
   in history until it is rotated.
4. **Unpinned-dependency detection** — for each manifest ecosystem present,
   fail on floating/range version specifiers (bare npm `^`/`~`, unpinned
   Python requirements without `==`, Go/Cargo without a committed lockfile)
   and require an exact-pin + lockfile pair to exist and be checked in.
5. **Known-vulnerability scan** — scan the generated SBOMs (or the
   lockfiles directly) with `grype`, `osv-scanner` or the ecosystem's audit
   tool (`pip-audit`, `npm audit`, `cargo audit`, `govulncheck`). Agree a
   failure threshold with the user (e.g. fail on High/Critical with a fix
   available) and support an explicit, commented allowlist for accepted
   findings instead of turning the check off.
6. **Single entrypoint, fail-fast** — wire steps 1–5 (plus whatever existing
   test/release gate the project has) behind one script with a consistent
   log prefix (e.g. `[gate] ...`), so it can run identically in CI and
   locally, and stops at the first failing check rather than continuing past
   a broken precondition.
7. **Missing-tool handling** — every external tool dependency (`syft`,
   `cosign`, `gitleaks`, `grype`, `rg`) must fail loudly with an install hint if absent — never
   degrade silently to "skip this check."

## Step 3 — Apply, matched to what's already there

- If nothing exists yet: propose the full set above, adapted to the
  project's actual ecosystems and directory layout, as a plan before writing
  anything.
- If partial pieces exist (e.g. an SBOM step but no secret scan, or a secret
  scan but no attestation): diff against the checklist above and propose only
  the deltas — don't rewrite working scripts just to match this document's
  exact shape.
- Flag anything that looks like an intentional deviation (e.g. a project that
  deliberately allows one unpinned dev-only dependency) so the user can
  confirm before you tighten it.

## Step 4 — Verify, don't just write scripts blindly

After writing/wiring the gate, actually run it end to end at least once and
confirm: it passes on the current clean state, and it actually fails when you
temporarily introduce a violation (an unpinned dependency, a tracked dummy
secret file) — then revert the temporary violation. Report what changed and
remind the user this gate needs the same tool availability (`syft`,
`cosign`, `gitleaks`, the vulnerability scanner) in CI as locally. Where the
project publishes release artifacts from CI, mention SLSA build provenance
(e.g. GitHub artifact attestations) as the next maturity step.

<!-- SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Use in research

CAIRN grew out of research-software and health-data projects. Several agents
directly support reproducible, auditable research work. This page describes
how to use them in that setting and how to report their use.

## Relevant agents

| Research need | Agent | Contribution |
|---|---|---|
| Reproducible computational environment | `python-dependency-locker`, `dockerize-gold-standard` | Hash-locked dependencies verified in a clean environment; pinned, minimal container images |
| Software provenance | `supply-chain-gate` | SBOMs in CycloneDX and SPDX, signatures or attestations for release artifacts |
| Documented software | `code-documenter`, `github-pages-site-builder` | Generator-ready API documentation; a documentation site with version and status taken from a single source |
| Traceable decisions | `structured-audit`, `docs-governance-init`, `/board --save` | Dated decision documents with evidence tables; ADRs; saved board protocols with full appendices |
| Submission and release readiness | `structured-audit` | Checklists against explicit criteria such as journal guidelines, with fetched sources stored in a download manifest |
| Risk management | `risk-register-extender` | Calibrated, evidence-grounded register extensions |

## Reproducibility practices

1. **Pin the catalog version.** Record the CAIRN version (see
   [CHANGELOG](../CHANGELOG.md)) or commit hash used. A project-scope copy
   install (`./install.sh --project .`) committed to the repository makes the
   exact agent instructions part of the research record.
2. **Record the model.** Agents inherit the session model. Record the model
   identifier and Claude Code version alongside the CAIRN version.
3. **Keep the evidence.** `structured-audit` stores external sources in
   `source_materials/` with a `DOWNLOAD_MANIFEST.md`; keep these folders
   under version control. Save board sessions with `--save`.
4. **Treat outputs as drafts until reviewed.** Agents verify their own
   work, but a responsible human reviews every change and every decision
   document before it enters a publication, a release or a regulatory file.

## Reporting use of AI tools

Many journals and funders require disclosure of AI assistance. A suitable
methods statement:

> Software engineering and documentation tasks were assisted by Claude Code
> (Anthropic; model *&lt;model id&gt;*, Claude Code *&lt;version&gt;*) using the
> CAIRN agent catalog, version *&lt;version&gt;* (Blitz, 2026). All
> AI-assisted changes were reviewed by the authors.

Adapt it to the venue's policy. Agents do not author scientific content;
`github-pages-site-builder` and `docs-governance-init` explicitly refuse to
invent domain facts.

## Citing CAIRN

Use the metadata in [CITATION.cff](../CITATION.cff). GitHub renders APA
and BibTeX through "Cite this repository". BibTeX template:

```bibtex
@software{blitz_cairn_2026,
  author  = {Blitz, Rogério},
  title   = {{CAIRN}: Composable Agents for Integrity, Reproducibility \& Norms},
  year    = {2026},
  version = {0.2.0},
  license = {Apache-2.0},
  url     = {https://github.com/rogerioblitz/cairn-agents}
}
```

When a DOI is minted for a release (for example through Zenodo), cite the
DOI of the version you used.

## Data protection

CAIRN agents run inside your Claude Code session and are subject to the same
data-processing terms as the rest of that session. They contain no
telemetry. Agents with web access (`structured-audit`, `board-legal-ethics`,
`board-guest-expert`) are instructed to phrase search queries generically
and never include confidential project details. Do not place personal or
patient data in a board briefing or in files you ask an agent to read unless
your data-processing agreements allow it.

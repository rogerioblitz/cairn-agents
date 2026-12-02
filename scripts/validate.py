#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Dr. Rogério Blitz
# SPDX-License-Identifier: Apache-2.0
"""Structural validation for the CAIRN agent catalog.

Checks every agent and skill definition, the plugin manifests, the shared
board contract, the version pairing across changelog, citation, plugin
manifest and README badge, SPDX license headers and all relative Markdown
links. Uses only the Python standard library so it runs unchanged in CI and
on a fresh machine.

Usage:
    python3 scripts/validate.py          # validate the repository
    python3 scripts/validate.py --quiet  # print failures only

Exit status is 0 when every check passes and 1 otherwise.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

KNOWN_TOOLS = {
    "Read", "Write", "Edit", "Bash", "Grep", "Glob", "WebFetch", "WebSearch",
    "NotebookEdit", "Agent", "Skill",
}
WRITE_TOOLS = {"Write", "Edit", "NotebookEdit"}
COLORS = {"red", "blue", "green", "yellow", "purple", "orange", "pink", "cyan"}
EFFORTS = {"low", "medium", "high", "xhigh", "max"}
PERMISSION_MODES = {"default", "acceptEdits", "plan", "bypassPermissions", "dontAsk"}
BOARD_PREFIX = "board-"
CONTRACT_RE = re.compile(
    r"<!-- BOARD-CONTRACT:BEGIN (v\d+) -->.*?<!-- BOARD-CONTRACT:END -->", re.S
)
# macOS user/volume roots, Linux home directories, Windows profiles.
LOCAL_PATH_RE = re.compile(r"(/(?:Users|Volumes)/|/home/[a-z]|[A-Z]:\\Users)")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
HOLDER = "Dr. Rogério Blitz"
# The holder's name without the title, built from HOLDER so this file does
# not trip its own check.
BARE_HOLDER_RE = re.compile(r"(?<!Dr\. )" + re.escape(HOLDER.split(" ", 1)[1]))
SPDX_ID = "SPDX-License-Identifier: Apache-2.0"
SPDX_COPYRIGHT_RE = re.compile(r"SPDX-FileCopyrightText: \d{4}(?:-\d{4})? \S")
# Files that cannot hold comments or are the license text itself. JSON
# manifests carry the holder in their author/owner field instead.
SPDX_EXEMPT = {"LICENSE", "NOTICE"}
SPDX_HEADER_LINES = 6

failures: list[str] = []
passes: list[str] = []


def fail(msg: str) -> None:
    """Record a failed check; reported after all checks have run."""
    failures.append(msg)


def ok(msg: str) -> None:
    """Record a passed check; printed unless ``--quiet`` is given."""
    passes.append(msg)


def parse_frontmatter(path: Path) -> tuple[dict[str, str], str]:
    """Return (frontmatter, body) for a Markdown file with YAML frontmatter.

    Supports the subset used in this repository: ``key: value`` pairs and
    folded block scalars (``key: >-`` followed by indented lines).
    """
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("unterminated frontmatter")
    raw, body = text[4:end], text[end + 5:]
    data: dict[str, str] = {}
    key = None
    for line in raw.splitlines():
        if line.startswith((" ", "\t")) and key:
            data[key] = (data[key] + " " + line.strip()).strip()
            continue
        m = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if not m:
            raise ValueError(f"unparseable frontmatter line: {line!r}")
        key, value = m.group(1), m.group(2).strip()
        if value in (">-", ">", "|", "|-"):
            value = ""
        data[key] = value.strip('"')
    return data, body


def check_agents() -> dict[str, dict[str, str]]:
    """Validate every ``agents/*.md`` definition.

    Enforces name/file agreement, a routable description with a "Not for"
    boundary, an explicit and known tool list, valid enum values, plan mode
    for every agent that can write files, read-only board agents, an
    identical BOARD-CONTRACT block across advisors and no absolute local
    paths.

    Returns:
        Mapping of agent name to its parsed frontmatter.
    """
    agents: dict[str, dict[str, str]] = {}
    contracts: dict[str, str] = {}
    for path in sorted((ROOT / "agents").glob("*.md")):
        rel = path.relative_to(ROOT)
        try:
            fm, body = parse_frontmatter(path)
        except ValueError as exc:
            fail(f"{rel}: {exc}")
            continue
        name = fm.get("name", "")
        agents[name] = fm
        if name != path.stem:
            fail(f"{rel}: name '{name}' does not match file name")
        desc = fm.get("description", "")
        if len(desc) < 80:
            fail(f"{rel}: description too short to route reliably")
        tools = {t.strip() for t in fm.get("tools", "").split(",") if t.strip()}
        if not tools:
            fail(f"{rel}: no explicit tools list (least privilege)")
        unknown = tools - KNOWN_TOOLS
        if unknown:
            fail(f"{rel}: unknown tools {sorted(unknown)}")
        if fm.get("color") and fm["color"] not in COLORS:
            fail(f"{rel}: invalid color '{fm['color']}'")
        if fm.get("effort") and fm["effort"] not in EFFORTS:
            fail(f"{rel}: invalid effort '{fm['effort']}'")
        if fm.get("permissionMode") and fm["permissionMode"] not in PERMISSION_MODES:
            fail(f"{rel}: invalid permissionMode '{fm['permissionMode']}'")
        if "maxTurns" in fm and not fm["maxTurns"].isdigit():
            fail(f"{rel}: maxTurns must be an integer")
        if tools & WRITE_TOOLS and fm.get("permissionMode") != "plan":
            fail(f"{rel}: can write files but does not run with permissionMode: plan")
        is_board = name.startswith(BOARD_PREFIX)
        if is_board:
            if "/board" not in desc:
                fail(f"{rel}: board agent description must restrict use to /board")
            if tools & (WRITE_TOOLS | {"Bash"}):
                fail(f"{rel}: board agents must be read-only")
            if name != "board-chair":
                m = CONTRACT_RE.search(body)
                if not m:
                    fail(f"{rel}: BOARD-CONTRACT block missing")
                else:
                    contracts[name] = m.group(0)
        elif "Not for" not in desc:
            fail(f"{rel}: description lacks a 'Not for …' boundary")
        if LOCAL_PATH_RE.search(path.read_text(encoding="utf-8")):
            fail(f"{rel}: contains an absolute local path")
    if contracts and len(set(contracts.values())) != 1:
        fail("BOARD-CONTRACT blocks differ between advisors: " + ", ".join(sorted(contracts)))
    elif contracts:
        ok(f"BOARD-CONTRACT identical across {len(contracts)} advisors")
    ok(f"{len(agents)} agent definitions parsed")
    return agents


def check_skills() -> list[str]:
    """Validate every ``skills/*/SKILL.md`` and return the skill names."""
    names = []
    for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
        rel = path.relative_to(ROOT)
        try:
            fm, body = parse_frontmatter(path)
        except ValueError as exc:
            fail(f"{rel}: {exc}")
            continue
        names.append(fm.get("name", ""))
        if fm.get("name") != path.parent.name:
            fail(f"{rel}: name does not match directory")
        if not fm.get("description"):
            fail(f"{rel}: description missing")
        if LOCAL_PATH_RE.search(body):
            fail(f"{rel}: contains an absolute local path")
    ok(f"{len(names)} skill definition(s) parsed")
    return names


def check_board_wiring(agents: dict[str, dict[str, str]]) -> None:
    """Ensure the /board skill references exactly the existing board agents."""
    skill = (ROOT / "skills/board/SKILL.md").read_text(encoding="utf-8")
    referenced = set(re.findall(r"`(board-[a-z-]+)`", skill))
    missing = referenced - set(agents)
    if missing:
        fail(f"skills/board/SKILL.md references unknown agents {sorted(missing)}")
    unused = {a for a in agents if a.startswith(BOARD_PREFIX)} - referenced
    if unused:
        fail(f"board agents not referenced by the skill: {sorted(unused)}")
    if not missing and not unused:
        ok(f"/board skill wires all {len(referenced)} board agents")


def check_manifests() -> str:
    """Validate the plugin and marketplace manifests.

    Returns:
        The SemVer version from ``.claude-plugin/plugin.json``, or an empty
        string if the manifests cannot be read.
    """
    version = ""
    try:
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"plugin manifests: {exc}")
        return version
    version = plugin.get("version", "")
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        fail(f"plugin.json: version '{version}' is not SemVer")
    names = [p.get("name") for p in market.get("plugins", [])]
    if plugin.get("name") not in names:
        fail("marketplace.json does not list the plugin by its plugin.json name")
    if plugin.get("license") != "Apache-2.0":
        fail("plugin.json: license must be Apache-2.0")
    ok(f"plugin manifests valid (cairn {version})")
    return version


def check_versions(version: str) -> None:
    """Check that CHANGELOG, CITATION.cff and the README badge match ``version``."""
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    m = re.search(r"^## \[(\d+\.\d+\.\d+)\]", changelog, re.M)
    if not m:
        fail("CHANGELOG.md: no released version heading found")
    elif m.group(1) != version:
        fail(f"CHANGELOG.md latest version {m.group(1)} != plugin.json {version}")
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    cm = re.search(r'^version:\s*"?([\d.]+)"?', citation, re.M)
    if not cm or cm.group(1) != version:
        fail("CITATION.cff version does not match plugin.json")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if f"badge/version-{version}-" not in readme:
        fail(f"README.md: version badge does not show {version}")
    if not failures or m:
        ok("CHANGELOG, CITATION, README badge and plugin.json agree on the version")


def check_catalog(agents: dict[str, dict[str, str]]) -> None:
    """Ensure README.md and docs/catalog.md link every agent definition."""
    for doc in ("README.md", "docs/catalog.md"):
        text = (ROOT / doc).read_text(encoding="utf-8")
        missing = [a for a in agents if f"agents/{a}.md" not in text]
        if missing:
            fail(f"{doc}: agents not listed: {missing}")
    ok("README and docs/catalog.md list every agent")


def _header(path: Path, text: str) -> str:
    """Return the region where the SPDX header must appear.

    For Markdown files with YAML frontmatter (agents, skills) that is the
    start of the body directly after the closing ``---``; for every other
    file it is the start of the file, after an optional shebang.
    """
    if path.suffix == ".md" and text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            text = text[end + 5:]
    lines = text.splitlines()
    if lines and lines[0].startswith("#!"):
        lines = lines[1:]
    return "\n".join(lines[:SPDX_HEADER_LINES])


def check_spdx() -> None:
    """Require SPDX copyright and license headers in every repository file.

    Every file that can hold a comment must start with an
    ``SPDX-FileCopyrightText`` line and ``SPDX-License-Identifier:
    Apache-2.0``; agents and skills carry it directly after the frontmatter.
    Agent files are often copied individually, so each one carries its own
    notice instead of relying on the repository LICENSE. JSON manifests,
    NOTICE and the plugin metadata must name the copyright holder, and the
    holder's name must not appear without the academic title anywhere
    except in CITATION.cff, whose person fields have no title field.
    """
    count = 0
    for path in sorted(ROOT.rglob("*")):
        rel = path.relative_to(ROOT)
        if not path.is_file() or rel.parts[0] == ".git" or path.name == ".DS_Store":
            continue
        text = path.read_text(encoding="utf-8")
        bare = BARE_HOLDER_RE.search(text)
        if bare and path.name not in ("LICENSE", "CITATION.cff"):
            fail(f"{rel}: copyright holder named without title (use '{HOLDER}')")
        if path.name in SPDX_EXEMPT or path.suffix == ".json":
            if path.name != "LICENSE" and HOLDER not in text:
                fail(f"{rel}: does not name the copyright holder '{HOLDER}'")
            continue
        count += 1
        head = _header(path, text)
        if SPDX_ID not in head or not SPDX_COPYRIGHT_RE.search(head):
            fail(f"{rel}: SPDX header missing at the top of the file")
        elif HOLDER not in head:
            fail(f"{rel}: SPDX header does not name '{HOLDER}'")
    ok(f"{count} files carry SPDX headers naming {HOLDER}")


def check_links() -> None:
    """Resolve every relative Markdown link outside fenced code blocks."""
    count = 0
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
        for target in LINK_RE.findall(text):
            if re.match(r"^(https?:|mailto:|#)", target):
                continue
            file_part = target.split("#", 1)[0]
            if not file_part:
                continue
            count += 1
            if not (path.parent / file_part).resolve().exists():
                fail(f"{path.relative_to(ROOT)}: broken link -> {target}")
    ok(f"{count} relative Markdown links checked")


def main() -> int:
    """Run all checks, print a report and return the process exit status."""
    quiet = "--quiet" in sys.argv
    agents = check_agents()
    check_skills()
    check_board_wiring(agents)
    version = check_manifests()
    check_versions(version)
    check_catalog(agents)
    check_spdx()
    check_links()
    if not quiet:
        for p in passes:
            print(f"PASS  {p}")
    for f in failures:
        print(f"FAIL  {f}")
    print(f"\n{'OK' if not failures else 'FAILED'}: {len(failures)} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

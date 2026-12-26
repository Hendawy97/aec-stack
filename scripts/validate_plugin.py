#!/usr/bin/env python3
"""Validate the thin aec-stack plugin structure, manifests, skills, and leak-free content."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_JSON_FILES = [
    ".cursor-plugin/plugin.json",
    "plugin.json",
    ".claude-plugin/plugin.json",
    ".mcp.json",
    "mcp-config.example.json",
    ".cursor-plugin/marketplace.json",
    ".claude-plugin/marketplace.json",
]

REQUIRED_SKILLS = [
    "aec-mode",
    "principle-evidence-by-element-id",
    "principle-exception-never-guess",
    "principle-preview-and-single-undo",
    "before-issue",
    "takeoff-check",
    "setup-aec",
]

FORBIDDEN_STRINGS = [
    "outlier_multiplier",
    "naming_regex",
    "max_critical_warnings",
    "median",
    "def check_",
    "import statistics",
    "re.compile",
]

REQUIRED_README_SECTIONS = [
    "Cursor",
    "Claude Code",
    "Claude Desktop",
    "ChatGPT",
    "Firm Pack waitlist",
]

LIVE_MCP_URL = "https://aec-stack-engine.vercel.app/mcp"

EXCLUDED_DIRS = {".git", ".venv", "__pycache__"}


def iter_repo_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in EXCLUDED_DIRS)
        for filename in sorted(filenames):
            files.append(Path(dirpath) / filename)
    return files


def parse_frontmatter(text: str) -> dict[str, str] | None:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None

    data: dict[str, str] = {}
    for line in lines[1:end_idx]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or ":" not in stripped:
            continue
        key, raw_val = stripped.split(":", 1)
        val = raw_val.strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in {"'", '"'}:
            val = val[1:-1]
        data[key.strip()] = val
    return data


def validate(root: Path) -> list[str]:
    failures: list[str] = []
    all_files = iter_repo_files(root)

    # 1. All JSON files parse (and required JSON configs exist).
    for req_json in REQUIRED_JSON_FILES:
        if not (root / req_json).is_file():
            failures.append(f"Missing required JSON file: {req_json}")

    json_files = [p for p in all_files if p.suffix.lower() == ".json"]
    if not json_files:
        failures.append("No JSON files found in repository")
    for jf in json_files:
        rel = jf.relative_to(root).as_posix()
        try:
            json.loads(jf.read_text(encoding="utf-8"))
        except Exception as exc:
            failures.append(f"Invalid JSON in {rel}: {exc}")

    # 2. Every skills/*/SKILL.md has frontmatter with name == folder and non-empty description.
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        failures.append("Missing skills/ directory")
    else:
        for child in sorted(skills_dir.iterdir()):
            if not child.is_dir() or child.name in EXCLUDED_DIRS:
                continue
            skill_md = child / "SKILL.md"
            rel = skill_md.relative_to(root).as_posix()
            if not skill_md.is_file():
                failures.append(f"Skill folder missing SKILL.md: skills/{child.name}")
                continue
            fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
            if fm is None:
                failures.append(f"Missing or malformed YAML frontmatter in {rel}")
                continue
            if fm.get("name") != child.name:
                failures.append(
                    f"Frontmatter name mismatch in {rel}: expected '{child.name}', got '{fm.get('name')}'"
                )
            if not fm.get("description", "").strip():
                failures.append(f"Empty or missing frontmatter description in {rel}")

    # 3. Required skills exist (the 7 required skills).
    for skill_name in REQUIRED_SKILLS:
        skill_path = root / "skills" / skill_name / "SKILL.md"
        if not skill_path.is_file():
            failures.append(f"Missing required skill: skills/{skill_name}/SKILL.md")

    # 4. No leaked engine logic (.py files other than scripts/validate_plugin.py, or forbidden strings in md/json).
    for file_path in all_files:
        rel = file_path.relative_to(root).as_posix()
        suffix = file_path.suffix.lower()
        if suffix == ".py" and rel != "scripts/validate_plugin.py":
            failures.append(f"Disallowed Python file found: {rel}")
        if suffix in {".md", ".json"}:
            content = file_path.read_text(encoding="utf-8")
            content_lower = content.lower()
            for token in FORBIDDEN_STRINGS:
                # Engine report output in examples/ legitimately mentions the category median.
                if token == "median" and rel.startswith("examples/"):
                    continue
                if token.lower() in content_lower:
                    failures.append(f"Leaked engine logic '{token}' found in {rel}")

    # 5. .mcp.json and mcp-config.example.json point at the live engine URL, need no API key, and contain no literal secret.
    for mcp_rel in (".mcp.json", "mcp-config.example.json"):
        mcp_path = root / mcp_rel
        if not mcp_path.is_file():
            failures.append(f"Missing {mcp_rel}")
            continue
        mcp_text = mcp_path.read_text(encoding="utf-8")
        try:
            servers = json.loads(mcp_text).get("mcpServers", {})
            url = servers.get("aec-stack", {}).get("url")
        except Exception:
            url = None
        if url != LIVE_MCP_URL:
            failures.append(f"{mcp_rel} must point aec-stack at {LIVE_MCP_URL}")
        if "YOUR-ENGINE-HOST" in mcp_text or "${AEC_STACK_MCP_URL}" in mcp_text:
            failures.append(f"{mcp_rel} still contains a placeholder engine URL")
        if re.search(r"Bearer\s+(?!\$\{[A-Za-z0-9_]+\})[A-Za-z0-9._\-+/=]{12,}", mcp_text):
            failures.append(f"{mcp_rel} contains a literal Bearer secret token")

    # 5b. Marketplace manifests for Cursor and Claude Code.
    for mk_rel in (".cursor-plugin/marketplace.json", ".claude-plugin/marketplace.json"):
        mk_path = root / mk_rel
        if not mk_path.is_file():
            failures.append(f"Missing {mk_rel}")
            continue
        try:
            mk = json.loads(mk_path.read_text(encoding="utf-8"))
        except Exception:
            continue
        if mk.get("name") != "aec-stack":
            failures.append(f"{mk_rel} name must be 'aec-stack'")
        if not isinstance(mk.get("owner"), dict) or not mk["owner"].get("name"):
            failures.append(f"{mk_rel} must have owner.name")
        plugins = mk.get("plugins")
        if not isinstance(plugins, list) or not any(
            isinstance(p, dict) and p.get("name") == "aec-stack" and p.get("source") == "." for p in plugins
        ):
            failures.append(f"{mk_rel} must list plugin aec-stack with source '.'")

    # 6. LICENSE contains "GNU AFFERO GENERAL PUBLIC LICENSE".
    license_path = root / "LICENSE"
    if not license_path.is_file():
        failures.append("Missing LICENSE file")
    else:
        license_text = license_path.read_text(encoding="utf-8")
        if "GNU AFFERO GENERAL PUBLIC LICENSE" not in license_text:
            failures.append('LICENSE must contain "GNU AFFERO GENERAL PUBLIC LICENSE"')

    # 7. README contains sections for Cursor, Claude Code, Claude Desktop, ChatGPT, and "Firm Pack waitlist".
    readme_path = root / "README.md"
    if not readme_path.is_file():
        failures.append("Missing README.md")
    else:
        readme_text = readme_path.read_text(encoding="utf-8")
        headings = [
            line.lstrip("#").strip()
            for line in readme_text.splitlines()
            if line.lstrip().startswith("#")
        ]
        for section in REQUIRED_README_SECTIONS:
            if not any(section in heading for heading in headings):
                failures.append(f'README.md missing section heading for "{section}"')

    return failures


def main() -> int:
    failures = validate(ROOT)
    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())

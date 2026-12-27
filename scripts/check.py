#!/usr/bin/env python3
"""Check that every skill in this repo can be installed, found and trusted.

  python3 scripts/check.py                     check the working tree
  python3 scripts/check.py --release           also fail on OWNER placeholders
  python3 scripts/check.py --base origin/main  also require a version bump when skills change

Each rule guards against a failure that another public skill repo has already had.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

SPEC_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
LINK = re.compile(r"\]\((?!https?://|mailto:|#)([^)\s]+)\)")
TRIGGER = re.compile(r"\buse\b.*\b(when|for)\b", re.IGNORECASE | re.DOTALL)
MIN_FIRE, MIN_QUIET = 3, 3


def check_frontmatter(folder: Path, text: str) -> list[str]:
    """Installers skip a skill without a message when its YAML is invalid."""
    match = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
    if not match:
        return ["no frontmatter block on line 1"]
    try:
        meta = yaml.safe_load(match[1])
    except yaml.YAMLError as exc:
        return [f"frontmatter is not valid YAML: {str(exc).splitlines()[0]}"]
    if not isinstance(meta, dict):
        return ["frontmatter is not a set of keys and values"]
    errors = []
    if extra := set(meta) - SPEC_KEYS:
        errors.append(f"keys outside the Agent Skills spec: {', '.join(sorted(map(str, extra)))}")
    name, description = meta.get("name"), meta.get("description")
    if not isinstance(name, str) or len(name) > 64 or not NAME.fullmatch(name):
        errors.append("name must be 1 to 64 lowercase letters, digits and single hyphens")
    elif name != folder.name:
        errors.append(f"name '{name}' does not match the folder name")
    if not isinstance(description, str) or not 1 <= len(description) <= 1024:
        errors.append("description must be 1 to 1024 characters")
    elif not TRIGGER.search(description):
        errors.append("description does not say when to use the skill")
    return errors


def check_files(folder: Path) -> list[str]:
    """One-skill installs copy only this folder, so nothing may point outside it."""
    errors = []
    for path in sorted(folder.rglob("*")):
        where = path.relative_to(folder)
        if path.is_symlink():
            errors.append(f"{where} is a symlink. Some installers drop symlinks")
        elif path.suffix == ".md":
            for target in LINK.findall(path.read_text(encoding="utf-8")):
                resolved = (path.parent / target.split("#")[0]).resolve()
                if not resolved.is_relative_to(folder.resolve()):
                    errors.append(f"{where} links outside the skill: {target}")
                elif not resolved.exists():
                    errors.append(f"{where} has a dead link: {target}")
    return errors


def check_codex(folder: Path) -> list[str]:
    """Codex reads agents/openai.yaml for the name, blurb, icon and starter prompt."""
    path = folder / "agents" / "openai.yaml"
    if not path.exists():
        return []
    try:
        ui = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("interface", {})
    except (yaml.YAMLError, AttributeError):
        return ["agents/openai.yaml is not valid"]
    errors = []
    if f"${folder.name}" not in ui.get("default_prompt", ""):
        errors.append(f"agents/openai.yaml default_prompt does not mention ${folder.name}")
    for key in ("icon_small", "icon_large"):
        if key in ui and not (folder / ui[key]).is_file():
            errors.append(f"agents/openai.yaml {key} does not exist: {ui[key]}")
    return errors


def check_catalog(root: Path, names: set[str]) -> list[str]:
    """The README, the routing cases and the manifests must agree with skills/."""
    errors = []
    listed = set(re.findall(r"\]\(skills/([^/)]+)/SKILL\.md\)", (root / "README.md").read_text(encoding="utf-8")))
    errors += [f"README.md does not link skills/{n}/SKILL.md" for n in sorted(names - listed)]
    errors += [f"README.md links a skill that does not exist: {n}" for n in sorted(listed - names)]

    cases = json.loads((root / "evals" / "routing.json").read_text(encoding="utf-8"))
    for case in cases:
        if case["skill"] is not None and case["skill"] not in names:
            errors.append(f"evals/routing.json names an unknown skill: {case['skill']}")
    for name in sorted(names):
        if sum(case["skill"] == name for case in cases) < MIN_FIRE:
            errors.append(f"evals/routing.json needs {MIN_FIRE} prompts for {name}")
    if sum(case["skill"] is None for case in cases) < MIN_QUIET:
        errors.append(f"evals/routing.json needs {MIN_QUIET} prompts that load no skill")

    plugin = json.loads((root / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    market = json.loads((root / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    entry = market["plugins"][0]
    if entry["name"] != plugin["name"]:
        errors.append("plugin name differs between plugin.json and marketplace.json")
    if "version" in entry:
        errors.append("keep the version in plugin.json only")
    if not re.fullmatch(r"\d+\.\d+\.\d+", plugin.get("version", "")):
        errors.append("plugin.json needs a version such as 1.2.3")
    return errors


def check_version_bump(root: Path, base: str) -> list[str]:
    """Plugin users keep the old copy until the version changes."""
    def git(*args: str) -> str:
        return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=True).stdout

    if not git("diff", "--name-only", f"{base}...HEAD", "--", "skills").strip():
        return []
    old = json.loads(git("show", f"{base}:.claude-plugin/plugin.json"))["version"]
    new = json.loads((root / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
    if tuple(map(int, new.split("."))) > tuple(map(int, old.split("."))):
        return []
    return [f"skills/ changed but the version did not go up from {old}"]


def check(root: Path, base: str | None = None, release: bool = False) -> list[str]:
    errors, names = [], set()
    for path in sorted((root / "skills").rglob("SKILL.md")):
        folder = path.parent
        if folder.parent != root / "skills":
            errors.append(f"{path.relative_to(root)}: put every skill at skills/<name>/SKILL.md")
            continue
        names.add(folder.name)
        text = path.read_text(encoding="utf-8")
        found = check_frontmatter(folder, text) + check_files(folder) + check_codex(folder)
        if text.count("\n") >= 500:
            found.append("SKILL.md has 500 lines or more. Move detail to references/")
        errors += [f"skills/{folder.name}: {message}" for message in found]
    if not names:
        errors.append("no skills found")
    errors += check_catalog(root, names)
    if base:
        errors += check_version_bump(root, base)
    if release:
        for file in ("README.md", "LICENSE", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
            if re.search(r"\bOWNER\b", (root / file).read_text(encoding="utf-8")):
                errors.append(f"{file} still has the OWNER placeholder")
    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--base", help="git ref to compare with, for the version rule")
    parser.add_argument("--release", action="store_true", help="fail on OWNER placeholders")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    errors = check(root, args.base, args.release)
    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    if errors:
        sys.exit(1)
    print("All checks pass.")


if __name__ == "__main__":
    main()

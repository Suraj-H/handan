"""Break a copy of the repo in one way at a time. The check must report each break."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from check import check  # noqa: E402

SKILL = "skills/bayes-theorem/SKILL.md"
OPENAI = "skills/bayes-theorem/agents/openai.yaml"


def edit(root: Path, file: str, old: str, new: str) -> None:
    path = root / file
    text = path.read_text(encoding="utf-8")
    assert old in text, f"{file} no longer contains {old!r}"
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def add_symlink(root: Path) -> None:
    (root / "skills/bayes-theorem/shared.md").symlink_to("../../README.md")


def nest_skill(root: Path) -> None:
    (root / "skills/drafts").mkdir()
    shutil.move(root / "skills/bayes-theorem", root / "skills/drafts/bayes-theorem")


def drop_routing(root: Path) -> None:
    path = root / "evals/routing.json"
    path.write_text(json.dumps([c for c in json.loads(path.read_text()) if c["skill"] != "bayes-theorem"]))


BREAKS = {
    "not valid YAML": lambda r: edit(r, SKILL, 'description: "Use', 'description: Note: "Use'),
    "outside the Agent Skills spec": lambda r: edit(r, SKILL, "---\n", "---\nmodel: opus\n"),
    "does not match the folder": lambda r: edit(r, SKILL, "name: bayes-theorem", "name: bayes-theorems"),
    "1 to 1024 characters": lambda r: edit(r, SKILL, 'description: "Use', 'description: "' + "x" * 1100),
    "dead link": lambda r: edit(r, SKILL, "references/cases.md", "references/gone.md"),
    "links outside the skill": lambda r: edit(r, SKILL, "references/cases.md", "../../README.md"),
    "is a symlink": add_symlink,
    "put every skill at": nest_skill,
    "500 lines or more": lambda r: edit(r, SKILL, "# Bayes’ Theorem", "# Bayes’ Theorem" + "\n" * 500),
    "default_prompt does not mention": lambda r: edit(r, OPENAI, "$bayes-theorem", "it"),
    "icon_small does not exist": lambda r: edit(r, OPENAI, 'icon_small: "assets/icon.svg"', 'icon_small: "assets/missing.svg"'),
    "README.md does not link": lambda r: edit(r, "README.md", "(skills/bayes-theorem/SKILL.md)", "(#)"),
    "routing.json needs 3 prompts for bayes-theorem": drop_routing,
    "version in plugin.json only": lambda r: edit(r, ".claude-plugin/marketplace.json", '"source"', '"version": "9.9.9", "source"'),
}


class CheckTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repo"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def test_repo_is_clean(self) -> None:
        self.assertEqual(check(self.root), [])

    def test_each_break_is_reported(self) -> None:
        for expected, break_repo in BREAKS.items():
            with self.subTest(expected):
                self.setUp()
                break_repo(self.root)
                self.assertTrue(any(expected in e for e in check(self.root)), check(self.root))

    def test_skill_change_needs_a_version_bump(self) -> None:
        def git(*args: str) -> None:
            subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@example.com",
                            *args], check=True, capture_output=True)

        git("init", "-b", "main")
        git("add", "-A")
        git("commit", "-m", "base")
        git("checkout", "-b", "change")
        edit(self.root, SKILL, "# Bayes’ Theorem", "# Bayes’ theorem")
        git("commit", "-am", "edit")
        self.assertTrue(any("version did not go up" in e for e in check(self.root, base="main")))
        plugin = self.root / ".claude-plugin/plugin.json"
        plugin.write_text(json.dumps(json.loads(plugin.read_text()) | {"version": "99.0.0"}))
        git("commit", "-am", "bump")
        self.assertEqual(check(self.root, base="main"), [])


if __name__ == "__main__":
    unittest.main()

"""The game script must give the numbers that the skill's model page shows."""

import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "skills/tit-for-tat/scripts/replay.py"


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)


def moves(output: str, rule: str) -> list[str]:
    return [line.split()[2] for line in output.splitlines() if line.startswith(f"{rule} ") and line.split()[1].isdigit()]


class ReplayTest(unittest.TestCase):
    def test_cost_table(self) -> None:
        for args, strict, forgiving in (
            ((), "A=30 B=30", "A=30 B=30"),
            (("--rounds", "5", "--flip-b", "2"), "A=13 B=13", "A=12 B=17"),
            (("--flip-b", "2"), "A=23 B=28", "A=27 B=32"),
            (("--opponent", "defect"), "A=9 B=14", "A=8 B=18"),
        ):
            out = run(*args).stdout
            self.assertIn(f"strict  {strict} ", out)
            self.assertIn(f"forgive-once  {forgiving} ", out)

    def test_move_tables(self) -> None:
        one = run("--rounds", "5", "--flip-b", "2", "--trace").stdout
        self.assertEqual(moves(one, "strict"), ["CC", "CD", "DC", "CD", "DC"])
        self.assertEqual(moves(one, "forgive-once"), ["CC", "CD", "CC", "CC", "CC"])
        both = run("--rounds", "5", "--flip-a", "2", "--flip-b", "2", "--trace").stdout
        self.assertEqual(moves(both, "strict"), ["CC", "DD", "DD", "DD", "DD"])
        self.assertEqual(moves(both, "forgive-once"), ["CC", "DD", "CD", "DC", "CD"])

    def test_bad_input_fails(self) -> None:
        for args in (("--rounds", "0"), ("--flip-b", "11"), ("--payoffs", "1", "2", "3", "4")):
            self.assertNotEqual(run(*args).returncode, 0)


if __name__ == "__main__":
    unittest.main()

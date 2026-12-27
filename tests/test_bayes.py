"""The calculator must give the numbers that the skill's worked cases show."""

import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "skills/bayes-theorem/scripts/bayes.py"


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)


class BayesTest(unittest.TestCase):
    def test_release_alert_case(self) -> None:
        out = run("--prior", "1%", "--signal", "alarm", "90%", "5%", "--loss", "1", "4", "--check", "80%", "20%", "0.05").stdout
        for number in ("P(H) 15.38462%", "below threshold 20%", "equality 1.375", "P(H) 42.10526%",
                       "P(H) 4.347826%", "including cost 0.3423077", "check cost 0.3230769"):
            self.assertIn(number, out)

    def test_other_cases(self) -> None:
        for prior, if_h, if_other, answer in (("1%", "90%", "10%", "8.333333%"), ("40%", "33%", "30%", "42.30769%"),
                                              ("3%", "80%", "8%", "23.62205%")):
            self.assertIn(f"P(H) {answer}", run("--prior", prior, "--signal", "e", if_h, if_other).stdout)

    def test_bad_input_fails(self) -> None:
        self.assertNotEqual(run("--prior", "150%").returncode, 0)
        self.assertNotEqual(run("--prior", "1%", "--signal", "page", "90%", "5%", "--then", "Page", "90%", "5%").returncode, 0)


if __name__ == "__main__":
    unittest.main()

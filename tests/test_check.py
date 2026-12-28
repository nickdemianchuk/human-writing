import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "skills/write/scripts"))
from check import check  # noqa: E402


def rules(text):
    return {(level, name) for _, level, name, _ in check(text)}


class CheckTest(unittest.TestCase):
    def test_flags_habits(self):
        cases = {
            "It opened in 1989, highlighting its value.": "tacked-on analysis",
            "The hall serves as a venue.": "avoids is/has",
            "It's not a tool, it's a movement.": "negative parallelism",
            "It is not just a car but a way of life.": "negative parallelism",
            "Experts argue it will fail.": "vague authority",
            "He is associated with the orchestra.": "vague connection",
            "Despite these challenges, it grew.": "challenges formula",
            "The rule is a testament to patience.": "inflated significance",
            "In conclusion, buy it.": "closing summary",
            "- **Speed:** it is fast": "bold-label bullet",
            "## \U0001F680 Launch": "emoji as formatting",
            "One \u2014 two \u2014 three \u2014 four.": "em dash density",
        }
        for text, name in cases.items():
            with self.subTest(text):
                self.assertIn(("warn", name), rules(text))

    def test_leftovers_are_errors(self):
        for text in ("Certainly! See below.", "Dear [Your Name],", "Seen 2026-XX-XX.",
                     "https://a.org/?utm_source=chatgpt.com", "x contentReference[oaicite:1]",
                     "You\u2019re absolutely right."):
            with self.subTest(text):
                self.assertIn("ERROR", {level for level, _ in rules(text)})

    def test_plain_prose_is_clean(self):
        self.assertEqual(check(
            "The mill was built in 1841. It has two wheels, and the larger one still turns.\n"
            "She was the first to run it \u2014 her father had only ever rented it out.\n"
            "See [add a page](docs/add.md) for the steps. Of course, it rained.\n"), [])

    def test_ignores_code_and_keeps_line_numbers(self):
        text = "---\nname: robust\n---\n```\ndelve\n```\n`crucial`\nWe delve.\n"
        self.assertEqual([(8, "warn", "AI vocabulary", "delve")], check(text))


if __name__ == "__main__":
    unittest.main()

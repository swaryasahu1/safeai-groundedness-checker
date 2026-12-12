import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from groundedness_checker import check_answer, split_claims


class CheckerTests(unittest.TestCase):
    def test_splits_multiple_claims(self):
        self.assertEqual(split_claims("First claim. Second claim?"), ["First claim.", "Second claim?"])

    def test_finds_supported_claim(self):
        result = check_answer("Staff need manager approval.", "Staff need manager approval.")[0]
        self.assertEqual(result["verdict"], "SUPPORTED")

    def test_marks_unmatched_claim_unsupported(self):
        result = check_answer("Employees need approval.", "The moon is made of green cheese.")[0]
        self.assertEqual(result["verdict"], "UNSUPPORTED")

    def test_marks_mixed_claim_partly_supported(self):
        result = check_answer(
            "Employees may work remotely with approval.",
            "Employees may work remotely and receive a free car.",
        )[0]
        self.assertEqual(result["verdict"], "PARTLY_SUPPORTED")
        self.assertTrue(result["explanation"])


if __name__ == "__main__":
    unittest.main()

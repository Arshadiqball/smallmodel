import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import blindpair

class BlindPairTests(unittest.TestCase):
    def test_presentation_hides_names(self):
        shown = blindpair.present("short", "very very long")
        self.assertTrue(shown["names_hidden"])
        self.assertNotIn("winner", shown)

    def test_choice_reveals_winner(self):
        result = blindpair.choose("left", {"left": "local", "right": "cloud"})
        self.assertEqual(result["winner"], "local")
        self.assertEqual(result["revealed"]["right"], "cloud")

    def test_identical_outputs_rejected(self):
        with self.assertRaises(ValueError):
            blindpair.present("same", "same")

    def test_bad_side_rejected(self):
        with self.assertRaises(ValueError):
            blindpair.choose("middle", {"left": "a", "right": "b"})

if __name__ == "__main__":
    unittest.main()

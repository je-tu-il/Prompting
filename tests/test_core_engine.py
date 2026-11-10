import unittest
from core_engine import calculate_teleprompter_metrics

class TestPrompting(unittest.TestCase):
    def test_metrics(self):
        txt = "Bonjour a tous bienvenue dans cette session d enregistrement de notre podcast studio."
        res = calculate_teleprompter_metrics(txt, 130)
        self.assertGreater(res["word_count"], 10)
        self.assertGreater(res["estimated_duration_sec"], 0)

if __name__ == "__main__":
    unittest.main()

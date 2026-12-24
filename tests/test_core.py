import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import unittest
from iso27001_soa.core import analyze, theme_of

class TestSoa(unittest.TestCase):
    def test_theme(self):
        self.assertEqual(theme_of("A.8.13"), "Technological")
        self.assertEqual(theme_of("A.6.3"), "People")
    def test_coverage_and_gaps(self):
        r = analyze({"controls":[
            {"id":"A.5.1","applicable":True,"status":"implemented","justification":"x"},
            {"id":"A.8.13","applicable":True,"status":"partial","justification":"x"},
            {"id":"A.8.30","applicable":False,"status":"not_implemented","justification":""}]})
        self.assertEqual(r["coverage_percent"], 75.0)
        self.assertEqual(r["implementation_gaps"], ["A.8.13"])
        self.assertEqual(r["unjustified_exclusions"], ["A.8.30"])
        self.assertFalse(r["soa_ready"])
    def test_ready(self):
        r = analyze({"controls":[{"id":"A.5.1","applicable":True,"status":"implemented","justification":"x"}]})
        self.assertTrue(r["soa_ready"])
        self.assertEqual(r["coverage_percent"], 100.0)
if __name__ == "__main__":
    unittest.main()

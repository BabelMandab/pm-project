import unittest

from analytics.analyze_experiment import rate, test_proportions


class ExperimentAnalysisTests(unittest.TestCase):
    def test_rate_handles_empty_denominator(self):
        self.assertEqual(rate(0, 0), 0.0)

    def test_rate_rejects_invalid_counts(self):
        with self.assertRaises(ValueError):
            rate(11, 10)
        with self.assertRaises(ValueError):
            rate(-1, 10)
        with self.assertRaises(ValueError):
            rate(0, -1)

    def test_two_proportion_test_requires_both_variants(self):
        with self.assertRaisesRegex(ValueError, "at least one observation"):
            test_proportions(0, 0, 5, 10)

    def test_two_proportion_test_rejects_successes_above_sample_size(self):
        with self.assertRaisesRegex(ValueError, "Successes"):
            test_proportions(11, 10, 5, 10)

    def test_two_proportion_test_detects_clear_difference(self):
        result = test_proportions(100, 400, 140, 400)
        self.assertGreater(result["absolute_uplift"], 0)
        self.assertLess(result["p_value"], 0.05)
        self.assertTrue(result["significant_at_005"])

    def test_two_proportion_test_does_not_invent_difference(self):
        result = test_proportions(100, 400, 100, 400)
        self.assertEqual(result["absolute_uplift"], 0)
        self.assertGreater(result["p_value"], 0.99)


if __name__ == "__main__":
    unittest.main()

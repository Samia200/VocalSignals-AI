import unittest

import numpy as np

from src.feature_extraction import extract_features
from src.signal_analysis import calculate_signal_statistics
from src.signal_generator import generate_dataset, generate_signal


class SignalProcessingTests(unittest.TestCase):
    def test_dataset_is_reproducible_and_balanced(self):
        first = generate_dataset(recordings_per_class=1, duration=1, seed=7)
        second = generate_dataset(recordings_per_class=1, duration=1, seed=7)

        self.assertTrue(first.equals(second))
        self.assertEqual(first["recording_id"].nunique(), 3)
        self.assertEqual(len(first), 3_000)
        self.assertTrue(np.isfinite(first["signal"].to_numpy()).all())

    def test_invalid_generation_parameters_are_rejected(self):
        for duration in (0, -1, float("nan"), float("inf")):
            with self.subTest(duration=duration), self.assertRaises(ValueError):
                generate_signal("Rest", duration=duration)

        for recordings_per_class in (0, -1, 1.5, True):
            with self.subTest(recordings_per_class=recordings_per_class):
                with self.assertRaises(ValueError):
                    generate_dataset(recordings_per_class=recordings_per_class)

        for duration in (0, float("nan"), float("inf")):
            with self.subTest(dataset_duration=duration), self.assertRaises(ValueError):
                generate_dataset(duration=duration)

        with self.assertRaises(ValueError):
            generate_dataset(recordings_per_class=1_000, duration=10)

    def test_feature_extraction_and_statistics(self):
        signal = np.array([-1.0, 0.0, 1.0])

        self.assertAlmostEqual(extract_features(signal)["RMS"], np.sqrt(2 / 3))
        self.assertEqual(calculate_signal_statistics(signal)["Maximum"], 1.0)

    def test_empty_or_non_finite_signals_are_rejected(self):
        for invalid_signal in ([], [1.0, float("nan")], [[1.0, 2.0]]):
            with self.subTest(invalid_signal=invalid_signal):
                with self.assertRaises(ValueError):
                    extract_features(invalid_signal)
                with self.assertRaises(ValueError):
                    calculate_signal_statistics(invalid_signal)


if __name__ == "__main__":
    unittest.main()
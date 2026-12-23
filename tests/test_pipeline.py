import os
import tempfile
import unittest

import numpy as np

_output = tempfile.TemporaryDirectory()
os.environ["KSPHM_OUT_DIR"] = _output.name
import pipeline as p


class TestPipeline(unittest.TestCase):
    def test_exact_prediction(self):
        self.assertEqual(p.score_fn(1000, 1000), 1)

    def test_asymmetric_penalty(self):
        self.assertAlmostEqual(p.score_fn(1000, 1200), 0.5)
        self.assertAlmostEqual(p.score_fn(1000, 500), 0.5)
        self.assertGreater(p.score_fn(1000, 800), p.score_fn(1000, 1200))

    def test_invalid_anchors(self):
        for val in (None, np.nan, -1, 0, 200000):
            self.assertIsNone(p.clean_anchor(val))

    def test_quantile(self):
        self.assertEqual(p.weighted_quantile([8, 2, 5, np.nan], [1, 1, 3, 9], 0.5), 5)
        self.assertTrue(np.isnan(p.weighted_quantile([8], [0], 0.5)))

    def test_state(self):
        self.assertEqual(p.classify_health_state(.95, 1.5, .02, {}), "late")
        self.assertEqual(p.classify_health_state(.22, 1, 0, {}), "stable")

    def test_signal_features(self):
        t = np.arange(25600) / 25600
        x = np.sin(2 * np.pi * 100 * t)
        row = p.extract_file_feat(np.column_stack([x, 2*x, x, x]), 700)
        self.assertAlmostEqual(row["CH1_rms"], 2 ** -0.5, places=5)
        self.assertAlmostEqual(row["CH2_rms"], 2 * row["CH1_rms"], places=5)

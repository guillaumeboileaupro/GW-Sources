# SPDX-License-Identifier: GPL-3.0-only
import unittest
from gw_sources.background import power_law_omega


class BackgroundTests(unittest.TestCase):
    def test_normalization_and_compact_binary_slope(self):
        self.assertAlmostEqual(power_law_omega(25,25,2e-9,2/3)/2e-9,1)
        self.assertAlmostEqual(power_law_omega(8,1,2,2/3),8)
        self.assertEqual(power_law_omega(1,1,0,2/3),0)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            power_law_omega(1,0,1,2/3)

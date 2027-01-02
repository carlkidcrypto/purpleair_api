#!/usr/bin/env python3

"""
Copyright 2024 carlkidcrypto, All rights reserved.
"""

import unittest
import sys

sys.path.append("../")

from purpleair_api.PurpleAirAQI import (
    AQI_COLOR_SCHEME_EU_EAQI,
    AQI_COLOR_SCHEME_UK_DAQI,
    AQI_COLOR_SCHEME_US_EPA,
    AQI_COLOR_SCHEMES_ALL,
    AqiCategory,
    aqi_aqandu,
    aqi_band,
    aqi_category,
    aqi_epa,
    aqi_epa_extended,
    aqi_lrapa,
    aqi_raw,
    correct_aqandu,
    correct_epa,
    correct_epa_extended,
    correct_lrapa,
    pm25_to_aqi,
)


class PurpleAirAQITest(unittest.TestCase):
    def test_pm25_to_aqi_2024_breakpoints(self):
        self.assertEqual(pm25_to_aqi(-1.0), 0)
        self.assertEqual(pm25_to_aqi(0.0), 0)
        self.assertEqual(pm25_to_aqi(9.0), 50)
        self.assertEqual(pm25_to_aqi(9.07), 50)  # truncated to 9.0
        self.assertEqual(pm25_to_aqi(9.1), 51)
        self.assertEqual(pm25_to_aqi(35.4), 100)
        self.assertEqual(pm25_to_aqi(35.5), 101)
        self.assertEqual(pm25_to_aqi(55.4), 150)
        self.assertEqual(pm25_to_aqi(125.4), 200)
        self.assertEqual(pm25_to_aqi(225.4), 300)
        self.assertEqual(pm25_to_aqi(325.4), 500)
        # Extrapolation above 325.4 ug/m^3
        self.assertGreater(pm25_to_aqi(400.0), 500)

    def test_correction_formulas_and_clamping(self):
        self.assertAlmostEqual(correct_epa(10.0, 50.0), 6.68, places=2)
        self.assertEqual(correct_epa(0.0, 100.0), 0.0)

        # Five pieces of extended EPA correction
        self.assertAlmostEqual(correct_epa_extended(20.0, 50.0), 11.92, places=2)
        self.assertAlmostEqual(correct_epa_extended(40.0, 50.0), 27.64, places=2)
        self.assertAlmostEqual(correct_epa_extended(100.0, 50.0), 80.04, places=2)
        self.assertAlmostEqual(correct_epa_extended(235.0, 50.0), 200.04245, places=4)
        self.assertAlmostEqual(correct_epa_extended(300.0, 50.0), 289.526, places=3)
        self.assertEqual(correct_epa_extended(0.0, 100.0), 0.0)

        self.assertAlmostEqual(correct_aqandu(10.0), 10.43, places=2)
        self.assertEqual(correct_aqandu(-10.0), 0.0)

        self.assertAlmostEqual(correct_lrapa(10.0), 4.34, places=2)
        self.assertEqual(correct_lrapa(0.0), 0.0)

    def test_none_tolerant_wrappers(self):
        self.assertIsNone(aqi_raw(None))
        self.assertEqual(aqi_raw(9.0), 50)

        self.assertIsNone(aqi_epa(None, 50.0))
        self.assertIsNone(aqi_epa(10.0, None))
        self.assertIsInstance(aqi_epa(10.0, 50.0), int)

        self.assertIsNone(aqi_epa_extended(None, 50.0))
        self.assertIsNone(aqi_epa_extended(10.0, None))
        self.assertIsInstance(aqi_epa_extended(100.0, 50.0), int)

        self.assertIsNone(aqi_aqandu(None))
        self.assertIsInstance(aqi_aqandu(10.0), int)

        self.assertIsNone(aqi_lrapa(None))
        self.assertIsInstance(aqi_lrapa(10.0), int)

    def test_aqi_category(self):
        self.assertEqual(aqi_category(0), AqiCategory.GOOD)
        self.assertEqual(aqi_category(50), AqiCategory.GOOD)
        self.assertEqual(aqi_category(75), AqiCategory.MODERATE)
        self.assertEqual(aqi_category(125), AqiCategory.UNHEALTHY_SENSITIVE)
        self.assertEqual(aqi_category(175), AqiCategory.UNHEALTHY)
        self.assertEqual(aqi_category(250), AqiCategory.VERY_UNHEALTHY)
        self.assertEqual(aqi_category(400), AqiCategory.HAZARDOUS)

    def test_aqi_band_schemes(self):
        self.assertEqual(
            AQI_COLOR_SCHEMES_ALL,
            (
                AQI_COLOR_SCHEME_US_EPA,
                AQI_COLOR_SCHEME_EU_EAQI,
                AQI_COLOR_SCHEME_UK_DAQI,
            ),
        )
        self.assertIsNone(aqi_band(None))
        self.assertEqual(aqi_band(-5.0), ("good", "#00e400"))
        self.assertEqual(aqi_band(9.0), ("good", "#00e400"))
        self.assertEqual(aqi_band(300.0), ("hazardous", "#7e0023"))
        self.assertEqual(
            aqi_band(10.0, scheme=AQI_COLOR_SCHEME_EU_EAQI), ("fair", "#50ccaa")
        )
        self.assertEqual(
            aqi_band(45.0, scheme=AQI_COLOR_SCHEME_UK_DAQI), ("moderate_5", "#ffcf00")
        )
        # Unknown scheme falls back to US EPA
        self.assertEqual(aqi_band(9.0, scheme="unknown_scheme"), ("good", "#00e400"))


if __name__ == "__main__":
    unittest.main()

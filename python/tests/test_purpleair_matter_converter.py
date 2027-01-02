#!/usr/bin/env python3

"""
Copyright 2023 carlkidcrypto, All rights reserved.
Tests for the Matter device converter module.
"""

import os
import sys
import unittest

# Make purpleair_api importable from the repo root.
sys.path.append("../")


from purpleair_api.PurpleAirMatterConverter import (
    EpaAqiCalculator,
    PurpleAirMatterConverter,
    MatterAirQualityRating,
    fahrenheit_to_celsius,
    pressure_psi_to_kpa,
    _safe_float,
    _safe_temperature_fahrenheit,
    _nullable_float,
    MATTER_DEVICE_TYPE_AIR_QUALITY_SENSOR,
    MATTER_CLUSTER_AIR_QUALITY_MEASUREMENT,
    MATTER_CLUSTER_TEMP_MEASUREMENT,
    MATTER_CLUSTER_HUMIDITY_MEASUREMENT,
    MATTER_CLUSTER_PRESSURE_MEASUREMENT,
)

# =============================================================================
# Fixtures
# =============================================================================

SAMPLE_RAW_SENSOR = {
    "sensor_index": 282168,
    "name": "carlkidcrypto-purpleair3",
    "latitude": 46.74113,
    "longitude": -116.99895,
    "model": "PA-I",
    "hardware": "2.0+BME280+PMSX003-A",
    "firmware_version": "7.02",
    "pm2.5": 12.3,
    "pm1.0": 5.7,
    "pm10.0": 18.4,
    "voc": 0.123,
    "humidity": 45.6,
    "temperature": 83.0,  # Fahrenheit
    "pressure": 13.247,  # PSI
}

SAMPLE_SENSOR_WRAPPED = {"sensor": SAMPLE_RAW_SENSOR}

SAMPLE_SENSOR_MISSING_FIELDS = {"sensor": {"name": "test", "pm2.5": 7.5}}


# =============================================================================
# EPA AQI Calculator Tests
# =============================================================================


class EpaAqiCalculatorTest(unittest.TestCase):
    """Tests for :class:`EpaAqiCalculator`."""

    def test_pm25_to_aqi_good(self):
        """PM2.5 = 8.0 µg/m³ → AQI in Good range (~34)."""
        aqi = EpaAqiCalculator.pm25_to_aqi(8.0)
        self.assertGreaterEqual(aqi, 0)
        self.assertLessEqual(aqi, 50)

    def test_pm25_to_aqi_moderate(self):
        """PM2.5 = 25.0 µg/m³ → AQI in Moderate range."""
        aqi = EpaAqiCalculator.pm25_to_aqi(25.0)
        self.assertGreaterEqual(aqi, 51)
        self.assertLessEqual(aqi, 100)

    def test_pm25_to_aqi_unhealthy(self):
        """PM2.5 = 80.0 µg/m³ → AQI in Unhealthy range."""
        aqi = EpaAqiCalculator.pm25_to_aqi(80.0)
        self.assertGreaterEqual(aqi, 151)
        self.assertLessEqual(aqi, 200)

    def test_pm25_to_aqi_very_unhealthy(self):
        """PM2.5 = 200.0 µg/m³ → AQI in Very Unhealthy range."""
        aqi = EpaAqiCalculator.pm25_to_aqi(200.0)
        self.assertGreaterEqual(aqi, 201)
        self.assertLessEqual(aqi, 300)

    def test_pm25_to_aqi_hazardous(self):
        """PM2.5 = 600.0 µg/m³ → linearly extrapolated above 500 (2024 EPA table)."""
        self.assertGreater(EpaAqiCalculator.pm25_to_aqi(600.0), 500)

    def test_pm25_to_aqi_at_breakpoint_very_unhealthy(self):
        """PM2.5 = 225.4 µg/m³ → AQI at top of Very Unhealthy range (300) under 2024 EPA."""
        self.assertEqual(EpaAqiCalculator.pm25_to_aqi(225.4), 300)

    def test_pm25_to_aqi_zero(self):
        """PM2.5 = 0.0 → AQI 0."""
        self.assertEqual(EpaAqiCalculator.pm25_to_aqi(0.0), 0)

    def test_pm25_to_aqi_negative_raises(self):
        """Negative PM2.5 raises ValueError."""
        with self.assertRaises(ValueError):
            EpaAqiCalculator.pm25_to_aqi(-5.0)

    def test_pm25_to_aqi_boundary_low_good(self):
        """PM2.5 = 9.0 is the exact top of Good under 2024 EPA breakpoints."""
        aqi = EpaAqiCalculator.pm25_to_aqi(9.0)
        self.assertEqual(aqi, 50)

    def test_pm25_to_aqi_boundary_high_good(self):
        """PM2.5 = 35.4 is the exact top of Moderate."""
        aqi = EpaAqiCalculator.pm25_to_aqi(35.4)
        self.assertEqual(aqi, 100)

    def test_pm25_to_aqi_gap_value(self):
        """PM2.5 = 9.07 (between 9.0 and 9.1) truncates to 9.0 per AirNow TAD -> AQI 50."""
        aqi = EpaAqiCalculator.pm25_to_aqi(9.07)
        self.assertEqual(aqi, 50)

    def test_pm25_to_aqi_usg(self):
        """PM2.5 = 45.0 µg/m³ → AQI in Unhealthy for Sensitive Groups range (101-150)."""
        aqi = EpaAqiCalculator.pm25_to_aqi(45.0)
        self.assertGreaterEqual(aqi, 101)
        self.assertLessEqual(aqi, 150)

    def test_pm25_to_aqi_hazardous_range(self):
        """PM2.5 = 300.0 µg/m³ → AQI computed via the 2024 Hazardous breakpoint (301-500)."""
        aqi = EpaAqiCalculator.pm25_to_aqi(300.0)
        self.assertGreaterEqual(aqi, 301)
        self.assertLessEqual(aqi, 500)

    def test_pm25_to_aqi_zero_width_breakpoint_returns_low_index(self):
        """A zero-width breakpoint returns the low AQI index instead of dividing by zero."""
        original_breakpoints = EpaAqiCalculator.BREAKPOINTS
        EpaAqiCalculator.BREAKPOINTS = [(10.0, 10.0, 42, 99), (11.0, 20.0, 100, 200)]
        try:
            self.assertEqual(EpaAqiCalculator.pm25_to_aqi(10.0), 42.0)
            self.assertEqual(EpaAqiCalculator.pm25_to_aqi(15.5), 150)
        finally:
            EpaAqiCalculator.BREAKPOINTS = original_breakpoints

    def test_aqi_to_epa_category_good(self):
        self.assertEqual(EpaAqiCalculator.aqi_to_epa_category(30), "Good")

    def test_aqi_to_epa_category_moderate(self):
        self.assertEqual(EpaAqiCalculator.aqi_to_epa_category(75), "Moderate")

    def test_aqi_to_epa_category_usg(self):
        self.assertEqual(
            EpaAqiCalculator.aqi_to_epa_category(125), "Unhealthy for Sensitive Groups"
        )

    def test_aqi_to_epa_category_unhealthy(self):
        self.assertEqual(EpaAqiCalculator.aqi_to_epa_category(175), "Unhealthy")

    def test_aqi_to_epa_category_very_unhealthy(self):
        self.assertEqual(EpaAqiCalculator.aqi_to_epa_category(250), "Very Unhealthy")

    def test_aqi_to_epa_category_hazardous(self):
        self.assertEqual(EpaAqiCalculator.aqi_to_epa_category(350), "Hazardous")


# =============================================================================
# Air Quality Rating Tests
# =============================================================================


class MatterAirQualityRatingTest(unittest.TestCase):
    """Tests for :class:`MatterAirQualityRating`."""

    def test_from_aqi_excellent(self):
        self.assertEqual(
            MatterAirQualityRating.from_aqi(25),
            MatterAirQualityRating.EXCELLENT,
        )

    def test_from_aqi_good(self):
        self.assertEqual(
            MatterAirQualityRating.from_aqi(75),
            MatterAirQualityRating.GOOD,
        )

    def test_from_aqi_fair(self):
        self.assertEqual(
            MatterAirQualityRating.from_aqi(125),
            MatterAirQualityRating.FAIR,
        )

    def test_from_aqi_poor(self):
        self.assertEqual(
            MatterAirQualityRating.from_aqi(175),
            MatterAirQualityRating.POOR,
        )

    def test_from_aqi_very_poor(self):
        self.assertEqual(
            MatterAirQualityRating.from_aqi(250),
            MatterAirQualityRating.VERY_POOR,
        )

    def test_from_aqi_extremely_poor(self):
        self.assertEqual(
            MatterAirQualityRating.from_aqi(400),
            MatterAirQualityRating.EXTREMELY_POOR,
        )

    def test_from_aqi_zero_excellent(self):
        self.assertEqual(
            MatterAirQualityRating.from_aqi(0),
            MatterAirQualityRating.EXCELLENT,
        )

    def test_from_aqi_negative_unknown(self):
        self.assertEqual(
            MatterAirQualityRating.from_aqi(-1),
            MatterAirQualityRating.UNKNOWN,
        )


# =============================================================================
# Unit Conversion Tests
# =============================================================================


class UnitConversionTest(unittest.TestCase):
    """Tests for helper unit conversion functions."""

    def test_fahrenheit_to_celsius_freezing(self):
        """32°F = 0°C."""
        self.assertEqual(fahrenheit_to_celsius(32.0), 0.0)

    def test_fahrenheit_to_celsius_boiling(self):
        """212°F = 100°C."""
        self.assertEqual(fahrenheit_to_celsius(212.0), 100.0)

    def test_fahrenheit_to_celsius_body(self):
        """98.6°F ≈ 37°C."""
        self.assertEqual(fahrenheit_to_celsius(98.6), 37.0)

    def test_fahrenheit_to_celsius_83f(self):
        """83°F ≈ 28.33°C."""
        self.assertAlmostEqual(fahrenheit_to_celsius(83.0), 28.33333333, places=4)

    def test_pressure_psi_to_kpa(self):
        """14.696 PSI ≈ 101.325 kPa (standard atmosphere)."""
        self.assertAlmostEqual(pressure_psi_to_kpa(14.696), 101.325, places=2)

    def test_pressure_psi_to_kpa_zero(self):
        """0 PSI = 0 kPa."""
        self.assertEqual(pressure_psi_to_kpa(0.0), 0.0)


# =============================================================================
# PurpleAirMatterConverter Tests
# =============================================================================


class SafeFloatHelperTest(unittest.TestCase):
    """Tests for _safe_float and _safe_temperature_fahrenheit helpers."""

    def test_safe_float_with_none(self):
        """None falls back to default."""
        self.assertEqual(_safe_float(None, 42.0), 42.0)

    def test_safe_float_with_valid_float(self):
        """Valid float is returned unchanged."""
        self.assertEqual(_safe_float(3.14, 0.0), 3.14)

    def test_safe_float_with_non_numeric_string_excepts(self):
        """Non-numeric string falls through to except and returns default."""
        self.assertEqual(_safe_float("not_a_number", 99.0), 99.0)

    def test_safe_temperature_fahrenheit_with_none(self):
        """None temperature falls back to 32.0 °F (ambient fallback)."""
        self.assertEqual(_safe_temperature_fahrenheit(None), 32.0)

    def test_safe_temperature_fahrenheit_with_non_numeric_string_excepts(self):
        """Non-numeric string falls through to except and returns 32.0 °F."""
        self.assertEqual(_safe_temperature_fahrenheit("bad_input"), 32.0)


class PurpleAirMatterConverterAirQualitySensorTest(unittest.TestCase):
    """Tests for :meth:`PurpleAirMatterConverter.to_air_quality_sensor`."""

    def setUp(self) -> None:
        self.result = PurpleAirMatterConverter.to_air_quality_sensor(SAMPLE_RAW_SENSOR)

    def test_returns_dict(self):
        self.assertIsInstance(self.result, dict)

    def test_device_type_air_quality_sensor(self):
        self.assertEqual(
            self.result["device_type"]["id"],
            MATTER_DEVICE_TYPE_AIR_QUALITY_SENSOR,
        )

    def test_device_type_label(self):
        self.assertEqual(self.result["device_type"]["label"], "Air Quality Sensor")

    def test_matter_version_1_5_1(self):
        self.assertEqual(self.result["device_type"]["matter_version"], "1.5.1")

    def test_sensor_index_preserved(self):
        self.assertEqual(self.result["sensor_index"], 282168)

    def test_sensor_name_preserved(self):
        self.assertEqual(self.result["sensor_name"], "carlkidcrypto-purpleair3")

    def test_air_quality_measurement_cluster_present(self):
        clusters = self.result["clusters"]
        self.assertIn("air_quality_measurement", clusters)
        self.assertEqual(
            clusters["air_quality_measurement"]["cluster_id"],
            MATTER_CLUSTER_AIR_QUALITY_MEASUREMENT,
        )

    def test_air_quality_measurement_pm25_scaled(self):
        """PM2.5 = 12.3 → scaled ×100 = 1230."""
        attrs = self.result["clusters"]["air_quality_measurement"]["attributes"]
        self.assertEqual(attrs["measuredValue"], 1230)

    def test_air_quality_measurement_pm1_scaled(self):
        """PM1.0 = 5.7 → scaled ×100 = 570."""
        attrs = self.result["clusters"]["air_quality_measurement"]["attributes"]
        self.assertEqual(attrs["pm1Density"], 570)

    def test_air_quality_measurement_pm10_scaled(self):
        """PM10 = 18.4 → scaled ×100 = 1840."""
        attrs = self.result["clusters"]["air_quality_measurement"]["attributes"]
        self.assertEqual(attrs["pm10Density"], 1840)

    def test_air_quality_rating_is_valid_enum_value(self):
        rating = self.result["clusters"]["air_quality_measurement"]["attributes"][
            "airQuality"
        ]
        self.assertIn(rating, [e.value for e in MatterAirQualityRating])

    def test_aqi_rating_matches_air_quality(self):
        aq_attrs = self.result["clusters"]["air_quality_measurement"]["attributes"]
        self.assertEqual(aq_attrs["airQuality"], aq_attrs["aqiRating"])

    def test_air_quality_summary_has_aqi(self):
        summary = self.result["air_quality_summary"]
        self.assertIn("epa_aqi", summary)
        self.assertIn("epa_category", summary)
        self.assertIn("matter_air_quality_rating", summary)

    def test_temperature_measurement_cluster_present(self):
        self.assertIn("temperature_measurement", self.result["clusters"])
        self.assertEqual(
            self.result["clusters"]["temperature_measurement"]["cluster_id"],
            MATTER_CLUSTER_TEMP_MEASUREMENT,
        )

    def test_temperature_fahrenheit_converted(self):
        """83°F → 28.33°C → scaled = 2833."""
        attrs = self.result["clusters"]["temperature_measurement"]["attributes"]
        self.assertEqual(attrs["measuredValue"], 2833)

    def test_humidity_measurement_cluster_present(self):
        self.assertIn("humidity_measurement", self.result["clusters"])
        self.assertEqual(
            self.result["clusters"]["humidity_measurement"]["cluster_id"],
            MATTER_CLUSTER_HUMIDITY_MEASUREMENT,
        )

    def test_humidity_scaled(self):
        """45.6% → scaled ×100 = 4560."""
        attrs = self.result["clusters"]["humidity_measurement"]["attributes"]
        self.assertEqual(attrs["measuredValue"], 4560)

    def test_pressure_measurement_cluster_present(self):
        self.assertIn("pressure_measurement", self.result["clusters"])
        self.assertEqual(
            self.result["clusters"]["pressure_measurement"]["cluster_id"],
            MATTER_CLUSTER_PRESSURE_MEASUREMENT,
        )

    def test_pressure_psi_converted_to_kpa(self):
        attrs = self.result["clusters"]["pressure_measurement"]["attributes"]
        expected_kpa = round(pressure_psi_to_kpa(13.247) * 10)
        self.assertEqual(attrs["measuredValue"], expected_kpa)

    def test_latitude_longitude_preserved(self):
        self.assertEqual(self.result["latitude"], 46.74113)
        self.assertEqual(self.result["longitude"], -116.99895)

    def test_firmware_version_preserved(self):
        self.assertEqual(self.result["firmware_version"], "7.02")

    def test_hardware_model_preserved(self):
        self.assertEqual(self.result["hardware_model"], "2.0+BME280+PMSX003-A")

    def test_sensor_name_override(self):
        result = PurpleAirMatterConverter.to_air_quality_sensor(
            SAMPLE_RAW_SENSOR, sensor_name="My Custom Name"
        )
        self.assertEqual(result["sensor_name"], "My Custom Name")

    def test_wrapped_sensor_payload(self):
        """Sensor data wrapped in {"sensor": ...} is handled."""
        result = PurpleAirMatterConverter.to_air_quality_sensor(SAMPLE_SENSOR_WRAPPED)
        self.assertEqual(result["sensor_index"], 282168)
        self.assertEqual(result["sensor_name"], "carlkidcrypto-purpleair3")

    def test_missing_fields_defaults_to_zero(self):
        """Missing numeric fields default to 0 and produce valid output."""
        result = PurpleAirMatterConverter.to_air_quality_sensor(
            SAMPLE_SENSOR_MISSING_FIELDS
        )
        attrs = result["clusters"]["air_quality_measurement"]["attributes"]
        self.assertEqual(attrs["measuredValue"], 750)  # pm2.5=7.5 → ×100

    def test_none_field_values_default_to_zero(self):
        """Fields with None/null values fall back to 0, not TypeError."""
        sensor_with_nones = {
            "sensor": {
                "sensor_index": 99999,
                "name": "Offline Sensor",
                "pm2.5": None,
                "pm1.0": None,
                "pm10.0": None,
                "voc": None,
                "humidity": None,
                "temperature": None,  # → 32 °F ambient fallback
                "pressure": None,
            }
        }
        # Must not raise TypeError
        result = PurpleAirMatterConverter.to_air_quality_sensor(sensor_with_nones)
        aq_attrs = result["clusters"]["air_quality_measurement"]["attributes"]
        self.assertEqual(aq_attrs["measuredValue"], 0)
        self.assertEqual(aq_attrs["pm1Density"], 0)
        self.assertEqual(aq_attrs["pm10Density"], 0)
        self.assertEqual(aq_attrs["vocDensity"], 0)
        hum_attrs = result["clusters"]["humidity_measurement"]["attributes"]
        self.assertEqual(hum_attrs["measuredValue"], 0)
        # temperature=None → 32 °F ambient → 0 °C → scaled ×100 = 0
        tmp_attrs = result["clusters"]["temperature_measurement"]["attributes"]
        self.assertEqual(tmp_attrs["measuredValue"], 0)
        # pressure=None → 0 PSI → 0 kPa → scaled ×10 = 0
        pres_attrs = result["clusters"]["pressure_measurement"]["attributes"]
        self.assertEqual(pres_attrs["measuredValue"], 0)

    def test_non_dict_input_handled_gracefully(self):
        """Non-dict input (None, string, list) to _normalise returns empty dict."""
        for bad_input in [None, "error", [], 42]:
            # Should not raise AttributeError
            result = PurpleAirMatterConverter.to_air_quality_sensor(bad_input)
            self.assertIn("device_type", result)
            self.assertEqual(result["device_type"]["id"], 0x002D)


class PurpleAirMatterConverterTemperatureSensorTest(unittest.TestCase):
    """Tests for :meth:`PurpleAirMatterConverter.to_temperature_sensor`."""

    def test_returns_valid_temperature_sensor(self):
        result = PurpleAirMatterConverter.to_temperature_sensor(SAMPLE_RAW_SENSOR)
        self.assertEqual(result["device_type"]["id"], 0x0302)
        self.assertIn("temperature_measurement", result["clusters"])

    def test_temperature_only_no_humidity(self):
        result = PurpleAirMatterConverter.to_temperature_sensor(SAMPLE_RAW_SENSOR)
        self.assertNotIn("humidity_measurement", result["clusters"])
        self.assertNotIn("pressure_measurement", result["clusters"])


class PurpleAirMatterConverterEnvironmentalSensorTest(unittest.TestCase):
    """Tests for :meth:`PurpleAirMatterConverter.to_environmental_sensor`."""

    def test_returns_environmental_sensor(self):
        result = PurpleAirMatterConverter.to_environmental_sensor(SAMPLE_RAW_SENSOR)
        self.assertEqual(result["device_type"]["id"], 0x0307)

    def test_has_all_three_measurement_clusters(self):
        result = PurpleAirMatterConverter.to_environmental_sensor(SAMPLE_RAW_SENSOR)
        clusters = result["clusters"]
        self.assertIn("temperature_measurement", clusters)
        self.assertIn("humidity_measurement", clusters)
        self.assertIn("pressure_measurement", clusters)

    def test_no_air_quality_cluster(self):
        result = PurpleAirMatterConverter.to_environmental_sensor(SAMPLE_RAW_SENSOR)
        self.assertNotIn("air_quality_measurement", result["clusters"])


class PurpleAirMatterConverterInstanceTest(unittest.TestCase):
    """Tests for instance method :meth:`with_data`."""

    def test_with_data_returns_new_instance(self):
        conv = PurpleAirMatterConverter().with_data(SAMPLE_RAW_SENSOR)
        result = conv.to_air_quality_sensor(SAMPLE_RAW_SENSOR)
        self.assertEqual(result["sensor_index"], 282168)

    def test_init_with_data(self):
        conv = PurpleAirMatterConverter(SAMPLE_RAW_SENSOR)
        self.assertEqual(conv._data.get("sensor_index"), 282168)


class NullableFloatHelperTest(unittest.TestCase):
    """Tests for the _nullable_float helper function."""

    def test_nullable_float_none_returns_none(self):
        """None input returns None (not 0.0)."""
        self.assertIsNone(_nullable_float(None))

    def test_nullable_float_valid_number_returns_float(self):
        """A valid numeric value is converted to float and returned."""
        self.assertEqual(_nullable_float(3.14), 3.14)

    def test_nullable_float_valid_string_returns_float(self):
        """A valid numeric string is parsed to float."""
        self.assertEqual(_nullable_float("42.5"), 42.5)

    def test_nullable_float_non_numeric_string_returns_none(self):
        """A non-numeric string falls through the except and returns None."""
        self.assertIsNone(_nullable_float("not_a_number"))


class EpaAqiCategoryBeyondHazardousTest(unittest.TestCase):
    """Test the 'Beyond Hazardous' branch of aqi_to_epa_category."""

    def test_aqi_to_epa_category_beyond_hazardous(self):
        """AQI > 500 returns 'Beyond Hazardous'."""
        self.assertEqual(EpaAqiCalculator.aqi_to_epa_category(501), "Beyond Hazardous")

    def test_aqi_to_epa_category_exactly_500_is_hazardous(self):
        """AQI == 500 returns 'Hazardous' (boundary of the last known range)."""
        self.assertEqual(EpaAqiCalculator.aqi_to_epa_category(500), "Hazardous")


class PurpleAirMatterConverterTemperatureSensorExtraTest(unittest.TestCase):
    """Additional coverage for to_temperature_sensor."""

    def test_sensor_name_override(self):
        """sensor_name kwarg overrides the name field from sensor data."""
        result = PurpleAirMatterConverter.to_temperature_sensor(
            SAMPLE_RAW_SENSOR, sensor_name="Custom Temp Device"
        )
        self.assertEqual(result["sensor_name"], "Custom Temp Device")

    def test_missing_temperature_yields_none_measured_value(self):
        """When temperature is absent from sensor data, measuredValue is None."""
        sensor_no_temp = {"sensor": {"name": "No Temp Sensor", "humidity": 55.0}}
        result = PurpleAirMatterConverter.to_temperature_sensor(sensor_no_temp)
        cluster = result["clusters"]["temperature_measurement"]
        self.assertIsNone(cluster["attributes"]["measuredValue"])
        self.assertIsNone(cluster["_raw_celsius"])
        self.assertIsNone(cluster["_raw_fahrenheit"])

    def test_default_name_when_no_name_field(self):
        """When name field is absent and no sensor_name provided, fallback name is used."""
        sensor_no_name = {"sensor": {"temperature": 75.0}}
        result = PurpleAirMatterConverter.to_temperature_sensor(sensor_no_name)
        self.assertEqual(result["sensor_name"], "PurpleAir Temperature")


class PurpleAirMatterConverterEnvironmentalSensorExtraTest(unittest.TestCase):
    """Additional coverage for to_environmental_sensor."""

    def test_sensor_name_override(self):
        """sensor_name kwarg overrides the name field from sensor data."""
        result = PurpleAirMatterConverter.to_environmental_sensor(
            SAMPLE_RAW_SENSOR, sensor_name="Custom Env Device"
        )
        self.assertEqual(result["sensor_name"], "Custom Env Device")

    def test_missing_all_fields_yields_none_measured_values(self):
        """When temperature, humidity, and pressure are all absent, each measuredValue is None."""
        empty_sensor = {"name": "Sparse Sensor"}
        result = PurpleAirMatterConverter.to_environmental_sensor(empty_sensor)
        clusters = result["clusters"]
        self.assertIsNone(
            clusters["temperature_measurement"]["attributes"]["measuredValue"]
        )
        self.assertIsNone(
            clusters["humidity_measurement"]["attributes"]["measuredValue"]
        )
        self.assertIsNone(
            clusters["pressure_measurement"]["attributes"]["measuredValue"]
        )

    def test_default_name_when_no_name_field(self):
        """When name field is absent and no sensor_name provided, fallback name is used."""
        sensor_no_name = {"sensor": {"temperature": 75.0}}
        result = PurpleAirMatterConverter.to_environmental_sensor(sensor_no_name)
        self.assertEqual(result["sensor_name"], "PurpleAir Environmental")


class PurpleAirMatterConverterNormaliseInnerNotDictTest(unittest.TestCase):
    """Test _normalise when raw['sensor'] exists but is not a dict."""

    def test_sensor_key_is_string_normalises_to_empty(self):
        """When raw['sensor'] is a string (non-dict), _normalise returns empty-equivalent data."""
        bad_payload = {"sensor": "this_is_not_a_dict"}
        result = PurpleAirMatterConverter.to_air_quality_sensor(bad_payload)
        self.assertIn("device_type", result)
        self.assertEqual(
            result["device_type"]["id"], MATTER_DEVICE_TYPE_AIR_QUALITY_SENSOR
        )
        aq_attrs = result["clusters"]["air_quality_measurement"]["attributes"]
        self.assertEqual(aq_attrs["measuredValue"], 0)

    def test_sensor_key_is_list_normalises_to_empty(self):
        """When raw['sensor'] is a list (non-dict), _normalise returns empty-equivalent data."""
        bad_payload = {"sensor": [1, 2, 3]}
        result = PurpleAirMatterConverter.to_air_quality_sensor(bad_payload)
        aq_attrs = result["clusters"]["air_quality_measurement"]["attributes"]
        self.assertEqual(aq_attrs["measuredValue"], 0)


if __name__ == "__main__":
    unittest.main()

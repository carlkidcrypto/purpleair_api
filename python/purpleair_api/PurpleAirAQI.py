#!/usr/bin/env python3

"""
Copyright 2024 carlkidcrypto, All rights reserved.

PurpleAir PM2.5 mass-to-AQI conversions and published correction formulas.

Provides:
  - 2024-revised US EPA PM2.5 AQI breakpoint table (89 FR 16202, effective
    2024-05-06) with AirNow TAD one-decimal truncation and linear extrapolation
    above AQI 500.
  - Four published PurpleAir PM2.5 correction formulas:
      - ``correct_epa`` (Barkjohn et al., 2021 — CF=1 input)
      - ``correct_epa_extended`` (AirNow Fire & Smoke Map five-piece form,
        Weissert et al., 2025 — ATM input)
      - ``correct_aqandu`` (University of Utah AQandU — CF=1 input)
      - ``correct_lrapa`` (LRAPA wood-smoke-tuned — CF=1 input)
  - None-tolerant wrappers (``aqi_raw``, ``aqi_epa``, ``aqi_epa_extended``,
    ``aqi_aqandu``, ``aqi_lrapa``).
  - Multi-region PM2.5 category and color-band tables (US EPA, EU EAQI,
    UK DAQI).
"""

from __future__ import annotations

from enum import Enum
from typing import NamedTuple


class _ColorBand(NamedTuple):
    pm25_high_ugm3: float  # inclusive upper bound
    category: str  # stable snake_case identifier
    color: str  # `#rrggbb`


# US EPA — 2024-revised PM2.5 sub-index colors from AirNow.
_US_EPA_BANDS: tuple[_ColorBand, ...] = (
    _ColorBand(9.0, "good", "#00e400"),
    _ColorBand(35.4, "moderate", "#ffff00"),
    _ColorBand(55.4, "unhealthy_for_sensitive_groups", "#ff7e00"),
    _ColorBand(125.4, "unhealthy", "#ff0000"),
    _ColorBand(225.4, "very_unhealthy", "#8f3f97"),
    _ColorBand(float("inf"), "hazardous", "#7e0023"),
)

# EU EAQI — European Environment Agency (2025 revision, ETC HE Report 2024/17).
_EU_EAQI_BANDS: tuple[_ColorBand, ...] = (
    _ColorBand(5.0, "good", "#50f0e6"),
    _ColorBand(15.0, "fair", "#50ccaa"),
    _ColorBand(50.0, "moderate", "#f0e641"),
    _ColorBand(90.0, "poor", "#ff5050"),
    _ColorBand(140.0, "very_poor", "#960032"),
    _ColorBand(float("inf"), "extremely_poor", "#7d2181"),
)

# UK DAQI — UK Defra Daily Air Quality Index (10 numeric bands).
_UK_DAQI_BANDS: tuple[_ColorBand, ...] = (
    _ColorBand(11.0, "low_1", "#9cff9c"),
    _ColorBand(23.0, "low_2", "#31ff00"),
    _ColorBand(35.0, "low_3", "#31cf00"),
    _ColorBand(41.0, "moderate_4", "#ffff00"),
    _ColorBand(47.0, "moderate_5", "#ffcf00"),
    _ColorBand(53.0, "moderate_6", "#ff9a00"),
    _ColorBand(58.0, "high_7", "#ff6464"),
    _ColorBand(64.0, "high_8", "#ff0000"),
    _ColorBand(70.0, "high_9", "#990000"),
    _ColorBand(float("inf"), "very_high_10", "#ce30ff"),
)

AQI_COLOR_SCHEME_US_EPA = "us_epa"
AQI_COLOR_SCHEME_EU_EAQI = "eu_eaqi"
AQI_COLOR_SCHEME_UK_DAQI = "uk_daqi"

_SCHEMES: dict[str, tuple[_ColorBand, ...]] = {
    AQI_COLOR_SCHEME_US_EPA: _US_EPA_BANDS,
    AQI_COLOR_SCHEME_EU_EAQI: _EU_EAQI_BANDS,
    AQI_COLOR_SCHEME_UK_DAQI: _UK_DAQI_BANDS,
}

AQI_COLOR_SCHEMES_ALL: tuple[str, ...] = tuple(_SCHEMES.keys())


def aqi_band(
    pm25_ugm3: float | None, *, scheme: str = AQI_COLOR_SCHEME_US_EPA
) -> tuple[str, str] | None:
    """
    Return ``(category, color_hex)`` for a PM2.5 reading under the chosen scheme.

    Returns ``None`` when ``pm25_ugm3`` is ``None``. Negative values are clamped
    to ``0.0`` and truncated to one decimal place before lookup. Unknown scheme
    names fall back to ``us_epa``.
    """
    if pm25_ugm3 is None:
        return None
    if pm25_ugm3 < 0:
        pm25_ugm3 = 0.0
    bands = _SCHEMES.get(scheme)
    if bands is None:
        bands = _US_EPA_BANDS
    c = _truncate_to_tenth(pm25_ugm3)
    for band in bands:
        if c <= band.pm25_high_ugm3:
            return (band.category, band.color)
    top = bands[-1]  # pragma: no cover
    return (top.category, top.color)  # pragma: no cover


class AqiCategory(str, Enum):
    """US EPA AQI category identifiers."""

    GOOD = "good"
    MODERATE = "moderate"
    UNHEALTHY_SENSITIVE = "unhealthy_for_sensitive_groups"
    UNHEALTHY = "unhealthy"
    VERY_UNHEALTHY = "very_unhealthy"
    HAZARDOUS = "hazardous"


def aqi_category(aqi: int) -> AqiCategory:
    """Return the US EPA :class:`AqiCategory` for an integer AQI value."""
    if aqi <= 50:
        return AqiCategory.GOOD
    if aqi <= 100:
        return AqiCategory.MODERATE
    if aqi <= 150:
        return AqiCategory.UNHEALTHY_SENSITIVE
    if aqi <= 200:
        return AqiCategory.UNHEALTHY
    if aqi <= 300:
        return AqiCategory.VERY_UNHEALTHY
    return AqiCategory.HAZARDOUS


class _Band(NamedTuple):
    pm_lo: float
    pm_hi: float
    aqi_lo: int
    aqi_hi: int


# 2024-revised US EPA PM2.5 -> AQI breakpoints (24-hr basis, 89 FR 16202).
_PM25_BANDS: tuple[_Band, ...] = (
    _Band(0.0, 9.0, 0, 50),
    _Band(9.1, 35.4, 51, 100),
    _Band(35.5, 55.4, 101, 150),
    _Band(55.5, 125.4, 151, 200),
    _Band(125.5, 225.4, 201, 300),
    _Band(225.5, 325.4, 301, 500),
)


def correct_epa(pm_cf1: float, rh_pct: float) -> float:
    """
    Barkjohn et al. (2021) US-wide EPA correction (CF=1 input).

    Negative outputs are clamped to ``0.0``.
    """
    corrected = 0.524 * pm_cf1 - 0.0862 * rh_pct + 5.75
    return corrected if corrected > 0.0 else 0.0


def _epa_low(pm_atm: float, rh_pct: float) -> float:
    """Barkjohn linear form below 30 ug/m^3 (unclamped)."""
    return 0.524 * pm_atm - 0.0862 * rh_pct + 5.75


def _epa_mid(pm_atm: float, rh_pct: float) -> float:
    """Steeper linear form from 50 to 210 ug/m^3 (unclamped)."""
    return 0.786 * pm_atm - 0.0862 * rh_pct + 5.75


def _epa_high(pm_atm: float) -> float:
    """Quadratic form at and above 260 ug/m^3 (unclamped)."""
    return 2.966 + 0.69 * pm_atm + 8.84e-4 * pm_atm**2


def correct_epa_extended(pm_atm: float, rh_pct: float) -> float:
    """
    AirNow Fire and Smoke Map five-piece EPA correction (Weissert et al., 2025).

    Takes **ATM** density (``pm2_5_atm``), not CF=1, because the piecewise
    structure undoes the Plantower's internal ATM scaling across 30-50 and
    210-260 ug/m^3. Negative outputs are clamped to ``0.0``.
    """
    if pm_atm < 30.0:
        corrected = _epa_low(pm_atm, rh_pct)
    elif pm_atm < 50.0:
        w = pm_atm / 20.0 - 1.5
        slope = 0.786 * w + 0.524 * (1.0 - w)
        corrected = slope * pm_atm - 0.0862 * rh_pct + 5.75
    elif pm_atm < 210.0:
        corrected = _epa_mid(pm_atm, rh_pct)
    elif pm_atm < 260.0:
        w = pm_atm / 50.0 - 4.2
        slope = 0.69 * w + 0.786 * (1.0 - w)
        corrected = (
            slope * pm_atm
            - 0.0862 * rh_pct * (1.0 - w)
            + 2.966 * w
            + 5.75 * (1.0 - w)
            + 8.84e-4 * pm_atm**2 * w
        )
    else:
        corrected = _epa_high(pm_atm)
    return corrected if corrected > 0.0 else 0.0


def correct_aqandu(pm_cf1: float) -> float:
    """University of Utah AQandU correction (CF=1 input), clamped to ``0.0``."""
    corrected = 0.778 * pm_cf1 + 2.65
    return corrected if corrected > 0.0 else 0.0


def correct_lrapa(pm_cf1: float) -> float:
    """LRAPA wood-smoke-tuned correction (CF=1 input), clamped to ``0.0``."""
    corrected = 0.5 * pm_cf1 - 0.66
    return corrected if corrected > 0.0 else 0.0


def _truncate_to_tenth(pm25_ugm3: float) -> float:
    """Truncate to one decimal place per the AirNow TAD, absorbing float noise."""
    return int(round(pm25_ugm3 * 10, 6)) / 10


def _interp(c: float, band: _Band) -> int:
    slope = (band.aqi_hi - band.aqi_lo) / (band.pm_hi - band.pm_lo)
    return round(slope * (c - band.pm_lo) + band.aqi_lo)


def pm25_to_aqi(pm25_ugm3: float) -> int:
    """
    Convert a PM2.5 mass concentration (ug/m^3) to integer US EPA AQI
    using the 2024-revised breakpoint table.

    Values above 325.4 ug/m^3 (AQI 500) are linearly extrapolated using the
    top band's slope. Negative inputs return ``0``.
    """
    if pm25_ugm3 < 0:
        return 0

    c = _truncate_to_tenth(pm25_ugm3)

    for band in _PM25_BANDS:
        if band.pm_lo <= c <= band.pm_hi:
            return _interp(c, band)

    top = _PM25_BANDS[-1]
    return _interp(c, top)


def aqi_raw(pm2_5_atm: float | None) -> int | None:
    """AQI of uncorrected ATM PM2.5 density, or ``None`` if missing."""
    if pm2_5_atm is None:
        return None
    return pm25_to_aqi(pm2_5_atm)


def aqi_epa(pm_cf1: float | None, rh_pct: float | None) -> int | None:
    """AQI of Barkjohn 2021 EPA-corrected PM2.5, or ``None`` if missing."""
    if pm_cf1 is None or rh_pct is None:
        return None
    return pm25_to_aqi(correct_epa(pm_cf1, rh_pct))


def aqi_epa_extended(pm_atm: float | None, rh_pct: float | None) -> int | None:
    """AQI of five-piece EPA-extended PM2.5 (ATM input), or ``None`` if missing."""
    if pm_atm is None or rh_pct is None:
        return None
    return pm25_to_aqi(correct_epa_extended(pm_atm, rh_pct))


def aqi_aqandu(pm_cf1: float | None) -> int | None:
    """AQI of AQandU-corrected PM2.5, or ``None`` if missing."""
    if pm_cf1 is None:
        return None
    return pm25_to_aqi(correct_aqandu(pm_cf1))


def aqi_lrapa(pm_cf1: float | None) -> int | None:
    """AQI of LRAPA-corrected PM2.5, or ``None`` if missing."""
    if pm_cf1 is None:
        return None
    return pm25_to_aqi(correct_lrapa(pm_cf1))

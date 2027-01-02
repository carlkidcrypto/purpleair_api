#include "PurpleAirAQI.h"

#include <cmath>
#include <limits>
#include <vector>

namespace PurpleAirAPI {

namespace {

struct AqiBand {
    double pm_lo;
    double pm_hi;
    int aqi_lo;
    int aqi_hi;
};

struct ColorBand {
    double pm25_high_ugm3;
    const char* category;
    const char* color;
};

// 2024-revised US EPA PM2.5 -> AQI breakpoints (89 FR 16202, effective 2024-05-06).
const std::vector<AqiBand>& pm25_bands() {
    static const std::vector<AqiBand> kBands = {
        {0.0, 9.0, 0, 50},
        {9.1, 35.4, 51, 100},
        {35.5, 55.4, 101, 150},
        {55.5, 125.4, 151, 200},
        {125.5, 225.4, 201, 300},
        {225.5, 325.4, 301, 500},
    };
    return kBands;
}

const std::vector<ColorBand>& scheme_bands(const std::string& scheme) {
    constexpr double kInf = std::numeric_limits<double>::infinity();
    static const std::vector<ColorBand> kUsEpa = {
        {9.0, "good", "#00e400"},
        {35.4, "moderate", "#ffff00"},
        {55.4, "unhealthy_for_sensitive_groups", "#ff7e00"},
        {125.4, "unhealthy", "#ff0000"},
        {225.4, "very_unhealthy", "#8f3f97"},
        {kInf, "hazardous", "#7e0023"},
    };
    static const std::vector<ColorBand> kEuEaqi = {
        {5.0, "good", "#50f0e6"},
        {15.0, "fair", "#50ccaa"},
        {50.0, "moderate", "#f0e641"},
        {90.0, "poor", "#ff5050"},
        {140.0, "very_poor", "#960032"},
        {kInf, "extremely_poor", "#7d2181"},
    };
    static const std::vector<ColorBand> kUkDaqi = {
        {11.0, "low_1", "#9cff9c"},
        {23.0, "low_2", "#31ff00"},
        {35.0, "low_3", "#31cf00"},
        {41.0, "moderate_4", "#ffff00"},
        {47.0, "moderate_5", "#ffcf00"},
        {53.0, "moderate_6", "#ff9a00"},
        {58.0, "high_7", "#ff6464"},
        {64.0, "high_8", "#ff0000"},
        {70.0, "high_9", "#990000"},
        {kInf, "very_high_10", "#ce30ff"},
    };
    if (scheme == "eu_eaqi") {
        return kEuEaqi;
    }
    if (scheme == "uk_daqi") {
        return kUkDaqi;
    }
    return kUsEpa;
}

double truncate_to_tenth(double pm25_ugm3) {
    // Absorb floating-point representation noise before truncating to 0.1 ug/m^3.
    const double scaled = std::round(pm25_ugm3 * 1e7) / 1e6;
    return std::floor(scaled) / 10.0;
}

int interp_band(double c, const AqiBand& band) {
    const double slope =
        static_cast<double>(band.aqi_hi - band.aqi_lo) / (band.pm_hi - band.pm_lo);
    return static_cast<int>(std::llround(slope * (c - band.pm_lo) + band.aqi_lo));
}

const ColorBand& lookup_color_band(double pm25_ugm3, const std::string& scheme) {
    const double clamped = pm25_ugm3 < 0.0 ? 0.0 : pm25_ugm3;
    const double c = truncate_to_tenth(clamped);
    const auto& bands = scheme_bands(scheme);
    for (const auto& band : bands) {
        if (c <= band.pm25_high_ugm3) {
            return band;
        }
    }
    return bands.back();
}

} // namespace

double correct_epa(double pm_cf1, double rh_pct) {
    const double corrected = 0.524 * pm_cf1 - 0.0862 * rh_pct + 5.75;
    return corrected > 0.0 ? corrected : 0.0;
}

double correct_epa_extended(double pm_atm, double rh_pct) {
    double corrected = 0.0;
    if (pm_atm < 30.0) {
        corrected = 0.524 * pm_atm - 0.0862 * rh_pct + 5.75;
    } else if (pm_atm < 50.0) {
        const double w = pm_atm / 20.0 - 1.5;
        const double slope = 0.786 * w + 0.524 * (1.0 - w);
        corrected = slope * pm_atm - 0.0862 * rh_pct + 5.75;
    } else if (pm_atm < 210.0) {
        corrected = 0.786 * pm_atm - 0.0862 * rh_pct + 5.75;
    } else if (pm_atm < 260.0) {
        const double w = pm_atm / 50.0 - 4.2;
        const double slope = 0.69 * w + 0.786 * (1.0 - w);
        corrected = slope * pm_atm - 0.0862 * rh_pct * (1.0 - w) + 2.966 * w +
                    5.75 * (1.0 - w) + 8.84e-4 * pm_atm * pm_atm * w;
    } else {
        corrected = 2.966 + 0.69 * pm_atm + 8.84e-4 * pm_atm * pm_atm;
    }
    return corrected > 0.0 ? corrected : 0.0;
}

double correct_aqandu(double pm_cf1) {
    const double corrected = 0.778 * pm_cf1 + 2.65;
    return corrected > 0.0 ? corrected : 0.0;
}

double correct_lrapa(double pm_cf1) {
    const double corrected = 0.5 * pm_cf1 - 0.66;
    return corrected > 0.0 ? corrected : 0.0;
}

int pm25_to_aqi(double pm25_ugm3) {
    if (pm25_ugm3 < 0.0) {
        return 0;
    }
    const double c = truncate_to_tenth(pm25_ugm3);
    const auto& bands = pm25_bands();
    for (const auto& band : bands) {
        if (band.pm_lo <= c && c <= band.pm_hi) {
            return interp_band(c, band);
        }
    }
    return interp_band(c, bands.back());
}

std::string aqi_category_name(int aqi) {
    if (aqi <= 50) {
        return "good";
    }
    if (aqi <= 100) {
        return "moderate";
    }
    if (aqi <= 150) {
        return "unhealthy_for_sensitive_groups";
    }
    if (aqi <= 200) {
        return "unhealthy";
    }
    if (aqi <= 300) {
        return "very_unhealthy";
    }
    return "hazardous";
}

std::string aqi_band_color(double pm25_ugm3, const std::string& scheme) {
    return lookup_color_band(pm25_ugm3, scheme).color;
}

std::string aqi_band_category(double pm25_ugm3, const std::string& scheme) {
    return lookup_color_band(pm25_ugm3, scheme).category;
}

} // namespace PurpleAirAPI

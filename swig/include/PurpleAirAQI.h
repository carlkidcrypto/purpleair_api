#ifndef PURPLEAIR_AQI_H
#define PURPLEAIR_AQI_H

#include <string>

namespace PurpleAirAPI {

/**
 * @brief Barkjohn et al. (2021) US-wide EPA PM2.5 correction (CF=1 input).
 * @param pm_cf1 Raw PM2.5 CF=1 concentration in ug/m^3
 * @param rh_pct Relative humidity in percent
 * @return double Corrected PM2.5 concentration (clamped >= 0.0)
 */
double correct_epa(double pm_cf1, double rh_pct);

/**
 * @brief AirNow Fire & Smoke Map five-piece EPA correction (Weissert et al., 2025).
 * @param pm_atm Raw PM2.5 ATM concentration in ug/m^3
 * @param rh_pct Relative humidity in percent
 * @return double Corrected PM2.5 concentration (clamped >= 0.0)
 */
double correct_epa_extended(double pm_atm, double rh_pct);

/**
 * @brief University of Utah AQandU PM2.5 correction (CF=1 input).
 * @param pm_cf1 Raw PM2.5 CF=1 concentration in ug/m^3
 * @return double Corrected PM2.5 concentration (clamped >= 0.0)
 */
double correct_aqandu(double pm_cf1);

/**
 * @brief LRAPA wood-smoke-tuned PM2.5 correction (CF=1 input).
 * @param pm_cf1 Raw PM2.5 CF=1 concentration in ug/m^3
 * @return double Corrected PM2.5 concentration (clamped >= 0.0)
 */
double correct_lrapa(double pm_cf1);

/**
 * @brief Convert PM2.5 (ug/m^3) to integer US EPA AQI using 2024 breakpoints (89 FR 16202).
 *
 * Truncates input to one decimal place per AirNow TAD and linearly extrapolates
 * above 325.4 ug/m^3 (AQI 500). Negative inputs return 0.
 *
 * @param pm25_ugm3 PM2.5 concentration in ug/m^3
 * @return int Integer US EPA AQI
 */
int pm25_to_aqi(double pm25_ugm3);

/**
 * @brief Return the snake_case US EPA AQI category name for an integer AQI value.
 * @param aqi Integer AQI
 * @return std::string Category ("good", "moderate", "unhealthy_for_sensitive_groups",
 *                     "unhealthy", "very_unhealthy", or "hazardous")
 */
std::string aqi_category_name(int aqi);

/**
 * @brief Return the color hex ("#rrggbb") for a PM2.5 reading under a color scheme.
 * @param pm25_ugm3 PM2.5 concentration in ug/m^3
 * @param scheme Scheme identifier: "us_epa", "eu_eaqi", or "uk_daqi" (defaults to "us_epa")
 * @return std::string Hex color string
 */
std::string aqi_band_color(double pm25_ugm3, const std::string& scheme = "us_epa");

/**
 * @brief Return the category identifier for a PM2.5 reading under a color scheme.
 * @param pm25_ugm3 PM2.5 concentration in ug/m^3
 * @param scheme Scheme identifier: "us_epa", "eu_eaqi", or "uk_daqi" (defaults to "us_epa")
 * @return std::string Category identifier string
 */
std::string aqi_band_category(double pm25_ugm3, const std::string& scheme = "us_epa");

} // namespace PurpleAirAPI

#endif // PURPLEAIR_AQI_H

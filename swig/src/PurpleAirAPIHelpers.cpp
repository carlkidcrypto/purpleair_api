#include "PurpleAirAPIHelpers.h"
#include "PurpleAirAPIError.h"
#include <curl/curl.h>
#include <cctype>
#include <iostream>
#include <sstream>
#include <algorithm>

namespace PurpleAirAPI {

// Debug flag
static bool PRINT_DEBUG_MSGS = false;

// Success HTTP status codes (200 OK, 201 Created, 204 No Content)
static const std::vector<int> SUCCESS_CODE_LIST = {200, 201, 204};

// Error HTTP status codes (includes 402 PaymentRequired, 405 UnsupportedRequestMethod,
// 409 Conflict, 415 MissingJsonPayload, 429 RateLimitExceeded)
static const std::vector<int> ERROR_CODES_LIST = {
    400, 402, 403, 404, 405, 409, 415, 429, 500, 502, 503, 504
};

// Callback function for curl to write data
static size_t write_callback(void* contents, size_t size, size_t nmemb, std::string* userp) {
    size_t total_size = size * nmemb;
    userp->append((char*)contents, total_size);
    return total_size;
}

void debug_log(const std::string& msg) {
    if (PRINT_DEBUG_MSGS) {
        std::cerr << "\033[1;31m" << msg << "\x1b[0m" << std::endl;
    }
}

bool verify_request_status_codes(int status_code) {
    if (std::find(SUCCESS_CODE_LIST.begin(), SUCCESS_CODE_LIST.end(), status_code) != SUCCESS_CODE_LIST.end()) {
        return true;
    } else if (std::find(ERROR_CODES_LIST.begin(), ERROR_CODES_LIST.end(), status_code) != ERROR_CODES_LIST.end()) {
        return false;
    } else {
        throw PurpleAirAPIError("Unknown status code - " + std::to_string(status_code) + "!");
    }
}

bool has_api_error_payload(const std::string& response_body) {
    // Only inspect JSON object responses (skip CSV / empty responses).
    std::size_t first = 0;
    while (first < response_body.size() &&
           std::isspace(static_cast<unsigned char>(response_body[first]))) {
        ++first;
    }
    if (first >= response_body.size() || response_body[first] != '{') {
        return false;
    }
    // Look for a top-level JSON `"error" :` key (e.g. HTTP 200 DataInitializingError in API v1.2.2).
    const std::string needle = "\"error\"";
    int depth = 0;
    bool in_string = false;
    bool escaped = false;
    for (std::size_t i = first; i < response_body.size(); ++i) {
        char c = response_body[i];
        if (in_string) {
            if (escaped) {
                escaped = false;
            } else if (c == '\\') {
                escaped = true;
            } else if (c == '"') {
                in_string = false;
            }
            continue;
        }
        if (c == '{') {
            ++depth;
        } else if (c == '}') {
            --depth;
        } else if (c == '"') {
            if (depth == 1 &&
                response_body.compare(i, needle.size(), needle) == 0) {
                std::size_t j = i + needle.size();
                while (j < response_body.size() &&
                       std::isspace(static_cast<unsigned char>(response_body[j]))) {
                    ++j;
                }
                if (j < response_body.size() && response_body[j] == ':') {
                    return true;
                }
            }
            in_string = true;
        }
    }
    return false;
}

std::vector<std::string> get_accepted_field_names() {
    return {
        // Station information and status fields:
        "name", "icon", "model", "hardware", "location_type", "private",
        "latitude", "longitude", "altitude", "position_rating",
        "led_brightness", "firmware_version", "firmware_upgrade", "rssi",
        "uptime", "pa_latency", "memory", "last_seen", "last_modified",
        "date_created", "channel_state", "channel_flags",
        "channel_flags_manual", "channel_flags_auto", "confidence",
        "confidence_manual", "confidence_auto",
        // Environmental fields:
        "humidity", "humidity_a", "humidity_b",
        "temperature", "temperature_a", "temperature_b",
        "pressure", "pressure_a", "pressure_b",
        // Miscellaneous fields:
        "voc", "voc_a", "voc_b", "ozone1", "analog_input",
        // PM1.0 fields:
        "pm1.0", "pm1.0_a", "pm1.0_b",
        "pm1.0_atm", "pm1.0_atm_a", "pm1.0_atm_b",
        "pm1.0_cf_1", "pm1.0_cf_1_a", "pm1.0_cf_1_b",
        // PM2.5 fields:
        "pm2.5_alt", "pm2.5_alt_a", "pm2.5_alt_b",
        "pm2.5", "pm2.5_a", "pm2.5_b",
        "pm2.5_atm", "pm2.5_atm_a", "pm2.5_atm_b",
        "pm2.5_cf_1", "pm2.5_cf_1_a", "pm2.5_cf_1_b",
        // PM2.5 pseudo average fields:
        "pm2.5_10minute", "pm2.5_10minute_a", "pm2.5_10minute_b",
        "pm2.5_30minute", "pm2.5_30minute_a", "pm2.5_30minute_b",
        "pm2.5_60minute", "pm2.5_60minute_a", "pm2.5_60minute_b",
        "pm2.5_6hour", "pm2.5_6hour_a", "pm2.5_6hour_b",
        "pm2.5_24hour", "pm2.5_24hour_a", "pm2.5_24hour_b",
        "pm2.5_1week", "pm2.5_1week_a", "pm2.5_1week_b",
        // PM10.0 fields:
        "pm10.0", "pm10.0_a", "pm10.0_b",
        "pm10.0_atm", "pm10.0_atm_a", "pm10.0_atm_b",
        "pm10.0_cf_1", "pm10.0_cf_1_a", "pm10.0_cf_1_b",
        // Particle count fields:
        "0.3_um_count", "0.3_um_count_a", "0.3_um_count_b",
        "0.5_um_count", "0.5_um_count_a", "0.5_um_count_b",
        "1.0_um_count", "1.0_um_count_a", "1.0_um_count_b",
        "2.5_um_count", "2.5_um_count_a", "2.5_um_count_b",
        "5.0_um_count", "5.0_um_count_a", "5.0_um_count_b",
        "10.0_um_count", "10.0_um_count_a", "10.0_um_count_b",
        // Visibility / haze fields:
        "scattering_coefficient", "scattering_coefficient_a", "scattering_coefficient_b",
        "deciviews", "deciviews_a", "deciviews_b",
        "visual_range", "visual_range_a", "visual_range_b",
        // ThingSpeak fields (marked obsolete by PurpleAir API as of 2026-12-19):
        "primary_id_a", "primary_key_a", "secondary_id_a", "secondary_key_a",
        "primary_id_b", "primary_key_b", "secondary_id_b", "secondary_key_b",
    };
}

std::string convert_text_to_json(const std::string& text) {
    if (!text.empty()) {
        debug_log("convert_text_to_json - text: " + text);
    }
    return text;
}

std::string send_url_get_request(
    const std::string& request_url,
    const std::string& api_key_to_use,
    const std::string& first_optional_parameter_separator,
    const std::map<std::string, std::string>& optional_parameters_dict
) {
    CURL* curl;
    CURLcode res;
    std::string response_string;
    std::string full_url = request_url;

    // Build URL with optional parameters
    if (!first_optional_parameter_separator.empty() && !optional_parameters_dict.empty()) {
        full_url += first_optional_parameter_separator;
        bool first = true;
        for (const auto& param : optional_parameters_dict) {
            if (!param.second.empty()) {
                if (!first) {
                    full_url += "&";
                }
                // URL-encode parameter values to handle special characters
                char* encoded_value = curl_easy_escape(nullptr, param.second.c_str(), param.second.length());
                if (encoded_value) {
                    full_url += param.first + "=" + std::string(encoded_value);
                    curl_free(encoded_value);
                } else {
                    full_url += param.first + "=" + param.second;
                }
                first = false;
            }
        }
    }

    debug_log("Request URL: " + full_url);

    curl = curl_easy_init();
    if (curl) {
        struct curl_slist* headers = nullptr;
        
        // Add API key header if provided
        if (!api_key_to_use.empty()) {
            std::string auth_header = "X-API-Key: " + api_key_to_use;
            headers = curl_slist_append(headers, auth_header.c_str());
        }

        curl_easy_setopt(curl, CURLOPT_URL, full_url.c_str());
        curl_easy_setopt(curl, CURLOPT_HTTPHEADER, headers);
        curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, write_callback);
        curl_easy_setopt(curl, CURLOPT_WRITEDATA, &response_string);
        curl_easy_setopt(curl, CURLOPT_TIMEOUT, 30L);

        res = curl_easy_perform(curl);

        long response_code;
        curl_easy_getinfo(curl, CURLINFO_RESPONSE_CODE, &response_code);

        if (headers) {
            curl_slist_free_all(headers);
        }
        curl_easy_cleanup(curl);

        if (res != CURLE_OK) {
            throw PurpleAirAPIError("CURL error: " + std::string(curl_easy_strerror(res)));
        }

        if (!verify_request_status_codes(response_code) || has_api_error_payload(response_string)) {
            throw PurpleAirAPIError("HTTP error code: " + std::to_string(response_code) + ", Response: " + response_string);
        }

        return response_string;
    } else {
        throw PurpleAirAPIError("Failed to initialize CURL");
    }
}

std::string send_url_post_request(
    const std::string& request_url,
    const std::string& api_key_to_use,
    const std::string& post_data
) {
    CURL* curl;
    CURLcode res;
    std::string response_string;

    debug_log("POST Request URL: " + request_url);
    debug_log("POST Data: " + post_data);

    curl = curl_easy_init();
    if (curl) {
        struct curl_slist* headers = nullptr;
        
        // Add headers
        if (!api_key_to_use.empty()) {
            std::string auth_header = "X-API-Key: " + api_key_to_use;
            headers = curl_slist_append(headers, auth_header.c_str());
        }
        headers = curl_slist_append(headers, "Content-Type: application/json");

        curl_easy_setopt(curl, CURLOPT_URL, request_url.c_str());
        curl_easy_setopt(curl, CURLOPT_POST, 1L);
        curl_easy_setopt(curl, CURLOPT_POSTFIELDS, post_data.c_str());
        curl_easy_setopt(curl, CURLOPT_HTTPHEADER, headers);
        curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, write_callback);
        curl_easy_setopt(curl, CURLOPT_WRITEDATA, &response_string);
        curl_easy_setopt(curl, CURLOPT_TIMEOUT, 30L);

        res = curl_easy_perform(curl);

        long response_code;
        curl_easy_getinfo(curl, CURLINFO_RESPONSE_CODE, &response_code);

        if (headers) {
            curl_slist_free_all(headers);
        }
        curl_easy_cleanup(curl);

        if (res != CURLE_OK) {
            throw PurpleAirAPIError("CURL error: " + std::string(curl_easy_strerror(res)));
        }

        if (!verify_request_status_codes(response_code) || has_api_error_payload(response_string)) {
            throw PurpleAirAPIError("HTTP error code: " + std::to_string(response_code) + ", Response: " + response_string);
        }

        return response_string;
    } else {
        throw PurpleAirAPIError("Failed to initialize CURL");
    }
}

std::string send_url_delete_request(
    const std::string& request_url,
    const std::string& api_key_to_use
) {
    CURL* curl;
    CURLcode res;
    std::string response_string;

    debug_log("DELETE Request URL: " + request_url);

    curl = curl_easy_init();
    if (curl) {
        struct curl_slist* headers = nullptr;
        
        // Add API key header
        if (!api_key_to_use.empty()) {
            std::string auth_header = "X-API-Key: " + api_key_to_use;
            headers = curl_slist_append(headers, auth_header.c_str());
        }

        curl_easy_setopt(curl, CURLOPT_URL, request_url.c_str());
        curl_easy_setopt(curl, CURLOPT_CUSTOMREQUEST, "DELETE");
        curl_easy_setopt(curl, CURLOPT_HTTPHEADER, headers);
        curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, write_callback);
        curl_easy_setopt(curl, CURLOPT_WRITEDATA, &response_string);
        curl_easy_setopt(curl, CURLOPT_TIMEOUT, 30L);

        res = curl_easy_perform(curl);

        long response_code;
        curl_easy_getinfo(curl, CURLINFO_RESPONSE_CODE, &response_code);

        if (headers) {
            curl_slist_free_all(headers);
        }
        curl_easy_cleanup(curl);

        if (res != CURLE_OK) {
            throw PurpleAirAPIError("CURL error: " + std::string(curl_easy_strerror(res)));
        }

        if (!verify_request_status_codes(response_code) || has_api_error_payload(response_string)) {
            throw PurpleAirAPIError("HTTP error code: " + std::to_string(response_code) + ", Response: " + response_string);
        }

        return response_string;
    } else {
        throw PurpleAirAPIError("Failed to initialize CURL");
    }
}

} // namespace PurpleAirAPI

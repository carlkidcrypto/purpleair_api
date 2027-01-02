#include "PurpleAirLocalAPI.h"
#include "PurpleAirAPIError.h"
#include "PurpleAirAPIHelpers.h"

#include <cctype>
#include <curl/curl.h>
#include <memory>

namespace PurpleAirAPI {

namespace {

constexpr std::size_t kBodyPeekBytes = 200;

struct CurlHandleDeleter {
    void operator()(CURL* handle) const noexcept {
        if (handle != nullptr) {
            curl_easy_cleanup(handle);
        }
    }
};

using CurlHandlePtr = std::unique_ptr<CURL, CurlHandleDeleter>;

size_t local_write_callback(void* contents, size_t size, size_t nmemb, std::string* userp) {
    const size_t total_size = size * nmemb;
    userp->append(static_cast<const char*>(contents), total_size);
    return total_size;
}

std::string trim_whitespace(const std::string& value) {
    std::size_t start = 0;
    while (start < value.size() &&
           std::isspace(static_cast<unsigned char>(value[start]))) {
        ++start;
    }
    std::size_t end = value.size();
    while (end > start &&
           std::isspace(static_cast<unsigned char>(value[end - 1]))) {
        --end;
    }
    return value.substr(start, end - start);
}

std::string fetch_local_once(const std::string& host, bool live, double timeout_s) {
    const std::string url = PurpleAirLocalAPI::build_local_sensor_url(host, live);

    CurlHandlePtr curl(curl_easy_init());
    if (!curl) {
        throw PurpleAirDeviceOfflineError("Failed to initialize CURL for " + host);
    }

    std::string raw_body;
    long http_code = 0;
    const long timeout_ms =
        timeout_s > 0.0 ? static_cast<long>(timeout_s * 1000.0) : 10000L;

    curl_easy_setopt(curl.get(), CURLOPT_URL, url.c_str());
    curl_easy_setopt(curl.get(), CURLOPT_WRITEFUNCTION, local_write_callback);
    curl_easy_setopt(curl.get(), CURLOPT_WRITEDATA, &raw_body);
    curl_easy_setopt(curl.get(), CURLOPT_FOLLOWLOCATION, 1L);
    curl_easy_setopt(curl.get(), CURLOPT_TIMEOUT_MS, timeout_ms);
    curl_easy_setopt(curl.get(), CURLOPT_NOSIGNAL, 1L);

    const CURLcode res = curl_easy_perform(curl.get());
    if (res == CURLE_OPERATION_TIMEDOUT) {
        throw PurpleAirDeviceTimeoutError("timed out waiting for " + host);
    }
    if (res != CURLE_OK) {
        throw PurpleAirDeviceOfflineError(
            "could not reach " + host + ": " + curl_easy_strerror(res));
    }

    curl_easy_getinfo(curl.get(), CURLINFO_RESPONSE_CODE, &http_code);
    if (http_code >= 400) {
        throw PurpleAirDeviceInvalidResponseError(
            host + " returned HTTP " + std::to_string(http_code));
    }

    const std::string sanitized = PurpleAirLocalAPI::sanitize_utf8_replace(raw_body);
    if (!PurpleAirLocalAPI::is_json_object_payload(sanitized)) {
        const std::string peek = sanitized.substr(0, kBodyPeekBytes);
        throw PurpleAirDeviceInvalidResponseError(
            "unexpected non-object JSON response from " + host + ": " + peek);
    }
    return sanitized;
}

} // namespace

PurpleAirLocalAPI::PurpleAirLocalAPI(const std::vector<std::string>& ipv4_address_list)
    : _ipv4_address_list(ipv4_address_list) {}

std::string PurpleAirLocalAPI::build_local_sensor_url(
    const std::string& host,
    bool live,
    bool use_https) {
    const std::string trimmed = trim_whitespace(host);
    if (trimmed.empty()) {
        throw PurpleAirAPIError("Must provide a non-empty host string");
    }
    // Local PurpleAir sensors are embedded IoT devices on private LAN subnets that
    // expose a plain daemon (<host>/json) without TLS. Passing a schemeless host/path
    // lets libcurl use its default local transport unless the caller opts into HTTPS.
    std::string url = (use_https ? "https://" : "") + trimmed + "/json";
    if (live) {
        url += "?live=true";
    }
    return url;
}

std::string PurpleAirLocalAPI::sanitize_utf8_replace(const std::string& raw) {
    std::string out;
    out.reserve(raw.size());
    const std::size_t n = raw.size();
    std::size_t i = 0;

    auto append_replacement = [&out]() {
        out.push_back(static_cast<char>(0xEF));
        out.push_back(static_cast<char>(0xBF));
        out.push_back(static_cast<char>(0xBD));
    };

    while (i < n) {
        const unsigned char c = static_cast<unsigned char>(raw[i]);
        if (c < 0x80) {
            out.push_back(static_cast<char>(c));
            ++i;
        } else if ((c & 0xE0) == 0xC0 && i + 1 < n) {
            const unsigned char c1 = static_cast<unsigned char>(raw[i + 1]);
            if ((c1 & 0xC0) == 0x80 && c >= 0xC2) {
                out.push_back(static_cast<char>(c));
                out.push_back(static_cast<char>(c1));
                i += 2;
            } else {
                append_replacement();
                ++i;
            }
        } else if ((c & 0xF0) == 0xE0 && i + 2 < n) {
            const unsigned char c1 = static_cast<unsigned char>(raw[i + 1]);
            const unsigned char c2 = static_cast<unsigned char>(raw[i + 2]);
            const bool valid =
                (c1 & 0xC0) == 0x80 && (c2 & 0xC0) == 0x80 &&
                !(c == 0xE0 && c1 < 0xA0) && !(c == 0xED && c1 >= 0xA0);
            if (valid) {
                out.push_back(static_cast<char>(c));
                out.push_back(static_cast<char>(c1));
                out.push_back(static_cast<char>(c2));
                i += 3;
            } else {
                append_replacement();
                ++i;
            }
        } else if ((c & 0xF8) == 0xF0 && i + 3 < n) {
            const unsigned char c1 = static_cast<unsigned char>(raw[i + 1]);
            const unsigned char c2 = static_cast<unsigned char>(raw[i + 2]);
            const unsigned char c3 = static_cast<unsigned char>(raw[i + 3]);
            const bool valid =
                (c1 & 0xC0) == 0x80 && (c2 & 0xC0) == 0x80 && (c3 & 0xC0) == 0x80 &&
                !(c == 0xF0 && c1 < 0x90) && !(c == 0xF4 && c1 >= 0x90) && c <= 0xF4;
            if (valid) {
                out.push_back(static_cast<char>(c));
                out.push_back(static_cast<char>(c1));
                out.push_back(static_cast<char>(c2));
                out.push_back(static_cast<char>(c3));
                i += 4;
            } else {
                append_replacement();
                ++i;
            }
        } else {
            append_replacement();
            ++i;
        }
    }
    return out;
}

bool PurpleAirLocalAPI::is_json_object_payload(const std::string& body) {
    const std::string trimmed = trim_whitespace(body);
    return trimmed.size() >= 2 && trimmed.front() == '{' && trimmed.back() == '}';
}

std::string PurpleAirLocalAPI::request_local_sensor_data(bool live, double timeout_s) {
    if (_ipv4_address_list.empty()) {
        throw PurpleAirAPIError("No IPv4 addresses provided for local API");
    }

    const std::string& host = _ipv4_address_list[0];
    const int max_attempts = live ? 1 : 2;
    for (int attempt = 1; attempt <= max_attempts; ++attempt) {
        try {
            return fetch_local_once(host, live, timeout_s);
        } catch (const PurpleAirDeviceTimeoutError&) {
            if (attempt >= max_attempts) {
                throw;
            }
        } catch (const PurpleAirDeviceOfflineError&) {
            if (attempt >= max_attempts) {
                throw;
            }
        }
    }
    throw PurpleAirDeviceOfflineError("could not reach " + host);
}

} // namespace PurpleAirAPI

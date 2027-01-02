#ifndef PURPLEAIR_LOCAL_API_H
#define PURPLEAIR_LOCAL_API_H

#include <string>
#include <vector>

namespace PurpleAirAPI {

/// Default total request timeout (seconds) for local LAN sensor HTTP requests.
constexpr double DEFAULT_LOCAL_REQUEST_TIMEOUT_S = 10.0;

/**
 * @brief Class for handling PurpleAir Local API requests
 */
class PurpleAirLocalAPI {
protected:
    std::vector<std::string> _ipv4_address_list;

public:
    /**
     * @brief Construct a new PurpleAirLocalAPI object
     * @param ipv4_address_list List of IPv4 addresses, hostnames, or host:port strings
     */
    explicit PurpleAirLocalAPI(
        const std::vector<std::string>& ipv4_address_list = std::vector<std::string>());

    /**
     * @brief Build the local sensor JSON endpoint for a host.
     *
     * Returns ``<host>/json`` (or ``<host>/json?live=true``) when ``use_https`` is
     * false so libcurl uses its default local HTTP transport for embedded LAN sensors
     * without TLS, or ``https://<host>/json[?live=true]`` when ``use_https`` is true
     * (e.g. behind a local TLS reverse proxy).
     *
     * @param host IPv4 address, hostname, host:port, or reverse-proxy prefix
     * @param live When true, append ?live=true for the raw latest reading
     * @param use_https When true, prepend ``https://`` (defaults to false)
     * @return std::string Formatted endpoint string accepted by libcurl CURLOPT_URL
     * @throws PurpleAirAPIError If host is empty or whitespace-only
     */
    static std::string build_local_sensor_url(
        const std::string& host,
        bool live = false,
        bool use_https = false);

    /**
     * @brief Replace invalid UTF-8 byte sequences with U+FFFD (EF BF BD).
     *
     * Handles non-UTF-8 firmware payloads (such as Latin-1 Wi-Fi SSIDs echoed in
     * the local /json response) without failing downstream JSON parsers.
     *
     * @param raw Raw response bytes
     * @return std::string Valid UTF-8 string
     */
    static std::string sanitize_utf8_replace(const std::string& raw);

    /**
     * @brief Check whether a response body is a JSON object (trimmed '{'...'}').
     * @param body Response text
     * @return true if the trimmed body starts with '{' and ends with '}'
     */
    static bool is_json_object_payload(const std::string& body);

    /**
     * @brief Request local sensor data from the configured sensor.
     *
     * Averaged requests (live=false) retry once on transient offline/timeout errors.
     * Live requests (live=true) make a single attempt with no retry to avoid
     * amplifying PA-II outbound-upload block windows.
     *
     * @param live When true, request /json?live=true with no retry
     * @param timeout_s Total request timeout in seconds (default 10.0)
     * @return std::string Local sensor data as UTF-8 sanitized JSON string
     */
    std::string request_local_sensor_data(
        bool live = false,
        double timeout_s = DEFAULT_LOCAL_REQUEST_TIMEOUT_S);

    virtual ~PurpleAirLocalAPI() = default;
};

} // namespace PurpleAirAPI

#endif // PURPLEAIR_LOCAL_API_H

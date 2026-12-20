#ifndef PURPLEAIR_READ_API_H
#define PURPLEAIR_READ_API_H

#include <string>

namespace PurpleAirAPI {

/**
 * @brief Class for handling PurpleAir Read API requests
 */
class PurpleAirReadAPI {
protected:
    std::string _your_api_read_key;
    std::string _base_api_v1_request_string;

public:
    /**
     * @brief Construct a new PurpleAirReadAPI object
     * @param api_read_key API read key
     */
    explicit PurpleAirReadAPI(const std::string& api_read_key = "");

    /**
     * @brief Request sensor data for a single sensor
     * @param sensor_index Sensor index
     * @param read_key Optional read key for private sensors
     * @param fields Optional fields to include
     * @return std::string Sensor data as JSON string
     */
    std::string request_sensor_data(
        int sensor_index,
        const std::string& read_key = "",
        const std::string& fields = ""
    );

    /**
     * @brief Request data from multiple sensors
     * @param fields Fields to include
     * @param location_type Optional location type filter
     * @param read_keys Optional read keys for private sensors
     * @param show_only Optional show only filter
     * @param modified_since Optional modified since filter
     * @param max_age Optional max age filter
     * @param nwlng Optional northwest longitude
     * @param nwlat Optional northwest latitude
     * @param selng Optional southeast longitude
     * @param selat Optional southeast latitude
     * @return std::string Multiple sensors data as JSON string
     */
    std::string request_multiple_sensors_data(
        const std::string& fields,
        const std::string& location_type = "",
        const std::string& read_keys = "",
        const std::string& show_only = "",
        const std::string& modified_since = "",
        int max_age = 0,
        const std::string& nwlng = "",
        const std::string& nwlat = "",
        const std::string& selng = "",
        const std::string& selat = ""
    );

    /**
     * @brief Request sensor history data
     * @param sensor_index Sensor index
     * @param read_key Optional read key for private sensors
     * @param start_timestamp Start timestamp
     * @param end_timestamp End timestamp
     * @param average Optional average period
     * @param fields Optional fields to include (supports |dN decimal precision)
     * @param privacy Optional privacy mode ("auto", "public", "private", or "both", API v1.0.12+)
     * @param csv_data_format If true, query /history/csv instead of /history
     * @return std::string Sensor history data as JSON or CSV string
     */
    std::string request_sensor_history(
        int sensor_index,
        const std::string& read_key,
        int start_timestamp,
        int end_timestamp,
        int average = 0,
        const std::string& fields = "",
        const std::string& privacy = "",
        bool csv_data_format = false
    );

    /**
     * @brief Retrieve a list of all members of a specified group (GET /v1/groups/:group_id)
     * @param group_id The group_id of the requested group
     * @return std::string Group detail data as JSON string
     */
    std::string request_group_detail_data(int group_id);

    /**
     * @brief Retrieve a list of all groups owned by the API key (GET /v1/groups)
     * @return std::string Groups list data as JSON string
     */
    std::string request_group_list_data();

    /**
     * @brief Retrieve data for a specific group member (GET /v1/groups/:group_id/members/:member_id)
     * @param group_id The group's unique ID
     * @param member_id The member's unique ID
     * @param fields Optional fields to include (supports |dN decimal precision)
     * @return std::string Member data as JSON string
     */
    std::string request_member_data(
        int group_id,
        int member_id,
        const std::string& fields = ""
    );

    /**
     * @brief Retrieve historic data for a group member (GET /v1/groups/:group_id/members/:member_id/history[/csv])
     * @param group_id The group's unique ID
     * @param member_id The member's unique ID
     * @param fields Fields to include
     * @param privacy Optional privacy mode ("auto", "public", "private", or "both")
     * @param start_timestamp Optional start UNIX timestamp (0 to omit)
     * @param end_timestamp Optional end UNIX timestamp (0 to omit)
     * @param average Optional average period in minutes (0 to omit)
     * @param csv_data_format If true, query /history/csv instead of /history
     * @return std::string Member historic data as JSON or CSV string
     */
    std::string request_member_historic_data(
        int group_id,
        int member_id,
        const std::string& fields,
        const std::string& privacy = "",
        int start_timestamp = 0,
        int end_timestamp = 0,
        int average = 0,
        bool csv_data_format = false
    );

    /**
     * @brief Retrieve data for multiple members of a group (GET /v1/groups/:group_id/members)
     * @param group_id The group's unique ID
     * @param fields Fields to include
     * @param location_type Optional location type filter
     * @param read_keys Optional read keys for private sensors
     * @param show_only Optional show only filter
     * @param modified_since Optional modified since filter
     * @param max_age Optional max age filter (0 to omit)
     * @param nwlng Optional northwest longitude
     * @param nwlat Optional northwest latitude
     * @param selng Optional southeast longitude
     * @param selat Optional southeast latitude
     * @return std::string Group members data as JSON string
     */
    std::string request_members_data(
        int group_id,
        const std::string& fields,
        const std::string& location_type = "",
        const std::string& read_keys = "",
        const std::string& show_only = "",
        const std::string& modified_since = "",
        int max_age = 0,
        const std::string& nwlng = "",
        const std::string& nwlat = "",
        const std::string& selng = "",
        const std::string& selat = ""
    );

    /**
     * @brief Retrieve organization metadata, remaining points, and consumption rate (GET /v1/organization, API v1.0.13+)
     * @return std::string Organization data as JSON string
     */
    std::string request_organization_data();

    /**
     * @brief Check validity and key type of the configured API key (GET /v1/keys)
     * @return std::string API key info as JSON string
     */
    std::string request_check_api_key();

    virtual ~PurpleAirReadAPI() = default;
};

} // namespace PurpleAirAPI

#endif // PURPLEAIR_READ_API_H

#ifndef PURPLEAIR_WRITE_API_H
#define PURPLEAIR_WRITE_API_H

#include <string>

namespace PurpleAirAPI {

/**
 * @brief Class for handling PurpleAir Write API requests
 */
class PurpleAirWriteAPI {
protected:
    std::string _your_api_write_key;
    std::string _base_api_v1_request_string;

public:
    /**
     * @brief Construct a new PurpleAirWriteAPI object
     * @param api_write_key API write key
     */
    explicit PurpleAirWriteAPI(const std::string& api_write_key = "");

    /**
     * @brief Create a new group (POST /v1/groups)
     * @param name Name of the group to create
     * @return std::string Response data as JSON string
     */
    std::string post_create_group_data(const std::string& name);

    /**
     * @brief Create a new member in a group (POST /v1/groups/:group_id/members)
     * Supports three combinations matching PurpleAir API v1:
     *  - Option 1 (public sensor by sensor_id): sensor_id non-empty, sensor_index == 0, owner_email empty
     *  - Option 2 (sensor by sensor_index): sensor_index > 0, sensor_id empty, owner_email empty
     *  - Option 3 (private sensor by sensor_id + owner_email): sensor_id & owner_email non-empty, optional location_type (0 or 1, -1 to omit)
     * @param group_id Group ID owned by the API key
     * @param sensor_index Optional sensor_index (> 0 for Option 2)
     * @param sensor_id Optional sensor_id label string (Options 1 & 3)
     * @param owner_email Optional owner email (Option 3)
     * @param location_type Optional location type: 0 = Outside, 1 = Inside, -1 = omit
     * @return std::string Response data as JSON string
     */
    std::string post_create_group_member(
        int group_id,
        int sensor_index = 0,
        const std::string& sensor_id = "",
        const std::string& owner_email = "",
        int location_type = -1
    );

    /**
     * @brief Delete a group (DELETE /v1/groups/:group_id)
     * @param group_id Group ID to delete
     * @return std::string Response data as JSON string
     */
    std::string post_delete_group(int group_id);

    /**
     * @brief Delete a member from a group (DELETE /v1/groups/:group_id/members/:member_id)
     * @param group_id Group ID containing the member
     * @param member_id Member ID to delete
     * @return std::string Response data as JSON string
     */
    std::string post_delete_member(int group_id, int member_id);

    /**
     * @brief Create a new member (legacy overload preserved for backwards compatibility)
     * @param sensor_index Sensor index
     * @return std::string Response data as JSON string
     */
    std::string post_create_member(int sensor_index);

    /**
     * @brief Delete a member (legacy overload preserved for backwards compatibility)
     * @param member_id Member ID to delete
     * @return std::string Response data as JSON string
     */
    std::string delete_member(int member_id);

    virtual ~PurpleAirWriteAPI() = default;
};

} // namespace PurpleAirAPI

#endif // PURPLEAIR_WRITE_API_H

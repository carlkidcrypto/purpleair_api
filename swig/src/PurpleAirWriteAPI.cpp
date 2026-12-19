#include "PurpleAirWriteAPI.h"
#include "PurpleAirAPIError.h"
#include "PurpleAirAPIHelpers.h"

namespace PurpleAirAPI {

namespace {

std::string escape_json_string(const std::string& input) {
    std::string out;
    out.reserve(input.size() + 4);
    for (char c : input) {
        switch (c) {
            case '"':  out += "\\\""; break;
            case '\\': out += "\\\\"; break;
            case '\n': out += "\\n";  break;
            case '\r': out += "\\r";  break;
            case '\t': out += "\\t";  break;
            default:   out += c;      break;
        }
    }
    return out;
}

} // namespace

PurpleAirWriteAPI::PurpleAirWriteAPI(const std::string& api_write_key)
    : _your_api_write_key(api_write_key),
      _base_api_v1_request_string("https://api.purpleair.com/v1/") {
}

std::string PurpleAirWriteAPI::post_create_group_data(const std::string& name) {
    std::string request_url = _base_api_v1_request_string + "groups";
    std::string post_data = "{\"name\": \"" + escape_json_string(name) + "\"}";
    return send_url_post_request(request_url, _your_api_write_key, post_data);
}

std::string PurpleAirWriteAPI::post_create_group_member(
    int group_id,
    int sensor_index,
    const std::string& sensor_id,
    const std::string& owner_email,
    int location_type
) {
    std::string request_url = _base_api_v1_request_string + "groups/" +
                              std::to_string(group_id) + "/members";

    std::string post_data;
    if (sensor_index == 0 && !sensor_id.empty() && owner_email.empty() && location_type < 0) {
        // Option 1: public sensor by sensor_id
        post_data = "{\"sensor_id\": \"" + escape_json_string(sensor_id) + "\"}";
    } else if (sensor_index > 0 && sensor_id.empty() && owner_email.empty() && location_type < 0) {
        // Option 2: sensor by sensor_index
        post_data = "{\"sensor_index\": " + std::to_string(sensor_index) + "}";
    } else if (sensor_index == 0 && !sensor_id.empty() && !owner_email.empty()) {
        // Option 3: private sensor by sensor_id + owner_email (+ optional location_type)
        post_data = "{\"sensor_id\": \"" + escape_json_string(sensor_id) +
                    "\", \"owner_email\": \"" + escape_json_string(owner_email) + "\"";
        if (location_type >= 0) {
            post_data += ", \"location_type\": " + std::to_string(location_type);
        }
        post_data += "}";
    } else {
        throw PurpleAirAPIError("Invalid configuration of method parameters!");
    }

    return send_url_post_request(request_url, _your_api_write_key, post_data);
}

std::string PurpleAirWriteAPI::post_delete_group(int group_id) {
    std::string request_url = _base_api_v1_request_string + "groups/" + std::to_string(group_id);
    return send_url_delete_request(request_url, _your_api_write_key);
}

std::string PurpleAirWriteAPI::post_delete_member(int group_id, int member_id) {
    std::string request_url = _base_api_v1_request_string + "groups/" +
                              std::to_string(group_id) + "/members/" +
                              std::to_string(member_id);
    return send_url_delete_request(request_url, _your_api_write_key);
}

std::string PurpleAirWriteAPI::post_create_member(int sensor_index) {
    std::string request_url = _base_api_v1_request_string + "members";
    
    // Create JSON payload
    std::string post_data = "{\"sensor_index\": " + std::to_string(sensor_index) + "}";
    
    return send_url_post_request(request_url, _your_api_write_key, post_data);
}

std::string PurpleAirWriteAPI::delete_member(int member_id) {
    std::string request_url = _base_api_v1_request_string + "members/" + std::to_string(member_id);
    
    return send_url_delete_request(request_url, _your_api_write_key);
}

} // namespace PurpleAirAPI

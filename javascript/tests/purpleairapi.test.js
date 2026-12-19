/**
 * PurpleAir API Tests - JavaScript
 * Migrated from Python unit tests
 */

describe("PurpleAirAPI", () => {
  const {
    PurpleAirReadAPI,
    PurpleAirWriteAPI,
    PurpleAirLocalAPI,
    PurpleAirAPIError,
    StringMap,
    StringVector,
    verify_request_status_codes,
    has_api_error_payload,
    get_accepted_field_names,
  } = require("../index");

  describe("PurpleAirReadAPI", () => {
    test("should create PurpleAirReadAPI with valid read key", () => {
      const api = new PurpleAirReadAPI("test_read_key_123");
      expect(api).toBeDefined();
    });

    test("should request sensor data", () => {
      const api = new PurpleAirReadAPI("test_read_key_123");
      // Note: This would need mocking in real tests
      // For now, we just verify the method exists
      expect(typeof api.request_sensor_data).toBe("function");
    });

    test("should request multiple sensors data", () => {
      const api = new PurpleAirReadAPI("test_read_key_123");
      expect(typeof api.request_multiple_sensors_data).toBe("function");
    });

    test("should request sensor history", () => {
      const api = new PurpleAirReadAPI("test_read_key_123");
      expect(typeof api.request_sensor_history).toBe("function");
    });

    test("should expose request_organization_data and request_check_api_key", () => {
      const api = new PurpleAirReadAPI("test_read_key_123");
      expect(typeof api.request_organization_data).toBe("function");
      expect(typeof api.request_check_api_key).toBe("function");
    });

    test("should expose Groups read and member history methods", () => {
      const api = new PurpleAirReadAPI("test_read_key_123");
      expect(typeof api.request_group_detail_data).toBe("function");
      expect(typeof api.request_group_list_data).toBe("function");
      expect(typeof api.request_member_data).toBe("function");
      expect(typeof api.request_member_historic_data).toBe("function");
      expect(typeof api.request_members_data).toBe("function");
    });
  });

  describe("PurpleAirWriteAPI", () => {
    test("should create PurpleAirWriteAPI with valid write key", () => {
      const api = new PurpleAirWriteAPI("test_write_key_123");
      expect(api).toBeDefined();
    });

    test("should have post_create_member method", () => {
      const api = new PurpleAirWriteAPI("test_write_key_123");
      expect(typeof api.post_create_member).toBe("function");
    });

    test("should have delete_member method", () => {
      const api = new PurpleAirWriteAPI("test_write_key_123");
      expect(typeof api.delete_member).toBe("function");
    });

    test("should expose Groups write methods and validate post_create_group_member params", () => {
      const api = new PurpleAirWriteAPI("test_write_key_123");
      expect(typeof api.post_create_group_data).toBe("function");
      expect(typeof api.post_create_group_member).toBe("function");
      expect(typeof api.post_delete_group).toBe("function");
      expect(typeof api.post_delete_member).toBe("function");
      expect(() => api.post_create_group_member(1234)).toThrow();
    });
  });

  describe("PurpleAirLocalAPI", () => {
    test("should create PurpleAirLocalAPI with IP address list", () => {
      const api = new PurpleAirLocalAPI(["192.168.1.100"]);
      expect(api).toBeDefined();
    });

    test("should create PurpleAirLocalAPI with StringVector instance", () => {
      const vec = new StringVector();
      vec.add("192.168.1.100");
      const api = new PurpleAirLocalAPI(vec);
      expect(api).toBeDefined();
    });

    test("should create PurpleAirLocalAPI without arguments", () => {
      const api = new PurpleAirLocalAPI();
      expect(api).toBeDefined();
    });

    test("should have request_local_sensor_data method", () => {
      const api = new PurpleAirLocalAPI(["192.168.1.100"]);
      expect(typeof api.request_local_sensor_data).toBe("function");
    });

    test("should throw error with empty IP list", () => {
      const api = new PurpleAirLocalAPI([]);
      expect(() => {
        api.request_local_sensor_data();
      }).toThrow();
    });
  });

  describe("StringMap and StringVector", () => {
    test("should create StringMap instance", () => {
      const map = new StringMap();
      expect(map).toBeDefined();
    });

    test("should create StringVector instance and add elements", () => {
      const vec = new StringVector();
      expect(vec).toBeDefined();
      vec.add("test_item");
      expect(vec.size()).toBe(1);
    });
  });

  describe("PurpleAirAPIHelpers (v1.2.x parity)", () => {
    test("should verify 204 success and 402/405/415/429 error status codes", () => {
      expect(verify_request_status_codes(200)).toBe(true);
      expect(verify_request_status_codes(204)).toBe(true);
      expect(verify_request_status_codes(402)).toBe(false);
      expect(verify_request_status_codes(405)).toBe(false);
      expect(verify_request_status_codes(415)).toBe(false);
      expect(verify_request_status_codes(429)).toBe(false);
    });

    test("should detect HTTP 200 DataInitializingError JSON payload", () => {
      expect(
        has_api_error_payload(
          '{"api_version":"V1.2.2","error":"DataInitializingError","description":"Retry"}',
        ),
      ).toBe(true);
      expect(has_api_error_payload('{"sensor":{"name":"ok"}}')).toBe(false);
      expect(has_api_error_payload("time_stamp,pm2.5\n1700000000,3.2\n")).toBe(
        false,
      );
    });

    test("should expose visibility/haze fields in get_accepted_field_names", () => {
      const fieldsVec = get_accepted_field_names();
      const fields = [];
      for (let i = 0; i < fieldsVec.size(); i++) {
        fields.push(fieldsVec.get(i));
      }
      expect(fields).toContain("scattering_coefficient");
      expect(fields).toContain("deciviews");
      expect(fields).toContain("visual_range");
    });
  });

  describe("PurpleAirAPIError", () => {
    test("should create custom error", () => {
      const error = new PurpleAirAPIError("Test error message");
      expect(error).toBeDefined();
      expect(error.get_message()).toBe("Test error message");
    });
  });
});

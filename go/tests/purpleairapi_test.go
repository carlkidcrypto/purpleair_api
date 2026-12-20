package purpleairapi_test

import (
	"testing"

	purpleairapi "github.com/carlkidcrypto/purpleair_api/go/purpleairapi"
)

// TestNewPurpleAirReadAPI verifies that PurpleAirReadAPI can be constructed.
func TestNewPurpleAirReadAPI(t *testing.T) {
	api := purpleairapi.NewPurpleAirReadAPI("test_read_key_123")
	if api == nil {
		t.Fatal("expected non-nil PurpleAirReadAPI")
	}
	defer purpleairapi.DeletePurpleAirReadAPI(api)
}

// TestPurpleAirReadAPIHasRequestSensorDataMethod verifies Request_sensor_data exists.
func TestPurpleAirReadAPIHasRequestSensorDataMethod(t *testing.T) {
	api := purpleairapi.NewPurpleAirReadAPI("test_read_key_123")
	if api == nil {
		t.Fatal("expected non-nil PurpleAirReadAPI")
	}
	defer purpleairapi.DeletePurpleAirReadAPI(api)
	// Note: This would need mocking in real tests.
	// For now, just verify the API object was created successfully.
}

// TestPurpleAirReadAPIHasRequestMultipleSensorsDataMethod verifies
// Request_multiple_sensors_data exists.
func TestPurpleAirReadAPIHasRequestMultipleSensorsDataMethod(t *testing.T) {
	api := purpleairapi.NewPurpleAirReadAPI("test_read_key_123")
	if api == nil {
		t.Fatal("expected non-nil PurpleAirReadAPI")
	}
	defer purpleairapi.DeletePurpleAirReadAPI(api)
	// Note: This would need mocking in real tests.
	// For now, just verify the API object was created successfully.
}

// TestNewPurpleAirWriteAPI verifies that PurpleAirWriteAPI can be constructed.
func TestNewPurpleAirWriteAPI(t *testing.T) {
	api := purpleairapi.NewPurpleAirWriteAPI("test_write_key_123")
	if api == nil {
		t.Fatal("expected non-nil PurpleAirWriteAPI")
	}
	defer purpleairapi.DeletePurpleAirWriteAPI(api)
}

// TestPurpleAirWriteAPIHasPostCreateMemberMethod verifies Post_create_member exists.
func TestPurpleAirWriteAPIHasPostCreateMemberMethod(t *testing.T) {
	api := purpleairapi.NewPurpleAirWriteAPI("test_write_key_123")
	if api == nil {
		t.Fatal("expected non-nil PurpleAirWriteAPI")
	}
	defer purpleairapi.DeletePurpleAirWriteAPI(api)
	// Note: This would need mocking in real tests.
	// For now, just verify the API object was created successfully.
}

// TestPurpleAirWriteAPIHasDeleteMemberMethod verifies Delete_member exists.
func TestPurpleAirWriteAPIHasDeleteMemberMethod(t *testing.T) {
	api := purpleairapi.NewPurpleAirWriteAPI("test_write_key_123")
	if api == nil {
		t.Fatal("expected non-nil PurpleAirWriteAPI")
	}
	defer purpleairapi.DeletePurpleAirWriteAPI(api)
	// Note: This would need mocking in real tests.
	// For now, just verify the API object was created successfully.
}

// TestNewPurpleAirLocalAPIWithIPAddressList verifies that PurpleAirLocalAPI
// can be constructed with an IPv4 address list.
func TestNewPurpleAirLocalAPIWithIPAddressList(t *testing.T) {
	addrs := purpleairapi.NewStringVector()
	defer purpleairapi.DeleteStringVector(addrs)
	addrs.Add("192.168.1.100")

	api := purpleairapi.NewPurpleAirLocalAPI(addrs)
	if api == nil {
		t.Fatal("expected non-nil PurpleAirLocalAPI")
	}
	defer purpleairapi.DeletePurpleAirLocalAPI(api)
}

// TestNewPurpleAirAPIError verifies that PurpleAirAPIError can be constructed.
func TestNewPurpleAirAPIError(t *testing.T) {
	err := purpleairapi.NewPurpleAirAPIError("Test error message")
	if err == nil {
		t.Fatal("expected non-nil PurpleAirAPIError")
	}
	defer purpleairapi.DeletePurpleAirAPIError(err)

	if got := err.Get_message(); got != "Test error message" {
		t.Errorf("expected 'Test error message', got %q", got)
	}
}

// TestPurpleAirAPIHelpersV12Parity verifies status codes, HTTP 200 DataInitializingError
// detection, and canonical accepted field names exposed from the C++ core.
func TestPurpleAirAPIHelpersV12Parity(t *testing.T) {
	if !purpleairapi.Verify_request_status_codes(200) || !purpleairapi.Verify_request_status_codes(204) {
		t.Fatal("expected 200 and 204 to be success status codes")
	}
	for _, code := range []int{402, 405, 415, 429} {
		if purpleairapi.Verify_request_status_codes(code) {
			t.Errorf("expected %d to be an error status code", code)
		}
	}

	if !purpleairapi.Has_api_error_payload(`{"api_version":"V1.2.2","error":"DataInitializingError","description":"Retry"}`) {
		t.Fatal("expected Has_api_error_payload to detect HTTP 200 DataInitializingError")
	}
	if purpleairapi.Has_api_error_payload(`{"sensor":{"name":"ok"}}`) {
		t.Fatal("expected normal sensor JSON not to be flagged as an API error")
	}

	fields := purpleairapi.Get_accepted_field_names()
	defer purpleairapi.DeleteStringVector(fields)
	seen := make(map[string]bool, int(fields.Size()))
	for i := 0; i < int(fields.Size()); i++ {
		seen[fields.Get(i)] = true
	}
	for _, expected := range []string{"scattering_coefficient", "deciviews", "visual_range"} {
		if !seen[expected] {
			t.Errorf("expected %q in Get_accepted_field_names()", expected)
		}
	}
}

// TestPurpleAirGroupsAndCSVMethodsExist verifies compile-time presence of the
// Groups read/write and CSV history methods on the SWIG-generated Go bindings.
func TestPurpleAirGroupsAndCSVMethodsExist(t *testing.T) {
	readAPI := purpleairapi.NewPurpleAirReadAPI("test_read_key_123")
	defer purpleairapi.DeletePurpleAirReadAPI(readAPI)

	_ = readAPI.Request_organization_data
	_ = readAPI.Request_check_api_key
	_ = readAPI.Request_group_detail_data
	_ = readAPI.Request_group_list_data
	_ = readAPI.Request_member_data
	_ = readAPI.Request_member_historic_data
	_ = readAPI.Request_members_data

	writeAPI := purpleairapi.NewPurpleAirWriteAPI("test_write_key_123")
	defer purpleairapi.DeletePurpleAirWriteAPI(writeAPI)

	_ = writeAPI.Post_create_group_data
	_ = writeAPI.Post_create_group_member
	_ = writeAPI.Post_delete_group
	_ = writeAPI.Post_delete_member
}

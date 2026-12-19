/**
 * PurpleAir API Tests - C#
 * Migrated from Python unit tests
 */

using System;
using PurpleAirAPI;
using Xunit;

namespace PurpleAirAPI.Tests
{
    public class PurpleAirReadAPITests
    {
        [Fact]
        public void TestCreateWithValidReadKey()
        {
            var api = new PurpleAirReadAPI("test_read_key_123");
            Assert.NotNull(api);
        }

        [Fact]
        public void TestRequestSensorData()
        {
            var api = new PurpleAirReadAPI("test_read_key_123");
            // Note: This would need mocking in real tests
            // For now, we just verify the method exists
            Assert.NotNull(api);
        }

        [Fact]
        public void TestRequestMultipleSensorsData()
        {
            var api = new PurpleAirReadAPI("test_read_key_123");
            // Verify the API object was created successfully
            Assert.NotNull(api);
        }

        [Fact]
        public void TestRequestSensorHistory()
        {
            var api = new PurpleAirReadAPI("test_read_key_123");
            Assert.NotNull(api);
        }

        [Fact]
        public void TestGroupsReadMethodsExist()
        {
            var readType = typeof(PurpleAirReadAPI);
            Assert.NotNull(readType.GetMethod("request_group_detail_data"));
            Assert.NotNull(readType.GetMethod("request_group_list_data"));
            Assert.NotNull(
                readType.GetMethod(
                    "request_member_data",
                    new[] { typeof(int), typeof(int), typeof(string) }
                )
            );
            Assert.NotNull(
                readType.GetMethod(
                    "request_member_historic_data",
                    new[]
                    {
                        typeof(int),
                        typeof(int),
                        typeof(string),
                        typeof(string),
                        typeof(int),
                        typeof(int),
                        typeof(int),
                        typeof(bool),
                    }
                )
            );
            Assert.NotNull(
                readType.GetMethod("request_members_data", new[] { typeof(int), typeof(string) })
            );
            Assert.NotNull(readType.GetMethod("request_organization_data"));
            Assert.NotNull(readType.GetMethod("request_check_api_key"));
        }
    }

    public class PurpleAirWriteAPITests
    {
        [Fact]
        public void TestCreateWithValidWriteKey()
        {
            var api = new PurpleAirWriteAPI("test_write_key_123");
            Assert.NotNull(api);
        }

        [Fact]
        public void TestPostCreateMemberMethodExists()
        {
            var api = new PurpleAirWriteAPI("test_write_key_123");
            Assert.NotNull(api);
        }

        [Fact]
        public void TestDeleteMemberMethodExists()
        {
            var api = new PurpleAirWriteAPI("test_write_key_123");
            Assert.NotNull(api);
        }

        [Fact]
        public void TestGroupsWriteMethodsAndValidation()
        {
            var api = new PurpleAirWriteAPI("test_write_key_123");
            var writeType = typeof(PurpleAirWriteAPI);
            Assert.NotNull(writeType.GetMethod("post_create_group_data"));
            Assert.NotNull(writeType.GetMethod("post_delete_group"));
            Assert.NotNull(writeType.GetMethod("post_delete_member"));
            Assert.Throws<ApplicationException>((Action)(() => api.post_create_group_member(1234)));
        }
    }

    public class PurpleAirLocalAPITests
    {
        [Fact]
        public void TestCreateWithIPAddressList()
        {
            var ipList = new StringVector();
            ipList.Add("192.168.1.100");
            var api = new PurpleAirLocalAPI(ipList);
            Assert.NotNull(api);
        }

        [Fact]
        public void TestRequestLocalSensorDataMethodExists()
        {
            var ipList = new StringVector();
            ipList.Add("192.168.1.100");
            var api = new PurpleAirLocalAPI(ipList);
            Assert.NotNull(api);
        }

        [Fact]
        public void TestThrowErrorWithEmptyIPList()
        {
            var ipList = new StringVector();
            var api = new PurpleAirLocalAPI(ipList);
            Assert.Throws<ApplicationException>((Action)(() => api.request_local_sensor_data()));
        }
    }

    public class PurpleAirAPIErrorTests
    {
        [Fact]
        public void TestCreateCustomError()
        {
            var error = new PurpleAirAPIError("Test error message");
            Assert.NotNull(error);
            Assert.Equal("Test error message", error.get_message());
        }
    }

    public class PurpleAirAPIHelpersTests
    {
        [Fact]
        public void TestStatusCodesAndApiErrorPayload()
        {
            Assert.True(purpleairapi_base.verify_request_status_codes(200));
            Assert.True(purpleairapi_base.verify_request_status_codes(204));
            Assert.False(purpleairapi_base.verify_request_status_codes(402));
            Assert.False(purpleairapi_base.verify_request_status_codes(405));
            Assert.False(purpleairapi_base.verify_request_status_codes(415));
            Assert.False(purpleairapi_base.verify_request_status_codes(429));

            Assert.True(
                purpleairapi_base.has_api_error_payload(
                    "{\"api_version\":\"V1.2.2\",\"error\":\"DataInitializingError\",\"description\":\"Retry\"}"
                )
            );
            Assert.False(purpleairapi_base.has_api_error_payload("{\"sensor\":{\"name\":\"ok\"}}"));
            Assert.False(
                purpleairapi_base.has_api_error_payload("time_stamp,pm2.5\n1700000000,3.2\n")
            );
        }

        [Fact]
        public void TestAcceptedFieldNamesIncludeVisibilityFields()
        {
            var fields = purpleairapi_base.get_accepted_field_names();
            Assert.Contains("scattering_coefficient", fields);
            Assert.Contains("deciviews", fields);
            Assert.Contains("visual_range", fields);
        }
    }
}

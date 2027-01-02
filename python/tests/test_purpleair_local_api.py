#!/usr/bin/env python3

"""
Copyright 2023 carlkidcrypto, All rights reserved.
"""

import unittest
from types import SimpleNamespace
from unittest.mock import patch
import requests_mock
import sys

sys.path.append("../")

from purpleair_api.PurpleAirAPIError import (
    PurpleAirAPIError,
    PurpleAirDeviceError,
    PurpleAirDeviceInvalidResponseError,
    PurpleAirDeviceOfflineError,
    PurpleAirDeviceTimeoutError,
)
from purpleair_api.PurpleAirLocalAPI import (
    AsyncPurpleAirLocalAPI,
    PurpleAirLocalAPI,
)


class PurpleAirLocalAPITest(unittest.TestCase):
    def setUp(self):
        self.pala = PurpleAirLocalAPI(["192.168.1.2"])

    def tearDown(self):
        self.pala = None

    def test_request_local_sensor_data_ip_provided(self):
        """
        Test that we can provided a valid ip address. And that the url is formatted as expected.
        """

        # Setup
        fake_url_request = "http://192.168.1.2/json"

        # Action and Expected Result
        with requests_mock.Mocker() as m:
            m.get(
                fake_url_request,
                text='{"test": 5}',
                status_code=200,
            )
            self.pala.request_local_sensor_data()

    def test_request_local_sensor_data_none_ip_provided(self):
        """
        Test that providing no IP address results in a `PurpleAirAPIError`
        """

        # Setup,  Action, and Expected Result
        with self.assertRaises(PurpleAirAPIError):
            self.pala = PurpleAirLocalAPI(None)

    def test_request_local_sensor_data_empty_list_ip_provided(self):
        """
        Test that providing no IP address results in a `PurpleAirAPIError`
        """

        # Setup,  Action, and Expected Result
        with self.assertRaises(PurpleAirAPIError):
            self.pala = PurpleAirLocalAPI(None)

        with self.assertRaises(PurpleAirAPIError):
            self.pala = PurpleAirLocalAPI(["", ""])

        with self.assertRaises(PurpleAirAPIError):
            self.pala = PurpleAirLocalAPI({})

    def test_request_local_sensor_data_too_long_ip_provided(self):
        """
        Test that providing an IP address longer than 15 characters results in a `PurpleAirAPIError`.
        """

        # An address of 16 chars exercises the len(address) > 15 branch
        with self.assertRaises(PurpleAirAPIError):
            PurpleAirLocalAPI(["192.168.1.100000"])

    def test_request_local_sensor_data_empty_list(self):
        """
        Test that an empty list is accepted (no validation error) and that
        request_local_sensor_data returns an empty dict.
        """

        # Setup — empty list passes type check and for-loop body never executes
        pala = PurpleAirLocalAPI([])

        # Action
        retval = pala.request_local_sensor_data()

        # Expected Result
        self.assertEqual(retval, {})

    def test_request_local_sensor_data_multiple_ips(self):
        """
        Test that we can request data from multiple sensors at once.
        """

        # Setup
        pala = PurpleAirLocalAPI(["192.168.1.2", "192.168.1.3"])
        fake_url_1 = "http://192.168.1.2/json"
        fake_url_2 = "http://192.168.1.3/json"

        # Action and Expected Result
        with requests_mock.Mocker() as m:
            m.get(fake_url_1, text='{"sensor": 1}', status_code=200)
            m.get(fake_url_2, text='{"sensor": 2}', status_code=200)
            retval = pala.request_local_sensor_data()

        self.assertEqual(len(retval), 2)
        self.assertIn("192.168.1.2", retval)
        self.assertIn("192.168.1.3", retval)

    def test_request_local_sensor_data_offline_raises_device_offline_error(self):
        """
        Test that an unreachable sensor raises PurpleAirDeviceOfflineError.
        """
        pala = PurpleAirLocalAPI(["192.168.1.2"])
        fake_url = "http://192.168.1.2/json"

        with requests_mock.Mocker() as m:
            m.get(fake_url, exc=Exception("Connection refused"))
            with self.assertRaises(PurpleAirDeviceOfflineError) as ctx:
                pala.request_local_sensor_data()

        self.assertIn("192.168.1.2", str(ctx.exception))
        self.assertIsInstance(ctx.exception, PurpleAirDeviceError)
        self.assertIsInstance(ctx.exception, PurpleAirAPIError)

    def test_request_local_sensor_data_bulk_offline_raises_device_offline_error(self):
        """
        Test that an unreachable sensor in a bulk poll raises PurpleAirDeviceOfflineError.
        """
        pala = PurpleAirLocalAPI(["192.168.1.2", "192.168.1.3"])
        fake_url_1 = "http://192.168.1.2/json"
        fake_url_2 = "http://192.168.1.3/json"

        with requests_mock.Mocker() as m:
            m.get(fake_url_1, exc=Exception("No route to host"))
            m.get(fake_url_2, text='{"sensor": 2}', status_code=200)
            with self.assertRaises(PurpleAirDeviceOfflineError):
                pala.request_local_sensor_data()


class _FakeResponse:
    """Minimal async context manager emulating an aiohttp ClientResponse."""

    def __init__(self, *, status=200, body="{}", exc_on_enter=None):
        self.status = status
        self._body = body
        self._exc_on_enter = exc_on_enter
        self.text_errors_arg = None

    async def __aenter__(self):
        if self._exc_on_enter is not None:
            raise self._exc_on_enter
        return self

    async def __aexit__(self, exc_type, exc, tb):
        return False

    async def text(self, errors="strict"):
        self.text_errors_arg = errors
        return self._body


class _FakeSession:
    """Minimal aiohttp.ClientSession test double."""

    def __init__(self, responses):
        self._responses = list(responses)
        self.calls = []

    def get(self, url, *, params=None, timeout=None):
        self.calls.append({"url": url, "params": params, "timeout": timeout})
        return self._responses.pop(0)


class AsyncPurpleAirLocalAPITest(unittest.IsolatedAsyncioTestCase):
    def test_invalid_host_raises_api_error(self):
        for bad_host in (None, "", "   ", 12345):
            with self.assertRaises(PurpleAirAPIError):
                AsyncPurpleAirLocalAPI(bad_host, _FakeSession([]))

    async def test_get_reading_happy_path_and_errors_replace(self):
        resp = _FakeResponse(
            status=200,
            body='{"SensorId": "aa:bb:cc:dd:ee:ff", "pm2.5_aqi": 12}',
        )
        session = _FakeSession([resp])
        client = AsyncPurpleAirLocalAPI("192.168.1.42:8080", session, timeout=5.0)

        self.assertEqual(client.host, "192.168.1.42:8080")
        result = await client.get_reading()

        self.assertEqual(result["SensorId"], "aa:bb:cc:dd:ee:ff")
        self.assertEqual(result["pm2.5_aqi"], 12)
        self.assertEqual(len(session.calls), 1)
        self.assertEqual(session.calls[0]["url"], "http://192.168.1.42:8080/json")
        self.assertIsNone(session.calls[0]["params"])
        self.assertEqual(resp.text_errors_arg, "replace")

    async def test_get_reading_live_sets_query_param(self):
        resp = _FakeResponse(status=200, body='{"SensorId": "aa:bb"}')
        session = _FakeSession([resp])
        client = AsyncPurpleAirLocalAPI("purpleair.local", session)

        result = await client.get_reading(live=True)

        self.assertEqual(result["SensorId"], "aa:bb")
        self.assertEqual(session.calls[0]["url"], "http://purpleair.local/json")
        self.assertEqual(session.calls[0]["params"], {"live": "true"})

    async def test_http_error_raises_invalid_response_without_retry(self):
        session = _FakeSession([_FakeResponse(status=500, body="Internal Error")])
        client = AsyncPurpleAirLocalAPI("192.168.1.2", session)

        with self.assertRaises(PurpleAirDeviceInvalidResponseError) as ctx:
            await client.get_reading()

        self.assertIn("HTTP 500", str(ctx.exception))
        self.assertEqual(len(session.calls), 1)

    async def test_non_json_body_raises_invalid_response(self):
        session = _FakeSession([_FakeResponse(status=200, body="<html>oops</html>")])
        client = AsyncPurpleAirLocalAPI("192.168.1.2", session)

        with self.assertRaises(PurpleAirDeviceInvalidResponseError) as ctx:
            await client.get_reading()

        self.assertIn("non-JSON", str(ctx.exception))
        self.assertEqual(len(session.calls), 1)

    async def test_non_object_json_raises_invalid_response(self):
        session = _FakeSession([_FakeResponse(status=200, body="[1, 2, 3]")])
        client = AsyncPurpleAirLocalAPI("192.168.1.2", session)

        with self.assertRaises(PurpleAirDeviceInvalidResponseError) as ctx:
            await client.get_reading()

        self.assertIn("unexpected JSON shape", str(ctx.exception))
        self.assertEqual(len(session.calls), 1)

    async def test_timeout_is_retried_once_for_averaged(self):
        session = _FakeSession(
            [
                _FakeResponse(exc_on_enter=TimeoutError("timed out")),
                _FakeResponse(status=200, body='{"ok": true}'),
            ]
        )
        client = AsyncPurpleAirLocalAPI("192.168.1.2", session)

        result = await client.get_reading()

        self.assertEqual(result, {"ok": True})
        self.assertEqual(len(session.calls), 2)

    async def test_timeout_on_both_attempts_raises_timeout_error(self):
        session = _FakeSession(
            [
                _FakeResponse(exc_on_enter=TimeoutError("timed out")),
                _FakeResponse(exc_on_enter=TimeoutError("timed out")),
            ]
        )
        client = AsyncPurpleAirLocalAPI("192.168.1.2", session)

        with self.assertRaises(PurpleAirDeviceTimeoutError):
            await client.get_reading()

        self.assertEqual(len(session.calls), 2)

    async def test_live_timeout_is_not_retried(self):
        session = _FakeSession([_FakeResponse(exc_on_enter=TimeoutError("timed out"))])
        client = AsyncPurpleAirLocalAPI("192.168.1.2", session)

        with self.assertRaises(PurpleAirDeviceTimeoutError):
            await client.get_reading(live=True)

        self.assertEqual(len(session.calls), 1)

    async def test_connection_error_retried_averaged_not_live(self):
        session_avg = _FakeSession(
            [
                _FakeResponse(exc_on_enter=ConnectionRefusedError("refused")),
                _FakeResponse(status=200, body='{"ok": 1}'),
            ]
        )
        client_avg = AsyncPurpleAirLocalAPI("192.168.1.2", session_avg)
        self.assertEqual(await client_avg.get_reading(), {"ok": 1})
        self.assertEqual(len(session_avg.calls), 2)

        session_live = _FakeSession(
            [_FakeResponse(exc_on_enter=ConnectionRefusedError("refused"))]
        )
        client_live = AsyncPurpleAirLocalAPI("192.168.1.2", session_live)
        with self.assertRaises(PurpleAirDeviceOfflineError):
            await client_live.get_reading(live=True)
        self.assertEqual(len(session_live.calls), 1)

    async def test_aiohttp_present_and_absent_branches(self):
        class _FakeClientError(Exception):
            pass

        fake_aiohttp = SimpleNamespace(
            ClientError=_FakeClientError,
            ClientTimeout=lambda total: ("timeout", total),
        )
        with patch("purpleair_api.PurpleAirLocalAPI._aiohttp", fake_aiohttp):
            session = _FakeSession([_FakeResponse(exc_on_enter=_FakeClientError("x"))])
            client = AsyncPurpleAirLocalAPI("192.168.1.2", session, timeout=3.0)
            self.assertEqual(client._timeout, ("timeout", 3.0))
            with self.assertRaises(PurpleAirDeviceOfflineError):
                await client.get_reading(live=True)

        with patch("purpleair_api.PurpleAirLocalAPI._aiohttp", None):
            session = _FakeSession([_FakeResponse(exc_on_enter=OSError("down"))])
            client = AsyncPurpleAirLocalAPI("192.168.1.2", session, timeout=3.0)
            self.assertEqual(client._timeout, 3.0)
            with self.assertRaises(PurpleAirDeviceOfflineError):
                await client.get_reading(live=True)


if __name__ == "__main__":
    unittest.main()

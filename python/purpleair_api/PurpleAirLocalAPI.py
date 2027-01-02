#!/usr/bin/env python3

"""
Copyright 2024 carlkidcrypto, All rights reserved.
A python3 class designed to fetch data from PurpleAir sensors on the local network.
This class will handle all `local` requests
https://api.purpleair.com/#api-welcome
"""

from __future__ import annotations

import json
import logging
from typing import Any

from purpleair_api.PurpleAirAPIError import (
    PurpleAirAPIError,
    PurpleAirDeviceError,
    PurpleAirDeviceInvalidResponseError,
    PurpleAirDeviceOfflineError,
    PurpleAirDeviceTimeoutError,
)
from purpleair_api.PurpleAirAPIHelpers import send_url_get_request

try:
    import aiohttp as _aiohttp
except ImportError:  # pragma: no cover
    _aiohttp = None  # type: ignore[assignment]

_LOGGER = logging.getLogger(__name__)

#: Default total request timeout (seconds) for local LAN sensor HTTP requests.
DEFAULT_LOCAL_REQUEST_TIMEOUT_S = 10.0

#: Maximum response body characters included in non-JSON error messages.
_BODY_PEEK_BYTES = 200


class PurpleAirLocalAPI:
    """
    The PurpleAirLocalAPI class designed to send valid
    local network requests. It can work with one or many IPv4 addresses.
    """

    def __init__(self, ipv4_address_list=None):
        """
        :param list[str] ipv4_address_list: A list of strings with valid IPv4 addresses for your
                                            sensors. The addresses do not need a CIDR prefix.
        :raises PurpleAirAPIError: If ``ipv4_address_list`` is ``None``, is not a ``list``, or
                                   contains an empty address or an address longer than 15 characters.
        """
        # Create the base API request string for local networks.
        error_msg = (
            "Must provide the IPv4 address list for the sensor(s) on your local network"
        )

        if type(ipv4_address_list) is type(None):
            raise PurpleAirAPIError(error_msg)

        elif type(ipv4_address_list) is not type(list()):
            raise PurpleAirAPIError(error_msg)

        for address in ipv4_address_list:
            if len(address) == 0 or len(address) > 15:
                raise PurpleAirAPIError(error_msg)

        self._base_api_local_network_request_string_dict = dict()
        for address in ipv4_address_list:
            # PurpleAir local LAN sensors only expose plain HTTP on /json
            self._base_api_local_network_request_string_dict[address] = (
                f"http://{address}/json"  # NOSONAR
            )

    def request_local_sensor_data(self) -> dict:
        """
        A method to request data from one or more local sensors. Each sensor must be accessible on the local network.

        :return dict: A dictionary mapping each IPv4 address string to its sensor data payload
                      (even when initialized with a single IPv4 address).
        :raises PurpleAirDeviceOfflineError: If a sensor is offline or unreachable on the network.
        """

        retval = {}
        for key, value in self._base_api_local_network_request_string_dict.items():
            try:
                request_value = send_url_get_request(value)
                retval[key] = request_value
            except Exception as exc:
                raise PurpleAirDeviceOfflineError(
                    f"Device at {key} is offline or unreachable: {exc}"
                ) from exc

        return retval


def _network_error_types() -> tuple[type[BaseException], ...]:
    """Return the exception classes treated as transient network/connection errors."""
    error_types: list[type[BaseException]] = [OSError]
    if _aiohttp is not None:
        error_types.append(_aiohttp.ClientError)
    return tuple(error_types)


class AsyncPurpleAirLocalAPI:
    """
    Async HTTP client for a single PurpleAir sensor's local ``/json`` endpoint.

    Uses a caller-supplied ``aiohttp.ClientSession`` so async hosts (such as
    Home Assistant) retain ownership of connection pooling, TLS/proxy settings,
    and session lifecycle.

    Supports both:

    - ``GET /json`` (two-minute averaged reading, retried once on transient
      connection or timeout errors).
    - ``GET /json?live=true`` (latest raw reading, single attempt with no retry
      so callers do not amplify PA-II outbound-upload block windows).
    """

    def __init__(
        self,
        host: str,
        session: Any,
        *,
        timeout: float = DEFAULT_LOCAL_REQUEST_TIMEOUT_S,
    ) -> None:
        """
        :param str host: Sensor IPv4 address, hostname, ``host:port``, or
                         reverse-proxy host/path prefix.
        :param aiohttp.ClientSession session: Caller-managed aiohttp session.
        :param float timeout: Total request timeout in seconds (default 10.0).
        :raises PurpleAirAPIError: If ``host`` is not a non-empty string.
        """
        if not isinstance(host, str) or not host.strip():
            raise PurpleAirAPIError("Must provide a non-empty host string")
        self._host = host.strip()
        self._session = session
        self._timeout: Any = (
            _aiohttp.ClientTimeout(total=timeout) if _aiohttp is not None else timeout
        )

    @property
    def host(self) -> str:
        """The host (IP, hostname, or ``host:port``) this client talks to."""
        return self._host

    async def get_reading(self, *, live: bool = False) -> dict[str, Any]:
        """
        Fetch one JSON reading from the local sensor.

        :param bool live: When ``True``, request ``/json?live=true`` with a
                          single attempt (no retry). Defaults to ``False``
                          (``/json``, retried once on transient errors).
        :return dict: Parsed JSON payload from the sensor.
        :raises PurpleAirDeviceOfflineError: On connection/network failure.
        :raises PurpleAirDeviceTimeoutError: On request timeout.
        :raises PurpleAirDeviceInvalidResponseError: On HTTP >= 400, non-JSON
                                                     body, or non-object JSON.
        """
        attempts = (1,) if live else (1, 2)
        for attempt in attempts:
            try:
                return await self._fetch_once(live=live)
            except (PurpleAirDeviceOfflineError, PurpleAirDeviceTimeoutError) as err:
                if attempt < len(attempts):
                    _LOGGER.debug(
                        "purpleair %s: transient error on attempt %d, retrying: %s",
                        self._host,
                        attempt,
                        err,
                    )
                    continue
                raise
        raise AssertionError("unreachable")  # pragma: no cover

    async def _fetch_once(self, *, live: bool) -> dict[str, Any]:
        # PurpleAir local LAN sensors only expose plain HTTP on /json
        url = f"http://{self._host}/json"  # NOSONAR
        params = {"live": "true"} if live else None

        try:
            async with self._session.get(
                url, params=params, timeout=self._timeout
            ) as resp:
                if resp.status >= 400:
                    raise PurpleAirDeviceInvalidResponseError(
                        f"{self._host} returned HTTP {resp.status}"
                    )
                # Firmware may send Content-Type: text/html and non-UTF-8 bytes
                # (e.g. Latin-1 SSIDs). Read text with replacement and parse
                # JSON explicitly so stray bytes never escape as UnicodeDecodeError.
                body = await resp.text(errors="replace")
        except TimeoutError as err:
            raise PurpleAirDeviceTimeoutError(
                f"timed out waiting for {self._host}"
            ) from err
        except _network_error_types() as err:
            raise PurpleAirDeviceOfflineError(
                f"could not reach {self._host}: {err}"
            ) from err

        try:
            payload = json.loads(body)
        except ValueError as err:
            peek = body[:_BODY_PEEK_BYTES]
            raise PurpleAirDeviceInvalidResponseError(
                f"non-JSON response from {self._host}: {peek!r}"
            ) from err

        if not isinstance(payload, dict):
            raise PurpleAirDeviceInvalidResponseError(
                f"unexpected JSON shape from {self._host}: "
                f"got {type(payload).__name__}, expected object"
            )
        return payload

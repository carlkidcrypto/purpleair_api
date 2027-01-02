#!/usr/bin/env python3

"""
Copyright 2024 carlkidcrypto, All rights reserved.
A python3 class designed to fetch data from Purple Air's new API.
https://api.purpleair.com/#api-welcome
"""


class PurpleAirAPIError(Exception):
    """
    Custom Exception for our PurpleAirAPI class.
    """

    def __init__(self, message_string):
        """
        :param str message_string: A human-readable description of the error.
        """
        self.message = message_string
        super().__init__(self.message)


class PurpleAirDeviceError(PurpleAirAPIError):
    """
    Custom Exception for PurpleAir device errors.
    """


class PurpleAirDeviceOfflineError(PurpleAirDeviceError):
    """
    Custom Exception raised when a PurpleAir device/sensor is offline or unreachable on the network.
    """


class PurpleAirDeviceTimeoutError(PurpleAirDeviceError):
    """
    Custom Exception raised when a PurpleAir device/sensor does not respond within the request timeout.
    """


class PurpleAirDeviceInvalidResponseError(PurpleAirDeviceError):
    """
    Custom Exception raised when a PurpleAir device/sensor returns an HTTP error status or invalid JSON payload.
    """

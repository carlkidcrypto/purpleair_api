.. PurpleAir API documentation master file, created by
   sphinx-quickstart on Mon Sep 12 21:26:27 2022.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

Welcome to PurpleAirAPI's documentation!
========================================

PurpleAir API (PAA) is a Python 3 wrapper for the PurpleAir API, providing easy access to air quality sensor data.
This package allows you to interact with PurpleAir sensors through their official API endpoints.

Features
--------

* **Read API**: Query sensor data, get sensor information, and retrieve historical data
* **Write API**: Manage groups and sensor members (requires write API key)
* **Local API**: Connect directly to local PurpleAir sensors on your LAN (no API key required)
* **Matter 1.5.1 Converter**: Convert cloud or local sensor payloads into Matter device structures with EPA AQI calculation (``PurpleAirMatterConverter``)
* **Complete API Coverage**: Access all endpoints provided by the PurpleAir API

Getting Started
---------------

To use the PurpleAir Cloud API, create API keys in the `PurpleAir Developer Portal <https://develop.purpleair.com/>`_
or request them by emailing ``contact@purpleair.com`` with your first and last name.
Local LAN sensors queried via ``PurpleAirLocalAPI`` do not require an API key.

Requirements
~~~~~~~~~~~~

* Python 3.11 or higher (supports Python 3.11, 3.12, 3.13, 3.14, and 3.15)
* requests library

Installation
~~~~~~~~~~~~

Install via pip::

    python3 -m pip install purpleair_api

Or clone from GitHub::

    git clone https://github.com/carlkidcrypto/purpleair_api.git
    cd purpleair_api/python
    python3 -m pip install .

Quick Example
~~~~~~~~~~~~~

.. code-block:: python

    from purpleair_api.PurpleAirAPI import PurpleAirAPI
    
    # Initialize the API with your keys (replace with actual values)
    my_paa = PurpleAirAPI("your_api_read_key", "your_api_write_key", ["your_ipv4_address"])
    
    # Request sensor data
    sensor_data = my_paa.request_sensor_data(1234)

Documentation Contents
----------------------

.. toctree::
   :maxdepth: 2
   :caption: API Reference:

   modules

.. toctree::
    :maxdepth: 2
    :caption: Guides:

    matter_implementation

.. toctree::
    :maxdepth: 2
    :caption: Specifications:

    software_requirements

Indices and Tables
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`

Additional Resources
====================

* `GitHub Repository <https://github.com/carlkidcrypto/purpleair_api>`_
* `PurpleAir Official API Documentation <https://api.purpleair.com/#api-welcome>`_
* `PyPI Package <https://pypi.org/project/purpleair-api/>`_

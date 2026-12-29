purple_air_api (PAA)
====================

**A cross-platform, multi-language client library for PurpleAir air quality sensors**—powered by a shared **C++17 / libcurl core** with **SWIG 4.x bindings** for **Python**, **JavaScript (Node.js)**, **C# (.NET)**, and **Go**.

Query real-time and historical air quality telemetry from the PurpleAir Cloud API, manage sensor groups, poll PurpleAir sensors directly over your local Wi-Fi/LAN (**no API key required**), and convert sensor readings into **Matter 1.5.1** smart-home device payloads with built-in EPA AQI calculation.

Official PurpleAir API reference: https://api.purpleair.com/#api-welcome

|python_tests| |javascript_tests| |csharp_tests| |go_tests| |black| |sphinx_docs|

|codecov| |sonar_gate| |sonar_security| |sonar_maintainability| |codeql|

|pypi_version| |pypi_downloads| |pypi_dist| |testpypi_version| |testpypi_dist|

|npm_version| |npm_downloads| |npm_dist|

|nuget_version| |nuget_downloads| |nuget_dist|

|go_version| |go_dist| |winget_dist|

|license|

.. |python_tests| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/purpleair_api/python_test.yml?branch=main&style=flat-square&label=Python%20Tests
   :target: https://github.com/carlkidcrypto/purpleair_api/actions/workflows/python_test.yml
   :alt: Python Tests
.. |javascript_tests| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/purpleair_api/javascript_test.yml?branch=main&style=flat-square&label=JavaScript%20Tests
   :target: https://github.com/carlkidcrypto/purpleair_api/actions/workflows/javascript_test.yml
   :alt: JavaScript Tests
.. |csharp_tests| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/purpleair_api/csharp_test.yml?branch=main&style=flat-square&label=C%23%20Tests
   :target: https://github.com/carlkidcrypto/purpleair_api/actions/workflows/csharp_test.yml
   :alt: C# Tests
.. |go_tests| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/purpleair_api/go_test.yml?branch=main&style=flat-square&label=Go%20Tests
   :target: https://github.com/carlkidcrypto/purpleair_api/actions/workflows/go_test.yml
   :alt: Go Tests
.. |black| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/purpleair_api/python_black.yml?branch=main&style=flat-square&label=Black
   :target: https://github.com/carlkidcrypto/purpleair_api/actions/workflows/python_black.yml
   :alt: Black
.. |sphinx_docs| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/purpleair_api/python_sphinx_build.yml?branch=main&style=flat-square&label=Sphinx%20Docs
   :target: https://github.com/carlkidcrypto/purpleair_api/actions/workflows/python_sphinx_build.yml
   :alt: Sphinx Docs
.. |codecov| image:: https://img.shields.io/codecov/c/github/carlkidcrypto/purpleair_api/main?style=flat-square&label=Codecov
   :target: https://codecov.io/gh/carlkidcrypto/purpleair_api
   :alt: Codecov
.. |sonar_gate| image:: https://sonarcloud.io/api/project_badges/measure?project=carlkidcrypto_purpleair_api&metric=alert_status
   :target: https://sonarcloud.io/summary/new_code?id=carlkidcrypto_purpleair_api
   :alt: SonarCloud Quality Gate
.. |sonar_security| image:: https://sonarcloud.io/api/project_badges/measure?project=carlkidcrypto_purpleair_api&metric=security_rating
   :target: https://sonarcloud.io/summary/new_code?id=carlkidcrypto_purpleair_api
   :alt: SonarCloud Security Rating
.. |sonar_maintainability| image:: https://sonarcloud.io/api/project_badges/measure?project=carlkidcrypto_purpleair_api&metric=sqale_rating
   :target: https://sonarcloud.io/summary/new_code?id=carlkidcrypto_purpleair_api
   :alt: SonarCloud Maintainability Rating
.. |codeql| image:: https://github.com/carlkidcrypto/purpleair_api/actions/workflows/github-code-scanning/codeql/badge.svg
   :target: https://github.com/carlkidcrypto/purpleair_api/actions/workflows/github-code-scanning/codeql
   :alt: CodeQL
.. |pypi_version| image:: https://img.shields.io/pypi/v/purpleair_api?style=flat-square
   :target: https://pypi.org/project/purpleair_api/
   :alt: PyPI Version
.. |testpypi_version| image:: https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Ftest.pypi.org%2Fpypi%2Fpurpleair-api%2Fjson&query=%24.info.version&label=TestPyPI&style=flat-square&color=blue
   :target: https://test.pypi.org/project/purpleair-api/
   :alt: TestPyPI Version
.. |pypi_downloads| image:: https://img.shields.io/pypi/dm/purpleair_api?style=flat-square
   :target: https://pypi.org/project/purpleair_api/
   :alt: PyPI Downloads
.. |npm_version| image:: https://img.shields.io/npm/v/purpleair-api?style=flat-square
   :target: https://www.npmjs.com/package/purpleair-api
   :alt: npm Version
.. |npm_downloads| image:: https://img.shields.io/npm/dm/purpleair-api?style=flat-square
   :target: https://www.npmjs.com/package/purpleair-api
   :alt: npm Downloads
.. |pypi_dist| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/purpleair_api/build_and_publish_to_pypi.yml?style=flat-square&label=PyPI%20Distributions
   :target: https://github.com/carlkidcrypto/purpleair_api/actions/workflows/build_and_publish_to_pypi.yml
   :alt: PyPI Distributions
.. |testpypi_dist| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/purpleair_api/build_and_publish_to_test_pypi.yml?branch=main&style=flat-square&label=TestPyPI%20Distributions
   :target: https://github.com/carlkidcrypto/purpleair_api/actions/workflows/build_and_publish_to_test_pypi.yml
   :alt: TestPyPI Distributions
.. |npm_dist| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/purpleair_api/build_and_publish_to_npm.yml?style=flat-square&label=npm%20Distributions
   :target: https://github.com/carlkidcrypto/purpleair_api/actions/workflows/build_and_publish_to_npm.yml
   :alt: npm Distributions
.. |nuget_version| image:: https://img.shields.io/nuget/v/PurpleAirApi?style=flat-square
   :target: https://www.nuget.org/packages/PurpleAirApi
   :alt: NuGet Version
.. |nuget_downloads| image:: https://img.shields.io/nuget/dt/PurpleAirApi?style=flat-square
   :target: https://www.nuget.org/packages/PurpleAirApi
   :alt: NuGet Downloads
.. |nuget_dist| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/purpleair_api/build_and_publish_to_nuget.yml?style=flat-square&label=NuGet%20Distributions
   :target: https://github.com/carlkidcrypto/purpleair_api/actions/workflows/build_and_publish_to_nuget.yml
   :alt: NuGet Distributions
.. |go_version| image:: https://img.shields.io/github/go-mod/go-version/carlkidcrypto/purpleair_api?filename=go%2Fgo.mod&style=flat-square&label=Go
   :target: https://pkg.go.dev/github.com/carlkidcrypto/purpleair_api/go
   :alt: Go Version
.. |go_dist| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/purpleair_api/build_and_publish_to_go.yml?style=flat-square&label=Go%20Distributions
   :target: https://github.com/carlkidcrypto/purpleair_api/actions/workflows/build_and_publish_to_go.yml
   :alt: Go Distributions
.. |winget_dist| image:: https://img.shields.io/github/actions/workflow/status/carlkidcrypto/purpleair_api/build_and_publish_to_winget.yml?style=flat-square&label=WinGet%20Distributions
   :target: https://github.com/carlkidcrypto/purpleair_api/actions/workflows/build_and_publish_to_winget.yml
   :alt: WinGet Distributions
.. |license| image:: https://img.shields.io/github/license/carlkidcrypto/purpleair_api?style=flat-square
   :target: https://github.com/carlkidcrypto/purpleair_api/blob/main/LICENSE
   :alt: License

How to Support This Project
---------------------------

.. image:: https://cdn.buymeacoffee.com/buttons/default-orange.png
   :target: https://www.buymeacoffee.com/carlkidcrypto
   :alt: Buy Me A Coffee
   :height: 41
   :width: 174

What Is PurpleAir API (PAA)?
----------------------------

``purpleair_api`` is a developer-friendly SDK for building air quality tools, dashboards, data loggers, and smart-home bridges around `PurpleAir <https://www2.purpleair.com/>`_ sensors.

Rather than maintaining separate implementations per language, ``purpleair_api`` wraps a high-performance **C++17 core** (using ``libcurl``) with **SWIG 4.x** to deliver consistent native bindings for **Python**, **JavaScript/Node.js**, **C#/.NET**, and **Go**, while keeping a clean, backward-compatible Python API.

What Does It Do?
----------------

* **Cloud Read API (``PurpleAirReadAPI``)**: Query single sensors, multi-sensor geographic bounding boxes, historical time-series data (10-minute to 1-year averages), and sensor groups/members from ``api.purpleair.com``.
* **Cloud Write API (``PurpleAirWriteAPI``)**: Create and delete sensor groups and manage group members programmatically.
* **Local LAN Sensor API (``PurpleAirLocalAPI``)**: Poll one or more PurpleAir sensors directly over your local network via their ``/json`` endpoint—**zero cloud API keys or internet access required**.
* **Unified Entry Point (``PurpleAirAPI``)**: Combine Cloud Read, Cloud Write, and Local LAN polling into a single Python client with automatic API key validation and safe debug logging (never logs API keys in plain text).
* **Matter 1.5.1 Smart-Home Conversion (``PurpleAirMatterConverter``)**: Transform raw cloud or local sensor payloads into Matter 1.5.1 Air Quality, Temperature, Humidity, and Environmental Sensor cluster structures with EPA AQI calculation.
* **Built-In Ecosystem Foundation**: Powers downstream projects including `purpleair_data_logger <https://github.com/carlkidcrypto/purpleair_data_logger>`_ (TimescaleDB/SQLite/CSV archival) and `purpleair-matterbridge <https://github.com/carlkidcrypto/purpleair-matterbridge>`_ (Matter bridge for Apple Home, Google Home, Alexa, and Home Assistant).

Supported Languages & Platforms
-------------------------------

.. list-table::
   :header-rows: 1
   :widths: 16 14 26 22 22

   * - Language
     - Registry
     - Install Command
     - Supported Runtimes
     - Platforms / Guide
   * - **Python**
     - `PyPI <https://pypi.org/project/purpleair_api/>`_
     - ``python3 -m pip install purpleair_api``
     - Python 3.11 – 3.15
     - Linux, macOS, Windows
   * - **JavaScript / Node.js**
     - `npm <https://www.npmjs.com/package/purpleair-api>`_
     - ``npm install purpleair-api``
     - Node.js >= 22 (Node-API)
     - Linux, macOS, Windows (`Guide <javascript/README.rst>`__)
   * - **C# / .NET**
     - `NuGet <https://www.nuget.org/packages/PurpleAirApi>`_
     - ``dotnet add package PurpleAirApi``
     - .NET 6.0 & 8.0+
     - Linux, macOS, Windows (`Guide <csharp/README.rst>`__)
   * - **Go**
     - `pkg.go.dev <https://pkg.go.dev/github.com/carlkidcrypto/purpleair_api/go>`_
     - ``go get github.com/carlkidcrypto/purpleair_api/go``
     - Go 1.21+ (cgo)
     - Linux, macOS (`Guide <go/README.rst>`__)
   * - **Native C++17**
     - Source (Meson)
     - ``meson setup builddir && ninja -C builddir``
     - C++17 + ``libcurl``
     - Linux, macOS, Windows (`Guide <swig/README.rst>`__)

Getting PurpleAir API Keys
--------------------------

* **Cloud Read / Write APIs**: API keys are required to query ``https://api.purpleair.com/v1``. Create keys in the `PurpleAir Developer Portal <https://develop.purpleair.com/>`_ or request keys by emailing ``contact@purpleair.com`` with a first and last name to assign them to.
* **Local LAN Sensors**: No API key is required—pass the sensor's local IPv4 address(es) to ``PurpleAirLocalAPI`` or ``PurpleAirAPI(your_ipv4_address=[...])``.

Installation
------------

Prebuilt packages (recommended)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For most users, install the prebuilt package for your language directly—no compiler required for Python wheels, npm packages, or NuGet packages:

.. code-block:: bash

   # Python (PyPI)
   python3 -m pip install purpleair_api

   # JavaScript / Node.js (npm)
   npm install purpleair-api

   # C# / .NET (NuGet)
   dotnet add package PurpleAirApi

   # Go (cgo module — requires libcurl headers and C++17 toolchain)
   go get github.com/carlkidcrypto/purpleair_api/go

Prerequisites for building from source
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If you are building from source or compiling the C++17 core / SWIG bindings locally:

* **Linux (Ubuntu/Debian)**: ``sudo apt-get install build-essential libcurl4-openssl-dev swig meson ninja-build``
* **macOS (Homebrew)**: ``brew install curl swig meson ninja``
* **Windows**: Visual Studio C++ (C++17), SWIG 4.x, ``libcurl`` (or Meson WrapDB fallback), Meson, and Ninja

Building from source
~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   git clone https://github.com/carlkidcrypto/purpleair_api.git
   cd purpleair_api

* **Python**:

  .. code-block:: bash

     cd python && python3 -m pip install .

* **JavaScript / Node.js**, **C#**, and **Go** (build the shared C++17 core and SWIG wrappers via Meson/Ninja):

  .. code-block:: bash

     meson setup builddir && ninja -C builddir

  Then follow the language-specific build/test instructions in each binding's README:

  - `javascript/README.rst <javascript/README.rst>`_
  - `csharp/README.rst <csharp/README.rst>`_
  - `go/README.rst <go/README.rst>`_
  - `swig/README.rst <swig/README.rst>`_ (Native C++ core)

Quick Start by Language
-----------------------

Python
~~~~~~

.. code-block:: python

   from purpleair_api.PurpleAirAPI import PurpleAirAPI

   api = PurpleAirAPI(your_api_read_key="YOUR_READ_KEY")
   data = api.request_sensor_data(1234)
   print(data["sensor"]["name"], data["sensor"]["pm2.5"])

JavaScript / Node.js
~~~~~~~~~~~~~~~~~~~~

.. code-block:: javascript

   const { PurpleAirReadAPI, PurpleAirLocalAPI } = require("purpleair-api");

   // Cloud API
   const readApi = new PurpleAirReadAPI("YOUR_READ_KEY");
   console.log(readApi.request_sensor_data(1234));

   // Local LAN sensor (no API key needed)
   const localApi = new PurpleAirLocalAPI(["192.168.1.50"]);
   console.log(localApi.request_local_sensor_data());

C# / .NET
~~~~~~~~~

.. code-block:: csharp

   using System;
   using PurpleAirAPI;

   using var api = new PurpleAirReadAPI("YOUR_READ_KEY");
   string json = api.request_sensor_data(1234);
   Console.WriteLine(json);

Go
~~

.. code-block:: go

   package main

   import (
       "fmt"
       purpleairapi "github.com/carlkidcrypto/purpleair_api/go/purpleairapi"
   )

   func main() {
       api := purpleairapi.NewPurpleAirReadAPI("YOUR_READ_KEY")
       defer purpleairapi.DeletePurpleAirReadAPI(api)

       data := api.Request_sensor_data(12345, "", "")
       fmt.Println(data)
   }

Python Usage Examples
---------------------

Unified ``PurpleAirAPI`` Client
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``PurpleAirAPI`` is the main Python entry point. It automatically validates your Read/Write keys against ``/v1/keys`` and enables Read, Write, and Local submodules based on the arguments you provide:

.. code-block:: python

   from purpleair_api.PurpleAirAPI import PurpleAirAPI

   my_paa = PurpleAirAPI(
       your_api_read_key="YOUR_READ_KEY",
       your_api_write_key="YOUR_WRITE_KEY",
       your_ipv4_address=["192.168.1.50"],
   )

   # Cloud read
   sensor = my_paa.request_sensor_data(1234)

   # Local LAN read
   local = my_paa.request_local_sensor_data()

.. note::
   If you only need one capability (read-only, write-only, or local-only), you can instantiate the individual submodule classes directly as shown below.

Cloud Read API (``PurpleAirReadAPI``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from purpleair_api.PurpleAirReadAPI import PurpleAirReadAPI

   my_paa = PurpleAirReadAPI("YOUR_READ_KEY")

   # Single sensor with specific fields
   sensor = my_paa.request_sensor_data(1234, fields="name,pm2.5,humidity,temperature")

   # Multiple sensors inside a geographic bounding box
   region = my_paa.request_multiple_sensors_data(
       fields="name,pm2.5,latitude,longitude",
       nwlng=-122.52,
       nwlat=37.82,
       selng=-122.35,
       selat=37.70,
   )

Cloud Write API (``PurpleAirWriteAPI``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from purpleair_api.PurpleAirWriteAPI import PurpleAirWriteAPI

   my_paa = PurpleAirWriteAPI("YOUR_WRITE_KEY")

   # Create a group and add a sensor member
   group = my_paa.post_create_group_data(name="My Air Quality Group")
   member = my_paa.post_create_member(group_id=1234, sensor_index=5678)

Local LAN API (``PurpleAirLocalAPI``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Query PurpleAir sensors directly on your local network without cloud keys:

.. code-block:: python

   from purpleair_api.PurpleAirLocalAPI import PurpleAirLocalAPI

   # Returns a dict mapping each IPv4 address to its sensor data payload ({ip: dict})
   my_paa = PurpleAirLocalAPI(["192.168.1.50"])
   retval = my_paa.request_local_sensor_data()

Error Handling
~~~~~~~~~~~~~~

.. code-block:: python

   from purpleair_api.PurpleAirAPIError import (
       PurpleAirAPIError,
       PurpleAirDeviceOfflineError,
   )
   from purpleair_api.PurpleAirLocalAPI import PurpleAirLocalAPI

   try:
       local = PurpleAirLocalAPI(["192.168.1.50"])
       reading = local.request_local_sensor_data()
   except PurpleAirDeviceOfflineError as exc:
       print(f"Sensor offline or unreachable: {exc}")
   except PurpleAirAPIError as exc:
       print(f"PurpleAir API error: {exc}")

Matter Device Converter (Matter 1.5.1)
--------------------------------------

Map PurpleAir sensor data to **Matter** device type structures for use with
Matter-compatible ecosystems (Apple Home, Google Home, Alexa, SmartThings,
Home Assistant Matter integration).

Supports Matter 1.5.1 Air Quality Sensor (Device Type ``0x002D``), Temperature Sensor,
and Environmental Sensor device types with full EPA AQI calculation.

.. code-block:: python

   from purpleair_api.PurpleAirReadAPI import PurpleAirReadAPI
   from purpleair_api.PurpleAirMatterConverter import PurpleAirMatterConverter

   pa = PurpleAirReadAPI("YOUR_READ_API_KEY")
   raw = pa.request_sensor_data(282168)

   matter_device = PurpleAirMatterConverter.to_air_quality_sensor(raw)
   print(matter_device["air_quality_summary"])
   # {'epa_aqi': 68, 'epa_category': 'Moderate',
   #  'matter_air_quality_rating': 'GOOD', ...}

See the Matter implementation guide at ``sphinx_docs_build/source/matter_implementation.rst`` or
``docs/html/matter_implementation.html`` after building, or read the rendered guide online at
https://carlkidcrypto.github.io/purpleair_api/html/matter_implementation.html. The API reference
remains available at ``sphinx_docs_build/source/PurpleAirMatterConverter.rst``.

References:

- Matter 1.5.1 Core Specification (CSA, 2024) — https://csa-iot.org/developer-resource/specifications/
- Air Quality Measurement Cluster (0x005D) — https://github.com/project-chip/matter
- EPA AQI Calculation — https://www.airnow.gov/sites/default/files/2022-05/AQI-Basics-Calculation.pdf

Related Projects
----------------

* **PurpleAir Data Logger**: https://github.com/carlkidcrypto/purpleair_data_logger — Automated ingestion and long-term archival to TimescaleDB/PostgreSQL, SQLite, and CSV.
* **PurpleAir Matterbridge**: https://github.com/carlkidcrypto/purpleair-matterbridge — Matterbridge plugin exposing PurpleAir sensors natively to Apple Home, Google Home, Alexa, and Home Assistant.

Tests
-----

Each language binding includes its own automated unit test suite (100% statement and branch coverage in Python, with Valgrind Memcheck on Linux CI):

* **Python**: Refer to the test `README <python/tests/README.rst>`_ (``pytest python/tests/``)
* **JavaScript**: ``cd javascript && npm test``
* **C#**: ``cd csharp/tests && dotnet test``
* **Go**: ``cd go && go test ./tests/...``

Documentation
-------------

* **Online API Docs & Version Switcher**: https://carlkidcrypto.github.io/purpleair_api/
* **Software Requirements Specification**: ``sphinx_docs_build/source/software_requirements.rst``
* **Matter 1.5.1 Implementation Guide**: https://carlkidcrypto.github.io/purpleair_api/html/matter_implementation.html

Star History
------------

.. image:: https://api.star-history.com/chart?repos=carlkidcrypto/purpleair_api&type=date&legend=bottom-right
   :alt: Star History Chart
   :target: https://www.star-history.com/?repos=carlkidcrypto%2Fpurpleair_api&type=date&legend=bottom-right

----

*This content was generated by AI and reviewed by humans. Mistakes may still occur. PRs for corrections are welcome.*

%module purpleairapi_aqi
%feature("autodoc", "0");

%include <std_string.i>

%{
#include "PurpleAirAQI.h"
%}

%include "../include/PurpleAirAQI.h"

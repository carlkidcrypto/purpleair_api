%module purpleairapi_helpers
%feature("autodoc", "0");

%include <std_string.i>
%include <std_map.i>
%include <std_vector.i>
%include "purpleairapi_error.i"

%{
#include "PurpleAirAPIHelpers.h"
%}

// Tell SWIG about our map and vector types
%template(StringMap) std::map<std::string, std::string>;
%template(StringVector) std::vector<std::string>;

// Include the header file
%include "../include/PurpleAirAPIHelpers.h"

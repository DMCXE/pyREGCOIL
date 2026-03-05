find_program(F90Wrap_EXECUTABLE NAMES f90wrap)
find_program(F90Wrap_F2PY_EXECUTABLE NAMES f2py-f90wrap)

set(F90Wrap_INCLUDE_DIRS "${F2PY_INCLUDE_DIR}" "${NumPy_INCLUDE_DIRS}")

if(F90Wrap_EXECUTABLE)
  execute_process(
    COMMAND "${F90Wrap_EXECUTABLE}" -V
    OUTPUT_VARIABLE F90Wrap_VERSION_STRING
    OUTPUT_STRIP_TRAILING_WHITESPACE
  )
endif()

include(FindPackageHandleStandardArgs)
find_package_handle_standard_args(F90Wrap
  REQUIRED_VARS F90Wrap_EXECUTABLE F90Wrap_F2PY_EXECUTABLE
)

mark_as_advanced(F90Wrap_EXECUTABLE)
mark_as_advanced(F90Wrap_F2PY_EXECUTABLE)

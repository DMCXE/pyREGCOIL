cmake_minimum_required(VERSION 3.15.0)

project(regcoil LANGUAGES C Fortran)

option(BUILD_PYTHON "Build Python wrapper" OFF)

set(CMAKE_VERBOSE_MAKEFILE ON CACHE BOOL "ON")

list(APPEND CMAKE_MODULE_PATH "${CMAKE_CURRENT_SOURCE_DIR}/cmake")

if (SKBUILD)
  set(CMAKE_SKIP_RPATH TRUE)
endif ()

set(EXECUTABLE_OUTPUT_PATH ${CMAKE_CURRENT_BINARY_DIR}/build/bin)
set(LIBRARY_OUTPUT_PATH ${CMAKE_CURRENT_BINARY_DIR}/build/lib)

set(CMAKE_Fortran_FLAGS "${CMAKE_Fortran_FLAGS} -cpp")
if (CMAKE_Fortran_COMPILER_ID STREQUAL "GNU")
  if (CMAKE_Fortran_COMPILER_VERSION VERSION_GREATER "10.0")
    set(CMAKE_Fortran_FLAGS "${CMAKE_Fortran_FLAGS} -fallow-argument-mismatch")
  endif()
  set(CMAKE_Fortran_FLAGS "${CMAKE_Fortran_FLAGS} -ffree-line-length-none")
endif()

set(CMAKE_Fortran_MODULE_DIRECTORY ${CMAKE_BINARY_DIR}/build/modules)

if (APPLE)
  set(CMAKE_EXE_LINKER_FLAGS "${CMAKE_EXE_LINKER_FLAGS} -framework Accelerate")
endif ()

if (${CMAKE_SYSTEM_NAME} MATCHES "Linux")
  find_package(BLAS REQUIRED)
  find_package(LAPACK REQUIRED)
endif()

find_package(OpenMP)

set(NETCDF_INC_PATH "" CACHE PATH "Path to netcdf include directory")
set(NETCDF_LIB_PATH "" CACHE PATH "Path to netcdf library directory")

message(STATUS "NETCDF_INC_PATH is ${NETCDF_INC_PATH}")
if (NETCDF_INC_PATH)
  file(TO_NATIVE_PATH ${NETCDF_INC_PATH} NETCDF_INC_PATH)
  find_file(NETCDF_I netcdf.inc ${NETCDF_INC_PATH} NO_DEFAULT_PATH)
else ()
  get_directory_property(INC_DIRS INCLUDE_DIRECTORIES)
  find_file(NETCDF_I netcdf.inc ${INC_DIRS} NO_DEFAULT_PATH)
endif ()

if (NETCDF_LIB_PATH)
  file(TO_NATIVE_PATH ${NETCDF_LIB_PATH} NETCDF_LIB_PATH)
  find_library(NETCDF_F NAMES netcdff HINTS ${NETCDF_LIB_PATH} ENV LD_LIBRARY_PATH)
  find_library(NETCDF_C NAMES netcdf HINTS ${NETCDF_LIB_PATH} ENV LD_LIBRARY_PATH)
else()
  get_directory_property(LINK_DIRS LINK_DIRECTORIES)
  find_library(NETCDF_F NAMES netcdff HINTS ${LINK_DIRS} ENV LD_LIBRARY_PATH)
  find_library(NETCDF_C NAMES netcdf HINTS ${LINK_DIRS} ENV LD_LIBRARY_PATH)
endif ()

if (NETCDF_I AND (NETCDF_F OR NETCDF_C))
  message(STATUS "Using netcdf")
  add_definitions(-DNETCDF)
  include_directories(${NETCDF_INC_PATH})
  if (NETCDF_F)
    list(APPEND NETCDF_LIBRARIES ${NETCDF_F})
  endif ()
  if (NETCDF_C)
    list(APPEND NETCDF_LIBRARIES ${NETCDF_C})
  endif ()
else ()
  message(FATAL_ERROR "Failed to find required netcdf libraries. Set NETCDF_INC_PATH and NETCDF_LIB_PATH.")
endif ()

file(GLOB LIBSTELL_SOURCES
  "${CMAKE_CURRENT_SOURCE_DIR}/REGCOIL/Sources/mini_libstell/*.f90"
  "${CMAKE_CURRENT_SOURCE_DIR}/REGCOIL/Sources/mini_libstell/*.f"
  "${CMAKE_CURRENT_SOURCE_DIR}/REGCOIL/Sources/mini_libstell/*.F"
)

add_library(libstell_mini STATIC ${LIBSTELL_SOURCES})
if (SKBUILD)
  set_target_properties(libstell_mini PROPERTIES POSITION_INDEPENDENT_CODE ON)
endif()
set_target_properties(libstell_mini PROPERTIES Fortran_MODULE_DIRECTORY ${CMAKE_Fortran_MODULE_DIRECTORY}/libstell_mini)
target_include_directories(libstell_mini PUBLIC ${CMAKE_Fortran_MODULE_DIRECTORY}/libstell_mini)

target_link_libraries(libstell_mini PUBLIC ${NETCDF_LIBRARIES})
if (OpenMP_Fortran_FOUND)
  target_link_libraries(libstell_mini PUBLIC OpenMP::OpenMP_Fortran)
endif()

file(GLOB REGCOIL_SOURCES
  "${CMAKE_CURRENT_SOURCE_DIR}/REGCOIL/Sources/regcoil_*.f90"
  "${CMAKE_CURRENT_SOURCE_DIR}/REGCOIL/Sources/regcoil_*.f"
)
list(REMOVE_ITEM REGCOIL_SOURCES "${CMAKE_CURRENT_SOURCE_DIR}/REGCOIL/Sources/regcoil.f90")

add_library(regcoil STATIC ${REGCOIL_SOURCES})
if (SKBUILD)
  set_target_properties(regcoil PROPERTIES POSITION_INDEPENDENT_CODE ON)
endif()
set_target_properties(regcoil PROPERTIES Fortran_MODULE_DIRECTORY ${CMAKE_Fortran_MODULE_DIRECTORY}/regcoil)

target_include_directories(regcoil PUBLIC
  ${CMAKE_Fortran_MODULE_DIRECTORY}/regcoil
  ${CMAKE_Fortran_MODULE_DIRECTORY}/libstell_mini
)

target_link_libraries(regcoil PUBLIC libstell_mini)
if (OpenMP_Fortran_FOUND)
  target_link_libraries(regcoil PUBLIC OpenMP::OpenMP_Fortran)
endif()
if (BLAS_LIBRARIES)
  target_link_libraries(regcoil PUBLIC ${BLAS_LIBRARIES})
endif()
if (LAPACK_LIBRARIES)
  target_link_libraries(regcoil PUBLIC ${LAPACK_LIBRARIES})
endif()

target_link_libraries(regcoil PUBLIC ${NETCDF_LIBRARIES})

if (SKBUILD OR BUILD_PYTHON)
  add_subdirectory(python)
endif ()

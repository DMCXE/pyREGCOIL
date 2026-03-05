# REGCOIL Python Wrapper (f90wrap)

This folder provides an in-memory, step-level Python API for REGCOIL. The wrapper avoids file I/O by default and exposes a persistent Fortran-side context that owns all working arrays.

## REGCOIL

A regularized current potential method for fast computation of the shapes of stellarator coils

![](https://github.com/landreman/regcoil/blob/master/manual/m20170111_01_compareNescoilToRegcoilCoils.png)

This program is described in the paper 
`M Landreman, "An improved current potential method for fast computation of stellarator coil shapes," Nuclear Fusion 57, 046003 (2017)`,
which is available in this repository and also [at arXiv:1609.04378](https://arxiv.org/pdf/1609.04378.pdf).
For further documentation, see the user manual [here](http://landreman.github.io/regcoil/regcoilManual.pdf).

## Recent changes (summary)

- Added in-memory VMEC boundary ingestion via `RegcoilContext.set_vmec_wout(...)` and `geometry_option_plasma=8`.
- Added explicit OpenMP thread control via `RegcoilContext.set_omp_num_threads(...)`.
- Added in-memory post-processing support for `plot_regcoil_output(...)` and `cut_coils_from_regcoil(...)`.
- Added a new coil-surface option `geometry_option_coil=5` for **precomputed Fourier coefficients**, enabling a Python-generated winding surface to be plugged into REGCOIL at the same dispatch level as native options.
- Implemented an **arc-length reparameterized winding surface generator** in Python via `gen_winding_surface_arc(...)` + `RegcoilContext.set_coil_surface_arc(...)`.

## Layout

- `REGCOIL/Sources/`: original REGCOIL Fortran source tree (including `mini_libstell`).
- `fortran/regcoil_pywrap_mod.f90`: Fortran wrapper module with `regcoil_context` and step routines.
- `python/regcoil/`: Python package with `RegcoilContext`, plotting, and post-processing helpers.
- `python/CMakeLists.txt`: f90wrap/f2py extension build logic.
- `tests/test_smoke.py`: minimal smoke test.

## Build (CMake + scikit-build + f90wrap)

Prereqs:
- Fortran compiler (gfortran/ifort), BLAS/LAPACK, NetCDF-Fortran
- CMake, Ninja, `f90wrap`, `numpy`

The build uses a `cmake_config_file.json` at the repo root (same pattern as VMEC2000/pyCOBRAVMEC).
Edit it to match your compiler and NetCDF paths. Example:

```json
{
  "cmake_args": [
    "-DCMAKE_Fortran_COMPILER=gfortran",
    "-DNETCDF_INC_PATH=/path/to/netcdf/include",
    "-DNETCDF_LIB_PATH=/path/to/netcdf/lib"
  ]
}
```

Install (from repo root):

```bash
/path/to/python -m pip install . --no-build-isolation
```

This builds `mini_libstell`, the `regcoil` Fortran library, and the `_regcoil_f90wrap` extension, and installs the Python package.

## Usage

```python
import numpy as np
from regcoil import RegcoilContext

ctx = RegcoilContext()
ctx.set_params(
    ntheta_plasma=16,
    nzeta_plasma=16,
    ntheta_coil=16,
    nzeta_coil=16,
    geometry_option_plasma=0,
    geometry_option_coil=0,
    verbose=False,
)

# Optional: control OpenMP threads explicitly (0 = use environment/default)
ctx.set_omp_num_threads(4)

# Step-level control
ctx.compute_lambda()
ctx.build_geometry()
ctx.read_bnorm()  # or ctx.set_bnormal(array)
ctx.assemble_operators()
ctx.solve(ilambda=1)
ctx.diagnostics(ilambda=1)

# Inspect arrays directly from memory
print(ctx.raw.r_plasma.shape)
print(ctx.raw.current_potential.shape)
```

### VMEC in-memory input

If you already have a simsopt `Vmec` object (or a `wout`-like object), you can
initialize the plasma boundary without reading a `wout` file:

```python
from regcoil import RegcoilContext
from simsopt.mhd import Vmec

vmec = Vmec("wout_example.nc")
# If the wout file exists, no need to run VMEC.

ctx = RegcoilContext()
ctx.set_vmec_wout(vmec, vmec_surface_option=2)  # 2=full mesh, 3=half mesh
```

### Precomputed coil surface (geometry_option_coil=5)

Use this when the winding surface is generated outside Fortran (e.g., in Python)
but should be treated by REGCOIL exactly like a native geometry option.

```python
from regcoil import RegcoilContext

ctx = RegcoilContext()
ctx.set_params(
    geometry_option_coil=5,  # precomputed Fourier surface
    separation=0.2,
)

# Example: generate an arclength-based winding surface in Python and inject it.
ctx.set_coil_surface_arc(
    separation=0.2,
    mpol=24,
    ntor=24,
    pol_interp=2,
    tor_interp=2,
    lam_tikhonov=1e-5,
    rule="self-intersection",  # or "hull"
    apply=True,                # calls init_coil_surface()
)

ctx.build_geometry()
```

Notes on this pattern:
- The **Fortran side does not generate** the winding surface for option 5; it
  only consumes the Fourier coefficients provided by Python.
- This allows custom generation workflows while preserving the standard
  `regcoil_init_coil_surface()` path and downstream computations.
- `ctx.build_geometry()` now also writes `nescin_filename` for option 5, so
  downstream coil cutting can use the same geometry data source.

## Post-processing

The wrapper includes helpers that mirror `regcoilPlot` and `cutCoilsFromRegcoil`:

```python
from regcoil import plot_regcoil_output, cut_coils_from_regcoil

plot_regcoil_output("regcoil_out.example.nc")

result = cut_coils_from_regcoil(
    "regcoil_out.example.nc",
    "nescin.example",
    coils_per_half_period=3,
    theta_shift=0,
    ilambda=1,
)
print(result["coils_filename"], result["min_separation"])

# In-memory usage (no regcoil_out file needed):
# ctx is a RegcoilContext after solve() + diagnostics()
plot_regcoil_output(ctx)
cut_coils_from_regcoil(
    ctx,
    "nescin.example",
    coils_per_half_period=3,
    theta_shift=0,
    ilambda=1,
    coils_filename="coils.example",
)

# Fully in-memory nescin path (no nescin file read):
cut_coils_from_regcoil(
    ctx,
    None,  # auto-use coil Fourier coefficients from ctx.raw
    coils_per_half_period=3,
    theta_shift=0,
    ilambda=1,
    coils_filename="coils.example",
)

# Plot geometry without solving (only init_plasma/init_coil_surface required):
from regcoil import plot_surfaces
plot_surfaces(ctx)
```

NetCDF output variable names are available via:

```python
from regcoil import OUTPUT_KEYS
print(OUTPUT_KEYS.bnormal_total)
```

## Notes

- The context is **not** thread-safe; only one context can be active at a time due to shared module globals in REGCOIL.
- Arrays are Fortran-ordered. Use `order="F"` when passing NumPy arrays into setters.
- `regcoil_read_input` is not used because it relies on command-line arguments. A helper `regcoil_read_input_file` is provided in the wrapper.
- Geometry/matrix caching is conservative. Use `force=True` on `build_geometry()` or `assemble_operators()` to recompute.
- After changing Fortran sources, reinstall from repo root:
  `pip install . --no-build-isolation --force-reinstall`

## Tests

```bash
pytest -q
```

## Repository Layout

- `REGCOIL/`: upstream-like Fortran code container.
  - `REGCOIL/Sources/`: Fortran sources used by CMake/make builds.
- `fortran/`: wrapper Fortran modules used by f90wrap.
- `python/`: Python package and wrapper-specific CMake files.
- `examples/`: example workflows.
- `tests/`: wrapper smoke tests.
- `cmake_config_file.json`: local toolchain/CMake arguments.
- `CMakeLists.txt`, `setup.py`, `pyproject.toml`: top-level build/install entry points.

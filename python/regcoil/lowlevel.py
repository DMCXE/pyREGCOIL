"""Low-level bindings to the f90wrap-generated module."""
from __future__ import annotations

from importlib import import_module

try:
    _f90 = import_module(".regcoil_f90wrap", package=__package__)
except Exception as exc:  # pragma: no cover - build-time dependency
    raise ImportError(
        "regcoil_f90wrap module not found. Build the extension with f90wrap. "
        "See python/README.md for build steps."
    ) from exc

# f90wrap may wrap module procedures under regcoil_pywrap_mod.
if hasattr(_f90, "regcoil_pywrap_mod"):
    _mod = _f90.regcoil_pywrap_mod
    regcoil_context = _mod.regcoil_context

    # regcoil_context_init is generated as a bound method on the module instance,
    # so calling it with a ctx argument misroutes the handle. The derived-type
    # constructor already initializes the handle, so treat init as a no-op.
    def context_init(ctx):
        return None

    context_reset = _mod.regcoil_context_reset
    context_destroy = _mod.regcoil_context_destroy

    step_validate = _mod.regcoil_step_validate
    step_compute_lambda = _mod.regcoil_step_compute_lambda
    step_init_plasma = _mod.regcoil_step_init_plasma
    step_init_coil_surface = _mod.regcoil_step_init_coil_surface
    step_read_bnorm = _mod.regcoil_step_read_bnorm
    step_build_matrices = _mod.regcoil_step_build_matrices
    step_prepare_solve = _mod.regcoil_step_prepare_solve
    step_solve = _mod.regcoil_step_solve
    step_diagnostics = _mod.regcoil_step_diagnostics
    step_lambda_scan = _mod.regcoil_step_lambda_scan
    step_svd_scan = _mod.regcoil_step_svd_scan
    step_auto_regularization_solve = _mod.regcoil_step_auto_regularization_solve
    step_adjoint_solve = _mod.regcoil_step_adjoint_solve
    step_compute_diagnostics_for_nescout_potential = _mod.regcoil_step_compute_diagnostics_for_nescout_potential
    step_fixed_norm_sensitivity = _mod.regcoil_step_fixed_norm_sensitivity
    step_write_output = _mod.regcoil_step_write_output

    run_all = _mod.regcoil_run_all

    read_input_file = _mod.regcoil_read_input_file
    set_bnormal = _mod.regcoil_set_bnormal
    set_omp_num_threads = _mod.regcoil_set_omp_num_threads
    set_vmec_wout = _mod.regcoil_set_vmec_wout
    set_plasma_fourier = _mod.regcoil_set_plasma_fourier
    set_coil_fourier = _mod.regcoil_set_coil_fourier
else:
    regcoil_context = _f90.regcoil_context

    context_init = _f90.regcoil_context_init
    context_reset = _f90.regcoil_context_reset
    context_destroy = _f90.regcoil_context_destroy

    step_validate = _f90.regcoil_step_validate
    step_compute_lambda = _f90.regcoil_step_compute_lambda
    step_init_plasma = _f90.regcoil_step_init_plasma
    step_init_coil_surface = _f90.regcoil_step_init_coil_surface
    step_read_bnorm = _f90.regcoil_step_read_bnorm
    step_build_matrices = _f90.regcoil_step_build_matrices
    step_prepare_solve = _f90.regcoil_step_prepare_solve
    step_solve = _f90.regcoil_step_solve
    step_diagnostics = _f90.regcoil_step_diagnostics
    step_lambda_scan = _f90.regcoil_step_lambda_scan
    step_svd_scan = _f90.regcoil_step_svd_scan
    step_auto_regularization_solve = _f90.regcoil_step_auto_regularization_solve
    step_adjoint_solve = _f90.regcoil_step_adjoint_solve
    step_compute_diagnostics_for_nescout_potential = _f90.regcoil_step_compute_diagnostics_for_nescout_potential
    step_fixed_norm_sensitivity = _f90.regcoil_step_fixed_norm_sensitivity
    step_write_output = _f90.regcoil_step_write_output

    run_all = _f90.regcoil_run_all

    read_input_file = _f90.regcoil_read_input_file
    set_bnormal = _f90.regcoil_set_bnormal
    set_omp_num_threads = _f90.regcoil_set_omp_num_threads
    set_vmec_wout = _f90.regcoil_set_vmec_wout
    set_plasma_fourier = _f90.regcoil_set_plasma_fourier
    set_coil_fourier = _f90.regcoil_set_coil_fourier

__all__ = [
    "regcoil_context",
    "context_init",
    "context_reset",
    "context_destroy",
    "step_validate",
    "step_compute_lambda",
    "step_init_plasma",
    "step_init_coil_surface",
    "step_read_bnorm",
    "step_build_matrices",
    "step_prepare_solve",
    "step_solve",
    "step_diagnostics",
    "step_lambda_scan",
    "step_svd_scan",
    "step_auto_regularization_solve",
    "step_adjoint_solve",
    "step_compute_diagnostics_for_nescout_potential",
    "step_fixed_norm_sensitivity",
    "step_write_output",
    "run_all",
    "read_input_file",
    "set_bnormal",
    "set_omp_num_threads",
    "set_vmec_wout",
    "set_plasma_fourier",
    "set_coil_fourier",
]

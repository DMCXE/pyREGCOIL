"""High-level Python wrapper for REGCOIL."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable

import numpy as np

from . import lowlevel
from .winding_surface import gen_winding_surface_arc
from .output_keys import OUTPUT_KEYS, RegcoilOutputKeys

_GEOMETRY_KEYS = {
    "ntheta_plasma",
    "nzeta_plasma",
    "ntheta_coil",
    "nzeta_coil",
    "geometry_option_plasma",
    "geometry_option_coil",
    "R0_plasma",
    "R0_coil",
    "a_plasma",
    "a_coil",
    "separation",
    "nfp_imposed",
    "mpol_coil_filter",
    "ntor_coil_filter",
    "max_mpol_coil",
    "max_ntor_coil",
    "mpol_transform_refinement",
    "ntor_transform_refinement",
}

_OPERATOR_KEYS = {
    "mpol_potential",
    "ntor_potential",
    "symmetry_option",
    "regularization_term_option",
    "nlambda",
    "lambda_min",
    "lambda_max",
    "target_option",
    "target_value",
    "lambda_search_tolerance",
}


@dataclass
class RegcoilContext:
    """Python-facing REGCOIL context.

    The underlying Fortran context is exposed via `raw` for advanced use.
    """

    _ctx: Any = None
    _geometry_dirty: bool = True
    _operators_dirty: bool = True
    _solve_ready: bool = False
    _attr_map: dict[str, str] | None = None

    def __post_init__(self) -> None:
        if self._ctx is None:
            self._ctx = lowlevel.regcoil_context()
        lowlevel.context_init(self._ctx)
        # Ensure defaults are populated even if the f90wrap constructor does not.
        lowlevel.context_reset(self._ctx)
        # Map lowercase attribute names to the actual f90wrap names.
        self._attr_map = {
            name.lower(): name
            for name in dir(self._ctx)
            if not name.startswith("_")
        }

    @property
    def raw(self) -> Any:
        """Access the underlying f90wrap context object."""
        return self._ctx

    def reset(self) -> None:
        lowlevel.context_reset(self._ctx)
        self._geometry_dirty = True
        self._operators_dirty = True
        self._solve_ready = False

    def destroy(self) -> None:
        lowlevel.context_destroy(self._ctx)

    def set_params(self, **kwargs: Any) -> None:
        """Set scalar parameters on the Fortran context.

        Geometry- and operator-affecting params automatically mark caches dirty.
        """
        for key, value in kwargs.items():
            attr = key
            if not hasattr(self._ctx, attr):
                if self._attr_map is None:
                    self._attr_map = {}
                attr = self._attr_map.get(key.lower())
            if not attr or not hasattr(self._ctx, attr):
                raise AttributeError(f"Unknown REGCOIL parameter: {key}")
            setattr(self._ctx, attr, value)
            if key in _GEOMETRY_KEYS:
                self._geometry_dirty = True
                self._operators_dirty = True
                self._solve_ready = False
            if key in _OPERATOR_KEYS:
                self._operators_dirty = True
                self._solve_ready = False

    def set_plasma_fourier(
        self,
        xm: Iterable[int],
        xn: Iterable[int],
        rmnc: Iterable[float],
        zmns: Iterable[float],
        rmns: Iterable[float] | None = None,
        zmnc: Iterable[float] | None = None,
        nfp: int | None = None,
        lasym: bool | None = None,
    ) -> None:
        xm = np.asarray(xm, dtype=np.int32)
        xn = np.asarray(xn, dtype=np.int32)
        rmnc = np.asarray(rmnc, dtype=np.float64)
        zmns = np.asarray(zmns, dtype=np.float64)
        if rmns is None:
            rmns = np.zeros_like(rmnc)
        if zmnc is None:
            zmnc = np.zeros_like(zmns)
        rmns = np.asarray(rmns, dtype=np.float64)
        zmnc = np.asarray(zmnc, dtype=np.float64)
        if nfp is None:
            nfp = int(getattr(self._ctx, "nfp_imposed"))
        if lasym is None:
            lasym = False
        lowlevel.set_plasma_fourier(self._ctx, xm, xn, rmnc, zmns, rmns, zmnc, nfp, lasym)
        self._geometry_dirty = True
        self._operators_dirty = True
        self._solve_ready = False

    def set_vmec_wout(self, vmec: Any, vmec_surface_option: int = 2) -> None:
        """Initialize the plasma boundary directly from an in-memory VMEC wout object.

        Args:
            vmec: A simsopt Vmec instance or any object with a ``wout`` attribute
                (or a wout-like object itself) containing xm/xn and rmnc/zmns/etc.
            vmec_surface_option: Use 2 for the outermost full mesh surface, or 3
                for the outermost half-mesh surface (matching REGCOIL options 2/3).
        """
        wout = vmec.wout if hasattr(vmec, "wout") else vmec
        xm = np.asarray(wout.xm, dtype=np.int32)
        xn = np.asarray(wout.xn, dtype=np.int32)
        rmnc = np.asarray(wout.rmnc, dtype=np.float64)
        zmns = np.asarray(wout.zmns, dtype=np.float64)
        if hasattr(wout, "rmns"):
            rmns = np.asarray(wout.rmns, dtype=np.float64)
        else:
            rmns = np.zeros_like(rmnc)
        if hasattr(wout, "zmnc"):
            zmnc = np.asarray(wout.zmnc, dtype=np.float64)
        else:
            zmnc = np.zeros_like(rmnc)
        ns = int(wout.ns)
        nfp = int(wout.nfp)
        lasym = bool(getattr(wout, "lasym", False))
        rmajor = float(getattr(wout, "Rmajor", 0.0))
        if not hasattr(wout, "bvco"):
            raise AttributeError("wout is missing required field 'bvco'")
        if not hasattr(wout, "bsubvmnc"):
            raise AttributeError("wout is missing required field 'bsubvmnc'")
        bvco = np.asarray(wout.bvco, dtype=np.float64)
        bsubvmnc = np.asarray(wout.bsubvmnc, dtype=np.float64)

        mnmax = int(xm.size)
        if rmnc.shape == (ns, mnmax):
            rmnc = rmnc.T
            zmns = zmns.T
            rmns = rmns.T
            zmnc = zmnc.T
        elif rmnc.shape != (mnmax, ns):
            raise ValueError(f"Unexpected rmnc shape {rmnc.shape}, expected ({mnmax}, {ns})")

        if bsubvmnc.ndim == 2 and bsubvmnc.shape[0] == ns:
            bsubvmnc = bsubvmnc.T

        rmnc = np.asfortranarray(rmnc)
        zmns = np.asfortranarray(zmns)
        rmns = np.asfortranarray(rmns)
        zmnc = np.asfortranarray(zmnc)
        bsubvmnc = np.asfortranarray(bsubvmnc)

        lowlevel.set_vmec_wout(
            self._ctx,
            xm,
            xn,
            rmnc,
            zmns,
            rmns,
            zmnc,
            ns,
            nfp,
            lasym,
            rmajor,
            bvco,
            bsubvmnc,
            int(vmec_surface_option),
        )
        # Use geometry_option_plasma=8 to indicate in-memory VMEC data.
        self.set_params(geometry_option_plasma=8)
        self._geometry_dirty = True
        self._operators_dirty = True
        self._solve_ready = False

    def set_coil_fourier(
        self,
        xm: Iterable[int],
        xn: Iterable[int],
        rmnc: Iterable[float],
        zmns: Iterable[float],
        rmns: Iterable[float] | None = None,
        zmnc: Iterable[float] | None = None,
    ) -> None:
        xm = np.asarray(xm, dtype=np.int32)
        xn = np.asarray(xn, dtype=np.int32)
        rmnc = np.asarray(rmnc, dtype=np.float64)
        zmns = np.asarray(zmns, dtype=np.float64)
        if rmns is None:
            rmns = np.zeros_like(rmnc)
        if zmnc is None:
            zmnc = np.zeros_like(zmns)
        rmns = np.asarray(rmns, dtype=np.float64)
        zmnc = np.asarray(zmnc, dtype=np.float64)
        lowlevel.set_coil_fourier(self._ctx, xm, xn, rmnc, zmns, rmns, zmnc)
        self._geometry_dirty = True
        self._operators_dirty = True
        self._solve_ready = False

    def set_bnormal(self, bnorm: np.ndarray) -> None:
        bnorm = np.asarray(bnorm, dtype=np.float64, order="F")
        lowlevel.set_bnormal(self._ctx, bnorm)

    def set_omp_num_threads(self, nthreads: int) -> None:
        """Explicitly set the OpenMP thread count used by REGCOIL."""
        lowlevel.set_omp_num_threads(self._ctx, int(nthreads))

    def set_coil_surface_arc(
        self,
        separation: float,
        *,
        mpol: int | None = None,
        ntor: int | None = None,
        pol_interp: int = 2,
        tor_interp: int = 2,
        lam_tikhonov: float = 1e-5,
        rule: str = "self-intersection",
        apply: bool = True,
    ) -> None:
        """Generate a coil surface using arclength reparameterization and set it on the context.

        This uses geometry_option_coil=5 (precomputed Fourier coefficients).
        """
        # Ensure plasma surface is initialized for geometry inputs.
        self.init_plasma()

        nfp = int(getattr(self._ctx, "nfp"))
        lasym = bool(getattr(self._ctx, "lasym", False))
        stellsym = not lasym

        if mpol is None:
            mpol = min(int(getattr(self._ctx, "ntheta_coil")) // 2, int(getattr(self._ctx, "max_mpol_coil")))
        if ntor is None:
            ntor = min(int(getattr(self._ctx, "nzeta_coil")) // 2, int(getattr(self._ctx, "max_ntor_coil")))

        nzeta_plasma = int(getattr(self._ctx, "nzeta_plasma"))

        r_plasma = np.asarray(getattr(self._ctx, "r_plasma"), dtype=float)
        normal_plasma = np.asarray(getattr(self._ctx, "normal_plasma"), dtype=float)
        # Use one field period for toroidal angle.
        plasma_gamma = np.transpose(r_plasma[:, :, :nzeta_plasma], (2, 1, 0))
        unitnormal = np.transpose(normal_plasma[:, :, :nzeta_plasma], (2, 1, 0))
        norm = np.linalg.norm(unitnormal, axis=2, keepdims=True)
        unitnormal = unitnormal / np.maximum(norm, 1e-12)

        coeffs = gen_winding_surface_arc(
            plasma_gamma=plasma_gamma,
            d_expand=separation,
            nfp=nfp,
            stellsym=stellsym,
            unitnormal=unitnormal,
            mpol=mpol,
            ntor=ntor,
            pol_interp=pol_interp,
            tor_interp=tor_interp,
            lam_tikhonov=lam_tikhonov,
            rule=rule,
        )

        # REGCOIL expects xn already multiplied by nfp.
        xn_coil = coeffs.xn * nfp

        self.set_coil_fourier(
            coeffs.xm,
            xn_coil,
            coeffs.rmnc,
            coeffs.zmns,
            coeffs.rmns,
            coeffs.zmnc,
        )
        self.set_params(separation=separation, geometry_option_coil=5)
        self._geometry_dirty = True
        self._operators_dirty = True
        self._solve_ready = False

        if apply:
            lowlevel.step_init_coil_surface(self._ctx)

    # Step-level wrappers
    def read_input_file(self, filename: str) -> None:
        lowlevel.read_input_file(self._ctx, filename)
        self._geometry_dirty = True
        self._operators_dirty = True
        self._solve_ready = False

    def validate_inputs(self) -> None:
        lowlevel.step_validate(self._ctx)

    def compute_lambda(self) -> None:
        lowlevel.step_compute_lambda(self._ctx)

    def init_plasma(self, force: bool = False) -> None:
        lowlevel.step_init_plasma(self._ctx)
        self._operators_dirty = True
        self._solve_ready = False

    def init_coil_surface(self, force: bool = False) -> None:
        lowlevel.step_init_coil_surface(self._ctx)
        self._operators_dirty = True
        self._solve_ready = False

    def read_bnorm(self) -> None:
        lowlevel.step_read_bnorm(self._ctx)

    def build_matrices(self, force: bool = False) -> None:
        if self._operators_dirty or force:
            lowlevel.step_build_matrices(self._ctx)
            self._operators_dirty = False
            self._solve_ready = False

    def prepare_solve(self, force: bool = False) -> None:
        if self._operators_dirty or force:
            lowlevel.step_build_matrices(self._ctx)
            self._operators_dirty = False
            self._solve_ready = False
        if not self._solve_ready or force:
            lowlevel.step_prepare_solve(self._ctx)
            self._solve_ready = True

    def solve(self, ilambda: int = 1) -> None:
        lowlevel.step_solve(self._ctx, int(ilambda))

    def diagnostics(self, ilambda: int = 1) -> None:
        lowlevel.step_diagnostics(self._ctx, int(ilambda))

    def lambda_scan(self) -> None:
        lowlevel.step_lambda_scan(self._ctx)

    def svd_scan(self) -> None:
        lowlevel.step_svd_scan(self._ctx)

    def auto_regularization_solve(self) -> None:
        lowlevel.step_auto_regularization_solve(self._ctx)

    def adjoint_solve(self) -> None:
        lowlevel.step_adjoint_solve(self._ctx)

    def compute_diagnostics_for_nescout_potential(self) -> None:
        lowlevel.step_compute_diagnostics_for_nescout_potential(self._ctx)

    def fixed_norm_sensitivity(self) -> None:
        lowlevel.step_fixed_norm_sensitivity(self._ctx)

    def write_output(self) -> None:
        lowlevel.step_write_output(self._ctx)

    @property
    def output_keys(self) -> RegcoilOutputKeys:
        """NetCDF variable names written by regcoil_write_output."""
        return OUTPUT_KEYS

    def run_all(self) -> None:
        lowlevel.run_all(self._ctx)

    # Convenience helpers
    def build_geometry(self, force: bool = False) -> None:
        if self._geometry_dirty or force:
            lowlevel.step_init_plasma(self._ctx)
            lowlevel.step_init_coil_surface(self._ctx)
            self._geometry_dirty = False
            self._operators_dirty = True
            self._solve_ready = False

    def assemble_operators(self, force: bool = False) -> None:
        if self._operators_dirty or force:
            lowlevel.step_build_matrices(self._ctx)
            self._operators_dirty = False
            self._solve_ready = False
        if not self._solve_ready or force:
            lowlevel.step_prepare_solve(self._ctx)
            self._solve_ready = True

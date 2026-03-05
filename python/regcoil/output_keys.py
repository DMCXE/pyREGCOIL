"""Output-file keyword definitions for REGCOIL netCDF output."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, Tuple


@dataclass(frozen=True)
class RegcoilOutputKeys:
    """NetCDF variable names written by REGCOIL.

    Fields are lowercase in Python but preserve the exact netCDF variable names
    in their values.
    """

    # Scalars
    nfp: str = "nfp"
    geometry_option_plasma: str = "geometry_option_plasma"
    geometry_option_coil: str = "geometry_option_coil"
    ntheta_plasma: str = "ntheta_plasma"
    nzeta_plasma: str = "nzeta_plasma"
    nzetal_plasma: str = "nzetal_plasma"
    ntheta_coil: str = "ntheta_coil"
    nzeta_coil: str = "nzeta_coil"
    nzetal_coil: str = "nzetal_coil"
    a_plasma: str = "a_plasma"
    a_coil: str = "a_coil"
    r0_plasma: str = "R0_plasma"
    r0_coil: str = "R0_coil"
    mpol_potential: str = "mpol_potential"
    ntor_potential: str = "ntor_potential"
    mnmax_potential: str = "mnmax_potential"
    mnmax_plasma: str = "mnmax_plasma"
    mnmax_coil: str = "mnmax_coil"
    num_basis_functions: str = "num_basis_functions"
    symmetry_option: str = "symmetry_option"
    area_plasma: str = "area_plasma"
    area_coil: str = "area_coil"
    volume_plasma: str = "volume_plasma"
    volume_coil: str = "volume_coil"
    net_poloidal_current_amperes: str = "net_poloidal_current_Amperes"
    net_toroidal_current_amperes: str = "net_toroidal_current_Amperes"
    curpol: str = "curpol"
    nlambda: str = "nlambda"
    total_time: str = "total_time"
    exit_code: str = "exit_code"
    chi2_b_target: str = "chi2_B_target"
    sensitivity_option: str = "sensitivity_option"
    nmax_sensitivity: str = "nmax_sensitivity"
    mmax_sensitivity: str = "mmax_sensitivity"
    mnmax_sensitivity: str = "mnmax_sensitivity"
    nomega_coil: str = "nomega_coil"
    sensitivity_symmetry_option: str = "sensitivity_symmetry_option"
    fixed_norm_sensitivity_option: str = "fixed_norm_sensitivity_option"
    coil_plasma_dist_min: str = "coil_plasma_dist_min"
    coil_plasma_dist_max: str = "coil_plasma_dist_max"
    coil_plasma_dist_min_lse: str = "coil_plasma_dist_min_lse"
    coil_plasma_dist_max_lse: str = "coil_plasma_dist_max_lse"
    coil_plasma_dist_lse_p: str = "coil_plasma_dist_lse_p"

    # 1D arrays
    theta_plasma: str = "theta_plasma"
    zeta_plasma: str = "zeta_plasma"
    zetal_plasma: str = "zetal_plasma"
    theta_coil: str = "theta_coil"
    zeta_coil: str = "zeta_coil"
    zetal_coil: str = "zetal_coil"
    xm_potential: str = "xm_potential"
    xn_potential: str = "xn_potential"
    xm_plasma: str = "xm_plasma"
    xn_plasma: str = "xn_plasma"
    xm_coil: str = "xm_coil"
    xn_coil: str = "xn_coil"
    rmnc_plasma: str = "rmnc_plasma"
    rmns_plasma: str = "rmns_plasma"
    zmnc_plasma: str = "zmnc_plasma"
    zmns_plasma: str = "zmns_plasma"
    rmnc_coil: str = "rmnc_coil"
    rmns_coil: str = "rmns_coil"
    zmnc_coil: str = "zmnc_coil"
    zmns_coil: str = "zmns_coil"
    h: str = "h"
    rhs_b: str = "RHS_B"
    rhs_regularization: str = "RHS_regularization"
    lambda_: str = "lambda"
    chi2_b: str = "chi2_B"
    chi2_k: str = "chi2_K"
    chi2_laplace_beltrami: str = "chi2_Laplace_Beltrami"
    max_bnormal: str = "max_Bnormal"
    max_k: str = "max_K"
    xn_sensitivity: str = "xn_sensitivity"
    xm_sensitivity: str = "xm_sensitivity"
    omega_coil: str = "omega_coil"
    dvolume_coildomega: str = "dvolume_coildomega"
    darea_coildomega: str = "darea_coildomega"
    dcoil_plasma_dist_mindomega: str = "dcoil_plasma_dist_mindomega"
    max_k_lse: str = "max_K_lse"
    lp_norm_k: str = "lp_norm_K"

    # 2D arrays
    norm_normal_plasma: str = "norm_normal_plasma"
    norm_normal_coil: str = "norm_normal_coil"
    bnormal_from_plasma_current: str = "Bnormal_from_plasma_current"
    bnormal_from_net_coil_currents: str = "Bnormal_from_net_coil_currents"
    inductance: str = "inductance"
    g: str = "g"
    matrix_b: str = "matrix_B"
    matrix_regularization: str = "matrix_regularization"
    single_valued_current_potential_mn: str = "single_valued_current_potential_mn"
    dchi2bdomega: str = "dchi2Bdomega"
    dchi2kdomega: str = "dchi2Kdomega"
    dchi2domega: str = "dchi2domega"
    drmskdomega: str = "dRMSKdomega"

    # 3D arrays
    r_plasma: str = "r_plasma"
    r_coil: str = "r_coil"
    drdtheta_plasma: str = "drdtheta_plasma"
    drdtheta_coil: str = "drdtheta_coil"
    drdzeta_plasma: str = "drdzeta_plasma"
    drdzeta_coil: str = "drdzeta_coil"
    normal_plasma: str = "normal_plasma"
    normal_coil: str = "normal_coil"
    single_valued_current_potential_thetazeta: str = "single_valued_current_potential_thetazeta"
    current_potential: str = "current_potential"
    bnormal_total: str = "Bnormal_total"
    k2: str = "K2"
    laplace_beltrami2: str = "Laplace_Beltrami2"

    # Backward-compatibility aliases used by regcoilPlot
    nalpha: str = "nalpha"
    alpha: str = "alpha"
    chi2_j: str = "chi2_J"
    j2: str = "J2"

    def as_dict(self) -> Dict[str, str]:
        return {field: getattr(self, field) for field in self.__dataclass_fields__}

    def lambda_candidates(self) -> Tuple[str, ...]:
        return (self.lambda_, self.alpha)

    def nlambda_candidates(self) -> Tuple[str, ...]:
        return (self.nlambda, self.nalpha)

    def chi2_k_candidates(self) -> Tuple[str, ...]:
        return (self.chi2_k, self.chi2_j)

    def k2_candidates(self) -> Tuple[str, ...]:
        return (self.k2, self.j2)


OUTPUT_KEYS = RegcoilOutputKeys()

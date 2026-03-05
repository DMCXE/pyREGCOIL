"""Winding-surface generation utilities for REGCOIL.

This module implements an arclength-based poloidal reparameterization workflow
in Python and outputs Fourier coefficients compatible with REGCOIL.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Tuple

import numpy as np


@dataclass(frozen=True)
class WindingSurfaceCoeffs:
    xm: np.ndarray
    xn: np.ndarray
    rmnc: np.ndarray
    zmns: np.ndarray
    rmns: np.ndarray
    zmnc: np.ndarray


def _init_fourier_modes(mpol: int, ntor: int, include_00: bool = True) -> Tuple[np.ndarray, np.ndarray]:
    """Replicate regcoil_init_Fourier_modes."""
    mnmax = mpol * (ntor * 2 + 1) + ntor
    if include_00:
        mnmax += 1
    xm = np.zeros(mnmax, dtype=np.int32)
    xn = np.zeros(mnmax, dtype=np.int32)

    idx = 0
    if include_00:
        idx = 1
    for jn in range(1, ntor + 1):
        xm[idx] = 0
        xn[idx] = jn
        idx += 1
    for jm in range(1, mpol + 1):
        for jn in range(-ntor, ntor + 1):
            xm[idx] = jm
            xn[idx] = jn
            idx += 1
    return xm, xn


def _safe_solve(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Solve Ax=b with fallback to least squares on singular systems."""
    try:
        return np.linalg.solve(a, b)
    except np.linalg.LinAlgError:
        return np.linalg.lstsq(a, b, rcond=None)[0]


def _fit_surface_rz_fourier(
    theta_grid: np.ndarray,
    phi_grid: np.ndarray,
    r_fit: np.ndarray,
    z_fit: np.ndarray,
    nfp: int,
    stellsym: bool,
    mpol: int,
    ntor: int,
    lam_tikhonov: float = 0.0,
    custom_weight: np.ndarray | None = None,
) -> WindingSurfaceCoeffs:
    """Fit a Fourier surface to R,Z data on arbitrary (theta,phi) grids.

    theta_grid, phi_grid are normalized to [0,1], i.e. theta=2π*theta_grid,
    zeta=2π*phi_grid.
    """
    theta = 2 * np.pi * theta_grid
    zeta = 2 * np.pi * phi_grid
    xm, xn = _init_fourier_modes(mpol, ntor, include_00=True)
    xn_nfp = xn * nfp

    theta_flat = theta.reshape(-1)
    zeta_flat = zeta.reshape(-1)
    r_flat = r_fit.reshape(-1)
    z_flat = z_fit.reshape(-1)

    if custom_weight is not None:
        weight = custom_weight.reshape(-1)
    else:
        weight = None

    angles = np.outer(xm, theta_flat) - np.outer(xn_nfp, zeta_flat)
    cos_a = np.cos(angles).T  # (npts, nmodes)
    sin_a = np.sin(angles).T

    # Regularization weights: penalize higher harmonics.
    m2n2 = xm.astype(np.float64) ** 2 + xn_nfp.astype(np.float64) ** 2
    reg = lam_tikhonov * np.diag(m2n2)

    if weight is not None:
        cos_a = cos_a * weight[:, None]
        sin_a = sin_a * weight[:, None]
        r_flat = r_flat * weight
        z_flat = z_flat * weight

    if stellsym:
        # R = sum rmnc * cos
        # Z = sum zmns * sin
        a_r = cos_a
        a_z = sin_a
        rmnc = _safe_solve(a_r.T @ a_r + reg, a_r.T @ r_flat)
        zmns = _safe_solve(a_z.T @ a_z + reg, a_z.T @ z_flat)
        rmns = np.zeros_like(rmnc)
        zmnc = np.zeros_like(zmns)
    else:
        # R = sum rmnc*cos + rmns*sin
        # Z = sum zmns*sin + zmnc*cos
        a_r = np.concatenate([cos_a, sin_a], axis=1)
        a_z = np.concatenate([sin_a, cos_a], axis=1)
        reg2 = np.block(
            [
                [reg, np.zeros_like(reg)],
                [np.zeros_like(reg), reg],
            ]
        )
        sol_r = _safe_solve(a_r.T @ a_r + reg2, a_r.T @ r_flat)
        sol_z = _safe_solve(a_z.T @ a_z + reg2, a_z.T @ z_flat)
        rmnc = sol_r[: xm.size]
        rmns = sol_r[xm.size :]
        zmns = sol_z[: xm.size]
        zmnc = sol_z[xm.size :]

    return WindingSurfaceCoeffs(
        xm=xm,
        xn=xn,
        rmnc=rmnc,
        zmns=zmns,
        rmns=rmns,
        zmnc=zmnc,
    )


def _eval_surface_rz_fourier(
    theta_grid: np.ndarray,
    phi_grid: np.ndarray,
    coeffs: WindingSurfaceCoeffs,
    nfp: int,
) -> Tuple[np.ndarray, np.ndarray]:
    theta = 2 * np.pi * theta_grid
    zeta = 2 * np.pi * phi_grid
    xm = coeffs.xm
    xn = coeffs.xn * nfp
    angles = (
        xm[:, None, None] * theta[None, :, :]
        - xn[:, None, None] * zeta[None, :, :]
    )
    cos_a = np.cos(angles)
    sin_a = np.sin(angles)
    r = (
        (coeffs.rmnc[:, None, None] * cos_a)
        + (coeffs.rmns[:, None, None] * sin_a)
    ).sum(axis=0)
    z = (
        (coeffs.zmns[:, None, None] * sin_a)
        + (coeffs.zmnc[:, None, None] * cos_a)
    ).sum(axis=0)
    return r, z


def _get_line_intersection(p0: np.ndarray, p1: np.ndarray, p2: np.ndarray, p3: np.ndarray) -> bool:
    s1 = p1 - p0
    s2 = p3 - p2
    denom = -s2[0] * s1[1] + s1[0] * s2[1]
    if denom == 0:
        return False
    s = (-s1[1] * (p0[0] - p2[0]) + s1[0] * (p0[1] - p2[1])) / denom
    t = (s2[0] * (p0[1] - p2[1]) - s2[1] * (p0[0] - p2[0])) / denom
    return (0 <= s <= 1) and (0 <= t <= 1)


def _polygon_self_intersection(r_pol: np.ndarray, z_pol: np.ndarray) -> np.ndarray:
    n = len(r_pol)
    weight = np.ones(n, dtype=float)
    for i in range(n):
        p0 = np.array([r_pol[i], z_pol[i]])
        p1 = np.array([r_pol[(i + 1) % n], z_pol[(i + 1) % n]])
        for j in range(n):
            if j == i or j == (i + 1) % n or (j + 1) % n == i:
                continue
            p2 = np.array([r_pol[j], z_pol[j]])
            p3 = np.array([r_pol[(j + 1) % n], z_pol[(j + 1) % n]])
            if _get_line_intersection(p0, p1, p2, p3):
                weight[i] = 0.0
                weight[(i + 1) % n] = 0.0
                break
    return weight


def _graham_scan_mask(r: np.ndarray, z: np.ndarray) -> np.ndarray:
    # Simple convex hull mask using monotone chain.
    points = np.stack([r, z], axis=1)
    idx = np.argsort(points[:, 0])
    points = points[idx]

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower = []
    for p in points:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in points[::-1]:
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    hull = np.array(lower[:-1] + upper[:-1])

    mask = np.zeros(len(r), dtype=float)
    for h in hull:
        dist = np.sum((points - h) ** 2, axis=1)
        idx_h = idx[np.argmin(dist)]
        mask[idx_h] = 1.0
    return mask


def gen_winding_surface_arc(
    plasma_gamma: np.ndarray,
    d_expand: float,
    nfp: int,
    stellsym: bool,
    unitnormal: np.ndarray | None = None,
    mpol: int = 5,
    ntor: int = 5,
    pol_interp: int = 2,
    tor_interp: int = 2,
    lam_tikhonov: float = 1e-5,
    rule: Literal["self-intersection", "hull"] = "self-intersection",
) -> WindingSurfaceCoeffs:
    """Generate a winding surface with arclength-based poloidal parameterization."""
    plasma_gamma = np.asarray(plasma_gamma, dtype=float)
    if unitnormal is None:
        # Approximate normal via finite differences.
        gamma_phi = np.roll(plasma_gamma, -1, axis=0)
        gamma_theta = np.roll(plasma_gamma, -1, axis=1)
        delta_phi = gamma_phi - plasma_gamma
        delta_theta = gamma_theta - plasma_gamma
        normal = np.cross(delta_theta, delta_phi)
        norm = np.linalg.norm(normal, axis=2, keepdims=True)
        unitnormal = normal / np.maximum(norm, 1e-12)

    if stellsym:
        len_phi = plasma_gamma.shape[0] // 2
        plasma_gamma_use = plasma_gamma[:len_phi]
        unitnormal_use = unitnormal[:len_phi]
    else:
        plasma_gamma_use = plasma_gamma
        unitnormal_use = unitnormal

    gamma_expand = plasma_gamma_use + unitnormal_use * d_expand
    r_expand = np.sqrt(gamma_expand[:, :, 0] ** 2 + gamma_expand[:, :, 1] ** 2)
    z_expand = gamma_expand[:, :, 2]

    # Use phi from expanded points.
    phi_expand = np.arctan2(gamma_expand[:, :, 1], gamma_expand[:, :, 0]) / (2 * np.pi)
    phi_expand = np.mod(phi_expand, 1.0 / nfp)
    theta_expand = np.linspace(0.0, 1.0, gamma_expand.shape[1], endpoint=False)[None, :]
    theta_expand = np.broadcast_to(theta_expand, r_expand.shape)

    # Fit a uniform-offset surface.
    coeffs_uniform = _fit_surface_rz_fourier(
        theta_grid=theta_expand,
        phi_grid=phi_expand,
        r_fit=r_expand,
        z_fit=z_expand,
        nfp=nfp,
        stellsym=stellsym,
        mpol=mpol,
        ntor=ntor,
        lam_tikhonov=0.0,
    )

    # Interpolate to a refined grid.
    phi_uniform = np.linspace(0.0, 1.0 / nfp, plasma_gamma_use.shape[0] * tor_interp, endpoint=False)
    theta_uniform = np.linspace(0.0, 1.0, plasma_gamma_use.shape[1] * pol_interp, endpoint=False)
    phi_grid, theta_grid = np.meshgrid(phi_uniform, theta_uniform, indexing="ij")
    r_uniform, z_uniform = _eval_surface_rz_fourier(theta_grid, phi_grid, coeffs_uniform, nfp=nfp)

    if stellsym:
        len_phi = phi_uniform.size // 2
        r_uniform = r_uniform[:len_phi]
        z_uniform = z_uniform[:len_phi]
        phi_grid = phi_grid[:len_phi]
        theta_grid = theta_grid[:len_phi]

    r_expand = r_uniform
    z_expand = z_uniform

    # Remove self-intersections.
    weights = np.ones_like(r_expand)
    for i in range(r_expand.shape[0]):
        if rule == "self-intersection":
            weights[i, :] = _polygon_self_intersection(r_expand[i, :], z_expand[i, :])
        elif rule == "hull":
            weights[i, :] = _graham_scan_mask(r_expand[i, :], z_expand[i, :])
        else:
            raise ValueError("rule must be 'self-intersection' or 'hull'")
        if np.sum(weights[i, :]) < 1.0:
            weights[i, :] = 1.0

    # Arclength-based poloidal parameterization.
    r_wrapped = np.concatenate([r_expand, r_expand[:, :1]], axis=1)
    z_wrapped = np.concatenate([z_expand, z_expand[:, :1]], axis=1)
    dr = np.diff(r_wrapped, axis=1)
    dz = np.diff(z_wrapped, axis=1)
    segment_lengths = np.sqrt(dr**2 + dz**2)
    arclengths = np.cumsum(segment_lengths, axis=1)
    theta_arc = (arclengths - arclengths[:, :1]) / np.maximum(arclengths[:, -1:], 1e-12)

    # Fit final surface.
    coeffs = _fit_surface_rz_fourier(
        theta_grid=theta_arc,
        phi_grid=phi_grid,
        r_fit=r_expand,
        z_fit=z_expand,
        nfp=nfp,
        stellsym=stellsym,
        mpol=mpol,
        ntor=ntor,
        lam_tikhonov=lam_tikhonov,
        custom_weight=weights,
    )

    return coeffs

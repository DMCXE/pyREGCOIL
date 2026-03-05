"""Surface plotting helpers for REGCOIL."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Tuple, Union

import numpy as np

from .output_keys import OUTPUT_KEYS, RegcoilOutputKeys
from .postprocess import _ensure_zeta_theta_xyz, _get_attr, _open_netcdf, _read_var


@dataclass
class RegcoilSurfaceData:
    nfp: int
    theta_plasma: np.ndarray
    theta_coil: np.ndarray
    zetal_plasma: np.ndarray
    zetal_coil: np.ndarray
    r_plasma: np.ndarray
    r_coil: np.ndarray


def load_surface_data(filename: str, keys: RegcoilOutputKeys = OUTPUT_KEYS) -> RegcoilSurfaceData:
    ds, _ = _open_netcdf(filename)
    try:
        nfp = int(_read_var(ds, keys.nfp))
        theta_plasma = np.asarray(_read_var(ds, keys.theta_plasma))
        theta_coil = np.asarray(_read_var(ds, keys.theta_coil))
        zetal_plasma = np.asarray(_read_var(ds, keys.zetal_plasma))
        zetal_coil = np.asarray(_read_var(ds, keys.zetal_coil))
        r_plasma = np.asarray(_read_var(ds, keys.r_plasma))
        r_coil = np.asarray(_read_var(ds, keys.r_coil))
        return RegcoilSurfaceData(
            nfp=nfp,
            theta_plasma=theta_plasma,
            theta_coil=theta_coil,
            zetal_plasma=zetal_plasma,
            zetal_coil=zetal_coil,
            r_plasma=r_plasma,
            r_coil=r_coil,
        )
    finally:
        ds.close()


def _surface_data_from_context(ctx: Any, keys: RegcoilOutputKeys = OUTPUT_KEYS) -> RegcoilSurfaceData:
    raw = ctx.raw if hasattr(ctx, "raw") else ctx
    return RegcoilSurfaceData(
        nfp=int(_get_attr(raw, keys.nfp)),
        theta_plasma=np.asarray(_get_attr(raw, keys.theta_plasma)),
        theta_coil=np.asarray(_get_attr(raw, keys.theta_coil)),
        zetal_plasma=np.asarray(_get_attr(raw, keys.zetal_plasma)),
        zetal_coil=np.asarray(_get_attr(raw, keys.zetal_coil)),
        r_plasma=_ensure_zeta_theta_xyz(np.asarray(_get_attr(raw, keys.r_plasma))),
        r_coil=_ensure_zeta_theta_xyz(np.asarray(_get_attr(raw, keys.r_coil))),
    )


def _coerce_surface_data(source: Union[str, Path, RegcoilSurfaceData, Any]) -> RegcoilSurfaceData:
    if isinstance(source, RegcoilSurfaceData):
        return source
    if isinstance(source, (str, Path)):
        return load_surface_data(str(source))
    return _surface_data_from_context(source)


def plot_surfaces(
    source: Union[str, Path, RegcoilSurfaceData, Any],
    zeta_slices: np.ndarray | None = None,
    show: bool = True,
):
    """Plot plasma and coil surfaces at selected toroidal angles.

    Works with either a regcoil_out netCDF file or an in-memory context.
    """
    import matplotlib.pyplot as plt
    from scipy.interpolate import interp1d  # type: ignore

    data = _coerce_surface_data(source)

    if zeta_slices is None:
        zeta_slices = np.array([0, 0.25, 0.5, 0.75]) * 2 * np.pi / data.nfp

    def get_cross_section(r_array, zetal_old, zeta_new):
        zetal_old = np.concatenate((zetal_old - data.nfp, zetal_old))
        r_array = np.concatenate((r_array, r_array), axis=0)

        x = r_array[:, :, 0]
        y = r_array[:, :, 1]
        z = r_array[:, :, 2]
        r = np.sqrt(x ** 2 + y ** 2)

        ntheta = z.shape[1]
        nzeta_new = len(zeta_new)
        r_slice = np.zeros([nzeta_new, ntheta])
        z_slice = np.zeros([nzeta_new, ntheta])
        for itheta in range(ntheta):
            r_slice[:, itheta] = interp1d(zetal_old, r[:, itheta])(zeta_new)
            z_slice[:, itheta] = interp1d(zetal_old, z[:, itheta])(zeta_new)
        return r_slice, z_slice

    r_slice_plasma, z_slice_plasma = get_cross_section(data.r_plasma, data.zetal_plasma, zeta_slices)
    r_slice_coil, z_slice_coil = get_cross_section(data.r_coil, data.zetal_coil, zeta_slices)

    figsize = (12, 6)
    fig = plt.figure(figsize=figsize)
    num_rows = 2
    num_cols = 2

    rmin = r_slice_coil.min()
    rmax = r_slice_coil.max()
    zmin = z_slice_coil.min()
    zmax = z_slice_coil.max()

    for which_plot in range(4):
        plt.subplot(num_rows, num_cols, which_plot + 1)
        zeta = zeta_slices[which_plot]
        plt.plot(r_slice_coil[which_plot, :], z_slice_coil[which_plot, :], "b.-", label="coil")
        plt.plot(r_slice_plasma[which_plot, :], z_slice_plasma[which_plot, :], "r.-", label="plasma")
        plt.gca().set_aspect("equal", adjustable="box")
        plt.legend(fontsize="x-small")
        plt.title(f"zeta={zeta}")
        plt.xlabel("R [meters]")
        plt.ylabel("Z [meters]")
        plt.xlim([rmin, rmax])
        plt.ylim([zmin, zmax])

    plt.tight_layout()
    if show:
        plt.show()

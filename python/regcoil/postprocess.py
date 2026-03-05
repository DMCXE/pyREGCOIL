"""Post-processing helpers for REGCOIL output files."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple, Union

import numpy as np

from .output_keys import OUTPUT_KEYS, RegcoilOutputKeys


def _open_netcdf(path: str):
    try:
        from netCDF4 import Dataset  # type: ignore

        return Dataset(path, "r"), "netcdf4"
    except Exception:
        try:
            from scipy.io import netcdf_file  # type: ignore

            return netcdf_file(path, "r", mmap=False), "scipy"
        except Exception as exc:
            raise ImportError(
                "netCDF4 or scipy is required to read REGCOIL output files."
            ) from exc


def _read_var(ds: Any, name: str):
    var = ds.variables[name]
    try:
        return var[()]
    except Exception:
        return var[:]


def _read_first_available(ds: Any, names: Tuple[str, ...]):
    for name in names:
        if name in ds.variables:
            return _read_var(ds, name)
    raise KeyError(f"None of the variables found: {names}")


def _ensure_lambda_first(arr: np.ndarray, nlambda: int) -> np.ndarray:
    if arr.ndim != 3:
        return arr
    if arr.shape[0] == nlambda:
        return arr
    if arr.shape[-1] == nlambda:
        return np.moveaxis(arr, -1, 0)
    return arr


def _ensure_zeta_theta(arr: np.ndarray, ntheta: int, nzeta: int) -> np.ndarray:
    if arr.ndim != 2:
        return arr
    if arr.shape == (nzeta, ntheta):
        return arr
    if arr.shape == (ntheta, nzeta):
        return np.transpose(arr, (1, 0))
    return arr


def _ensure_lambda_zeta_theta(
    arr: np.ndarray,
    nlambda: int,
    ntheta: int,
    nzeta: int,
) -> np.ndarray:
    arr = _ensure_lambda_first(arr, nlambda)
    if arr.ndim != 3:
        return arr
    if arr.shape[1:] == (nzeta, ntheta):
        return arr
    if arr.shape[1:] == (ntheta, nzeta):
        return np.transpose(arr, (0, 2, 1))
    return arr


def _ensure_zeta_theta_xyz(arr: np.ndarray) -> np.ndarray:
    if arr.ndim != 3:
        return arr
    # f90wrap gives (3, ntheta, nzetal); netcdf output is (nzetal, ntheta, 3)
    if arr.shape[0] == 3:
        arr = np.moveaxis(arr, 0, -1)
        arr = np.transpose(arr, (1, 0, 2))
    return arr


def _context_theta_zeta_to_zeta_theta(arr: np.ndarray) -> np.ndarray:
    if arr.ndim != 2:
        return arr
    return np.transpose(arr, (1, 0))


def _context_theta_zeta_lambda_to_lambda_zeta_theta(
    arr: np.ndarray, nlambda: int
) -> np.ndarray:
    if arr.ndim != 3:
        return arr
    if arr.shape[-1] == nlambda:
        arr = np.moveaxis(arr, -1, 0)
    elif arr.shape[1] == nlambda:
        arr = np.moveaxis(arr, 1, 0)
    elif arr.shape[0] != nlambda:
        return arr
    # Context arrays are declared as (theta, zeta, lambda) in Fortran.
    return np.transpose(arr, (0, 2, 1))


def _get_attr(obj: Any, name: str) -> Any:
    if hasattr(obj, name):
        return getattr(obj, name)
    lower = name.lower()
    if hasattr(obj, lower):
        return getattr(obj, lower)
    raise AttributeError(name)


def _lambda_from_context(ctx: Any) -> np.ndarray:
    for candidate in ("lambda_", "lambda", "lambdas", "alpha"):
        if hasattr(ctx, candidate) or hasattr(ctx, candidate.lower()):
            return np.asarray(_get_attr(ctx, candidate))
    # Fall back to any attribute that looks like a lambda array.
    for name in dir(ctx):
        if name.lower().startswith("lambda"):
            try:
                return np.asarray(getattr(ctx, name))
            except Exception:
                continue
    raise AttributeError("lambda array not found on context")


@dataclass
class RegcoilPlotData:
    nfp: int
    ntheta_plasma: int
    ntheta_coil: int
    nzeta_plasma: int
    nzeta_coil: int
    nzetal_plasma: int
    nzetal_coil: int
    theta_plasma: np.ndarray
    theta_coil: np.ndarray
    zeta_plasma: np.ndarray
    zeta_coil: np.ndarray
    zetal_plasma: np.ndarray
    zetal_coil: np.ndarray
    r_plasma: np.ndarray
    r_coil: np.ndarray
    chi2_b: np.ndarray
    chi2_k: np.ndarray
    lambdas: np.ndarray
    single_valued_current_potential_thetazeta: np.ndarray
    current_potential: np.ndarray
    bnormal_from_plasma_current: np.ndarray
    bnormal_from_net_coil_currents: np.ndarray
    bnormal_total: np.ndarray
    net_poloidal_current_amperes: float
    k2: np.ndarray


@dataclass
class NescinData:
    nfp: int
    xm: np.ndarray
    xn: np.ndarray
    rmnc: np.ndarray
    zmns: np.ndarray
    rmns: np.ndarray
    zmnc: np.ndarray


def load_nescin_data(filename: str) -> NescinData:
    """Load winding-surface Fourier coefficients from a nescin file."""
    with open(filename, "r") as f:
        line = ""
        while "np     iota_edge       phip_edge       curpol" not in line:
            line = f.readline()
            if line == "":
                raise ValueError("Could not find nfp header in nescin file")
        line = f.readline()
        nfp = int(line.split()[0])

        line = ""
        while "------ Current Surface" not in line:
            line = f.readline()
            if line == "":
                raise ValueError("Could not find 'Current Surface' section in nescin file")

        nmodes = None
        while True:
            line = f.readline()
            if line == "":
                break
            parts = line.strip().split()
            if len(parts) == 1:
                try:
                    nmodes = int(parts[0])
                    break
                except ValueError:
                    pass
        if nmodes is None:
            raise ValueError("Could not parse number of Fourier modes from nescin file")

        first_coeff_line = None
        while True:
            line = f.readline()
            if line == "":
                break
            parts = line.strip().split()
            if len(parts) < 6:
                continue
            try:
                int(parts[0])
                int(parts[1])
                float(parts[2]); float(parts[3]); float(parts[4]); float(parts[5])
                first_coeff_line = parts
                break
            except ValueError:
                continue
        if first_coeff_line is None:
            raise ValueError("Could not find Fourier coefficient table in nescin file")

        xm: List[int] = []
        xn: List[int] = []
        rmnc: List[float] = []
        zmns: List[float] = []
        rmns: List[float] = []
        zmnc: List[float] = []
        coeff_count = 0
        while coeff_count < nmodes:
            if coeff_count == 0:
                data_line = first_coeff_line
            else:
                raw = f.readline()
                if raw == "":
                    break
                data_line = raw.split()
                if len(data_line) < 6:
                    continue
            try:
                m = int(data_line[0])
                # Convert nescin convention to REGCOIL convention.
                n = -int(data_line[1]) * nfp
                crc = float(data_line[2])
                czs = float(data_line[3])
                crs = float(data_line[4])
                czc = float(data_line[5])
            except ValueError:
                continue
            xm.append(m)
            xn.append(n)
            rmnc.append(crc)
            zmns.append(czs)
            rmns.append(crs)
            zmnc.append(czc)
            coeff_count += 1

    return NescinData(
        nfp=nfp,
        xm=np.asarray(xm, dtype=int),
        xn=np.asarray(xn, dtype=int),
        rmnc=np.asarray(rmnc, dtype=float),
        zmns=np.asarray(zmns, dtype=float),
        rmns=np.asarray(rmns, dtype=float),
        zmnc=np.asarray(zmnc, dtype=float),
    )


def _nescin_data_from_context(source: Any) -> NescinData:
    raw = source.raw if hasattr(source, "raw") else source
    return NescinData(
        nfp=int(_get_attr(raw, "nfp")),
        xm=np.asarray(_get_attr(raw, "xm_coil")),
        xn=np.asarray(_get_attr(raw, "xn_coil")),
        rmnc=np.asarray(_get_attr(raw, "rmnc_coil")),
        zmns=np.asarray(_get_attr(raw, "zmns_coil")),
        rmns=np.asarray(_get_attr(raw, "rmns_coil")),
        zmnc=np.asarray(_get_attr(raw, "zmnc_coil")),
    )


def _coerce_nescin_data(
    nescin_source: Union[str, Path, NescinData, Any, None],
    source: Union[str, Path, RegcoilPlotData, Any],
) -> NescinData:
    if isinstance(nescin_source, NescinData):
        return nescin_source
    if isinstance(nescin_source, (str, Path)):
        return load_nescin_data(str(nescin_source))
    if nescin_source is not None:
        return _nescin_data_from_context(nescin_source)
    # nescin_source is None: try using the same in-memory source.
    return _nescin_data_from_context(source)


def load_plot_data(filename: str, keys: RegcoilOutputKeys = OUTPUT_KEYS) -> RegcoilPlotData:
    ds, _ = _open_netcdf(filename)
    try:
        nfp = int(_read_var(ds, keys.nfp))
        ntheta_plasma = int(_read_var(ds, keys.ntheta_plasma))
        ntheta_coil = int(_read_var(ds, keys.ntheta_coil))
        nzeta_plasma = int(_read_var(ds, keys.nzeta_plasma))
        nzeta_coil = int(_read_var(ds, keys.nzeta_coil))
        nzetal_plasma = int(_read_var(ds, keys.nzetal_plasma))
        nzetal_coil = int(_read_var(ds, keys.nzetal_coil))

        theta_plasma = _read_var(ds, keys.theta_plasma)
        theta_coil = _read_var(ds, keys.theta_coil)
        zeta_plasma = _read_var(ds, keys.zeta_plasma)
        zeta_coil = _read_var(ds, keys.zeta_coil)
        zetal_plasma = _read_var(ds, keys.zetal_plasma)
        zetal_coil = _read_var(ds, keys.zetal_coil)
        r_plasma = _read_var(ds, keys.r_plasma)
        r_coil = _read_var(ds, keys.r_coil)

        lambdas = _read_first_available(ds, keys.lambda_candidates())
        chi2_b = _read_var(ds, keys.chi2_b)
        chi2_k = _read_first_available(ds, keys.chi2_k_candidates())

        single_valued_current_potential_thetazeta = _read_var(
            ds, keys.single_valued_current_potential_thetazeta
        )
        current_potential = _read_var(ds, keys.current_potential)
        bnormal_from_plasma_current = _read_var(ds, keys.bnormal_from_plasma_current)
        bnormal_from_net_coil_currents = _read_var(ds, keys.bnormal_from_net_coil_currents)
        bnormal_total = _read_var(ds, keys.bnormal_total)
        k2 = _read_first_available(ds, keys.k2_candidates())
        net_poloidal_current_amperes = float(_read_var(ds, keys.net_poloidal_current_amperes))

        nlambda = int(_read_first_available(ds, keys.nlambda_candidates()))
        return RegcoilPlotData(
            nfp=nfp,
            ntheta_plasma=ntheta_plasma,
            ntheta_coil=ntheta_coil,
            nzeta_plasma=nzeta_plasma,
            nzeta_coil=nzeta_coil,
            nzetal_plasma=nzetal_plasma,
            nzetal_coil=nzetal_coil,
            theta_plasma=theta_plasma,
            theta_coil=theta_coil,
            zeta_plasma=zeta_plasma,
            zeta_coil=zeta_coil,
            zetal_plasma=zetal_plasma,
            zetal_coil=zetal_coil,
            r_plasma=r_plasma,
            r_coil=r_coil,
            chi2_b=chi2_b,
            chi2_k=chi2_k,
            lambdas=np.asarray(lambdas),
            single_valued_current_potential_thetazeta=_ensure_lambda_zeta_theta(
                np.asarray(single_valued_current_potential_thetazeta),
                nlambda,
                ntheta_coil,
                nzeta_coil,
            ),
            current_potential=_ensure_lambda_zeta_theta(
                np.asarray(current_potential),
                nlambda,
                ntheta_coil,
                nzeta_coil,
            ),
            bnormal_from_plasma_current=_ensure_zeta_theta(
                np.asarray(bnormal_from_plasma_current), ntheta_plasma, nzeta_plasma
            ),
            bnormal_from_net_coil_currents=_ensure_zeta_theta(
                np.asarray(bnormal_from_net_coil_currents), ntheta_plasma, nzeta_plasma
            ),
            bnormal_total=_ensure_lambda_zeta_theta(
                np.asarray(bnormal_total),
                nlambda,
                ntheta_plasma,
                nzeta_plasma,
            ),
            net_poloidal_current_amperes=net_poloidal_current_amperes,
            k2=_ensure_lambda_zeta_theta(
                np.asarray(k2),
                nlambda,
                ntheta_coil,
                nzeta_coil,
            ),
        )
    finally:
        ds.close()


def _plot_data_from_context(ctx: Any, keys: RegcoilOutputKeys = OUTPUT_KEYS) -> RegcoilPlotData:
    raw = ctx.raw if hasattr(ctx, "raw") else ctx
    ntheta_plasma = int(_get_attr(raw, keys.ntheta_plasma))
    ntheta_coil = int(_get_attr(raw, keys.ntheta_coil))
    nzeta_plasma = int(_get_attr(raw, keys.nzeta_plasma))
    nzeta_coil = int(_get_attr(raw, keys.nzeta_coil))
    lambdas = _lambda_from_context(raw)
    nlambda = int(len(lambdas))
    return RegcoilPlotData(
        nfp=int(_get_attr(raw, keys.nfp)),
        ntheta_plasma=ntheta_plasma,
        ntheta_coil=ntheta_coil,
        nzeta_plasma=nzeta_plasma,
        nzeta_coil=nzeta_coil,
        nzetal_plasma=int(_get_attr(raw, keys.nzetal_plasma)),
        nzetal_coil=int(_get_attr(raw, keys.nzetal_coil)),
        theta_plasma=np.asarray(_get_attr(raw, keys.theta_plasma)),
        theta_coil=np.asarray(_get_attr(raw, keys.theta_coil)),
        zeta_plasma=np.asarray(_get_attr(raw, keys.zeta_plasma)),
        zeta_coil=np.asarray(_get_attr(raw, keys.zeta_coil)),
        zetal_plasma=np.asarray(_get_attr(raw, keys.zetal_plasma)),
        zetal_coil=np.asarray(_get_attr(raw, keys.zetal_coil)),
        r_plasma=_ensure_zeta_theta_xyz(np.asarray(_get_attr(raw, keys.r_plasma))),
        r_coil=_ensure_zeta_theta_xyz(np.asarray(_get_attr(raw, keys.r_coil))),
        chi2_b=np.asarray(_get_attr(raw, keys.chi2_b)),
        chi2_k=np.asarray(_get_attr(raw, keys.chi2_k)),
        lambdas=np.asarray(lambdas),
        single_valued_current_potential_thetazeta=_context_theta_zeta_lambda_to_lambda_zeta_theta(
            np.asarray(_get_attr(raw, keys.single_valued_current_potential_thetazeta)),
            nlambda,
        ),
        current_potential=_context_theta_zeta_lambda_to_lambda_zeta_theta(
            np.asarray(_get_attr(raw, keys.current_potential)),
            nlambda,
        ),
        bnormal_from_plasma_current=_context_theta_zeta_to_zeta_theta(
            np.asarray(_get_attr(raw, keys.bnormal_from_plasma_current)),
        ),
        bnormal_from_net_coil_currents=_context_theta_zeta_to_zeta_theta(
            np.asarray(_get_attr(raw, keys.bnormal_from_net_coil_currents)),
        ),
        bnormal_total=_context_theta_zeta_lambda_to_lambda_zeta_theta(
            np.asarray(_get_attr(raw, keys.bnormal_total)),
            nlambda,
        ),
        net_poloidal_current_amperes=float(_get_attr(raw, keys.net_poloidal_current_amperes)),
        k2=_context_theta_zeta_lambda_to_lambda_zeta_theta(
            np.asarray(_get_attr(raw, keys.k2)),
            nlambda,
        ),
    )


def _coerce_plot_data(source: Union[str, Path, RegcoilPlotData, Any]) -> RegcoilPlotData:
    if isinstance(source, RegcoilPlotData):
        return source
    if isinstance(source, (str, Path)):
        return load_plot_data(str(source))
    if hasattr(source, "raw"):
        return _plot_data_from_context(source)
    return _plot_data_from_context(source)


def plot_regcoil_output(
    source: Union[str, Path, RegcoilPlotData, Any],
    coils_per_half_period: int = 3,
    max_nlambda_for_contour_plots: int = 16,
    ilambda_to_plot: Iterable[int] | None = None,
    show: bool = True,
):
    """Plot the standard REGCOIL diagnostics, similar to regcoilPlot."""
    import matplotlib as mpl
    import matplotlib.pyplot as plt
    from scipy.interpolate import interp1d  # type: ignore

    if isinstance(source, (str, Path)):
        source_label = str(Path(source).resolve())
    else:
        source_label = "in-memory REGCOIL context"

    data = _coerce_plot_data(source)

    lambdas_raw = np.array(data.lambdas, copy=True)
    chi2_k = np.array(data.chi2_k, copy=True)
    chi2_b = np.array(data.chi2_b, copy=True)
    bnormal_total = np.array(data.bnormal_total, copy=True)
    single_val = np.array(data.single_valued_current_potential_thetazeta, copy=True)
    k2 = np.array(data.k2, copy=True)
    current_potential = np.array(data.current_potential, copy=True)

    lambdas_plot = lambdas_raw.copy()
    if np.max(np.abs(lambdas_plot)) < 1.0e-200:
        # Avoid log(0) issues in plots, but keep labels at the true values.
        lambdas_plot += 1.0

    permutation = np.argsort(lambdas_plot)
    lambdas = lambdas_plot[permutation]
    lambdas_label = lambdas_raw[permutation]
    chi2_k = chi2_k[permutation]
    chi2_b = chi2_b[permutation]
    bnormal_total = bnormal_total[permutation, :, :]
    single_val = single_val[permutation, :, :]
    current_potential = current_potential[permutation, :, :]
    k2 = k2[permutation, :, :]

    r_plasma = np.append(data.r_plasma, data.r_plasma[[0], :, :], axis=0)
    r_plasma = np.append(r_plasma, r_plasma[:, [0], :], axis=1)
    zetal_plasma = np.append(data.zetal_plasma, data.nfp)

    r_coil = np.append(data.r_coil, data.r_coil[[0], :, :], axis=0)
    r_coil = np.append(r_coil, r_coil[:, [0], :], axis=1)
    zetal_coil = np.append(data.zetal_coil, data.nfp)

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

    zeta_slices = np.array([0, 0.25, 0.5, 0.75]) * 2 * np.pi / data.nfp
    r_slice_plasma, z_slice_plasma = get_cross_section(r_plasma, zetal_plasma, zeta_slices)
    r_slice_coil, z_slice_coil = get_cross_section(r_coil, zetal_coil, zeta_slices)

    figsize = (15, 8)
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
    plt.figtext(
        0.5,
        0.005,
        source_label,
        horizontalalignment="center",
        verticalalignment="bottom",
        fontsize=6,
    )

    def _safe_contour_levels(z: np.ndarray, nlevels: int) -> np.ndarray | int | None:
        zmin = np.nanmin(z)
        zmax = np.nanmax(z)
        if not np.isfinite(zmin) or not np.isfinite(zmax):
            return None
        if np.isclose(zmin, zmax):
            scale = max(abs(zmin), 1.0)
            eps = 1e-6 * scale
            return np.linspace(zmin - eps, zmax + eps, nlevels)
        return nlevels

    def _filter_valid_ilambda(indices: np.ndarray) -> np.ndarray:
        valid: list[int] = []
        for idx in indices:
            if idx < 1 or idx > len(lambdas):
                continue
            i0 = idx - 1
            arrays = (
                single_val[i0, :, :],
                current_potential[i0, :, :],
                k2[i0, :, :],
                bnormal_total[i0, :, :],
            )
            if all(np.isfinite(arr).all() for arr in arrays):
                valid.append(idx)
        return np.array(valid, dtype=int)

    if ilambda_to_plot is None:
        num_plots = min(len(lambdas), max_nlambda_for_contour_plots)
        ilambda_to_plot = np.sort(list(set(map(int, np.linspace(1, len(lambdas), num_plots)))))
    else:
        ilambda_to_plot = np.array(list(ilambda_to_plot), dtype=int)
    ilambda_to_plot = _filter_valid_ilambda(ilambda_to_plot)
    if len(ilambda_to_plot) == 0:
        raise ValueError(
            "No valid lambda indices to plot. "
            "Run solve/diagnostics for desired lambdas or pass ilambda_to_plot."
        )
    num_plots = len(ilambda_to_plot)

    fig = plt.figure(figsize=figsize)
    num_rows = 2
    num_cols = 3

    plt.subplot(num_rows, num_cols, 1)
    plt.loglog(chi2_k, chi2_b, ".-r")
    plt.xlabel("chi2_K [A^2]")
    plt.ylabel("chi2_B [T^2 m^2]")
    for j in range(num_plots):
        plt.plot(chi2_k[ilambda_to_plot[j] - 1], chi2_b[ilambda_to_plot[j] - 1], "ob")

    if len(lambdas) > 1:
        plt.subplot(num_rows, num_cols, 2)
        plt.loglog(lambdas, chi2_b, ".-r")
        plt.xlabel("lambda [T^2 m^2 / A^2]")
        plt.ylabel("chi2_B [T^2 m^2]")
        for j in range(num_plots):
            plt.plot(lambdas[ilambda_to_plot[j] - 1], chi2_b[ilambda_to_plot[j] - 1], "ob")

    plt.subplot(num_rows, num_cols, 3)
    plt.semilogy(lambdas, chi2_b, ".-r")
    plt.xlabel("lambda [T^2 m^2 / A^2]")
    plt.ylabel("chi2_B [T^2 m^2]")
    for j in range(num_plots):
        plt.plot(lambdas[ilambda_to_plot[j] - 1], chi2_b[ilambda_to_plot[j] - 1], "ob")

    if len(lambdas) > 1:
        plt.subplot(num_rows, num_cols, 5)
        plt.loglog(lambdas, chi2_k, ".-r")
        plt.xlabel("lambda [T^2 m^2 / A^2]")
        plt.ylabel("chi2_K [A^2]")
        for j in range(num_plots):
            plt.plot(lambdas[ilambda_to_plot[j] - 1], chi2_k[ilambda_to_plot[j] - 1], "ob")

    plt.subplot(num_rows, num_cols, 6)
    plt.semilogy(lambdas, chi2_k, ".-r")
    plt.xlabel("lambda [T^2 m^2 / A^2]")
    plt.ylabel("chi2_K [A^2]")
    for j in range(num_plots):
        plt.plot(lambdas[ilambda_to_plot[j] - 1], chi2_k[ilambda_to_plot[j] - 1], "ob")

    plt.tight_layout()
    plt.figtext(
        0.5,
        0.995,
        "Blue dots indicate the points in the lambda scan that are plotted in later figures",
        horizontalalignment="center",
        verticalalignment="top",
        fontsize=7,
    )
    plt.figtext(
        0.5,
        0.005,
        source_label,
        horizontalalignment="center",
        verticalalignment="bottom",
        fontsize=6,
    )

    mpl.rc("xtick", labelsize=7)
    mpl.rc("ytick", labelsize=7)

    num_contours = 20
    num_cols = int(np.ceil(np.sqrt(num_plots)))
    num_rows = int(np.ceil(num_plots * 1.0 / num_cols))

    fig = plt.figure(figsize=figsize)
    for which_plot in range(num_plots):
        plt.subplot(num_rows, num_cols, which_plot + 1)
        plot_data = np.transpose(single_val[ilambda_to_plot[which_plot] - 1, :, :])
        levels = _safe_contour_levels(plot_data, num_contours)
        if levels is not None:
            plt.contourf(data.zeta_coil, data.theta_coil, plot_data, levels)
            plt.colorbar()
        else:
            plt.text(0.5, 0.5, "No data", ha="center", va="center", transform=plt.gca().transAxes)
        plt.xlabel("zeta", fontsize="x-small")
        plt.ylabel("theta", fontsize="x-small")
        plt.title(
            f"lambda={lambdas_label[ilambda_to_plot[which_plot] - 1]}",
            fontsize="x-small",
        )

    plt.tight_layout()
    plt.figtext(
        0.5,
        0.995,
        "Single-valued part of the current potential",
        horizontalalignment="center",
        verticalalignment="top",
        fontsize="small",
    )
    plt.figtext(
        0.5,
        0.005,
        source_label,
        horizontalalignment="center",
        verticalalignment="bottom",
        fontsize=6,
    )

    fig = plt.figure(figsize=figsize)
    x = data.net_poloidal_current_amperes / data.nfp
    if abs(x) > np.finfo(float).eps:
        contours = np.linspace(-0.5 * x, 1.5 * x, coils_per_half_period * 2 * 2, endpoint=False)
    else:
        x = np.max(current_potential)
        contours = np.linspace(-0.5 * x, 1.5 * x, coils_per_half_period * 2 * 2, endpoint=False)
    d = contours[1] - contours[0]
    contours = contours + d / 2
    contours.sort()

    zeta_coil_extended = np.concatenate((data.zeta_coil, [2 * np.pi / data.nfp]))
    theta_coil_extended = np.concatenate((data.theta_coil, [2 * np.pi]))

    for which_plot in range(num_plots):
        plt.subplot(num_rows, num_cols, which_plot + 1)
        plot_data = np.transpose(current_potential[ilambda_to_plot[which_plot] - 1, :, :])
        plot_data = np.concatenate((plot_data, plot_data[0:1, :]), axis=0)
        plot_data = np.concatenate((plot_data, plot_data[:, 0:1] + x), axis=1)
        plt.contourf(zeta_coil_extended, theta_coil_extended, plot_data, contours)
        plt.colorbar()
        plt.xlabel("zeta", fontsize="x-small")
        plt.ylabel("theta", fontsize="x-small")
        plt.title(
            f"lambda={lambdas_label[ilambda_to_plot[which_plot] - 1]}",
            fontsize="x-small",
        )

    plt.tight_layout()
    plt.figtext(
        0.5,
        0.995,
        "Total current potential",
        horizontalalignment="center",
        verticalalignment="top",
        fontsize="small",
    )
    plt.figtext(
        0.5,
        0.005,
        source_label,
        horizontalalignment="center",
        verticalalignment="bottom",
        fontsize=6,
    )

    fig = plt.figure(figsize=figsize)
    for which_plot in range(num_plots):
        plt.subplot(num_rows, num_cols, which_plot + 1)
        plot_data = np.sqrt(np.maximum(0.0, np.transpose(k2[ilambda_to_plot[which_plot] - 1, :, :])))
        levels = _safe_contour_levels(plot_data, num_contours)
        if levels is not None:
            plt.contourf(data.zeta_coil, data.theta_coil, plot_data, levels)
            plt.colorbar()
        else:
            plt.text(0.5, 0.5, "No data", ha="center", va="center", transform=plt.gca().transAxes)
        plt.xlabel("zeta", fontsize="x-small")
        plt.ylabel("theta", fontsize="x-small")
        plt.title(
            f"lambda={lambdas_label[ilambda_to_plot[which_plot] - 1]}",
            fontsize="x-small",
        )

    plt.tight_layout()
    plt.figtext(
        0.5,
        0.995,
        "K [A/m]",
        horizontalalignment="center",
        verticalalignment="top",
        fontsize="small",
    )
    plt.figtext(
        0.5,
        0.005,
        source_label,
        horizontalalignment="center",
        verticalalignment="bottom",
        fontsize=6,
    )

    fig = plt.figure(figsize=figsize)
    num_plots += 2
    num_cols = int(np.ceil(np.sqrt(num_plots)))
    num_rows = int(np.ceil(num_plots * 1.0 / num_cols))

    plt.subplot(num_rows, num_cols, 1)
    plot_data = np.transpose(data.bnormal_from_plasma_current)
    levels = _safe_contour_levels(plot_data, num_contours)
    if levels is not None:
        plt.contourf(data.zeta_plasma, data.theta_plasma, plot_data, levels)
        plt.colorbar()
    else:
        plt.text(0.5, 0.5, "No data", ha="center", va="center", transform=plt.gca().transAxes)
    plt.xlabel("zeta", fontsize="x-small")
    plt.ylabel("theta", fontsize="x-small")
    plt.title("From plasma current", fontsize="x-small")

    plt.subplot(num_rows, num_cols, 2)
    plot_data = np.transpose(data.bnormal_from_net_coil_currents)
    levels = _safe_contour_levels(plot_data, num_contours)
    if levels is not None:
        plt.contourf(data.zeta_plasma, data.theta_plasma, plot_data, levels)
        plt.colorbar()
    else:
        plt.text(0.5, 0.5, "No data", ha="center", va="center", transform=plt.gca().transAxes)
    plt.xlabel("zeta", fontsize="x-small")
    plt.ylabel("theta", fontsize="x-small")
    plt.title("From net coil currents", fontsize="x-small")

    for which_plot in range(num_plots - 2):
        plt.subplot(num_rows, num_cols, which_plot + 3)
        plot_data = np.transpose(bnormal_total[ilambda_to_plot[which_plot] - 1, :, :])
        levels = _safe_contour_levels(plot_data, num_contours)
        if levels is not None:
            plt.contourf(data.zeta_plasma, data.theta_plasma, plot_data, levels)
            plt.colorbar()
        else:
            plt.text(0.5, 0.5, "No data", ha="center", va="center", transform=plt.gca().transAxes)
        plt.xlabel("zeta", fontsize="x-small")
        plt.ylabel("theta", fontsize="x-small")
        plt.title(
            f"Total, lambda={lambdas_label[ilambda_to_plot[which_plot] - 1]}",
            fontsize="x-small",
        )

    plt.tight_layout()
    plt.figtext(
        0.5,
        0.995,
        "Bnormal [Tesla]",
        horizontalalignment="center",
        verticalalignment="top",
        fontsize="small",
    )
    plt.figtext(
        0.5,
        0.005,
        source_label,
        horizontalalignment="center",
        verticalalignment="bottom",
        fontsize=6,
    )

    if show:
        plt.show()


def cut_coils_from_regcoil(
    source: Union[str, Path, RegcoilPlotData, Any],
    nescin_filename: Union[str, Path, NescinData, Any, None],
    coils_per_half_period: int,
    theta_shift: int,
    ilambda: int,
    coils_filename: str | None = None,
    show: bool = True,
) -> Dict[str, Any]:
    """Cut coils from REGCOIL output.

    nescin_filename can be:
    - path to a nescin file,
    - a NescinData object,
    - an in-memory context/raw object containing xm_coil/xn_coil/...,
    - None (auto-read coil Fourier coefficients from `source` if possible).
    """
    import matplotlib.pyplot as plt

    if isinstance(source, (str, Path)):
        data_obj = load_plot_data(str(source))
        source_name = Path(source).name
    else:
        data_obj = _coerce_plot_data(source)
        source_name = ""

    if coils_filename is None:
        if not source_name.startswith("regcoil_out."):
            raise ValueError("coils_filename is required when source is in-memory")
        coils_filename = "coils." + source_name[12:-3]

    nlambda = len(data_obj.lambdas)
    current_potential = _ensure_lambda_first(data_obj.current_potential, nlambda)
    idx = ilambda - 1
    if idx < 0 or idx >= nlambda:
        raise IndexError("ilambda out of range (1-based index)")

    if abs(data_obj.net_poloidal_current_amperes) > np.finfo(float).eps:
        data = current_potential[idx, :, :] / data_obj.net_poloidal_current_amperes * data_obj.nfp
    else:
        data = current_potential[idx, :, :] / np.max(current_potential[idx, :, :])

    theta = np.roll(data_obj.theta_coil, theta_shift)
    theta = theta[0] + np.linspace(0, 2 * np.pi, len(theta), endpoint=False)
    data = np.roll(data, theta_shift, axis=1)

    d = 2 * np.pi / data_obj.nfp
    zeta_3 = np.concatenate((data_obj.zeta_coil - d, data_obj.zeta_coil, data_obj.zeta_coil + d))
    data_3 = np.concatenate((data - 1, data, data + 1))

    fig = plt.figure()
    contours = np.linspace(-1, 2, coils_per_half_period * 2 * 3 + 1)
    dcont = contours[1] - contours[0]
    contours = contours + dcont / 2
    plt.contour(zeta_3, theta, np.transpose(data_3), contours)

    contours = np.linspace(0, 1, coils_per_half_period * 2, endpoint=False)
    dcont = contours[1] - contours[0]
    contours = contours + dcont / 2
    cdata = plt.contour(zeta_3, theta, np.transpose(data_3), contours, colors="k")

    contour_zeta: List[np.ndarray] = []
    contour_theta: List[np.ndarray] = []
    contour_segments: List[np.ndarray] = []
    num_coils = 0

    # Matplotlib contour API changed across versions:
    # older versions expose `QuadContourSet.collections`,
    # newer versions rely on `QuadContourSet.allsegs`.
    if hasattr(cdata, "collections") and getattr(cdata, "collections", None):
        for coll in cdata.collections:
            paths = coll.get_paths()
            if len(paths) == 0:
                continue
            # Use the longest path to avoid tiny disconnected fragments.
            v = max((p.vertices for p in paths), key=lambda arr: arr.shape[0])
            contour_segments.append(v)
    elif hasattr(cdata, "allsegs") and cdata.allsegs is not None:
        for seg_list in cdata.allsegs:
            if len(seg_list) == 0:
                continue
            v = max(seg_list, key=lambda arr: arr.shape[0])
            contour_segments.append(v)
    else:
        raise AttributeError("Unsupported matplotlib contour object: no collections/allsegs")

    for v in contour_segments:
        if v.shape[0] < 2:
            continue
        if v[1, 1] < v[0, 1]:
            v = np.flipud(v)
        for jfp in range(data_obj.nfp):
            dphi = 2 * np.pi / data_obj.nfp * jfp
            contour_zeta.append(v[:, 0] + dphi)
            contour_theta.append(v[:, 1])
            num_coils += 1
            plt.plot(contour_zeta[-1], contour_theta[-1], ".-r", linewidth=1)
            plt.plot(contour_zeta[-1][0], contour_theta[-1][0], "sk")

    if num_coils == 0:
        raise RuntimeError("No contour paths were found for the requested ilambda.")

    nescin_data = _coerce_nescin_data(nescin_filename, source)
    if data_obj.nfp != nescin_data.nfp:
        raise ValueError("nfp from REGCOIL data does not match nfp from nescin data")

    contour_r = [np.zeros_like(czeta) for czeta in contour_zeta]
    contour_z = [np.zeros_like(ctheta) for ctheta in contour_theta]

    nmodes = len(nescin_data.xm)
    for imn in range(nmodes):
        m = int(nescin_data.xm[imn])
        n = int(nescin_data.xn[imn])
        crc = float(nescin_data.rmnc[imn])
        czs = float(nescin_data.zmns[imn])
        crs = float(nescin_data.rmns[imn])
        czc = float(nescin_data.zmnc[imn])
        for j in range(num_coils):
            angle = m * contour_theta[j] - n * contour_zeta[j]
            contour_r[j] = contour_r[j] + crc * np.cos(angle) + crs * np.sin(angle)
            contour_z[j] = contour_z[j] + czs * np.sin(angle) + czc * np.cos(angle)

    contour_x: List[np.ndarray] = []
    contour_y: List[np.ndarray] = []
    fig = plt.figure(figsize=(7, 7))
    ax = fig.add_subplot(projection="3d")
    max_r = 0.0
    for j in range(num_coils):
        max_r = max(max_r, float(np.max(contour_r[j])))
        contour_x.append(contour_r[j] * np.cos(contour_zeta[j]))
        contour_y.append(contour_r[j] * np.sin(contour_zeta[j]))
        ax.plot(contour_x[j], contour_y[j], contour_z[j], ".-")

    ax.auto_scale_xyz([-max_r, max_r], [-max_r, max_r], [-max_r, max_r])

    coil_current = data_obj.net_poloidal_current_amperes / num_coils

    min_sep2 = 1.0e20
    x1 = y1 = z1 = x2 = y2 = z2 = 0.0
    for i in range(num_coils):
        for j in range(i):
            for k in range(len(contour_x[i])):
                dx = contour_x[i][k] - contour_x[j]
                dy = contour_y[i][k] - contour_y[j]
                dz = contour_z[i][k] - contour_z[j]
                sep2 = dx * dx + dy * dy + dz * dz
                this_min = np.min(sep2)
                if this_min < min_sep2:
                    min_sep2 = this_min
                    x1 = contour_x[i][k]
                    y1 = contour_y[i][k]
                    z1 = contour_z[i][k]
                    idx = int(np.argmin(sep2))
                    x2 = contour_x[j][idx]
                    y2 = contour_y[j][idx]
                    z2 = contour_z[j][idx]

    ax.plot([x1, x2], [y1, y2], [z1, z2], "k", linewidth=3)

    with open(coils_filename, "w") as f:
        f.write(f"periods {data_obj.nfp}\n")
        f.write("begin filament\n")
        f.write("mirror NIL\n")
        for j in range(num_coils):
            for k in range(len(contour_x[j])):
                f.write(
                    f"{contour_x[j][k]:14.22e} {contour_y[j][k]:14.22e} {contour_z[j][k]:14.22e} {coil_current:14.22e}\n"
                )
            f.write(
                f"{contour_x[j][0]:14.22e} {contour_y[j][0]:14.22e} {contour_z[j][0]:14.22e} {0.0:14.22e} 1 Modular\n"
            )
        f.write("end\n")

    if show:
        plt.show()

    return {
        "coils_filename": coils_filename,
        "coil_current": coil_current,
        "min_separation": float(np.sqrt(min_sep2)),
        "contour_x": contour_x,
        "contour_y": contour_y,
        "contour_z": contour_z,
    }

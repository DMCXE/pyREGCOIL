from simsopt.mhd import Vmec
from regcoil import RegcoilContext
import numpy as np
from regcoil import plot_regcoil_output,cut_coils_from_regcoil
import plotly.graph_objects as go


def plot_windingsurface(
    ctx: RegcoilContext,
    field_period: int = 0,
    use_all_periods: bool = False,
    downsample_theta: int = 1,
    downsample_zeta: int = 1,
    engine: str = "mesh3d",
    show: bool = True,
    html_out: str | None = None,
):
    """
    Plot REGCOIL winding surface (coil surface) from in-memory arrays.

    Parameters
    ----------
    ctx : RegcoilContext
        Context with initialized coil geometry (`ctx.raw.r_coil` available).
    field_period : int
        Which field period to plot when `use_all_periods=False`.
    use_all_periods : bool
        If True, plot all toroidal periods in one surface.
    downsample_theta, downsample_zeta : int
        Strides for faster plotting on dense grids.
    engine : str
        Rendering backend: "mesh3d" (recommended) or "surface".
    show : bool
        Whether to open an interactive Plotly window.
    html_out : str | None
        Optional path to save plot as HTML.
    """
    r_coil = np.asarray(ctx.raw.r_coil)
    nfp = int(getattr(ctx.raw, "nfp"))
    if r_coil.ndim != 3:
        raise ValueError(f"Unexpected r_coil rank: {r_coil.ndim}")

    # Normalize to (nzeta, ntheta, 3) for plotting.
    if r_coil.shape[0] == 3:
        # REGCOIL native layout: (3, ntheta, nzetal)
        xyz = np.transpose(r_coil, (2, 1, 0))
    elif r_coil.shape[-1] == 3:
        # Already (..., ..., 3)
        xyz = r_coil
    else:
        raise ValueError(f"Unexpected r_coil shape: {r_coil.shape}")

    nzetal = xyz.shape[0]
    nzeta_per_fp = nzetal // nfp

    if use_all_periods:
        zeta_slice = slice(0, nzetal, max(1, downsample_zeta))
    else:
        if not (0 <= field_period < nfp):
            raise ValueError(f"field_period must be in [0, {nfp - 1}]")
        start = field_period * nzeta_per_fp
        stop = (field_period + 1) * nzeta_per_fp
        zeta_slice = slice(start, stop, max(1, downsample_zeta))

    theta_slice = slice(0, xyz.shape[1], max(1, downsample_theta))

    patch = xyz[zeta_slice, theta_slice, :]
    x = patch[:, :, 0]
    y = patch[:, :, 1]
    z = patch[:, :, 2]

    # Close periodic seams so Plotly doesn't render a strip/point-cloud look.
    # Theta is always periodic.
    x = np.concatenate([x, x[:, :1]], axis=1)
    y = np.concatenate([y, y[:, :1]], axis=1)
    z = np.concatenate([z, z[:, :1]], axis=1)
    # Zeta is periodic only when plotting the full torus.
    if use_all_periods:
        x = np.concatenate([x, x[:1, :]], axis=0)
        y = np.concatenate([y, y[:1, :]], axis=0)
        z = np.concatenate([z, z[:1, :]], axis=0)

    if engine.lower() == "surface":
        # Keep this path available, but force full opacity to avoid depth blending artifacts.
        fig = go.Figure(
            data=[
                go.Surface(
                    x=x,
                    y=y,
                    z=z,
                    colorscale="Viridis",
                    showscale=False,
                    opacity=1.0,
                    lighting=dict(ambient=0.45, diffuse=0.8, roughness=0.55, specular=0.25),
                )
            ]
        )
    elif engine.lower() == "mesh3d":
        # Triangulated mesh gives more reliable occlusion in WebGL for closed surfaces.
        nz, nt = x.shape
        xf = x.reshape(-1)
        yf = y.reshape(-1)
        zf = z.reshape(-1)
        intensity = np.sqrt(xf * xf + yf * yf)

        i_idx = []
        j_idx = []
        k_idx = []
        for iz in range(nz - 1):
            row0 = iz * nt
            row1 = (iz + 1) * nt
            for it in range(nt - 1):
                v00 = row0 + it
                v01 = row0 + it + 1
                v10 = row1 + it
                v11 = row1 + it + 1
                i_idx.append(v00); j_idx.append(v10); k_idx.append(v11)
                i_idx.append(v00); j_idx.append(v11); k_idx.append(v01)

        fig = go.Figure(
            data=[
                go.Mesh3d(
                    x=xf,
                    y=yf,
                    z=zf,
                    i=np.asarray(i_idx, dtype=np.int32),
                    j=np.asarray(j_idx, dtype=np.int32),
                    k=np.asarray(k_idx, dtype=np.int32),
                    intensity=intensity,
                    colorscale="Viridis",
                    showscale=False,
                    opacity=1.0,
                    lighting=dict(ambient=0.45, diffuse=0.8, roughness=0.55, specular=0.25),
                    flatshading=False,
                )
            ]
        )
    else:
        raise ValueError("engine must be 'mesh3d' or 'surface'")
    title = "REGCOIL Winding Surface (all field periods)" if use_all_periods else f"REGCOIL Winding Surface (field period {field_period})"
    fig.update_layout(
        title=title,
        scene=dict(aspectmode="data", xaxis_title="X [m]", yaxis_title="Y [m]", zaxis_title="Z [m]"),
        margin=dict(l=0, r=0, b=0, t=40),
    )

    if html_out:
        fig.write_html(html_out, include_plotlyjs="cdn")
        print(f"Saved winding-surface plot: {html_out}")
    if show:
        fig.show()

    return fig


vmec = Vmec("/Users/dmcxe/Downloads/playvmec/wout_W7-X_standard_configuration.nc")
vmec = Vmec("/Users/dmcxe/Downloads/wout_nfp2_PO_241_71_63_49_54_32_22_31_73_000_000036.nc")
# vmec.run()  # Not needed if you already provide a wout file.

ctx = RegcoilContext()

# Then your normal REGCOIL setup:
ctx.set_params(
    general_option=1,
    nlambda=20,
    lambda_min=1.0e-50,
    lambda_max=1.0,
    ntheta_plasma=64,
    nzeta_plasma=64,
    ntheta_coil=64,
    nzeta_coil=64,
    mpol_potential=24,
    ntor_potential=24,
    geometry_option_coil=5,
    # separation=0.1,
    load_bnorm=False,  # or ctx.set_bnormal(...)
)
ctx.set_omp_num_threads(1)
# Call after set_params so VMEC-derived G/curpol are not overwritten.
ctx.set_vmec_wout(vmec, vmec_surface_option=2)  # 2=full mesh, 3=half mesh
ctx.set_coil_surface_arc(
    separation=0.12,
    mpol=12,
    ntor=12,
    pol_interp=2,
    tor_interp=2,
    lam_tikhonov=1e-5,
    rule="self-intersection",  # 或 "hull" "self-intersection"
    # rule = 'hull',
    apply=True,                # 会调用 init_coil_surface()
)
# ctx.validate_inputs()
ctx.compute_lambda()
ctx.build_geometry()
ctx.read_bnorm()  # Allocates Bnormal arrays (zeros if load_bnorm=False).
ctx.assemble_operators()
# ctx.solve(ilambda=1)
# ctx.diagnostics(ilambda=1)
ctx.lambda_scan()  # Solves for all lambda values and stores diagnostics in ctx.raw.

# bn_total = ctx.raw.bnormal_total[:, :, -1]
# print('shape:', bn_total.shape)
# bn_total = np.abs(bn_total)
# print('bn_total min, max:', bn_total.min(), bn_total.max())

# raw = ctx.raw
# # print lambda
# def _get(name):
#     return getattr(raw, name, getattr(raw, name.lower()))

# lam = _get("lambda_")
# print("lambda:", lam)

# plot_regcoil_output(ctx)

# Plot winding surface directly from in-memory coil geometry:
# plot_windingsurface(
#     ctx,
#     field_period=0,
#     use_all_periods=False,
#     downsample_theta=1,
#     downsample_zeta=1,
#     engine="mesh3d",
#     show=True,
#     html_out="/Users/dmcxe/Downloads/regcoil/examples/regcoilPaper_figure3_NF4/winding_surface_plot.html",
# )

result = cut_coils_from_regcoil(
    source=ctx,  # in-memory
    nescin_filename=None,
    # nescin_filename="/Users/dmcxe/Downloads/regcoil/examples/regcoilPaper_figure3_NF4/nescin.out",
    coils_per_half_period=3,
    theta_shift=0,
    ilambda=13,  # 1-based
    coils_filename="/Users/dmcxe/Downloads/regcoil/examples/regcoilPaper_figure3_NF4/coils.from_python",
    show=True,
)
print("coils file:", result["coils_filename"])
print("min separation [m]:", result["min_separation"])

                       
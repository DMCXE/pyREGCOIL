#!/usr/bin/env python3
"""Run REGCOIL without a regcoil_in namelist by setting params in Python."""
from __future__ import annotations

from pathlib import Path
import os

from regcoil import RegcoilContext
from regcoil import plot_regcoil_output, cut_coils_from_regcoil, OUTPUT_KEYS
from regcoil import plot_surfaces

import numpy as np

def main() -> None:
    example_dir = Path(__file__).resolve().parent
    os.chdir(example_dir)

    ctx = RegcoilContext()

    # Parameters taken from regcoil_in.regcoilPaper_figure3_NF4
    ctx.set_params(
        general_option=1,
        nlambda=3,
        lambda_min=1.0e-15,
        lambda_max=1.0,
        ntheta_plasma=128,
        ntheta_coil=128,
        nzeta_plasma=128,
        nzeta_coil=128,
        mpol_potential=12,
        ntor_potential=12,
        geometry_option_plasma=2,
        # wout_filename='../../equilibria/wout_li383_1.4m.nc',
        wout_filename='/Users/dmcxe/Downloads/wout_nfp2_PO_79_38_53_62_92_161_195_209_217_45_92_000_000019.nc',
        geometry_option_coil=2,
        separation=0.05,
        # nescin_filename='../../equilibria/nescin.li383_realWindingSurface',
        output_filename='regcoil_out.regcoilPaper_figure3_NF4.nc',
        net_poloidal_current_Amperes=1.0,
        net_toroidal_current_Amperes=0.0,
        load_bnorm=False,
        # bnorm_filename='../../equilibria/bnorm.li383_1.4m',
        symmetry_option=1,
        verbose=True,
    )

    # Step-level pipeline
    ctx.validate_inputs()
    ctx.compute_lambda()
    ctx.build_geometry()
    # plot_surfaces(ctx)
    ctx.read_bnorm()
    ctx.assemble_operators()
    # ctx.solve(ilambda=1)
    # ctx.diagnostics(ilambda=1)
    ctx.lambda_scan()
    
    bn_total = ctx.raw.bnormal_total[:, :, 1]
    bn_total = np.abs(bn_total)
    print('bn_total min, max:', bn_total.min(), bn_total.max())

    ctx.write_output()


    print("r_plasma shape:", ctx.raw.r_plasma.shape)
    print("r_coil shape:", ctx.raw.r_coil.shape)
    print("Bnormal_from_plasma_current shape:", ctx.raw.bnormal_from_plasma_current.shape)
    print("current_potential shape:", ctx.raw.current_potential.shape)

    plot_regcoil_output(ctx)
    


if __name__ == "__main__":
    main()

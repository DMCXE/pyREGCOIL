#!/usr/bin/env python3
"""Run REGCOIL using the Python wrapper with the figure3_NF4 example input."""
from __future__ import annotations

from pathlib import Path
import os

from regcoil import RegcoilContext


def main() -> None:
    example_dir = Path(__file__).resolve().parent
    input_file = example_dir / "regcoil_in.regcoilPaper_figure3_NF4"

    # Ensure relative paths in the namelist resolve correctly.
    os.chdir(example_dir)

    ctx = RegcoilContext()
    ctx.read_input_file(str(input_file))

    # Step-level control mirroring the standard pipeline.
    ctx.validate_inputs()
    ctx.compute_lambda()
    ctx.build_geometry()
    ctx.read_bnorm()
    ctx.assemble_operators()
    ctx.solve(ilambda=1)
    ctx.diagnostics(ilambda=1)

    # Minimal sanity output.
    print("r_plasma shape:", ctx.raw.r_plasma.shape)
    print("r_coil shape:", ctx.raw.r_coil.shape)
    print("Bnormal_from_plasma_current shape:", ctx.raw.bnormal_from_plasma_current.shape)
    print("current_potential shape:", ctx.raw.current_potential.shape)


if __name__ == "__main__":
    main()

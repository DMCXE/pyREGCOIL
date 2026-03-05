"""Python interface for REGCOIL (f90wrap-based)."""
from .context import RegcoilContext
from .output_keys import RegcoilOutputKeys, OUTPUT_KEYS
from .postprocess import (
    plot_regcoil_output,
    cut_coils_from_regcoil,
    NescinData,
    load_nescin_data,
)
from .surfaces import plot_surfaces, load_surface_data, RegcoilSurfaceData
from .winding_surface import gen_winding_surface_arc, WindingSurfaceCoeffs

__all__ = [
    "RegcoilContext",
    "RegcoilOutputKeys",
    "OUTPUT_KEYS",
    "plot_regcoil_output",
    "cut_coils_from_regcoil",
    "NescinData",
    "load_nescin_data",
    "plot_surfaces",
    "load_surface_data",
    "RegcoilSurfaceData",
    "gen_winding_surface_arc",
    "WindingSurfaceCoeffs",
]
